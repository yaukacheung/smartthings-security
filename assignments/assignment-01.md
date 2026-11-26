# Assignment 1: IoT Threat Modeling and Hardware Reconnaissance

**Aligned Modules:** Chapters 1–3 (Weeks 1–3)

## Objective

Select one real-world consumer IoT device (such as a Wi-Fi smart plug, BLE smart lock, or IP security camera) with public FCC ID filings and produce a technical attack-surface report.

## Tasks

1. **Four-Tier Architecture Diagram:** Map the device across Perception, Network, Edge/Hub, and Cloud/Application tiers, labeling every trust boundary.
2. **FCC ID & PCB Inspection:** Cite the public FCC ID internal photographs to identify the primary SoC, external flash package, and visible unpopulated debug headers.
3. **STRIDE Analysis:** Complete a six-row STRIDE matrix mapping each threat to an OWASP IoT Top 10 weakness and a concrete mitigation.
4. **Firmware Static Triage:** Document the exact commands and indicators you would use to verify whether a vendor firmware update is compressed or encrypted.

## Submission Format

Submit a single PDF or Markdown report containing your architecture diagram, component table, STRIDE matrix, and static triage workflow.
