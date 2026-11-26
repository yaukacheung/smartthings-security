# Week 12 Lab: Device Identity, X.509, and Secure Boot

**Aligned Reading:** [Chapter 10](../../chapters/10-cryptography-and-hardware-roots-of-trust.md)  
**Companion Slides:** [Week 12 Lab Deck (PPTX)](week-12-lab.pptx)

## Learning Objectives

- Provision unique per-device X.509 certificates chained to a simulated Factory CA.
- Demonstrate why nonce reuse in AES-CTR/GCM destroys message confidentiality.
- Model a three-stage Secure Boot verification chain and compare it with TPM Measured Boot PCR extension.

## Environment & Prerequisites

- Lab VM with Python 3.9+ and `openssl`.

## Lab Tasks

### Task 1: Per-Device Identity Provisioning

1. Create a simulated Factory Root CA and issue distinct device certificates with unique serial numbers and Extended Key Usage (`clientAuth`).
2. Revoke one compromised device certificate in a Certificate Revocation List (CRL) and verify rejection.

### Task 2: Nonce Reuse & Constant-Time Audit

1. Using Python, demonstrate how XORing two ciphertexts encrypted under the same key and nonce cancels the keystream (`C1 ^ C2 = P1 ^ P2`).
2. Contrast a naive byte-by-byte tag comparison against Python's `hmac.compare_digest()` constant-time verification.

### Task 3: Secure Boot vs. Measured Boot Chain

1. Simulate a chained SHA-256 boot log (`PCR_new = SHA256(PCR_old || stage_hash)`) across Boot ROM, FSBL, Kernel, and Application stages.
2. Modify one byte in the simulated Kernel stage and confirm the resulting PCR value diverges completely.

## Verification Checklist

- Revoked device certificates fail chain verification.
- Nonce-reuse demonstration and PCR extension simulation produce verifiable outputs.
