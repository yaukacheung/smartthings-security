# Week 15 Lab: End-to-End Smart Device Hardening Capstone

**Aligned Reading:** Chapters 1–12  
**Companion Slides:** [Week 15 Lab Deck (PPTX)](week-15-lab.pptx)

## Learning Objectives

- Integrate hardware, firmware, wireless, application-protocol, cloud/OTA, telemetry, and compliance controls into a unified hardening package.
- Execute a peer-review verification checklist against your Final Project capstone architecture.
- Validate reproducible security tests before final capstone presentation.

## Environment & Prerequisites

- Isolated lab VM with all configurations and scripts developed across Weeks 1–14.

## Lab Tasks

### Task 1: Cross-Tier Architecture Verification

1. Walk through your Final Project four-tier diagram and confirm every trust boundary has an implemented control.
2. Verify no hardcoded credentials, undefanged IOCs, or unauthenticated endpoints remain in your configs.

### Task 2: Reproducible Security Control Demo

1. Re-run your hardened MQTT mTLS + ACL tests and Ed25519 OTA signature + anti-rollback tests.
2. Capture concise terminal logs confirming both authorized operations and blocked attack scenarios.

### Task 3: Capstone Briefing Dry Run

1. Review your SBOM, MUD policy, and ETSI EN 303 645 compliance table against the capstone brief.
2. Finalize your presentation slides and executive summary for Week 15 submission.

## Verification Checklist

- All four architectural tiers and required capstone deliverables are complete.
- Both positive (functional) and negative (security rejection) tests pass cleanly.
