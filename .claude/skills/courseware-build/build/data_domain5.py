"""Topic 5 — AI-Powered Network Testing, Reliability and Compliance Validation (A5). Labs 9–10."""

DOMAIN5 = [
    dict(
        num=9, topic=5,
        title="AI-Assisted Network Troubleshooting with Windows and Linux Tools",
        objective="A5 — Conduct basic tests to verify reliability, using the standard tools and an AI troubleshooting copilot",
        desc="Testing a network means proving it works and diagnosing it when it does not. You follow the structured troubleshooting process, match each symptom to the right Windows or Linux tool, run the core diagnostics, and use a generative AI assistant as a copilot — pasting real command output and asking what it means and what to check next, while keeping the diagnostic judgement your own.",
        build="A symptom-to-tool matrix, a set of captured command outputs, and an AI-assisted diagnosis for one injected fault.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), ping / ipconfig / tracert / nslookup / netstat / arp",
        steps=[
            ("Write out the seven-step troubleshooting process: identify, gather information, form a theory, test the theory, fix, verify, document.", ""),
            ("Build the symptom-to-tool matrix: cannot reach gateway → ping; wrong IP settings → ipconfig / ip addr; route unknown → tracert / traceroute; DNS suspected → nslookup / dig; connections needed → netstat; ARP issue → arp.", ""),
            ("Run the core diagnostics on your own machine and capture the output: hostname, ipconfig / ip addr, ping the loopback, ping a public site, tracert to it, and an nslookup.", "ping www.tertiarycourses.com.sg"),
            ("Read the provided fault scenario in the lab data (contoso-fault.txt): a user reports 'no internet'. Note the ipconfig and ping output given for the faulty machine.", ""),
            ("Paste the faulty machine's output into a generative AI assistant and ask it to name the most likely cause and the single next command to confirm it.", "Prompt: 'A user has no internet. ipconfig shows IP 169.254.12.7, no default gateway. ping 127.0.0.1 succeeds, ping 8.8.8.8 fails. What is the most likely cause, and what is the one command I should run next to confirm it?'"),
            ("Confirm the AI's diagnosis against the troubleshooting process — an APIPA 169.254 address with no gateway points to DHCP failure — and write the fix and the verification step. Note where you agreed with the AI and where you would have gone further.", ""),
            ("Document the case in the professional format: problem, information gathered, theory, test, fix, verification, and the tools used.", ""),
        ],
        test="Your symptom-to-tool matrix is correct and your captured diagnostics run cleanly. For the injected fault you reach the right diagnosis (DHCP/APIPA), state the confirming command and the fix, and your write-up follows the seven-step process. You can say where the AI helped and where your own judgement was needed.",
    ),
    dict(
        num=10, topic=5,
        title="Capstone — AI-Reviewed Small Business Network Design and Readiness",
        objective="A5 — Validate an end-to-end network design against organisational requirements, using every tool and an AI design review",
        desc="The capstone ties the whole course together. You produce a complete small-business network design for Contoso — segments, addressing, wireless, DNS/DHCP, remote access and a troubleshooting runbook — validate the addressing with the IP Calculator, and put the whole design through a generative AI design review that hunts for the gaps before an assessor or an attacker does.",
        build="A complete Contoso network design pack (summary, canvas, topology, IP plan, runbook, readiness checklist) with an AI design-review sign-off.",
        services="IP Calculator, PCAP Analyzer, Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), diagram tool",
        steps=[
            ("Write the executive summary: Contoso uses segmented LANs and Wi-Fi to separate staff, learner, guest, server and public-facing services, behind a router/firewall with VLANs, DNS, DHCP and a documented troubleshooting process.", ""),
            ("Complete the network design canvas: business needs, WAN connection, LAN segments, wireless networks, router/firewall role, switch requirements, IP plan, DNS/DHCP plan, remote-access plan and troubleshooting tools.", ""),
            ("Validate the IP plan in the IP Calculator segment by segment and add the DHCP range for each dynamic segment; confirm no overlaps and every gateway inside its subnet.", "https://alfredang.github.io/ipcalculator/"),
            ("Draw the final topology: internet, router/firewall, managed switch, staff LAN, training Wi-Fi, guest Wi-Fi, server VLAN, DMZ and the cloud/remote service.", ""),
            ("Write the troubleshooting runbook: confirm link, check IP/mask/gateway/DNS, ping loopback, ping gateway, ping internet IP, test DNS, trace route, check firewall/VLAN rules, document.", ""),
            ("Put the whole design through a generative AI design review — ask it to act as an assessor and an attacker and list the weakest points and any missing compliance evidence.", "Prompt: 'Here is a small-business network design: five segments, a router/firewall, VLANs, DNS, DHCP, remote VPN access and a troubleshooting runbook. Acting first as a WSQ assessor and then as an attacker, list the three weakest points and any missing evidence of reliability or compliance, with the fix for each.'"),
            ("Resolve every point the AI review raised, complete the certification-readiness checklist, and prepare the five-minute presentation defending the design and stating which requirement each choice satisfies.", ""),
        ],
        test="Your design pack is complete and internally consistent; the IP plan validates in the IP Calculator with no overlaps; every weakness the AI review raised is resolved or has an owned acceptance; and you can present the design in five minutes, mapping each choice to the organisational requirement it satisfies.",
    ),
]
