# Lab 06 — AI-Assisted IPv4 Subnet Planning and Management

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 03:** AI-Enhanced Network Monitoring and Performance Management  
**Skills mapping:** K3 · A3 — Plan and manage the addressing of a network, using the IP Calculator and AI to verify the plan

## Objective

A managed network needs a correct, non-overlapping addressing plan. You use the IP Calculator to carve the Contoso address space into per-segment subnets, explain private addressing and NAT, and use a generative AI assistant to check the plan for overlaps, wasted space and gateway mistakes — the errors that quietly break user access weeks later.

## What you'll build

A verified Contoso subnet plan with per-segment network, gateway, broadcast and host range, plus a NAT/PAT explanation.

**Tools:** IP Calculator, generative AI assistant (Claude / ChatGPT / Copilot), spreadsheet

![The IP Calculator validating each Contoso segment's subnet.](../images/ipcalculator.png)

*Figure 6. The IP Calculator validating each Contoso segment's subnet.*

## Mock data

This lab uses the Contoso Small Office mock data in [`../data/`](../data/):

- [`contoso-subnet-plan.csv`](../data/contoso-subnet-plan.csv)

## Interactive tools

- **IP Calculator** — https://alfredang.github.io/ipcalculator/
- **Generative AI assistant** — Claude, ChatGPT or Copilot (any one)

## Step-by-step

1. Read the local IP settings on your own machine (ipconfig on Windows, ip addr on Linux/macOS) and record the IPv4 address, mask/prefix, default gateway and DNS server.

   ```bash
   ipconfig
   ```

2. Identify which ranges are private: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 (private), 127.0.0.0/8 (loopback), 8.8.8.8 (public). State why private addressing needs NAT to reach the internet.
3. For each Contoso segment (staff, training Wi-Fi, server, guest, DMZ), enter the /24 into the IP Calculator and record the network address, usable host range, broadcast address and host count.
   - Open: https://alfredang.github.io/ipcalculator/
4. Assemble the subnet plan table: segment, subnet, gateway, broadcast, usable range, and the DHCP pool where one applies.
5. Ask your AI assistant to audit the plan for overlaps, gateway addresses outside their subnet, and any segment too small for its device count.

   **AI prompt:**
   > Here is a five-segment /24 IPv4 addressing plan for a small office. Check for overlapping ranges, any gateway that is not inside its own subnet, and any subnet too small for its stated host count. List each issue and the fix.

6. Explain NAT and PAT (static NAT, dynamic NAT, PAT) and state which one lets all Contoso private hosts share the single public IP. Verify the AI's explanation against your own understanding.

## Verify — Test it

Every segment in your plan has a correct network, gateway, broadcast and usable range from the IP Calculator, with no overlaps and every gateway inside its subnet. You can explain why PAT is what lets the office share one public address, and you resolved every issue the AI audit raised.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A verified Contoso subnet plan with per-segment network, gateway, broadcast and host range, plus a NAT/PAT explanation.

---

*Run the helper script to check your setup:* `python3 run.py`
