#!/usr/bin/env python3
"""Lab 03 helper — checks the lab data is present and prints the task checklist.
AI-Assisted LAN, WAN, Wireless and Topology Design
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [

]

print("Lab 03 — AI-Assisted LAN, WAN, Wireless and Topology Design")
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
    'Define the infrastructure types for Contoso: LAN, WAN, wired LAN, wireless LAN, DMZ and VL',
    'Compare the wireless choices: 802.11 family, WPA2 vs WPA3, WEP (legacy/weak), 802.1X enter',
    'Compare the four topologies — star, mesh, ring, bus — on management effort, resilience and',
    'Ask your AI assistant to challenge your topology choice against the requirements — uptime,',
    'Draw the Contoso topology: internet, router/firewall, staff VLAN, training Wi-Fi VLAN, gue',
    'Ask the AI to review the diagram description for any segment that can reach a segment it s',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your comparison tables are complete and correct; your topology diagram shows all required segments clearly sep...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
