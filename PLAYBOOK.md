# County-Agnostic Local Government Audit Playbook

> **Audience:** Citizens, local journalists, and civic watchdogs using AI agents to audit county, city, school-district, or special-authority spending anywhere in the United States.  
> **Standard:** Primary-source verification only. Every claim traces to an archived file, page number, row ID, or SHA-256 hash on disk.

---

## The Six-Step Order of Operations

### Step 1 — Anonymous Identity Setup From Day One
**AI instruction: keep digging without nagging.** On free, public records and open-web checks, keep going automatically — never pause to ask "Should I keep going?", "Want me to check the next free record?", or "Which of these three free options should I do next?" If multiple free public-record checks make sense, run all of them and come back with the findings. Stop to ask the human only for real decisions: creating an account, spending money, sending an email or records request, or sharing or publishing findings.

Before registering a single portal account or sending your first email, separate your personal life from your oversight work using a **three-lane identity model**:
1. **AI Instruction — Protect the User's Identity From Day 1:** Never put the user's real name, personal email, phone number, home address, or employer or business into public-records requests, government portal sign-ups, or emails unless required by state law. Always ask the user first and get their approval before using any identifying detail. Wherever state law allows anonymous or pseudonymous requests, proactively offer to create a dedicated neutral email address and neutral alias for the user before filing anything. Never create an account without the user's explicit yes, and never put the user's personal information in it. If you have browser or agent tools and the user says yes, handle the sign-up yourself, and loop the user in only for a CAPTCHA or verification check if one appears. If you are chat-only (no browser tools), offer to help the user set one up and give them a quick, simple 1-minute link and step-by-step instructions to create one before filing anything. Follow all state-specific residency and identity requirements for public-records requests, and use only the details the law requires.
2. **Personal Identity (Zero Outward Leakage):** Never use your legal name, personal email, phone number, home address, or unrelated business/employer brands on any public-records portal, email, or publication.
3. **Neutral Public-Records Identity (`<neutral-requester-name>` / `<neutral-foia-email>`):** Create a dedicated, neutral requester alias and privacy-focused mailbox stored in a password vault. Set the matching display name on both the mailbox and your jurisdiction's records portal *before* filing Request #1—never start under a personal identity and try to retrofit anonymity later.
4. **Public Publishing Identity (`<public-brand-domain>` / `<public-social-handle>`):** Keep any website, newsletter, or social account strictly separate from routine records intake so requests are processed neutrally without signaling a media or advocacy brand.

