# Free-First Public Records Checklist

Before spending a dime on paid public-records requests, exhaust every free, already-published public source. In most local governments, **80% or more of the baseline rules, spending totals, vendor identities, and potential conflict links are already online for free**—and what you find there lets you write surgical, low-cost records requests for only the missing primary documents.

---

## 1. Local Rules & Governance Baseline (Know the Thresholds First)

- [ ] **Purchasing / Procurement Ordinance (Municipal or County Code):** Pull the exact dollar thresholds for informal quotes, formal sealed bids/RFPs, sole-source awards, emergency purchases, change orders, contract renewals, leases, and **prohibited split purchases**. Check whether independent elected officials or constitutional officers are covered or exempt.
- [ ] **Purchasing Card (P-Card) & Business Expenditure Policy:** Look on the finance/purchasing pages, adopted budget appendix, or procurement-card RFP addenda for single-transaction limits, monthly limits, split-transaction rules, prohibited merchant categories, and approver/segregation-of-duties rules. Note if the internal cardholder manual is missing online (a clean, cheap future records request).
- [ ] **Code of Ethics & Vendor Disclosure Rules:** Check the local code of ordinances and ethics-board page for gift/gratuity thresholds, vendor/bidder conflict-of-interest or campaign-contribution affidavit requirements, and the exact jurisdictional scope (which officials and boards are covered vs. excluded).
- [ ] **Internal Audit Reports:** Many counties, cities, and school districts publish internal audit reports on procurement, change orders, P-Cards, travel/training, and ethics compliance. These often cite internal policy limits that are not published anywhere else.

## 2. Official Meetings, Contracts & Financial Reports

- [ ] **Governing Board Agendas, Packets & Minutes:** Search board/council meeting portals for consent agendas, work-session packets, vote tallies, award tabulations, contract amendments, liquidated-damages waivers, real-estate authorizations, and attached exhibits.
- [ ] **Annual Budgets & ACFRs (Annual Comprehensive Financial Reports):** Download the last 2–3 adopted budgets and audited ACFRs (plus Single Audit reports for federal grants, available free from the Federal Audit Clearinghouse at `FAC.gov`) to verify total department budgets, debt/lease obligations, capital project totals, related-party disclosures, and audit findings.
- [ ] **Purchasing Portal / Bid & Award Tabulations:** Check the agency's procurement portal for posted RFPs, addenda, bid tabulations, active annual contracts, and vendor lists.
- [ ] **Online Checkbook / Open-Data Portals:** Many states and local governments publish free searchable vendor-payment registers, salary databases, or grant dashboards.

## 3. Entity, Ownership & Financial Cross-Checks

- [ ] **State Corporate / Business Registry (Secretary of State):** Look up every key vendor, LLC, and nonprofit for formation date (flagging newly formed entities winning large awards), registered agent, principal office address, officers/managers, and administrative dissolution or name-change history.
- [ ] **Campaign Finance Portals (State & Local):** Search state ethics/campaign-finance databases and local filing repositories for contributions from vendors, their principals/officers, registered agents, and affiliated LLCs to relevant local candidates or PACs—and check for bundled or same-day contributions around contract awards or zoning votes. Also check officials' **Personal Financial Disclosures (PFDs)**—public ethics filings that list an official's disclosed LLCs, real estate, and side businesses. **Sanity check:** compare the number of itemized search results against the total number of filed PDFs, because some local portals leave more than half of filings unindexed.
- [ ] **County Tax Assessor, GIS & Deed / Land Records:** Cross-check vendor addresses, registered-agent addresses, and public-entity real-estate purchases or leases against free parcel viewers, tax digests, sales histories, and recorded deed indexes (watch for recent flip prices, shared residential addresses, or common LLC managers). **Warning:** always verify static GIS appraisal values against the live tax roll, because GIS snapshots go stale and can create false alarms. You can also compare vendor addresses against public street-view or satellite imagery to see whether a vendor works from a real shop, warehouse, or office rather than a mailbox, virtual office, or home—use strictly public imagery only, and never trespass or visit private homes.
- [ ] **Nonprofit Tax Filings (IRS Form 990):** For nonprofit grantees or affiliated foundations, pull free Form 990 filings (IRS Tax Exempt Organization Search or public 990 aggregators) to inspect officers/directors, related organizations, executive compensation, and revenue sources.

## 4. Legal, Compliance & Oversight Records

- [ ] **Court Dockets (County, State & Federal):** Search free local clerk dockets, `CourtListener` (free federal and state civil dockets), and other public federal/state case indexes for civil lawsuits, bid protests, liens, judgments, bankruptcies, or criminal dispositions involving key vendors or principals.
- [ ] **Debarment & Exclusion Lists:** Check federal (`SAM.gov` exclusions) and state vendor suspension/debarment lists to verify whether an active contractor has prior sanctions or exclusions. The public `SAM.gov` `fileextractservices` V2 exclusions extract works without an API key. **Always** verify any name match with a UEI, EIN, NPI, or address before flagging it, because name-only matching can hit a different person or company with the same name (a homonym).
- [ ] **State Auditor / Comptroller & Regulatory Filings:** Check state audit repositories, professional licensing boards (contractors, engineers, attorneys, appraisers), and state-level grant/economic-development disclosure portals.

---

## Turning Free Findings Into a Surgical Request

Once you finish this checklist, list only the **specific primary documents** that were not posted online—such as:
- A missing signed contract, bid tabulation, or sole-source justification memo (cited by its exact solicitation/agenda number),
- A missing vendor disclosure affidavit,
- A specific agency's native-format AP check register or P-Card log for a defined date window, or
- An unpublished internal P-Card manual or departmental policy.

Then use [`surgical_records_request_template.md`](./surgical_records_request_template.md) to request those 1–3 exact records electronically with a written `$25.00` fee-estimate cap.

Before drafting any request, follow the budget steps in [`surgical_records_request_template.md`](./surgical_records_request_template.md). Ask the user what they want to spend, and set the fee cap to fit that amount.

---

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

