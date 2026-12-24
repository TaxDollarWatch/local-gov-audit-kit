# Local Gov Audit Kit

An open-source, county-agnostic starter kit for **citizens, investigative journalists, and civic watchdogs** who want to use AI agents and reproducible Python scripts to audit local government budgets, contracts, accounts-payable (AP) check registers, purchasing cards (P-Cards), real estate deals, and campaign-finance disclosures.

Built by **TaxDollarWatch** to make public-records oversight repeatable in any U.S. county or municipality—without requiring a newsroom budget or custom enterprise software.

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
4. **Use the Templates (`templates/`)** to run your free-first sweep (`free_first_checklist.md`) and draft narrow, fee-capped public-records requests (`surgical_records_request_template.md`).
5. **Load the Reusable Skills (`skills/`)** into your AI agent environment (each is MIT-licensed and tool-agnostic):
   - [`skills/source-verification/SKILL.md`](./skills/source-verification/SKILL.md) — Verify primary documents, dates, URLs, and provenance before citing any claim.
   - [`skills/reproducible-data-analysis/SKILL.md`](./skills/reproducible-data-analysis/SKILL.md) — Acquire, clean, join, and assert public datasets with deterministic scripts.
   - [`skills/public-records-entity-cross-check/SKILL.md`](./skills/public-records-entity-cross-check/SKILL.md) — Link vendors, principals, donors, officials, and property owners across disparate registries while excluding false-positive homonyms.
6. **Initialize Your Local Workspace:** Create an isolated working directory for your county (`data/`, `analysis/`, `scripts/`, `notes/`, `board.md`, `decisions.md`, `submissions_log.md`) and start at **Step 1** of `PLAYBOOK.md`.

## Repository Structure (20 Files)
```text
local-gov-audit-kit/
├── README.md                                        # Overview, quickstart, and kit structure
├── PLAYBOOK.md                                      # Six-step county-agnostic citizen audit gameplan
├── TEAM_SETUP.md                                    # First-5-Minutes guide, single-chat & 5-bot prompts, hands-off rules
├── CASE_STUDIES.md                                  # Five anonymized, rounded illustrative audit patterns
├── LICENSE                                          # MIT License (Copyright 2026 TaxDollarWatch)
├── examples/
│   ├── sample_ap.csv                                # Synthetic accounts-payable check register sample
│   ├── sample_awards.csv                            # Synthetic contract-awards sample
│   ├── sample_donations.csv                         # Synthetic campaign-finance contributions sample
│   └── sample_pcard.csv                             # Synthetic purchasing-card transaction log sample
├── scripts/
│   ├── ap_threshold_clustering.py                   # Detects AP clustering just below approval thresholds
│   ├── entity_crosscheck.py                         # Cross-matches vendors, donors, and principals
│   ├── pcard_split_detector.py                      # Flags same-day/window P-Card split-purchase clusters
│   ├── run_demo.py                                  # Runs end-to-end forensic demo on examples/
│   └── timing_permutation_test.py                   # Permutation test for donation-to-award timing
├── skills/
│   ├── public-records-entity-cross-check/SKILL.md   # Cross-registry entity resolution protocol
│   ├── reproducible-data-analysis/SKILL.md          # Deterministic public-data analysis protocol
│   └── source-verification/SKILL.md                 # Primary-source verification protocol
├── templates/
│   ├── free_first_checklist.md                      # Pre-FOIA free public-data & ordinance checklist
│   └── surgical_records_request_template.md         # Narrow 1–3 document fee-capped request template
└── tests/
    └── test_kit.py                                  # Automated verification test suite for the kit
```

## Defamation & Legal Hygiene
This kit is strictly for **documenting verifiable public facts** from official government records. Always separate what primary records show from legal conclusions, never allege criminal intent or guilt, and verify every figure against original files before sharing or publishing.

## License
Released under the [MIT License](./LICENSE).
