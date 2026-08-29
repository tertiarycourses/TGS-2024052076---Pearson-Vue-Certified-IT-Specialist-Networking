"""
SINGLE SOURCE OF TRUTH — WSQ AI for IT Networking (TGS-2024052076).

One content module drives every artifact (PPT, LP, LG, LG.md, labs index) so
titles, lab numbering, learning outcomes, the schedule and the assessment stay
100% aligned. Guiding principle: the material is 100% aligned to the TSC skills
domains (ICT-DIT-2009-1.1 Network Configuration) so learners can pass the
Written Assessment and the Case Study.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "AI for IT Networking"
SHORT_TITLE  = "AI-for-IT-Networking"   # used in output filenames
COURSE_CODE  = "TGS-2024052076"
VERSION      = "v1.0"
VERSION_DATE = "29 August 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 2

TSC_TITLE = "Network Configuration"
TSC_CODE  = "ICT-DIT-2009-1.1"

# ------------------------------------------------------------------ outcomes
LEARNING_OUTCOMES = [
    "LO1: Configure servers and devices using basic network configuration techniques, with AI assistance, in accordance with organisational specifications.",
    "LO2: Support user network access in accordance with organisational specifications, using AI to plan and validate connectivity.",
    "LO3: Operate network management and monitoring tools effectively, aided by AI, to ensure optimal network performance.",
    "LO4: Report network performance and status in alignment with established protocols, using AI to analyse and summarise data.",
    "LO5: Perform basic network tests to verify reliability and compliance, using AI to interpret results, in accordance with organisational requirements.",
]

# ------------------------------------------------------------------ topics (= TSC learning units, AI-enhanced)
TOPICS = [
    dict(num=1, code="01",
         title="AI-Assisted Server and Network Device Configuration",
         subtitle="Network concepts · cloud & virtualization · remote access · AI configuration copilots  (K1 · A1)",
         weighting="20%",
         concepts=[
            ("An ICT network is a layered system", "Hosts, switches, routers, firewalls, wireless access points, servers and cloud edges — each with its own configuration and its own attack surface. Basic configuration means giving each device a correct, documented, vendor- and policy-compliant baseline."),
            ("AI as a configuration copilot", "A generative AI assistant drafts device configurations, explains vendor CLI syntax, converts a plain-English requirement into a config snippet, and reviews a config for errors — but you remain accountable for verifying every line against the organisational specification."),
            ("Cloud and virtualization", "Hypervisors run virtual machines; virtual switches connect them; cloud consoles manage resources. Virtualization lets you build and test a server or a network design safely before touching production hardware."),
            ("Secure remote access", "VPNs, remote desktop and cloud consoles let staff configure and manage devices from anywhere — always behind MFA, named accounts and least privilege. AI helps draft and sanity-check the remote-access policy."),
            ("Documentation is part of configuration", "A configuration that is not documented cannot be supported, audited or reproduced. AI accelerates turning raw config output into a clean, human-readable configuration record."),
            ("Verify, never trust, AI output", "AI can hallucinate a command, a port or an address. Every AI-suggested configuration is checked against vendor documentation and the organisation's standard before it is applied."),
         ]),
    dict(num=2, code="02",
         title="AI-Powered User Network Access and Connectivity Support",
         subtitle="LANs · WANs · wireless · topologies · VLAN/subnet planning with AI  (K2 · A2)",
         weighting="20%",
         concepts=[
            ("Supporting user network access", "Users need reliable, secure access to the resources their role requires — and nothing more. Supporting access means planning the segments, addressing and wireless coverage, then troubleshooting when a user cannot connect."),
            ("LAN, WAN and wireless", "A LAN connects one site; a WAN links sites over distance; wireless (802.11, WPA2/WPA3, 802.1X) extends the LAN without cables. Each has different performance, security and interference characteristics."),
            ("Segmentation with VLANs and subnets", "Separate staff, guests, servers and public services into their own VLANs and subnets so a problem or a compromise in one does not spread. Segmentation is the backbone of both access control and troubleshooting."),
            ("AI-assisted subnet and VLAN planning", "The IP Calculator carves a CIDR block into per-segment subnets; a generative AI assistant proposes a VLAN and addressing scheme from a plain-English requirement and explains why each choice supports the access policy."),
            ("Topologies", "Star, mesh, ring and bus each trade off cost, resilience and complexity. The star is the practical default for a small office; mesh adds redundancy where uptime matters."),
            ("Access follows a written policy", "Who may reach what is a business decision recorded as firewall and VLAN rules. AI helps translate the policy into concrete rules and checks the rules for gaps or contradictions."),
         ]),
    dict(num=3, code="03",
         title="AI-Enhanced Network Monitoring and Performance Management",
         subtitle="Switches · routers · physical media · IPv4/subnetting · AI monitoring & baselining  (K3 · A3)",
         weighting="20%",
         concepts=[
            ("Network management tools", "Switch and router CLIs, monitoring dashboards, packet analysers and IP planning tools let you observe, measure and manage a network's performance and health."),
            ("Switches, routers and media", "Switches move frames inside a segment and learn MAC addresses; routers move packets between segments and choose paths. Copper, fibre and wireless media each set a ceiling on speed and distance."),
            ("IPv4 addressing and subnetting", "Every managed network needs a correct, non-overlapping addressing plan. The IP Calculator gives the network, broadcast, usable-host range and host count for any CIDR block so the plan is defensible."),
            ("Baselining normal performance", "You cannot manage what you have not measured. A baseline of normal latency, throughput and traffic mix is what lets you recognise a problem the moment performance drifts from it."),
            ("AI-enhanced monitoring", "AI reads a packet capture or a metrics feed, summarises the protocol mix and top talkers, and flags what deviates from the baseline — turning raw monitoring data into a short, prioritised watch-list."),
            ("PCAP Analyzer in the browser", "The PCAP Analyzer opens a capture and reports protocol distribution, top talkers and conversations without installing anything — the fastest way to answer 'what is actually on this link right now?'"),
         ]),
    dict(num=4, code="04",
         title="AI-Assisted Network Performance Analysis and Reporting",
         subtitle="OSI/TCP-IP models · ports · DNS/DHCP/NAT · IPv6 · AI log & report analysis  (K4 · A4)",
         weighting="20%",
         concepts=[
            ("Reporting network status", "A network report states what is happening, whether it meets the agreed protocol/standard, and what needs attention — in language the audience can act on. This is the A4 deliverable."),
            ("The OSI and TCP/IP models", "The seven OSI layers and the four TCP/IP layers give a shared vocabulary for describing where a problem sits and how data is encapsulated as it crosses the stack."),
            ("Ports, DNS, DHCP and NAT", "Well-known ports identify services; DNS resolves names to addresses; DHCP hands out addresses; NAT lets many private hosts share one public address. Reporting on any of these needs the vocabulary to be exact."),
            ("IPv6 concepts", "IPv6 replaces the 32-bit address with a 128-bit one, drops broadcast, and introduces link-local and global-unicast types. Dual stack is the practical transition path."),
            ("AI-assisted log and report analysis", "A generative AI assistant reads a raw log or a metrics table, extracts the signal, drafts a status summary against the reporting protocol, and proposes the recommended actions — which you verify before you sign the report."),
            ("Regex Generator for log parsing", "The Regex Generator builds a regular expression from a plain-English description of a log line, so you can extract IPs, ports, timestamps and error codes from raw logs quickly and correctly."),
         ]),
    dict(num=5, code="05",
         title="AI-Powered Network Testing, Reliability and Compliance Validation",
         subtitle="Troubleshooting process · Windows/Linux tools · capstone design · AI-assisted validation  (A5)",
         weighting="20%",
         concepts=[
            ("Testing for reliability and compliance", "Basic network tests confirm the network actually meets the organisation's requirements — connectivity, name resolution, path and performance — and document that it does. This is the A5 deliverable."),
            ("A structured troubleshooting process", "Identify the problem, gather information, form a theory, test it, fix, verify and document. AI helps at each step by suggesting the likely cause and the next command from the symptom you describe."),
            ("Windows and Linux tools", "ping, ipconfig/ip addr, tracert/traceroute, nslookup/dig, netstat and arp are the core diagnostics. Each tool answers a specific question, and matching the tool to the symptom is half the skill."),
            ("AI as a troubleshooting copilot", "Paste a command's output into a generative AI assistant and it explains what the result means, whether it is normal, and what to check next — accelerating diagnosis without removing your judgement."),
            ("Capstone: an end-to-end design", "A small-business network design ties every topic together: segments, addressing, wireless, DNS/DHCP, remote access and a troubleshooting runbook — validated with the tools and an AI review."),
            ("Compliance is evidence, not opinion", "'The network works' is an anecdote; a documented test result against a stated requirement is evidence. Every validation step produces a recorded artefact."),
         ]),
]

# ------------------------------------------------------------------ day themes (8 training hours/day)
DAY_THEMES = {
    1: "AI-Assisted Configuration, Access & Monitoring",
    2: "AI-Assisted Analysis, Reporting, Testing & Capstone",
}

# ------------------------------------------------------------------ assessment
ASSESSMENT = dict(
    written="Written Assessment (WA) — Short-Answer Questions (SAQ), 1 hour, open book. Tests the underpinning knowledge K1–K4.",
    practical="Case Study (CS) — a realistic organisational scenario, 1 hour, open book. Tests the abilities A1–A5.",
    note="A minimum of 75% attendance is required to be eligible for assessment and funding.",
)

RECOMMENDED_COURSES = [
    "WSQ - AI for Network Security (TGS-2024051414)",
    "WSQ - Fundamentals of Cyber Security",
    "WSQ - Python Machine Learning with Scikit-Learn",
]
