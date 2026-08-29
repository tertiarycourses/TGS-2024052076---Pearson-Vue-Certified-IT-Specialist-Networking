# Lab 02 — AI-Assisted Cloud, Virtualization and Remote Access Design

**Course:** AI for IT Networking (TGS-2024052076)  
**Topic 01:** AI-Assisted Server and Network Device Configuration  
**Skills mapping:** K1 · A1 — Configure remote and virtualized access to servers and devices, using AI to draft and stress-test the policy

## Objective

Contoso wants staff and admins to configure and manage devices from anywhere, safely. You define the virtualization and cloud concepts, design a secure remote-access policy, and use a generative AI assistant to red-team that policy — asking it to find the ways an attacker or a careless user could abuse it — then close every gap it finds.

## What you'll build

A remote-access policy, a remote-access diagram, and an AI red-team review with every gap resolved.

**Tools:** Generative AI assistant (Claude / ChatGPT / Copilot), diagram tool (diagrams.net)

![The AI assistant drafting a device configuration, with the verify-before-you-apply step.](../images/ai-assistant.png)

*Figure 2. The AI assistant drafting a device configuration, with the verify-before-you-apply step.*

## Step-by-step

1. Define the virtualization terms in your own words: hypervisor, virtual machine, virtual switch, host and guest. State one reason Contoso would move a test server to a VM.
2. Draft the remote-access policy: MFA required, named accounts only, no shared admin accounts, remote desktop reachable only through the VPN, access logs reviewed, access removed when no longer needed.
3. Draw the remote-access path: remote laptop → internet → VPN gateway → internal network → file server or admin workstation. Mark where MFA and logging apply.
4. Ask your AI assistant to red-team the policy — to act as an attacker and list how it would still get in, and where a legitimate user could accidentally weaken it.

   **AI prompt:**
   > Here is a remote-access policy for a small office. Acting as an attacker, list five ways you would still gain unauthorised access or abuse it, and for each name the control I am missing.

5. Resolve every gap the AI raised: add the missing control, or write a documented reason the risk is accepted. An accepted risk needs a named owner.
6. Ask the AI to convert the finished policy into a short, plain-English briefing a non-technical manager can approve.

   **AI prompt:**
   > Rewrite this remote-access policy as a six-line summary a non-technical manager can read and approve, keeping every control.


## Verify — Test it

Your policy carries all six baseline controls plus every control the AI red-team surfaced (or a documented, owned acceptance). Your diagram shows the VPN as the only path to remote desktop, and you can explain in one sentence why each control is present.

## Working safely with AI

- Verify every AI-suggested configuration, address or command against a primary source before you apply it.
- Never paste real passwords, keys or production data into a public AI assistant.
- Configure or test only networks you own or are authorised to manage.

## Deliverable

Save your completed work in your learner folder: A remote-access policy, a remote-access diagram, and an AI red-team review with every gap resolved.

---

*Run the helper script to check your setup:* `python3 run.py`
