# Lab 08 — AI Prompt Instructions

**AI-Assisted Ports, DNS, DHCP and IPv6 Reporting**  
AI for IT Networking (TGS-2024052076)

Use these prompts with your generative AI assistant (Claude, ChatGPT or Copilot). Adapt the placeholders to your own environment, then **verify every answer against a primary source before you apply it**.

## Prompt 1

*Context:* Ask a generative AI assistant to fact-check your ports table, DNS records and IPv6 abbreviation, and to explain any it disagrees with.

```text
Fact-check this list: HTTP=80, HTTPS=443, FTP=21, SMTP=25, IMAP=143, DNS=53, RDP=3389, SSH=22; DNS records A/AAAA/MX/PTR/CNAME/SOA/SRV; and the abbreviation 2001:0db8::0010 -> 2001:db8::10. Flag any error and give the correct value.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

## Prompt 2

*Context:* Deliberately give the AI one wrong fact (for example RDP=3388) and confirm it catches and corrects it — proving you can rely on it as a checker but must still verify against a primary source.

```text
Is RDP on port 3388? Answer yes or no and give the correct port.
```

**Then verify:** check the AI's answer against vendor documentation, the relevant browser tool, or a live command before you rely on it.

---

*Golden rule: AI is fast but fallible. A confident, plausible, wrong answer is the most dangerous kind — always verify before you apply.*
