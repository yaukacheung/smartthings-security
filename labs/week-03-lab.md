# Week 3 Lab: Firmware Unpacking and Firmwalker Audit

**Aligned Reading:** [Chapter 3](../../chapters/03-firmware-extraction-and-analysis.md)  
**Companion Slides:** [Week 3 Lab Deck (PPTX)](week-03-lab.pptx)

## Learning Objectives

- Evaluate firmware binary entropy to distinguish compressed SquashFS partitions from encrypted blobs.
- Unpack an embedded Linux firmware image (such as TP-Link `TL-WR1043N` or OpenWrt) cleanly using `binwalk` and `unsquashfs`.
- Execute automated static filesystem auditing with **Firmwalker** and inspect ELF exploit mitigations.

## Environment & Prerequisites

- Ubuntu Linux VM with `binwalk`, `squashfs-tools`, `firmwalker.sh`, `file`, and `binutils` (`readelf`).
- Sample open-source router firmware image.

## Lab Tasks

### Task 1: Entropy and Signature Triage

1. Run `binwalk -E firmware.bin` and record the entropy profile across bootloader, kernel, and rootfs offsets.
2. Extract the root filesystem with `binwalk -e firmware.bin` to obtain `squashfs-root/`.

### Task 2: Automated Static Audit with Firmwalker

1. Place `firmwalker.sh` outside `squashfs-root/` and run `./firmwalker.sh squashfs-root/ firmwalker-report.txt`.
2. Inspect the report for `etc/passwd`, `etc/shadow`, Unix-MD5 `$1$` hashes, SSL `.pem`/`.crt`/`.key` files, SSH keys, `.conf` files, and web server roots (`lighttpd`, `uhttpd`).

### Task 3: ELF Binary Mitigation & Forensics Check

1. Run `file` and `readelf -lW` on `/bin/busybox` and web daemon binaries to record architecture, endianness, NX, and PIE settings.
2. Document how comparing the clean read-only SquashFS tree against a live writable overlay (`/overlay` or `/jffs`) detects unauthorized botnet droppers.

## Verification Checklist

- Root filesystem is extracted cleanly and Firmwalker output is analyzed without self-scanning.
- Credential, SSL/SSH key, and ELF mitigation findings are documented.
