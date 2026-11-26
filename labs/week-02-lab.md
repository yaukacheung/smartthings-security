# Week 2 Lab: Raspberry Pi Hardening, GPIO, and UART Recon

**Aligned Reading:** [Chapter 2](../../chapters/02-hardware-and-embedded-security.md)  
**Companion Slides:** [Week 2 Lab Deck (PPTX)](week-02-lab.pptx)

## Learning Objectives

- Provision and harden a Raspberry Pi (RPi) edge testbed with key-based SSH, `ufw`, `fail2ban`, and OpenSSL TLS sockets.
- Control Raspberry Pi GPIO Pin 18 safely and remediate insecure Flask GPIO web controls (`debug=True`, `0.0.0.0`, unauthenticated `GET` routes).
- Apply safe multimeter probing and baud-rate calculations (`1 / t`) to identify UART and SPI flash pinouts on embedded PCBs.

## Environment & Prerequisites

- Raspberry Pi 4B/5 with Raspberry Pi OS (or Ubuntu VM), Python 3, OpenSSL, `ufw`, and `fail2ban`.
- Public FCC ID teardown photo packet and SPI flash datasheet.

## Lab Tasks

### Task 1: Baseline Raspberry Pi OS & TLS Socket Hardening

1. Enable SSH via `sudo raspi-config`, configure Ed25519 SSH key login, disable password authentication in `/etc/ssh/sshd_config`, and activate `ufw` + `fail2ban`.
2. Generate an X.509 certificate pair with OpenSSL and wrap a local Python sensor socket in `ssl.SSLContext` (TLS 1.2/1.3).

### Task 2: Hardening Raspberry Pi GPIO Web Actuation

1. Review an insecure Flask GPIO script (`GPIO.setmode(GPIO.BCM)`, `LED_PIN = 18`, `app.run(host='0.0.0.0', port=5000, debug=True)`).
2. Remediate the service by disabling `debug=True`, binding to `127.0.0.1`, switching `/led/<state>` to authenticated `POST` requests, and running under a non-root `gpio` group user.

### Task 3: Embedded PCB UART & SPI Flash Pinout Recon

1. Document the unpowered continuity test for `GND`, powered DC voltage check (`1.8V` vs. `3.3V`), and baud-rate calculation (`8.68 us` -> `115200 bps`).
2. List the eight SOIC-8 SPI pins and explain why holding the main SoC in reset prevents bus contention during `flashrom` readout.

## Verification Checklist

- `fail2ban` status is active and SSH rejects password-only authentication.
- Flask GPIO controller runs with `debug=False` on `127.0.0.1` and requires authenticated `POST`.
- Logic-level voltage verification and SPI reset safeguards are documented accurately.
