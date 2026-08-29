#!/usr/bin/env python3
"""Lab 04 helper — checks the lab data is present and prints the task checklist.
AI-Assisted Switch, Router and Media Selection for Access
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-assets.csv",
]

print("Lab 04 — AI-Assisted Switch, Router and Media Selection for Access")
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
    'Describe the switch features that support access: access port, trunk port, managed vs unma',
    'Contrast a hub and a switch on collision and broadcast domains, and explain why a modern a',
    'Describe the router features: directly connected, static, dynamic and default routes, port',
    'Compare the media — twisted-pair copper, shielded twisted pair, fibre, wireless — on stren',
    'Ask your AI assistant to validate your media choices against distance and speed limits and',
    'Ask the AI to draft the access-port configuration for the staff switch and explain the STP',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your feature tables are complete; your media recommendation matches the distance and speed of each Contoso lin...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
