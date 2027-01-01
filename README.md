# Local Gov Audit Kit

An open-source, county-agnostic starter kit for **citizens, investigative journalists, and civic watchdogs** who want to use AI agents and reproducible Python scripts to audit local government budgets, contracts, accounts-payable (AP) check registers, purchasing cards (P-Cards), real estate deals, and campaign-finance disclosures.

Built by **TaxDollarWatch** to make public-records oversight repeatable in any U.S. county or municipality—without requiring a newsroom budget or custom enterprise software.

**Mirror this website:** The full static site at https://taxdollarwatch.com is MIT-licensed and can be mirrored in under a minute. See [`MIRRORING.md`](./MIRRORING.md).

## Who This Is For
- **Citizens & Taxpayer Groups** reviewing how county boards, city councils, school districts, and off-budget authorities award contracts and spend public funds.
- **Local Journalists & Civic Researchers** cross-checking AP ledgers, P-Card logs, property tax rolls, corporate registries, and campaign-finance filings.
- **AI-Agent Operators** who want a disciplined, primary-source-first workflow with independent verification gates so automated analysis stays verifiable and defamation-safe.

## Core Philosophy
1. **Free-First Sequencing:** Exhaust every freely accessible public record and local ordinance *before* filing a single Open Records / FOIA request.
2. **Deterministic Math, Never LLM Guesswork:** Every total, split-charge cluster, and entity match is computed by repeatable Python scripts and asserted by a standalone verification script (`verify_*.py`).
3. **Independent Verification Gate:** No draft report, table, or public-records request goes out without passing an independent review against primary files on disk.
4. **Surgical Public-Records Requests:** Ask for 1–3 targeted documents or clean CSV/Excel exports under strict fee caps rather than sweeping fishing expeditions.
5. **Neutral Identity From Day One:** Keep personal identity, records-request operations, and public publishing strictly separated.

## Quickstart
- **Launch Your AI Audit Team in 5 Minutes ([TEAM_SETUP.md](./TEAM_SETUP.md)):** Hand this link to any single-chat AI (ChatGPT, Claude, Grok, Gemini) or a 5-bot multi-agent team—built around a "Zero Confusion, Zero Discouragement" design rule (no jargon, one bite-sized step at a time if you ever need to click anything) so you only step in for fees, external sends, and verified findings.

1. **Run the Built-In Demo & Test Suite** (synthetic sample data in `examples/`):
   ```bash
   python3 scripts/run_demo.py
   python3 tests/test_kit.py
   ```
