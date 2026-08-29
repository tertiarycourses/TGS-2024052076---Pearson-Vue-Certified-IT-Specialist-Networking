# Lab 07 — AI-Assisted Log Analysis and Status Reporting with Regex

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 04:** AI-Assisted Network Performance Analysis and Reporting  
**Skills mapping:** K4 · A4 — Report network status against established protocols, using regex and AI to extract and summarise the evidence

## Objective

Reporting network status starts with getting the facts out of raw logs. In this lab you use the browser-based Regex Generator to build patterns that pull the IPs, ports, timestamps and error codes out of a mock network log, then hand the extracted evidence to a generative AI assistant to draft a status report against the reporting protocol — which you verify and sign.

## What you'll build

A set of verified regex patterns, an extracted evidence table, and an AI-drafted, human-verified network status report.

**Tools:** Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), mock log (contoso-network.log)

![The Regex Generator extracting IPv4 addresses from the Contoso network log.](../images/regexgenerator.png)

*Figure 7. The Regex Generator extracting IPv4 addresses from the Contoso network log.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-network.log`](../data/contoso-network.log)

## Interactive tools

- **Regex Generator** — https://alfredang.github.io/regexgenerator/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Open the mock log contoso-network.log from the lab data folder and read a few lines to understand its format (timestamp, source IP, destination IP:port, and a status/error field).
2. Open the Regex Generator and describe in plain English the field you want to extract — start with the source IPv4 address — then copy the generated pattern and test it against a sample line.
   - Open: https://alfredang.github.io/regexgenerator/
3. Build the remaining patterns the same way: the destination port, the timestamp, and the error code. Record each pattern and what it captures.
4. Use the patterns to extract an evidence table from the log: for each error line, the time, the source, the destination:port and the error. Count how many errors of each type occurred.
5. Paste the evidence table into a generative AI assistant and ask it to draft a network status report: what is happening, whether it meets the agreed protocol, and the top three items needing attention.

   **AI prompt:**
   > Here is an evidence table of errors extracted from a network log (time, source, destination:port, error). Draft a one-page network status report: overall health, whether it meets a 99% availability protocol, the top three issues, and a recommended action for each.

6. Verify every figure and claim in the AI draft against your evidence table. Correct anything the AI overstated or invented, then finalise the report as your own.

## Verify — Test it

Your regex patterns correctly extract the IP, port, timestamp and error fields from the log; your evidence table's error counts are reproducible from the patterns; and your final status report's every figure traces to the evidence. You can point to at least one number you corrected in the AI draft.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A set of verified regex patterns, an extracted evidence table, and an AI-drafted, human-verified network status report.

---

*Run the helper script to check your setup:* `python3 run.py`
