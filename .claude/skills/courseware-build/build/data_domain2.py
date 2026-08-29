"""Topic 2 — AI-Powered User Network Access and Connectivity Support (K2 · A2). Labs 3–4."""

DOMAIN2 = [
    dict(
        num=3, topic=2,
        title="AI-Assisted LAN, WAN, Wireless and Topology Design",
        objective="K2 · A2 — Support user network access by planning the infrastructure and topology, using AI to justify the design",
        desc="Before you can support user access you must know the shape of the network. You compare LAN, WAN and wireless options, choose a topology for the Contoso office, and use a generative AI assistant to pressure-test your design choices against cost, resilience and the access policy — then defend the final topology with the vocabulary an auditor expects.",
        build="An infrastructure comparison, a chosen topology with a labelled diagram, and an AI-reviewed design justification.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net)",
        steps=[
            ("Define the infrastructure types for Contoso: LAN, WAN, wired LAN, wireless LAN, DMZ and VLAN — with a one-line Contoso example for each.", ""),
            ("Compare the wireless choices: 802.11 family, WPA2 vs WPA3, WEP (legacy/weak), 802.1X enterprise auth, and the causes of interference. State which you would deploy and why.", ""),
            ("Compare the four topologies — star, mesh, ring, bus — on management effort, resilience and cost, and choose one for the Contoso office.", ""),
            ("Ask your AI assistant to challenge your topology choice against the requirements — uptime, budget and future growth — and to name the single biggest weakness of your choice.", "Prompt: 'I chose a star topology for a 30-user small office with one server room and guest Wi-Fi. Challenge this choice on resilience, cost and growth, and name the one weakness I must mitigate.'"),
            ("Draw the Contoso topology: internet, router/firewall, staff VLAN, training Wi-Fi VLAN, guest Wi-Fi VLAN, server VLAN and DMZ. Label each segment.", ""),
            ("Ask the AI to review the diagram description for any segment that can reach a segment it should not, given the access policy.", "Prompt: 'Here is a segmented office topology: staff, training Wi-Fi, guest Wi-Fi, server VLAN and DMZ behind one router/firewall. Which segment-to-segment paths should be blocked by default, and which of mine look wrong?'"),
        ],
        test="Your comparison tables are complete and correct; your topology diagram shows all required segments clearly separated; and you can defend the topology choice and name its main weakness plus the control that mitigates it. Every segment-to-segment path the AI flagged is either justified or corrected.",
    ),
    dict(
        num=4, topic=2,
        title="AI-Assisted Switch, Router and Media Selection for Access",
        objective="K2 · A2 — Select and describe the hardware and media that deliver user access, using AI to validate the choices",
        desc="User access is only as good as the switches, routers and cabling behind it. You describe the switch and router features that matter for access, compare copper, fibre and wireless media, and use a generative AI assistant to recommend and sanity-check the right media and port configuration for each part of the Contoso office — with the numbers to back the recommendation.",
        build="A switch/router feature reference, a media selection per Contoso link, and an AI-validated port/media recommendation.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet",
        steps=[
            ("Describe the switch features that support access: access port, trunk port, managed vs unmanaged, MAC table and Spanning Tree Protocol. State what each does for user connectivity.", ""),
            ("Contrast a hub and a switch on collision and broadcast domains, and explain why a modern access layer uses managed switches.", ""),
            ("Describe the router features: directly connected, static, dynamic and default routes, port forwarding, QoS and convergence.", ""),
            ("Compare the media — twisted-pair copper, shielded twisted pair, fibre, wireless — on strength and concern, then recommend media for office desktops, training-room access points, the server uplink and a building-to-building link.", ""),
            ("Ask your AI assistant to validate your media choices against distance and speed limits and to flag any run that would exceed a copper distance limit.", "Prompt: 'For a small office: desktops on a 40 m run, APs on a 55 m run, a server uplink needing 10 Gbps over 30 m, and a 250 m building-to-building link — recommend the media for each and flag any that exceeds the 100 m copper limit or a speed ceiling.'"),
            ("Ask the AI to draft the access-port configuration for the staff switch and explain the STP and port-security lines; verify each line before you keep it.", "Prompt: 'Draft an access-port config for staff ports (VLAN 10) with port security limiting one MAC per port and STP portfast, and explain each command. Flag anything vendor-specific.'"),
        ],
        test="Your feature tables are complete; your media recommendation matches the distance and speed of each Contoso link (the 250 m link is fibre, not copper); and you can justify every choice. The AI-drafted access-port config is verified line by line before you accept it.",
    ),
]
