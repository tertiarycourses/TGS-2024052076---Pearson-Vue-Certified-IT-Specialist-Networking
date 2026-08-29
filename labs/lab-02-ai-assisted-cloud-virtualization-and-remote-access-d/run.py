#!/usr/bin/env python3
"""Lab 02 helper — checks the lab data is present and prints the task checklist.
AI-Assisted Cloud, Virtualization and Remote Access Design
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [

]

print("Lab 02 — AI-Assisted Cloud, Virtualization and Remote Access Design")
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
    'Define the virtualization terms in your own words: hypervisor, virtual machine, virtual sw',
    'Draft the remote-access policy: MFA required, named accounts only, no shared admin account',
    'Draw the remote-access path: remote laptop → internet → VPN gateway → internal network → f',
    'Ask your AI assistant to red-team the policy — to act as an attacker and list how it would',
    'Resolve every gap the AI raised: add the missing control, or write a documented reason the',
    'Ask the AI to convert the finished policy into a short, plain-English briefing a non-techn',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your policy carries all six baseline controls plus every control the AI red-team surfaced (or a documented, ow...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
