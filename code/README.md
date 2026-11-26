# CSCI 465 Smart Things Security — Student Starter Code Templates

This directory contains runnable starter code and configuration templates aligned with the weekly Raspberry Pi (RPi) and IoT security labs. Run all exercises strictly inside your isolated lab VM or personally owned Raspberry Pi testbed.

## Modules

- `week02-rpi-gpio/` — TLS-wrapped Python sensor socket (`gpio_tls_socket.py`) and hardened Flask GPIO web actuator starter (`flask_gpio_starter.py`).
- `week09-mqtt-mtls/` — Mosquitto mTLS broker configuration (`mosquitto-mtls.conf`), least-privilege topic ACL (`acl.conf`), and Python `paho-mqtt` TLS client (`rpi_mqtt_client.py`).
- `week10-rpi-api-nginx/` — Side-by-side Hapi.js 21.x + Mongoose Raspberry Pi sensor API (`insecure-server.js` baseline for auditing vs. `secure-server.js` with Joi, rate limiting, strict CORS, and generic 500 errors), `models/SensorData.js`, `package.json`, and RPi `/heartbeat` probe (`rpi_heartbeat.py`).
- `week11-signed-ota/` — Ed25519 manifest signature, SHA-256 payload digest, and monotonic anti-rollback verifier (`verify_ota_manifest.py`).
- `week11-blockchain-ganache/` — Hardened Solidity `TemperatureStorage.sol` (`onlyAuthorizedSensor`), Truffle migration (`2_deploy_contracts.js`), Raspberry Pi `web3.py` telemetry publisher (`rpi_blockchain_sensor.py`), and fixed React.js Web3 dashboard (`App.js`).
- `week13-rpi-edge-ai/` — Local-first quantized TensorFlow Lite (MobileNet) + OpenCV object detection starter (`rpi_tflite_starter.py`) for Raspberry Pi.
