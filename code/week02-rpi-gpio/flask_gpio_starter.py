#!/usr/bin/env python3
"""Week 2 Starter: Hardened Raspberry Pi Flask GPIO controller.

Demonstrates remediating an insecure prototype:
- Binds strictly to 127.0.0.1 (place behind a TLS-terminating NGINX reverse proxy)
- Disables Flask/Werkzeug debug=True (prevents interactive debugger RCE)
- Uses authenticated POST requests instead of unauthenticated GET routes
- Falls back cleanly to a mock GPIO adapter when run on a non-RPi lab VM
"""

import hmac
import os
from flask import Flask, jsonify, request

try:
    import RPi.GPIO as GPIO  # type: ignore
    HAS_RPI_GPIO = True
except ImportError:
    HAS_RPI_GPIO = False

app = Flask(__name__)
LED_PIN = 18
API_TOKEN = os.environ.get("RPI_GPIO_TOKEN", "change-me-in-env")
MOCK_STATE = {"led": "off"}

if HAS_RPI_GPIO:
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(LED_PIN, GPIO.OUT)


def is_authorized(req) -> bool:
    auth_header = req.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return False
    provided = auth_header.split(" ", 1)[1].strip()
    return hmac.compare_digest(provided, API_TOKEN)


@app.route("/api/led", methods=["POST"])
def control_led():
    if not is_authorized(request):
        return jsonify({"error": "Unauthorized"}), 401

    body = request.get_json(silent=True) or {}
    state = str(body.get("state", "")).lower()
    if state not in ("on", "off"):
        return jsonify({"error": "state must be 'on' or 'off'"}), 400

    if HAS_RPI_GPIO:
        GPIO.output(LED_PIN, GPIO.HIGH if state == "on" else GPIO.LOW)
    else:
        MOCK_STATE["led"] = state

    return jsonify({"pin": LED_PIN, "state": state, "hardware": HAS_RPI_GPIO}), 200


if __name__ == "__main__":
    # Never use debug=True or host="0.0.0.0" in production
    app.run(host="127.0.0.1", port=5000, debug=False)
