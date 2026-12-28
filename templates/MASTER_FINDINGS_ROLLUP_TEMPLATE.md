# Master Findings Roll-Up Template (On-Demand, All Cases Found So Far)

Use this template when the user asks to see **everything found so far** in one place, for example: "sum up all our cases," "give me a master list of everything suspicious we found," or "make one document with all the findings." The result is a single, easy-to-navigate document that lists every suspicious case found to date, with a quick-jump table of contents, a summary table, and exact sources for every number.

This is **different from the 2-page Case Brief Builder** (`scripts/build_case_brief.py`), which covers **one** finished case for handing to a journalist or auditor. The roll-up covers **all** cases together.

The main purpose of this roll-up is to give the user a quick way to **hand off everything found so far** to someone else, such as a journalist, an attorney, an auditor, or the people at a public meeting. The same verified findings can be laid out **four different ways**, depending on who will read the document. Ask the user how they plan to use it, or pick the best fit from what they said. If they do not say, use Mode 1.

| Mode | Who it is for | Best file types and visuals | Jump to |
|---|---|---|---|
| **Mode 1: Master Index** (default, personal review) | The user, reviewing everything found so far | Navigable Markdown or HTML page, or a PDF, with a quick-jump table of contents and a ranked summary table; optional CSV spreadsheet of all cases | [Mode 1](#mode-1-master-index-default-personal-review) |
| **Mode 2: Journalist / Press Packet** | A reporter or newsroom | Easy-to-scan PDF or Markdown brief, plus a clean CSV spreadsheet of the raw numbers and dates, plus a simple comparison chart or timeline picture | [Mode 2](#mode-2-journalist--press-packet) |
| **Mode 3: Attorney / Oversight Referral Packet** | An attorney, auditor, or oversight office | Structured PDF or Markdown, plus record tables in date order, plus an exhibit index as a CSV spreadsheet or a folder of saved files with paths and SHA-256 fingerprints | [Mode 3](#mode-3-attorney--oversight-referral-packet) |
| **Mode 4: Public Meeting Packet** | A 2 to 3 minute public-comment slot at a city council, county commission, or school board meeting, plus a printed handout | Clean printable 1 to 2 page PDF or HTML handout with an easy-to-scan table or one simple chart, plus spoken talking points | [Mode 4](#mode-4-public-meeting-packet) |

Other parts of this template:

- [Guardrails Checklist](#guardrails-checklist-read-before-writing-and-again-before-sharing)
- [Shared Case Card](#shared-case-card-repeat-once-per-case) (used inside Modes 1 to 3)
- [Handing Off Your Findings](#handing-off-your-findings-match-the-tables-charts-and-file-type-to-the-reader)
- [Readability First](#readability-first-easy-for-a-busy-person-to-digest)
- [Source Index](#source-index-used-by-every-mode)
- [Final Check](#final-check-before-handing-it-over)

**How the sample layouts work:** Each mode below shows a sample layout. In a sample layout, the document title is shown as a level-2 heading and its sections as level-3 headings, so the links inside this template all work. In the finished document, turn the title into the level-1 heading (`#`) and move every other heading up one level (`###` becomes `##`). The anchor links stay the same.

Text in `[BRACKETS]` is a placeholder. Replace **every** bracketed field with real, cited records, or delete it. Anything marked `[EXAMPLE]` is sample text that shows the format only. Never leave `[EXAMPLE]` text in a finished document.

## Handing Off Your Findings: Match the Tables, Charts, and File Type to the Reader

Adapt more than the wording and layout. Choose the **tables, charts or timelines, and export file type** that fit the person who will receive the findings:

- **Master Index (personal review):** A navigable Markdown or HTML page, or a PDF, with the quick-jump table of contents and the ranked summary table. Optionally add a CSV spreadsheet listing all cases.
- **Journalist / Press Packet:** An easy-to-scan PDF or Markdown brief, plus a clean CSV spreadsheet of the raw numbers and dates, plus a simple comparison chart or timeline picture, so a reporter can fact-check in about 5 minutes.
- **Attorney / Oversight Referral Packet:** A structured PDF or Markdown document, plus record tables in date order, plus an exhibit index as a CSV spreadsheet or a folder of the saved files, listing each file path and SHA-256 fingerprint. No legal conclusions.
- **Public Meeting Packet:** A clean, printable 1 to 2 page PDF or HTML handout with an easy-to-scan table or one simple visual chart, plus 2 to 3 minutes of spoken talking points and 3 to 5 concrete questions for the public record.

Rules for tables and charts:

- Every number in a table or chart must come from a cited public record, and the chart must name its source.
- Keep charts simple: one comparison or one timeline per picture, with plain labels and dollar amounts written out.
- A CSV spreadsheet is a plain table file that opens in any spreadsheet program. Use it when the reader wants to sort or recheck the numbers.
- If you cannot make a chart or PDF, a clear table in Markdown is always acceptable. Say which files you made.
- Before exporting a PDF, remove hidden author information if the user wants to stay anonymous.

## Readability First: Easy for a Busy Person to Digest

Put human readability first: in all four formats, target an **11th-grade reading level**. Use short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs, along with dates, pages, and links, in a separate **"How to Verify"** citation block for each case, so the story stays clear. Use a clean, easy-to-scan layout, keep paragraphs to 2 or 3 sentences at most, and avoid walls of text. Design it so a busy reader, whether a reporter, council member, attorney, or neighbor, can grasp every case and check the original sources in minutes.

- Put the most important point first in each section, and use short headings so the reader can skim.
- Use tables for lists of numbers, dates, and sources instead of long paragraphs.
- Bold only the key dollar figures and case titles, not whole sentences.
- Translate technical, statistical, legal, and accounting jargon into plain English right inside the story, or leave it out. For example, say "the county bought this without asking other companies for prices" instead of "sole-source procurement." Say "more than double the county's estimate of the land's value" instead of relying on a ratio alone.
- Keep exact record IDs out of the story. Put parcel numbers (the county's ID for a piece of land), contract numbers, invoice numbers, and filing IDs in each case's dedicated **"How to Verify"** block. Include the original document title, date, page, and public link or saved file there. If the story needs a source marker, use only a short reference such as S1.1.
- Apply these rules to all four modes, including the attorney packet. Keep every exact citation; only move it out of the narrative.

---

## Guardrails Checklist (Read Before Writing, and Again Before Sharing)

- [ ] **Primary public records only.** Every number, date, and name of an organization traces to an exact source: document title, date, record, agenda, deed, or check ID, page number, and a public web address or saved file path.
- [ ] **No accusations.** Never say or suggest that anyone committed a crime, fraud, bribery, or corruption unless formal charges have been filed and you cite them. Describe only what the public records show.
- [ ] **Name innocent explanations.** For each case, note ordinary explanations that still need checking (for example, a timing coincidence, a records-entry mistake, or a rule that allows the action).
- [ ] **Keep confirmed facts and open questions apart.** Never present an open question as a confirmed fact.
- [ ] **Include every case found so far, and only those.** Do not add cases that were checked and cleared, unless you list them separately as "Checked and explained."
- [ ] **No personal privacy leaks.** Leave out personal home addresses, personal phone numbers, and private emails of ordinary people. If the user wants to stay anonymous, keep their name and contact details out of the document and strip hidden author information from any exported file.
- [ ] **Plain everyday English.** Target an 11th-grade reading level in every mode. Use short, active sentences and everyday words so a neighbor can follow it. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs in **"How to Verify"**. Keep paragraphs to 2 or 3 sentences, with no walls of text.
- [ ] **No legal conclusions** in any mode, including the attorney packet. Lay out the records and let the reader decide what they mean.
- [ ] **The user decides** whether, when, and with whom to share the finished document. Never send it anywhere on your own.

---

## Mode 1: Master Index (Default, Personal Review)

Use this when the user wants to review everything themselves, or does not say how they will use the document.

**Readability:** Target an **11th-grade reading level**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Keep the summary table and each case story free of record IDs. Put exact parcel, contract, invoice, and filing IDs in each case's **"How to Verify"** block.

**Layout, in this order:**

1. Header and Scope Block
2. Quick-Jump Table of Contents
3. At-a-Glance Summary Table
4. One [Shared Case Card](#shared-case-card-repeat-once-per-case) per case, in the same order as the summary table
5. [Source Index](#source-index-used-by-every-mode)

**File type:** Deliver a navigable Markdown or HTML page, or a PDF, and optionally a CSV spreadsheet of all cases.

### [EXAMPLE] Sample Layout: Mode 1 Master Index

## Contents

- [At-a-Glance Summary Table](#at-a-glance-summary-table)
- [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title)
- [Case 2: [EXAMPLE] Short Case Title](#case-2-example-short-case-title)
- [Source Index](#source-index)

### Header and Scope Block

- **Date generated:** [DATE]
- **Cases included:** [NUMBER] suspicious cases found so far
- **Prepared for:** Personal review
- **Please read first:** These are leads found in public records. Each one is worth a closer look. None of them is an accusation that anyone broke the law. Some may have ordinary explanations that still need checking.

### At-a-Glance Summary Table

Rank the cases from strongest to weakest lead (clearest records and largest public impact first). Link each case title to its section.

| # | Case Title | Plain-English Red Flag | Dollar Figure | Verification Status | Open Next Step |
|---|---|---|---|---|---|
| 1 | [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title) | [EXAMPLE] One plain sentence on what looks unusual | [EXAMPLE] $0.00 | [Confirmed in Public Records / Waiting on Records Request / Needs Follow-Up] | [EXAMPLE] The one record to request or question to ask next |
| 2 | [Case 2: [EXAMPLE] Short Case Title](#case-2-example-short-case-title) | [EXAMPLE] One plain sentence on what looks unusual | [EXAMPLE] $0.00 | [STATUS] | [EXAMPLE] ... |

Use only these three verification statuses:

- **Confirmed in Public Records:** every number in the case was checked against the original record.
- **Waiting on Records Request:** a records request has been filed and the answer has not arrived.
- **Needs Follow-Up:** something is still unchecked, such as a second source or a missing page.

### Case 1: [EXAMPLE] Short Case Title

[Fill in using the Shared Case Card below.]

[Back to Contents](#contents)

### Case 2: [EXAMPLE] Short Case Title

[Fill in using the Shared Case Card below.]

[Back to Contents](#contents)

### Source Index

[Fill in using the Source Index at the bottom of this template.]

---

## Shared Case Card (Repeat Once Per Case)

Use this block once for every case in Modes 1, 2, and 3. Write at an **11th-grade reading level** with short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Put exact parcel, contract, invoice, and filing IDs in **How to Verify**. Modes 2 and 3 may shorten the card, but they must keep the **How to Verify** block and the confirmed-versus-open split. In the finished document, the case title is a level-2 heading (`## Case [N]: ...`).

**Dollar figure:** [AMOUNT, or "No dollar figure" if none]
**Verification status:** [Confirmed in Public Records / Waiting on Records Request / Needs Follow-Up]

**What Happened**
[Two to four short, active sentences at an 11th-grade reading level, using everyday words a neighbor can grasp in 10 seconds. Explain any technical, statistical, legal, or accounting term in plain English here. Keep paragraphs to 2 or 3 sentences and leave record IDs for How to Verify.]

**Why It Stands Out**
[Plain-English comparison to the normal rules, typical market values, or past years. Say what would normally be expected, and explain what any percentage or other number means.]

**How to Verify**

List the original public records here. Keep these exact IDs out of the story above.

| Source | Document Title | Date | Parcel / Contract / Invoice / Filing / Agenda / Deed / Check ID | Page | Public URL or Saved File |
|---|---|---|---|---|---|
| S[N].1 | [TITLE] | [DATE] | [ID] | [PAGE] | [URL OR FILE PATH] |
| S[N].2 | [TITLE] | [DATE] | [ID] | [PAGE] | [URL OR FILE PATH] |

**Confirmed Facts vs. Open Questions**

*Confirmed facts (checked against the records in How to Verify):*
- [FACT] (Source S[N].1, page [PAGE])

*Open questions (not yet answered):*
- [QUESTION]
- [ORDINARY EXPLANATION THAT STILL NEEDS CHECKING]

**Lawful Next Step**
[One specific public record to request, one question to ask at a public meeting, or one agency or auditor that accepts referrals.]

---

## Mode 2: Journalist / Press Packet

Use this when the user wants to share the findings with a reporter or newsroom. Lead with what matters most to the public, make every number quick to check, and stay strictly factual.

**Readability:** Target an **11th-grade reading level**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Keep top findings, the timeline, and questions free of exact record IDs. Put parcel, contract, invoice, and filing IDs in each case's **"How to Verify"** block and the separate fact-check section.

**Layout, in this order:**

1. Header, with the date generated, the number of cases, and the same "leads, not accusations" note as Mode 1.
2. Top Public-Interest Hooks: the 3 to 5 strongest findings, one or two sentences each, each starting with its dollar figure and ending with its source ID.
3. Quick-Jump Table of Contents: links to every section and every case.
4. At-a-Glance Summary Table: same columns as Mode 1, strongest story first.
5. Timeline: key dates across all cases, oldest first, each with a source ID.
6. Case sections: one [Shared Case Card](#shared-case-card-repeat-once-per-case) per case, kept short.
7. Questions for Officials: 3 to 6 neutral, on-the-record questions, each tied to a case and a source.
8. How to Verify: 5-Minute Fact-Check List: every source with its link or ID and page, so a reporter can check each number quickly.
9. [Source Index](#source-index-used-by-every-mode).

**File types:** Deliver an easy-to-scan PDF or Markdown brief, plus a clean CSV spreadsheet of the raw numbers and dates, plus a simple comparison chart or timeline picture for 5-minute fact-checking.

### [EXAMPLE] Sample Layout: Mode 2 Press Packet

## Press Packet: Findings on [JURISDICTION] Spending

- **Date generated:** [DATE]
- **Cases included:** [NUMBER]
- **Please read first:** These are leads found in public records, not accusations that anyone broke the law.

### Contents (Press Packet)

- [Top Public-Interest Hooks](#top-public-interest-hooks)
- [Timeline](#timeline)
- [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title)
- [Questions for Officials](#questions-for-officials)
- [How to Verify: 5-Minute Fact-Check List](#how-to-verify-5-minute-fact-check-list)
- [Source Index](#source-index)

### Top Public-Interest Hooks

1. **[EXAMPLE] $0.00:** [EXAMPLE] One or two plain sentences on what the records show and why residents would care. (Source S1.1, page [PAGE])

### Timeline

| Date | What the Record Shows | Case | Source |
|---|---|---|---|
| [DATE] | [EXAMPLE] Plain description | Case [N] | S[N].1, page [PAGE] |

### Questions for Officials

1. [EXAMPLE] "The [DOCUMENT] dated [DATE] lists [FACT]. Can you explain how that decision was made?" (Case [N], Source S[N].1)

Keep questions neutral. Ask what happened or why, and never imply wrongdoing.

### How to Verify: 5-Minute Fact-Check List

| Number to Check | Where to Find It | Page | Link or Saved File |
|---|---|---|---|
| [EXAMPLE] $0.00 | [DOCUMENT TITLE], [ID] | [PAGE] | [URL OR FILE PATH] |

---

## Mode 3: Attorney / Oversight Referral Packet

Use this when the user wants to give the findings to an attorney, an auditor, or an oversight office. Put the evidence first, keep a strict timeline, and leave all conclusions to the reader.

**Readability:** Target an **11th-grade reading level**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Keep every exact parcel, contract, invoice, filing, and rule reference, but put those IDs in each case's **"How to Verify"** block and the separate record tables below. Keep the exhibit list complete. Do not drop or change any source detail.

**Layout, in this order:**

1. Header, with the date generated, the number of cases, and a note that the packet organizes public records and draws no legal conclusions.
2. Quick-Jump Table of Contents.
3. Case List Table: case number, short title, dollar figure, and verification status.
4. Chronological Record Table: every record across all cases in date order.
5. Case sections: one [Shared Case Card](#shared-case-card-repeat-once-per-case) per case, with exact contract, parcel, invoice, filing, and code references in **How to Verify**.
6. Confirmed vs. Unverified Summary: two lists covering all cases.
7. Exhibit Index: every saved file with its path and full SHA-256 fingerprint (a 64-character code that shows a file has not changed).
8. [Source Index](#source-index-used-by-every-mode).

**File types:** Deliver a structured PDF or Markdown document with record tables in date order, plus the exhibit index as a CSV spreadsheet or a folder of saved files with file paths and SHA-256 fingerprints. No legal conclusions.

### [EXAMPLE] Sample Layout: Mode 3 Oversight Referral Packet

## Oversight Referral Packet: [JURISDICTION]

- **Date generated:** [DATE]
- **Cases included:** [NUMBER]
- **Please read first:** This packet organizes public records for review. It draws no legal conclusions and makes no accusation that anyone broke the law.

### Contents (Oversight Referral Packet)

- [Case List Table](#case-list-table)
- [Chronological Record Table](#chronological-record-table)
- [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title)
- [Confirmed vs. Unverified Summary](#confirmed-vs-unverified-summary)
- [Exhibit Index](#exhibit-index)
- [Source Index](#source-index)

### Case List Table

| Case | Short Title | Dollar Figure | Verification Status |
|---|---|---|---|
| 1 | [Case 1: [EXAMPLE] Short Case Title](#case-1-example-short-case-title) | [EXAMPLE] $0.00 | [STATUS] |

### Chronological Record Table

**How to Verify**

| Date | Record Type | Document Title | Parcel / Contract / Invoice / Filing / Rule ID | Page | Case | Exhibit |
|---|---|---|---|---|---|---|
| [DATE] | [Agenda / Minutes / Contract / Deed / Invoice / Check / Filing] | [TITLE] | [ID] | [PAGE] | Case [N] | E[N] |

### Confirmed vs. Unverified Summary

*Confirmed in public records:*
- Case [N]: [FACT] (Exhibit E[N], page [PAGE])

*Unverified or still open:*
- Case [N]: [QUESTION OR MISSING RECORD]

### Exhibit Index

| Exhibit | File Path | Document Title | Date | SHA-256 |
|---|---|---|---|---|
| E1 | [SAVED FILE PATH] | [TITLE] | [DATE] | [FULL 64-CHARACTER SHA-256] |

To get a SHA-256 fingerprint, run `sha256sum [FILE]`. Do not describe any record as proof of a violation.

---

## Mode 4: Public Meeting Packet

Use this for a 2 to 3 minute public-comment slot at a city council, county commission, or school board meeting, plus a clean printed handout for board members and residents.

**Readability:** Target an **11th-grade reading level**, using short, active sentences and everyday words. Translate technical, statistical, legal, and accounting jargon into plain English right inside the story. Write the spoken remarks and handout so listeners can follow them the first time. Leave exact parcel, contract, invoice, and filing IDs out of the spoken remarks and put them in the handout's **"How to Verify"** block.

**Layout, in this order:**

1. Header, with the meeting date and the number of cases.
2. Spoken Talking Points (2 to 3 minutes, about 250 to 375 words): a short opening, one plain sentence per top case with its dollar figure, and a polite closing request.
3. Questions for the Public Record: 3 to 5 concrete questions.
4. Handout Summary Table: easy to scan, with case, plain-English red flag, dollar figure, and source.
5. How to Verify: Sources for Board Members and Residents: short citations with exact IDs, page numbers, and links.
6. [Source Index](#source-index-used-by-every-mode).

**File types:** Deliver a clean, printable 1 to 2 page PDF or HTML handout with an easy-to-scan table or one simple visual chart, alongside the 2 to 3 minute spoken talking points and 3 to 5 concrete questions for the public record.

### [EXAMPLE] Sample Layout: Mode 4 Public Meeting Packet

## Public Meeting Handout: [JURISDICTION]

- **Meeting date:** [DATE]
- **Cases included:** [NUMBER]
- **Please read first:** These are questions raised by public records, not accusations that anyone broke the law.

### Contents (Public Meeting Packet)

- [Spoken Talking Points](#spoken-talking-points)
- [Questions for the Public Record](#questions-for-the-public-record)
- [Handout Summary Table](#handout-summary-table)
- [How to Verify: Sources for Board Members and Residents](#how-to-verify-sources-for-board-members-and-residents)
- [Source Index](#source-index)

### Spoken Talking Points

[EXAMPLE] "Good evening. Thank you for your time. I am here to ask about [NUMBER] items I found in public records."

- [EXAMPLE] "First, [PLAIN FACT] totaling [AMOUNT]. The details are in the handout."

[EXAMPLE] "I respectfully ask the board to look into these items. Thank you."

Keep the spoken part polite and factual. Many meetings limit each speaker to 2 or 3 minutes, so check the local time limit.

### Questions for the Public Record

1. [EXAMPLE] "Can staff provide [SPECIFIC RECORD] for [ITEM]?"
2. [EXAMPLE] "What rule allowed [ACTION] on [DATE]?"
3. [EXAMPLE] "Will the board ask [AUDITOR OR STAFF] to review [ITEM]?"

### Handout Summary Table

| # | Case | Plain-English Red Flag | Dollar Figure | Source |
|---|---|---|---|---|
| 1 | [EXAMPLE] Short Case Title | [EXAMPLE] One plain sentence | [EXAMPLE] $0.00 | See How to Verify, Case 1 |

### How to Verify: Sources for Board Members and Residents

- Case [N]: [DOCUMENT TITLE], [DATE], [PARCEL / CONTRACT / INVOICE / FILING ID], page [PAGE]: [PUBLIC URL]

---

## Source Index (Used by Every Mode)

End every mode with one list of all sources used, so a reader can find each record. Label this list **How to Verify** as shown below, and include every exact parcel, contract, invoice, and filing ID. In the finished document, its heading is `## Source Index`.

**How to Verify**

| Source | Document Title | Date | Parcel / Contract / Invoice / Filing ID | Page | Public URL or Saved File | SHA-256 (if saved) |
|---|---|---|---|---|---|---|
| S1.1 | [TITLE] | [DATE] | [ID] | [PAGE] | [URL OR FILE PATH] | [SHA-256 OR "not saved"] |

## Final Check Before Handing It Over

- [ ] Every `[BRACKET]` and `[EXAMPLE]` has been replaced or removed.
- [ ] Every table-of-contents link jumps to the right section.
- [ ] The number of cases in the header matches the number of case sections.
- [ ] Every dollar figure appears with its source.
- [ ] The story is written at an 11th-grade reading level, with short, active sentences and everyday words. Technical, statistical, legal, and accounting terms are explained in plain English.
- [ ] Exact parcel, contract, invoice, and filing IDs are in **"How to Verify"** blocks or the separate source lists, and none were lost.
- [ ] The layout matches the mode the user asked for.
- [ ] No accusations, no personal contact details, and no hidden author information.
- [ ] The user has reviewed the document and decided what to do with it.
