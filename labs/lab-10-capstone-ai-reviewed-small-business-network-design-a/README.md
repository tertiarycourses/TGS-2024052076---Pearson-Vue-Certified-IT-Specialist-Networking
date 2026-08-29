# Lab 10 — Capstone — AI-Reviewed Small Business Network Design and Readiness

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 05:** AI-Powered Network Testing, Reliability and Compliance Validation  
**Skills mapping:** A5 — Validate an end-to-end network design against organisational requirements, using every tool and an AI design review

## Objective

The capstone ties the whole course together. You produce a complete small-business network design for Contoso — segments, addressing, wireless, DNS/DHCP, remote access and a troubleshooting runbook — validate the addressing with the IP Calculator, and put the whole design through a generative AI design review that hunts for the gaps before an assessor or an attacker does.

## What you'll build

A complete Contoso network design pack (summary, canvas, topology, IP plan, runbook, readiness checklist) with an AI design-review sign-off.

**Tools:** IP Calculator, PCAP Analyzer, Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), diagram tool

![The IP Calculator validating the capstone addressing plan.](../images/ipcalculator.png)

*Figure 10. The IP Calculator validating the capstone addressing plan.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-subnet-plan.csv`](../data/contoso-subnet-plan.csv)
- [`contoso-assets.csv`](../data/contoso-assets.csv)

## Interactive tools

- **IP Calculator** — https://alfredang.github.io/ipcalculator/
- **PCAP Analyzer** — https://alfredang.github.io/pcapanalyzer/
- **Regex Generator** — https://alfredang.github.io/regexgenerator/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Write the executive summary: Contoso uses segmented LANs and Wi-Fi to separate staff, learner, guest, server and public-facing services, behind a router/firewall with VLANs, DNS, DHCP and a documented troubleshooting process.
2. Complete the network design canvas: business needs, WAN connection, LAN segments, wireless networks, router/firewall role, switch requirements, IP plan, DNS/DHCP plan, remote-access plan and troubleshooting tools.
3. Validate the IP plan in the IP Calculator segment by segment and add the DHCP range for each dynamic segment; confirm no overlaps and every gateway inside its subnet.
   - Open: https://alfredang.github.io/ipcalculator/
4. Draw the final topology: internet, router/firewall, managed switch, staff LAN, training Wi-Fi, guest Wi-Fi, server VLAN, DMZ and the cloud/remote service.
5. Write the troubleshooting runbook: confirm link, check IP/mask/gateway/DNS, ping loopback, ping gateway, ping internet IP, test DNS, trace route, check firewall/VLAN rules, document.
6. Put the whole design through a generative AI design review — ask it to act as an assessor and an attacker and list the weakest points and any missing compliance evidence.

   **AI prompt:**
   > Here is a small-business network design: five segments, a router/firewall, VLANs, DNS, DHCP, remote VPN access and a troubleshooting runbook. Acting first as a WSQ assessor and then as an attacker, list the three weakest points and any missing evidence of reliability or compliance, with the fix for each.

7. Resolve every point the AI review raised, complete the certification-readiness checklist, and prepare the five-minute presentation defending the design and stating which requirement each choice satisfies.

## Verify — Test it

Your design pack is complete and internally consistent; the IP plan validates in the IP Calculator with no overlaps; every weakness the AI review raised is resolved or has an owned acceptance; and you can present the design in five minutes, mapping each choice to the organisational requirement it satisfies.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A complete Contoso network design pack (summary, canvas, topology, IP plan, runbook, readiness checklist) with an AI design-review sign-off.

---

*Run the helper script to check your setup:* `python3 run.py`
