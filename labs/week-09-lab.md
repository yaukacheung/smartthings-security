# Week 9 Lab: Hardening an MQTT Broker with Mutual TLS

**Aligned Reading:** [Chapter 7](../../chapters/07-iot-application-protocols-mqtt-coap-matter.md)  
**Companion Slides:** [Week 9 Lab Deck (PPTX)](week-09-lab.pptx)

## Learning Objectives

- Configure a local Mosquitto MQTT broker with TLS 1.3 and mutual X.509 client authentication (mTLS).
- Author strict per-device topic Access Control Lists (ACLs) preventing wildcard (`#`) spying and cross-device actuation.
- Verify both authorized telemetry delivery and rejected unauthorized publish/subscribe attempts.

## Environment & Prerequisites

- Ubuntu Linux VM with `mosquitto`, `mosquitto-clients`, and `openssl`.

## Lab Tasks

### Task 1: Build a Local IoT Certificate Authority

1. Generate an EC P-256 Root CA, a broker server certificate, and two client certificates (`CN=sensor-01` and `CN=lock-01`).
2. Verify certificate chains locally with `openssl verify -CAfile ca.crt sensor-01.crt`.

### Task 2: Configure Mosquitto for mTLS and Topic ACLs

1. Configure `mosquitto.conf` with `listener 8883`, `allow_anonymous false`, `require_certificate true`, and `use_identity_as_username true`.
2. Create an `acl.conf` restricting `sensor-01` to `topic write telemetry/sensor-01/#` and `lock-01` to `topic read commands/lock-01/#`.

### Task 3: Positive and Negative Security Testing

1. Confirm `sensor-01` publishes cleanly to `telemetry/sensor-01/temp` over port `8883`.
2. Verify that anonymous port `1883` connections fail and that `sensor-01` cannot publish to `commands/lock-01/unlock`.

## Verification Checklist

- Plaintext anonymous access is disabled and TLS handshake rejects untrusted clients.
- Per-device ACLs enforce strict least-privilege topic isolation.
