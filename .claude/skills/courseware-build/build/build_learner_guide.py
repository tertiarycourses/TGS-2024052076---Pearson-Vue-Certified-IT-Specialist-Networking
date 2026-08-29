#!/usr/bin/env python3
"""Generate the CompTIA PenTest+ (PT0-003) Learner Guide as BOTH a Markdown mirror (LG-*.md at repo
root) and a DOCX (courseware/LG-*.docx) from one source, so they never diverge.

House format: cover page, Document Version Control Record, auto TOC, Arial 11pt
body, one section per lab (Objective · Goal · What you'll build · Step-by-step
with commands · Test it), plus setup, exam-prep and glossary. All content is
driven by course_data + the domain data files, keeping the LG 100% aligned with
the slide deck, Lesson Plan and labs.
"""
import os, sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import course_data as C
from data_domain1 import DOMAIN1; from data_domain2 import DOMAIN2
from data_domain3 import DOMAIN3; from data_domain4 import DOMAIN4
from data_domain5 import DOMAIN5
ACT=DOMAIN1+DOMAIN2+DOMAIN3+DOMAIN4+DOMAIN5
NLABS=len(ACT)
import prodoc
def _find_repo(start):
    env=os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d=start
    for _ in range(8):
        d=os.path.dirname(d)
        if os.path.isdir(os.path.join(d,"courseware")) and os.path.isdir(os.path.join(d,"labs")): return d
    return os.path.dirname(os.path.dirname(HERE))
REPO=_find_repo(HERE); ASSETS=os.path.join(os.path.dirname(HERE),"assets")

# ---------------- block DSL (single content stream → MD + DOCX) ----------------
B=[]
def h1(t): B.append(("h1",t))
def h2(t): B.append(("h2",t))
def h3(t): B.append(("h3",t))
def p(t):  B.append(("p",t))
def bullets(xs): B.append(("bullets",xs))
def steps(xs): B.append(("steps",xs))
def code(t): B.append(("code",t))
def note(t): B.append(("note",t))
def rule(): B.append(("rule",))
def img(path, caption): B.append(("img", path, caption))

# per-lab workflow screenshot (relative to repo root) + caption
LAB_IMG={
 1:("labs/images/ipcalculator.png","The IP Calculator showing the Contoso staff subnet 192.168.10.0/24 — network, broadcast, host range and mask used to scope the device configuration."),
 2:("labs/images/ai-assistant.png","The generative AI assistant drafting a device configuration, with the mandatory verify-before-you-apply step highlighted."),
 3:("labs/images/ai-assistant.png","The generative AI assistant used to challenge and justify the topology and access design before it is finalised."),
 4:("labs/images/ai-assistant.png","The generative AI assistant validating switch/router and media choices against distance and speed limits."),
 5:("labs/images/pcapanalyzer.png","The PCAP Analyzer reading the Contoso capture — protocol mix, top talkers and conversations that form the performance baseline."),
 6:("labs/images/ipcalculator.png","The IP Calculator used to carve and validate each Contoso segment's subnet, gateway, broadcast and host range."),
 7:("labs/images/regexgenerator.png","The Regex Generator extracting IPv4 addresses from Contoso network-log lines — the evidence for the status report."),
 8:("labs/images/ai-assistant.png","The generative AI assistant fact-checking the ports, DNS records and IPv6 abbreviations before they go into a report."),
 9:("labs/images/ai-assistant.png","The generative AI assistant reading command output to name the likely cause and the next troubleshooting step."),
 10:("labs/images/ipcalculator.png","The IP Calculator validating the capstone addressing plan segment by segment, with no overlaps and every gateway inside its subnet."),
}

# ---------------- content ----------------
h1("Introduction")
p(f"This Learner Guide accompanies the WSQ course {C.TITLE} ({C.COURSE_CODE}), conducted by {C.ORG}. "
  f"It provides detailed, step-by-step instructions for all {NLABS} hands-on labs, organised by the five "
  f"learning units of the TSC {C.TSC_TITLE} ({C.TSC_CODE}). Every lab maps to a knowledge and ability "
  "statement and is completed using free, browser-based networking tools and a generative AI assistant "
  "as your copilot.")
p("The theme of the course is simple: an AI assistant makes every core networking task — configuring "
  "devices, planning access, monitoring performance, reporting status and testing reliability — faster, "
  "provided you verify what it produces. In every lab you follow the same discipline: describe the task, "
  "let the AI generate a draft, verify it against a primary source (vendor documentation, the IP "
  "Calculator, a packet capture or a live command), correct anything unsupported, and only then apply it. "
  "You remain accountable for the network, not the AI.")
p("Use this guide alongside the course slides and the lab files in the labs/ folder of the course "
  "repository. Run commands only on your own device or an instructor-provided lab environment, and never "
  "scan or configure a network you do not own or manage.")

