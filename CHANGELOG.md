# Changelog

All notable updates to the **TaxDollarWatch Local Gov Audit Kit** are documented here.
Citizen AIs can check `https://taxdollarwatch.com/version.json` periodically to see if a newer release is available.

---

## [1.3.0] — 2026-12-24 (Updated 2026-12-26)
### Added
- **2-Page Printable Case Brief Builder (`scripts/build_case_brief.py` + `examples/sample_case_input.json`):** Added a stdlib-only HTML/PDF-ready case brief generator supporting four audience modes (`general`, `reporter`, `auditor`, and 3-minute `public_comment` speaking script) with headline dollar amount, bold factual hook, 3-sentence summary, timeline, compact receipts table with 8-character SHA-256 previews, neutral open questions, and zero hidden `Author` metadata, plus unit/smoke test coverage in `tests/test_kit.py`.
- **Three Stdlib-Only Forensic Python CLI Scripts (`scripts/`):** Bundled `entity_graph_clusters.py` (entity-graph clustering with transparent hub pruning), `benford_threshold_audit.py` (Benford's Law, round-number, and approval-threshold bunching audit), and `pdf_metadata_forensics.py` (public bid PDF shared-author, timestamp-cluster, and modification-gap forensics), plus deterministic unit/smoke tests in `tests/test_kit.py` (19 tests passing).
- **Pro-Grade Free Public Sources & DOJ PCSF / GAO Forensic Checks:** Integrated Federal Single Audits (`FAC.gov`), civil court dockets (`CourtListener` & county clerk portals), Personal Financial Disclosures & state trade-licensing checks, public satellite/street-view checks, and DOJ PCSF / GAO-15-593SP forensic methods across `/ai/`, `/ai.txt`, `/llms.txt`, `PLAYBOOK.md`, `TEAM_SETUP.md`, `methodology/playbook.md`, and `README.md`, and consolidated overlapping methodology bullets.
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
