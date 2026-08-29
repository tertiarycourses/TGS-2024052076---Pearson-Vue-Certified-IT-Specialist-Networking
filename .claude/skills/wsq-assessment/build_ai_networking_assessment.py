#!/usr/bin/env python3
"""WSQ assessment for AI for IT Networking (TGS-2024052076).

Produces four DOCX in <repo>/assessment/:
  - WA (SAQ) question paper + answer key   — tests KNOWLEDGE K1..K4
  - Case Study (CS) question paper + key    — tests ABILITY   A1..A5

Every WA question prints its K codes and cites a slide/topic; every CS task prints
its A codes and cites the lab whose procedure is the model answer. Coverage of all
K and all A is asserted at build time. WSQ cover page (via prodoc), page-2 layout
(Trainee Info + Instructions + LMS link + For Official Use Only), boxed answers,
explicit page breaks. DOCX only.
"""
import os, sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
# reuse prodoc from the courseware-build skill (fallback to user-level)
for cand in [os.path.join(os.path.dirname(os.path.dirname(HERE)), "skills", "courseware-build", "build"),
             os.path.join(os.path.dirname(HERE), "courseware-build", "build"),
             os.path.expanduser("~/.claude/skills/courseware-build/build")]:
    if os.path.isdir(cand):
        sys.path.insert(0, cand); break
import prodoc

# --------------------------------------------------------------- config
def _find_repo(start):
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")):
            return d
    return os.path.dirname(os.path.dirname(HERE))
REPO = os.environ.get("COURSE_REPO") or _find_repo(HERE)
OUT = os.path.join(REPO, "assessment")
ASSETS = os.path.join(os.path.dirname(HERE), "courseware-build", "assets")
ORG_LOGO = None
for cand in [os.path.join(os.path.dirname(os.path.dirname(HERE)), "skills", "courseware-build", "assets", "tertiary-infotech-logo.png"),
             os.path.expanduser("~/.claude/skills/courseware-build/assets/tertiary-infotech-logo.png")]:
    if os.path.exists(cand): ORG_LOGO = cand; break

TITLE = "AI for IT Networking"
COURSE_CODE = "TGS-2024052076"
VER = "v1.0"
LMS_URL = "https://lms-tms.tertiaryinfotech.com/"

DARK = RGBColor(0x16,0x1B,0x26); BRAND = RGBColor(0x1F,0x6F,0xEB); GREY = RGBColor(0x55,0x5B,0x66)
ALL_K = ["K1","K2","K3","K4"]
ALL_A = ["A1","A2","A3","A4","A5"]

# --------------------------------------------------------------- helpers
def new_doc():
    d = Document(); n = d.styles["Normal"]; n.font.name="Arial"; n.font.size=Pt(11); return d

def line(d, text="", bold=False, size=11, color=DARK, after=6, align=None, italic=False):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if align is not None: p.alignment = align
    r = p.add_run(text); r.bold=bold; r.italic=italic; r.font.size=Pt(size); r.font.color.rgb=color; r.font.name="Arial"
    return p

def runs(d, segs, after=6, style=None):
    p = d.add_paragraph(style=style); p.paragraph_format.space_after = Pt(after)
    for text, bold in segs:
        r = p.add_run(text); r.bold=bold; r.font.size=Pt(11); r.font.name="Arial"; r.font.color.rgb=DARK
    return p

def bullet(d, text):
    return runs(d, [(text, False)], after=3, style="List Bullet")

