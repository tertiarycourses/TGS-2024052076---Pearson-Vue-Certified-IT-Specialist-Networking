"""Topic 1 — AI-Assisted Server and Network Device Configuration (K1 · A1). Labs 1–2."""

DOMAIN1 = [
    dict(
        num=1, topic=1,
        title="Map the Network and Draft Device Configuration with AI",
        objective="K1 · A1 — Carry out basic configuration of servers and devices, using AI to draft and verify the baseline against organisational specifications",
        desc="You are handed the Contoso small office and asked the first question of every configuration task: what devices are on this network, and how should each be configured? You inventory the hosts and network devices, then use a generative AI assistant to draft a documented baseline configuration for a switch and a router — and verify every AI-suggested line against the requirement before you accept it.",
        build="A device inventory table and an AI-drafted, human-verified baseline configuration record for the Contoso switch and router.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), IP Calculator, spreadsheet",
        steps=[
            ("Confirm you are working only on the Contoso lab network and the mock data provided — never configure a device you do not own or manage.", ""),
            ("Build the device inventory: list every host and network device (staff laptops, printer, server, switch, router, wireless AP) with its role, the VLAN it belongs to, and its owner.", ""),
            ("Open the IP Calculator, enter the staff LAN block 192.168.10.0/24, and record the network address, broadcast address, usable host range and host count so your addressing is defensible.", "https://alfredang.github.io/ipcalculator/"),
            ("Ask your AI assistant to draft a baseline switch configuration from a plain-English requirement — hostname, management IP, VLAN 10 (staff) and VLAN 40 (guest), and one trunk port.", "Prompt: 'Draft a baseline configuration for a managed switch: hostname SW-CONTOSO-01, management IP 192.168.30.10/24, VLAN 10 named STAFF, VLAN 40 named GUEST, port 1 as a trunk carrying both VLANs, ports 2-12 as access ports in VLAN 10. Explain each line.'"),
            ("Verify every AI-suggested line against vendor documentation and the organisational specification. Mark each line Verified, Corrected or Removed — you are accountable for the config, not the AI.", ""),
            ("Ask the AI to draft the router baseline, then correct anything that does not match your addressing plan.", "Prompt: 'Draft a baseline router config with a sub-interface gateway for VLAN 10 (192.168.10.1/24), VLAN 30 (192.168.30.1/24) and VLAN 40 (192.168.40.1/24), plus a default route to 203.0.113.1. Flag anything I must set per my own environment.'"),
            ("Assemble the final configuration record: the inventory table, the verified switch config, the verified router config, and a one-line note for each device stating what it does and who owns it.", ""),
        ],
        test="Your inventory names every device with its role, VLAN and owner; your configuration record contains a verified switch and router baseline; and for at least three AI-suggested lines you can state exactly what you changed and why. No unverified AI line remains in the final config.",
    ),
    dict(
        num=2, topic=1,
        title="AI-Assisted Cloud, Virtualization and Remote Access Design",
        objective="K1 · A1 — Configure remote and virtualized access to servers and devices, using AI to draft and stress-test the policy",
        desc="Contoso wants staff and admins to configure and manage devices from anywhere, safely. You define the virtualization and cloud concepts, design a secure remote-access policy, and use a generative AI assistant to red-team that policy — asking it to find the ways an attacker or a careless user could abuse it — then close every gap it finds.",
        build="A remote-access policy, a remote-access diagram, and an AI red-team review with every gap resolved.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net)",
        steps=[
            ("Define the virtualization terms in your own words: hypervisor, virtual machine, virtual switch, host and guest. State one reason Contoso would move a test server to a VM.", ""),
            ("Draft the remote-access policy: MFA required, named accounts only, no shared admin accounts, remote desktop reachable only through the VPN, access logs reviewed, access removed when no longer needed.", ""),
            ("Draw the remote-access path: remote laptop → internet → VPN gateway → internal network → file server or admin workstation. Mark where MFA and logging apply.", ""),
            ("Ask your AI assistant to red-team the policy — to act as an attacker and list how it would still get in, and where a legitimate user could accidentally weaken it.", "Prompt: 'Here is a remote-access policy for a small office. Acting as an attacker, list five ways you would still gain unauthorised access or abuse it, and for each name the control I am missing.'"),
            ("Resolve every gap the AI raised: add the missing control, or write a documented reason the risk is accepted. An accepted risk needs a named owner.", ""),
            ("Ask the AI to convert the finished policy into a short, plain-English briefing a non-technical manager can approve.", "Prompt: 'Rewrite this remote-access policy as a six-line summary a non-technical manager can read and approve, keeping every control.'"),
        ],
        test="Your policy carries all six baseline controls plus every control the AI red-team surfaced (or a documented, owned acceptance). Your diagram shows the VPN as the only path to remote desktop, and you can explain in one sentence why each control is present.",
    ),
]
