# Week 13 Lab: RPi Edge AI Privacy and Botnet PCAP Telemetry

**Aligned Reading:** [Chapter 11](../../chapters/11-iot-botnets-telemetry-and-incident-response.md)  
**Companion Slides:** [Week 13 Lab Deck (PPTX)](week-13-lab.pptx)

## Learning Objectives

- Evaluate a quantized **TensorFlow Lite (MobileNet)** + OpenCV edge object-detection workflow on Raspberry Pi and audit voice-command privacy trade-offs.
- Triage an IoT gateway PCAP capture using `tshark` and Wireshark to detect outbound Telnet/HTTP scanning while defanging IOCs.
- Author a volatile-first incident response playbook and RFC 8520 MUD allowlist, and identify ML intrusion-detection features.

## Environment & Prerequisites

- Isolated lab VM or Raspberry Pi with Wireshark / `tshark` and Python 3.9+ (optional: `tflite-runtime`, `opencv-python`, `scikit-learn`).

## Lab Tasks

### Task 1: Raspberry Pi Edge AI & Voice Privacy Audit

1. Inspect a Raspberry Pi `mobilenet_v1.tflite` + OpenCV camera detection loop and document why quantized local inference improves latency and domestic privacy compared to continuous cloud video streaming.
2. Review a voice-command script calling an external cloud speech API and propose an offline wake-word + local intent architecture.

### Task 2: Botnet PCAP Triage & Safe IOC Defanging

1. Run `tshark -r iot-incident.pcap -q -z conv,tcp` and filter `tcp.flags.syn == 1 and tcp.flags.ack == 0` to flag outbound scanning on ports `23`, `2323`, and `5555`.
2. Extract suspicious staging URLs and C2 domains in defanged notation (for example, `hxxp://198[.]51[.]100[.]42/bins/bot[.]mips` and `c2-node[.]example[.]invalid`).

### Task 3: Real-World Attack Mapping, Volatile Containment, MUD Policy & ML IDS Features

1. Map the observed PCAP scanning and staging behavior to at least two historical IoT attacks (such as Mirai, VPNFilter, Mozi, or Raptor Train) and specify the concrete engineering prevention control for each.
2. Document the volatile-first containment sequence (quarantine VLAN, gateway PCAP, `/proc` inspection before reboot) and author a minimal JSON MUD allowlist.
3. List five flow features (packet size, inter-arrival time, destination port, flow duration, SYN/ACK ratio) suitable for training a Random Forest or K-Means IoT IDS on TON_IoT / UNSW-NB15.

## Verification Checklist

- Edge AI privacy controls and offline voice mitigations are documented.
- All extracted PCAP IOCs are defanged and linked to packet evidence; MUD policy and IR order are verified.