def page_break(d):
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def add_hyperlink(paragraph, url, text):
    part = paragraph.part; r_id = part.relate_to(url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hl = OxmlElement("w:hyperlink"); hl.set(qn("r:id"), r_id)
    nr = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1F6FEB"); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    nr.append(rpr); t = OxmlElement("w:t"); t.text = text; nr.append(t); hl.append(nr)
    paragraph._p.append(hl)

def answer_box(d, lines=4):
    """A bordered answer box using a single-cell table (renderer-stable)."""
    t = d.add_table(rows=1, cols=1); t.style = "Table Grid"
    cell = t.rows[0].cells[0]
    cell.paragraphs[0].add_run("Answer:").italic = True
    cell.paragraphs[0].runs[0].font.color.rgb = GREY; cell.paragraphs[0].runs[0].font.size = Pt(10)
    for _ in range(lines):
        cell.add_paragraph("")
    d.add_paragraph("").paragraph_format.space_after = Pt(4)

def title_line(d, subtitle):
    line(d, TITLE, bold=True, size=15, color=BRAND, after=2, align=AL.CENTER)
    line(d, subtitle, bold=True, size=12, color=DARK, after=2, align=AL.CENTER)
    line(d, f"Course Code: {COURSE_CODE}  ·  Version {VER}", size=10, color=GREY, after=10, align=AL.CENTER)

def page2(d, hours_text, instructions):
    """Page 2 — Trainee Information + Instructions (+LMS link) + For Official Use Only. Nothing else."""
    line(d, "A. Trainee Information", bold=True, size=12, after=4)
    line(d, "Trainee Name (as per NRIC): ______________________________________", after=6)
    line(d, "Last 3 digits and alphabet of NRIC / FIN: ______________", after=6)
    line(d, "Date: ______________________", after=12)
    line(d, "B. Instructions to Candidate", bold=True, size=12, after=4)
    for t in instructions: line(d, t, after=3)
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    p.add_run("Submission: complete your answers on this document and upload the completed file to the LMS at ").font.size = Pt(11)
    add_hyperlink(p, LMS_URL, LMS_URL)
    line(d, "", after=10)
    line(d, "C. Grading — For Official Use Only", bold=True, size=12, after=4)
    line(d, "Result:   ☐ Competent (C)      ☐ Not Yet Competent (NYC)", after=6)
    line(d, "Assessor Name: ____________________     Assessor NRIC: ____________", after=6)
    line(d, "Date: ____________________     Signature: ____________________", after=6)
    page_break(d)

# =============================================================== WRITTEN (K1..K4)
# (question, K-codes, source_slide/topic, [model points]) — open-ended, from the slides.
WRITTEN = [
 ("List the layers a computer network is built from, and give one device or role that sits at each.",
  ["K1"], "Core Concepts — What is a Computer Network / The Language of Networks",
  ["Physical/data-link — switch (moves frames, learns MAC addresses); hosts/endpoints.",
   "Network — router (moves packets between segments, enforces the boundary).",
   "Firewall as the policy enforcement point between zones.",
   "Application/services — servers listening on ports; DNS, DHCP.",
   "Award the mark where the candidate shows a layered view with a correct device/role at each level."]),
 ("Explain what 'basic network configuration' means for a device, and why every configuration must be documented.",
  ["K1"], "Topic 1 — AI-Assisted Configuration",
  ["Giving a device a correct, vendor- and policy-compliant baseline: hostname, addressing, VLANs, interfaces, routes.",
   "Documentation makes the config supportable, auditable and reproducible; an undocumented config cannot be supported.",
   "Award where the candidate links configuration to a defensible, documented baseline."]),
 ("An AI assistant drafts a switch configuration for you. State the verify-then-trust steps you follow before applying it, and why.",
  ["K1"], "Core Concepts — The Verify-Then-Trust Loop; Topic 1",
  ["Describe the requirement, let the AI generate, VERIFY each line against vendor docs/the spec, CORRECT/remove unsupported lines, then apply and record.",
   "Because AI can hallucinate a command, port or address with confidence; you remain accountable for the network, not the AI.",
   "Award where the candidate states verification against a primary source before applying."]),
 ("Describe how VLANs and subnets are used to support and separate user network access, with a Contoso example.",
  ["K2"], "Topic 2 — AI-Powered User Network Access",
  ["A VLAN is a logical segment; a subnet is an address range. Together they separate staff, guest, server and public services.",
   "Example: staff 192.168.10.0/24 VLAN 10, guest 192.168.40.0/24 VLAN 40 — a problem in one does not spread.",
   "Award where the candidate ties segmentation to controlling access and containing problems."]),
 ("Compare a LAN, a WAN and a wireless LAN on what each connects and one characteristic that distinguishes it.",
  ["K2"], "Topic 2 — LAN/WAN/Wireless",
  ["LAN connects one site; WAN links sites over distance; wireless (802.11) extends the LAN without cables.",
   "Distinguishing traits: LAN local/high-speed; WAN distance/link types; wireless mobility but interference/security.",
   "Award where each is correctly scoped with a distinguishing characteristic."]),
 ("Name the network management tools you would use to observe performance, and what question each answers.",
  ["K3"], "Topic 3 — AI-Enhanced Monitoring; PCAP Analyzer / IP Calculator",
  ["PCAP Analyzer — 'what is on this link?' (protocol mix, top talkers, conversations).",
   "IP Calculator — 'is my addressing correct?' (network, broadcast, gateway, host range).",
   "Switch/router CLI and monitoring dashboards — device and link health; a baseline of normal.",
   "Award where each tool is matched to the question it answers."]),
 ("Explain why a performance baseline is necessary before you can manage or monitor a network.",
  ["K3"], "Topic 3 — Baselining Normal Performance",
  ["You cannot manage what you have not measured; a baseline of normal latency, throughput and traffic mix is the reference.",
   "It is what lets you recognise a problem the moment performance drifts from normal.",
   "Award where the candidate links the baseline to detecting deviation."]),
 ("Distinguish switches, routers and physical media by the job each does in moving user traffic.",
  ["K3"], "Topic 3 — Switches, Routers, Media",
  ["Switch moves frames within a segment and learns MAC addresses; router moves packets between segments and chooses the path.",
   "Media (copper, fibre, wireless) set the ceiling on speed and distance.",
   "Award where each element's role is correct."]),
 ("A network status report must align to an established protocol. State what such a report should contain.",
  ["K4"], "Topic 4 — Reporting Network Status",
  ["What is happening; whether it meets the agreed protocol/standard (e.g. an availability target); the top items needing attention; recommended actions.",
   "In language the audience can act on; every figure traceable to evidence.",
   "Award where the report is tied to a standard and to evidence, not opinion."]),
 ("Match these well-known ports to their service: 22, 53, 80, 443, 3389. Then name three DNS record types and what each maps.",
  ["K4"], "Topic 4 — Ports, DNS",
  ["22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 3389 RDP.",
   "A → name to IPv4; AAAA → name to IPv6; MX → mail server; CNAME → alias; PTR → reverse (any three).",
   "Award where ports and at least three records are correct."]),
 ("Explain the role of DHCP and NAT/PAT in a small office, and how PAT lets many hosts share one public IP.",
  ["K4"], "Topic 4 — DHCP/NAT; Topic 3 — IPv4",
  ["DHCP automatically hands a client its IP, mask, gateway and DNS; NAT translates private and public addresses.",
   "PAT (port address translation) distinguishes many private hosts behind one public IP by source port.",
   "Award where DHCP and PAT are both correctly explained."]),
 ("State the elements of a structured troubleshooting process and how an AI assistant supports it without replacing your judgement.",
  ["K4"], "Topic 5 — Troubleshooting Process",
  ["Identify, gather information, form a theory, test, fix, verify, document.",
   "AI suggests the likely cause and the next command from the symptom; you verify against the process and own the fix.",
   "Award where both the process and the AI-as-copilot (verify) role are present."]),
]

# =============================================================== CASE STUDY (A1..A5)
SCENARIO = (
 "Contoso Pte Ltd is a small Singapore business of about 30 staff moving into a new office. It needs a "
 "segmented network for staff, a training room, guests, its servers and a public-facing web proxy, all "
 "behind one router/firewall with a single ISP link. You are the network professional engaged to "
 "configure it, support user access, monitor and report on it, and validate that it meets Contoso's "
 "requirements. Throughout, you use a generative AI assistant as a copilot and the browser tools "
 "(IP Calculator, PCAP Analyzer, Regex Generator) — verifying every AI-suggested answer before you apply it. "
 "The Contoso mock data (asset inventory, subnet plan, a packet capture, a network log and a fault report) "
 "is provided in the labs/data folder.")
SCENARIO_TAIL = (
 "Complete the five tasks below. Build the work where you can, or describe the exact steps. Every task "
 "reuses the techniques you practised in the hands-on labs; cite the tool and the verification you would do.")

# (label, A-codes, lab_cite, prompt, box_lines)
CS_Q = [
 ("Task 1", ["A1"], "from Lab 1",
  "Configuration. Inventory the Contoso devices, then draft a baseline configuration for the managed "
  "switch (hostname, management IP, staff VLAN 10 and guest VLAN 40, one trunk port). State the AI prompt "
  "you would use, and exactly how you verify the AI's config before applying it.", 6),
 ("Task 2", ["A2"], "from Labs 3 & 6",
  "User access. Design the segmented access for Contoso: the VLANs and subnets for staff, training Wi-Fi, "
  "guest, server and DMZ, and which segment-to-segment paths must be blocked by default. State how you use "
  "the IP Calculator and how you check the plan for overlaps.", 6),
 ("Task 3", ["A3"], "from Lab 5",
  "Monitoring. Using the provided packet capture, baseline the Contoso network with the PCAP Analyzer "
  "(protocol mix, top talkers) and produce a short watch-list of anomalies. State the AI prompt you use to "
  "interpret the capture and how you verify the anomalies it suggests.", 6),
 ("Task 4", ["A4"], "from Lab 7",
  "Reporting. From the provided network log, extract the errors with a regex (built via the Regex Generator) "
  "into an evidence table, then draft a network status report against a 99% availability protocol. State "
  "the regex approach, the AI prompt for the report, and how you verify every figure in the AI draft.", 6),
 ("Task 5", ["A5"], "from Labs 9 & 10",
  "Testing & validation. A user reports 'no internet' (see the fault report). Diagnose it with the standard "
  "tools and an AI copilot, then validate the whole Contoso design against its requirements with an AI "
  "design review. State the diagnosis, the fix, and how you evidence that the network meets the requirement.", 6),
]

CS_A = [
 ("Task 1", ["A1"], "Lab 1 — Map the Network and Draft Device Configuration with AI",
  ["Build the device inventory (role, VLAN, owner) from contoso-assets.csv; scope addressing with the IP Calculator (192.168.10.0/24).",
   "AI prompt: ask for a baseline switch config (hostname SW-CONTOSO-01, mgmt IP, VLAN 10 STAFF, VLAN 40 GUEST, port 1 trunk, ports 2-12 access VLAN 10), asking it to explain each line and flag vendor-specifics.",
   "Verify each AI line against vendor documentation and the spec; mark Verified/Corrected/Removed; no unverified line remains.",
   "Award C where the candidate produces a documented baseline AND states the verification step (the AI is not trusted blind)."]),
 ("Task 2", ["A2"], "Labs 3 & 6 — Topology design and IPv4 subnet planning",
  ["Assign VLANs/subnets: staff 192.168.10.0/24, training 192.168.20.0/24, server 192.168.30.0/24, guest 192.168.40.0/24, DMZ 192.168.50.0/24.",
   "Default-deny between segments: guest must not reach the server VLAN; DMZ is isolated; admin only from the admin subnet.",
   "Use the IP Calculator per segment (network, gateway, broadcast, host range) and check no overlaps and every gateway inside its subnet (AI audit + tool).",
   "Award C where the plan is correct, segmentation enforces the access policy, and the IP Calculator is used to validate it."]),
 ("Task 3", ["A3"], "Lab 5 — AI-Enhanced Traffic Baselining with the PCAP Analyzer",
  ["Open contoso-baseline.pcap in the PCAP Analyzer; record the protocol mix and top talkers as the baseline.",
   "Form a human hypothesis first, then AI prompt: summarise the normal pattern and flag anomalies (the port scan from .77 to the server across many ports; the large off-hours transfer).",
   "Verify each AI-flagged anomaly in the capture; keep only what the evidence supports; note one the AI got wrong.",
   "Award C where the baseline has real numbers AND the watch-list is verified against the capture, not taken on trust."]),
 ("Task 4", ["A4"], "Lab 7 — AI-Assisted Log Analysis and Status Reporting with Regex",
  ["Build regex with the Regex Generator to extract source IP, destination port, timestamp and error code from contoso-network.log; count each error type.",
   "AI prompt: draft a status report — overall health, whether it meets 99% availability, top three issues, a recommended action each.",
   "Verify every figure in the AI draft against the evidence table; correct anything overstated; finalise as your own.",
   "Award C where the evidence is extracted with regex AND the report's figures are verified against it."]),
 ("Task 5", ["A5"], "Labs 9 & 10 — Troubleshooting and the AI-reviewed capstone design",
  ["Diagnose the fault: contoso-fault.txt shows a 169.254 APIPA address and no gateway; loopback pings but 8.8.8.8 fails — DHCP failure. Next command to confirm; fix is to restore DHCP/lease.",
   "AI copilot: paste the ipconfig/ping output; confirm the diagnosis against the seven-step process; state where your judgement went beyond the AI.",
   "Validate the whole design: run an AI design review (as assessor and attacker), resolve every weakness or own the acceptance, complete the readiness checklist — evidence, not opinion.",
   "Award C where the fault is correctly diagnosed (DHCP/APIPA), the AI is used with verification, and the design is validated with recorded evidence."]),
]

# --------------------------------------------------------------- coverage check
def check_coverage():
    kcov = set(k for _,ks,_,_ in WRITTEN for k in ks)
    acov = set(a for _,as_,_,_,_ in CS_Q for a in as_)
    miss_k = [k for k in ALL_K if k not in kcov]
    miss_a = [a for a in ALL_A if a not in acov]
    print("WA covers K:", sorted(kcov), "| CS covers A:", sorted(acov))
    assert not miss_k, f"WA missing knowledge codes: {miss_k}"
    assert not miss_a, f"CS missing ability codes: {miss_a}"
    print("Coverage OK — every K and every A is assessed.")

# --------------------------------------------------------------- builders
def cover(d, kind_subtitle):
    prodoc.style_headings(d)
    prodoc.add_cover_page(d, kind_subtitle, TITLE, VER.lstrip("v"),
                          org_logo=ORG_LOGO, course_logo=None, course_code=COURSE_CODE)

def build_wa_paper():
    d = new_doc(); cover(d, "Written Assessment (SAQ)")
    page2(d, "1 hour", [
        "1. This is an individual, open-book written assessment of underpinning knowledge (K1–K4).",
        "2. A total of 1 hour is given to complete this Written Assessment.",
        "3. Answer all 12 questions in your own words in the space provided.",
        "4. All questions are based on the concepts taught in the course slides.",
        "5. The knowledge code(s) assessed are shown in brackets after each question.",
    ])
    title_line(d, "Written Assessment (SAQ) — Knowledge (K1–K4)")
    line(d, "Answer all questions.", bold=True, size=12, after=8)
    for i,(q,ks,_,_) in enumerate(WRITTEN,1):
        runs(d, [(f"Q{i}. ", True), (q+" ", False), (f"({', '.join(ks)})", True)], after=3)
        answer_box(d, 4)
        if i % 2 == 0 and i != len(WRITTEN): page_break(d)   # 2 per page
    prodoc.add_page_numbers(d)
    out = os.path.join(OUT, f"WA (SAQ) - {TITLE} - {VER}.docx"); d.save(out); return out

def build_wa_answers():
    d = new_doc(); cover(d, "Written Assessment (SAQ) — Answer Key")
    line(d, "Written Assessment (SAQ) — Answer Key & Marking Guide", bold=True, size=13, color=BRAND, after=4, align=AL.CENTER)
    line(d, f"{TITLE}  ·  {COURSE_CODE}  ·  {VER}", size=10, color=GREY, after=8, align=AL.CENTER)
    line(d, "Award the mark where the candidate covers the key points below; wording will vary. Every item "
            "is taught in the slides (source shown in brackets). Knowledge codes are repeated per question.", after=8)
    for i,(q,ks,src,points) in enumerate(WRITTEN,1):
        runs(d, [(f"Q{i}. ", True), (q+" ", False), (f"({', '.join(ks)})", True)], after=2)
        runs(d, [("Source: ", True), (src, False)], after=3)
        for p in points: bullet(d, p)
        line(d, "", after=4)
        page_break(d)   # one answer per page
    prodoc.add_page_numbers(d)
    out = os.path.join(OUT, f"Answer to WA (SAQ) - {TITLE} - {VER}.docx"); d.save(out); return out

def scenario_block(d):
    line(d, "C. Case Study Scenario", bold=True, size=12, after=4)
    line(d, SCENARIO, after=6)
    line(d, SCENARIO_TAIL, after=10)

def build_cs_paper():
    d = new_doc(); cover(d, "Case Study (CS)")
    page2(d, "1 hour", [
        "1. This is an individual, open-book practical case-study assessment of ability (A1–A5).",
        "2. A total of 1 hour is given to complete this Case Study.",
        "3. Base every answer on the Contoso Pte Ltd scenario and the provided mock data.",
        "4. Build the work where you can; otherwise describe the exact steps, tools and verification.",
        "5. All five tasks reuse the techniques you practised in the hands-on labs; the ability code(s) are shown after each task.",
    ])
    title_line(d, "Case Study (CS) — Practical Ability (A1–A5)")
    scenario_block(d)
    for label,as_,cite,body,box in CS_Q:
        runs(d, [(f"{label} ({', '.join(as_)}, {cite}). ", True), (body, False)], after=4)
        answer_box(d, box)
        page_break(d)   # one task per page (long boxes)
    prodoc.add_page_numbers(d)
    out = os.path.join(OUT, f"CS - {TITLE} - {VER}.docx"); d.save(out); return out

def build_cs_answers():
    d = new_doc(); cover(d, "Case Study (CS) — Answer Key")
    line(d, "Case Study (CS) — Model Answers & Marking Guide", bold=True, size=13, color=BRAND, after=4, align=AL.CENTER)
    line(d, f"{TITLE}  ·  {COURSE_CODE}  ·  {VER}", size=10, color=GREY, after=8, align=AL.CENTER)
    line(d, "Note to assessor: each task maps to one or more ability criteria (A1–A5) and to the lab whose "
            "procedure is the model answer. Award Competent (C) where the candidate produces or correctly "
            "describes a working build that covers the points in the model answer; tool clicks and wording vary.", after=8)
    scenario_block(d)
    for label,as_,lab_ref,steps in CS_A:
        line(d, f"{label} ({', '.join(as_)}) — Model Answer", bold=True, size=12, color=BRAND, after=2)
        runs(d, [("Reference: ", True), (lab_ref, False)], after=4)
        for s in steps: bullet(d, s)
        line(d, "", after=4)
        page_break(d)
    prodoc.add_page_numbers(d)
    out = os.path.join(OUT, f"Answer to CS - {TITLE} - {VER}.docx"); d.save(out); return out

if __name__ == "__main__":
    check_coverage()
    os.makedirs(OUT, exist_ok=True)
    for fn in (build_wa_paper, build_wa_answers, build_cs_paper, build_cs_answers):
        print("Wrote", fn())
