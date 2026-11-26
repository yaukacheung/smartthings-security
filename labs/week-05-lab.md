# Week 5 Lab: BLE Advertising and GATT Enumeration

**Aligned Reading:** [Chapter 5](../../chapters/05-short-range-wireless-ble-zigbee-zwave.md)  
**Companion Slides:** [Week 5 Lab Deck (PPTX)](week-05-lab.pptx)

## Learning Objectives

- Filter and interpret Bluetooth Low Energy (BLE) advertising packets and GATT attribute exchanges in Wireshark.
- Identify unauthenticated GATT Write characteristics exposing physical actuator controls.
- Distinguish BLE Legacy Pairing from LE Secure Connections (ECDH) in captured pairing frames.

## Environment & Prerequisites

- Lab VM with Wireshark / `tshark` and Python 3 (`bleak` reference scripts).
- Sample BLE smart-lock PCAP capture.

## Lab Tasks

### Task 1: Advertising Channel Inspection

1. Open the sample BLE PCAP in Wireshark and apply the filter `btle.advertising_header`.
2. Record the device's advertised local name, address type (public vs. random), and advertised Service UUIDs.

### Task 2: GATT Service and Characteristic Audit

1. Filter ATT traffic with `btatt` to reconstruct the GATT handle-to-UUID table.
2. Flag any characteristic accepting `Write Command` (`0x52`) or `Write Request` (`0x12`) without prior link-layer encryption.

### Task 3: Pairing Mode Security Assessment

1. Inspect the Security Manager Protocol (`btsmp`) Pairing Request and Pairing Response frames.
2. Check the `SC` (Secure Connections) and `MITM` AuthReq flags and recommend remediation for weak Legacy Pairing.

## Verification Checklist

- Advertised UUIDs and writable GATT handles are cataloged accurately.
- SMP AuthReq flags are verified against LE Secure Connections requirements.
