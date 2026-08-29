#!/usr/bin/env python3
"""Lab 05 helper — checks the lab data is present and prints the task checklist.
AI-Enhanced Traffic Baselining with the PCAP Analyzer
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-baseline.pcap",
]

print("Lab 05 — AI-Enhanced Traffic Baselining with the PCAP Analyzer")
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
    'Open the PCAP Analyzer in your browser and load the provided mock capture contoso-baseline',
    'Record the protocol distribution: which protocols dominate the link and in what proportion',
    'Record the top talkers and the top conversations — which hosts move the most traffic, and ',
    'Write down, from the top-talkers view alone, which one conversation you would expect to be',
    'Paste your protocol mix and top-talkers table into a generative AI assistant and ask it to',
    "Compare the AI's watch-list against your own hypothesis from step 4. Keep the items you ca",
    'Write the one-page baseline: the normal protocol mix, the normal top talkers, and the veri',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your baseline names the dominant protocols and top talkers with real numbers from the capture, and your watch-...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
