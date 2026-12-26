#!/usr/bin/env python3
"""County-agnostic case brief builder.

Turns a structured JSON case file of verified public-record findings into a
self-contained, single-file HTML story brief (printable to PDF) and, optionally,
a matching Markdown brief. Standard library only; no network access.

Usage:
  python3 -B build_case_brief.py --input case.json --output-html brief.html \
      [--output-md brief.md] [--audience general|reporter|auditor|public_comment] \
      [--fail-on-safety-warning] [--verbose-hashes]

Every item rendered by this tool should be treated as a public-record anomaly
or lead that requires primary-record verification, never as proof of wrongdoing.
"""
import argparse
import html
import json
import math
import re
import sys

AUDIENCES = ("general", "reporter", "auditor", "public_comment")

AUDIENCE_LABELS = {
    "general": "Shareable Civic Dossier",
    "reporter": "5-Minute Reporter Verification Brief",
    "auditor": "State Auditor / Inspector General Referral Summary",
    "public_comment": "3-Minute Public Comment Speaking Script",
}

# Accusatory legal terms that citizens should review before publishing.
# Each entry is (label, regex fragment). Fragments cover plural and inflected forms.
SAFETY_PATTERNS = (
    ("corrupt", r"corrupt(?:s|ed|ing|ion|ions|ly)?"),
    ("bribe", r"brib(?:e|es|ed|ing|ery|eries)"),
    ("guilty", r"guilty"),
    ("illegal scheme", r"illegal[\s\-]+schemes?"),
    ("illegal", r"illegal(?:ly|ity)?"),
    ("kickback", r"kickbacks?"),
    ("fraud", r"frauds?"),
    ("fraudulent", r"fraudulent(?:ly)?"),
    ("fraudster", r"fraudsters?"),
    ("embezzle", r"embezzl(?:e|es|ed|ing|er|ers|ement|ements)"),
    ("criminal scheme", r"criminal[\s\-]+schemes?"),
    ("rigged", r"rig(?:ged|ging)"),
    ("pay-to-play scheme", r"pay[\s\-]+to[\s\-]+play(?:[\s\-]+schemes?)?"),
    ("felony", r"felon(?:y|ies)"),
    ("conspiracy", r"conspirac(?:y|ies)"),
)
SAFETY_TERMS = tuple(label for label, _ in SAFETY_PATTERNS)
SAFETY_FIELDS = (
    "title", "subtitle", "summary", "why_it_matters", "timeline", "receipts",
    "open_questions", "context_notes", "speaking_notes",
    "headline_amount", "headline_amount_label", "headline_amount_caption", "kpis",
    "audience", "caveat", "hook",
)
# Neutral disclaimer phrases that are masked (same length, so offsets stay valid)
# before matching, so real accusatory uses elsewhere are still caught.
NEUTRAL_DISCLAIMER_PHRASES = (
    "not proof of fraud",
    "never proof of fraud",
    "never as proof of fraud",
    "not proof of illegal",
    "never proof of illegal conduct",
    "not proof of illegal conduct",
    "never proof of wrongdoing",
    "not proof of wrongdoing",
    "never as proof of wrongdoing",
)
_NEUTRAL_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(p).replace(r"\ ", r"\s+")
                        for p in sorted(NEUTRAL_DISCLAIMER_PHRASES, key=len, reverse=True)) + r")\b",
    re.IGNORECASE,
)
_SAFETY_RE = re.compile(
    r"\b(?:" + "|".join(frag for _, frag in
                        sorted(SAFETY_PATTERNS, key=lambda x: len(x[1]), reverse=True)) + r")\b",
    re.IGNORECASE,
)

MANDATORY_CAVEAT = (
    "Lawful & Evidentiary Caveat: Every item in this brief is a public-record "
    "anomaly or lead that requires primary-record verification, never proof of "
    "wrongdoing by any person, official, or organization. Check each cited record "
    "before drawing conclusions."
)

# Executive layout limits (the brief is designed to print on two Letter pages).
MAX_TIMELINE = 6
MAX_RECEIPTS = 7
MAX_QUESTIONS = 4
MAX_CONTEXT = 3
HASH_PREFIX_LEN = 8

SPEAKING_WPM = 140
TIMING_CUES = ("[0:00\u20130:30]", "[0:30\u20131:45]", "[1:45\u20132:45]", "[2:45\u20133:00]")
TIMING_LABELS = (
    "Opening: what the records show",
    "The records, in order",
    "Questions for officials",
    "Closing request",
)


class CaseError(Exception):
    pass


# ---------------------------------------------------------------- utilities
def esc(value):
    return html.escape("" if value is None else str(value), quote=True)


def md_text(value):
    s = "" if value is None else str(value)
    return s.replace("|", "\\|").replace("\n", " ")


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def text_of(value):
    """Flatten a string / list / dict into plain text pieces."""
    out = []
    if value is None:
        return out
    if isinstance(value, str):
        out.append(value)
    elif isinstance(value, dict):
        for k in sorted(value):
            out.extend(text_of(value[k]))
    elif isinstance(value, list):
        for v in value:
            out.extend(text_of(v))
    else:
        out.append(str(value))
    return out


