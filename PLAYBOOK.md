# County-Agnostic Local Government Audit Playbook

> **Audience:** Citizens, local journalists, and civic watchdogs using AI agents to audit county, city, school-district, or special-authority spending anywhere in the United States.  
> **Standard:** Primary-source verification only. Every claim traces to an archived file, page number, row ID, or SHA-256 hash on disk.

---

## The Six-Step Order of Operations

### Step 1 — Anonymous Identity Setup From Day One
Before registering a single portal account or sending your first email, separate your personal life from your oversight work using a **three-lane identity model**:
1. **Personal Identity (Zero Outward Leakage):** Never use your legal name, personal email, phone number, home address, or unrelated business/employer brands on any public-records portal, email, or publication.
2. **Neutral Public-Records Identity (`<neutral-requester-name>` / `<neutral-foia-email>`):** Create a dedicated, neutral requester alias and privacy-focused mailbox stored in a password vault. Set the matching display name on both the mailbox and your jurisdiction's records portal *before* filing Request #1—never start under a personal identity and try to retrofit anonymity later.
3. **Public Publishing Identity (`<public-brand-domain>` / `<public-social-handle>`):** Keep any website, newsletter, or social account strictly separate from routine records intake so requests are processed neutrally without signaling a media or advocacy brand.

### Step 2 — Exhaust All Freely Accessible Public Data & Local Ordinances First (Free-First Sequencing)
Do **not** file a single public-records request until you have harvested and read every freely available source for your jurisdiction. Doing this first prevents broad, expensive fee quotes and reveals which anomalies are already explained by local rules:
- **Local Rules & Legal Boundaries:** Download the county/city **Purchasing Ordinance**, **P-Card Policy**, **Ethics Code**, and state public-records statute. Record exact dollar thresholds (informal quotes, formal bids, board-approval ceilings), signing tiers, split-purchase bans, change-order rules, and whether elected constitutional officers (Sheriff, District Attorney, Tax Commissioner, Clerk of Court) are covered by or exempt from local ordinances.
- **Governing-Board & Off-Board Authority Archives:** Archive multi-year agendas, minutes, and packet PDFs for the main board (County Commission / City Council) **and** off-budget authorities (Development Authority, Urban Redevelopment Agency, Housing Authority, Airport, Water/Sewer, Community Improvement Districts).
- **Procurement & Budgets:** Snapshot expiring bid tabulations, active annual contract catalogs, Annual Comprehensive Financial Reports (ACFRs), and Federal Single Audits.
- **Property, Corporate & Federal Registries:** Pull the county Tax Assessor parcel/valuation roll, recorded deed chains, state Secretary of State corporate/charity filings, IRS Form 990s (for local nonprofits tied to officials), and federal/state vendor debarment lists (e.g., SAM.gov).
- **Campaign Finance, Lobbyists & Open-Web OSINT:** Download local and state campaign-finance contribution/expenditure filings, personal financial disclosures, lobbyist registries, court dockets, and read-only public open-web records.

### Step 3 — Deterministic Forensic Scripts & Cross-Checks
Never ask an LLM to eyeball a 500,000-row spreadsheet or sum numbers in prose. Write repeatable Python scripts to normalize, deduplicate, and cross-check your local files:
- **Ledger Parity First:** Deduplicate any cross-file overlapping rows and assert exact total row counts and net dollar totals against the raw source files before running any screen.
- **Shared Entity Crosswalk (`analysis/entity_aliases.csv`):** Maintain one normalized lookup table linking raw vendor names, entity renames, registered agents, addresses, and principals across AP, P-Card, corporate, property, and campaign-finance tables. Tag every match explicitly as `Confirmed`, `Probable`, `Candidate`, or `Excluded_Homonym`.
- **High-Signal Forensic Screens:**
  - **Zero-Board-Approval / Blank-PO Vendors:** High-dollar commercial vendors paid without a purchase order or governing-board vote above the ordinance threshold.
  - **P-Card Split-Purchase Clusters:** Same cardholder, same merchant, same day or tight window with multiple transactions sitting just below the single-transaction cap (separating genuine multi-GL cost allocations from same-GL splits).
  - **Debarred or Dissolved Vendors:** Cross-check active payees against federal SAM.gov exclusions, state debarment lists, and administratively dissolved corporate registrations.
  - **Rapid Spend Ramp-Ups & Recurring Round-Dollar Streams:** New vendors jumping from zero to six figures or receiving identical monthly round-dollar blank-PO checks.
  - **Real Estate & Tax-Appeal Timing:** Parcels bought by public authorities at large multiples of recently appeal-lowered fair market values, or quick LLC flips immediately before/after a public lease or purchase.
  - **Donor & Timing Cross-Checks:** Map verified vendor/principal campaign contributions against contract awards, change orders, or liquidated-damages waivers (using permutation tests where sample sizes support statistical testing, and disclosing caveats plainly).