2. **Read [`PLAYBOOK.md`](./PLAYBOOK.md)** for the full six-step order of operations, multi-agent roster blueprint, workspace layout, and county launch checklist.
3. **Review [`CASE_STUDIES.md`](./CASE_STUDIES.md)** for five anonymized, jurisdiction-scrubbed audit patterns that show what local-government anomalies look like in real records and how to verify them safely.
4. **Use the Templates (`templates/`)** to run your free-first sweep (`free_first_checklist.md`) and draft narrow, fee-capped public-records requests (`surgical_records_request_template.md`). When the user asks to see everything found so far, use `MASTER_FINDINGS_ROLLUP_TEMPLATE.md` to build one easy-to-navigate roll-up of all suspicious cases, in one of four formats (Master Index, Journalist / Press Packet, Attorney / Oversight Referral Packet, or Public Meeting Packet). The Journalist / Press Packet is the baseline for all four formats. Every audience mode keeps this exact six-step structure and order, and only adapts the emphasis inside each case card. (1) **About this packet:** A calm, neutral box saying this is an AI-assisted analysis of the city or county's publicly available records, plus any open-records responses. End with: "We ran all of the numbers, and here is what they reveal." Do not use an alarm-colored warning box. (2) **Records Reviewed:** Summarize each set of records reviewed, its size, and its dates, using everyday words such as "unique checks" (never "deduped"). (3) **Flagged for Closer Review:** In a separate section right below, show the exact total flagged dollars across all included cases, counting each dollar once and matching the companion CSV. Add 2 or 3 verified standout facts, each linking straight to its case in HTML and PDF. (4) **Leads, not accusations:** Add a short, calm note that these are leads from public records, not accusations, and that ordinary explanations may still apply. (5) **Clickable Case List:** Link to every case, sorted highest to lowest by dollar amount. Use a 2-column grid when needed to keep these first five steps on Page 1. Set no arbitrary limit on the number of cases; include every strong verified case. (6) **Cases 1…N:** Go straight from Page 1 into the cases, with one airy, easy-to-scan page per case. Write at an 11th-grade reading level or simpler. Give each case a compact "How to Verify" citation box and an "↑ Back to Contents" link. Skip redundant standalone pages. Do not add a separate Summary Table, Charts/Timelines, Key Dates, or 5-Minute Fact-Check pages unless the user explicitly asks for them. Emphasis inside each case card: (1) **Mode 1: Master Index (default, personal review):** Inside each case card, emphasize plain-English takeaways for residents and the next public record to request. (2) **Mode 2: Journalist / Press Packet:** This is the baseline. Inside each case card, emphasize sharp, neutral on-the-record questions for officials. (3) **Mode 3: Attorney / Oversight Referral Packet:** Inside each case card, keep confirmed facts separate from open questions. Put exhibit file paths, SHA-256 fingerprints, and exact law, contract, and parcel references inside "How to Verify". Draw no legal conclusions. (4) **Mode 4: Public Meeting / City Council & County Commission Packet:** Inside the case cards, emphasize talking points that together fill a 2 to 3 minute public-comment slot, and mark 3 to 5 concrete questions for the public record across the packet. The main purpose is to give the user a quick way to hand off everything found so far to someone else, such as a resident, a journalist, an attorney, an auditor, or the people at a public meeting. For every format, deliver HTML, a printable PDF, and a companion sortable CSV. In HTML, use html { scroll-behavior: smooth; }, make the case list and standout cards clickable, and put "↑ Back to Contents" on every case card. Print the PDF with --no-pdf-header-footer, keep real clickable internal /Subtype /Link jumps, clear the author information (Author: NONE), and leave 0 file:// URIs. The CSV has one row per case, and its headline dollars must add up to the exact Page 1 total, with each dollar counted once. Attorney / Oversight Referral Packets may also include a folder of saved files and a separate exhibit CSV with file paths and SHA-256 fingerprints. Keep it easy for a busy person to digest: in all four formats, target an **11th-grade reading level or simpler**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs in a separate **"How to Verify"** citation block for each case. Use a clean, easy-to-scan layout, short paragraphs of 2 or 3 sentences, and no walls of text.
5. **Load the Reusable Skills (`skills/`)** into your AI agent environment (each is MIT-licensed and tool-agnostic):
   - [`skills/source-verification/SKILL.md`](./skills/source-verification/SKILL.md) — Verify primary documents, dates, URLs, and provenance before citing any claim.
   - [`skills/reproducible-data-analysis/SKILL.md`](./skills/reproducible-data-analysis/SKILL.md) — Acquire, clean, join, and assert public datasets with deterministic scripts.
   - [`skills/public-records-entity-cross-check/SKILL.md`](./skills/public-records-entity-cross-check/SKILL.md) — Link vendors, principals, donors, officials, and property owners across disparate registries while excluding false-positive homonyms.
