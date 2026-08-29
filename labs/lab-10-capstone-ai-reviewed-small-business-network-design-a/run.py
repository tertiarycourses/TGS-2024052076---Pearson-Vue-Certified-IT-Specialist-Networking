#!/usr/bin/env python3
"""Lab 10 helper — checks the lab data is present and prints the task checklist.
Capstone — AI-Reviewed Small Business Network Design and Readiness
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-subnet-plan.csv",
    "contoso-assets.csv",
]

print("Lab 10 — Capstone — AI-Reviewed Small Business Network Design and Readiness")
print("=" * 60)
ok = True
if needed:
    print("Mock data:")
    for f in needed:
        p = os.path.join(DATA, f)
        exists = os.path.exists(p)
        ok = ok and exists
        print(f"  [{'OK' if exists else '!!'}] {f}")
else:
    print("This lab needs no mock-data file — follow README.md.")
print()
print("Checklist:")
for i, step in enumerate([
    'Write the executive summary: Contoso uses segmented LANs and Wi-Fi to separate staff, lear',
    'Complete the network design canvas: business needs, WAN connection, LAN segments, wireless',
    'Validate the IP plan in the IP Calculator segment by segment and add the DHCP range for ea',
    'Draw the final topology: internet, router/firewall, managed switch, staff LAN, training Wi',
    'Write the troubleshooting runbook: confirm link, check IP/mask/gateway/DNS, ping loopback,',
    'Put the whole design through a generative AI design review — ask it to act as an assessor ',
    'Resolve every point the AI review raised, complete the certification-readiness checklist, ',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your design pack is complete and internally consistent; the IP plan validates in the IP Calculator with no ove...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
