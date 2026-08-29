"""Topic 3 — AI-Enhanced Network Monitoring and Performance Management (K3 · A3). Labs 5–6."""

DOMAIN3 = [
    dict(
        num=5, topic=3,
        title="AI-Enhanced Traffic Baselining with the PCAP Analyzer",
        objective="K3 · A3 — Use network management tools to observe and baseline performance, using AI to interpret the capture",
        desc="You cannot manage what you have not measured. In this lab you take a packet capture of the Contoso network, open it in the browser-based PCAP Analyzer to read the protocol mix, top talkers and conversations, and then use a generative AI assistant to turn that raw picture into a plain-English performance baseline and a short watch-list of anything that looks off.",
        build="A performance baseline (protocol mix, top talkers, top conversations) and an AI-generated watch-list of anomalies.",
        services="PCAP Analyzer, generative AI assistant (Claude / ChatGPT / Copilot), mock capture (contoso-baseline.pcap)",
        steps=[
            ("Open the PCAP Analyzer in your browser and load the provided mock capture contoso-baseline.pcap from the lab data folder.", "https://alfredang.github.io/pcapanalyzer/"),
            ("Record the protocol distribution: which protocols dominate the link and in what proportion. This is the first half of your baseline.", ""),
            ("Record the top talkers and the top conversations — which hosts move the most traffic, and to where. This is the second half of your baseline.", ""),
            ("Write down, from the top-talkers view alone, which one conversation you would expect to be abnormal, and why. A human hypothesis first is what stops you rationalising whatever the tool shows.", ""),
            ("Paste your protocol mix and top-talkers table into a generative AI assistant and ask it to describe what 'normal' looks like here and to flag anything that deviates.", "Prompt: 'Here is the protocol distribution and top-talkers list from a small office packet capture. Summarise the normal pattern of life in three lines, then list any host, port or protocol that looks anomalous and say why.'"),
            ("Compare the AI's watch-list against your own hypothesis from step 4. Keep the items you can verify in the capture; discard the ones you cannot. Note at least one item the AI got wrong or could not support.", ""),
            ("Write the one-page baseline: the normal protocol mix, the normal top talkers, and the verified watch-list of deviations to monitor.", ""),
        ],
        test="Your baseline names the dominant protocols and top talkers with real numbers from the capture, and your watch-list contains only deviations you can point to in the PCAP Analyzer. You can name at least one AI-suggested anomaly you rejected and explain why the evidence did not support it.",
    ),
    dict(
        num=6, topic=3,
        title="AI-Assisted IPv4 Subnet Planning and Management",
        objective="K3 · A3 — Plan and manage the addressing of a network, using the IP Calculator and AI to verify the plan",
        desc="A managed network needs a correct, non-overlapping addressing plan. You use the IP Calculator to carve the Contoso address space into per-segment subnets, explain private addressing and NAT, and use a generative AI assistant to check the plan for overlaps, wasted space and gateway mistakes — the errors that quietly break user access weeks later.",
        build="A verified Contoso subnet plan with per-segment network, gateway, broadcast and host range, plus a NAT/PAT explanation.",
        services="IP Calculator, generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet",
        steps=[
            ("Read the local IP settings on your own machine (ipconfig on Windows, ip addr on Linux/macOS) and record the IPv4 address, mask/prefix, default gateway and DNS server.", "ipconfig"),
            ("Identify which ranges are private: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 (private), 127.0.0.0/8 (loopback), 8.8.8.8 (public). State why private addressing needs NAT to reach the internet.", ""),
            ("For each Contoso segment (staff, training Wi-Fi, server, guest, DMZ), enter the /24 into the IP Calculator and record the network address, usable host range, broadcast address and host count.", "https://alfredang.github.io/ipcalculator/"),
            ("Assemble the subnet plan table: segment, subnet, gateway, broadcast, usable range, and the DHCP pool where one applies.", ""),
            ("Ask your AI assistant to audit the plan for overlaps, gateway addresses outside their subnet, and any segment too small for its device count.", "Prompt: 'Here is a five-segment /24 IPv4 addressing plan for a small office. Check for overlapping ranges, any gateway that is not inside its own subnet, and any subnet too small for its stated host count. List each issue and the fix.'"),
            ("Explain NAT and PAT (static NAT, dynamic NAT, PAT) and state which one lets all Contoso private hosts share the single public IP. Verify the AI's explanation against your own understanding.", ""),
        ],
        test="Every segment in your plan has a correct network, gateway, broadcast and usable range from the IP Calculator, with no overlaps and every gateway inside its subnet. You can explain why PAT is what lets the office share one public address, and you resolved every issue the AI audit raised.",
    ),
]
