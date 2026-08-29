# Lab 08 — AI-Assisted Ports, DNS, DHCP and IPv6 Reporting

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 04:** AI-Assisted Network Performance Analysis and Reporting  
**Skills mapping:** K4 · A4 — Report on the protocols and services underpinning the network, using AI to check the facts

## Objective

An accurate report needs an exact vocabulary. You confirm the well-known ports, DNS record types and DHCP fields, run live name-resolution commands, cover the IPv6 concepts, and use a generative AI assistant as a fact-checker — catching the port, record-type and abbreviation mistakes that make a report wrong. You practise trusting the AI for speed but verifying it for accuracy.

## What you'll build

A verified ports/DNS/DHCP reference, a live name-resolution result, and an IPv6 abbreviation exercise checked with AI.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), nslookup / dig, IP Calculator

![The AI assistant fact-checking ports, DNS records and IPv6 abbreviations.](../images/ai-assistant.png)

*Figure 8. The AI assistant fact-checking ports, DNS records and IPv6 abbreviations.*

## Interactive tools

- **IP Calculator** — https://alfredang.github.io/ipcalculator/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Complete the well-known ports table (HTTP 80, HTTPS 443, FTP 21, SMTP 25, IMAP 143, DNS 53, RDP 3389, SSH 22) and the DNS record table (A, AAAA, MX, PTR, CNAME, SOA, SRV).
2. Run a live name-resolution command against a public site and record the command, the resolved name and the returned address.

   ```bash
   nslookup www.tertiarycourses.com.sg
   ```

3. Write the name-resolution sequence: browser cache → OS resolver → DNS resolver → record returned → browser connects. Then list the DHCP fields a client receives (address, mask, gateway, DNS, lease).
4. Practise IPv6 abbreviation: shorten 2001:0db8:0000:0000:0000:0000:0000:0010 to 2001:db8::10, and identify link-local (fe80), global unicast, multicast and loopback (::1) types.
5. Ask a generative AI assistant to fact-check your ports table, DNS records and IPv6 abbreviation, and to explain any it disagrees with.

   **AI prompt:**
   > Fact-check this list: HTTP=80, HTTPS=443, FTP=21, SMTP=25, IMAP=143, DNS=53, RDP=3389, SSH=22; DNS records A/AAAA/MX/PTR/CNAME/SOA/SRV; and the abbreviation 2001:0db8::0010 -> 2001:db8::10. Flag any error and give the correct value.

6. Deliberately give the AI one wrong fact (for example RDP=3388) and confirm it catches and corrects it — proving you can rely on it as a checker but must still verify against a primary source.

   **AI prompt:**
   > Is RDP on port 3388? Answer yes or no and give the correct port.


## Verify — Test it

Your ports, DNS and DHCP tables are correct; your live lookup returns a real address; your IPv6 abbreviation and type identifications are right; and you can show the AI both confirming a correct fact and catching a wrong one — demonstrating verify-then-trust.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A verified ports/DNS/DHCP reference, a live name-resolution result, and an IPv6 abbreviation exercise checked with AI.

---

*Run the helper script to check your setup:* `python3 run.py`
