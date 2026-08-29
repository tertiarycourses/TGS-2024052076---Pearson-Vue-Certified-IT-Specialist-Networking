#!/usr/bin/env python3
"""Lab 01 helper — checks the lab data is present and prints the task checklist.
Map the Network and Draft Device Configuration with AI
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-assets.csv",
]

print("Lab 01 — Map the Network and Draft Device Configuration with AI")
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
    'Confirm you are working only on the Contoso lab network and the mock data provided — never',
    'Build the device inventory: list every host and network device (staff laptops, printer, se',
    'Open the IP Calculator, enter the staff LAN block 192.168.10.0/24, and record the network ',
    'Ask your AI assistant to draft a baseline switch configuration from a plain-English requir',
    'Verify every AI-suggested line against vendor documentation and the organisational specifi',
    'Ask the AI to draft the router baseline, then correct anything that does not match your ad',
    'Assemble the final configuration record: the inventory table, the verified switch config, ',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your inventory names every device with its role, VLAN and owner; your configuration record contains a verified...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
