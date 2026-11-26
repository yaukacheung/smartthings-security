# Week 7 Lab: LoRaWAN and Wi-Fi Provisioning Audit

**Aligned Reading:** [Chapter 6](../../chapters/06-wifi-cellular-and-lpwan-security.md)  
**Companion Slides:** [Week 7 Lab Deck (PPTX)](week-07-lab.pptx)

## Learning Objectives

- Evaluate Wi-Fi onboarding flows (SoftAP vs. Wi-Fi DPP) and verify WPA3-SAE and 802.11w PMF settings.
- Inspect LoRaWAN PHY payloads to distinguish OTAA Join-Request/Accept frames from ABP data uplinks.
- Analyze frame-counter (`FCnt`) replay and keystream reuse risks in ABP deployments.

## Environment & Prerequisites

- Lab VM with Wireshark / `tshark` and Python 3.
- Sample Wi-Fi provisioning and LoRaWAN packet captures.

## Lab Tasks

### Task 1: Wi-Fi Onboarding & Management Frame Review

1. Inspect a sample SoftAP onboarding capture to identify plaintext HTTP credential submission.
2. Verify RSN Information Elements in beacon frames for WPA3-SAE AKM suites and Management Frame Protection (`MFPR`/`MFPC`).

### Task 2: LoRaWAN OTAA vs. ABP Inspection

1. Decode LoRaWAN `MHDR`, `DevAddr`, `FCnt`, and `MIC` fields from the sample capture.
2. Identify whether `DevNonce` increments or randomizes properly during OTAA joins.

### Task 3: VLAN Segmentation Policy

1. Draft a home or campus IoT VLAN firewall rule set blocking IoT-to-LAN lateral movement while permitting required cloud/NTP egress.

## Verification Checklist

- SoftAP exposure and WPA3-SAE / 802.11w flags are verified.
- LoRaWAN key separation (`NwkSKey` vs. `AppSKey`) and OTAA anti-replay controls are documented.
