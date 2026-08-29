"""Topic 4 — AI-Assisted Network Performance Analysis and Reporting (K4 · A4). Labs 7–8."""

DOMAIN4 = [
    dict(
        num=7, topic=4,
        title="AI-Assisted Log Analysis and Status Reporting with Regex",
        objective="K4 · A4 — Report network status against established protocols, using regex and AI to extract and summarise the evidence",
        desc="Reporting network status starts with getting the facts out of raw logs. In this lab you use the browser-based Regex Generator to build patterns that pull the IPs, ports, timestamps and error codes out of a mock network log, then hand the extracted evidence to a generative AI assistant to draft a status report against the reporting protocol — which you verify and sign.",
        build="A set of verified regex patterns, an extracted evidence table, and an AI-drafted, human-verified network status report.",
        services="Regex Generator, generative AI assistant (Claude / ChatGPT / Copilot), mock log (contoso-network.log)",
        steps=[
            ("Open the mock log contoso-network.log from the lab data folder and read a few lines to understand its format (timestamp, source IP, destination IP:port, and a status/error field).", ""),
            ("Open the Regex Generator and describe in plain English the field you want to extract — start with the source IPv4 address — then copy the generated pattern and test it against a sample line.", "https://alfredang.github.io/regexgenerator/"),
            ("Build the remaining patterns the same way: the destination port, the timestamp, and the error code. Record each pattern and what it captures.", ""),
            ("Use the patterns to extract an evidence table from the log: for each error line, the time, the source, the destination:port and the error. Count how many errors of each type occurred.", ""),
            ("Paste the evidence table into a generative AI assistant and ask it to draft a network status report: what is happening, whether it meets the agreed protocol, and the top three items needing attention.", "Prompt: 'Here is an evidence table of errors extracted from a network log (time, source, destination:port, error). Draft a one-page network status report: overall health, whether it meets a 99% availability protocol, the top three issues, and a recommended action for each.'"),
            ("Verify every figure and claim in the AI draft against your evidence table. Correct anything the AI overstated or invented, then finalise the report as your own.", ""),
        ],
        test="Your regex patterns correctly extract the IP, port, timestamp and error fields from the log; your evidence table's error counts are reproducible from the patterns; and your final status report's every figure traces to the evidence. You can point to at least one number you corrected in the AI draft.",
    ),
    dict(
        num=8, topic=4,
        title="AI-Assisted Ports, DNS, DHCP and IPv6 Reporting",
        objective="K4 · A4 — Report on the protocols and services underpinning the network, using AI to check the facts",
        desc="An accurate report needs an exact vocabulary. You confirm the well-known ports, DNS record types and DHCP fields, run live name-resolution commands, cover the IPv6 concepts, and use a generative AI assistant as a fact-checker — catching the port, record-type and abbreviation mistakes that make a report wrong. You practise trusting the AI for speed but verifying it for accuracy.",
        build="A verified ports/DNS/DHCP reference, a live name-resolution result, and an IPv6 abbreviation exercise checked with AI.",
        services="Generative AI assistant (Claude / ChatGPT / Copilot), nslookup / dig, IP Calculator",
        steps=[
            ("Complete the well-known ports table (HTTP 80, HTTPS 443, FTP 21, SMTP 25, IMAP 143, DNS 53, RDP 3389, SSH 22) and the DNS record table (A, AAAA, MX, PTR, CNAME, SOA, SRV).", ""),
            ("Run a live name-resolution command against a public site and record the command, the resolved name and the returned address.", "nslookup www.tertiarycourses.com.sg"),
            ("Write the name-resolution sequence: browser cache → OS resolver → DNS resolver → record returned → browser connects. Then list the DHCP fields a client receives (address, mask, gateway, DNS, lease).", ""),
            ("Practise IPv6 abbreviation: shorten 2001:0db8:0000:0000:0000:0000:0000:0010 to 2001:db8::10, and identify link-local (fe80), global unicast, multicast and loopback (::1) types.", ""),
            ("Ask a generative AI assistant to fact-check your ports table, DNS records and IPv6 abbreviation, and to explain any it disagrees with.", "Prompt: 'Fact-check this list: HTTP=80, HTTPS=443, FTP=21, SMTP=25, IMAP=143, DNS=53, RDP=3389, SSH=22; DNS records A/AAAA/MX/PTR/CNAME/SOA/SRV; and the abbreviation 2001:0db8::0010 -> 2001:db8::10. Flag any error and give the correct value.'"),
            ("Deliberately give the AI one wrong fact (for example RDP=3388) and confirm it catches and corrects it — proving you can rely on it as a checker but must still verify against a primary source.", "Prompt: 'Is RDP on port 3388? Answer yes or no and give the correct port.'"),
        ],
        test="Your ports, DNS and DHCP tables are correct; your live lookup returns a real address; your IPv6 abbreviation and type identifications are right; and you can show the AI both confirming a correct fact and catching a wrong one — demonstrating verify-then-trust.",
    ),
]
