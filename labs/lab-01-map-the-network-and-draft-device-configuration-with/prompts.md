# Lab 01 — AI Prompt Instructions

**Map the Network and Draft Device Configuration with AI**  
AI for IT Networking (TGS-2024052076)

Use these prompts with your generative AI assistant (Claude, ChatGPT or Copilot). Adapt the placeholders to your own environment, then **verify every answer against a primary source before you apply it**.

## Prompt 1

*Context:* Ask your AI assistant to draft a baseline switch configuration from a plain-English requirement — hostname, management IP, VLAN 10 (staff) and VLAN 40 (guest), and one trunk port.

```text
Draft a baseline configuration for a managed switch: hostname SW-CONTOSO-01, management IP 192.168.30.10/24, VLAN 10 named STAFF, VLAN 40 named GUEST, port 1 as a trunk carrying both VLANs, ports 2-12 as access ports in VLAN 10. Explain each line.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

## Prompt 2

*Context:* Ask the AI to draft the router baseline, then correct anything that does not match your addressing plan.

```text
Draft a baseline router config with a sub-interface gateway for VLAN 10 (192.168.10.1/24), VLAN 30 (192.168.30.1/24) and VLAN 40 (192.168.40.1/24), plus a default route to 203.0.113.1. Flag anything I must set per my own environment.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

---

*Golden rule: AI is fast but fallible. A confident, plausible, wrong answer is the most dangerous kind — always verify before you apply.*
