#!/usr/bin/env python3
"""Lab 08 helper — checks the lab data is present and prints the task checklist.
AI-Assisted Ports, DNS, DHCP and IPv6 Reporting
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

needed = [

]

print("Lab 08 — AI-Assisted Ports, DNS, DHCP and IPv6 Reporting")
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
    'Complete the well-known ports table (HTTP 80, HTTPS 443, FTP 21, SMTP 25, IMAP 143, DNS 53',
    'Run a live name-resolution command against a public site and record the command, the resol',
    'Write the name-resolution sequence: browser cache → OS resolver → DNS resolver → record re',
    'Practise IPv6 abbreviation: shorten 2001:0db8:0000:0000:0000:0000:0000:0010 to 2001:db8::1',
    'Ask a generative AI assistant to fact-check your ports table, DNS records and IPv6 abbrevi',
    'Deliberately give the AI one wrong fact (for example RDP=3388) and confirm it catches and ',
], 1):
    print(f"  [ ] Step {i}: {step}")
print()
print("Done when: Your ports, DNS and DHCP tables are correct; your live lookup returns a real address; your IPv6 abbreviation a...")
print()
print("Remember: verify every AI-suggested answer before you apply it.")
