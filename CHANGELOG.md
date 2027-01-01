# Changelog

All notable updates to the **TaxDollarWatch Local Gov Audit Kit** are documented here.
Citizen AIs can check `https://taxdollarwatch.com/version.json` periodically to see if a newer release is available.

---

## [1.6.0] — 2026-12-31
### Added
- **Six More Checks:** Confirm on the live source before flagging; backup steps when portals fail; a records-request tracker; a county starter map; new screens; and a claim-accuracy check before publishing. Added to /ai/, /ai.txt, /llms.txt, PLAYBOOK.md, the kit checklist, and the copies written for people.
- **Records Request Tracker:** templates/records_request_tracker.md has a tracker, business-day deadline math, portal tips, and polite follow-up, missed-deadline, reopen, and escalation letters.
- **County Starter Map:** templates/county_starter_map.md lists what is usually online vs. what usually needs a request, the separate authorities to check, and a plan for counties with no public checkbook or P-Card log.
- **Roll-Up Guidance:** templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md explains partial findings while records are outstanding and labels timing overlaps as "Questions to Verify".
### Changed
- **Case Study Pattern 2:** Says only 2 of the 7 deeds were checked. The other 5 moved per annual property records, but their deeds have not been checked yet.
- **Version Stamp:** Bumped the site footer, /ai.txt, /llms.txt, and version.json to 1.6.0 (2026-12-31). The kit download now holds 33 files.

## [1.5.3] — 2026-12-31
### Changed
- **Budget First:** The AI goes through all free public records first. It then explains that some other records may cost money and asks how much the user wants to spend. It plans narrow, low-cost requests that fit that budget. This applies to /ai/, /ai.txt, /llms.txt, the kit's playbook and request templates, and the copies written for people.
- **Version Stamp:** Bumped the site footer, /ai.txt, /llms.txt, and version.json to 1.5.3 (2026-12-31).

## [1.5.2] — 2026-12-28
### Changed
- **One Baseline for All Four Formats:** The Journalist / Press Packet now sets the exact content and order for every Master Findings Roll-Up: (1) a calm **"About this packet"** intro, (2) **Records Reviewed**, (3) **Flagged for Closer Review**, showing the exact flagged dollar total with each dollar counted once and 2 or 3 verified standout facts, (4) the **"Leads, not accusations"** disclaimer, (5) a **clickable case list** sorted highest to lowest by dollar amount, with no arbitrary limit on cases, and (6) **straight into Cases 1…N**, with one airy page per case, a **"How to Verify"** box, and **"↑ Back to Contents"**.
- **Reader-Specific Emphasis:** Only the emphasis inside each case card changes. The Master Index gives residents plain-English takeaways and next public-record steps; the Journalist / Press Packet gives sharp on-the-record questions for officials; the Attorney / Oversight Referral Packet puts exhibit file paths, SHA-256 fingerprints, and exact law, contract, and parcel references in **"How to Verify"**, with no legal conclusions; and the Public Meeting Packet gives 2 to 3 minute public-comment talking points and concrete questions for the public record.
- **No Redundant Pages:** The AI skips separate Summary Table, Charts/Timelines, Key Dates, and 5-Minute Fact-Check pages unless the user explicitly asks for them.
- **Clickable Exports:** Every format delivers linked HTML with smooth scrolling, a printable PDF with working internal links and no author information, and a sortable CSV whose headline dollars add up to the exact Page 1 total. All rules about original public records, avoiding accusations, and protecting privacy remain in place.
- **Version Stamp:** Bumped the site footer, /ai.txt, /llms.txt, and version.json to 1.5.2 (2026-12-28).

## [1.5.1] — 2026-12-28
### Changed
- **11th-Grade Reading Level:** The Master Findings Roll-Up template, all four output formats, and the Playbook and AI instructions now tell the AI to target an 11th-grade reading level. Use short, active sentences and everyday words, and translate technical, statistical, legal, and accounting jargon into plain English right inside the story.
- **"How to Verify" Citation Blocks:** Each case now has a dedicated "How to Verify" block for exact parcel, contract, invoice, and filing IDs, dates, pages, and links, keeping the story clear. All rules about using original public records, avoiding accusations, and protecting privacy remain in place.
- **Version Stamp:** Bumped the site footer, /ai.txt, /llms.txt, and version.json to 1.5.1 (2026-12-28).

