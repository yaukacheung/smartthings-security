#!/usr/bin/env python3
"""Week 9 Starter: Raspberry Pi MQTT client using mutual TLS (port 8883)."""

import json
import ssl
import time
import paho.mqtt.client as mqtt

BROKER_HOST = "localhost"
BROKER_PORT = 8883
CA_CERT = "certs/ca.crt"
CLIENT_CERT = "certs/sensor-01.crt"
CLIENT_KEY = "certs/sensor-01.key"


def main() -> None:
    client = mqtt.Client(client_id="sensor-01")
    client.tls_set(
        ca_certs=CA_CERT,
        certfile=CLIENT_CERT,
        keyfile=CLIENT_KEY,
        tls_version=ssl.PROTOCOL_TLS_CLIENT,
    )
    client.tls_insecure_set(False)
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)

    payload = json.dumps({"device": "sensor-01", "temp_c": 23.4, "ts": int(time.time())})
    info = client.publish("telemetry/sensor-01/temp", payload, qos=1)
    info.wait_for_publish()
    print("Published mTLS telemetry:", payload)
    client.disconnect()


if __name__ == "__main__":
    main()