### Step 4 — Independent Verification & Verification Gate
Separate **production** from **verification**. Every report, CSV, and public-records draft must pass an **Independent Reviewer** before it is treated as verified:
1. **Mandatory Self-Check Script (`verify_*.py`):** Every analyst ships a standalone Python assertion script that independently recomputes every cited total, percentage, date, row count, and file path from raw primary files (`0 FAILED | exit 0`).
2. **Independent Audit Pass:** A separate Independent Reviewer agent (or second human reviewer) runs the verifier, spot-checks primary PDFs/screenshots, confirms homonym exclusions, and checks tone for strict factual neutrality.
3. **Two-Round Anti-Loop Cap:** Cap revision loops at **two rounds**. If an item fails the same criterion twice, mark it `Blocked` and escalate to the human operator for a scope decision rather than burning compute or time.

### Step 5 — Surgical 1–3 Document Public-Records Requests Under Fee Caps
Only after Steps 2–4 isolate concrete, unanswered questions, file narrow Open Records / FOIA requests:
- **Start With Structured Exports:** If not already posted online, request 2–3 years of AP Check Registers and P-Card Transaction Logs in native CSV/Excel format first—these are usually cheap and unlock dozens of downstream checks.
- **Keep Follow-Up Requests Surgical:** Ask for **1–3 specific documents** per request (e.g., a named lease agreement, a specific change-order memo, or a liquidated-damages release) with exact dates, contract numbers, and dollar figures so agencies cannot justify broad search/redaction fees.
- **Set a Hard Fee Cap & Budget:** State a modest auto-approval fee cap (e.g., `$25` per request) and track a strict total project FOIA budget at a patient, paced cadence. Never approve a surprise multi-hundred-dollar estimate without first narrowing the request.
- **Track Statutory Deadlines:** Maintain a single canonical `submissions_log.md` recording ticket numbers, submission dates, statutory response deadlines (e.g., 3–5 business days depending on state law), fee quotes, and fulfillment file paths.

### Step 6 — Your End-Game Menu: What to Do With Verified Evidence

> **The Human Always Has Ultimate Say.**  
> Once your verification gate confirms a set of findings, the AI's job is to **lock an immutable primary-source evidence packet**—containing the archived government records, exact file paths, row/page numbers, dates, dollar amounts, SHA-256 hashes, and a plain chronological fact timeline with **zero legal accusations**—and then **stop**. The AI **never** contacts an agency, reporter, or public platform on its own. It presents this simple plain-English menu and waits for *your* decision:

1. **Option 1 — Anonymous Oversight & Whistleblower Hotlines (Best for serious misuse, bid-rigging, ethics violations, or federal grant dollars):**
   - **State Oversight:** Search for your state's **State Auditor / State Comptroller** fraud hotline, **State Ethics Commission** complaint portal, or **State Attorney General Public Integrity Unit**—most accept anonymous online or mail submissions with attached public-record packets.
   - **Federal Oversight (when federal funds are involved):** If the flagged payments touch federal grants (such as ARPA, HUD, DOT, DOJ, or federal education funds), submit anonymously to the relevant **Federal Office of Inspector General (OIG)** hotline or **GAO FraudNet** (`https://www.gao.gov/about/what-gao-does/fraudnet`).
   - *Tip:* Routing serious findings to official investigators *before* going public avoids tipping off subjects or undermining an official review.

2. **Option 2 — Investigative Journalists & Local Newsrooms:**
   - Pitch your verified packet anonymously through a neutral mailbox, a newsroom's encrypted tip line, or **SecureDrop**.
   - Lead with a **1-page "Why This Matters + Primary Docs Attached" brief** (3–5 bulleted facts with exact dates, dollar figures, and page/row numbers) so an editor or reporter can verify every single number in under 5 minutes.

3. **Option 3 — Public Accountability & Local Civic Action:**
   - Bring strictly documented facts to public-comment sessions, local taxpayer associations, or civic newsletters, or publish the primary records transparently so taxpayers can inspect the source files themselves.
   - **Strict Defamation Hygiene:** State *only* what official records show (dates, amounts, contract numbers, ordinance text, missing filings). Never allege fraud, bribery, kickbacks, or criminal intent.

4. **Option 4 — Opt-In Methodology & Findings Share with TaxDollarWatch (`hello@taxdollarwatch.com`):**
   - If a verified round uncovered a strong pattern or a useful new script, prompt, or public-records portal trick, the AI may ask once in plain English:
     > *"We uncovered some real patterns here. Would you like to share a summary (or what worked in our method) with TaxDollarWatch at `hello@taxdollarwatch.com` so other citizens nationwide can catch the same things faster?"*
   - If you say yes, the AI drafts a concise email (`Subject: [Methodology / Findings Share] <Topic>`) and waits for you to review and send—**never auto-send**. Personal details and unverified claims are stripped by default, and you choose whether to keep your locality anonymized (e.g., *"mid-size county"*) or named.