def walk_strings(value, path):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k in value:
            yield from walk_strings(value[k], path + "." + str(k))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from walk_strings(v, path + "[" + str(i) + "]")


def safety_scan(case):
    warnings = []
    for field in SAFETY_FIELDS:
        if field not in case:
            continue
        for path, text in walk_strings(case[field], field):
            masked = _NEUTRAL_RE.sub(lambda m: " " * len(m.group(0)), text)
            for m in _SAFETY_RE.finditer(masked):
                warnings.append((path, m.group(0)))
    return warnings


def word_count(text):
    return len([w for w in re.split(r"\s+", text.strip()) if w])


def speaking_time(words, wpm=SPEAKING_WPM):
    seconds = int(math.ceil(words * 60.0 / wpm)) if words else 0
    return seconds // 60, seconds % 60


def esc_hash(value):
    """HTML-escape a hex digest and allow a line break only at its midpoint."""
    s = esc(value)
    if len(s) == 64 and all(ch in "0123456789abcdefABCDEF" for ch in s):
        return s[:32] + "<wbr>" + s[32:]
    return s


def esc_break(value):
    """HTML-escape text and allow line breaks after filename separators (_, -, /, .)."""
    s = esc(value)
    return re.sub(r"([_/.-])(?=[^\\s<])", lambda m: m.group(1) + "<wbr>", s)


