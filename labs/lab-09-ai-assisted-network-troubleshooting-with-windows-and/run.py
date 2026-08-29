#!/usr/bin/env python3
"""Lab 09 helper — checks the lab data is present and prints the task checklist.
AI-Assisted Network Troubleshooting with Windows and Linux Tools
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-fault.txt",
]

print("Lab 09 — AI-Assisted Network Troubleshooting with Windows and Linux Tools")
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
    'Write out the seven-step troubleshooting process: identify, gather information, form a the',
    'Build the symptom-to-tool matrix: cannot reach gateway → ping; wrong IP settings → ipconfi',
    'Run the core diagnostics on your own machine and capture the output: hostname, ipconfig / ',
    "Read the provided fault scenario in the lab data (contoso-fault.txt): a user reports 'no i",
    "Paste the faulty machine's output into a generative AI assistant and ask it to name the mo",
    "Confirm the AI's diagnosis against the troubleshooting process — an APIPA 169.254 address ",
    'Document the case in the professional format: problem, information gathered, theory, test,',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your symptom-to-tool matrix is correct and your captured diagnostics run cleanly. For the injected fault you r...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
