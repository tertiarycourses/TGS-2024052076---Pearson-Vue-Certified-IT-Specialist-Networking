#!/usr/bin/env python3
"""Lab 07 helper — checks the lab data is present and prints the task checklist.
AI-Assisted Log Analysis and Status Reporting with Regex
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [
    "contoso-network.log",
]

print("Lab 07 — AI-Assisted Log Analysis and Status Reporting with Regex")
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
    'Open the mock log contoso-network.log from the lab data folder and read a few lines to und',
    'Open the Regex Generator and describe in plain English the field you want to extract — sta',
    'Build the remaining patterns the same way: the destination port, the timestamp, and the er',
    'Use the patterns to extract an evidence table from the log: for each error line, the time,',
    'Paste the evidence table into a generative AI assistant and ask it to draft a network stat',
    'Verify every figure and claim in the AI draft against your evidence table. Correct anythin',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your regex patterns correctly extract the IP, port, timestamp and error fields from the log; your evidence tab...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
