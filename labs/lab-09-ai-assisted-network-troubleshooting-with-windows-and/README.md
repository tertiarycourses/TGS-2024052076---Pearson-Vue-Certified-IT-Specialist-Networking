# Lab 09 — AI-Assisted Network Troubleshooting with Windows and Linux Tools

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 05:** AI-Powered Network Testing, Reliability and Compliance Validation  
**Skills mapping:** A5 — Conduct basic tests to verify reliability, using the standard tools and an AI troubleshooting copilot

## Objective

Testing a network means proving it works and diagnosing it when it does not. You follow the structured troubleshooting process, match each symptom to the right Windows or Linux tool, run the core diagnostics, and use a generative AI assistant as a copilot — pasting real command output and asking what it means and what to check next, while keeping the diagnostic judgement your own.

## What you'll build

A symptom-to-tool matrix, a set of captured command outputs, and an AI-assisted diagnosis for one injected fault.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), ping / ipconfig / tracert / nslookup / netstat / arp

![The AI assistant reading command output to name the likely cause and next step.](../images/ai-assistant.png)

*Figure 9. The AI assistant reading command output to name the likely cause and next step.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-fault.txt`](../data/contoso-fault.txt)

## Step-by-step

1. Write out the seven-step troubleshooting process: identify, gather information, form a theory, test the theory, fix, verify, document.
2. Build the symptom-to-tool matrix: cannot reach gateway → ping; wrong IP settings → ipconfig / ip addr; route unknown → tracert / traceroute; DNS suspected → nslookup / dig; connections needed → netstat; ARP issue → arp.
3. Run the core diagnostics on your own machine and capture the output: hostname, ipconfig / ip addr, ping the loopback, ping a public site, tracert to it, and an nslookup.

   ```bash
   ping www.tertiarycourses.com.sg
   ```

4. Read the provided fault scenario in the lab data (contoso-fault.txt): a user reports 'no internet'. Note the ipconfig and ping output given for the faulty machine.
5. Paste the faulty machine's output into a generative AI assistant and ask it to name the most likely cause and the single next command to confirm it.

   **AI prompt:**
   > A user has no internet. ipconfig shows IP 169.254.12.7, no default gateway. ping 127.0.0.1 succeeds, ping 8.8.8.8 fails. What is the most likely cause, and what is the one command I should run next to confirm it?

6. Confirm the AI's diagnosis against the troubleshooting process — an APIPA 169.254 address with no gateway points to DHCP failure — and write the fix and the verification step. Note where you agreed with the AI and where you would have gone further.
7. Document the case in the professional format: problem, information gathered, theory, test, fix, verification, and the tools used.

## Verify — Test it

Your symptom-to-tool matrix is correct and your captured diagnostics run cleanly. For the injected fault you reach the right diagnosis (DHCP/APIPA), state the confirming command and the fix, and your write-up follows the seven-step process. You can say where the AI helped and where your own judgement was needed.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A symptom-to-tool matrix, a set of captured command outputs, and an AI-assisted diagnosis for one injected fault.

---

*Run the helper script to check your setup:* `python3 run.py`