## [1.5.0] — 2026-12-28
### Added
- **On-Demand Master Findings Roll-Up Document (`templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md`):** Added a reusable template for one easy-to-navigate document that sums up all suspicious cases found so far, built whenever the user asks for a summary, master list, or index of everything found to date. It is different from the single-case 2-page Case Brief Builder (`scripts/build_case_brief.py`). It includes a header and scope block, a quick-jump table of contents, an at-a-glance summary table, plain-English case sections with exact primary-source citations, confirmed facts vs. open questions, lawful next steps, a source index, and a legal, accuracy, and privacy guardrails checklist.
- **Four Output Formats:** The same checked findings can be laid out as (1) a Master Index for personal review (default), (2) a Journalist / Press Packet, (3) an Attorney / Oversight Referral Packet, or (4) a Public Meeting Packet for city council, county commission, or school board meetings. The AI asks or infers how the user plans to use the document.
- **Handoff-Ready Tables, Charts & File Types:** The roll-up is built to give the user a quick way to hand off everything found so far to someone else. The AI adapts not just wording and layout, but also the tables, clear charts or timelines where helpful, and the export file type (navigable Markdown/HTML or PDF, printable handouts, CSV spreadsheets, and exhibit folders) to fit the recipient.
- **Readability First:** The template and instructions put human readability first: plain everyday English, a clean easy-to-scan layout, short paragraphs of 2 or 3 sentences, no walls of text, and no jargon, so a busy reporter, council member, attorney, or neighbor can grasp every case and check the sources in minutes.
- **Playbook & AI Instructions:** Wired the roll-up instructions into `PLAYBOOK.md`, `methodology/playbook.md`, `/ai/`, `/ai.txt`, `/llms.txt`, and `README.md`, and linked the template from the direct-links sections of `/ai/` and `/ai.txt`.
- **Version Stamp:** Bumped the site footer, `/ai.txt`, `/llms.txt`, and `version.json` to 1.5.0 (2026-12-28). The kit download now holds 31 files.