h1("Course Learning Outcomes")
bullets(C.LEARNING_OUTCOMES)

h1("Before You Start — Environment Setup")
h3("What you need")
bullets([
 "A laptop running Windows or macOS, with a terminal / Command Prompt and a modern web browser.",
 "A generative AI assistant — Claude (claude.ai), ChatGPT (chat.openai.com) or Microsoft Copilot. Any one is fine; the lab prompts are the same for all three.",
 "The IP Calculator — https://alfredang.github.io/ipcalculator/ — for subnet and addressing planning.",
 "The PCAP Analyzer — https://alfredang.github.io/pcapanalyzer/ — to read packet captures in the browser.",
 "The Regex Generator — https://alfredang.github.io/regexgenerator/ — to build log-parsing patterns from plain English.",
 "The lab repository cloned from GitHub — the link is on your LMS course page. Each lab has its own folder with a script, a prompt-instructions PDF and mock data.",
])
h3("How to work with the AI assistant")
p("Open your chosen assistant in a browser tab and keep it beside the tool you are using. A good prompt "
  "gives the AI a role, the exact requirement, the constraints, and an instruction to flag anything you "
  "must verify. The example below is the pattern used throughout this guide.")
code("Role:  You are a network engineer reviewing a device configuration.\nRequirement:  Draft a baseline config for <device> with <these settings>.\nConstraint:  Explain each line, and flag anything vendor-specific\n              or that I must set for my own environment.")
h3("The verify-then-trust rule (applies to every lab)")
bullets([
 "Describe the task or paste the raw data (a requirement, a capture summary, a log, a command's output).",
 "Let the AI generate the draft — a config, a plan, a summary, a regex or a diagnosis.",
 "Verify every line or claim against a primary source before you rely on it.",
 "Correct or remove anything the AI produced that you cannot support.",
 "Apply the verified result, and record what you changed and why.",
 "Never apply an AI-suggested configuration, address or port that you have not checked — a confident, plausible, wrong answer is the most dangerous kind.",
])
h3("Conventions used in every lab")
bullets([
 "Commands shown for Windows use Command Prompt / PowerShell; the Linux/macOS equivalent is given where it differs (e.g. ipconfig vs ip addr).",
 "Placeholders such as <device>, <segment> and <ip> are replaced with your own lab values.",
 "Each lab produces a deliverable you save in your learner folder — a table, a config record, a diagram or a report.",
 "The Contoso Small Office Network is the running case study; its mock data is in the labs/data/ folder.",
 "Where a lab uses AI, the exact prompt is given — adapt it to your environment, then verify the answer.",
])

# ---------------- per-topic, per-lab ----------------
TOPICS_BY_NUM={t["num"]:t for t in C.TOPICS}
for t in C.TOPICS:
    h1(f"Topic {t['code']} — {t['title']}  ({t['weighting']})")
    p(t["subtitle"])
    h3("Key concepts")
    bullets([(f"{c[0]} — {c[1]}" if isinstance(c,tuple) else c) for c in t["concepts"]])
    for a in [x for x in ACT if x["topic"]==t["num"]]:
        h2(f"Lab {a['num']} — {a['title']}")
        p(f"Skills mapping: {a['objective']}.")
        p(f"Goal: {a['desc']}")
        h3("What you'll build")
        p(a["build"]+f"   (Tools: {a['services']}.)")
        if a["num"] in LAB_IMG:
            _ip,_cap=LAB_IMG[a["num"]]; img(_ip,f"Figure {a['num']}. {_cap}")
        h3("Step-by-step")
        st=[]
        for i,(instr,cmd) in enumerate(a["steps"],1):
            st.append((instr,cmd))
        steps(st)
        h3("Verify — Test it")
        p(a["test"])
        note(f"The lab script, the AI prompt-instructions PDF and the mock data are in labs/lab-{a['num']:02d}-*/. "
             f"Only configure or test networks you own or are authorised to manage, and verify every AI-suggested answer before you apply it.")
        rule()

h1("The Networking Tools You'll Use")
p("Three free, browser-based tools give you ground truth in the labs. The AI assistant then interprets, "
  "plans and reports on top of what the tools show — the tool supplies the facts, the AI supplies the synthesis, "
  "and you supply the judgement.")