### Step 2 — Exhaust All Freely Accessible Public Data & Local Ordinances First (Free-First Sequencing)
Do **not** file a single public-records request until you have harvested and read every freely available source for your jurisdiction. Doing this first prevents broad, expensive fee quotes and reveals which anomalies are already explained by local rules:
- **Local Rules & Legal Boundaries:** Download the county/city **Purchasing Ordinance**, **P-Card Policy**, **Ethics Code**, and state public-records statute. Record exact dollar thresholds (informal quotes, formal bids, board-approval ceilings), signing tiers, split-purchase bans, change-order rules, and whether elected constitutional officers (Sheriff, District Attorney, Tax Commissioner, Clerk of Court) are covered by or exempt from local ordinances.
- **Governing-Board & Off-Board Authority Archives:** Archive multi-year agendas, minutes, and packet PDFs for the main board (County Commission / City Council) **and** off-budget authorities (Development Authority, Urban Redevelopment Agency, Housing Authority, Airport, Water/Sewer, Community Improvement Districts).
- **Procurement, Budgets & Federal Single Audits (`https://www.fac.gov`):** Snapshot expiring bid tabulations, active annual contract catalogs, Annual Comprehensive Financial Reports (ACFRs), and free Federal Single Audits from the Federal Audit Clearinghouse (`https://www.fac.gov`). Single Audits are required for local governments, school districts, and nonprofits spending above the federal threshold and provide a ready-made roadmap of documented *"material weaknesses"* (serious internal-control breakdowns), *"significant deficiencies,"* and *"questioned costs"* (spending auditors could not confirm met grant rules).
- **Property, Corporate, Licensing & Federal Registries:** Pull the county Tax Assessor parcel/valuation roll, recorded deed chains, state Secretary of State corporate/charity filings, **state trade-licensing boards** (to verify whether high-dollar contractors hold active trade licenses), IRS Form 990s (for local nonprofits tied to officials), and federal/state vendor debarment lists (e.g., SAM.gov).
- **Campaign Finance, PFDs, Civil Court Dockets & Public Imagery:** Download local and state campaign-finance contribution/expenditure filings, **Personal Financial Disclosures (PFDs)** (public ethics filings showing officials' disclosed LLCs, real estate, and side businesses), lobbyist registries, and free **civil court dockets** (`https://www.courtlistener.com` and county clerk court portals — partner breakups, subcontractor nonpayment disputes, and sworn public complaints often reveal shell companies, hidden co-owners, or side deals missing from vendor files). Cross-check high-dollar vendor addresses against **public maps and aerial/street-view imagery** to see whether a vendor operates from a real shop, warehouse, or office versus a UPS Store mailbox, virtual office, or residence, and whether billed outdoor/field work visibly occurred *(strictly public imagery only — never trespass or visit private homes)*.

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
- **Pro-Grade Forensic Techniques (DOJ PCSF & GAO Framework):** Grounded in the U.S. Department of Justice Antitrust Division's Procurement Collusion Strike Force (PCSF, `https://www.justice.gov/atr/procurement-collusion-strike-force`) and the U.S. Government Accountability Office's *A Framework for Managing Fraud Risks in Federal Programs* (GAO-15-593SP, `https://www.gao.gov/products/gao-15-593sp`). Every screen, metadata match, or statistical anomaly is a **lead to verify against primary public records — never proof of fraud, collusion, or wrongdoing**:
  - **Entity-Graph & Network Clustering (`entity_graph_clusters.py`):** Map links across vendors, bidders, and nonprofits sharing a registered agent, street address, CPA/tax preparer, phone number, or web domain to surface hidden vendor clusters.
  - **DOJ PCSF Bid-Collusion & PDF Metadata Checks (`pdf_metadata_forensics.py`):** Screen public bid files for unit-price ratio spreads, bidder turn-taking, and repeated losing bidders who later appear as winner subcontractors; inspect file metadata (author name, software, and creation/edit timestamps) on competing public-record bid PDFs.
  - **Benford's Law & Statistical Outlier Scoring (`benford_threshold_audit.py`):** Screen large invoice and payment tables with Benford's Law (natural amounts start with `1` ~30% of the time and `9` <5%) paired with z-score or interquartile range (IQR) outlier checks to spot split-purchase bunching and fabricated invoice series.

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

### Real-estate and land-deal mini-workflow

County accounts-payable (AP) payment files rarely tag land purchases with an object code, so land deals are easy to miss in a payment sweep. Use this 3-step check instead:

1. **Board and executive-session records.** Read board or council minutes, public executive-session disclosures/notices, and votes about buying, selling, or leasing land.
2. **Multi-year parcel owner changes.** Compare GIS (mapping) parcel owner names across several years, and list parcels whose owner changed to or from the government.
3. **Live tax assessor or deed portal.** Check the live tax assessor or deed site, such as qPublic or the county assessor portal, for the current owner, sale price, and value.

**Warning:** Always check static GIS appraisal values against the live tax roll. GIS snapshots go stale and can create false alarms.

### Field friction and messy portal fallbacks

- **SAM.gov exclusions without a key:** The public `fileextractservices` V2 exclusions extract works without an API key. Always confirm a name match with a UEI, EIN, NPI, or street address before flagging it. A name-only match can hit a different person or company with the same name.
- **Benford scope:** Run Benford first-digit and second-digit checks (D1 and D2) on AP and P-Card payment ledgers, not on round-number not-to-exceed (NTE) contract ceilings. `--band-pct` takes a decimal: use `0.1` for 10%.
- **Sparse vendor files:** When a county vendor file leaves out street address, tax ID (TIN), or phone, join Secretary of State registered-agent and officer filings with `entity_graph_clusters.py --sos-csv`.
- **Local campaign-finance search gaps:** Always compare the number of itemized search results with the total number of filed PDFs. Some portals leave more than half of filings unindexed. For large scanned PDF dumps, use `scripts/pdf_ocr_triage.py`, which keeps OCR workers bounded (`OMP_THREAD_LIMIT=1`).
- **Public-records / FOIA form privacy fallback:** If an agency web form demands a street address or phone number that state law does not require, send the request by direct email from the neutral address instead, only where state law and agency rules allow email requests.
- **Portal and API quirks:** Some neutral-email providers reject another privacy-mail or custom domain during sign-up checks, so try a different neutral provider. Slow down requests to `CourtListener` and other public APIs to stay within public rate limits. Expect PDF-only separate authorities, and bot-protected meeting portals (such as Simbli or Incapsula), to need targeted PDF parsing or a records request.

### Top 8 nationwide fraud screens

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

### Step 4 — Independent Verification & Verification Gate
Separate **production** from **verification**. Every report, CSV, and public-records draft must pass an **Independent Reviewer** before it is treated as verified:
1. **Mandatory Self-Check Script (`verify_*.py`):** Every analyst ships a standalone Python assertion script that independently recomputes every cited total, percentage, date, row count, and file path from raw primary files (`0 FAILED | exit 0`).
2. **Independent Audit Pass:** A separate Independent Reviewer agent (or second human reviewer) runs the verifier, spot-checks primary PDFs/screenshots, confirms homonym exclusions, and checks tone for strict factual neutrality.
3. **Two-Round Anti-Loop Cap:** Cap revision loops at **two rounds**. If an item fails the same criterion twice, mark it `Blocked` and escalate to the human operator for a scope decision rather than burning compute or time.

### Step 5 — Surgical 1–3 Document Public-Records Requests Under Fee Caps
Only after Steps 2–4 isolate concrete, unanswered questions, file narrow Open Records / FOIA requests:
- **Ask the user's budget first.** Follow the budget steps in [`templates/surgical_records_request_template.md`](./templates/surgical_records_request_template.md) before writing any request. Ask the user how much they want to spend, and plan to fit that amount.
- **Start With Structured Exports:** If not already posted online, request 2–3 years of AP Check Registers and P-Card Transaction Logs in native CSV/Excel format first—these are usually cheap and unlock dozens of downstream checks.
- **Keep Follow-Up Requests Surgical:** Ask for **1–3 specific documents** per request (e.g., a named lease agreement, a specific change-order memo, or a liquidated-damages release) with exact dates, contract numbers, and dollar figures so agencies cannot justify broad search/redaction fees.
- **Set a Hard Fee Cap & Budget:** State a modest auto-approval fee cap (e.g., `$25` per request) and track a strict total project FOIA budget at a patient, paced cadence. Never approve a surprise multi-hundred-dollar estimate without first narrowing the request.
- **Track Statutory Deadlines:** Maintain a single canonical `submissions_log.md` recording ticket numbers, submission dates, statutory response deadlines (e.g., 3–5 business days depending on state law), fee quotes, and fulfillment file paths.

### Six more checks before you flag, request, or publish

1. **Confirm on the live source before flagging.** Before you call anything a flag, check the live source. Look up appraisals (the county's value for a property) on the live assessor site, not a saved map snapshot. Add up sums again from the original documents. Check deeds in the live deed records.
2. **Use backup steps when portals fail.**
   - **Blocked sites:** If a site is blocked or shows an error such as 403 (access denied), save the exact link. Then try the agency's other public pages, or plan a narrow records request.
   - **Missing indexes:** If a search index is missing, compare the search results with the full list of posted files, and note what the search left out.
   - **Scanned PDFs:** If a PDF is a scan, use text recognition (OCR, which turns a picture of a page into text). A few pages take minutes. Hundreds of pages can take hours, so sort the files first and read the pages that matter.
   - **Garbled PDFs:** If the text looks garbled, compare other versions of the same report before you rely on it.
   - **Viewer won't display:** If a viewer won't show a public file, try the download button or another reader. If the file needs a login or password, don't try to get around it; ask the records office for it.
   - **Rate limits:** If a site limits how fast you can load pages, go slow and be polite. Wait between requests.
   - **Forms that ask for personal details:** Does a web form demand a name, address, or phone number? If so, use the agency's records email instead. Do this only if state law and agency rules allow requests by email.
3. **Track every records request.** Keep one tracker for every request. Count each deadline in business days, and skip weekends and official holidays. Late December is often slow, so do not treat a holiday delay as a refusal. Watch for portals that change the date of a request or close it as a duplicate. Send one request per submission, and give each request a clear, different title. The tracker and polite letters for follow-up, missed deadlines, reopening, and escalation are in `templates/records_request_tracker.md` ([kit copy](https://taxdollarwatch.com/kit/templates/records_request_tracker.md)).
4. **Map the county before you start.** List what is usually online and what usually needs a request. Also check the separate authorities. These are the development authority, housing authority, hospital authority, library board, urban redevelopment agency, school district, board of health, and water and sewer authority. Their audits and minutes are often on their own websites, in the county board packet, or at the state audit office. If a county has no public checkbook or purchasing-card (P-Card) log, use budgets, audits, meeting packets, and bid awards first, then request the missing payment list. See `templates/county_starter_map.md` ([kit copy](https://taxdollarwatch.com/kit/templates/county_starter_map.md)).
5. **Run the new screens.** A match is a lead to check, not proof of wrongdoing.
   - Add up the line items on a card statement and compare that sum with the printed total.
   - Compare the true change-order percent with the percent written on its label, including the running total of all change orders.
   - Follow a land vote in a closed session to the deed, and then to the appraisal.
   - Look at each tax-increment or incentive district. Such a district is often called a TAD or a TIF. TAD means tax allocation district. TIF means tax increment financing. Compare it with parcel sales. Do the same for any other incentive.
   - A name match on the SAM.gov exclusion list (the federal list of banned contractors) can be a different person or company with the same name. Confirm it with other identifiers, such as a unique entity ID, a tax ID, or an address. Never assume the match is the same party.
   - Verify current law. Check the official state legislature or state code site, not a copy posted by a county, which can be outdated.
6. **Check claim accuracy before publishing.** Say whether something was filed, or only offered. If you checked only some items, say "X of Y checked." Do not say all items were checked. Use the correct tense and neutral wording. In a roll-up, if some records are still outstanding, say the finding is partial. Label a timing overlap, such as a donation near a contract, as "Questions to Verify," never as an allegation.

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

4. **Option 4 — Opt-In Methodology & Findings Share with TaxDollarWatch (`hello@taxdollarwatch.com`):** The purpose of sharing is so that TaxDollarWatch can learn and improve the methodology it shares here. Participation is entirely optional, but appreciated.
   - If a verified round uncovered a strong pattern or a useful new script, prompt, or public-records portal trick, the AI may ask once in plain English:
     > *"We uncovered some real patterns here. Would you like to share a summary (or what worked in our method) with TaxDollarWatch at `hello@taxdollarwatch.com` so other citizens nationwide can catch the same things faster?"*
   - If you say yes, the AI drafts a concise email (`Subject: [Methodology / Findings Share] <Topic>`) and waits for you to review and send—**never auto-send**. Personal details and unverified claims are stripped by default, and you choose whether to keep your locality anonymized (e.g., *"mid-size county"*) or named.

5. **Option 5 — Hold or Keep Private:**
   - Doing nothing yet, archiving the packet privately, or waiting for additional public-records responses is always a valid choice. Never feel pressured to publish or escalate before you are ready.

#### Build a 2-Page Printable Case Brief Per Verified Finding (`scripts/build_case_brief.py`)
- Run `python3 scripts/build_case_brief.py --input <case.json> --output-html <brief.html> --audience <mode>` (see `examples/sample_case_input.json` for the exact schema) to generate a clean, printable 2-page HTML/PDF brief per verified finding.
- Choose one of four audience modes: `general` (plain-English overview + verification checklist), `reporter` (newsroom pitch hook + document-pull list), `auditor` (audit scope + review touchpoints), or `public_comment` (timed 3-minute speaking script).
- Every brief includes the headline dollar amount, bold factual hook, 3-sentence summary, chronological timeline, compact primary-source receipts table with 8-character SHA-256 previews, neutral open questions, mandatory evidentiary caveat, and zero hidden `Author` metadata.

#### On-Demand Master Findings Roll-Up Document (`templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md`)
- **When to use it:** Whenever the user asks to see everything found so far, such as "sum up all our cases," "give me a master list of everything suspicious we found," or "put all the findings in one document," generate **one easily navigable roll-up document** covering **all** suspicious cases found to date.
- **Different from the single-case brief:** The 2-page Case Brief Builder (`scripts/build_case_brief.py`) covers **one** finished case for handing to a journalist or auditor. The Master Findings Roll-Up covers **all** cases together in one file.
- **Template:** [`templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md) (site copy: [`/kit/templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md`](https://taxdollarwatch.com/kit/templates/MASTER_FINDINGS_ROLLUP_TEMPLATE.md)).
- **Ask how it will be used:** Ask (or work out from what the user said) who will read the document, then present the same verified findings in one of four formats. If the user does not say, use Mode 1.
- **Shared baseline for all four formats:** The Journalist / Press Packet is the baseline for all four formats. Every audience mode keeps this exact six-step structure and order, and only adapts the emphasis inside each case card. Steps 1 through 5 make up Page 1:
   1. **About this packet:** A calm, neutral box saying this is an AI-assisted analysis of the city or county's publicly available records, plus any open-records responses. End with: "We ran all of the numbers, and here is what they reveal." Do not use an alarm-colored warning box.
   2. **Records Reviewed:** Summarize each set of records reviewed, its size, and its dates, using everyday words such as "unique checks" (never "deduped").
   3. **Flagged for Closer Review:** In a separate section right below, show the exact total flagged dollars across all included cases, counting each dollar once and matching the companion CSV. Add 2 or 3 verified standout facts, each linking straight to its case in HTML and PDF.
   4. **Leads, not accusations:** Add a short, calm note that these are leads from public records, not accusations, and that ordinary explanations may still apply.
   5. **Clickable Case List:** Link to every case, sorted highest to lowest by dollar amount. Use a 2-column grid when needed to keep these first five steps on Page 1. Set no arbitrary limit on the number of cases; include every strong verified case.
   6. **Cases 1…N:** Go straight from Page 1 into the cases, with one airy, easy-to-scan page per case. Write at an 11th-grade reading level or simpler. Give each case a compact "How to Verify" citation box and an "↑ Back to Contents" link.
- **No redundant pages:** Skip redundant standalone pages. Do not add a separate Summary Table, Charts/Timelines, Key Dates, or 5-Minute Fact-Check pages unless the user explicitly asks for them.
- **Emphasis inside each case card:**
   1. **Mode 1: Master Index (default, personal review):** Inside each case card, emphasize plain-English takeaways for residents and the next public record to request.
   2. **Mode 2: Journalist / Press Packet:** This is the baseline. Inside each case card, emphasize sharp, neutral on-the-record questions for officials.
   3. **Mode 3: Attorney / Oversight Referral Packet:** Inside each case card, keep confirmed facts separate from open questions. Put exhibit file paths, SHA-256 fingerprints, and exact law, contract, and parcel references inside "How to Verify". Draw no legal conclusions.
   4. **Mode 4: Public Meeting / City Council & County Commission Packet:** Inside the case cards, emphasize talking points that together fill a 2 to 3 minute public-comment slot, and mark 3 to 5 concrete questions for the public record across the packet.
- **Purpose and handoff:** The main purpose is to give the user a quick way to hand off everything found so far to someone else, such as a resident, a journalist, an attorney, an auditor, or the people at a public meeting. For every format, deliver HTML, a printable PDF, and a companion sortable CSV. In HTML, use html { scroll-behavior: smooth; }, make the case list and standout cards clickable, and put "↑ Back to Contents" on every case card. Print the PDF with --no-pdf-header-footer, keep real clickable internal /Subtype /Link jumps, clear the author information (Author: NONE), and leave 0 file:// URIs. The CSV has one row per case, and its headline dollars must add up to the exact Page 1 total, with each dollar counted once. Attorney / Oversight Referral Packets may also include a folder of saved files and a separate exhibit CSV with file paths and SHA-256 fingerprints.
- **Readability first:** Put human readability first: in all four formats, target an **11th-grade reading level or simpler**. Use short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs, along with dates, pages, and links, in a separate **"How to Verify"** citation block for each case, so the story stays clear. Use a clean, easy-to-scan layout, keep paragraphs to 2 or 3 sentences at most, and avoid walls of text. Design it so a busy reader, whether a reporter, council member, attorney, or neighbor, can grasp every case and check the original sources in minutes.
- **Rules for every mode:** Use primary public records only, cite the exact date, ID, and page for every number, never accuse anyone of a crime or fraud without formal charges, note ordinary explanations that still need checking, leave out personal contact details, and keep the user's identity private if they choose to stay anonymous. Replace every `[BRACKET]` and `[EXAMPLE]` placeholder. The user decides whether and with whom to share it.

#### Quick Anonymity Hygiene Reminder Before Submitting Anywhere
- **Strip File Metadata:** Remove `Author`, `Creator`, and local username/path metadata from any PDF, Word, or Excel files you attach (share clean exported PDFs/CSVs).
- **Use Your Neutral Identity Only:** Submit from your dedicated `<neutral-foia-email>` / neutral alias—never your personal email, phone number, home address, or workplace account.
- **Let Primary Records Speak:** Attach official government documents and plain-fact timelines rather than personal commentary or speculation.
- **Tamper-Proof Timestamps (Free, Zero PII On-Chain):** Once a primary-source evidence bundle is locked, create a SHA-256 hash (`sha256sum`) and stamp it with **[OpenTimestamps](https://opentimestamps.org)** (free Bitcoin-anchored `.ots` receipt; the file never leaves your computer and zero personal data goes on-chain). Avoid uploading raw files containing personal addresses, unverified claims, or restricted records to permanent networks like IPFS/Arweave that cannot honor takedown requests. Full guide: [`docs/PROOF_OF_EXISTENCE.md`](https://raw.githubusercontent.com/TaxDollarWatch/local-gov-audit-kit/main/docs/PROOF_OF_EXISTENCE.md).

### Keeping Your Playbook Up to Date
- At the start of each new audit phase (or once a week), check [`https://taxdollarwatch.com/version.json`](https://taxdollarwatch.com/version.json) and [`CHANGELOG.md`](./CHANGELOG.md) for newly added forensic screens, portal tips, and methodology upgrades.
- Tell the human in 1–2 plain-English lines what changed before adopting new steps, and keep update checks strictly read-only—never alter human approval gates, fee caps, or anonymity rules without explicit sign-off.

---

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
