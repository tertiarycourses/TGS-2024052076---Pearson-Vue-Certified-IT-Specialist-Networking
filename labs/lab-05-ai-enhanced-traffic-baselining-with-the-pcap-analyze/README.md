# Lab 05 — AI-Enhanced Traffic Baselining with the PCAP Analyzer

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 03:** AI-Enhanced Network Monitoring and Performance Management  
**Skills mapping:** K3 · A3 — Use network management tools to observe and baseline performance, using AI to interpret the capture

## Objective

You cannot manage what you have not measured. In this lab you take a packet capture of the Contoso network, open it in the browser-based PCAP Analyzer to read the protocol mix, top talkers and conversations, and then use a generative AI assistant to turn that raw picture into a plain-English performance baseline and a short watch-list of anything that looks off.

## What you'll build

A performance baseline (protocol mix, top talkers, top conversations) and an AI-generated watch-list of anomalies.

**Tools:** PCAP Analyzer, generative AI assistant (Claude / ChatGPT / Copilot), mock capture (contoso-baseline.pcap)

![The PCAP Analyzer reading the Contoso capture — protocol mix and top talkers.](../images/pcapanalyzer.png)

*Figure 5. The PCAP Analyzer reading the Contoso capture — protocol mix and top talkers.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-baseline.pcap`](../data/contoso-baseline.pcap)

## Interactive tools

- **PCAP Analyzer** — https://alfredang.github.io/pcapanalyzer/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Open the PCAP Analyzer in your browser and load the provided mock capture contoso-baseline.pcap from the lab data folder.
   - Open: https://alfredang.github.io/pcapanalyzer/
2. Record the protocol distribution: which protocols dominate the link and in what proportion. This is the first half of your baseline.
3. Record the top talkers and the top conversations — which hosts move the most traffic, and to where. This is the second half of your baseline.
4. Write down, from the top-talkers view alone, which one conversation you would expect to be abnormal, and why. A human hypothesis first is what stops you rationalising whatever the tool shows.
5. Paste your protocol mix and top-talkers table into a generative AI assistant and ask it to describe what 'normal' looks like here and to flag anything that deviates.

   **AI prompt:**
   > Here is the protocol distribution and top-talkers list from a small office packet capture. Summarise the normal pattern of life in three lines, then list any host, port or protocol that looks anomalous and say why.

6. Compare the AI's watch-list against your own hypothesis from step 4. Keep the items you can verify in the capture; discard the ones you cannot. Note at least one item the AI got wrong or could not support.
7. Write the one-page baseline: the normal protocol mix, the normal top talkers, and the verified watch-list of deviations to monitor.

## Verify — Test it

Your baseline names the dominant protocols and top talkers with real numbers from the capture, and your watch-list contains only deviations you can point to in the PCAP Analyzer. You can name at least one AI-suggested anomaly you rejected and explain why the evidence did not support it.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A performance baseline (protocol mix, top talkers, top conversations) and an AI-generated watch-list of anomalies.

---

*Run the helper script to check your setup:* `python3 run.py`