h3("IP Calculator — https://alfredang.github.io/ipcalculator/")
bullets([
 "Enter any CIDR block (for example 192.168.10.0/24) and read the network address, broadcast address, usable host range, host count and subnet mask.",
 "Used in Labs 1, 3, 6 and 10 to carve the Contoso address space into per-segment subnets and to validate that no ranges overlap and every gateway sits inside its subnet.",
 "The output is the authoritative check against any addressing plan an AI assistant proposes.",
])
h3("PCAP Analyzer — https://alfredang.github.io/pcapanalyzer/")
bullets([
 "Load a packet capture (.pcap / .pcapng) entirely in the browser — nothing is uploaded to a server.",
 "Reads the protocol distribution, the top talkers and the conversations, so you can answer 'what is actually on this link?' in seconds.",
 "Used in Lab 5 to baseline normal traffic; its summary is what you hand to the AI assistant to flag deviations.",
])
h3("Regex Generator — https://alfredang.github.io/regexgenerator/")
bullets([
 "Describe a log field in plain English (for example 'an IPv4 address' or 'a timestamp') and get a tested regular expression back.",
 "Used in Lab 7 to extract IPs, ports, timestamps and error codes from a raw network log into an evidence table.",
 "Lets you parse logs correctly without hand-crafting a regex by trial and error.",
])
rule()

h1("Working Safely and Responsibly with AI")
bullets([
 "Verify before you apply: an AI assistant can state a wrong port, command or address with complete confidence. Check every configuration line, address and fact against a primary source.",
 "Never paste secrets: do not put passwords, API keys, real customer data or production credentials into a public AI assistant.",
 "The AI does not know your network: it has never seen your addressing, policy or vendor. You supply the ground truth, and you own the result.",
 "Configure only what you manage: run commands and apply configurations only on your own device or an instructor-provided lab environment.",
 "Keep a record: note what the AI produced, what you changed, and why — the record is your evidence of due diligence.",
])
rule()

h1("Assessment Preparation")
bullets([
 "First pass: complete every lab, following this guide step by step and saving each deliverable.",
 "Second pass: redo the labs until the tool workflow and the verify-then-trust habit are automatic.",
 "Review the networking vocabulary — OSI/TCP-IP layers, well-known ports, DNS records, IPv6 types, NAT and topologies — so your short answers are exact.",
 "Be ready, for any AI-suggested answer, to say what you would verify before applying it — this is what the Case Study rewards.",
 "Sharpen your readiness with the Tertiary Infotech practice exam at https://exams.tertiaryinfotech.com.",
 "The assessment is open book: bring these slides and this Learner Guide.",
])

h1("Glossary")
gl=[
 ("Host / endpoint","Any device with an address on the network — a laptop, server, printer, phone or sensor."),
 ("Switch","A device that moves frames within a network segment and learns which MAC address is on which port."),
 ("Router","A device that moves packets between segments/subnets and chooses the path; it enforces the boundary between zones."),
 ("Firewall","The policy enforcement point between zones — it decides which traffic is allowed to cross."),
 ("VLAN","Virtual LAN — a logical segment that separates traffic (e.g. staff, guest, server) on shared switch hardware."),
 ("Subnet","A range of IP addresses defined by a network address and mask/prefix (e.g. 192.168.10.0/24)."),
 ("Default gateway","The router address a host uses to reach anything outside its own subnet."),
 ("Broadcast address","The last address in a subnet, used to reach every host on that subnet at once."),
 ("DNS","Domain Name System — resolves human names (www.example.com) to IP addresses using records such as A, AAAA, MX and CNAME."),
 ("DHCP","Dynamic Host Configuration Protocol — automatically hands a client its IP address, mask, gateway and DNS server."),
 ("NAT / PAT","Network / Port Address Translation — lets private hosts share a public IP; PAT distinguishes them by port."),
 ("Well-known port","A standard port number identifying a service (e.g. HTTP 80, HTTPS 443, SSH 22, DNS 53)."),
 ("OSI / TCP-IP model","Layered reference models used to describe where a problem sits and how data is encapsulated across the stack."),
 ("IPv6","The 128-bit successor to IPv4; drops broadcast and adds link-local (fe80) and global-unicast address types."),
 ("Baseline","A recorded picture of normal latency, throughput and traffic mix, against which deviations are detected."),
 ("Generative AI assistant","An AI copilot (Claude, ChatGPT or Copilot) used to draft, review, analyse and explain — whose output you always verify."),
 ("Verify-then-trust","The discipline of checking every AI-generated answer against a primary source before relying on it."),
]
B.append(("dl",gl))

# ---------------- render Markdown ----------------
def _anchor(txt):
    return "".join(ch.lower() if ch.isalnum() else ("-" if ch in " -" else "") for ch in txt)

