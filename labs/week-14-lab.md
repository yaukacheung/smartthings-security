# Week 14 Lab: SBOM Generation and Global Compliance Mapping

**Aligned Reading:** [Chapter 12](../../chapters/12-iot-privacy-compliance-and-secure-lifecycle.md)  
**Companion Slides:** [Week 14 Lab Deck (PPTX)](week-14-lab.pptx)

## Learning Objectives

- Generate a structured CycloneDX/SPDX-style Software Bill of Materials (SBOM) inventory for an embedded Linux or Raspberry Pi firmware image.
- Map product security and privacy controls across **ETSI EN 303 645**, **NISTIR 8259A**, **ISO/IEC 30141**, **NIST SP 800-53**, **GDPR**, **CCPA**, **HIPAA** (for IoMT), and **EU CRA / NIS**.
- Author a machine-readable `/.well-known/security.txt` disclosure policy and graceful End-of-Life (EoL) plan.

## Environment & Prerequisites

- Lab VM or Raspberry Pi with Python 3 and an unpacked firmware filesystem (`squashfs-root/`) or Raspberry Pi package inventory.

## Lab Tasks

### Task 1: Embedded / Raspberry Pi SBOM Inventory

1. Enumerate installed packages, kernel version, BusyBox/OpenSSL versions, or Node.js/Python dependencies into a clean JSON SBOM structure (`name`, `version`, `purl`, `license`).

### Task 2: Multi-Framework Regulatory & IoMT Compliance Matrix

1. Map ten technical controls (no default passwords, signed OTA, mTLS, debug locks, Joi validation, SBOM, CVD, data minimization, ePHI encryption, audit logging) across ETSI EN 303 645, ISO/IEC 30141, NISTIR 8259A, GDPR, CCPA, HIPAA, and EU CRA.
2. Evaluate a sample vendor privacy policy for data minimization, third-party sharing, and user deletion rights.

### Task 3: Vulnerability Disclosure & End-of-Life (EoL) Plan

1. Draft a compliant `/.well-known/security.txt` file defining contact, encryption key, and expiration fields.
2. Specify graceful local-only fallback behavior for a smart home device upon cloud retirement.

## Verification Checklist

- JSON SBOM validates cleanly and enumerates core embedded binaries and libraries.
- Compliance matrix covers ETSI EN 303 645 top provisions, HIPAA ePHI safeguards, and GDPR/CCPA user rights.