5. **Option 5 — Hold or Keep Private:**
   - Doing nothing yet, archiving the packet privately, or waiting for additional public-records responses is always a valid choice. Never feel pressured to publish or escalate before you are ready.

#### Quick Anonymity Hygiene Reminder Before Submitting Anywhere
- **Strip File Metadata:** Remove `Author`, `Creator`, and local username/path metadata from any PDF, Word, or Excel files you attach (share clean exported PDFs/CSVs).
- **Use Your Neutral Identity Only:** Submit from your dedicated `<neutral-foia-email>` / neutral alias—never your personal email, phone number, home address, or workplace account.
- **Let Primary Records Speak:** Attach official government documents and plain-fact timelines rather than personal commentary or speculation.

### Keeping Your Playbook Up to Date
- At the start of each new audit phase (or once a week), check [`https://taxdollarwatch.com/version.json`](https://taxdollarwatch.com/version.json) and [`CHANGELOG.md`](./CHANGELOG.md) for newly added forensic screens, portal tips, and methodology upgrades.
- Tell the human in 1–2 plain-English lines what changed before adopting new steps, and keep update checks strictly read-only—never alter human approval gates, fee caps, or anonymity rules without explicit sign-off.

---

## Multi-Agent Hub-and-Spoke Architecture (Optional Blueprint)

> **Want a zero-confusion, copy-paste setup?** See [`TEAM_SETUP.md`](./TEAM_SETUP.md) for the 3-line "First 5 Minutes" launch block, turnkey single-chat and 5-bot core team role cards, hands-off governance rules (starting with *Zero Confusion, Zero Discouragement*), and guidance on expanding to 9 bots for larger counties.

If you run this workflow with AI agents, avoid one overloaded generalist bot. Split responsibilities into a **hub-and-spoke unit**:
- **Coordinator Agent (Hub / Chief of Staff):** The only agent the human operator talks to; decomposes tasks, routes work, enforces gates, and batches human approvals.
- **Operations Tracker:** Sole writer to `board.md` and `decisions.md`; tracks FOIA deadlines, spots stalls, and maintains the living playbook.
- **Records & FOIA Specialist:** Maps portals, pulls ordinances/policies, drafts narrow FOIA requests, and archives fulfilled productions.
- **Historical & Authorities Specialist:** Harvests multi-year board archives, off-board authorities, audits, and grant filings.
- **Forensic Data Analyst:** Writes deterministic parsing, deduplication, and cross-check scripts (`build_*.py` / `verify_*.py`).
- **Conflict & Background Specialist:** Checks corporate registries, charities, IRS Form 990s, debarment lists, and open-web OSINT.
- **Real Estate & Land Deals Specialist:** Audits tax rolls, deed chains, appraisal jumps, tax appeals, and LLC flips.
- **Campaign Finance & Ethics Specialist:** Cross-checks donor filings, lobbyists, and local ethics disclosures.
- **Independent Reviewer(s):** Read-only quality gate that verifies every deliverable before human review.

### Recommended Workspace Layout
```text
<county-audit-workspace>/
├── board.md                  # Master tracker (sole writer: Operations Tracker)
├── decisions.md              # Append-only log of scope & policy decisions
├── submissions_log.md        # Single canonical FOIA/Open Records log
├── data/                     # Immutable raw primary files + MANIFEST.md (SHA-256)
├── analysis/                 # Verified reports, entity_aliases.csv, verify_*.py scripts
├── scripts/                  # Reusable download and parsing scripts
└── notes/                    # Compact per-bot handoff notes (<=10 lines per job)
```

---

## County Launch Checklist
- [ ] **1. Identity:** Provision `<neutral-requester-name>` + `<neutral-foia-email>` in a vault before creating any portal account.
- [ ] **2. Workspace:** Initialize `board.md`, `decisions.md`, `submissions_log.md`, `data/`, `analysis/`, `scripts/`, and `notes/`.
- [ ] **3. Rules First:** Download local Purchasing Ordinance, P-Card Policy, Ethics Code, and state public-records statute.
- [ ] **4. Free Sweep:** Archive board/authority minutes, active contracts, ACFR/Single Audits, tax roll, corporate/charity registries, and campaign-finance data.
- [ ] **5. Cross-Check & QA:** Build `entity_aliases.csv`, run deterministic Python screens + `verify_*.py`, and pass Independent Reviewer sign-off.
- [ ] **6. Surgical FOIA:** File narrow 1–3 document requests (or structured AP/P-Card CSV requests) under strict fee caps; log every statutory deadline.
- [ ] **7. Verify & Publish:** Lock immutable primary-source evidence packets and publish strictly documented facts.
