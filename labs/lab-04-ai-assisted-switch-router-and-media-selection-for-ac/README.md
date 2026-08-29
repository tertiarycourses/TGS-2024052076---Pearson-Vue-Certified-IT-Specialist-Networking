# Lab 04 — AI-Assisted Switch, Router and Media Selection for Access

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 02:** AI-Powered User Network Access and Connectivity Support  
**Skills mapping:** K2 · A2 — Select and describe the hardware and media that deliver user access, using AI to validate the choices

## Objective

User access is only as good as the switches, routers and cabling behind it. You describe the switch and router features that matter for access, compare copper, fibre and wireless media, and use a generative AI assistant to recommend and sanity-check the right media and port configuration for each part of the Contoso office — with the numbers to back the recommendation.

## What you'll build

A switch/router feature reference, a media selection per Contoso link, and an AI-validated port/media recommendation.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet

![The AI assistant validating switch/router and media choices.](../images/ai-assistant.png)

*Figure 4. The AI assistant validating switch/router and media choices.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-assets.csv`](../data/contoso-assets.csv)

## Step-by-step

1. Describe the switch features that support access: access port, trunk port, managed vs unmanaged, MAC table and Spanning Tree Protocol. State what each does for user connectivity.
2. Contrast a hub and a switch on collision and broadcast domains, and explain why a modern access layer uses managed switches.
3. Describe the router features: directly connected, static, dynamic and default routes, port forwarding, QoS and convergence.
4. Compare the media — twisted-pair copper, shielded twisted pair, fibre, wireless — on strength and concern, then recommend media for office desktops, training-room access points, the server uplink and a building-to-building link.
5. Ask your AI assistant to validate your media choices against distance and speed limits and to flag any run that would exceed a copper distance limit.

   **AI prompt:**
   > For a small office: desktops on a 40 m run, APs on a 55 m run, a server uplink needing 10 Gbps over 30 m, and a 250 m building-to-building link — recommend the media for each and flag any that exceeds the 100 m copper limit or a speed ceiling.

6. Ask the AI to draft the access-port configuration for the staff switch and explain the STP and port-security lines; verify each line before you keep it.

   **AI prompt:**
   > Draft an access-port config for staff ports (VLAN 10) with port security limiting one MAC per port and STP portfast, and explain each command. Flag anything vendor-specific.


## Verify — Test it

Your feature tables are complete; your media recommendation matches the distance and speed of each Contoso link (the 250 m link is fibre, not copper); and you can justify every choice. The AI-drafted access-port config is verified line by line before you accept it.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A switch/router feature reference, a media selection per Contoso link, and an AI-validated port/media recommendation.

---

*Run the helper script to check your setup:* `python3 run.py`