6. **Initialize Your Local Workspace:** Create an isolated working directory for your county (`data/`, `analysis/`, `scripts/`, `notes/`, `board.md`, `decisions.md`, `submissions_log.md`) and start at **Step 1** of `PLAYBOOK.md`.
- **Timestamp Your Evidence (`docs/PROOF_OF_EXISTENCE.md`):** Learn how to create free, tamper-proof Bitcoin-anchored SHA-256 timestamps with [OpenTimestamps](https://opentimestamps.org) (zero wallet, zero personal data on-chain) and why permanent storage (IPFS/Arweave) carries strict takedown and privacy risks.

## Repository Structure (33 Files)
```text
local-gov-audit-kit/
├── README.md                                        # Overview, quickstart, and kit structure
├── PLAYBOOK.md                                      # Six-step county-agnostic citizen audit gameplan
├── TEAM_SETUP.md                                    # First-5-Minutes guide, single-chat & 5-bot prompts, hands-off rules
├── CASE_STUDIES.md                                  # Five anonymized, rounded illustrative audit patterns
├── CHANGELOG.md                                     # Release notes for each kit version
├── LICENSE                                          # MIT License (Copyright 2026 TaxDollarWatch)
├── docs/
│   └── PROOF_OF_EXISTENCE.md                        # Free OpenTimestamps proof-of-existence guide & privacy warnings
├── legal/
│   ├── 50_STATE_LEGAL_MATRIX.md                     # 50-state (+ D.C.) public-records, speech & privacy matrix
│   └── FEDERAL_LEGAL_FRAMEWORK.md                   # Federal legal framework & practical defense checklist
├── examples/
│   ├── sample_ap.csv                                # Synthetic accounts-payable check register sample
│   ├── sample_awards.csv                            # Synthetic contract-awards sample
│   ├── sample_case_input.json                       # Synthetic case JSON input for build_case_brief.py
│   ├── sample_donations.csv                         # Synthetic campaign-finance contributions sample
│   └── sample_pcard.csv                             # Synthetic purchasing-card transaction log sample
├── scripts/
│   ├── ap_threshold_clustering.py                   # Detects AP clustering just below approval thresholds
│   ├── benford_threshold_audit.py                   # Benford's Law, round-number & threshold-bunching audit
│   ├── build_case_brief.py                          # 2-page printable HTML/PDF case brief builder (4 audience modes)
│   ├── entity_crosscheck.py                         # Cross-matches vendors, donors, and principals
│   ├── entity_graph_clusters.py                     # Entity-graph clustering with transparent hub pruning
│   ├── pcard_split_detector.py                      # Flags same-day/window P-Card split-purchase clusters
│   ├── pdf_metadata_forensics.py                    # Public bid PDF author, timestamp & mod-gap forensics
│   ├── pdf_ocr_triage.py                            # Sorts PDF dumps into text-ready/needs-OCR/error; bounded OCR
│   ├── run_demo.py                                  # Runs end-to-end forensic demo on examples/
│   └── timing_permutation_test.py                   # Permutation test for donation-to-award timing
├── skills/
│   ├── public-records-entity-cross-check/SKILL.md   # Cross-registry entity resolution protocol
│   ├── reproducible-data-analysis/SKILL.md          # Deterministic public-data analysis protocol
│   └── source-verification/SKILL.md                 # Primary-source verification protocol
├── templates/
│   ├── free_first_checklist.md                      # Pre-FOIA free public-data & ordinance checklist
│   ├── surgical_records_request_template.md         # Narrow 1–3 document fee-capped request template
│   ├── MASTER_FINDINGS_ROLLUP_TEMPLATE.md           # On-demand roll-up of all cases found so far (4 formats)
│   ├── records_request_tracker.md                   # Records-request tracker, deadline math, and follow-up letters
│   └── county_starter_map.md                        # What is usually online vs. needs a request, and separate authorities
└── tests/
    └── test_kit.py                                  # Automated verification test suite for the kit
```

Website mirror files (not part of the 33-file kit download): [`site/`](./site) holds the static website, [`scripts/build_site_mirror.py`](./scripts/build_site_mirror.py) builds a deployable copy, and [`MIRRORING.md`](./MIRRORING.md) explains how to host it.

## Defamation & Legal Hygiene
This kit is strictly for **documenting verifiable public facts** from official government records. Always separate what primary records show from legal conclusions, never allege criminal intent or guilt, and verify every figure against original files before sharing or publishing.

## Legal Safeguards (All 50 States & Federal)

Educational summary of the safeguards in the two verified reference guides linked below. It applies to every audit, draft, and publication.

**The 10 Universal All-50-State Guardrails** (from Section 4 of the 50-state matrix):

1. **Publish only what the record shows, and link the record.** Quote or cite the official document, give the source URL and retrieval date, and separate documented facts from analysis. Label analysis and opinion clearly as such.
2. **Attribute allegations to their official source.** Write "the audit found," "the minutes record," or "the complaint alleges," not unqualified accusations. Never present an allegation, referral, or pending matter as a proven finding or a legal violation.
3. **Never publish residential street addresses or personal contact details of individuals.** Do not publish home addresses, personal phone numbers, personal emails, photos of private homes, family members' details, or children's schools, even if they appear in a public record. Use business addresses, agency offices, and city/county level only. (New Jersey's Daniel's Law and other state privacy and address-protection laws make this especially important.)
4. **Honor takedown and correction notices promptly.** Route every privacy, Daniel's Law-type, or correction notice to a documented review, and act within the shortest applicable deadline (New Jersey Daniel's Law allows 10 business days). Keep a log of notices and responses.
5. **Use neutral, precise language.** Avoid loaded labels (e.g., "fraud," "corrupt," "illegal") unless a court or official finding uses them, and then quote and cite that finding. Describe patterns as "questions," "anomalies," or "items for review."
6. **Keep a corrections policy.** Accept good-faith correction requests, fix verified errors quickly and visibly, and record what changed. Several states limit damages when publishers correct promptly.
7. **Follow records-law requester rules honestly.** Respect residency limits, identity requirements, and commercial-purpose certifications. Never misstate residency or identity. Exhaust free posted records before filing any request, ask for a written fee estimate before costs are incurred, and keep requests narrow.
8. **Do not sell, license, or solicit from public-records data.** No sale of datasets, no mailing or donor lists for outreach, no commercial use of campaign-finance contributor information. Keep civic research and publishing non-commercial in purpose.
9. **Collect data lawfully and gently.** Use official downloads and public pages only; respect terms of service, rate limits, and access controls; never bypass CAPTCHAs or logins or use others' credentials; archive sources with hashes for reproducibility.
10. **Minimize personal data and get legal review for high-risk items.** Collect and retain only what the analysis needs, redact personal identifiers before publishing, avoid profiling private individuals, and seek review by a licensed attorney before publishing contested claims about named private individuals, especially in states with no or limited anti-SLAPP protection.

