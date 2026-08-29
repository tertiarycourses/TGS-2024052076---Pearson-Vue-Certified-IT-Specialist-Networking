#!/usr/bin/env python3
"""Lab 06 helper — checks the lab data is present and prints the task checklist.
AI-Assisted IPv4 Subnet Planning and Management
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-subnet-plan.csv",
]

print("Lab 06 — AI-Assisted IPv4 Subnet Planning and Management")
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
    'Read the local IP settings on your own machine (ipconfig on Windows, ip addr on Linux/macO',
    'Identify which ranges are private: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 (private), 12',
    'For each Contoso segment (staff, training Wi-Fi, server, guest, DMZ), enter the /24 into t',
    'Assemble the subnet plan table: segment, subnet, gateway, broadcast, usable range, and the',
    'Ask your AI assistant to audit the plan for overlaps, gateway addresses outside their subn',
    'Explain NAT and PAT (static NAT, dynamic NAT, PAT) and state which one lets all Contoso pr',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Every segment in your plan has a correct network, gateway, broadcast and usable range from the IP Calculator, ...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
