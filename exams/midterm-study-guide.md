# Midterm Exam Study Guide (Chapters 1–6)

**Format:** 60 Multiple-Choice Questions (Week 8)  
**Coverage:** Chapters 1 through 6 and Weeks 1–7 Labs.

## Domain Breakdown

1. **IoT Architectures & Threat Modeling (Ch. 1):** Four tiers, MCU vs. MPU vs. Raspberry Pi, adversary profiles, STRIDE, DREAD, Attack Trees, OWASP IoT Top 10, real-world breaches (Mirai, baby monitors, thermostats, BLE locks).
2. **Hardware, RPi GPIO & Physical Security (Ch. 2):** PCB recon, FCC ID filings, UART baud calculation (`1/t`), JTAG/SWD, SPI NOR flash, I2C EEPROM, Raspberry Pi OS/SSH/`fail2ban`/TLS/GPIO Flask hardening, Belkin WeMo & robotic vacuum teardowns, voltage glitching.
3. **Firmware Static Analysis & IoT Forensics (Ch. 3):** Acquisition paths, Shannon entropy, `binwalk`, SquashFS/JFFS2/UBIFS, **Firmwalker** automated audits, ELF mitigations (NX, PIE, RELRO, canaries), regular vs. compromised overlay forensics.
4. **Emulation & Authorized IoT Scanning (Ch. 4):** QEMU user-mode vs. full-system emulation, `LD_PRELOAD` NVRAM shims, `gdbserver`, AFL++ fuzzing, `nmap -sV -O`, Shodan exposure audits, and Wireshark cleartext detection on isolated RPi/IoT targets.
5. **Short-Range Wireless (Ch. 5):** BLE advertising/GATT, Legacy Pairing vs. LE Secure Connections (ECDH), Zigbee default link keys vs. Install Codes, Z-Wave S0 vs. S2, Thread IPv6/6LoWPAN.
6. **Wi-Fi, Cellular & LPWAN (Ch. 6):** SoftAP/SmartConfig risks vs. Wi-Fi DPP, WPA2-PSK vs. WPA3-SAE, 802.11w PMF, NB-IoT/LTE-M USIM/eUICC, LoRaWAN OTAA vs. ABP and `NwkSKey`/`AppSKey` separation.
