# Local Government Audit Playbook

This playbook is written for citizens, local journalists, and civic watchdogs who want to review spending by a county, city, school district, or special authority anywhere in the United States. The verification standard is strict: every claim must trace to a saved source record, including an archived file, a page number, a row ID, or a SHA-256 hash.

## The Six-Step Order of Operations

The method follows six steps, and the order matters. First, read the free public records and the local rules that govern spending. Next, use repeatable scripts for the arithmetic and the cross-checks, then verify every finding against the original documents. Request missing records only when a specific question remains unanswered, and leave the decision about verified evidence to the human operator.

## Step 1 — Set up a separate identity on day one

**AI instruction: keep digging without nagging.** On free, public records and open-web checks, keep going automatically — never pause to ask "Should I keep going?", "Want me to check the next free record?", or "Which of these three free options should I do next?" If multiple free public-record checks make sense, run all of them and come back with the findings. Stop to ask the human only for real decisions: creating an account, spending money, sending an email or records request, or sharing or publishing findings.

Before you register on a records portal or send your first email, separate this oversight work from your personal identity and use three distinct roles for requesting, publishing, and private life.

1. **AI instruction: protect the user's identity from Day 1.** Never put the user's real name, personal email, phone number, home address, or employer or business into public-records requests, government portal sign-ups, or emails unless required by state law. Always ask the user first and get their approval before using any identifying detail. Wherever state law allows anonymous or pseudonymous requests, proactively offer to create a dedicated neutral email address and neutral alias for the user before filing anything. Never create an account without the user's explicit yes, and never put the user's personal information in it. If you have browser or agent tools and the user says yes, handle the sign-up yourself, and loop the user in only for a CAPTCHA or verification check if one appears. If you are chat-only (no browser tools), offer to help the user set one up and give them a quick, simple 1-minute link and step-by-step instructions to create one before filing anything. Follow all state-specific residency and identity requirements for public-records requests, and use only the details the law requires.
2. **Personal identity.** Never use your legal name, personal email, phone number, home address, or an unrelated business or employer brand on a public-records portal, email, or publication.
3. **Neutral records identity (`<neutral-requester-name>` / `<neutral-foia-email>`).** Create a dedicated requester name and a privacy-focused mailbox, and store both in a password vault. Set that display name on the mailbox and on the local records portal before you file Request #1. Do not begin under a personal identity and try to add anonymity later.
4. **Public publishing identity (`<public-brand-domain>` / `<public-social-handle>`).** Keep any website, newsletter, or social account separate from routine records requests, so each request is handled as a neutral filing rather than as a media or advocacy brand.

## Step 2 — Read the free public records and local rules first

Do not file a public-records request until you have collected and read the free sources for your jurisdiction, because that first review prevents broad and expensive fee quotes and shows which red flags are already explained by local rules.