## [1.4.0] — 2026-12-26
### Added
- **Top 8 Nationwide Local-Government Fraud Screens:** Added eight plain-English screening checks that work for any town, city, county, school district, or state, across `/ai/`, `/ai.txt`, `/llms.txt`, `PLAYBOOK.md`, `TEAM_SETUP.md`, `methodology/playbook.md`, and `README.md`.
- **Pro-Grade Free Public Sources & DOJ PCSF / GAO Forensic Checks:** Integrated Federal Single Audits (`FAC.gov`), civil court dockets (`CourtListener` & county clerk portals), Personal Financial Disclosures & state trade-licensing checks, public satellite/street-view checks, and DOJ PCSF / GAO-15-593SP forensic methods across `/ai/`, `/ai.txt`, `/llms.txt`, `PLAYBOOK.md`, `TEAM_SETUP.md`, `methodology/playbook.md`, and `README.md`, and consolidated overlapping methodology bullets.
- **Three Stdlib-Only Forensic Python CLI Scripts (`scripts/`):** Bundled `entity_graph_clusters.py` (entity-graph clustering with transparent hub pruning), `benford_threshold_audit.py` (Benford's Law, round-number, and approval-threshold bunching audit), and `pdf_metadata_forensics.py` (public bid PDF shared-author, timestamp-cluster, and modification-gap forensics), plus deterministic unit/smoke tests in `tests/test_kit.py` (19 tests passing).
- **2-Page Printable Case Brief Builder (`scripts/build_case_brief.py` + `examples/sample_case_input.json`):** Added a stdlib-only HTML/PDF-ready case brief generator supporting four audience modes (`general`, `reporter`, `auditor`, and 3-minute `public_comment` speaking script) with headline dollar amount, bold factual hook, 3-sentence summary, timeline, compact receipts table with 8-character SHA-256 previews, neutral open questions, and zero hidden `Author` metadata, plus unit/smoke test coverage in `tests/test_kit.py`.
- **Scanned PDF Triage & OCR Helper (`scripts/pdf_ocr_triage.py`):** Added a 10th stdlib-only Python CLI script that sorts large public-records PDF dumps (such as scanned campaign-finance reports, deeds, or agenda packets) into `text_ready`, `needs_ocr`, and `error` files, with optional OCR that runs in a bounded worker pool (1 to 4 workers) and sets `OMP_THREAD_LIMIT=1` so OCR cannot spike CPU load. Raw file: https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/pdf_ocr_triage.py
- **Real-Estate / Land-Deal Mini-Workflow:** Added a 3-step check for land deals that accounts-payable files rarely tag with an object code: board and executive-session minutes and votes, a multi-year GIS parcel owner-change comparison, and a live tax assessor or deed portal check, plus a warning to verify static GIS appraisal values against the live tax roll.
- **Field Friction & Messy Portal Fallbacks:** Added plain-English fallbacks for keyless SAM.gov exclusions extracts (always confirm name matches with a UEI, EIN, NPI, or address), Benford scope (AP and P-Card payment ledgers, not round-number NTE contract ceilings; `--band-pct` takes a decimal such as `0.1` for 10%), sparse vendor files (Secretary of State join with `entity_graph_clusters.py --sos-csv`), local campaign-finance search gaps, public-records / FOIA web forms that demand contact details not required by state law, and portal and API quirks.
- **Version Stamp:** Added `Version: 1.4.0 (Updated 2026-12-26)` near the top of `/ai.txt` and `/llms.txt`, showed `v1.4.0` in the site footer, and refreshed the `version.json` highlights for 1.4.0.

### Changed
- **Readability & UX Polish:** Rewrote `/ai/` and `/ai.txt` in clearer plain English with a more logical flow, added a Day-1 neutral-email offer and a keep-digging rule, clarified the purpose of optional sharing, added four anonymized homepage carousel cards (9 total), toned the homepage "Why we leave names out" note down to an understated text toggle, and made the `/ai/` accordions open one at a time with auto-scroll.
- **Forensic Script Hardening:** `benford_threshold_audit.py` now states that Benford D1/D2 screens are designed for AP and P-Card payment ledgers, not round-number not-to-exceed (NTE) contract ceilings, and rejects a `--band-pct` outside 0 to 1 with a clear message. `entity_graph_clusters.py` now accepts `--vendors-csv` and `--sos-csv` to link vendors through shared Secretary of State registered agents, officers, or addresses when vendor files lack street address, TIN, or phone, and warns when those linking columns are missing so zero clusters is not misread as clean.

## [1.3.0] — 2026-12-24
### Added
- **Proof-of-Existence Timestamps (`docs/PROOF_OF_EXISTENCE.md`):** Added an 11th-grade plain-English guide to creating free, Bitcoin-anchored SHA-256 timestamps with OpenTimestamps (zero wallet, zero personal data on-chain) so citizen auditors can prove downloaded public records existed untouched on a given date—plus a mandatory privacy/takedown warning for optional self-directed IPFS/Arweave archiving.

## [1.2.0] — 2026-12-24
### Added
- **Legal Reference Guides (`legal/`):** Added `legal/50_STATE_LEGAL_MATRIX.md` (50-state + D.C. public-records, anti-SLAPP, privacy, and speech-defense matrix, including the 10 Universal All-50-State Guardrails) and `legal/FEDERAL_LEGAL_FRAMEWORK.md` (federal legal framework and practical defense checklist).
- **Legal Safeguards (All 50 States & Federal):** Added a concise safeguards summary to `README.md`, `PLAYBOOK.md`, `TEAM_SETUP.md`, `/ai`, and `/ai.txt`: the 10 Universal All-50-State Guardrails plus key federal bright lines (never allege crime, fraud, or intent; never publish individuals' home addresses or personal contact details; check state public-records residency, ID, and commercial-use rules before filing; extra care in states with no anti-SLAPP statute; strictly public, unauthenticated portals only; no commercial or solicitation use of donor lists; never seek or publish DPPA, HIPAA, FERPA, or confidential IRS tax-return data; never condition publication on anything), with the MIT "AS IS" / educational-only, not-legal-advice disclaimer and links to both legal guides.
- **README Structure:** Updated the repository structure listing to include `CHANGELOG.md` and the `legal/` guides.

---

## [1.1.0] — 2026-12-24
### Added
- **Turnkey Bot-Team Setup (`TEAM_SETUP.md`):** Added a 3-line *First 5 Minutes* launch block, copy-paste starter prompts for both single-chat AI and a streamlined 5-bot multi-agent team, and guidance on when to expand to 9 bots for large counties.
- **#1 Design Rule — Zero Confusion, Zero Discouragement:** Embedded plain-English, one-bite-sized-step-at-a-time guidance across all prompts and role cards so citizens never get lost in walls of text or jargon.
- **Anonymous-First 5-Option End-Game Menu:** Expanded `PLAYBOOK.md` Step 6, `TEAM_SETUP.md`, `/ai`, and `/ai.txt` so the AI locks an immutable primary-source evidence packet, stops, and lets the human choose (anonymous state/federal oversight hotlines, newsroom/SecureDrop pitch, civic public accountability, opt-in TaxDollarWatch share, or hold/keep private), plus a file-metadata anonymity checklist.
- **Opt-In Community Flywheel:** Added a strictly human-approved prompt to share privacy-scrubbed audit patterns or methodology tips with `hello@taxdollarwatch.com` (always showing the draft first, never auto-sending).
- **Periodic Read-Only Update Check (`version.json`):** Added `https://taxdollarwatch.com/version.json` and Standing Rule #10 so citizen AIs can check weekly or at the start of a new audit phase for new forensic screens and playbook improvements.

---

## [1.0.0] — 2026-12-24
### Added
- Initial MIT-licensed open-source release of the **Local Gov Audit Kit** (`README.md`, `PLAYBOOK.md`, `CASE_STUDIES.md`, `LICENSE`).
- Five anonymized, jurisdiction-scrubbed illustrative audit patterns (`CASE_STUDIES.md`).
- Deterministic Python forensic starter scripts (`ap_threshold_clustering.py`, `pcard_split_detector.py`, `entity_crosscheck.py`, `timing_permutation_test.py`, `run_demo.py`), synthetic sample CSVs (`examples/`), and automated test suite (`tests/test_kit.py`).
- Pre-FOIA free-first checklist and surgical 1–3 document public-records request template (`templates/`).
- Three MIT-licensed reusable AI skills (`source-verification`, `reproducible-data-analysis`, `public-records-entity-cross-check`).
