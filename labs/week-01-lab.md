# Week 1 Lab: IoT Attack Surface Mapping

**Aligned Reading:** [Chapter 1](../../chapters/01-iot-architectures-and-threat-landscape.md)  
**Companion Slides:** [Week 1 Lab Deck (PPTX)](week-01-lab.pptx)

## Learning Objectives

- Decompose a connected smart home device into Perception, Network, Edge/Hub, and Cloud tiers.
- Identify trust boundaries and adversary profiles across local, radio, and remote vectors.
- Produce a structured six-row STRIDE matrix mapped to OWASP IoT Top 10 weaknesses.

## Environment & Prerequisites

- Isolated lab workstation with Markdown editor or diagramming tool.
- Target device architecture brief (smart door lock + Wi-Fi bridge + mobile app).

## Lab Tasks

### Task 1: Four-Tier Decomposition

1. List all hardware, radio, hub, and cloud interfaces of the target smart lock ecosystem.
2. Draw the four tiers and mark each trust boundary where authentication or physical control changes.

### Task 2: Adversary Profiling

1. Contrast remote internet, local-LAN/radio-proximity, and physical-teardown adversaries.
2. Identify which assets are exposed to each adversary profile.

### Task 3: STRIDE Threat Matrix

1. Document one concrete threat per STRIDE category.
2. Map each threat to an OWASP IoT Top 10 weakness and specify a testable engineering mitigation.

## Verification Checklist

- All four tiers and trust boundaries are explicitly labeled.
- Every STRIDE row pairs a concrete attack scenario with a specific defense.