def safe_href(url):
    u = (url or "").strip()
    if re.match(r"^(https?://|mailto:)", u, re.IGNORECASE):
        return u
    if u and not re.match(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:", u) and not u.startswith("//"):
        return u  # relative reference
    return ""


# ---------------------------------------------------------------- validation
def load_case(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            case = json.load(fh)
    except OSError as exc:
        raise CaseError("cannot read input: " + str(exc))
    except ValueError as exc:
        raise CaseError("input is not valid JSON: " + str(exc))
    if not isinstance(case, dict):
        raise CaseError("input JSON must be an object")
    for key in ("title", "summary"):
        if not isinstance(case.get(key), str) or not case.get(key).strip():
            raise CaseError("missing required string field: " + key)
    for key in ("kpis", "timeline", "receipts", "open_questions", "context_notes"):
        if key in case and not isinstance(case[key], list):
            raise CaseError("field must be a list: " + key)
    for key in ("timeline", "receipts", "kpis"):
        for i, item in enumerate(case.get(key, [])):
            if not isinstance(item, dict):
                raise CaseError(key + "[" + str(i) + "] must be an object")
    return case


# ---------------------------------------------------------------- content model
def build_speech(case):
    """Return four spoken segments (one per timing cue)."""
    notes = case.get("speaking_notes")
    if isinstance(notes, dict) and any(k in notes for k in ("opening", "records", "questions", "closing")):
        segs = [notes.get("opening", ""), notes.get("records", ""),
                notes.get("questions", ""), notes.get("closing", "")]
        return [" ".join(text_of(s)).strip() for s in segs]
    if isinstance(notes, list) and len(notes) == 4:
        return [" ".join(text_of(s)).strip() for s in notes]
    opening = " ".join(text_of(case.get("summary"))).strip()
    recs = []
    for ev in case.get("timeline", []):
        piece = (str(ev.get("date", "")).strip() + ": " + str(ev.get("title", "")).strip()).strip(": ")
        if piece:
            recs.append(piece + ".")
    questions = " ".join("Question " + str(i) + ": " + " ".join(text_of(q)).strip()
                         for i, q in enumerate(case.get("open_questions", [])[:3], 1))
    closing = ("I respectfully ask that these questions be answered from the primary records. "
               "These items are public-record leads to verify, not proof of wrongdoing. Thank you.")
    return [opening, " ".join(recs), questions, closing]


def status_class(status):
    s = (status or "").lower()
    if "unverif" in s or "hypoth" in s or "lead" in s:
        return "st-lead"
    if "context" in s or "calculated" in s or "derived" in s:
        return "st-context"
    if "verified" in s:
        return "st-verified"
    return "st-context"


def short_hash(value, verbose=False):
    """Full digest when verbose; otherwise the first 8 hex characters plus an ellipsis."""
    s = "" if value is None else str(value).strip()
    if verbose or not s:
        return s
    if len(s) == 64 and all(ch in "0123456789abcdefABCDEF" for ch in s):
        return s[:HASH_PREFIX_LEN] + "…"
    return s


def milestone_text(ev):
    """One plain sentence for a timeline milestone (title, plus description if present)."""
    if ev.get("milestone"):
        return str(ev["milestone"]).strip()
    title = str(ev.get("title", "")).strip()
    desc = str(ev.get("description", "")).strip()
    if title and desc:
        return title.rstrip(".") + ". " + desc
    return title or desc


def receipt_rows(case):
    rows = []
    for r in case.get("receipts", []):
        rows.append({
            "date": str(r.get("date", "")),
            "item": str(r.get("item", r.get("description", ""))),
            "amount": str(r.get("amount", "")),
            "citation": str(r.get("citation", "")),
            "sha256": str(r.get("sha256", "")),
            "source_link": str(r.get("source_link", "") or ""),
            "status": str(r.get("status", "")),
        })
    return rows


def verified_points(case, aud):
    pts = as_list(aud.get("verified_points"))
    if pts:
        return pts
    return [
        (str(r.get("date", "")) + " \u2014 " + str(r.get("item", "")) +
         ((" (" + str(r.get("amount")) + ")") if r.get("amount") else "")).strip(" \u2014")
        for r in case.get("receipts", []) if "verified" in str(r.get("status", "")).lower()
        and "unverif" not in str(r.get("status", "")).lower()
    ]


DEFAULT_CHECKLIST = [
    "Obtain the cited agenda, minutes, deed, and payment records from the official custodian or public portal.",
    "Match each date, amount, and name in this brief to the cited page, row, or book/page.",
    "Recompute each SHA-256 hash of your downloaded copy and compare it with the receipts table.",
    "Ask the officials the open questions above and record the answers with dates.",
    "Treat every item as a lead to verify, never as proof of wrongdoing.",
]
DEFAULT_SCOPE = ("Review the cited public records to determine whether the transactions described "
                 "in this brief followed applicable procedures and are fully documented.")
DEFAULT_TOUCHPOINTS = [
    "Applicable surplus-property, procurement, or grant-administration procedures.",
    "Documentation of valuation, consideration, and approvals.",
    "Completeness and retention of the underlying records.",
]

# ---------------------------------------------------------------- HTML
CSS = """
:root{--navy:#0f2342;--navy2:#1b365d;--crimson:#a61c2b;--slate:#475569;--white:#ffffff;--tint:#f8fafc;--line:#e2e8f0;}
*{box-sizing:border-box;}
html,body{margin:0;padding:0;background:#eef2f7;color:#1e293b;}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:15px;line-height:1.5;}
.page{max-width:980px;margin:24px auto;background:var(--white);padding:36px 44px 32px;border-top:6px solid var(--navy);box-shadow:0 1px 4px rgba(15,35,66,.12);}
h1,h2,h3{font-family:Geo\72 gia,"Times New Roman",serif;color:var(--navy);margin:0;}
h1{font-size:26px;line-height:1.2;margin-top:12px;}
h2{font-size:19px;padding-bottom:5px;border-bottom:2px solid var(--navy);margin:22px 0 12px;}
h2 .num{color:var(--crimson);margin-right:8px;}
h3{font-size:15px;margin:12px 0 6px;}
p{margin:0 0 8px;}
code,.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12px;}
.masthead{display:flex;justify-content:space-between;align-items:center;gap:12px;border-bottom:1px solid var(--line);padding-bottom:8px;}
.brand{font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--slate);font-weight:700;}
.brand b{color:var(--crimson);}
.badge{display:inline-block;background:var(--navy);color:var(--white);font-size:11.5px;font-weight:700;letter-spacing:.04em;padding:4px 10px;border-radius:3px;text-transform:uppercase;}
.top-hook{font-family:Geo\72 gia,"Times New Roman",serif;font-size:21px;line-height:1.32;font-weight:700;color:var(--navy);margin:14px 0 0;padding:2px 0 2px 14px;border-left:5px solid var(--crimson);}
.subtitle{font-size:15px;color:var(--slate);margin-top:6px;font-family:Geo\72 gia,"Times New Roman",serif;font-style:italic;}
.meta{font-size:12px;color:var(--slate);margin-top:6px;}
.meta span+span::before{content:" · ";padding:0 4px;}
.hero{display:flex;align-items:center;gap:24px;background:var(--navy);color:var(--white);border-left:8px solid var(--crimson);border-radius:4px;padding:14px 22px;margin:14px 0 12px;break-inside:avoid;page-break-inside:avoid;}
.hero .hl{font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#f1f5f9;white-space:nowrap;}
.hero .ha{font-family:Geo\72 gia,"Times New Roman",serif;font-size:46px;font-weight:700;line-height:1;color:var(--white);white-space:nowrap;letter-spacing:-.01em;}
.hero .hc{font-size:13px;line-height:1.45;color:#e2e8f0;border-left:1px solid #475569;padding-left:20px;}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;}
.kpis.top{margin:14px 0 4px;gap:14px;}
.kpis.top .kpi{background:var(--tint);border:1px solid var(--line);border-top:5px solid var(--crimson);padding:12px 14px 11px;}
.kpis.top .kpi .v{font-size:28px;}
.kpis.top .kpi .k{font-size:12.5px;margin-top:4px;}
.kpi{border:1px solid var(--line);border-top:3px solid var(--crimson);padding:10px 12px;border-radius:3px;background:var(--white);break-inside:avoid;page-break-inside:avoid;}
.kpi .v{font-family:Geo\72 gia,"Times New Roman",serif;font-size:21px;white-space:nowrap;color:var(--navy);font-weight:700;line-height:1.2;}
.kpi .k{font-size:12.5px;color:#1e293b;font-weight:600;margin-top:3px;}
.summary-card{background:var(--tint);border:1px solid var(--line);border-left:4px solid var(--navy2);padding:12px 16px;border-radius:3px;}
.summary-card p{margin:0;font-size:15px;line-height:1.55;}
.lbl{font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:var(--navy2);margin-bottom:5px;}
.timeline{list-style:none;margin:4px 0 0;padding:0 0 0 24px;border-left:3px solid var(--navy2);position:relative;}
.timeline li{position:relative;padding:0 0 11px 12px;break-inside:avoid;page-break-inside:avoid;line-height:1.45;}
.timeline li:last-child{padding-bottom:0;}
.timeline li::before{content:"";position:absolute;left:-32px;top:5px;width:12px;height:12px;border-radius:50%;background:var(--white);border:3px solid var(--crimson);}
.timeline .d{display:inline-block;font-weight:800;color:var(--crimson);font-size:14.5px;letter-spacing:.03em;margin-right:8px;}
.timeline .t{color:#1e293b;font-size:14.5px;}
.verify-hint{font-size:12px;color:var(--slate);margin:0 0 6px;}
.cite{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11px;color:var(--slate);overflow-wrap:break-word;word-break:normal;}
table{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:6px;}
thead{display:table-header-group;}
th{background:var(--navy);color:var(--white);text-align:left;white-space:nowrap;padding:6px 8px;font-weight:600;font-size:11.5px;vertical-align:bottom;}
td{border-bottom:1px solid var(--line);padding:5px 7px;vertical-align:top;overflow-wrap:break-word;word-break:normal;}
tbody tr:nth-child(even) td{background:var(--tint);}
tr{break-inside:avoid;page-break-inside:avoid;}
td.amt{white-space:nowrap;font-variant-numeric:tabular-nums;font-weight:600;color:var(--navy);}
td.dt{white-space:nowrap;}
.hash{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:11px;color:var(--slate);white-space:nowrap;overflow-wrap:normal;word-break:normal;}
.status{display:inline-block;font-size:10.5px;font-weight:700;padding:2px 7px;border-radius:10px;border:1px solid;white-space:normal;word-break:normal;overflow-wrap:normal;}
.st-verified{color:#14532d;border-color:#86efac;background:#f0fdf4;}
.st-context{color:var(--navy2);border-color:#bfdbfe;background:#eff6ff;}
.st-lead{color:#7c2d12;border-color:#fdba74;background:#fff7ed;}
a{color:var(--navy2);}
ol.questions{padding-left:24px;margin:4px 0 12px;}
ol.questions li{margin:0 0 7px;break-inside:avoid;page-break-inside:avoid;}
.notes{background:var(--tint);border:1px solid var(--line);padding:10px 16px;border-radius:3px;margin-top:8px;}
.notes ul{margin:4px 0 0;padding-left:20px;}
.notes li{margin:0 0 5px;}
.caveat{border:2px solid var(--crimson);background:#fdf2f3;padding:9px 14px;border-radius:3px;margin-top:12px;font-size:13px;line-height:1.45;break-inside:avoid;page-break-inside:avoid;}
.caveat b{color:var(--crimson);}
.review{border:2px dashed var(--crimson);background:#fff7ed;padding:10px 14px;margin:14px 0;border-radius:3px;}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:16px;}
.box{border:1px solid var(--line);border-radius:3px;padding:10px 14px;break-inside:avoid;page-break-inside:avoid;}
.box.left{border-top:3px solid var(--navy2);}
.box.right{border-top:3px solid var(--crimson);}
.box ul,.checklist{margin:4px 0 0;padding-left:20px;}
.box li,.checklist li{margin:0 0 5px;}
.checklist{list-style:none;padding-left:0;}
.checklist li{padding-left:26px;position:relative;}
.checklist li::before{content:"";position:absolute;left:2px;top:4px;width:13px;height:13px;border:2px solid var(--navy2);border-radius:2px;}
.hook{font-family:Geo\72 gia,"Times New Roman",serif;font-size:16px;color:var(--navy);border-left:4px solid var(--crimson);padding:6px 14px;background:var(--tint);margin-bottom:10px;}
.speech{border:1px solid var(--line);border-radius:3px;padding:4px 16px 8px;}
.speech .seg{padding:8px 0;border-bottom:1px dashed var(--line);break-inside:avoid;page-break-inside:avoid;}
.speech .seg:last-child{border-bottom:none;}
.cue{display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-weight:700;color:var(--white);background:var(--crimson);padding:1px 8px;border-radius:3px;font-size:12px;margin-right:8px;}
.timing{display:flex;gap:18px;flex-wrap:wrap;background:var(--navy);color:var(--white);padding:8px 14px;border-radius:3px;font-size:13px;margin-bottom:10px;}
.footer{margin-top:6px;border-top:1px solid var(--line);padding-top:8px;font-size:11px;color:var(--slate);}
.page2{break-before:page;page-break-before:always;margin-top:28px;padding-top:8px;border-top:1px dashed var(--line);}
@media (max-width:760px){.hero{flex-direction:column;align-items:flex-start;gap:8px;}.hero .hc{border-left:none;padding-left:0;}.cols2{grid-template-columns:1fr;}.kpis{grid-template-columns:repeat(2,1fr);}.page{padding:24px 18px;margin:0;}}
@media print{
 @page{size:letter;margin:0.55in;}
 html,body{background:#ffffff;}
 body{font-size:10pt;line-height:1.45;}
 .page{max-width:none;margin:0;padding:0;border-top:none;box-shadow:none;}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact;}
 h1{font-size:16.5pt;margin-top:7px;}
 h2{font-size:13pt;margin:9px 0 6px;}
 .top-hook{font-size:13.5pt;margin-top:7px;}
 .hero{padding:9px 16px;margin:9px 0 8px;}
 .hero .ha{font-size:32pt;}
 .hero .hc{font-size:9.5pt;}
 .kpis.top .kpi .v{font-size:21pt;}
 .summary-card p{font-size:10.5pt;line-height:1.5;}
 .timeline li{padding-bottom:6px;}
 table{font-size:8.3pt;line-height:1.28;}
 td{padding:3px 6px;}
 th{padding:3px 6px;}
 .notes{padding:7px 12px;}
 .notes li{margin:0 0 3px;}
 ol.questions li{margin:0 0 4px;}
 .caveat{margin-top:8px;padding:7px 12px;}
 .page2{margin-top:0;padding-top:0;border-top:none;}
 .footer{display:none;}
 .subtitle{display:none;}
 h2{break-after:avoid;page-break-after:avoid;}
 .hero,.kpi,.summary-card,.timeline li,tr,.box,.caveat,.speech .seg,ol.questions li,.notes,.top-hook{break-inside:avoid;page-break-inside:avoid;}
 .cols2{grid-template-columns:1fr 1fr;}
 .kpis{grid-template-columns:repeat(4,1fr);}
 a{color:inherit;text-decoration:none;}
}
"""


def headline_parts(case):
    amount = str(case.get("headline_amount", "") or "").strip()
    if not amount:
        return None
    label = str(case.get("headline_amount_label", "") or "").strip() or "Public Dollars at Issue"
    caption = str(case.get("headline_amount_caption", "") or "").strip()
    return amount, label, caption


def html_hero(case):
    hp = headline_parts(case)
    if not hp:
        return []
    amount, label, caption = hp
    return ['<div class="hero"><div><div class="hl">' + esc(label) + '</div><div class="ha">' +
            esc(amount) + '</div></div>' +
            ('<div class="hc">' + esc(caption) + '</div>' if caption else "") + '</div>']


def html_kpis(case):
    kpis = case.get("kpis", [])
    if not kpis:
        return []
    out = ['<div class="kpis top">']
    for k in kpis:
        out.append('<div class="kpi"><div class="v">' + esc(k.get("value", "")) + '</div>'
                   '<div class="k">' + esc(k.get("label", "")) + '</div></div>')
    out.append('</div>')
    return out


def html_header(case, audience, warnings):
    out = ['<header>']
    out.append('<div class="masthead"><div class="brand">Public-Record <b>Case Brief</b></div>'
               '<div class="badge">' + esc(AUDIENCE_LABELS[audience]) + '</div></div>')
    out += html_hero(case)
    out.append('<h1>' + esc(case["title"]) + '</h1>')
    if case.get("subtitle"):
        out.append('<p class="subtitle">' + esc(case["subtitle"]) + '</p>')
    meta = []
    for key, label in (("jurisdiction", ""), ("case_id", "Case "), ("prepared", "Prepared ")):
        if case.get(key):
            meta.append('<span>' + esc(label + str(case[key])) + '</span>')
    if meta:
        out.append('<p class="meta">' + "".join(meta) + '</p>')
    hook = str(case.get("hook", "") or "").strip()
    if hook:
        out.append('<p class="top-hook">' + esc(hook) + '</p>')
    out.append('</header>')
    # Executive layout: the KPI stat strip (kpis / stats) is intentionally not rendered.
    if warnings:
        out.append('<div class="review"><b>Review before publishing:</b> ' + str(len(warnings)) +
                   ' potentially accusatory term(s) were detected in the draft narrative. '
                   'Replace them with neutral, record-based wording.</div>')
    return out


def html_summary(case):
    why = str(case.get("why_it_matters", "") or "").strip()
    out = ['<section id="summary"><h2><span class="num">1</span>30-Second Summary</h2>',
           '<div class="summary-card"><div class="lbl">What happened &amp; why it matters</div><p>' +
           esc(case["summary"]) + ((' ' + esc(why)) if why else "") + '</p></div>']
    out.append('</section>')
    return out


def html_timeline(case):
    out = ['<section id="timeline"><h2><span class="num">2</span>Chronological Timeline</h2>',
           '<ol class="timeline">']
    for ev in case.get("timeline", [])[:MAX_TIMELINE]:
        out.append('<li><span class="d">' + esc(ev.get("date", "")) + '</span>'
                   '<span class="t">' + esc(milestone_text(ev)) + '</span></li>')
    out.append('</ol></section>')
    return out


def receipts_note(case, verbose):
    note = str(case.get("receipts_note", "") or "").strip()
    if note:
        return note
    if verbose:
        return "Each row names the source file and the exact page, row, or deed reference, plus the full SHA-256 fingerprint of the archived copy."
    return ("Each row names the source file and the exact page, row, or deed reference. "
            "SHA-256 shows the first 8 characters of the archived copy's fingerprint; full hashes are in the case file.")


def html_receipts(case, verbose=False):
    out = ['<section id="receipts" class="page2"><h2><span class="num">3</span>Key Numbers &amp; Primary-Source Receipts</h2>',
           '<p class="verify-hint">' + esc(receipts_note(case, verbose)) + '</p>',
           '<table><thead><tr><th style="width:11%">Date</th><th style="width:36%">Record / item</th>'
           '<th style="width:13%">Amount</th><th style="width:22%">Primary-source citation</th>'
           '<th style="width:13%">SHA-256</th><th style="width:8%">Status</th></tr></thead><tbody>']
    for r in receipt_rows(case)[:MAX_RECEIPTS]:
        link = ""
        if r["source_link"]:
            href = safe_href(r["source_link"])
            if href:
                link = '<div class="cite"><a href="' + esc(href) + '">' + esc(r["source_link"]) + '</a></div>'
            else:
                link = '<div class="cite">' + esc(r["source_link"]) + '</div>'
        status = ('<span class="status ' + status_class(r["status"]) + '">' + esc(r["status"]) + '</span>'
                  if r["status"] else "")
        out.append('<tr><td class="dt">' + esc(r["date"]) + '</td><td>' + esc(r["item"]) + '</td>'
                   '<td class="amt">' + esc(r["amount"]) + '</td><td class="cite">' + esc_break(r["citation"]) + link + '</td>'
                   '<td class="hash">' + (esc_hash(r["sha256"]) if verbose else esc(short_hash(r["sha256"]))) + '</td><td>' + status + '</td></tr>')
    out.append('</tbody></table></section>')
    return out


def html_questions(case):
    out = ['<section id="questions"><h2><span class="num">4</span>Neutral Open Questions for Officials</h2>',
           '<ol class="questions">']
    for q in case.get("open_questions", [])[:MAX_QUESTIONS]:
        out.append('<li>' + esc(" ".join(text_of(q))) + '</li>')
    out.append('</ol>')
    notes = case.get("context_notes", [])
    if notes:
        out.append('<div class="notes"><div class="lbl">Context, limitations &amp; mitigating facts</div><ul>')
        for n in notes[:MAX_CONTEXT]:
            out.append('<li>' + esc(" ".join(text_of(n))) + '</li>')
        out.append('</ul></div>')
    extra = str(case.get("caveat", "") or "").strip()
    out.append('<div class="caveat"><b>Lawful &amp; Evidentiary Caveat:</b> ' +
               esc(MANDATORY_CAVEAT.split(": ", 1)[1]) + ((' ' + esc(extra)) if extra else "") + '</div>')
    out.append('</section>')
    return out


def _li(items):
    return "".join('<li>' + esc(" ".join(text_of(i))) + '</li>' for i in items)


def html_audience(case, audience, speech, verbose=False):
    aud = case.get("audience", {}) if isinstance(case.get("audience"), dict) else {}
    if audience == "general":
        return []  # the general brief ends with the questions and caveat; no checklist box
    out = ['<section id="audience"><h2><span class="num">5</span>' + esc(AUDIENCE_LABELS[audience]) + '</h2>']
    if audience == "reporter":
        hook = aud.get("reporter_hook") or case.get("summary")
        asks = as_list(aud.get("ask_officials")) or case.get("open_questions", [])
        pull = as_list(aud.get("document_pull_checklist")) or sorted({
            str(r.get("citation", "")) for r in case.get("receipts", []) if r.get("citation")})
        out.append('<div class="hook">' + esc(hook) + '</div>')
        out.append('<div class="cols2"><div class="box left"><div class="lbl">Verified public record</div><ul>' +
                   _li(verified_points(case, aud)) + '</ul></div>')
        out.append('<div class="box right"><div class="lbl">What to ask officials</div><ul>' + _li(asks) +
                   '</ul></div></div>')
        out.append('<h3>5-minute document-pull checklist</h3><ul class="checklist">' + _li(pull) + '</ul>')
    elif audience == "auditor":
        scope = aud.get("audit_scope") or DEFAULT_SCOPE
        touch = as_list(aud.get("review_touchpoints")) or DEFAULT_TOUCHPOINTS
        out.append('<h3>Audit scope</h3><p>' + esc(scope) + '</p>')
        out.append('<h3>Policy / statutory review touchpoints</h3><ul>' + _li(touch) + '</ul>')
        out.append('<h3>Primary-source custody &amp; SHA-256 verification</h3>')
        out.append('<table><thead><tr><th style="width:34%">Record / item</th><th style="width:34%">Primary-source citation</th>'
                   '<th style="width:32%">SHA-256</th></tr></thead><tbody>')
        for r in receipt_rows(case)[:MAX_RECEIPTS]:
            out.append('<tr><td>' + esc(r["item"]) + '</td><td class="cite">' + esc_break(r["citation"]) +
                       '</td><td class="hash">' + (esc_hash(r["sha256"]) if verbose else esc(short_hash(r["sha256"]))) + '</td></tr>')
        out.append('</tbody></table>')
    elif audience == "public_comment":
        words = sum(word_count(s) for s in speech)
        mins, secs = speaking_time(words)
        out.append('<div class="timing"><span>Word count: <b>' + str(words) + '</b></span>'
                   '<span>Estimated speaking time at ' + str(SPEAKING_WPM) + ' wpm: <b>' +
                   str(mins) + ' min ' + str(secs) + ' sec</b></span>'
                   '<span>Target: <b>3:00</b></span></div>')
        out.append('<div class="speech">')
        for cue, label, seg in zip(TIMING_CUES, TIMING_LABELS, speech):
            out.append('<div class="seg"><span class="cue">' + esc(cue) + '</span><b>' + esc(label) +
                       '</b><p>' + esc(seg) + '</p></div>')
        out.append('</div>')
    out.append('</section>')
    return out


def render_html(case, audience, warnings, verbose=False):
    speech = build_speech(case)
    parts = ['<!DOCTYPE html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             '<meta name="generator" content="case-brief-builder">',
             '<title>' + esc(case["title"]) + '</title>',
             '<style>' + CSS + '</style>', '</head>', '<body>', '<main class="page">']
    parts += html_header(case, audience, warnings)
    parts += html_summary(case)
    parts += html_timeline(case)
    parts += html_receipts(case, verbose)
    parts += html_questions(case)
    parts += html_audience(case, audience, speech, verbose)
    parts.append('<div class="footer">Public-record anomalies and leads to verify; never proof of wrongdoing. '
                 'Audience mode: ' + esc(audience) + '.</div>')
    parts += ['</main>', '</body>', '</html>', '']
    return "\n".join(parts)


# ---------------------------------------------------------------- Markdown
def render_md(case, audience, warnings, verbose=False):
    speech = build_speech(case)
    aud = case.get("audience", {}) if isinstance(case.get("audience"), dict) else {}
    L = []
    L.append("# " + md_text(case["title"]))
    L.append("")
    L.append("**Audience mode:** " + AUDIENCE_LABELS[audience])
    L.append("")
    if case.get("subtitle"):
        L.append("*" + md_text(case["subtitle"]) + "*")
        L.append("")
    meta = [("Prepared " + str(case[k]) if k == "prepared" else str(case[k]))
             for k in ("jurisdiction", "case_id", "prepared") if case.get(k)]
    if meta:
        L.append(" | ".join(md_text(m) for m in meta))
        L.append("")
    hook = str(case.get("hook", "") or "").strip()
    if hook:
        L.append("**" + md_text(hook) + "**")
        L.append("")
    hp = headline_parts(case)
    if hp:
        L.append("> ## " + md_text(hp[1]) + ": **" + md_text(hp[0]) + "**")
        if hp[2]:
            L.append(">")
            L.append("> " + md_text(hp[2]))
        L.append("")
    if warnings:
        L.append("> **Review before publishing:** " + str(len(warnings)) +
                 " potentially accusatory term(s) were detected in the draft narrative.")
        L.append("")
    L.append("## 1. 30-Second Summary")
    L.append("")
    L.append("**What happened & why it matters**")
    L.append("")
    why = str(case.get("why_it_matters", "") or "").strip()
    L.append(md_text(case["summary"]) + ((" " + md_text(why)) if why else ""))
    L.append("")
    L.append("## 2. Chronological Timeline")
    L.append("")
    for ev in case.get("timeline", [])[:MAX_TIMELINE]:
        L.append("- **" + md_text(ev.get("date", "")) + "** — " + md_text(milestone_text(ev)))
    L.append("")
    L.append("## 3. Key Numbers & Primary-Source Receipts")
    L.append("")
    L.append("*" + md_text(receipts_note(case, verbose)) + "*")
    L.append("")
    L.append("| Date | Record / item | Amount | Primary-source citation | SHA-256 | Status |")
    L.append("|---|---|---|---|---|---|")
    for r in receipt_rows(case)[:MAX_RECEIPTS]:
        cite = md_text(r["citation"])
        if r["source_link"]:
            cite += " (" + md_text(r["source_link"]) + ")"
        L.append("| " + md_text(r["date"]) + " | " + md_text(r["item"]) + " | " + md_text(r["amount"]) + " | " +
                 cite + " | " + md_text(short_hash(r["sha256"], verbose)) + " | " + md_text(r["status"]) + " |")
    L.append("")
    L.append("## 4. Neutral Open Questions for Officials")
    L.append("")
    for i, q in enumerate(case.get("open_questions", [])[:MAX_QUESTIONS], 1):
        L.append(str(i) + ". " + md_text(" ".join(text_of(q))))
    L.append("")
    if case.get("context_notes"):
        L.append("**Context, limitations & mitigating facts**")
        L.append("")
        for n in case["context_notes"][:MAX_CONTEXT]:
            L.append("- " + md_text(" ".join(text_of(n))))
        L.append("")
    extra = str(case.get("caveat", "") or "").strip()
    L.append("> **" + md_text(MANDATORY_CAVEAT) + "**" + (" " + md_text(extra) if extra else ""))
    L.append("")
    if audience != "general":
        L.append("## 5. " + AUDIENCE_LABELS[audience])
        L.append("")
    if audience == "reporter":
        L.append("**Lead hook:** " + md_text(aud.get("reporter_hook") or case.get("summary")))
        L.append("")
        asks = as_list(aud.get("ask_officials")) or case.get("open_questions", [])
        pull = as_list(aud.get("document_pull_checklist")) or sorted({
            str(r.get("citation", "")) for r in case.get("receipts", []) if r.get("citation")})
        verified = verified_points(case, aud)
        L.append("| Verified public record | What to ask officials |")
        L.append("|---|---|")
        for i in range(max(len(verified), len(asks))):
            a = md_text(" ".join(text_of(verified[i]))) if i < len(verified) else ""
            b = md_text(" ".join(text_of(asks[i]))) if i < len(asks) else ""
            L.append("| " + a + " | " + b + " |")
        L.append("")
        L.append("**5-minute document-pull checklist**")
        L.append("")
        for c in pull:
            L.append("- [ ] " + md_text(" ".join(text_of(c))))
    elif audience == "auditor":
        scope = aud.get("audit_scope") or DEFAULT_SCOPE
        touch = as_list(aud.get("review_touchpoints")) or DEFAULT_TOUCHPOINTS
        L.append("**Audit scope:** " + md_text(scope))
        L.append("")
        L.append("**Policy / statutory review touchpoints**")
        L.append("")
        for t in touch:
            L.append("- " + md_text(" ".join(text_of(t))))
        L.append("")
        L.append("**Primary-source custody & SHA-256 verification**")
        L.append("")
        L.append("| Record / item | Primary-source citation | SHA-256 |")
        L.append("|---|---|---|")
        for r in receipt_rows(case)[:MAX_RECEIPTS]:
            L.append("| " + md_text(r["item"]) + " | " + md_text(r["citation"]) + " | " + md_text(short_hash(r["sha256"], verbose)) + " |")
    elif audience == "public_comment":
        words = sum(word_count(s) for s in speech)
        mins, secs = speaking_time(words)
        L.append("**Word count:** " + str(words) + " | **Estimated speaking time at " + str(SPEAKING_WPM) +
                 " wpm:** " + str(mins) + " min " + str(secs) + " sec | **Target:** 3:00")
        L.append("")
        for cue, label, seg in zip(TIMING_CUES, TIMING_LABELS, speech):
            L.append("**" + cue + " " + label + "**")
            L.append("")
            L.append(seg)
            L.append("")
    L.append("")
    L.append("---")
    L.append("")
    L.append("*Public-record anomalies and leads to verify; never proof of wrongdoing.*")
    L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------- CLI
def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="build_case_brief.py",
        description="Build a self-contained HTML (and optional Markdown) public-record case brief "
                    "from a structured JSON case file. Standard library only.")
    parser.add_argument("--input", required=True, help="Path to the JSON case file.")
    parser.add_argument("--output-html", required=True, help="Path for the HTML brief.")
    parser.add_argument("--output-md", help="Optional path for the Markdown brief.")
    parser.add_argument("--audience", choices=AUDIENCES, default="general",
                        help="Audience framing for section 5 (default: general).")
    parser.add_argument("--fail-on-safety-warning", action="store_true",
                        help="Exit with status 3 (writing nothing) if accusatory legal terms are detected.")
    parser.add_argument("--verbose-hashes", action="store_true",
                        help="Print full 64-character SHA-256 hashes (default: first 8 characters plus an ellipsis).")
    args = parser.parse_args(argv)

    try:
        case = load_case(args.input)
    except CaseError as exc:
        sys.stderr.write("ERROR: " + str(exc) + "\n")
        return 2

    warnings = safety_scan(case)
    if warnings:
        for path, term in warnings:
            sys.stderr.write("SAFETY WARNING: field '" + path + "' contains accusatory term '" +
                             term + "'; review and replace with neutral wording.\n")
        if args.fail_on_safety_warning:
            sys.stderr.write("SAFETY: " + str(len(warnings)) +
                             " warning(s); no output written because --fail-on-safety-warning is set.\n")
            return 3

    html_out = render_html(case, args.audience, warnings, args.verbose_hashes)
    try:
        with open(args.output_html, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(html_out)
        if args.output_md:
            with open(args.output_md, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(render_md(case, args.audience, warnings, args.verbose_hashes))
    except OSError as exc:
        sys.stderr.write("ERROR: cannot write output: " + str(exc) + "\n")
        return 2

    sys.stdout.write("Wrote " + args.output_html + " (audience: " + args.audience + ")\n")
    if args.output_md:
        sys.stdout.write("Wrote " + args.output_md + "\n")
    sys.stdout.write("Safety warnings: " + str(len(warnings)) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
