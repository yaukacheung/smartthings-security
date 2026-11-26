# Quiz 1 Study Guide (Chapters 1–3)

**Format:** Short Multiple-Choice Quiz (Week 4)  
**Coverage:** IoT Architectures, Embedded Hardware & Raspberry Pi Hardening, Firmware Static Analysis, and IoT Forensics.

## Core Topics to Review

- Four-tier IoT reference architecture (Perception, Network, Edge/Hub, Cloud), trust boundaries, STRIDE, DREAD scoring, and Attack Trees.
- MCU (bare-metal/RTOS, MPU/TrustZone-M) vs. MPU (embedded Linux) and Raspberry Pi edge testbed security models.
- Baseline Raspberry Pi OS hardening: non-default user, Ed25519 SSH keys, `ufw`, `fail2ban`, TLS Python sockets, and remediating insecure Flask GPIO controllers (`debug=True`, `0.0.0.0`, unauthenticated `GET`).
- Safe multimeter probing of `GND`, `Vcc`, `TX`, `RX`, logic-level voltage verification (1.8V vs. 3.3V), JTAG/SWD OTP fuses, and SPI/I2C flash readout.
- Hardware teardown case studies (IP cameras, Belkin WeMo UART boot logs, robotic vacuum `rpmain.axf`).
- Shannon entropy interpretation (`binwalk -E`), SquashFS/JFFS2/UBIFS unpacking, automated **Firmwalker** audits (`etc/shadow`, Unix-MD5 `$1$`, SSL/SSH keys), and embedded Linux overlay forensics.