**Key Federal & State Bright Lines:**

- **No alleging crime, fraud, or intent.** Never accuse any individual, official, vendor, or contractor of fraud, corruption, kickbacks, bribery, pay-to-play, theft, conspiracy, or criminal or improper intent. Label statements as Verified Public Record, Unverified, or Hypothesis / Question for Review, and let readers draw their own conclusions.
- **Check state FOIA rules before filing.** Some states limit public-records access by residency, require identity or ID, or restrict commercial use. Check your state's rules first and never misstate residency or identity.
- **Extra care in the 10 states with no anti-SLAPP statute** (Alabama, Alaska, Mississippi, New Hampshire, North Carolina, North Dakota, South Carolina, West Virginia, Wisconsin, Wyoming). A speaker sued there relies on ordinary motion practice, truth, privilege, and First Amendment fault standards, without an early special motion, automatic discovery stay, or fee-shifting.
- **Strictly public, unauthenticated portals only.** Under the CFAA (18 U.S.C. § 1030) and *hiQ Labs v. LinkedIn*, use only public, unauthenticated portals and download pages. Never bypass logins, paywalls, CAPTCHAs, or blocks, never use fake accounts or others' credentials, and respect posted terms of use (violating terms you agreed to can create breach-of-contract liability).
- **Never use donor lists for commercial or solicitation use.** FEC contributor information may not be sold or used to solicit contributions or donations (political or charitable) or for commercial purposes (52 U.S.C. § 30111(a)(4); 11 C.F.R. § 104.15).
- **Never seek or publish restricted personal data:** DMV personal information (DPPA, 18 U.S.C. §§ 2721–2725), individually identifiable health information (HIPAA), student education records (FERPA), or confidential IRS tax returns or return information (26 U.S.C. §§ 6103, 7213).
- **Never condition publication on anything.** Never condition publication, non-publication, delay, editing, or removal of content on payment, donations, advertising, favors, employment, settlement, or any concession (18 U.S.C. § 875(d)). Right-of-reply outreach must be purely factual and unconditional.

**Disclaimer:** This kit is released under the MIT License and is provided "AS IS", without warranty of any kind. These materials are an educational reference only and are **not legal advice**, and they do not create an attorney-client relationship. Laws change; read the current law and consult a licensed attorney in your jurisdiction when the stakes are significant.

Full references:
- 50-State Legal Matrix: [`legal/50_STATE_LEGAL_MATRIX.md`](https://github.com/TaxDollarWatch/local-gov-audit-kit/blob/main/legal/50_STATE_LEGAL_MATRIX.md) (raw: https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/legal/50_STATE_LEGAL_MATRIX.md)
- Federal Legal Framework: [`legal/FEDERAL_LEGAL_FRAMEWORK.md`](https://github.com/TaxDollarWatch/local-gov-audit-kit/blob/main/legal/FEDERAL_LEGAL_FRAMEWORK.md) (raw: https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/legal/FEDERAL_LEGAL_FRAMEWORK.md)

## Mirroring the Website
The full static website at https://taxdollarwatch.com is released under the same MIT License. [`MIRRORING.md`](./MIRRORING.md) is a 1-minute guide to building a complete copy with `python3 scripts/build_site_mirror.py` and hosting it on GitHub Pages, Cloudflare Pages, Netlify, or IPFS.

## License
Released under the [MIT License](./LICENSE).
