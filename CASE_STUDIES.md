# Illustrative Local Government Audit Patterns (Anonymized)

> **Why Names, Exact Figures, and Jurisdictions Are Redacted:**  
> The nine patterns below are distilled from real-world local government public-records audits, but **all jurisdictions, agency names, vendor names, official names, dates, parcel IDs, and exact dollar figures have been scrubbed, anonymized, and rounded**. Active citizen-oversight investigations follow a strict rule: **nothing is named publicly until primary-source records verify every fact and any remaining official explanations or exemptions have been checked.** These case studies exist solely to show citizens and journalists *what structural patterns look like in public data* and *how to verify them responsibly*.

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

---

## Pattern 6 — Grant Payments Under an LLC Name While a Nonprofit and a Similarly Named LLC Share an Address

- **What Appeared in the Data:**  
  A comparison of public payment records with free state business filings found **$244,800 paid under a for-profit LLC name**, while a **501(c)(3) nonprofit** received the grant and a similarly named LLC shares that nonprofit's **exact building and registered agent**. Separately, another grant recipient was **dissolved within two years of forming**. These are leads to check, not proof of wrongdoing.
- **How to Verify Before Drawing Conclusions:**  
  1. Confirm whether the LLC payee name reflects a **separate legal entity** or a **vendor-file suffix error** (for example, an "LLC" ending added to a nonprofit's name in the payment system).
  2. Look up each entity in the state business registry: formation date, status, registered agent, principal office address, and officers or managers. A shared address or registered agent can be ordinary (a shared accountant, office suite, or related organization), so treat it as a lead.
  3. Pull the nonprofit's free **IRS Form 990** and any public grant award list to see who received the grant and whether related organizations are disclosed.
- **Surgical Follow-Up:**  
  Request only the grant agreement(s), the grant spending or progress reports, and the vendor-onboarding record that shows the payee name and tax ID on file (1–3 documents).

---

## Pattern 7 — Fast Land Flips Within Days of a Public Land-Use or Rezoning Approval

- **What Appeared in the Data:**  
  A match of governing-board land-use approvals with public deed records found fast price jumps. **Seven days after a board approved a land-use request, the parcel jumped 2.35x (+$3.52M)** in a **same-day double closing**. Another parcel **flipped 3.87x (+$527K) the very next day** after rezoning approval. A quick resale can have ordinary causes, such as a contract signed long before the vote.
- **How to Verify Before Drawing Conclusions:**  
  1. Pull the full **recorded deed chain** for each parcel, including both deeds in any same-day double closing, and note the recording dates, consideration, and parties.
  2. Read the board agenda, minutes, and vote on the land-use or rezoning request, and check when the application was filed versus when the resale closed.
  3. Always check static GIS appraisal values against the **live tax roll**, because GIS snapshots go stale and can create false alarms. Cross-check buyer and seller principals against officials and campaign-finance disclosures.
- **Surgical Follow-Up:**  
  Request the rezoning or land-use application file, any staff report, and any appraisal relied on for the approval (1–3 documents).

---

## Pattern 8 — Surplus Public Land Released With a Nominal $10 Draft Deed, Alongside a $1.59M Housing Payout to an Affiliate

- **What Appeared in the Data:**  
  A review of surplus-land actions and public payment records found an unusual paper trail. A local government approved releasing **surplus right-of-way using a draft deed with only a nominal $10 recital and no stated sale price**. On the same day the recipient bought the adjacent parcel, **$1.59M in federal housing funds** was paid to an **affiliate at the same out-of-state office**. Nominal deed recitals do not prove what was paid.
- **How to Verify Before Drawing Conclusions:**  
  1. Pull the **final recorded deed** and compare it with the draft deed attached to the board action; check whether the recorded deed or closing statement states the actual price.
  2. Read the board agenda and minutes for the surplus-land approval to see whether a sale price, appraisal, or public-benefit purpose was stated.
  3. Trace the $1.59M housing payment in the public payment records, and use state business filings to confirm whether the deed recipient and the payment recipient are affiliates.
- **Surgical Follow-Up:**  
  Request the final executed deed, the closing or settlement statement, and the housing-payment approval or invoice (1–3 documents).

---

## Pattern 9 — Campaign Contributions Within 60 Days of Zoning Votes, With No Recorded Disclosure or Recusal

- **What Appeared in the Data:**  
  A match of public campaign-donation filings with local zoning records found a timing pattern. **Across 35 local zoning cases, 12 had campaign contributions within 0–60 days of board action ($25,750 total).** The minutes recorded **zero commissioner disclosures or recusals**. Timing alone is a lead, not proof of intent.
- **How to Verify Before Drawing Conclusions:**  
  1. Read the local ethics ordinance and any zoning disclosure rule to see whether contributions near a zoning vote must be disclosed, and by whom.
  2. Check the campaign filings for the exact contribution dates, amounts, and donors, and confirm each donor's tie to the zoning applicant or property owner through business filings.
  3. Compare itemized campaign-finance search results against the total number of filed PDFs, because some local portals leave more than half of filings unindexed. Read the meeting minutes and video, if posted, for any disclosure or recusal.
- **Surgical Follow-Up:**  
  Request the zoning case files for the 12 matched cases and any disclosure or recusal forms on file (1–2 targeted requests).
