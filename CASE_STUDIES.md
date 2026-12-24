# Illustrative Local Government Audit Patterns (Anonymized)

> **Why Names, Exact Figures, and Jurisdictions Are Redacted:**  
> The five patterns below are distilled from real-world local government public-records audits, but **all jurisdictions, agency names, vendor names, official names, dates, parcel IDs, and exact dollar figures have been scrubbed and heavily rounded**. Active citizen-oversight investigations follow a strict rule: **nothing is named publicly until primary-source records verify every fact and any remaining official explanations or exemptions have been checked.** These case studies exist solely to show citizens and journalists *what structural patterns look like in public data* and *how to verify them responsibly*.

---

## Pattern 1 — P-Card Split Charges Sitting ~$500 Under a $5,000 Single-Transaction Cap

- **What Appeared in the Data:**  
  In a multi-year county Purchasing Card (P-Card) log covering more than 100,000 transactions, a deterministic split-detection script flagged clusters where the same cardholder paid the same merchant multiple times on the same date—for example, **more than half a dozen identical charges of roughly $4,500 each (over $30,000 total)** on a single day, each sitting roughly **$500 below a $5,000 per-transaction limit**.
- **How to Verify Before Drawing Conclusions:**  
  1. Check the local **Purchasing Ordinance and P-Card Policy** first: confirm the exact single-transaction cap and whether splitting a purchase to stay under that cap is explicitly prohibited.
  2. Separate **multi-GL cost-center allocations** (one legitimate invoice split across different department accounting codes) from **same-GL splits** (identical account code, identical merchant, same day).
  3. Cross-check the merchant via corporate registries and open-web OSINT to determine whether it is a standard third-party training/supply vendor or has any undisclosed personal tie to the cardholder or approving manager.
- **Surgical Follow-Up:**  
  Request only the itemized receipts and supervisor approval memos for the specific transaction cluster (1–2 pages) rather than a broad department-wide P-Card dump.

---

## Pattern 2 — Multi-Hundred-Thousand-Dollar Liquidated-Damages Waiver on a Public Construction Contract

- **What Appeared in the Data:**  
  An AP check-register screen for high-dollar payments lacking a corresponding governing-board agenda vote surfaced a **roughly $750,000–$800,000 final payment** labeled as a final release of withheld liquidated damages on a multi-million-dollar public-works road contract. Separately, a campaign-finance cross-check showed the contractor and its principal had contributed **tens of thousands of dollars** over several election cycles to sitting members of the governing board.
- **How to Verify Before Drawing Conclusions:**  
  1. Pull the original competitive bid tabulation from free public archives to confirm whether the contractor won fairly as the lowest responsible bidder (ruling out bid-rigging at award).
  2. Check every subsequent board-approved change order to see whether the liquidated-damages release was ever voted on publicly or executed administratively.
  3. Read the **Purchasing Ordinance** section on contract modifications and liquidated damages to determine who holds legal authority to waive or release withheld damages.
- **Surgical Follow-Up:**  
  File a single-document public-records request for the signed liquidated-damages release memo and closeout justification—costing a few dollars instead of requesting the entire construction project file.

---

## Pattern 3 — Blank-PO Payments Continuing After Vendor Federal Debarment

- **What Appeared in the Data:**  
  Cross-checking active AP payees against the free federal **SAM.gov Exclusions** database flagged an LLC receiving **roughly $500,000 in federal-grant-funded lease payments** across multiple blank-PO checks—with **roughly $150,000+ paid on or after the active start date of a multi-year federal debarment**. Property records further showed the LLC was formed less than 90 days before buying the leased building and received its first public payment less than 90 days after closing.
- **How to Verify Before Drawing Conclusions:**  
  1. Verify exact **timeline nuances**: distinguish the debarment's `Active` effective date from its `Creation_Date` in SAM.gov (when the exclusion actually became searchable to local staff).
  2. Check **federal grant compliance rules** (e.g., `2 C.F.R. § 200.214` and `§ 180.300`) and the county's Annual Single Audit to see whether the grant program met the threshold for mandatory SAM.gov checks and whether it was tested as a Major Program.
  3. Pull the original board-approved lease packet to see whether the county originally contracted with a *prior* building owner and payments shifted via a routine lease assignment upon sale.
- **Surgical Follow-Up:**  
  Request only the lease assignment notice, W-9/vendor-onboarding change form, and any SAM.gov verification record on file (1–3 documents).

---

## Pattern 4 — Tax-Appeal Valuation Drops Ahead of Multi-Million-Dollar Public Land Acquisitions

- **What Appeared in the Data:**  
  Auditing off-budget redevelopment authority purchases against the county Tax Assessor roll surfaced commercial anchor parcels where the private owner successfully appealed the property's tax valuation—freezing Fair Market Value around **$4–$5 million**—and then sold the parcel to the public authority roughly a year later for **$10–$12 million (more than 2× the appeal-frozen tax value)**. Immediately after public acquisition, the parcel's tax-exempt appraised value jumped back up by **200%–300%**.
- **How to Verify Before Drawing Conclusions:**  
  1. Pull the full **recorded deed chain** to distinguish a **short-term LLC flip** (bought months earlier for a fraction of the price) from a **long-term institutional hold** (held 7+ years near the same nominal price).
  2. Check whether the deed consideration matches the publicly announced purchase price in board minutes and press releases; flag any multi-million-dollar gap for explanation (e.g., separate personal property, lease buyouts, or closing credits).
  3. Cross-check seller LLC principals against local officials, authority board members, and campaign-finance disclosures.
- **Surgical Follow-Up:**  
  Request the independent third-party appraisal(s) and closing settlement statement (HUD-1 / ALTA) relied upon by the authority board—2 targeted documents.

---

## Pattern 5 — Constitutional-Officer Carve-Outs in Local Ethics Ordinances

- **What Appeared in the Data:**  
  A campaign-finance sweep identified an active public-safety equipment vendor contributing **several thousand dollars directly** to an elected county constitutional officer's campaign while filing local procurement ethics affidavits stating **"No information to disclose."**
- **How to Verify Before Drawing Conclusions:**  
  1. **Never assume a false affidavit before reading the exact ordinance text.** Pull the governing county Ethics Ordinance and check both:
     - **Covered Officials:** Many county ethics codes explicitly exclude independently elected constitutional officers (such as Sheriffs, District Attorneys, or Clerks of Court) because county commissioners lack statutory authority to regulate them.
     - **Disclosure Triggers:** Check whether the ordinance actually sets a dollar threshold or lookback window for campaign contributions, or only requires disclosing *business/financial conflicts* with covered board members.
  2. Document the finding accurately as a **structural statutory/policy gap** (verified vendor donations to an elected official outside local ethics-affidavit scope) rather than falsely accusing the vendor of lying on a form.
- **Why This Pattern Matters:**  
  Reading local ordinances in **Step 2** before publishing prevents embarrassing factual errors and often uncovers the real civic story: legal loopholes that allow taxpayer-funded agencies to operate outside the transparency rules voters assume apply to everyone.
