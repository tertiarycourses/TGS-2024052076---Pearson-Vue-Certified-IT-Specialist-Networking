# Lab 04 — AI Prompt Instructions

**AI-Assisted Switch, Router and Media Selection for Access**  
AI for IT Networking (TGS-2024052076)

Use these prompts with your generative AI assistant (Claude, ChatGPT or Copilot). Adapt the placeholders to your own environment, then **verify every answer against a primary source before you apply it**.

## Prompt 1

*Context:* Ask your AI assistant to validate your media choices against distance and speed limits and to flag any run that would exceed a copper distance limit.

```text
For a small office: desktops on a 40 m run, APs on a 55 m run, a server uplink needing 10 Gbps over 30 m, and a 250 m building-to-building link — recommend the media for each and flag any that exceeds the 100 m copper limit or a speed ceiling.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

## Prompt 2

*Context:* Ask the AI to draft the access-port configuration for the staff switch and explain the STP and port-security lines; verify each line before you keep it.

```text
Draft an access-port config for staff ports (VLAN 10) with port security limiting one MAC per port and STP portfast, and explain each command. Flag anything vendor-specific.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

---

*Golden rule: AI is fast but fallible. A confident, plausible, wrong answer is the most dangerous kind — always verify before you apply.*
