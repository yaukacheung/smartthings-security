# Assignment 3: Hardening MQTT, Smart Hubs, and Signed OTA Pipelines

**Aligned Modules:** Chapters 7–9 (Weeks 9–11)

## Objective

Design and verify application-layer, local-hub, and cloud-OTA defenses for a multi-device smart home deployment.

## Tasks

1. **MQTT Broker Hardening:** Write a minimal `mosquitto.conf` and topic ACL policy enforcing TLS 1.3, mutual X.509 authentication, and strict per-device topic isolation for three devices (`thermostat-01`, `lock-01`, `hub-01`).
2. **Local Hub Defense:** Explain how DNS rebinding attacks bypass the browser Same-Origin Policy against local HTTP hub APIs and specify three concrete server-side defenses.
3. **Cloud BOLA Remediation:** Write pseudocode or Python demonstrating vulnerable vs. remediated ownership checks on `GET /api/v1/devices/{device_id}/telemetry`.
4. **Signed OTA Design:** Specify the JSON fields, cryptographic signature scheme, anti-rollback counter logic, and A/B partition behavior required for a fail-safe OTA pipeline.

## Submission Format

Submit your configuration snippets, code excerpts, and architectural justification as a single Markdown or PDF report.