def render_md():
    out=[f"# {C.TITLE} — Learner Guide",""]
    out.append(f"**WSQ Course Code:** {C.COURSE_CODE}  |  **Conducted by:** {C.ORG} ({C.UEN.replace('UEN: ','UEN ')})  |  **Version {C.VERSION} · {C.VERSION_DATE}**")
    out.append("")
    # TOC (h1 + h2)
    out.append("## Contents"); out.append("")
    for kind,*rest in B:
        if kind=="h1": out.append(f"- [{rest[0]}](#{_anchor(rest[0])})")
        elif kind=="h2": out.append(f"  - [{rest[0]}](#{_anchor(rest[0])})")
    out.append("")
    for kind,*rest in B:
        if kind=="h1": out+=["",f"## {rest[0]}",""]
        elif kind=="h2": out+=["",f"### {rest[0]}",""]
        elif kind=="h3": out+=[f"**{rest[0]}**",""]
        elif kind=="p": out+=[rest[0],""]
        elif kind=="bullets": out+=[f"- {x}" for x in rest[0]]+[""]
        elif kind=="steps":
            for i,(instr,cmd) in enumerate(rest[0],1):
                out.append(f"{i}. {instr}")
                if cmd: out+=["",f"   ```bash",f"   {cmd}","   ```",""]
            out.append("")
        elif kind=="code": out+=["```bash",rest[0],"```",""]
        elif kind=="note": out+=[f"> **Note:** {rest[0]}",""]
        elif kind=="img": out+=[f"![{rest[1]}]({rest[0]})","",f"*{rest[1]}*",""]
        elif kind=="rule": out+=["---",""]
        elif kind=="dl":
            for term,defn in rest[0]: out.append(f"- **{term}** — {defn}")
            out.append("")
    return "\n".join(out)

MD_OUT=os.path.join(REPO,f"LG-{C.SHORT_TITLE}.md")
with open(MD_OUT,"w") as f: f.write(render_md())
print("Saved",MD_OUT)

# ---------------- render DOCX ----------------
BRAND=RGBColor(0x1F,0x6F,0xEB); DARK=RGBColor(0x11,0x18,0x27); GREY=RGBColor(0x55,0x5B,0x66)
INKCODE=RGBColor(0x0B,0x30,0x60)
doc=Document()
normal=doc.styles["Normal"]; normal.font.name="Arial"; normal.font.size=Pt(11)
prodoc.style_headings(doc)
prodoc.add_cover_page(doc,"LEARNER GUIDE",C.TITLE,C.VERSION.lstrip("v"),
                      org_logo=os.path.join(ASSETS,"tertiary-infotech-logo.png"),
                      course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc,[
 (C.VERSION.lstrip("v"),C.VERSION_DATE,f"Initial release — {C.TITLE} Learner Guide covering all {NLABS} AI-assisted hands-on labs, aligned to the TSC {C.TSC_TITLE} ({C.TSC_CODE}).",C.TRAINER),
])
prodoc.add_toc(doc)

def code_para(text):
    for line in text.split("\n"):
        para=doc.add_paragraph(); prodoc._shade_para(para) if hasattr(prodoc,"_shade_para") else None
        r=para.add_run(line); r.font.name="Consolas"; r.font.size=Pt(9.5); r.font.color.rgb=INKCODE

for kind,*rest in B:
    if kind=="h1": doc.add_heading(rest[0],level=1)
    elif kind=="h2": doc.add_heading(rest[0],level=2)
    elif kind=="h3":
        para=doc.add_paragraph(); r=para.add_run(rest[0]); r.bold=True; r.font.size=Pt(11); r.font.color.rgb=BRAND
    elif kind=="p": doc.add_paragraph(rest[0])
    elif kind=="bullets":
        for x in rest[0]: doc.add_paragraph(x,style="List Bullet")
    elif kind=="steps":
        for i,(instr,cmd) in enumerate(rest[0],1):
            para=doc.add_paragraph(style="List Number"); para.add_run(instr)
            if cmd: code_para(cmd)
    elif kind=="code": code_para(rest[0])
    elif kind=="img":
        from docx.shared import Inches as _In
        from docx.enum.text import WD_ALIGN_PARAGRAPH as _AL
        ipath=os.path.join(REPO,rest[0])
        if os.path.exists(ipath):
            pic=doc.add_paragraph(); pic.alignment=_AL.CENTER
            pic.add_run().add_picture(ipath,width=_In(6.0))
            cap=doc.add_paragraph(); cap.alignment=_AL.CENTER
            cr=cap.add_run(rest[1]); cr.italic=True; cr.font.size=Pt(9); cr.font.color.rgb=GREY
    elif kind=="note":
        para=doc.add_paragraph(); r=para.add_run("Note: "); r.bold=True; r.font.color.rgb=BRAND
        para.add_run(rest[0]).font.size=Pt(10)
    elif kind=="rule": doc.add_paragraph("")
    elif kind=="dl":
        for term,defn in rest[0]:
            para=doc.add_paragraph(style="List Bullet")
            r=para.add_run(term+" — "); r.bold=True; para.add_run(defn)

prodoc.add_page_numbers(doc)
prodoc.enable_update_fields(doc)
DOCX_OUT=os.path.join(REPO,"courseware",f"LG-{C.SHORT_TITLE}.docx")
doc.save(DOCX_OUT)
print("Saved",DOCX_OUT)