- **Local rules and legal limits.** Download the local purchasing ordinance, the government credit-card (P-Card) policy, the ethics code, and the state public-records law. Record the dollar thresholds for informal quotes, formal bids, and board approval. Also record signing levels, any ban on splitting a purchase, change-order rules, and whether independently elected officers are covered or exempt. Those officers include the Sheriff, District Attorney, Tax Commissioner, and Clerk of Court.
- **Board and authority archives.** Save several years of agendas, minutes, and packet PDFs for the main board, such as the County Commission or City Council. Do the same for separate authorities, including the Development Authority, Urban Redevelopment Agency, Housing Authority, Airport, Water/Sewer, and Community Improvement Districts.
- **Purchasing records, budgets, and Federal Single Audits.** Save expiring bid tabulations, current annual contract lists, Annual Comprehensive Financial Reports (ACFRs), and free Federal Single Audits at `https://www.fac.gov`. Single Audits are required for local governments, school districts, and nonprofits spending above the federal threshold and give a ready-made roadmap of documented "material weaknesses" (serious internal-control breakdowns), "significant deficiencies," and "questioned costs" (spending auditors could not confirm met grant rules).
- **Property, business, licensing, and federal registries.** Pull the county tax assessor parcel and valuation roll, recorded deed chains, state Secretary of State business and charity filings, state trade-licensing boards (to check whether high-dollar contractors hold active licenses), IRS Form 990 returns for local nonprofits tied to officials, and federal or state banned-vendor lists, such as SAM.gov.
- **Campaign finance, PFDs, and civil court dockets.** Download local and state campaign contribution and expenditure filings, Personal Financial Disclosures (PFDs — public ethics filings listing officials' disclosed LLCs, real estate, and side businesses), lobbyist registries, and free civil court dockets at `https://www.courtlistener.com` and county clerk portals. Partner breakups, subcontractor nonpayment suits, and sworn public complaints often reveal shell companies, hidden co-owners, or side deals missing from vendor files.
- **Public address and satellite/street-view checks.** Compare high-dollar vendor addresses against public maps and aerial or street-view imagery to see whether a vendor operates from a real shop, warehouse, or office versus a UPS Store mailbox, virtual office, or home, and whether billed outdoor or field work visibly occurred. Use strictly public imagery only — never trespass or visit private homes.

## Step 3 — Use repeatable scripts to check the records

Never ask a language model to skim a 500,000-row spreadsheet or to add figures in ordinary prose. Write Python scripts that you can run again, and use those scripts to normalize names, remove duplicate rows, and cross-check the local files against one another.

- **Confirm the ledger first.** Remove duplicate rows that appear in more than one file. Then confirm that row counts and net dollar totals match the raw source files before you run any screen.
- **Shared name list (`analysis/entity_aliases.csv`).** Keep one cleaned lookup table that links raw vendor names, renamed companies, registered agents, addresses, and principals across accounts-payable, P-Card, business, property, and campaign-finance tables. Tag every match as `Confirmed`, `Probable`, `Candidate`, or `Excluded_Homonym`.
- **Checks that often matter:**
  - **Large vendors paid without a board vote or purchase order.** Flag high-dollar commercial vendors paid above the ordinance threshold with no purchase order and no governing-board vote.
  - **Split P-Card purchases.** Flag the same cardholder and merchant, on the same day or within a short window, when several charges sit just under the single-purchase cap. Separate a genuine split across accounts from a split inside the same account.
  - **Banned or dissolved vendors.** Compare active payees with federal SAM.gov exclusions, state banned-vendor lists, and companies whose registrations were administratively dissolved.
  - **Sudden spending increases and repeated round payments.** Flag new vendors that jump from zero to six figures, and vendors that receive the same round-dollar check each month with no purchase order.
  - **Land deals and tax-appeal timing.** Flag parcels that a public authority bought for a large multiple of a recently lowered tax-appeal value. Also flag a quick LLC resale just before or after a public lease or purchase.
  - **Donor timing.** Compare verified campaign contributions from a vendor or its principals with contract awards, change orders, or waived delay penalties. Use a permutation test when the sample is large enough to support one, and state the limits plainly.
- **Pro-grade forensic checks (DOJ PCSF & GAO methods):** Grounded in the U.S. Department of Justice Antitrust Division's Procurement Collusion Strike Force (PCSF, `https://www.justice.gov/atr/procurement-collusion-strike-force`) and the U.S. Government Accountability Office's *A Framework for Managing Fraud Risks in Federal Programs* (GAO-15-593SP, `https://www.gao.gov/products/gao-15-593sp`). Every match, metadata overlap, or statistical outlier is a lead to verify against primary public records — never proof of fraud, collusion, or wrongdoing.
  - **Entity-graph and network clustering (`entity_graph_clusters.py`).** Map links across vendors, bidders, and nonprofits sharing a registered agent, street address, CPA/tax preparer, phone number, or web domain to surface hidden vendor clusters.
  - **DOJ PCSF bid-collusion and PDF metadata checks (`pdf_metadata_forensics.py`).** Check public bid files for unit-price ratio spreads, bidder turn-taking, and repeat losing bidders who later appear as winner subcontractors, plus file metadata (author name, software, and creation/edit timestamps) on competing public-record bid PDFs.
  - **Benford's Law and statistical outlier scoring (`benford_threshold_audit.py`).** Screen large invoice and payment tables with Benford's Law (natural amounts start with `1` ~30% of the time and `9` <5%) plus z-score or interquartile range (IQR) outlier checks to spot split-purchase bunching and fabricated invoice series.

**Bundled Python forensic scripts (10 stdlib-only CLI tools in `scripts/`):**
- [`run_demo.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/run_demo.py) — end-to-end demo on synthetic sample CSVs
- [`pcard_split_detector.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/pcard_split_detector.py) — same-day/window P-Card split-purchase clusters
- [`ap_threshold_clustering.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/ap_threshold_clustering.py) — AP payments clustering just below approval limits
- [`entity_crosscheck.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/entity_crosscheck.py) — cross-match vendors, donors, and principals
- [`timing_permutation_test.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/timing_permutation_test.py) — donation-to-award timing permutation test
- [`entity_graph_clusters.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/entity_graph_clusters.py) — entity-graph and network clustering with transparent hub pruning
- [`benford_threshold_audit.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/benford_threshold_audit.py) — Benford's Law, round-number, and approval-threshold bunching audit
- [`pdf_metadata_forensics.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/pdf_metadata_forensics.py) — public bid PDF shared-author, timestamp-cluster, and modification-gap forensics
- [`pdf_ocr_triage.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/pdf_ocr_triage.py) — sorts large scanned PDF dumps into text-ready, needs-OCR, and error files, with optional bounded-CPU OCR
- [`build_case_brief.py`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/scripts/build_case_brief.py) — 2-page printable HTML/PDF case brief builder (`general`, `reporter`, `auditor`, or 3-minute `public_comment` script; zero Author metadata; sample: [`examples/sample_case_input.json`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/examples/sample_case_input.json))

## Real-estate and land-deal mini-workflow

County accounts-payable (AP) payment files rarely tag land purchases with an object code, so land deals are easy to miss in a payment sweep. Use this 3-step check instead:

1. **Board and executive-session records.** Read board or council minutes, public executive-session disclosures/notices, and votes about buying, selling, or leasing land.
2. **Multi-year parcel owner changes.** Compare GIS (mapping) parcel owner names across several years, and list parcels whose owner changed to or from the government.
3. **Live tax assessor or deed portal.** Check the live tax assessor or deed site, such as qPublic or the county assessor portal, for the current owner, sale price, and value.

**Warning:** Always check static GIS appraisal values against the live tax roll. GIS snapshots go stale and can create false alarms.

## Field friction and messy portal fallbacks

- **SAM.gov exclusions without a key:** The public `fileextractservices` V2 exclusions extract works without an API key. Always confirm a name match with a UEI, EIN, NPI, or street address before flagging it. A name-only match can hit a different person or company with the same name.
- **Benford scope:** Run Benford first-digit and second-digit checks (D1 and D2) on AP and P-Card payment ledgers, not on round-number not-to-exceed (NTE) contract ceilings. `--band-pct` takes a decimal: use `0.1` for 10%.
- **Sparse vendor files:** When a county vendor file leaves out street address, tax ID (TIN), or phone, join Secretary of State registered-agent and officer filings with `entity_graph_clusters.py --sos-csv`.
- **Local campaign-finance search gaps:** Always compare the number of itemized search results with the total number of filed PDFs. Some portals leave more than half of filings unindexed. For large scanned PDF dumps, use `scripts/pdf_ocr_triage.py`, which keeps OCR workers bounded (`OMP_THREAD_LIMIT=1`).
- **Public-records / FOIA form privacy fallback:** If an agency web form demands a street address or phone number that state law does not require, send the request by direct email from the neutral address instead, only where state law and agency rules allow email requests.
- **Portal and API quirks:** Some neutral-email providers reject another privacy-mail or custom domain during sign-up checks, so try a different neutral provider. Slow down requests to `CourtListener` and other public APIs to stay within public rate limits. Expect PDF-only separate authorities, and bot-protected meeting portals (such as Simbli or Incapsula), to need targeted PDF parsing or a records request.

## Top 8 nationwide fraud screens

These eight screens work for any U.S. town, city, county, school district, or special district. Run each one on the free records that are available, and note which records are missing. A match on any screen is an anomaly and a lead to verify against primary public records, not proof of fraud or wrongdoing.

1. **Bid competition.** Pull posted bid tabulations and bid-opening results, plus council or board packets. Flag unusually tight spreads between bids, especially with identical unit prices; bidders that take turns winning similar lettings; losing bidders that always bid just above the same winner; and winning bids priced just under a review or approval threshold. Verify against the bid tabulation, the award record, and the signed contract.
2. **Low bid, then change-order growth.** Pull award amounts, later change orders, and change-order approval dates from board packets and contract files. Flag contracts whose change orders add up to a large share of the original award, especially when the winner was the low bidder by a wide margin, and change orders approved after the work or invoice date. Verify against the original contract, the change-order backup, and the board minutes that approved each change.
3. **Card and reimbursement coding.** Pull government credit card (P-Card) logs and accounts-payable reimbursement lines. Flag cardholders whose merchant categories differ sharply from others in the same department; charges coded to a generic account, such as professional services, when the merchant is a retailer, restaurant, travel seller, or personal-service business; and reimbursements that are duplicated, round-dollar, or paid to someone who is also a vendor. Verify against itemized receipts, the card statement, and the payment register.
4. **Grant subrecipients.** Pull grant and relief-fund award lists, federal subaward data, IRS Form 990 returns, and Single Audits. Flag subrecipients formed shortly before an award or with revoked tax-exempt status; officers who overlap government staff, officials, or other subrecipients; large gaps between grant amounts received and the revenue or program spending reported on the 990; the same invoice billed under two grant codes; and subrecipients that pass most funds to related organizations. Verify against the award agreement, the 990, the Single Audit, and the payment ledger.
5. **Zoning, permits, and assessment appeals.** Pull zoning, variance, and special-use decisions, permit logs, property-assessment appeal outcomes, campaign-finance filings, and property sale histories. Flag decisions whose timing lines up with campaign donations from applicants or their principals; parcels rezoned and then resold soon after at a large markup; large assessment reductions concentrated with one analyst, board member, or representative; and permits issued much faster than usual for the same permit type. Timing alone is a lead, not evidence of intent. Verify against the decision record, the campaign filings, the appeal file, and the recorded sale history.
6. **Fuel, road-material, and maintenance billing.** Pull fleet fuel-card transaction logs, fuel delivery tickets, tank reconciliations, material weigh tickets, and maintenance or resurfacing quantity reports. Flag fills larger than a vehicle's tank capacity; gallons that do not fit the odometer change; fills on weekends, holidays, or outside shift hours, or several fills of one vehicle in a day; fuel cards assigned to retired vehicles or former employees; delivered gallons that do not match dispensed gallons; billed quantities that do not match inspector reports, or repeated identical quantities; and invoice descriptions that do not match what the vendor was contracted to supply. Verify against the fuel log, the delivery tickets, the work orders, and the inspection quantity reports.
7. **Surplus vehicle and equipment auctions.** Pull surplus declarations and sale approvals, online surplus-auction results, and fleet disposal lists. Flag sale prices far below book value or below comparable auction sales of the same make, model, and year; one buyer or related buyers winning a large share of lots; winning bids that are withdrawn or defaulted and then resold to a related bidder; buyers linked to government employees or vendors through business registrations; and assets declared surplus soon after purchase. Verify against the auction result, the surplus approval, the disposal list, and the state business registry.
8. **Payroll and overtime.** Pull payroll registers, overtime by department, and employee termination dates, where those records are public or lawfully obtained. Flag pay issued after an employee's termination date; several employee IDs paid into one deposit account, or a deposit account that also belongs to a payroll-office employee; overtime far above the rest of the department; overtime concentrated on weekends or holidays without matching dispatch or work-order logs; and employees with no leave use or no supervisor approval on timesheets. Verify against the payroll register, HR termination records, and work or dispatch logs.

Payroll, fuel-card, and reimbursement records can identify individual employees. Review them privately, and share only department-level totals, never individual pay, home addresses, or personal contact details.

## Step 4 — Check the work before you treat it as confirmed

Keep the production of a finding separate from the independent review of that finding, and do not treat any report, CSV, or records-request draft as verified until a separate reviewer has checked it.

1. **A self-check script (`verify_*.py`).** Each analyst ships a standalone Python script that recomputes every cited total, percentage, date, row count, and file path from the raw source files. The script must finish with `0 FAILED` and exit code 0.
2. **An independent review.** A separate reviewer agent, or a second human reviewer, runs the checker, spot-checks the original PDFs or screenshots, confirms that same-name exclusions are correct, and checks that the tone stays factual and neutral.
3. **A two-round limit.** Cap revision loops at two rounds. If an item fails the same test twice, mark it `Blocked` and ask the human operator for a scope decision, rather than spending more time or compute on the same failure.

## Step 5 — Request 1 to 3 specific records, under a fee cap

File a narrow open-records or FOIA request only after Steps 2 through 4 have isolated a concrete question that the free records and the checked analysis still cannot answer.

- **Start with spreadsheet exports.** If they are not already posted, first request 2 to 3 years of accounts-payable check registers and P-Card transaction logs in CSV or Excel. These files are usually inexpensive, and they support dozens of later checks.
- **Keep follow-up requests narrow.** Ask for 1 to 3 specific documents in each request, such as a named lease, one change-order memo, or one release of delay penalties. Include exact dates, contract numbers, and dollar figures so the agency cannot justify a broad search or redaction fee.
- **Set a fee cap and a project budget.** State a modest fee that you will approve without a further question, such as `$25` per request, and track a firm total budget for records requests. Work at a steady pace. Never approve a surprise estimate of several hundred dollars before you narrow the request.
- **Track legal deadlines.** Keep one log, `submissions_log.md`, with ticket numbers, submission dates, legal response deadlines, fee quotes, and the paths of the files you receive. Depending on state law, the response window is often 3 to 5 business days.

## Step 6 — Decide what to do with verified evidence

The human operator always has the final say, and once the review step confirms a set of findings, the AI's job is to lock a permanent evidence packet and then stop. That packet contains the archived government records, exact file paths, row and page numbers, dates, dollar amounts, SHA-256 hashes, and a plain chronological timeline with no legal accusations. The AI never contacts an agency, a reporter, or a public platform on its own, and it presents this menu and waits for your decision.

1. **Anonymous oversight and whistleblower hotlines.** This option fits serious misuse, bid-rigging, ethics violations, or spending that involves federal grant dollars. For state oversight, look up your state's State Auditor or State Comptroller fraud hotline, the State Ethics Commission complaint portal, or the State Attorney General Public Integrity Unit. Most accept anonymous online or mail submissions with attached public-record packets. If the flagged payments touch federal grants, such as ARPA, HUD, DOT, DOJ, or federal education funds, you can submit anonymously to the relevant Federal Office of Inspector General hotline or to GAO FraudNet at `https://www.gao.gov/about/what-gao-does/fraudnet`. Sending serious findings to official investigators before going public avoids tipping off the subjects or undermining an official review.
2. **Investigative journalists and local newsrooms.** You can pitch the verified packet anonymously through a neutral mailbox, a newsroom's encrypted tip line, or SecureDrop. Lead with a one-page brief that explains why the matter matters and attaches the primary documents. Use 3 to 5 bullet points with exact dates, dollar figures, and page or row numbers, so an editor or reporter can check every number in under 5 minutes.
3. **Public accountability and local civic action.** You can bring strictly documented facts to public-comment sessions, local taxpayer associations, or civic newsletters, or publish the primary records so taxpayers can inspect the source files themselves. State only what official records show: dates, amounts, contract numbers, ordinance text, and missing filings. Never allege fraud, bribery, kickbacks, or criminal intent.
4. **Optional sharing with TaxDollarWatch.** The purpose of sharing is so that TaxDollarWatch can learn and improve the methodology it shares here. Participation is entirely optional, but appreciated. If a verified round found a strong pattern, or a useful new script, prompt, or records-portal tip, the AI may ask once, in plain English: "We uncovered some real patterns here. Would you like to share a summary, or what worked in our method, with TaxDollarWatch at `hello@taxdollarwatch.com` so other citizens nationwide can catch the same things faster?" If you say yes, the AI drafts a concise email with the subject `[Methodology / Findings Share]` and waits for you to review and send it. It never sends the email on its own. Personal details and unverified claims are removed by default, and you choose whether to keep your locality unnamed, such as "mid-size county," or to name it.
5. **Hold the findings or keep them private.** Doing nothing yet, archiving the packet privately, or waiting for more records responses is always a valid choice. You should never feel pressure to publish or escalate before you are ready.

**Build a 2-page printable case brief per verified finding:** Run `scripts/build_case_brief.py` on a structured JSON summary of your checked facts (see `examples/sample_case_input.json`) and pick an audience mode — `general`, `reporter`, `auditor`, or `public_comment` (a timed 3-minute speaking script). It builds a clean, shareable 2-page HTML or PDF brief with the headline dollar amount, a bold factual hook, a 3-sentence summary, a timeline, a compact receipts table with 8-character hash previews, neutral questions, and zero hidden `Author` metadata.

Before you submit anything, remove `Author`, `Creator`, and local username or path details from any PDF, Word, or Excel files you attach, and share clean exported PDFs or CSVs. Submit only from your neutral requester name and mailbox, never from a personal email, phone number, home address, or workplace account. Attach official government documents and plain fact timelines rather than personal commentary or speculation.

## Keeping Your Playbook Up to Date

At the start of each new audit phase, or once a week, check `https://taxdollarwatch.com/version.json` and the project changelog at `https://github.com/TaxDollarWatch/local-gov-audit-kit/blob/main/CHANGELOG.md` for newly added checks, portal tips, and method updates. Before adopting any new step, tell the human operator in one or two plain sentences what changed. Keep those update checks read-only, and never alter human approval gates, fee caps, or anonymity rules without explicit sign-off.

## Optional team of AI agents

For a short copy-and-paste setup, see the team guide at `https://github.com/TaxDollarWatch/local-gov-audit-kit/blob/main/TEAM_SETUP.md`. It includes a 3-line launch block for the first 5 minutes, role cards for a single chat and for a core team of 5 bots, rules for hands-off review, and guidance on expanding to 9 bots for larger counties.

If you run this workflow with AI agents, do not assign every responsibility to one general-purpose bot; divide the work so that coordination, records collection, analysis, and independent review stay separate.

- **Coordinator.** This is the only agent the human operator talks to. It breaks tasks apart, routes the work, enforces the review gates, and batches decisions that need a person.
- **Operations tracker.** This agent is the only writer to `board.md` and `decisions.md`. It tracks records-request deadlines, spots stalled work, and keeps the working playbook current.
- **Records specialist.** This agent maps portals, pulls ordinances and policies, drafts narrow records requests, and archives the files that come back.
- **History and authorities specialist.** This agent collects multi-year board archives, records from separate authorities, audits, and grant filings.
- **Data analyst.** This agent writes repeatable scripts that parse, deduplicate, and cross-check the files (`build_*.py` and `verify_*.py`).
- **Background specialist.** This agent checks business registries, charities, IRS Form 990 returns, banned-vendor lists, and public web records.
- **Land-deal specialist.** This agent reviews tax rolls, deed chains, appraisal jumps, tax appeals, and quick LLC resales.
- **Campaign finance and ethics specialist.** This agent compares donor filings, lobbyist records, and local ethics disclosures.
- **Independent reviewer.** This agent has read-only access and checks every deliverable before a person reviews it.

## Recommended workspace layout

```text
<county-audit-workspace>/
├── board.md                  # Master tracker (sole writer: Operations Tracker)
├── decisions.md              # Append-only log of scope and policy decisions
├── submissions_log.md        # Single log of records requests
├── data/                     # Unchanged raw source files + MANIFEST.md (SHA-256)
├── analysis/                 # Verified reports, entity_aliases.csv, verify_*.py scripts
├── scripts/                  # Reusable download and parsing scripts
└── notes/                    # Short handoff notes, 10 lines or fewer per job
```

## County Launch Checklist

- [ ] **1. Identity:** Set up `<neutral-requester-name>` and `<neutral-foia-email>` in a password vault before you create any portal account.
- [ ] **2. Workspace:** Create `board.md`, `decisions.md`, `submissions_log.md`, `data/`, `analysis/`, `scripts/`, and `notes/`.
- [ ] **3. Rules first:** Download the local purchasing ordinance, P-Card policy, ethics code, and state public-records law.
- [ ] **4. Free records:** Save board and authority minutes, active contracts, the ACFR and Single Audits, the tax roll, business and charity registries, and campaign-finance data.
- [ ] **5. Cross-check and review:** Build `entity_aliases.csv`, run the Python screens and `verify_*.py`, and get sign-off from the independent reviewer.
- [ ] **6. Narrow records requests:** File requests for 1 to 3 documents, or for accounts-payable and P-Card CSV exports, under a firm fee cap, and log every legal deadline.
- [ ] **7. Verify and publish:** Lock the evidence packet of source records, and publish only facts that those records document.
