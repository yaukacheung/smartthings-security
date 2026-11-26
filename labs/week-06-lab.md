# Week 6 Lab: IEEE 802.15.4 Frame and Key Inspection

**Aligned Reading:** [Chapter 5](../../chapters/05-short-range-wireless-ble-zigbee-zwave.md)  
**Companion Slides:** [Week 6 Lab Deck (PPTX)](week-06-lab.pptx)

## Learning Objectives

- Inspect IEEE 802.15.4 MAC headers, PAN IDs, and Zigbee NWK/APS security headers in Wireshark.
- Demonstrate why default Zigbee Home Automation link keys expose network keys during commissioning.
- Compare Zigbee 3.0 Install Codes, Z-Wave S2 DSKs, and Thread DTLS commissioning workflows.

## Environment & Prerequisites

- Lab VM with Wireshark / `tshark`.
- Sample IEEE 802.15.4 / Zigbee commissioning PCAP capture.

## Lab Tasks

### Task 1: 802.15.4 Frame Header Analysis

1. Open the sample 802.15.4 PCAP in Wireshark and filter with `wpan` and `zbee_nwk`.
2. Record the PAN ID, coordinator short address (`0x0000`), and joining device IEEE 64-bit extended address.

### Task 2: Trust Center Link Key Audit

1. Locate the `Transport Key` APS frame sent during device association.
2. Verify whether the default `ZigBeeAlliance09` key decrypts the network key transport and document the impact of key exposure.

### Task 3: Mesh Hardening Comparison

1. Contrast Zigbee 3.0 Install Codes, Z-Wave S2 security classes, and Thread PSKd commissioning.
2. Recommend a migration path for legacy smart home sensors.

## Verification Checklist

- PAN ID, device addresses, and key-transport frames are accurately identified.
- Remediation steps replace default link keys with out-of-band device-specific credentials.
