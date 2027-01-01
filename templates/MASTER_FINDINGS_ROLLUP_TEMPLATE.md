# Master Findings Roll-Up Template (On-Demand, All Cases Found So Far)

Use this template when the user asks to see **everything found so far** in one place, for example: "sum up all our cases," "give me a master list of everything suspicious we found," or "make one document with all the findings." The result is a single, easy-to-navigate document: one opening page, followed directly by one page for each case.

This is **different from the 2-page Case Brief Builder** (`scripts/build_case_brief.py`), which covers **one** finished case for handing to a journalist or auditor. The roll-up covers **all** cases together.

The main purpose of this roll-up is to give the user a quick way to **hand off everything found so far** to someone else, such as a neighbor, a journalist, an attorney, an auditor, or the people at a public meeting. Ask the user how they plan to use it, or pick the best fit from what they said. If they do not say, use Mode 1.

**The Journalist / Press Packet is the baseline for all four modes.** Every mode covers the same content in the same top-to-bottom order. **All four modes keep the exact six-step [Shared Baseline Layout](#shared-baseline-layout-all-four-modes).** Only change the emphasis inside each case card to fit the reader.

| Mode | Who it is for | What to emphasize inside each case card | Jump to |
|---|---|---|---|
| **Mode 1: Master Index** (default, personal review) | Residents and the user, reviewing everything found so far | Plain-English takeaways for residents and the next public record to request | [Mode 1](#mode-1-master-index-default-personal-review) |
| **Mode 2: Journalist / Press Packet** | A reporter or newsroom | Sharp, neutral on-the-record questions for officials | [Mode 2](#mode-2-journalist--press-packet) |
| **Mode 3: Attorney / Oversight Referral Packet** | An attorney, auditor, or oversight office | Exhibit file paths, SHA-256 fingerprints, and exact law, contract, and parcel references inside **How to Verify**; no legal conclusions | [Mode 3](#mode-3-attorney--oversight-referral-packet) |
| **Mode 4: Public Meeting Packet** | A city council, county commission, or school board meeting | Talking points for a 2 to 3 minute public-comment slot and concrete questions for the public record | [Mode 4](#mode-4-public-meeting-packet) |

Other parts of this template:

- [Shared Baseline Layout](#shared-baseline-layout-all-four-modes)
- [Shared Case Card](#shared-case-card-repeat-once-per-case) (used by all four modes)
- [Handing Off Your Findings](#handing-off-your-findings-clickable-exports-for-every-reader)
- [Readability First](#readability-first-easy-for-a-busy-person-to-digest)
- [Guardrails Checklist](#guardrails-checklist-read-before-writing-and-again-before-sharing)
- [Final Check](#final-check-before-handing-it-over)

**How the sample layout works:** In the sample below, the document title is shown as a level-3 heading and its sections as level-4 headings. In the finished document, make the title the level-1 heading (`#`) and make each main section and each case a level-2 heading (`##`).

Text in `[BRACKETS]` is a placeholder. Replace **every** bracketed field with real, cited records, or delete it. Anything marked `[EXAMPLE]` is sample text that shows the format only. Never leave `[EXAMPLE]` text in a finished document.

## Shared Baseline Layout (All Four Modes)

Use the Journalist / Press Packet as the baseline. **Every audience mode keeps this exact six-step structure and order.** Steps 1 through 5 fill **Page 1**. Step 6 starts on Page 2.

1. **About this packet:** A calm, neutral box that says what the document is. Explain that it is an AI-assisted analysis of the city or county's publicly available records, plus any records received in response to open-records requests. End with: *"We ran all of the numbers, and here is what they reveal."* If no open-records responses were used, say only that the packet uses publicly available records. Do not open with a red, orange, or other alarm-colored warning box.
2. **Records Reviewed:** A clearly labeled section listing each set of records reviewed, how much it covers, and the dates. Use everyday words, such as "unique checks" (never "deduped") or "card purchases." Mention any other records reviewed in one short line.
3. **Flagged for Closer Review:** A clearly separate section right below **Records Reviewed**. Show the exact total flagged dollars across all included cases, counting each dollar only once. Add 2 or 3 verified standout facts. In HTML and PDF, make each standout card a link straight to its case. Link the total to the case list.
4. **Leads, not accusations:** A short, calm note that these are leads from public records, not accusations, and that ordinary explanations may still apply.
5. **Clickable Case List (Table of Contents):** List every included case with a short title and its dollar amount, sorted **highest to lowest by dollar amount**. Each entry links to its case. Use a 2-column grid when needed so Page 1 fits on one page. There is **no arbitrary limit** on the number of cases. Include every strong verified case.
6. **Cases 1…N:** Go straight from Page 1 into the cases, in the same order as the case list. Give each case **one airy, easy-to-scan page** using the [Shared Case Card](#shared-case-card-repeat-once-per-case). Each card has a compact **How to Verify** citation box and an **"↑ Back to Contents"** link.

**Skip redundant standalone pages.** Do not add a separate Summary Table, Charts/Timelines, Key Dates, 5-Minute Fact-Check, source index, or exhibit pages unless the user explicitly asks for them. Put each case's dates, questions, and sources on that case's own page. End the document with the last case.

If there are so many cases that a readable 2-column list cannot fit on Page 1, first shorten the case titles and tighten spacing. Never drop a strong verified case or make the text too small to read. Only if the list still cannot fit, continue the case list onto the next page and tell the user why.

### Counting and Sorting the Dollars

- Give each case one headline dollar amount. Count every payment, contract increase, land purchase, or other amount **only once** across the whole packet.
- If two cases involve the same money, combine them or count that money in only one case. Explain what each headline amount covers in that case's **How to Verify** box.
- Use exact cents. Add the headline amounts in the companion CSV and confirm that the sum equals the Page 1 total to the cent. Build Page 1, the case cards, and the CSV from the same checked numbers.
- Sort cases by these headline amounts, highest to lowest. If two amounts are equal, keep a consistent order, such as alphabetical by title. Put any included case with no dollar figure last, label it "No dollar figure," and count it as zero in the total.
- Say clearly that this is the total flagged for a closer look. Do not call it money lost or stolen.
- Keep the full amount of records reviewed separate from the flagged total. Do not add standout facts into the total again.

### [EXAMPLE] Sample Layout for Every Mode

#### [EXAMPLE] [JURISDICTION] Public Spending: Findings Packet

**Jurisdiction:** [JURISDICTION] · **Date:** [DATE] · **Cases included:** [NUMBER]

> **About this packet:** [EXAMPLE] This packet is an AI-assisted analysis of [JURISDICTION]'s publicly available records, plus records received in response to open-records requests. It brings together [NUMBER] leads that deserve a closer look. We ran all of the numbers, and here is what they reveal.

#### Records Reviewed

| Public Records | Size | Coverage |
|---|---|---|
| [EXAMPLE] County payments | [EXAMPLE] [TOTAL REVIEWED] | [EXAMPLE] [NUMBER] unique checks ([YEARS]) |
| [EXAMPLE] Board votes | [EXAMPLE] [NUMBER] items | [EXAMPLE] Approved votes ([YEARS]) |

Also reviewed: [EXAMPLE] [OTHER PUBLIC RECORDS OR OPEN-RECORDS RESPONSES, IF ANY]

#### Flagged for Closer Review

- [**[EXAMPLE] [TOTAL FLAGGED DOLLARS]**](#contents) — Total flagged across all [NUMBER] cases, with each dollar counted once
- [**[EXAMPLE] [STANDOUT FACT 1]**](#case-1-example-short-case-title) — [EXAMPLE] Short plain-English label
- [**[EXAMPLE] [STANDOUT FACT 2]**](#case-2-example-short-case-title) — [EXAMPLE] Short plain-English label

> **Leads, not accusations:** Every case here comes from public records. These findings are leads for a closer look, not accusations against anyone. Ordinary reasons, such as approved work or normal timing, may explain what happened and still need checking.

#### Contents

Cases sorted by dollar amount, highest to lowest.

- [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title) — [EXAMPLE] [HIGHEST AMOUNT]
- [Case 2: [EXAMPLE] Short Case Title](#case-2-example-short-case-title) — [EXAMPLE] [NEXT AMOUNT]
- [Continue through Case N. The two cases shown here are examples only.]

#### Case 1: [EXAMPLE] Short Case Title

[Fill in using the [Shared Case Card](#shared-case-card-repeat-once-per-case).]

[↑ Back to Contents](#contents)

#### Case 2: [EXAMPLE] Short Case Title

[Fill in using the [Shared Case Card](#shared-case-card-repeat-once-per-case).]

[↑ Back to Contents](#contents)

---

## Shared Case Card (Repeat Once Per Case)

Use this card once for every case in **all four modes**. Keep the same order inside every card. Adapt only the emphasis for the reader, as described in Modes 1 to 4. Write at an **11th-grade reading level or simpler** with short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs in **How to Verify**.

**Case [N]: [SHORT PLAIN-ENGLISH TITLE]**

**Dollar figure:** [AMOUNT, or "No dollar figure" if none] · **Key dates:** [DATE RANGE] · **Verification status:** [Confirmed in Public Records / Waiting on Records Request / Needs Follow-Up]

**[One bold opening sentence that sums up the case.]**

**What the Records Show**
[EXAMPLE] [One or two short paragraphs explaining what happened and why it stands out. Compare it with what would normally be expected, and explain what any percentage means. Leave record IDs for How to Verify.]

**Confirmed in Public Records**
- [EXAMPLE] [FACT] (S[N].1)
- [EXAMPLE] [FACT] (S[N].2)

**Still Open & Simple Explanations**
- [EXAMPLE] [QUESTION OR MISSING RECORD]
- [EXAMPLE] [ORDINARY EXPLANATION THAT STILL NEEDS CHECKING]

**Questions and Next Steps**
- [EXAMPLE] [One or two neutral questions or one lawful next step, adapted to the reader as described in the chosen mode.]

**How to Verify (Exact Public Records)**

[EXAMPLE] [One short line explaining what the headline dollar amount covers.]

| ID | Record | Date | Exact Parcel / Contract / Invoice / Filing ID and Page | Public Link or Saved File |
|---|---|---|---|---|
| S[N].1 | [TITLE] | [DATE] | [ID], page [PAGE] | [PUBLIC URL OR RELATIVE FILE PATH] |
| S[N].2 | [TITLE] | [DATE] | [ID], page [PAGE] | [PUBLIC URL OR RELATIVE FILE PATH] |

[↑ Back to Contents](#contents)

Use only these three verification statuses:

- **Confirmed in Public Records:** every number in the case was checked against the original record.
- **Waiting on Records Request:** a records request has been filed and the answer has not arrived.
- **Needs Follow-Up:** something is still unchecked, such as a second source or a missing page.

A lawful next step is one specific public record to request, one question to ask at a public meeting, or one agency or auditor that accepts referrals. If a case has more sources than fit on its page, keep the main citations on the card and put the remaining exact citations in a companion data file. Tell the reader where to find them. Never drop or change a source detail.

---

## Guardrails Checklist (Read Before Writing, and Again Before Sharing)

- [ ] **Primary public records only.** Every number, date, and name of an organization traces to an exact source: document title, date, record, agenda, deed, or check ID, page number, and a public web address or saved file path.
- [ ] **No accusations.** Never say or suggest that anyone committed a crime, fraud, bribery, or corruption unless formal charges have been filed and you cite them. Describe only what the public records show.
- [ ] **Name innocent explanations.** For each case, note ordinary explanations that still need checking (for example, a timing coincidence, a records-entry mistake, or a rule that allows the action).
- [ ] **Keep confirmed facts and open questions apart.** Never present an open question as a confirmed fact.
- [ ] **Include every strong verified case found so far, with no arbitrary limit.** Do not drop a case just to fit a fixed number. Leave out cases that were checked and cleared. If the user explicitly asks, list those separately as "Checked and explained."
- [ ] **No personal privacy leaks or hidden identifying details.** Keep private names, internal notes, local computer paths, and private working files out of every export. Leave out personal home addresses, personal phone numbers, and private emails of ordinary people. If the user wants to stay anonymous, keep their name and contact details out of the document and strip hidden author information from any exported file.
- [ ] **Plain everyday English.** Target an 11th-grade reading level or simpler in every mode. Use short, active sentences and everyday words so a neighbor can follow it. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs in **"How to Verify"**. Keep paragraphs to 2 or 3 sentences, with no walls of text.
- [ ] **No legal conclusions** in any mode, including the attorney packet. Lay out the records and let the reader decide what they mean.
- [ ] **The user decides** whether, when, and with whom to share the finished document. Never send it anywhere on your own.

---

## Mode 1: Master Index (Default, Personal Review)

Use this when a resident or the user wants to review everything themselves, or does not say how they will use the document. Keep the exact six steps and order of the [Shared Baseline Layout](#shared-baseline-layout-all-four-modes).

**Inside each case card:** Emphasize plain-English takeaways for residents and the next public-record step. Label the questions section **What This Means for Residents and What to Ask Next**. Give one or two short takeaways and one specific record the resident can request.

**Readability:** Target an **11th-grade reading level or simpler**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact record IDs in each case's **"How to Verify"** block.

**File types:** Deliver a navigable HTML page, a printable PDF, and the companion sortable CSV. Add Markdown if the user wants to edit the text.

## Mode 2: Journalist / Press Packet

Use this when the user wants to share the findings with a reporter or newsroom. **This packet sets the baseline for every mode.** Keep the exact six steps and order of the [Shared Baseline Layout](#shared-baseline-layout-all-four-modes). Stay strictly factual.

**Inside each case card:** Emphasize why the case matters to the public. Label the questions section **Questions to Ask Officials**, and write one or two sharp, neutral on-the-record questions. Ask what happened or why, and never imply wrongdoing. [EXAMPLE] "Can you explain how this decision was made and provide the records behind it?"

**Readability:** Target an **11th-grade reading level or simpler**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Keep the story and questions free of exact record IDs. Put parcel, contract, invoice, and filing IDs in each case's **"How to Verify"** block so a reporter can check the facts quickly.

**File types:** Deliver a navigable HTML page, a printable PDF, and the companion sortable CSV. Add Markdown if the reporter wants to edit the text.

## Mode 3: Attorney / Oversight Referral Packet

Use this when the user wants to give the findings to an attorney, an auditor, or an oversight office. Keep the exact six steps and order of the [Shared Baseline Layout](#shared-baseline-layout-all-four-modes). Leave all conclusions to the reader.

**Inside each case card:** Emphasize the records themselves. Keep confirmed facts clearly separate from unverified items. Inside that case's **How to Verify** box, list sources in date order and include exact law, rule, contract, parcel, invoice, and filing references. Add each exhibit's label, relative file path, and full SHA-256 fingerprint (a 64-character code that shows a file has not changed). To get one, run `sha256sum [FILE]`. Label the questions section **Records to Review Next**. Draw no legal conclusions and do not describe any record as proof of a violation.

**Readability:** Target an **11th-grade reading level or simpler**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Keep every exact citation. Do not drop or change any source detail.

**File types:** Deliver a navigable HTML page, a printable PDF, and the companion sortable CSV. If saved files are shared, add a folder of those files and a separate exhibit CSV listing each case, exhibit label, relative file path, and full SHA-256 fingerprint. This keeps long fingerprints from crowding the case page. Still point to each exhibit from the case's **How to Verify** box.

## Mode 4: Public Meeting Packet

Use this for a 2 to 3 minute public-comment slot at a city council, county commission, or school board meeting, plus a clean printed handout for board members and residents. Keep the exact six steps and order of the [Shared Baseline Layout](#shared-baseline-layout-all-four-modes). Add the meeting date to the small title line at the top of Page 1.

**Inside each case card:** Emphasize short spoken talking points and concrete questions for the public record. Label the questions section **Talking Points and Questions for the Public Record**. Across the whole packet, mark a selection of talking points that together take 2 to 3 minutes (about 250 to 375 words), and mark 3 to 5 concrete questions to enter into the public record. Keep every marked item inside its own case card. Keep remarks polite and factual, and check the local time limit.

**Readability:** Target an **11th-grade reading level or simpler**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Write spoken remarks so listeners can follow them the first time. Leave exact record IDs out of the spoken remarks and put them in each case's **"How to Verify"** block.

**File types:** Deliver a clean, printable PDF handout, a navigable HTML page, and the companion sortable CSV.

---

## Handing Off Your Findings: Clickable Exports for Every Reader

The main purpose is a quick handoff of everything found so far. In every mode, deliver the same six-step packet as **HTML, PDF, and a companion CSV**. Markdown is optional. Use the same checked data for every export.

### HTML and Visual Layout

- Use `html { scroll-behavior: smooth; }`. Turn off smooth scrolling for readers who prefer reduced motion with `@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }`.
- Give the contents section `id="toc"` and each case a unique ID, such as `id="case-1"`. Make every case-list entry and every standout card a real `<a href="#case-1">` link. End every case card with `<a href="#toc">↑ Back to Contents</a>`. Check that every link has a matching target.
- In Markdown, use the same links with anchors that match the actual headings, or use explicit anchors where the Markdown reader supports them.
- Use a clean white page, dark text, and a simple sans-serif font. Put a short title and one line with the jurisdiction, date, and case count at the top.
- Make **About this packet** a neutral light-gray box with a light-gray border. Show **Records Reviewed** as a row of small tiles, each with a size, a plain label, and the coverage.
- Give **Flagged for Closer Review** its own light blue-gray box. Put the total first, followed by the clickable standout cards. Keep the **Leads, not accusations** note in a calm neutral box.
- Show the case list in two columns when needed, reading down the first column and then the second. Put each case title on the left and its dollar amount on the right.
- Start each case card with the case number, title, key dates, and status, and place the headline dollar amount beside the title. Follow with the bold opening sentence and the story. Put confirmed facts and open questions side by side in two columns, then the questions or next steps, then a compact **How to Verify** box.
- On small screens, stack the columns into one so the page does not scroll sideways. Keep links readable and show a clear outline when a keyboard user selects a link.

### Printable PDF

- Print the HTML to a Letter-size PDF with headless Chrome or Chromium, using `--no-pdf-header-footer`. Keep real internal `<a href="#...">` links so the PDF contains clickable `/Subtype /Link` jump annotations.
- Use CSS page breaks so Page 1 holds only the opening sections and each case starts on its own page: `.case-card { break-before: page; break-inside: avoid; }`. Leave comfortable spacing and keep text large enough to read.
- Clear hidden author information so the PDF shows **Author: NONE**. Also remove any Creator or other metadata that identifies the user or their computer.
- Make sure the exported files contain **0** `file://` URIs. Use public web links or neutral relative file names for saved records.
- Open the finished PDF. Check that it has **1 + N pages** (one opening page plus one page per case), that every internal link jumps to the right place, and that no text is cut off.

### Companion Sortable CSV

Provide one CSV spreadsheet (a plain table file that opens in any spreadsheet program), with **exactly one row per case**. Sort the rows by headline dollars, highest to lowest. Store dollar amounts as plain numbers so readers can sort them.

| case_rank | case_id | case_title | headline_dollars_usd | dollar_basis_note | key_dates | primary_record_ids | confirmed_summary | top_open_question | status_label |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CASE-01 | [EXAMPLE] Short Case Title | [EXAMPLE] [AMOUNT] | [EXAMPLE] What this amount covers | [DATES] | [IDS] | [EXAMPLE] Confirmed fact | [EXAMPLE] Open question | [STATUS] |

- The sum of `headline_dollars_usd` must equal the exact Page 1 total, with no overlapping dollars. Do not add a total row to the CSV, so sorting stays clean.
- Leave private notes, personal details, and internal working-file paths out of the CSV.
- If a text cell starts with `=`, `+`, `-`, or `@`, make it safe to open in a spreadsheet by adding a leading apostrophe.

If the user explicitly asks for an extra chart or timeline, use only cited public records, name the source, and keep it simple. If you cannot make one of the file types, provide the files you can and tell the user which ones are missing.

## Readability First: Easy for a Busy Person to Digest

Put human readability first: in all four formats, target an **11th-grade reading level or simpler**. Use short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs, along with dates, pages, and links, in a separate **"How to Verify"** citation block for each case, so the story stays clear. Use a clean, easy-to-scan layout, keep paragraphs to 2 or 3 sentences at most, and avoid walls of text. Design it so a busy reader, whether a reporter, council member, attorney, or neighbor, can grasp every case and check the original sources in minutes.

- Put the most important point first in each section, and use short headings so the reader can skim.
- Use compact tables for lists of numbers, dates, and sources instead of long paragraphs.
- Bold only the key dollar figures, case titles, and each case's opening sentence.
- Translate technical, statistical, legal, and accounting jargon into plain English right inside the story, or leave it out. For example, say "the county bought this without asking other companies for prices" instead of "sole-source procurement." Say "unique checks" when each payment was counted only once.
- Keep exact record IDs out of the story. Put parcel numbers (the county's ID for a piece of land), contract numbers, invoice numbers, and filing IDs in each case's dedicated **"How to Verify"** block. Include the original document title, date, page, and public link or saved file there. If the story needs a source marker, use only a short reference such as S1.1.
- Apply these rules to all four modes, including the attorney packet. Keep every exact citation; only move it out of the narrative.

## Partial Findings and Timing Overlaps

- **Partial findings.** If some records are still outstanding, say the finding is partial. Say which records are still missing, and do not describe a partial finding as final.
- **How many items were checked.** If only some items were checked, say "X of Y checked." Say whether something was filed, or only offered. Use the correct tense and neutral wording.
- **Timing overlaps.** Label a timing overlap, such as a donation near a contract, as **"Questions to Verify"**, never as an allegation.

## Final Check Before Handing It Over

- [ ] Every `[BRACKET]` and `[EXAMPLE]` has been replaced or removed.
- [ ] The chosen mode follows the exact six-step baseline order, with Page 1 followed directly by Cases 1 through N.
- [ ] Every strong verified case is included, sorted highest to lowest by dollar amount.
- [ ] The number of cases at the top matches the case list, the case cards, and the CSV rows.
- [ ] The CSV headline dollars add up to the exact Page 1 total, and no dollar is counted twice.
- [ ] Every case-list link, standout link, and **"↑ Back to Contents"** link jumps to the right place in HTML and PDF.
- [ ] The PDF has one opening page and one page per case, no browser headers or footers, **Author: NONE**, and **0** `file://` URIs.
- [ ] There are no redundant standalone pages, unless the user explicitly asked for them.
- [ ] Every dollar figure appears with its source.
- [ ] The story is written at an 11th-grade reading level or simpler, with short, active sentences and everyday words. Technical, statistical, legal, and accounting terms are explained in plain English.
- [ ] Exact parcel, contract, invoice, and filing IDs are in **"How to Verify"** blocks or a companion data file, and none were lost.
- [ ] No accusations, no legal conclusions, no personal contact details, and no hidden author information.
- [ ] The user has reviewed the document and decided what to do with it.
