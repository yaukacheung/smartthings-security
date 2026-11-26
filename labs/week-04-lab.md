# Week 4 Lab: QEMU Emulation and Isolated RPi Scanning

**Aligned Reading:** [Chapter 4](../../chapters/04-firmware-emulation-and-dynamic-testing.md)  
**Companion Slides:** [Week 4 Lab Deck (PPTX)](week-04-lab.pptx)

## Learning Objectives

- Execute cross-architecture ARM or MIPS embedded binaries inside a `chroot` using `qemu-user-static` and diagnose NVRAM dependencies.
- Attach `gdb-multiarch` to an emulated binary over a QEMU GDB stub.
- Perform authorized network reconnaissance (`nmap -sV -O`) and Wireshark cleartext traffic inspection against an isolated Raspberry Pi or emulated target.

## Environment & Prerequisites

- Isolated Ubuntu/Kali Linux VM (Host-Only networking) with `qemu-user-static`, `gdb-multiarch`, `nmap`, and Wireshark.
- Unpacked root filesystem from Week 3 Lab and isolated Raspberry Pi test target.

## Lab Tasks

### Task 1: QEMU User-Mode Execution & NVRAM Triage

1. Copy `/usr/bin/qemu-arm-static` (or `qemu-mipsel-static`) into `squashfs-root/usr/bin/` and execute `/bin/busybox --help` inside `chroot`.
2. Trace daemon startup with `qemu-arm-static -strace` to identify missing `libnvram.so` keys resolved via `LD_PRELOAD` shims.

### Task 2: Live Debugging via GDB Stub

1. Launch a target binary with `qemu-arm-static -g 1234` and connect using `gdb-multiarch`.
2. Set a breakpoint on `main` or `system`, inspect registers, and record the observed call path.

### Task 3: Isolated RPi Reconnaissance and Cleartext Inspection

1. On your Host-Only lab network, run `nmap -p 1-65535 <rpi-IP>` and `nmap -sV -O <rpi-IP>` to inventory open ports and banners.
2. Capture a test interaction in Wireshark filtering for `http || telnet || mqtt` and verify that no plaintext credentials or session tokens are transmitted.

## Verification Checklist

- Cross-architecture binary executes cleanly inside `chroot` and attaches to `gdb-multiarch`.
- Isolated Nmap inventory and Wireshark traffic audit confirm zero unintended open ports or cleartext leaks.
