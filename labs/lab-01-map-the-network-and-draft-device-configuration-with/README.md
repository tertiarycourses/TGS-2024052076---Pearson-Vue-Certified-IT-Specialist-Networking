# Lab 01 — Map the Network and Draft Device Configuration with AI

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 01:** AI-Assisted Server and Network Device Configuration  
**Skills mapping:** K1 · A1 — Carry out basic configuration of servers and devices, using AI to draft and verify the baseline against organisational specifications

## Objective

You are handed the Contoso small office and asked the first question of every configuration task: what devices are on this network, and how should each be configured? You inventory the hosts and network devices, then use a generative AI assistant to draft a documented baseline configuration for a switch and a router — and verify every AI-suggested line against the requirement before you accept it.

## What you'll build

A device inventory table and an AI-drafted, human-verified baseline configuration record for the Contoso switch and router.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), IP Calculator, spreadsheet

![The IP Calculator showing the Contoso staff subnet 192.168.10.0/24.](../images/ipcalculator.png)

*Figure 1. The IP Calculator showing the Contoso staff subnet 192.168.10.0/24.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-assets.csv`](../data/contoso-assets.csv)

## Interactive tools

- **IP Calculator** — https://alfredang.github.io/ipcalculator/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Confirm you are working only on the Contoso lab network and the mock data provided — never configure a device you do not own or manage.
2. Build the device inventory: list every host and network device (staff laptops, printer, server, switch, router, wireless AP) with its role, the VLAN it belongs to, and its owner.
3. Open the IP Calculator, enter the staff LAN block 192.168.10.0/24, and record the network address, broadcast address, usable host range and host count so your addressing is defensible.
   - Open: https://alfredang.github.io/ipcalculator/
4. Ask your AI assistant to draft a baseline switch configuration from a plain-English requirement — hostname, management IP, VLAN 10 (staff) and VLAN 40 (guest), and one trunk port.

   **AI prompt:**
   > Draft a baseline configuration for a managed switch: hostname SW-CONTOSO-01, management IP 192.168.30.10/24, VLAN 10 named STAFF, VLAN 40 named GUEST, port 1 as a trunk carrying both VLANs, ports 2-12 as access ports in VLAN 10. Explain each line.

5. Verify every AI-suggested line against vendor documentation and the organisational specification. Mark each line Verified, Corrected or Removed — you are accountable for the config, not the AI.
6. Ask the AI to draft the router baseline, then correct anything that does not match your addressing plan.

   **AI prompt:**
   > Draft a baseline router config with a sub-interface gateway for VLAN 10 (192.168.10.1/24), VLAN 30 (192.168.30.1/24) and VLAN 40 (192.168.40.1/24), plus a default route to 203.0.113.1. Flag anything I must set per my own environment.

7. Assemble the final configuration record: the inventory table, the verified switch config, the verified router config, and a one-line note for each device stating what it does and who owns it.

## Verify — Test it

Your inventory names every device with its role, VLAN and owner; your configuration record contains a verified switch and router baseline; and for at least three AI-suggested lines you can state exactly what you changed and why. No unverified AI line remains in the final config.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A device inventory table and an AI-drafted, human-verified baseline configuration record for the Contoso switch and router.

---

*Run the helper script to check your setup:* `python3 run.py`
