# AI for IT Networking — Learner Guide

**WSQ Course Code:** TGS-2024052076  |  **Conducted by:** Tertiary Infotech Academy Pte Ltd (UEN 201200696W)  |  **Version v1.0 · 29 August 2026**

## Contents

- [Introduction](#introduction)
- [Course Learning Outcomes](#course-learning-outcomes)
- [Before You Start — Environment Setup](#before-you-start--environment-setup)
- [Topic 01 — AI-Assisted Server and Network Device Configuration  (20%)](#topic-01--ai-assisted-server-and-network-device-configuration--20)
  - [Lab 1 — Map the Network and Draft Device Configuration with AI](#lab-1--map-the-network-and-draft-device-configuration-with-ai)
  - [Lab 2 — AI-Assisted Cloud, Virtualization and Remote Access Design](#lab-2--ai-assisted-cloud-virtualization-and-remote-access-design)
- [Topic 02 — AI-Powered User Network Access and Connectivity Support  (20%)](#topic-02--ai-powered-user-network-access-and-connectivity-support--20)
  - [Lab 3 — AI-Assisted LAN, WAN, Wireless and Topology Design](#lab-3--ai-assisted-lan-wan-wireless-and-topology-design)
  - [Lab 4 — AI-Assisted Switch, Router and Media Selection for Access](#lab-4--ai-assisted-switch-router-and-media-selection-for-access)
- [Topic 03 — AI-Enhanced Network Monitoring and Performance Management  (20%)](#topic-03--ai-enhanced-network-monitoring-and-performance-management--20)
  - [Lab 5 — AI-Enhanced Traffic Baselining with the PCAP Analyzer](#lab-5--ai-enhanced-traffic-baselining-with-the-pcap-analyzer)
  - [Lab 6 — AI-Assisted IPv4 Subnet Planning and Management](#lab-6--ai-assisted-ipv4-subnet-planning-and-management)
- [Topic 04 — AI-Assisted Network Performance Analysis and Reporting  (20%)](#topic-04--ai-assisted-network-performance-analysis-and-reporting--20)
  - [Lab 7 — AI-Assisted Log Analysis and Status Reporting with Regex](#lab-7--ai-assisted-log-analysis-and-status-reporting-with-regex)
  - [Lab 8 — AI-Assisted Ports, DNS, DHCP and IPv6 Reporting](#lab-8--ai-assisted-ports-dns-dhcp-and-ipv6-reporting)
- [Topic 05 — AI-Powered Network Testing, Reliability and Compliance Validation  (20%)](#topic-05--ai-powered-network-testing-reliability-and-compliance-validation--20)
  - [Lab 9 — AI-Assisted Network Troubleshooting with Windows and Linux Tools](#lab-9--ai-assisted-network-troubleshooting-with-windows-and-linux-tools)
  - [Lab 10 — Capstone — AI-Reviewed Small Business Network Design and Readiness](#lab-10--capstone--ai-reviewed-small-business-network-design-and-readiness)
- [The Networking Tools You'll Use](#the-networking-tools-youll-use)
- [Working Safely and Responsibly with AI](#working-safely-and-responsibly-with-ai)
- [Assessment Preparation](#assessment-preparation)
- [Glossary](#glossary)


## Introduction

This Learner Guide accompanies the WSQ course AI for IT Networking (TGS-2024052076), conducted by Tertiary Infotech Academy Pte Ltd. It provides detailed, step-by-step instructions for all 10 hands-on labs, organised by the five learning units of the TSC Network Configuration (ICT-DIT-2009-1.1). Every lab maps to a knowledge and ability statement and is completed using free, browser-based networking tools and a generative AI assistant as your copilot.

The theme of the course is simple: an AI assistant makes every core networking task — configuring devices, planning access, monitoring performance, reporting status and testing reliability — faster, provided you verify what it produces. In every lab you follow the same discipline: describe the task, let the AI generate a draft, verify it against a primary source (vendor documentation, the IP Calculator, a packet capture or a live command), correct anything unsupported, and only then apply it. You remain accountable for the network, not the AI.

Use this guide alongside the course slides and the lab files in the labs/ folder of the course repository. Run commands only on your own device or an instructor-provided lab environment, and never scan or configure a network you do not own or manage.


## Course Learning Outcomes

- LO1: Configure servers and devices using basic network configuration techniques, with AI assistance, in accordance with organisational specifications.
- LO2: Support user network access in accordance with organisational specifications, using AI to plan and validate connectivity.
- LO3: Operate network management and monitoring tools effectively, aided by AI, to ensure optimal network performance.
- LO4: Report network performance and status in alignment with established protocols, using AI to analyse and summarise data.
- LO5: Perform basic network tests to verify reliability and compliance, using AI to interpret results, in accordance with organisational requirements.


## Before You Start — Environment Setup

**What you need**

- A laptop running Windows or macOS, with a terminal / Command Prompt and a modern web browser.
- A generative AI assistant — Claude (claude.ai), ChatGPT (chat.openai.com) or Microsoft Copilot. Any one is fine; the lab prompts are the same for all three.
- The IP Calculator — https://alfredang.github.io/ipcalculator/ — for subnet and addressing planning.
- The PCAP Analyzer — https://alfredang.github.io/pcapanalyzer/ — to read packet captures in the browser.
- The Regex Generator — https://alfredang.github.io/regexgenerator/ — to build log-parsing patterns from plain English.
- The lab repository cloned from GitHub — the link is on your LMS course page. Each lab has its own folder with a script, a prompt-instructions PDF and mock data.

**How to work with the AI assistant**

Open your chosen assistant in a browser tab and keep it beside the tool you are using. A good prompt gives the AI a role, the exact requirement, the constraints, and an instruction to flag anything you must verify. The example below is the pattern used throughout this guide.

```bash
Role:  You are a network engineer reviewing a device configuration.
Requirement:  Draft a baseline config for <device> with <these settings>.
Constraint:  Explain each line, and flag anything vendor-specific
              or that I must set for my own environment.
```

**The verify-then-trust rule (applies to every lab)**

- Describe the task or paste the raw data (a requirement, a capture summary, a log, a command's output).
- Let the AI generate the draft — a config, a plan, a summary, a regex or a diagnosis.
- Verify every line or claim against a primary source before you rely on it.
- Correct or remove anything the AI produced that you cannot support.
- Apply the verified result, and record what you changed and why.
- Never apply an AI-suggested configuration, address or port that you have not checked — a confident, plausible, wrong answer is the most dangerous kind.

**Conventions used in every lab**

- Commands shown for Windows use Command Prompt / PowerShell; the Linux/macOS equivalent is given where it differs (e.g. ipconfig vs ip addr).
- Placeholders such as <device>, <segment> and <ip> are replaced with your own lab values.
- Each lab produces a deliverable you save in your learner folder — a table, a config record, a diagram or a report.
- The Contoso Small Office Network is the running case study; its mock data is in the labs/data/ folder.
- Where a lab uses AI, the exact prompt is given — adapt it to your environment, then verify the answer.


## Topic 01 — AI-Assisted Server and Network Device Configuration  (20%)

Network concepts · cloud & virtualization · remote access · AI configuration copilots  (K1 · A1)

**Key concepts**

- An ICT network is a layered system — Hosts, switches, routers, firewalls, wireless access points, servers and cloud edges — each with its own configuration and its own attack surface. Basic configuration means giving each device a correct, documented, vendor- and policy-compliant baseline.
- AI as a configuration copilot — A generative AI assistant drafts device configurations, explains vendor CLI syntax, converts a plain-English requirement into a config snippet, and reviews a config for errors — but you remain accountable for verifying every line against the organisational specification.
- Cloud and virtualization — Hypervisors run virtual machines; virtual switches connect them; cloud consoles manage resources. Virtualization lets you build and test a server or a network design safely before touching production hardware.
- Secure remote access — VPNs, remote desktop and cloud consoles let staff configure and manage devices from anywhere — always behind MFA, named accounts and least privilege. AI helps draft and sanity-check the remote-access policy.
- Documentation is part of configuration — A configuration that is not documented cannot be supported, audited or reproduced. AI accelerates turning raw config output into a clean, human-readable configuration record.
- Verify, never trust, AI output — AI can hallucinate a command, a port or an address. Every AI-suggested configuration is checked against vendor documentation and the organisation's standard before it is applied.


### Lab 1 — Map the Network and Draft Device Configuration with AI

Skills mapping: K1 · A1 — Carry out basic configuration of servers and devices, using AI to draft and verify the baseline against organisational specifications.

Goal: You are handed the Contoso small office and asked the first question of every configuration task: what devices are on this network, and how should each be configured? You inventory the hosts and network devices, then use a generative AI assistant to draft a documented baseline configuration for a switch and a router — and verify every AI-suggested line against the requirement before you accept it.

**What you'll build**

A device inventory table and an AI-drafted, human-verified baseline configuration record for the Contoso switch and router.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), IP Calculator, spreadsheet.)

![Figure 1. The IP Calculator showing the Contoso staff subnet 192.168.10.0/24 — network, broadcast, host range and mask used to scope the device configuration.](labs/images/ipcalculator.png)

*Figure 1. The IP Calculator showing the Contoso staff subnet 192.168.10.0/24 — network, broadcast, host range and mask used to scope the device configuration.*

**Step-by-step**

1. Confirm you are working only on the Contoso lab network and the mock data provided — never configure a device you do not own or manage.
2. Build the device inventory: list every host and network device (staff laptops, printer, server, switch, router, wireless AP) with its role, the VLAN it belongs to, and its owner.
3. Open the IP Calculator, enter the staff LAN block 192.168.10.0/24, and record the network address, broadcast address, usable host range and host count so your addressing is defensible.

   ```bash
   https://alfredang.github.io/ipcalculator/
   ```

4. Ask your AI assistant to draft a baseline switch configuration from a plain-English requirement — hostname, management IP, VLAN 10 (staff) and VLAN 40 (guest), and one trunk port.

   ```bash
   Prompt: 'Draft a baseline configuration for a managed switch: hostname SW-CONTOSO-01, management IP 192.168.30.10/24, VLAN 10 named STAFF, VLAN 40 named GUEST, port 1 as a trunk carrying both VLANs, ports 2-12 as access ports in VLAN 10. Explain each line.'
   ```

5. Verify every AI-suggested line against vendor documentation and the organisational specification. Mark each line Verified, Corrected or Removed — you are accountable for the config, not the AI.
6. Ask the AI to draft the router baseline, then correct anything that does not match your addressing plan.

   ```bash
   Prompt: 'Draft a baseline router config with a sub-interface gateway for VLAN 10 (192.168.10.1/24), VLAN 30 (192.168.30.1/24) and VLAN 40 (192.168.40.1/24), plus a default route to 203.0.113.1. Flag anything I must set per my own environment.'
   ```

7. Assemble the final configuration record: the inventory table, the verified switch config, the verified router config, and a one-line note for each device stating what it does and who owns it.

**Verify — Test it**

Your inventory names every device with its role, VLAN and owner; your configuration record contains a verified switch and router baseline; and for at least three AI-suggested lines you can state exactly what you changed and why. No unverified AI line remains in the final config.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-01-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


### Lab 2 — AI-Assisted Cloud, Virtualization and Remote Access Design

Skills mapping: K1 · A1 — Configure remote and virtualized access to servers and devices, using AI to draft and stress-test the policy.

Goal: Contoso wants staff and admins to configure and manage devices from anywhere, safely. You define the virtualization and cloud concepts, design a secure remote-access policy, and use a generative AI assistant to red-team that policy — asking it to find the ways an attacker or a careless user could abuse it — then close every gap it finds.

**What you'll build**

A remote-access policy, a remote-access diagram, and an AI red-team review with every gap resolved.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net).)

![Figure 2. The generative AI assistant drafting a device configuration, with the mandatory verify-before-you-apply step highlighted.](labs/images/ai-assistant.png)

*Figure 2. The generative AI assistant drafting a device configuration, with the mandatory verify-before-you-apply step highlighted.*

**Step-by-step**

1. Define the virtualization terms in your own words: hypervisor, virtual machine, virtual switch, host and guest. State one reason Contoso would move a test server to a VM.
2. Draft the remote-access policy: MFA required, named accounts only, no shared admin accounts, remote desktop reachable only through the VPN, access logs reviewed, access removed when no longer needed.
3. Draw the remote-access path: remote laptop → internet → VPN gateway → internal network → file server or admin workstation. Mark where MFA and logging apply.
4. Ask your AI assistant to red-team the policy — to act as an attacker and list how it would still get in, and where a legitimate user could accidentally weaken it.

   ```bash
   Prompt: 'Here is a remote-access policy for a small office. Acting as an attacker, list five ways you would still gain unauthorised access or abuse it, and for each name the control I am missing.'
   ```

5. Resolve every gap the AI raised: add the missing control, or write a documented reason the risk is accepted. An accepted risk needs a named owner.
6. Ask the AI to convert the finished policy into a short, plain-English briefing a non-technical manager can approve.

   ```bash
   Prompt: 'Rewrite this remote-access policy as a six-line summary a non-technical manager can read and approve, keeping every control.'
   ```


**Verify — Test it**

Your policy carries all six baseline controls plus every control the AI red-team surfaced (or a documented, owned acceptance). Your diagram shows the VPN as the only path to remote desktop, and you can explain in one sentence why each control is present.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-02-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


## Topic 02 — AI-Powered User Network Access and Connectivity Support  (20%)

LANs · WANs · wireless · topologies · VLAN/subnet planning with AI  (K2 · A2)

**Key concepts**

- Supporting user network access — Users need reliable, secure access to the resources their role requires — and nothing more. Supporting access means planning the segments, addressing and wireless coverage, then troubleshooting when a user cannot connect.
- LAN, WAN and wireless — A LAN connects one site; a WAN links sites over distance; wireless (802.11, WPA2/WPA3, 802.1X) extends the LAN without cables. Each has different performance, security and interference characteristics.
- Segmentation with VLANs and subnets — Separate staff, guests, servers and public services into their own VLANs and subnets so a problem or a compromise in one does not spread. Segmentation is the backbone of both access control and troubleshooting.
- AI-assisted subnet and VLAN planning — The IP Calculator carves a CIDR block into per-segment subnets; a generative AI assistant proposes a VLAN and addressing scheme from a plain-English requirement and explains why each choice supports the access policy.
- Topologies — Star, mesh, ring and bus each trade off cost, resilience and complexity. The star is the practical default for a small office; mesh adds redundancy where uptime matters.
- Access follows a written policy — Who may reach what is a business decision recorded as firewall and VLAN rules. AI helps translate the policy into concrete rules and checks the rules for gaps or contradictions.


### Lab 3 — AI-Assisted LAN, WAN, Wireless and Topology Design

Skills mapping: K2 · A2 — Support user network access by planning the infrastructure and topology, using AI to justify the design.

Goal: Before you can support user access you must know the shape of the network. You compare LAN, WAN and wireless options, choose a topology for the Contoso office, and use a generative AI assistant to pressure-test your design choices against cost, resilience and the access policy — then defend the final topology with the vocabulary an auditor expects.

**What you'll build**

An infrastructure comparison, a chosen topology with a labelled diagram, and an AI-reviewed design justification.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net).)

![Figure 3. The generative AI assistant used to challenge and justify the topology and access design before it is finalised.](labs/images/ai-assistant.png)

*Figure 3. The generative AI assistant used to challenge and justify the topology and access design before it is finalised.*

**Step-by-step**

1. Define the infrastructure types for Contoso: LAN, WAN, wired LAN, wireless LAN, DMZ and VLAN — with a one-line Contoso example for each.
2. Compare the wireless choices: 802.11 family, WPA2 vs WPA3, WEP (legacy/weak), 802.1X enterprise auth, and the causes of interference. State which you would deploy and why.
3. Compare the four topologies — star, mesh, ring, bus — on management effort, resilience and cost, and choose one for the Contoso office.
4. Ask your AI assistant to challenge your topology choice against the requirements — uptime, budget and future growth — and to name the single biggest weakness of your choice.

   ```bash
   Prompt: 'I chose a star topology for a 30-user small office with one server room and guest Wi-Fi. Challenge this choice on resilience, cost and growth, and name the one weakness I must mitigate.'
   ```

5. Draw the Contoso topology: internet, router/firewall, staff VLAN, training Wi-Fi VLAN, guest Wi-Fi VLAN, server VLAN and DMZ. Label each segment.
6. Ask the AI to review the diagram description for any segment that can reach a segment it should not, given the access policy.

   ```bash
   Prompt: 'Here is a segmented office topology: staff, training Wi-Fi, guest Wi-Fi, server VLAN and DMZ behind one router/firewall. Which segment-to-segment paths should be blocked by default, and which of mine look wrong?'
   ```


**Verify — Test it**

Your comparison tables are complete and correct; your topology diagram shows all required segments clearly separated; and you can defend the topology choice and name its main weakness plus the control that mitigates it. Every segment-to-segment path the AI flagged is either justified or corrected.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-03-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


### Lab 4 — AI-Assisted Switch, Router and Media Selection for Access

Skills mapping: K2 · A2 — Select and describe the hardware and media that deliver user access, using AI to validate the choices.

Goal: User access is only as good as the switches, routers and cabling behind it. You describe the switch and router features that matter for access, compare copper, fibre and wireless media, and use a generative AI assistant to recommend and sanity-check the right media and port configuration for each part of the Contoso office — with the numbers to back the recommendation.

**What you'll build**

A switch/router feature reference, a media selection per Contoso link, and an AI-validated port/media recommendation.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet.)

![Figure 4. The generative AI assistant validating switch/router and media choices against distance and speed limits.](labs/images/ai-assistant.png)

*Figure 4. The generative AI assistant validating switch/router and media choices against distance and speed limits.*

**Step-by-step**

1. Describe the switch features that support access: access port, trunk port, managed vs unmanaged, MAC table and Spanning Tree Protocol. State what each does for user connectivity.
2. Contrast a hub and a switch on collision and broadcast domains, and explain why a modern access layer uses managed switches.
3. Describe the router features: directly connected, static, dynamic and default routes, port forwarding, QoS and convergence.
4. Compare the media — twisted-pair copper, shielded twisted pair, fibre, wireless — on strength and concern, then recommend media for office desktops, training-room access points, the server uplink and a building-to-building link.
5. Ask your AI assistant to validate your media choices against distance and speed limits and to flag any run that would exceed a copper distance limit.

   ```bash
   Prompt: 'For a small office: desktops on a 40 m run, APs on a 55 m run, a server uplink needing 10 Gbps over 30 m, and a 250 m building-to-building link — recommend the media for each and flag any that exceeds the 100 m copper limit or a speed ceiling.'
   ```

6. Ask the AI to draft the access-port configuration for the staff switch and explain the STP and port-security lines; verify each line before you keep it.

   ```bash
   Prompt: 'Draft an access-port config for staff ports (VLAN 10) with port security limiting one MAC per port and STP portfast, and explain each command. Flag anything vendor-specific.'
   ```


**Verify — Test it**

Your feature tables are complete; your media recommendation matches the distance and speed of each Contoso link (the 250 m link is fibre, not copper); and you can justify every choice. The AI-drafted access-port config is verified line by line before you accept it.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-04-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


## Topic 03 — AI-Enhanced Network Monitoring and Performance Management  (20%)

Switches · routers · physical media · IPv4/subnetting · AI monitoring & baselining  (K3 · A3)

**Key concepts**

- Network management tools — Switch and router CLIs, monitoring dashboards, packet analysers and IP planning tools let you observe, measure and manage a network's performance and health.
- Switches, routers and media — Switches move frames inside a segment and learn MAC addresses; routers move packets between segments and choose paths. Copper, fibre and wireless media each set a ceiling on speed and distance.
- IPv4 addressing and subnetting — Every managed network needs a correct, non-overlapping addressing plan. The IP Calculator gives the network, broadcast, usable-host range and host count for any CIDR block so the plan is defensible.
- Baselining normal performance — You cannot manage what you have not measured. A baseline of normal latency, throughput and traffic mix is what lets you recognise a problem the moment performance drifts from it.
- AI-enhanced monitoring — AI reads a packet capture or a metrics feed, summarises the protocol mix and top talkers, and flags what deviates from the baseline — turning raw monitoring data into a short, prioritised watch-list.
- PCAP Analyzer in the browser — The PCAP Analyzer opens a capture and reports protocol distribution, top talkers and conversations without installing anything — the fastest way to answer 'what is actually on this link right now?'


### Lab 5 — AI-Enhanced Traffic Baselining with the PCAP Analyzer

Skills mapping: K3 · A3 — Use network management tools to observe and baseline performance, using AI to interpret the capture.

Goal: You cannot manage what you have not measured. In this lab you take a packet capture of the Contoso network, open it in the browser-based PCAP Analyzer to read the protocol mix, top talkers and conversations, and then use a generative AI assistant to turn that raw picture into a plain-English performance baseline and a short watch-list of anything that looks off.

**What you'll build**

A performance baseline (protocol mix, top talkers, top conversations) and an AI-generated watch-list of anomalies.   (Tools: PCAP Analyzer, generative AI assistant (Claude / ChatGPT / Copilot), mock capture (contoso-baseline.pcap).)

![Figure 5. The PCAP Analyzer reading the Contoso capture — protocol mix, top talkers and conversations that form the performance baseline.](labs/images/pcapanalyzer.png)

*Figure 5. The PCAP Analyzer reading the Contoso capture — protocol mix, top talkers and conversations that form the performance baseline.*

**Step-by-step**

1. Open the PCAP Analyzer in your browser and load the provided mock capture contoso-baseline.pcap from the lab data folder.

   ```bash
   https://alfredang.github.io/pcapanalyzer/
   ```

2. Record the protocol distribution: which protocols dominate the link and in what proportion. This is the first half of your baseline.
3. Record the top talkers and the top conversations — which hosts move the most traffic, and to where. This is the second half of your baseline.
4. Write down, from the top-talkers view alone, which one conversation you would expect to be abnormal, and why. A human hypothesis first is what stops you rationalising whatever the tool shows.
5. Paste your protocol mix and top-talkers table into a generative AI assistant and ask it to describe what 'normal' looks like here and to flag anything that deviates.

   ```bash
   Prompt: 'Here is the protocol distribution and top-talkers list from a small office packet capture. Summarise the normal pattern of life in three lines, then list any host, port or protocol that looks anomalous and say why.'
   ```

6. Compare the AI's watch-list against your own hypothesis from step 4. Keep the items you can verify in the capture; discard the ones you cannot. Note at least one item the AI got wrong or could not support.
7. Write the one-page baseline: the normal protocol mix, the normal top talkers, and the verified watch-list of deviations to monitor.

**Verify — Test it**

Your baseline names the dominant protocols and top talkers with real numbers from the capture, and your watch-list contains only deviations you can point to in the PCAP Analyzer. You can name at least one AI-suggested anomaly you rejected and explain why the evidence did not support it.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-05-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


### Lab 6 — AI-Assisted IPv4 Subnet Planning and Management

Skills mapping: K3 · A3 — Plan and manage the addressing of a network, using the IP Calculator and AI to verify the plan.

Goal: A managed network needs a correct, non-overlapping addressing plan. You use the IP Calculator to carve the Contoso address space into per-segment subnets, explain private addressing and NAT, and use a generative AI assistant to check the plan for overlaps, wasted space and gateway mistakes — the errors that quietly break user access weeks later.

**What you'll build**

A verified Contoso subnet plan with per-segment network, gateway, broadcast and host range, plus a NAT/PAT explanation.   (Tools: IP Calculator, generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet.)

![Figure 6. The IP Calculator used to carve and validate each Contoso segment's subnet, gateway, broadcast and host range.](labs/images/ipcalculator.png)

*Figure 6. The IP Calculator used to carve and validate each Contoso segment's subnet, gateway, broadcast and host range.*

**Step-by-step**

1. Read the local IP settings on your own machine (ipconfig on Windows, ip addr on Linux/macOS) and record the IPv4 address, mask/prefix, default gateway and DNS server.

   ```bash
   ipconfig
   ```

2. Identify which ranges are private: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 (private), 127.0.0.0/8 (loopback), 8.8.8.8 (public). State why private addressing needs NAT to reach the internet.
3. For each Contoso segment (staff, training Wi-Fi, server, guest, DMZ), enter the /24 into the IP Calculator and record the network address, usable host range, broadcast address and host count.

   ```bash
   https://alfredang.github.io/ipcalculator/
   ```

4. Assemble the subnet plan table: segment, subnet, gateway, broadcast, usable range, and the DHCP pool where one applies.
5. Ask your AI assistant to audit the plan for overlaps, gateway addresses outside their subnet, and any segment too small for its device count.

   ```bash
   Prompt: 'Here is a five-segment /24 IPv4 addressing plan for a small office. Check for overlapping ranges, any gateway that is not inside its own subnet, and any subnet too small for its stated host count. List each issue and the fix.'
   ```

6. Explain NAT and PAT (static NAT, dynamic NAT, PAT) and state which one lets all Contoso private hosts share the single public IP. Verify the AI's explanation against your own understanding.

**Verify — Test it**

Every segment in your plan has a correct network, gateway, broadcast and usable range from the IP Calculator, with no overlaps and every gateway inside its subnet. You can explain why PAT is what lets the office share one public address, and you resolved every issue the AI audit raised.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-06-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


## Topic 04 — AI-Assisted Network Performance Analysis and Reporting  (20%)

OSI/TCP-IP models · ports · DNS/DHCP/NAT · IPv6 · AI log & report analysis  (K4 · A4)

**Key concepts**

- Reporting network status — A network report states what is happening, whether it meets the agreed protocol/standard, and what needs attention — in language the audience can act on. This is the A4 deliverable.
- The OSI and TCP/IP models — The seven OSI layers and the four TCP/IP layers give a shared vocabulary for describing where a problem sits and how data is encapsulated as it crosses the stack.
- Ports, DNS, DHCP and NAT — Well-known ports identify services; DNS resolves names to addresses; DHCP hands out addresses; NAT lets many private hosts share one public address. Reporting on any of these needs the vocabulary to be exact.
- IPv6 concepts — IPv6 replaces the 32-bit address with a 128-bit one, drops broadcast, and introduces link-local and global-unicast types. Dual stack is the practical transition path.
- AI-assisted log and report analysis — A generative AI assistant reads a raw log or a metrics table, extracts the signal, drafts a status summary against the reporting protocol, and proposes the recommended actions — which you verify before you sign the report.
- Regex Generator for log parsing — The Regex Generator builds a regular expression from a plain-English description of a log line, so you can extract IPs, ports, timestamps and error codes from raw logs quickly and correctly.


### Lab 7 — AI-Assisted Log Analysis and Status Reporting with Regex

Skills mapping: K4 · A4 — Report network status against established protocols, using regex and AI to extract and summarise the evidence.

Goal: Reporting network status starts with getting the facts out of raw logs. In this lab you use the browser-based Regex Generator to build patterns that pull the IPs, ports, timestamps and error codes out of a mock network log, then hand the extracted evidence to a generative AI assistant to draft a status report against the reporting protocol — which you verify and sign.

**What you'll build**

A set of verified regex patterns, an extracted evidence table, and an AI-drafted, human-verified network status report.   (Tools: Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), mock log (contoso-network.log).)

![Figure 7. The Regex Generator extracting IPv4 addresses from Contoso network-log lines — the evidence for the status report.](labs/images/regexgenerator.png)

*Figure 7. The Regex Generator extracting IPv4 addresses from Contoso network-log lines — the evidence for the status report.*

**Step-by-step**

1. Open the mock log contoso-network.log from the lab data folder and read a few lines to understand its format (timestamp, source IP, destination IP:port, and a status/error field).
2. Open the Regex Generator and describe in plain English the field you want to extract — start with the source IPv4 address — then copy the generated pattern and test it against a sample line.

   ```bash
   https://alfredang.github.io/regexgenerator/
   ```

3. Build the remaining patterns the same way: the destination port, the timestamp, and the error code. Record each pattern and what it captures.
4. Use the patterns to extract an evidence table from the log: for each error line, the time, the source, the destination:port and the error. Count how many errors of each type occurred.
5. Paste the evidence table into a generative AI assistant and ask it to draft a network status report: what is happening, whether it meets the agreed protocol, and the top three items needing attention.

   ```bash
   Prompt: 'Here is an evidence table of errors extracted from a network log (time, source, destination:port, error). Draft a one-page network status report: overall health, whether it meets a 99% availability protocol, the top three issues, and a recommended action for each.'
   ```

6. Verify every figure and claim in the AI draft against your evidence table. Correct anything the AI overstated or invented, then finalise the report as your own.

**Verify — Test it**

Your regex patterns correctly extract the IP, port, timestamp and error fields from the log; your evidence table's error counts are reproducible from the patterns; and your final status report's every figure traces to the evidence. You can point to at least one number you corrected in the AI draft.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-07-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


### Lab 8 — AI-Assisted Ports, DNS, DHCP and IPv6 Reporting

Skills mapping: K4 · A4 — Report on the protocols and services underpinning the network, using AI to check the facts.

Goal: An accurate report needs an exact vocabulary. You confirm the well-known ports, DNS record types and DHCP fields, run live name-resolution commands, cover the IPv6 concepts, and use a generative AI assistant as a fact-checker — catching the port, record-type and abbreviation mistakes that make a report wrong. You practise trusting the AI for speed but verifying it for accuracy.

**What you'll build**

A verified ports/DNS/DHCP reference, a live name-resolution result, and an IPv6 abbreviation exercise checked with AI.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), nslookup / dig, IP Calculator.)

![Figure 8. The generative AI assistant fact-checking the ports, DNS records and IPv6 abbreviations before they go into a report.](labs/images/ai-assistant.png)

*Figure 8. The generative AI assistant fact-checking the ports, DNS records and IPv6 abbreviations before they go into a report.*

**Step-by-step**

1. Complete the well-known ports table (HTTP 80, HTTPS 443, FTP 21, SMTP 25, IMAP 143, DNS 53, RDP 3389, SSH 22) and the DNS record table (A, AAAA, MX, PTR, CNAME, SOA, SRV).
2. Run a live name-resolution command against a public site and record the command, the resolved name and the returned address.

   ```bash
   nslookup www.tertiarycourses.com.sg
   ```

3. Write the name-resolution sequence: browser cache → OS resolver → DNS resolver → record returned → browser connects. Then list the DHCP fields a client receives (address, mask, gateway, DNS, lease).
4. Practise IPv6 abbreviation: shorten 2001:0db8:0000:0000:0000:0000:0000:0010 to 2001:db8::10, and identify link-local (fe80), global unicast, multicast and loopback (::1) types.
5. Ask a generative AI assistant to fact-check your ports table, DNS records and IPv6 abbreviation, and to explain any it disagrees with.

   ```bash
   Prompt: 'Fact-check this list: HTTP=80, HTTPS=443, FTP=21, SMTP=25, IMAP=143, DNS=53, RDP=3389, SSH=22; DNS records A/AAAA/MX/PTR/CNAME/SOA/SRV; and the abbreviation 2001:0db8::0010 -> 2001:db8::10. Flag any error and give the correct value.'
   ```

6. Deliberately give the AI one wrong fact (for example RDP=3388) and confirm it catches and corrects it — proving you can rely on it as a checker but must still verify against a primary source.

   ```bash
   Prompt: 'Is RDP on port 3388? Answer yes or no and give the correct port.'
   ```


**Verify — Test it**

Your ports, DNS and DHCP tables are correct; your live lookup returns a real address; your IPv6 abbreviation and type identifications are right; and you can show the AI both confirming a correct fact and catching a wrong one — demonstrating verify-then-trust.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-08-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


## Topic 05 — AI-Powered Network Testing, Reliability and Compliance Validation  (20%)

Troubleshooting process · Windows/Linux tools · capstone design · AI-assisted validation  (A5)

**Key concepts**

- Testing for reliability and compliance — Basic network tests confirm the network actually meets the organisation's requirements — connectivity, name resolution, path and performance — and document that it does. This is the A5 deliverable.
- A structured troubleshooting process — Identify the problem, gather information, form a theory, test it, fix, verify and document. AI helps at each step by suggesting the likely cause and the next command from the symptom you describe.
- Windows and Linux tools — ping, ipconfig/ip addr, tracert/traceroute, nslookup/dig, netstat and arp are the core diagnostics. Each tool answers a specific question, and matching the tool to the symptom is half the skill.
- AI as a troubleshooting copilot — Paste a command's output into a generative AI assistant and it explains what the result means, whether it is normal, and what to check next — accelerating diagnosis without removing your judgement.
- Capstone: an end-to-end design — A small-business network design ties every topic together: segments, addressing, wireless, DNS/DHCP, remote access and a troubleshooting runbook — validated with the tools and an AI review.
- Compliance is evidence, not opinion — 'The network works' is an anecdote; a documented test result against a stated requirement is evidence. Every validation step produces a recorded artefact.


### Lab 9 — AI-Assisted Network Troubleshooting with Windows and Linux Tools

Skills mapping: A5 — Conduct basic tests to verify reliability, using the standard tools and an AI troubleshooting copilot.

Goal: Testing a network means proving it works and diagnosing it when it does not. You follow the structured troubleshooting process, match each symptom to the right Windows or Linux tool, run the core diagnostics, and use a generative AI assistant as a copilot — pasting real command output and asking what it means and what to check next, while keeping the diagnostic judgement your own.

**What you'll build**

A symptom-to-tool matrix, a set of captured command outputs, and an AI-assisted diagnosis for one injected fault.   (Tools: Generative AI assistant (Claude / ChatGPT / Copilot), ping / ipconfig / tracert / nslookup / netstat / arp.)

![Figure 9. The generative AI assistant reading command output to name the likely cause and the next troubleshooting step.](labs/images/ai-assistant.png)

*Figure 9. The generative AI assistant reading command output to name the likely cause and the next troubleshooting step.*

**Step-by-step**

1. Write out the seven-step troubleshooting process: identify, gather information, form a theory, test the theory, fix, verify, document.
2. Build the symptom-to-tool matrix: cannot reach gateway → ping; wrong IP settings → ipconfig / ip addr; route unknown → tracert / traceroute; DNS suspected → nslookup / dig; connections needed → netstat; ARP issue → arp.
3. Run the core diagnostics on your own machine and capture the output: hostname, ipconfig / ip addr, ping the loopback, ping a public site, tracert to it, and an nslookup.

   ```bash
   ping www.tertiarycourses.com.sg
   ```

4. Read the provided fault scenario in the lab data (contoso-fault.txt): a user reports 'no internet'. Note the ipconfig and ping output given for the faulty machine.
5. Paste the faulty machine's output into a generative AI assistant and ask it to name the most likely cause and the single next command to confirm it.

   ```bash
   Prompt: 'A user has no internet. ipconfig shows IP 169.254.12.7, no default gateway. ping 127.0.0.1 succeeds, ping 8.8.8.8 fails. What is the most likely cause, and what is the one command I should run next to confirm it?'
   ```

6. Confirm the AI's diagnosis against the troubleshooting process — an APIPA 169.254 address with no gateway points to DHCP failure — and write the fix and the verification step. Note where you agreed with the AI and where you would have gone further.
7. Document the case in the professional format: problem, information gathered, theory, test, fix, verification, and the tools used.

**Verify — Test it**

Your symptom-to-tool matrix is correct and your captured diagnostics run cleanly. For the injected fault you reach the right diagnosis (DHCP/APIPA), state the confirming command and the fix, and your write-up follows the seven-step process. You can say where the AI helped and where your own judgement was needed.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-09-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


### Lab 10 — Capstone — AI-Reviewed Small Business Network Design and Readiness

Skills mapping: A5 — Validate an end-to-end network design against organisational requirements, using every tool and an AI design review.

Goal: The capstone ties the whole course together. You produce a complete small-business network design for Contoso — segments, addressing, wireless, DNS/DHCP, remote access and a troubleshooting runbook — validate the addressing with the IP Calculator, and put the whole design through a generative AI design review that hunts for the gaps before an assessor or an attacker does.

**What you'll build**

A complete Contoso network design pack (summary, canvas, topology, IP plan, runbook, readiness checklist) with an AI design-review sign-off.   (Tools: IP Calculator, PCAP Analyzer, Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), diagram tool.)

![Figure 10. The IP Calculator validating the capstone addressing plan segment by segment, with no overlaps and every gateway inside its subnet.](labs/images/ipcalculator.png)

*Figure 10. The IP Calculator validating the capstone addressing plan segment by segment, with no overlaps and every gateway inside its subnet.*

**Step-by-step**

1. Write the executive summary: Contoso uses segmented LANs and Wi-Fi to separate staff, learner, guest, server and public-facing services, behind a router/firewall with VLANs, DNS, DHCP and a documented troubleshooting process.
2. Complete the network design canvas: business needs, WAN connection, LAN segments, wireless networks, router/firewall role, switch requirements, IP plan, DNS/DHCP plan, remote-access plan and troubleshooting tools.
3. Validate the IP plan in the IP Calculator segment by segment and add the DHCP range for each dynamic segment; confirm no overlaps and every gateway inside its subnet.

   ```bash
   https://alfredang.github.io/ipcalculator/
   ```

4. Draw the final topology: internet, router/firewall, managed switch, staff LAN, training Wi-Fi, guest Wi-Fi, server VLAN, DMZ and the cloud/remote service.
5. Write the troubleshooting runbook: confirm link, check IP/mask/gateway/DNS, ping loopback, ping gateway, ping internet IP, test DNS, trace route, check firewall/VLAN rules, document.
6. Put the whole design through a generative AI design review — ask it to act as an assessor and an attacker and list the weakest points and any missing compliance evidence.

   ```bash
   Prompt: 'Here is a small-business network design: five segments, a router/firewall, VLANs, DNS, DHCP, remote VPN access and a troubleshooting runbook. Acting first as a WSQ assessor and then as an attacker, list the three weakest points and any missing evidence of reliability or compliance, with the fix for each.'
   ```

7. Resolve every point the AI review raised, complete the certification-readiness checklist, and prepare the five-minute presentation defending the design and stating which requirement each choice satisfies.

**Verify — Test it**

Your design pack is complete and internally consistent; the IP plan validates in the IP Calculator with no overlaps; every weakness the AI review raised is resolved or has an owned acceptance; and you can present the design in five minutes, mapping each choice to the organisational requirement it satisfies.

> **Note:** The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-10-*/. Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.

---


## The Networking Tools You'll Use

Three free, browser-based tools give you ground truth in the labs. The AI assistant then interprets, plans and reports on top of what the tools show — the tool supplies the facts, the AI supplies the synthesis, and you supply the judgement.

**IP Calculator — https://alfredang.github.io/ipcalculator/**

- Enter any CIDR block (for example 192.168.10.0/24) and read the network address, broadcast address, usable host range, host count and subnet mask.
- Used in Labs 1, 3, 6 and 10 to carve the Contoso address space into per-segment subnets and to validate that no ranges overlap and every gateway sits inside its subnet.
- The output is the authoritative check against any addressing plan an AI assistant proposes.

**PCAP Analyzer — https://alfredang.github.io/pcapanalyzer/**

- Load a packet capture (.pcap / .pcapng) entirely in the browser — nothing is uploaded to a server.
- Reads the protocol distribution, the top talkers and the conversations, so you can answer 'what is actually on this link?' in seconds.
- Used in Lab 5 to baseline normal traffic; its summary is what you hand to the AI assistant to flag deviations.

**Regex Generator — https://alfredang.github.io/regexgenerator/**

- Describe a log field in plain English (for example 'an IPv4 address' or 'a timestamp') and get a tested regular expression back.
- Used in Lab 7 to extract IPs, ports, timestamps and error codes from a raw network log into an evidence table.
- Lets you parse logs correctly without hand-crafting a regex by trial and error.

---


## Working Safely and Responsibly with AI

- Verify before you apply: an AI assistant can state a wrong port, command or address with complete confidence. Check every configuration line, address and fact against a primary source.
- Never paste secrets: do not put passwords, API keys, real customer data or production credentials into a public AI assistant.
- The AI does not know your network: it has never seen your addressing, policy or vendor. You supply the ground truth, and you own the result.
- Configure only what you manage: run commands and apply configurations only on your own device or an instructor-provided lab environment.
- Keep a record: note what the AI produced, what you changed, and why — the record is your evidence of due diligence.

---


## Assessment Preparation

- First pass: complete every lab, following this guide step by step and saving each deliverable.
- Second pass: redo the labs until the tool workflow and the verify-then-trust habit are automatic.
- Review the networking vocabulary — OSI/TCP-IP layers, well-known ports, DNS records, IPv6 types, NAT and topologies — so your short answers are exact.
- Be ready, for any AI-suggested answer, to say what you would verify before applying it — this is what the Case Study rewards.
- Sharpen your readiness with the Tertiary Infotech practice exam at https://exams.tertiaryinfotech.com.
- The assessment is open book: bring these slides and this Learner Guide.


## Glossary

- **Host / endpoint** — Any device with an address on the network — a laptop, server, printer, phone or sensor.
- **Switch** — A device that moves frames within a network segment and learns which MAC address is on which port.
- **Router** — A device that moves packets between segments/subnets and chooses the path; it enforces the boundary between zones.
- **Firewall** — The policy enforcement point between zones — it decides which traffic is allowed to cross.
- **VLAN** — Virtual LAN — a logical segment that separates traffic (e.g. staff, guest, server) on shared switch hardware.
- **Subnet** — A range of IP addresses defined by a network address and mask/prefix (e.g. 192.168.10.0/24).
- **Default gateway** — The router address a host uses to reach anything outside its own subnet.
- **Broadcast address** — The last address in a subnet, used to reach every host on that subnet at once.
- **DNS** — Domain Name System — resolves human names (www.example.com) to IP addresses using records such as A, AAAA, MX and CNAME.
- **DHCP** — Dynamic Host Configuration Protocol — automatically hands a client its IP address, mask, gateway and DNS server.
- **NAT / PAT** — Network / Port Address Translation — lets private hosts share a public IP; PAT distinguishes them by port.
- **Well-known port** — A standard port number identifying a service (e.g. HTTP 80, HTTPS 443, SSH 22, DNS 53).
- **OSI / TCP-IP model** — Layered reference models used to describe where a problem sits and how data is encapsulated across the stack.
- **IPv6** — The 128-bit successor to IPv4; drops broadcast and adds link-local (fe80) and global-unicast address types.
- **Baseline** — A recorded picture of normal latency, throughput and traffic mix, against which deviations are detected.
- **Generative AI assistant** — An AI copilot (Claude, ChatGPT or Copilot) used to draft, review, analyse and explain — whose output you always verify.
- **Verify-then-trust** — The discipline of checking every AI-generated answer against a primary source before relying on it.
