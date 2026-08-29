# Lab 03 — AI-Assisted LAN, WAN, Wireless and Topology Design

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 02:** AI-Powered User Network Access and Connectivity Support  
**Skills mapping:** K2 · A2 — Support user network access by planning the infrastructure and topology, using AI to justify the design

## Objective

Before you can support user access you must know the shape of the network. You compare LAN, WAN and wireless options, choose a topology for the Contoso office, and use a generative AI assistant to pressure-test your design choices against cost, resilience and the access policy — then defend the final topology with the vocabulary an auditor expects.

## What you'll build

An infrastructure comparison, a chosen topology with a labelled diagram, and an AI-reviewed design justification.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net)

![The AI assistant challenging the topology and access design.](../images/ai-assistant.png)

*Figure 3. The AI assistant challenging the topology and access design.*

## Step-by-step

1. Define the infrastructure types for Contoso: LAN, WAN, wired LAN, wireless LAN, DMZ and VLAN — with a one-line Contoso example for each.
2. Compare the wireless choices: 802.11 family, WPA2 vs WPA3, WEP (legacy/weak), 802.1X enterprise auth, and the causes of interference. State which you would deploy and why.
3. Compare the four topologies — star, mesh, ring, bus — on management effort, resilience and cost, and choose one for the Contoso office.
4. Ask your AI assistant to challenge your topology choice against the requirements — uptime, budget and future growth — and to name the single biggest weakness of your choice.

   **AI prompt:**
   > I chose a star topology for a 30-user small office with one server room and guest Wi-Fi. Challenge this choice on resilience, cost and growth, and name the one weakness I must mitigate.

5. Draw the Contoso topology: internet, router/firewall, staff VLAN, training Wi-Fi VLAN, guest Wi-Fi VLAN, server VLAN and DMZ. Label each segment.
6. Ask the AI to review the diagram description for any segment that can reach a segment it should not, given the access policy.

   **AI prompt:**
   > Here is a segmented office topology: staff, training Wi-Fi, guest Wi-Fi, server VLAN and DMZ behind one router/firewall. Which segment-to-segment paths should be blocked by default, and which of mine look wrong?


## Verify — Test it

Your comparison tables are complete and correct; your topology diagram shows all required segments clearly separated; and you can defend the topology choice and name its main weakness plus the control that mitigates it. Every segment-to-segment path the AI flagged is either justified or corrected.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: An infrastructure comparison, a chosen topology with a labelled diagram, and an AI-reviewed design justification.

---

*Run the helper script to check your setup:* `python3 run.py`
