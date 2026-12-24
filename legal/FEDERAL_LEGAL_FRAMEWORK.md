# Federal Legal Framework & Practical Defense Checklist for TaxDollarWatch

**TaxDollarWatch** — \`taxdollarwatch.com\`, \`taxdollarwatch.com/ai\`, the MIT-licensed GitHub repository, and the \`hello@taxdollarwatch.com\` tip inbox
**Audience:** TaxDollarWatch as an open-source educational publisher, and individual citizen auditors nationwide who investigate local, state, and federal public spending
**Document type:** Educational reference. It compiles primary federal sources and explains how they apply to lawful public-records auditing and publication.
**Last primary-source verification:** December 24, 2026 (ET)

---

> ## ⚠️ Educational Overview — Not Formal Legal Advice
>
> This document is a general educational overview of federal law. **It is not legal advice, does not create an attorney-client relationship, and is no substitute for advice from a licensed attorney** in the relevant jurisdiction. Laws change, courts interpret them differently, and **state law** (defamation, privacy, anti-SLAPP statutes, public-records laws, business-entity statutes, insurance regulation) adds rules this federal overview does not cover. Anyone facing a demand letter, subpoena, cease-and-desist notice, takedown demand, threatened claim, or enforcement inquiry should consult a licensed attorney promptly. The same notice applies to the entity and structural shielding discussion in §3.4.

---

## Table of Contents

1. [Executive Overview & Educational Disclaimer](#1-executive-overview--educational-disclaimer)
2. [First Amendment & Federal Defamation Protections](#2-first-amendment--federal-defamation-protections)
3. [Publisher, Open-Source & Platform Liability](#3-publisher-open-source--platform-liability)
4. [Computer Access & Public-Data Boundaries](#4-computer-access--public-data-boundaries)
5. [Campaign Finance, Privacy & Restricted-Data Statutes](#5-campaign-finance-privacy--restricted-data-statutes)
6. [Copyright & Public Domain](#6-copyright--public-domain)
7. [Criminal Bright Lines & Whistleblower Protections](#7-criminal-bright-lines--whistleblower-protections)
8. [Practical Defense Checklist](#8-practical-defense-checklist)
9. [Primary-Source Verification Index](#9-primary-source-verification-index)

---

## 1. Executive Overview & Educational Disclaimer

### 1.1 Scope

TaxDollarWatch is an **open-source educational publisher**. It publishes methodology, analytical scripts (under the MIT License on GitHub), and explanatory material (including \`/ai\`) about how members of the public can examine government spending using public records. It also runs a tip inbox (\`hello@taxdollarwatch.com\`). **Citizen auditors** are members of the public who review public spending records (budgets, procurement files, payment registers, purchasing-card logs, campaign-finance disclosures, nonprofit filings) and may publish what they find or refer it to oversight bodies.

This reference covers the federal legal framework that bears on both roles:

| Area | Core federal sources |
|---|---|
| Speech and defamation | First Amendment case law: *Sullivan*, *Butts*/*Walker*, *Gertz*, *Bartnicki*, *Milkovich*, *Falwell*, *Bresler*, *Letter Carriers v. Austin* |
| Platform and open-source liability | 47 U.S.C. § 230; *Roommates.com*; the MIT License; *Bernstein*; *Junger* |
| Computer access | 18 U.S.C. § 1030 (CFAA); *Van Buren*; *hiQ Labs v. LinkedIn* |
| Restricted data | 52 U.S.C. § 30111(a)(4) and 11 C.F.R. § 104.15 (FEC); 18 U.S.C. §§ 2721–2725 (DPPA); HIPAA; FERPA; 26 U.S.C. §§ 6103, 6104, 7213 |
| Copyright | 17 U.S.C. §§ 105, 107; *Georgia v. Public.Resource.Org* |
| Criminal bright lines | 18 U.S.C. §§ 2261A, 875(d), 1001 |
| Whistleblower channels | 31 U.S.C. §§ 3729–3733 (False Claims Act); 5 U.S.C. ch. 4 (Inspector General Act); GAO FraudNet |

### 1.2 Guiding principle

Federal law gives strong protection to **truthful, well-sourced, public-interest speech about government spending**, and to **openly published analytical methods and code**. That protection depends on conduct. It is strongest when the publisher:

- relies on **lawfully obtained, publicly accessible** records;
- keeps **verified public records** apart from **hypotheses**;
- describes conduct **neutrally**, without alleging crimes, fraud, or intent;
- protects **private individuals' personal information**; and
- never **conditions publication decisions on payment or favors**.

Most of the legal risk citizen auditors face comes from straying outside those conditions, not from the auditing itself.

### 1.3 Disclaimer

**Educational overview only. Not formal legal advice.** See the notice at the top of this document.

---

## 2. First Amendment & Federal Defamation Protections

Defamation is mainly a matter of **state** law. The U.S. Supreme Court has held, though, that the First Amendment sets **minimum federal standards** that state defamation law must meet. Those standards turn heavily on **who** the plaintiff is (public official, public figure, or private figure) and on **what kind** of statement is at issue (fact or opinion/hyperbole).

### 2.1 *New York Times Co. v. Sullivan*, 376 U.S. 254 (1964): public officials and "actual malice"

- **Citation:** *New York Times Co. v. Sullivan*, 376 U.S. 254 (1964). Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/376/254).
- **Holding:** The Court held that the First and Fourteenth Amendments require "a federal rule that prohibits a public official from recovering damages for a defamatory falsehood relating to his official conduct unless he proves that the statement was made with 'actual malice'—that is, with knowledge that it was false or with reckless disregard of whether it was false or not." 376 U.S. at 279–80. The Court also held that proof of actual malice must meet the "convincing clarity" standard the Constitution requires. 376 U.S. 254.
- **Application:** Elected officials and public officers who sue over statements about their official conduct must prove actual malice. This protects robust criticism of government, but it does **not** protect knowing or reckless falsehoods. Careful sourcing is still the best defense.

### 2.2 *Curtis Publishing Co. v. Butts* / *Associated Press v. Walker*, 388 U.S. 130 (1967): public figures

- **Citation:** *Curtis Publishing Co. v. Butts*, decided together with *Associated Press v. Walker*, 388 U.S. 130 (1967). Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/388/130).
- **Holding and posture:** The Court extended constitutional limits on defamation liability to **"public figures"** who are not public officials. The opinions split. Justice Harlan's plurality would have let a public figure recover on a showing of "highly unreasonable conduct constituting an extreme departure from the standards of investigation and reporting ordinarily adhered to by responsible publishers." Chief Justice Warren, concurring in the result, argued that the *New York Times* actual-malice standard should apply to public figures as well. Later decisions, including *Gertz*, describe public figures as subject to the actual-malice requirement.
- **Application:** People who are prominent in public controversies, not only officeholders, may be treated as public figures. Whether someone qualifies is fact-specific.

### 2.3 *Gertz v. Robert Welch, Inc.*, 418 U.S. 323 (1974): private figures and limited-purpose public figures

- **Citation:** *Gertz v. Robert Welch, Inc.*, 418 U.S. 323 (1974). Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/418/323).
- **Holdings:**
  1. A publisher of defamatory falsehoods about an individual who is **neither a public official nor a public figure** may not claim the *New York Times* protection just because the statements concern an issue of public interest. 418 U.S. at 339–48.
  2. **States may define their own standard of liability** for defamation of private individuals, "so long as they do not impose liability without fault." Negligence is a common state standard. 418 U.S. at 347–48.
  3. States **may not permit presumed or punitive damages** unless liability rests on knowledge of falsity or reckless disregard for the truth. A private plaintiff who proves liability under a lower standard may recover only for **actual injury**. 418 U.S. at 348–50.
  4. **Public-figure status** is usually decided by the person's participation in the particular controversy. The Court explained that, more commonly, "an individual voluntarily injects himself or is drawn into a particular public controversy and thereby becomes a public figure for a limited range of issues." 418 U.S. 323.
- **⚠️ Crucial caution for small vendors, contractors, and employees:** A private business that wins a government contract, or an ordinary government employee or purchasing-card holder, is **not** automatically a public official or public figure. Many such people are likely **private figures**. For them, a plaintiff may need to prove only **negligence** (depending on the state), and the publisher gets less constitutional breathing room. Practical consequences:
  - Apply the **strictest** verification standard to statements about private vendors, small businesses, contractors' principals, and rank-and-file employees.
  - Prefer to describe **records and transactions** ("the payment register lists 12 payments of $5,000 to Vendor X under a blank purchase-order field") rather than **people's character or motives**.
  - Do not assume the "actual malice" standard will apply.

### 2.4 *Bartnicki v. Vopper*, 532 U.S. 514 (2001): publishing lawfully obtained truthful information of public concern

- **Citation:** *Bartnicki v. Vopper*, 532 U.S. 514 (2001). Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/532/514).
- **Holding:** The Court held that "the First Amendment protects the disclosures made by respondents in this suit." A radio commentator and others had broadcast an illegally intercepted cell-phone conversation about a matter of public concern. They had reason to know it was intercepted illegally, but they **played no part in the illegal interception** and **obtained access lawfully**.
- **Strict conditions:** The Court expressly accepted three premises: (1) the publishers "played no part in the illegal interception," (2) "their access to the information was obtained lawfully," and (3) the conversations "dealt with a matter of public concern." The Court also declined to decide the broader question of whether truthful publication may ever be punished.
- **Application and limits:**
  - A publisher who **receives** material from a tipster and had **no role** in any unlawful acquisition has meaningful First Amendment protection when publishing truthful information of public concern. That protection is not absolute.
  - The protection does **not** extend to anyone who took part in, encouraged, directed, or paid for unlawful acquisition, interception, hacking, or theft.
  - *Bartnicki* concerned federal and state **wiretap-disclosure** statutes. It is not a blanket defense to other claims, such as privacy torts or trade-secret claims, and state law may differ.
  - **Operational rule for the tip inbox:** Never ask, encourage, or help anyone to obtain records unlawfully. Record how a tip arrived. Publish only what independent primary-source verification supports.

### 2.5 *Milkovich v. Lorain Journal Co.*, 497 U.S. 1 (1990): no blanket "opinion" immunity

- **Citation:** *Milkovich v. Lorain Journal Co.*, 497 U.S. 1 (1990). Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/497/1).
- **Holdings:**
  1. The First Amendment "does not require a separate 'opinion' privilege limiting the application of state defamation laws." The "opinion" passage in *Gertz* "was not intended to create a wholesale defamation exemption for 'opinion.'" The Court added: "Simply couching a statement—'Jones is a liar'—in terms of opinion—'In my opinion Jones is a liar'—does not dispel the factual implications contained in the statement."
  2. Existing doctrines already protect opinion. Where a media defendant is involved, a statement on a matter of public concern must be **provable as false** before liability can attach (*Philadelphia Newspapers, Inc. v. Hepps*, 475 U.S. 767 (1986)). Statements that **cannot reasonably be interpreted as stating actual facts** about a person, including rhetorical hyperbole, are protected.
  3. On the facts, a reasonable reader could find that the column implied a provably false assertion that the coach had committed perjury.
- **Application:**
  - Labels such as "opinion," "alleged," "reportedly," or "in our view" **do not** immunize an implied factual accusation.
  - Protection is strongest for **conclusions drawn from fully disclosed, accurate facts**, for example: "These 12 payments are each exactly $5,000 and have blank purchase-order fields. Readers and oversight bodies may wish to review the underlying invoices."
  - Protection is weakest for **insinuations of undisclosed defamatory facts**, for example: "Draw your own conclusions about who got paid off," next to a named vendor.

### 2.6 Rhetorical hyperbole and emotional-distress claims

- ***Hustler Magazine, Inc. v. Falwell*, 485 U.S. 46 (1988).** Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/485/46). The Court held that public figures and public officials cannot recover for **intentional infliction of emotional distress** based on a publication such as the parody advertisement at issue without also showing that it "contains a false statement of fact which was made with 'actual malice.'" It reasoned that an "outrageousness" standard is inherently subjective. The jury had found that the parody could not reasonably be understood as describing actual facts.
- ***Greenbelt Cooperative Publishing Ass'n v. Bresler*, 398 U.S. 6 (1970).** Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/398/6). A newspaper reported that speakers at public meetings had called a developer's negotiating position "blackmail." The Court held that the word was "no more than rhetorical hyperbole, a vigorous epithet," which no reader would have taken as a charge that the developer committed the crime of blackmail.
- ***Old Dominion Branch No. 496, National Ass'n of Letter Carriers v. Austin*, 418 U.S. 264 (1974).** Primary source: [Cornell LII](https://www.law.cornell.edu/supremecourt/text/418/264). In a labor-dispute libel case governed by federal labor law, the Court held that using words such as "traitor" in a figurative sense could not be read as representations of fact, citing *Bresler*.
- **⚠️ Application, with a caution:** Hyperbole is protected only when readers **would not reasonably understand it as stating actual facts**. In spending audits, charged words like "kickback," "pay-to-play," "slush fund," "scheme," or "laundering" can easily be read as **factual accusations of crimes**. TaxDollarWatch and citizen auditors should **avoid such loaded terms entirely** when describing identifiable people or vendors, even rhetorically.

### 2.7 Strict "Never Allege Crime / Fraud / Intent" Drafting Rules

1. **Separate verified public records from hypotheses.** Label every statement as one of: **Verified Public Record** (with a citation to the record, ID, date, and amount), **Unverified** (for example, a name-only match), or **Hypothesis / Question for Review**.
2. **Never accuse** any individual, official, vendor, or contractor of fraud, corruption, kickbacks, bribery, pay-to-play, theft, conspiracy, or criminal or improper **intent**.
3. **Quote primary records verbatim** (or reproduce them exactly), give the source link or identifier, and **let readers, auditors, and oversight agencies draw their own conclusions**.
4. **Describe anomalies in neutral, record-based language.** Use "round-dollar," "blank purchase-order field," "no matching board approval located in the posted minutes," or "same-day, same-account transactions below a threshold." Do not use "suspicious scheme" or "cover-up."
5. **State limitations explicitly:** missing records, unitemized entries, redactions, and name-only matches. Never present an inference as a fact.
6. **Do not imply undisclosed facts** through juxtaposition, rhetorical questions, or headlines. Under *Milkovich*, implication can be actionable.
7. **Offer a right of reply** (§8.A) and **correct promptly and prominently** when an error is shown.

---

## 3. Publisher, Open-Source & Platform Liability

### 3.1 Section 230 of the Communications Decency Act, 47 U.S.C. § 230

Primary source: [47 U.S.C. § 230 (Cornell LII)](https://www.law.cornell.edu/uscode/text/47/230).

| Subsection | Statutory text (verbatim excerpt) | Meaning |
|---|---|---|
| **(c)(1)** Treatment of publisher or speaker | "No provider or user of an interactive computer service shall be treated as the publisher or speaker of any information provided by another information content provider." | A platform or user is not treated as the publisher of **third-party** content. |
| **(c)(2)** Good Samaritan | No provider or user "shall be held liable on account of— (A) any action voluntarily taken in good faith to restrict access to or availability of material that the provider or user considers to be obscene, lewd, lascivious, filthy, excessively violent, harassing, or otherwise objectionable, whether or not such material is constitutionally protected; or (B) any action taken to enable or make available to information content providers or others the technical means to restrict access to material described in paragraph (1)." | Protects good-faith moderation and filtering decisions. |
| **(e)(1)** Criminal law | "Nothing in this section shall be construed to impair the enforcement of section 223 or 231 of this title, chapter 71 (relating to obscenity) or 110 (relating to sexual exploitation of children) of title 18, or any other Federal criminal statute." | No immunity from federal criminal law. |
| **(e)(2)** Intellectual property | "Nothing in this section shall be construed to limit or expand any law pertaining to intellectual property." | No immunity from copyright, trademark, and similar claims. |
| **(e)(4)** Communications privacy | "Nothing in this section shall be construed to limit the application of the Electronic Communications Privacy Act of 1986 or any of the amendments made by such Act, or any similar State law." | No immunity from ECPA / wiretap claims. |
| **(e)(5)** Sex trafficking | Carves out specified civil claims under 18 U.S.C. § 1595 and certain state criminal prosecutions (added 2018). | Further exception. |
| **(f)(3)** Information content provider | "The term 'information content provider' means any person or entity that is responsible, in whole or in part, for the creation or development of information provided through the Internet or any other interactive computer service." | Whoever creates or develops content is responsible for it. |

**Material contribution: *Fair Housing Council of San Fernando Valley v. Roommates.com, LLC*, 521 F.3d 1157 (9th Cir. 2008) (en banc).** Primary source: [Ninth Circuit opinion (PDF)](https://cdn.ca9.uscourts.gov/datastore/opinions/2008/04/02/0456916.pdf). Sitting en banc, the Ninth Circuit held that a website operator "can be both a service provider and a content provider." It is only a service provider "with respect to" content "created entirely by third parties," but it is also a content provider "as to content that it creates itself, or is 'responsible, in whole or in part' for creating or developing." The court interpreted "development" as "materially contributing to its alleged unlawfulness." It denied immunity for questionnaire content the site required and designed, while leaving immunity in place for users' free-form "additional comments."

**⚠️ Crucial distinction for TaxDollarWatch:**

- Section 230 protects a service provider or user only as to information **provided by another** information content provider.
- If TaxDollarWatch receives a tip at \`hello@taxdollarwatch.com\` and then **writes, edits, summarizes, selects, frames, or republishes** it as an article, post, dataset note, or analysis, TaxDollarWatch is **responsible, in whole or in part, for the creation or development** of that authored text. For that text it acts as an **information content provider**, and **Section 230 does not shield it**.
- Therefore every tip is **a lead, not a finding**. Before anything derived from a tip is published, TaxDollarWatch must **independently verify** it against primary public records, **anonymize or minimize** personal details, apply the §2.7 drafting rules, and keep the verification trail.
- Section 230 also gives no protection against federal criminal law, intellectual-property claims, or ECPA claims (§ 230(e)).

### 3.2 MIT License: "AS IS" warranty disclaimer and limitation of liability

Primary source: [Open Source Initiative, The MIT License](https://opensource.org/license/mit). The operative text reads:

> "THE SOFTWARE IS PROVIDED 'AS IS', WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE."

**What it generally covers:**
- It is a **copyright license** that lets others use, copy, modify, publish, distribute, sublicense, and sell the software, on condition that the copyright and permission notice are kept.
- The disclaimer disclaims **warranties** about the software: merchantability, fitness for a particular purpose, and noninfringement.
- The limitation clause aims to limit the authors' and copyright holders' liability for claims "arising from, out of or in connection with the software or the use or other dealings in the software." It mainly addresses claims by **licensees and users** about the software's performance or results, such as contract, warranty, or license-based claims.

**What it does not shield against:**
- **Third-party tort claims**, including **defamation**, invasion of privacy, or false-light claims brought by people **written about** in published reports or outputs. A software license does not bind third parties who never accepted it, and it does not authorize defamatory publication.
- **Unlawful conduct by a user**, such as scraping behind logins, bypassing access controls, or CFAA violations. The license neither authorizes nor excuses unlawful use, and it does not immunize the author from liability for the author's own unlawful conduct.
- **Copyright infringement** claims by third parties over content the software processes or outputs.

**Best practice:** Keep the MIT \`LICENSE\` file in the repository. Add a separate, plain-language **editorial and data disclaimer** on the website, in the README, and in \`/ai\`. Say that outputs are analytical aids, that users must verify against primary records, and that nothing published is legal advice. Do not rely on the license alone.

### 3.3 Code as protected speech: *Bernstein* and *Junger*

**_Bernstein v. U.S. Department of Justice_ (procedural history):**

| Stage | Citation | Outcome |
|---|---|---|
| District court, motion to dismiss | *Bernstein v. U.S. Dep't of State*, 922 F. Supp. 1426 (N.D. Cal. 1996) ("*Bernstein I*") | Denied dismissal. Held that the source code at issue was speech protected by the First Amendment. |
| District court, summary judgment | *Bernstein v. U.S. Dep't of State*, 945 F. Supp. 1279 (N.D. Cal. 1996) ("*Bernstein II*") | Held the challenged export-licensing regulations facially invalid as a prior restraint on speech. |
| District court, after regulations moved to the Commerce Department | 974 F. Supp. 1288 (N.D. Cal. 1997) | Held the revised regulations unconstitutional and enjoined enforcement. |
| Ninth Circuit panel | *Bernstein v. U.S. Dep't of Justice*, 176 F.3d 1132 (9th Cir. 1999) | Affirmed. Held that the prepublication licensing regime "constitutes an impermissible prior restraint on speech." Opinion text: [EFF archive of the May 6, 1999 panel opinion](https://www.eff.org/files/filenode/bernstein/19990506_circuit_decision.html). |
| Ninth Circuit en banc order | *Bernstein v. U.S. Dep't of Justice*, 192 F.3d 1308 (9th Cir. 1999) (Sept. 30, 1999) | "Ordered that this case be reheard by the en banc court ... The three-judge panel opinion, Bernstein v. U.S. Dept. of Justice, 176 F.3d 1132 (9th Cir. 1999), is withdrawn." Text: [archived Justia copy](https://web.archive.org/web/20150924032527/http://law.justia.com/cases/federal/appellate-courts/F3/192/1308/594128/). |
| Later proceedings | — | The regulations were later relaxed. The case returned to the district court and was eventually dismissed on ripeness grounds, and no en banc merits decision issued. See [case-status summary](https://cr.yp.to/export/status.html). |

**Accuracy note:** Because the Ninth Circuit **withdrew** the 1999 panel opinion, that opinion is **not binding precedent**. *Bernstein* is best cited for its persuasive district-court reasoning and its influence, not as controlling circuit authority.

**_Junger v. Daley_, 209 F.3d 481 (6th Cir. 2000).** Primary source: [archived Justia copy of the opinion](https://web.archive.org/web/20261214180300/https://law.justia.com/cases/federal/appellate-courts/F3/209/481/474128/). The Sixth Circuit held: "Because computer source code is an expressive means for the exchange of information and ideas about computer programming, we hold that it is protected by the First Amendment." It reversed and remanded for reconsideration under amended regulations. It also noted that the **functional capabilities** of source code should be considered when analyzing the government's interest under intermediate scrutiny.

**Why this matters for TaxDollarWatch:** Published **educational methodology, analytical scripts, queries, and open-source code** that explain how to examine public spending are expressive. They carry meaningful First Amendment protection as speech about methods and ideas. Two limits apply:
- Protection for the **expression** does not excuse **unlawful use** of code, such as unauthorized access.
- Protection for code does not shield **defamatory factual assertions** contained in outputs or reports.

### 3.4 Entity & Structural Shielding (General Educational Overview — Not Legal Advice)

> **Not legal advice.** Entity choice, liability exposure, tax treatment, and insurance needs depend on state law and individual facts. **Consult a licensed attorney, and where relevant a tax professional or insurance broker, in the relevant state** before forming an entity or buying coverage.

| Consideration | Individual / sole proprietor | LLC | Nonprofit (501(c)(3) or 501(c)(4)) |
|---|---|---|---|
| Personal-asset exposure | Generally unlimited personal liability for the operator's own acts, including publishing torts. | An LLC can limit members' personal liability for **the entity's** obligations, subject to exceptions. Individuals generally remain liable for **their own** tortious acts. | Similar entity-level separation. Directors and officers may have added duties and protections under state nonprofit law. |
| Formalities | Few | Must keep entity separateness: separate bank accounts and books, contracts in the entity's name, adequate capitalization. **Commingling** personal and entity funds is a common factor courts consider in "veil-piercing" or alter-ego claims. | Adds IRS exemption application, governance, and reporting duties, including public Form 990 disclosure (§5.5). A 501(c)(3) faces limits on political campaign activity. |
| Anonymity / privacy | Personal name may appear in domain registrations, court filings, and correspondence unless privacy services are used. | A **registered agent** receives service of process and official notices, which can keep a personal home address off public filings. State rules on disclosing members or managers vary. | Registered agent plus public IRS filings. Governance documents are often public. |
| Credibility / funding | Simple | Flexible | May help with grants and donations. Brings compliance overhead. |

**Operational separation practices (general):**
- Use **separate accounts** for the domain registrar, DNS/CDN (for example, Cloudflare), code hosting (GitHub), email, and analytics, each dedicated to the publishing project and protected with strong authentication and multi-factor authentication.
- Keep **separate financial books** and payment methods for the project. Do not commingle them with unrelated personal or business finances.
- Use role-based project email addresses (such as \`hello@\`) rather than personal addresses.
- Put a **registered agent** in place if an entity is formed, and keep formation records current.

**Media perils / publisher liability insurance:**
- **Media liability (publishers' errors & omissions)** policies commonly cover defense costs and liability for claims such as defamation, invasion of privacy, and, depending on the policy, copyright or trademark claims arising from published content. Terms, exclusions, and retentions vary widely.
- Defense costs alone can threaten small publishers. The Institute for Nonprofit News recommends that independent news organizations carry media liability and directors' and officers' insurance ([INN case study](https://inn.org/resource/why-media-liability-insurance-is-key-to-making-sure-your-newsroom-continues-to-exist/)).
- Insurance complements, and never replaces, careful verification and drafting.

---

## 4. Computer Access & Public-Data Boundaries

### 4.1 Computer Fraud and Abuse Act, 18 U.S.C. § 1030

Primary source: [18 U.S.C. § 1030 (Cornell LII)](https://www.law.cornell.edu/uscode/text/18/1030).

- **§ 1030(a)(2)(C):** Whoever "intentionally accesses a computer without authorization or exceeds authorized access, and thereby obtains— ... (C) information from any protected computer" commits an offense. A "protected computer" includes one "used in or affecting interstate or foreign commerce or communication" (§ 1030(e)(2)(B)), which covers essentially all internet-connected servers.
- **§ 1030(e)(6):** "The term 'exceeds authorized access' means to access a computer with authorization and to use such access to obtain or alter information in the computer that the accesser is not entitled so to obtain or alter."
- **Civil remedy:** § 1030(g) lets any person who suffers damage or loss from a violation bring a civil action.

### 4.2 *Van Buren v. United States*, 593 U.S. 374 (2021)

- **Citation:** *Van Buren v. United States*, 593 U.S. 374 (2021), decided June 3, 2021. Primary sources: [Supreme Court preliminary print, 593 U.S. Part 2, p. 374 (PDF)](https://www.supremecourt.gov/opinions/20pdf/593us2r42_n7ip.pdf); [Cornell LII](https://www.law.cornell.edu/supremecourt/text/19-783).
- **Holding:** "An individual 'exceeds authorized access' when he accesses a computer with authorization but then obtains information located in particular areas of the computer—such as files, folders, or databases—that are off-limits to him." The Court described this as a **"gates-up-or-down" inquiry**: "one either can or cannot access a computer system, and one either can or cannot access certain areas within the system."
- **Application:** Using credentials or access one legitimately has for an **improper purpose**, or in violation of an **acceptable-use policy**, does not by itself "exceed authorized access" under the CFAA. *Van Buren* does **not** authorize accessing systems or areas one is not entitled to access. It also does not rule out **other** liability, such as breach of contract, state computer-crime laws, or employment consequences.

### 4.3 *hiQ Labs, Inc. v. LinkedIn Corp.*: public websites, and the contract caveat

| Date | Proceeding | Citation / source | Posture and outcome |
|---|---|---|---|
| Sept. 2019 | Ninth Circuit (first appeal) | *hiQ Labs, Inc. v. LinkedIn Corp.*, 938 F.3d 985 (9th Cir. 2019) ("*hiQ I*") | Affirmed the preliminary injunction barring LinkedIn from blocking hiQ's access to public profiles. |
| June 14, 2021 | U.S. Supreme Court | *LinkedIn Corp. v. hiQ Labs, Inc.*, 141 S. Ct. 2752 (2021) | Granted certiorari, vacated, and remanded for reconsideration in light of *Van Buren*. |
| Apr. 18, 2022 | Ninth Circuit (on remand) | *hiQ Labs, Inc. v. LinkedIn Corp.*, 31 F.4th 1180 (9th Cir. 2022) ("*hiQ II*"). Primary source: [Ninth Circuit opinion (PDF)](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf) | Again affirmed the preliminary injunction. Held that hiQ "raised a serious question as to whether the CFAA 'without authorization' concept is inapplicable where, as here, prior authorization is not generally required but a particular person—or bot—is refused access," and that *Van Buren*'s reasoning reinforced that interpretation. This was a **preliminary-injunction "serious questions"** ruling, **not** a final merits judgment. |
| Aug. 1, 2022 | N.D. Cal. | Order granting LinkedIn's motion to dissolve the preliminary injunction, No. 3:17-cv-03301-EMC, Dkt. 329 ([PDF](https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.329.0.pdf)) | Dissolved the injunction. |
| Nov. 4, 2022 (dated Oct. 27, 2022) | N.D. Cal. | Order on summary judgment, Dkt. 404 ([PDF](https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.404.0.pdf)) | **⚠️ Caveat:** Granted LinkedIn partial summary judgment on **breach of contract**. The court found hiQ breached LinkedIn's User Agreement "both through its own scraping of LinkedIn's site and using scraped data, and through turkers' creation of false identities." The User Agreement "expressly prohibits scraping," and hiQ had accepted it. |
| Dec. 8, 2022 | N.D. Cal. | Consent Judgment and Permanent Injunction, Dkt. 406 ([PDF](https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.406.0.pdf)) | Entered judgment of **$500,000** against hiQ. Permanently enjoined hiQ from accessing or using LinkedIn in violation of its User Agreement, including automated access "whether logged in to a LinkedIn account or not, without express written permission," and creating or using fake-identity accounts. |

**Takeaway:** Scraping **publicly accessible** pages with no login gate **likely** falls outside the CFAA's "without authorization" prong, at least under the Ninth Circuit's preliminary reasoning. Even so, **breach-of-contract** liability (for violating terms of service one has agreed to), state laws, and other civil claims can still apply. Bypassing technical barriers, creating fake accounts, or continuing after individualized notice raises the risk sharply. The *hiQ* rulings are Ninth Circuit and district-court decisions; other circuits may differ.

**Bright line for TaxDollarWatch and citizen auditors:**
- Use **strictly public, unauthenticated** portals and download pages only.
- **Never** bypass logins, paywalls, CAPTCHAs, IP or rate-limit blocks, robots-based technical barriers, or other authentication or access gates.
- **Never** create fake or borrowed accounts, use someone else's credentials, or misrepresent identity to obtain access.
- Respect posted terms of use and reasonable rate limits. Prefer official bulk downloads and APIs.
- If access is blocked or requires registration that imposes restrictive terms, **stop** and use lawful alternatives, such as a public-records request made through official channels by the auditor personally.

---

## 5. Campaign Finance, Privacy & Restricted-Data Statutes

### 5.1 FEC "sale or use" restriction: 52 U.S.C. § 30111(a)(4) and 11 C.F.R. § 104.15

- **Statute:** [52 U.S.C. § 30111(a)(4) (Cornell LII)](https://www.law.cornell.edu/uscode/text/52/30111). The FEC must make reports available for public inspection and copying, "except that any information copied from such reports or statements may not be sold or used by any person for the purpose of soliciting contributions or for commercial purposes, other than using the name and address of any political committee to solicit contributions from such committee."
- **Regulation:** [11 C.F.R. § 104.15 (Cornell LII)](https://www.law.cornell.edu/cfr/text/11/104.15).
  - (a) Information copied from filed reports "shall not be sold or used by any person for the purpose of soliciting contributions or for any commercial purpose," except that a political committee's name and address may be used to solicit contributions from that committee.
  - (b) "Soliciting contributions" includes soliciting any type of contribution or donation, "such as political or charitable contributions."
  - (c) Use "in newspapers, magazines, books or other similar communications is permissible as long as the principal purpose of such communications is not to communicate any contributor information listed on such reports for the purpose of soliciting contributions or for other commercial purposes."
- **FEC guidance:**
  - [FEC Record, "Sale or use of contributor information" (Nov. 2, 2018)](https://www.fec.gov/updates/sale-or-use-contributor-information/): The restriction "does not apply to the use of individual contributor information in newspapers, magazines, books or similar communications," as long as the principal purpose is not solicitation or commercial activity. **AO 1986-25** allowed use for "bona fide academic research projects" that do not involve sale or use for commercial purposes or solicitation.
  - [FEC Record, "Using information obtained from FEC reports" (Dec. 1, 2009)](https://www.fec.gov/updates/using-information-obtained-from-fec-reports/): "Media outlets, such as newspapers and news and opinion websites, may republish individual contributor information." By contrast, **AO 2003-24** found that a 501(c)(3) organization could not use contributor information to send educational and advocacy material that might lead to a later solicitation.
- **Application:** Bona fide, non-commercial journalism, scholarship, and public-interest auditing that analyzes and reports contributor information is generally permitted. **Selling** contributor lists, using them for **mailing, email, or donor solicitation** (including donation appeals for the publisher itself), or building **commercial products** that expose individual contributor contact details is prohibited.
- **"Salting":** Under § 30111(a)(4), "A political committee may submit 10 pseudonyms on each report filed in order to protect against the illegal use of names and addresses of contributors, provided such committee attaches a list of such pseudonyms to the appropriate report. The Secretary or the Commission shall exclude these lists from the public record." Fictitious entries can therefore appear in public data. Treat any single contributor record with care, and never contact contributors using FEC-listed details.

### 5.2 Driver's Privacy Protection Act (DPPA), 18 U.S.C. §§ 2721–2725

- [18 U.S.C. § 2721](https://www.law.cornell.edu/uscode/text/18/2721): A state DMV and its officers, employees, or contractors "shall not knowingly disclose or otherwise make available" personal information from motor vehicle records except as subsection (b) permits. Subsection (b) lists permissible uses, such as government functions, litigation, and certain business verification.
- [18 U.S.C. § 2722](https://www.law.cornell.edu/uscode/text/18/2722): "It shall be unlawful for any person knowingly to obtain or disclose personal information, from a motor vehicle record, for any use not permitted under section 2721(b)," or to make a false representation to obtain such information.
- [18 U.S.C. § 2724](https://www.law.cornell.edu/uscode/text/18/2724): Creates a private right of action. Remedies include "actual damages, but not less than liquidated damages in the amount of $2,500," punitive damages for willful or reckless disregard, and attorney's fees.
- [18 U.S.C. § 2725(3)](https://www.law.cornell.edu/uscode/text/18/2725): "Personal information" includes a photograph, Social Security number, driver identification number, name, address, telephone number, and medical or disability information.
- **Rule:** Do not seek, obtain, or publish DMV-derived personal information to identify or locate individuals.

### 5.3 HIPAA Privacy Rule: 42 U.S.C. § 1320d-6; 45 C.F.R. Parts 160 & 164

- **Scope:** The Privacy Rule regulates **"covered entities"**, defined in [45 C.F.R. § 160.103](https://www.law.cornell.edu/cfr/text/45/160.103) as health plans, health care clearinghouses, and health care providers who transmit health information electronically in covered transactions, along with their **business associates**. An independent citizen journalist is generally **not** a covered entity.
- **Criminal provision:** [42 U.S.C. § 1320d-6](https://www.law.cornell.edu/uscode/text/42/1320d-6) punishes a person who "knowingly and in violation of this part" obtains or discloses individually identifiable health information. It states that "a person (including an employee or other individual) shall be considered to have obtained or disclosed individually identifiable health information in violation of this part if the information is maintained by a covered entity ... and the individual obtained or disclosed such information without authorization." Penalties range up to $50,000 and 1 year, rising to $250,000 and 10 years if done for commercial advantage, personal gain, or malicious harm.
- **State law:** Publishing private medical information also creates serious risk under state privacy torts and statutes.
- **Bright line:** **Do not seek, request, retain, or publish** individually identifiable health or medical information, even if it appears in records that were released.

### 5.4 FERPA: 20 U.S.C. § 1232g; 34 C.F.R. Part 99

- [20 U.S.C. § 1232g(b)(1)](https://www.law.cornell.edu/uscode/text/20/1232g): Provides that no funds shall be made available to any educational agency or institution that has a policy or practice of releasing education records, or personally identifiable information in them, without consent, subject to exceptions.
- [34 C.F.R. § 99.1](https://www.law.cornell.edu/cfr/text/34/99.1): Part 99 applies to educational agencies or institutions "to which funds have been made available under any program administered by the Secretary." [34 C.F.R. § 99.3](https://www.law.cornell.edu/cfr/text/34/99.3) defines education records as records directly related to a student and maintained by an educational agency or institution.
- **Scope:** FERPA operates as a **funding condition on schools**. It does not directly regulate outside citizens. Student education records are nevertheless confidential, and other laws, including state student-privacy laws, may apply.
- **Bright line:** **Never seek or publish** student education records or personally identifiable student information. This includes minors' records in spending audits involving schools.

### 5.5 IRS tax return confidentiality: 26 U.S.C. §§ 6103, 7213, contrasted with § 6104

- [26 U.S.C. § 6103(a)](https://www.law.cornell.edu/uscode/text/26/6103): "Returns and return information shall be confidential," except as the title authorizes. "Return information" is defined broadly in § 6103(b)(2).
- [26 U.S.C. § 7213(a)(3)](https://www.law.cornell.edu/uscode/text/26/7213): "It shall be unlawful for any person to whom any return or return information (as defined in section 6103(b)) is disclosed in a manner unauthorized by this title thereafter willfully to print or publish in any manner not provided by law any such return or return information." A violation is a felony punishable by a fine of up to $5,000, up to 5 years' imprisonment, or both. Section 7213(a)(4) separately makes it a felony to solicit return information in exchange for an item of material value.
- **Contrast: public nonprofit filings.** [26 U.S.C. § 6104(b)](https://www.law.cornell.edu/uscode/text/26/6104) requires that the information furnished by exempt organizations under sections 6033, 6034, and 6058 "shall be made available to the public." That covers annual returns such as **Form 990**. The same subsection bars disclosure of the names or addresses of contributors to most exempt organizations other than private foundations and § 527 political organizations.
- **Bright line:** Never seek, buy, solicit, or publish confidential tax returns or return information. **Publicly available** exempt-organization returns (for example, Form 990 via IRS Tax Exempt Organization Search) may be used, but not contributor names and addresses that are withheld from public inspection.

---

## 6. Copyright & Public Domain

### 6.1 17 U.S.C. § 105: U.S. Government works

- [17 U.S.C. § 105(a)](https://www.law.cornell.edu/uscode/text/17/105): "Copyright protection under this title is not available for any work of the United States Government, but the United States Government is not precluded from receiving and holding copyrights transferred to it by assignment, bequest, or otherwise."
- [17 U.S.C. § 101](https://www.law.cornell.edu/uscode/text/17/101): "A 'work of the United States Government' is a work prepared by an officer or employee of the United States Government as part of that person's official duties."
- **Application:** Federal statutes, regulations, court opinions, GAO and Inspector General reports written by federal employees, and FEC guidance are generally public domain in the United States. Works prepared by **federal contractors or grantees**, or assigned to the government, may still be copyrighted. Works that incorporate third-party material may contain protected content.

### 6.2 *Georgia v. Public.Resource.Org, Inc.*, 590 U.S. 255 (2020): government edicts doctrine

- **Citation:** *Georgia v. Public.Resource.Org, Inc.*, 590 U.S. 255 (2020), decided April 27, 2020. Primary sources: [Supreme Court preliminary print, 590 U.S. Part 1, p. 255 (PDF)](https://www.supremecourt.gov/opinions/preliminaryprint/590US1PP_web.pdf); [Cornell LII](https://www.law.cornell.edu/supremecourt/text/18-1150).
- **Holding:** "The OCGA annotations are ineligible for copyright protection." The Court explained: "Under the government edicts doctrine, officials empowered to speak with the force of law cannot be the authors of the works they create in the course of their official duties." It added that legislators, "like judges," cannot be "authors," and that the doctrine covers "whatever work legislators perform in their capacity as legislators," including explanatory materials. The Court described the animating principle as "that no one can own the law."
- **Boundary:** The doctrine turns on the **identity of the author** (lawmakers acting as lawmakers). It does **not** automatically put every state or local government work in the public domain. Administrative reports, maps, photographs, software, and similar works created by non-lawmaking employees or agencies may be treated differently under state law. Nor does it affect **third-party submissions** such as vendor proposals. Check the status of each document.

### 6.3 FOIA- and public-records-obtained third-party materials and fair use (17 U.S.C. § 107)

Obtaining a document through FOIA or a state public-records law gives **access**. It does **not** transfer or extinguish copyright. A vendor's proposal, a consultant's report, architectural plans, or engineering drawings prepared by a private party generally remain the **copyright of their author**, even when a government agency holds and releases copies.

[17 U.S.C. § 107 (Cornell LII)](https://www.law.cornell.edu/uscode/text/17/107) provides that fair use "for purposes such as criticism, comment, news reporting, teaching (including multiple copies for classroom use), scholarship, or research, is not an infringement of copyright." It lists four factors:

| Factor | Statutory text | Practical guidance for auditors |
|---|---|---|
| (1) Purpose and character | "the purpose and character of the use, including whether such use is of a commercial nature or is for nonprofit educational purposes" | Non-commercial, educational criticism, commentary, and news reporting weigh in favor of fair use. Transformative analysis weighs in favor. |
| (2) Nature of the copyrighted work | "the nature of the copyrighted work" | Factual, published works generally receive thinner protection than creative or unpublished ones, but facts can be reported regardless. |
| (3) Amount and substantiality | "the amount and substantiality of the portion used in relation to the copyrighted work as a whole" | **Quote or excerpt only what is necessary** to support the point. Do not republish entire proposals, plan sets, or drawing sheets. |
| (4) Market effect | "the effect of the use upon the potential market for or value of the copyrighted work" | Avoid uses that substitute for the original work. |

Fair use is decided case by case. Linking to the official repository where the agency posted the document is often safer than re-hosting it.

---

## 7. Criminal Bright Lines & Whistleblower Protections

### 7.1 18 U.S.C. § 2261A: stalking, cyberstalking, and harassment

Primary source: [18 U.S.C. § 2261A (Cornell LII)](https://www.law.cornell.edu/uscode/text/18/2261A). The statute punishes whoever, "with the intent to kill, injure, harass, intimidate, or place under surveillance with intent to kill, injure, harass, or intimidate another person":

- **(1)** travels in interstate or foreign commerce (or is present in special jurisdiction) and engages in conduct that (A) places a person in reasonable fear of death or serious bodily injury to that person, an immediate family member, a spouse or intimate partner, or a pet or service animal, or (B) "causes, attempts to cause, or would be reasonably expected to cause substantial emotional distress" to such a person; or
- **(2)** "uses the mail, any interactive computer service or electronic communication service or electronic communication system of interstate commerce, or any other facility of interstate or foreign commerce to engage in a course of conduct" with the same results.

**Why this matters:** Publishing someone's **home address, family members' information, children's schools, daily routines, or personal contact details**, or running **targeted online harassment or surveillance campaigns**, can cross into felony exposure under § 2261A and parallel state stalking and harassment laws. It also serves no legitimate auditing purpose. **Audit records and institutions, not private lives.**

### 7.2 18 U.S.C. § 875(d): interstate extortion and blackmail

Primary source: [18 U.S.C. § 875(d) (Cornell LII)](https://www.law.cornell.edu/uscode/text/18/875). "Whoever, with intent to extort from any person, firm, association, or corporation, any money or other thing of value, transmits in interstate or foreign commerce any communication containing any threat to injure the property or reputation of the addressee or of another or the reputation of a deceased person or any threat to accuse the addressee or any other person of a crime, shall be fined under this title or imprisoned not more than two years, or both."

**Ironclad rule:** **Never** condition publication, non-publication, delay, editing, or removal of content on **payment, donations, advertising, favors, employment, settlement, or any concession**. Right-of-reply outreach must be **purely factual and unconditional**. It should share the specific records and statements at issue, invite comment by a reasonable deadline, and contain no suggestion that the outcome depends on anything the recipient gives or does.

### 7.3 18 U.S.C. § 1001: false statements

Primary source: [18 U.S.C. § 1001(a) (Cornell LII)](https://www.law.cornell.edu/uscode/text/18/1001). "[W]hoever, in any matter within the jurisdiction of the executive, legislative, or judicial branch of the Government of the United States, knowingly and willfully— (1) falsifies, conceals, or covers up by any trick, scheme, or device a material fact; (2) makes any materially false, fictitious, or fraudulent statement or representation; or (3) makes or uses any false writing or document knowing the same to contain any materially false, fictitious, or fraudulent statement or entry" faces a fine, up to 5 years' imprisonment, or both.

**Application:** Tips, complaints, and referrals to federal Offices of Inspector General, GAO FraudNet, the Department of Justice, or the FBI are matters within federal jurisdiction. In every such submission:
- state **only verified primary facts**, with record identifiers;
- label **gaps, limitations, and unverified items** clearly;
- never exaggerate, embellish, or present speculation or inference as fact; and
- never fabricate or alter documents.

### 7.4 Federal whistleblower channels and protections

#### 7.4.1 False Claims Act, 31 U.S.C. §§ 3729–3733

- **Liability, [31 U.S.C. § 3729(a)(1)](https://www.law.cornell.edu/uscode/text/31/3729):** Covers, among other things, any person who "knowingly presents, or causes to be presented, a false or fraudulent claim for payment or approval" to the United States, or knowingly makes or uses a false record or statement material to such a claim. Civil penalties plus treble damages apply.
- **Qui tam actions, [31 U.S.C. § 3730(b)](https://www.law.cornell.edu/uscode/text/31/3730):** "A person may bring a civil action for a violation of section 3729 for the person and for the United States Government." The complaint "shall be filed in camera, shall remain under seal for at least 60 days," and is served on the Government with a written disclosure of material evidence. The Government may intervene or decline.
- **Relator share, § 3730(d):** If the Government proceeds, the relator generally receives **15–25%** of the proceeds. If the case is based primarily on certain public disclosures, the award is capped at **10%**. If the Government does not proceed, the relator generally receives **25–30%**.
- **⚠️ Public disclosure bar, § 3730(e)(4)(A):** "The court shall dismiss an action or claim under this section, unless opposed by the Government, if substantially the same allegations or transactions as alleged in the action or claim were publicly disclosed— (i) in a Federal criminal, civil, or administrative hearing in which the Government or its agent is a party; (ii) in a congressional, Government Accountability Office, or other Federal report, hearing, audit, or investigation; or (iii) from the news media, unless the action is brought by the Attorney General or the person bringing the action is an original source of the information."
- **Original source, § 3730(e)(4)(B):** An individual who, before the public disclosure, "has voluntarily disclosed to the Government the information," or who has "knowledge that is independent of and materially adds to the publicly disclosed allegations or transactions, and who has voluntarily provided the information to the Government before filing an action."
- **Anti-retaliation, § 3730(h):** Protects any "employee, contractor, or agent" who is discharged, demoted, threatened, harassed, or otherwise discriminated against for lawful acts in furtherance of an FCA action or other efforts to stop violations. Relief includes reinstatement and double back pay. The limitations period is 3 years.
- **Practical implication for TaxDollarWatch and citizen auditors:** **Publicly posting findings** online, or in news media, about possible false claims involving **federal funds** can trigger the public-disclosure bar for a later qui tam suit, unless the relator qualifies as an original source. Anyone who is considering a qui tam action should **consult an experienced FCA attorney before publishing**, and should consider disclosing to the Government first. Qui tam complaints must be filed under seal, so publishing details of a sealed case can also be harmful. TaxDollarWatch does not provide legal advice on whether to file.

#### 7.4.2 Inspector General Act, 5 U.S.C. ch. 4 (§§ 401–424)

- The Inspector General Act of 1978, formerly codified at **5 U.S.C. Appendix**, was recodified into positive law as **5 U.S.C. chapter 4, §§ 401–424**, by **Pub. L. 117-286, § 3(b), Dec. 27, 2022**. See the [chapter 4 table of sections (Cornell LII)](https://www.law.cornell.edu/uscode/text/5/part-I/chapter-4) and [5 U.S.C. § 402](https://www.law.cornell.edu/uscode/text/5/402), whose revision notes trace § 402 to "5 U.S.C. App. (IGA § 2)."
- **Purpose, § 402(b):** To create independent and objective units to audit and investigate agency programs, and "to prevent and detect fraud and abuse."
- **Complaints and confidentiality, [5 U.S.C. § 407](https://www.law.cornell.edu/uscode/text/5/407)** (formerly IGA § 7):
  - (a) The Inspector General may receive and investigate complaints "from an employee of the establishment."
  - (b) "The Inspector General shall not, after receipt of a complaint or information from an employee, disclose the identity of the employee without the consent of the employee, unless the Inspector General determines the disclosure is unavoidable during the course of the investigation."
  - (c) Prohibits reprisal against employees for complaints to an Inspector General.
  - *Note:* By its terms, § 407 addresses complaints **from employees**. Members of the public can still submit information to OIG hotlines, but the statutory employee-confidentiality provision should not be assumed to apply to them in the same way.
- **OIG websites and hotlines:** [5 U.S.C. § 420](https://www.law.cornell.edu/uscode/text/5/420) requires agency homepages to link to their OIG websites. [Oversight.gov](https://www.oversight.gov/hotline), maintained by the Council of the Inspectors General on Integrity and Efficiency, offers a hotline that routes reports of fraud, waste, abuse, mismanagement, or retaliation to the appropriate Office of Inspector General.

#### 7.4.3 GAO FraudNet

Primary source: [GAO, Report Fraud, Waste, and Abuse (FraudNet)](https://www.gao.gov/about/what-gao-does/fraud).

- **Scope:** "If you suspect fraud, waste, abuse, or mismanagement of federal funds, FraudNet can help report your allegations to the right people." After review, FraudNet refers allegations "to federal, state, or local agencies or departments, as appropriate."
- **Reporting options:** Online form (preferred), phone 1-800-424-5454, or email \`fraud@gao.gov\`.
- **Filing preferences:** Standard, Confidential ("We will keep your name confidential"), or **Anonymous** ("You can remain anonymous and not provide your contact information").
- **Reminder:** § 1001 applies to submissions. Report verified facts only (§7.3).

---

## 8. Practical Defense Checklist

### 8.A What TaxDollarWatch Must Enforce

Applies to \`taxdollarwatch.com\`, \`/ai\`, the MIT-licensed GitHub repository, and the \`hello@taxdollarwatch.com\` tip inbox.

**Editorial verification gate**
- [ ] Treat every tip as an **unverified lead**. Independently confirm it against **primary public records** before any publication or derivative output.
- [ ] Keep a verification trail for each published item: source URL or record ID, retrieval date, and the exact figures.
- [ ] Separate **Verified Public Record**, **Unverified**, and **Hypothesis** in every output (§2.7).
- [ ] Apply heightened care to statements about **private vendors, small businesses, and rank-and-file employees**, who may be private figures under *Gertz* (§2.3).
- [ ] Correct confirmed errors promptly and prominently, and log corrections.

**Section 230 boundary**
- [ ] Never republish tip content verbatim as TaxDollarWatch's own reporting without verification and independent authorship review. Once edited or adopted, the text is TaxDollarWatch's own content, and § 230 does not apply (§3.1).
- [ ] Do not host unmoderated public comment areas containing third-party accusations. If user submissions are displayed at all, moderate them and keep them clearly attributed.
- [ ] Never solicit or encourage unlawful acquisition of records. Record how tips were received (*Bartnicki* conditions, §2.4).

**Anonymization and privacy**
- [ ] Remove or minimize personal information that is not essential to the public-spending question: home addresses, personal phone numbers, personal emails, family details, signatures, account or card numbers, and any health, student, DMV, or tax-return information (§§5.2–5.5, §7.1).
- [ ] Protect tipster confidentiality. Do not publish tipster identities or metadata without consent.

**Right-of-reply protocol**
- [ ] Where identifiable people or vendors are discussed, consider offering a factual, **unconditional** opportunity to comment, with a reasonable deadline.
- [ ] Never tie publication, timing, or removal to payment, favors, or concessions (§7.2).

**Drafting**
- [ ] Use neutral, record-based language. Never allege crimes, fraud, corruption, kickbacks, pay-to-play, or intent. Avoid loaded terms even as rhetoric (§2.6–2.7).

**Copyright and fair-use hygiene**
- [ ] Link to official sources where possible. Quote or excerpt third-party copyrighted materials only as needed for commentary, and attribute them (§6.3).
- [ ] Do not assume public-records release puts third-party works in the public domain. Check whether state or local works fall outside the government edicts doctrine (§6.2).

**License and disclaimer placement**
- [ ] Keep the MIT \`LICENSE\` in the repository root, with the copyright and permission notice intact.
- [ ] Display an **"Educational purposes only — not legal advice"** disclaimer on the website, \`/ai\`, and the repository README. State that users are responsible for verifying outputs and for lawful use.
- [ ] State that the software license does not authorize unlawful access or shield published statements from third-party claims (§3.2).

**Structural separation**
- [ ] Use dedicated project accounts for the domain, DNS/CDN, GitHub, and email, with multi-factor authentication.
- [ ] Consider a registered agent, entity formation, and media liability insurance **after consulting a licensed attorney** in the relevant state (§3.4).

**Tips involving federal funds**
- [ ] If a tip could support a False Claims Act action, flag the **public disclosure bar** issue and recommend that the person consult an FCA attorney before publication (§7.4.1).

### 8.B What Every Citizen Auditor Must Enforce

- [ ] **Primary-record verification:** Rely on official records. Cite record IDs, dates, amounts, and URLs. Keep copies with retrieval dates.
- [ ] **Confirmed vs. Unverified separation:** Call a match "Confirmed" only when independent identifiers agree (for example, address, employer, or full name with middle name or initial). Label name-only matches **Unverified**.
- [ ] **Public-portal-only access:** Use public, unauthenticated sources. Never bypass logins, paywalls, CAPTCHAs, or blocks, and never use fake accounts (§4.3).
- [ ] **Neutral, non-accusatory phrasing:** Describe records and anomalies. Do not allege crimes, fraud, or intent (§2.7).
- [ ] **Privacy and redaction hygiene:** Do not publish home addresses, family information, or sensitive personal data. Never seek or publish DMV, health, student, or confidential tax-return information (§§5.2–5.5, §7.1).
- [ ] **FEC data use:** Use contributor data only for bona fide, non-commercial journalism, research, or auditing. Never use it for solicitation or sale, and remember salting (§5.1).
- [ ] **Truthful agency referrals:** In submissions to OIGs, GAO FraudNet, or other federal bodies, state verified facts, label limitations, and never exaggerate (§7.3).
- [ ] **FCA awareness:** Before publishing findings about possible false claims involving federal funds, consider the public disclosure bar and consult an FCA attorney if a qui tam action is contemplated (§7.4.1).
- [ ] **Copyright care:** Excerpt third-party materials sparingly and with attribution. Prefer linking (§6.3).
- [ ] **No harassment, no leverage:** No doxxing, surveillance, or harassment. Never condition publication on anything of value (§§7.1–7.2).

### 8.C Red-Line Actions That Must NEVER Be Crossed

| # | Never... | Primary legal basis |
|---|---|---|
| 1 | Publish statements known to be false, or publish with reckless disregard for the truth. | *New York Times v. Sullivan*, 376 U.S. 254; *Gertz*, 418 U.S. 323 |
| 2 | Accuse any identifiable person or vendor of crimes, fraud, corruption, kickbacks, pay-to-play, or wrongful intent, or imply such accusations through opinion labels, juxtaposition, or loaded rhetoric. | *Milkovich*, 497 U.S. 1; *Gertz* (private figures) |
| 3 | Participate in, encourage, solicit, or pay for unlawful interception, hacking, theft, or other unlawful acquisition of information. | *Bartnicki*, 532 U.S. 514 (protection conditioned on no part in unlawful acquisition) |
| 4 | Rely on Section 230 to shield content TaxDollarWatch wrote, edited, or adopted. | 47 U.S.C. § 230(c)(1), (f)(3); *Roommates.com*, 521 F.3d 1157 |
| 5 | Bypass logins, paywalls, CAPTCHAs, rate-limit or IP blocks, or authentication gates; use fake, borrowed, or stolen credentials; or access areas one is not entitled to access. | 18 U.S.C. § 1030(a)(2), (e)(6); *Van Buren*, 593 U.S. 374; *hiQ*, 31 F.4th 1180 and N.D. Cal. Nov. 4, 2022 order (contract liability) |
| 6 | Violate binding terms of service one has agreed to, including by scraping in breach of those terms or by using fake accounts. | *hiQ* N.D. Cal. summary-judgment order (Nov. 4, 2022) and consent judgment (Dec. 8, 2022) |
| 7 | Sell FEC contributor information, or use it to solicit contributions or donations (political or charitable) or for commercial purposes. | 52 U.S.C. § 30111(a)(4); 11 C.F.R. § 104.15 |
| 8 | Obtain, use, or disclose DMV personal information for a non-permitted purpose. | 18 U.S.C. §§ 2721, 2722, 2724 |
| 9 | Seek or publish individually identifiable health information. | 42 U.S.C. § 1320d-6; state privacy law |
| 10 | Seek or publish student education records or personally identifiable student information. | 20 U.S.C. § 1232g; 34 C.F.R. Part 99 |
| 11 | Seek, buy, solicit, or publish confidential tax returns or return information. | 26 U.S.C. §§ 6103, 7213(a)(3)–(4) |
| 12 | Republish third-party copyrighted proposals, plans, or drawings wholesale on the assumption that public-records release made them public domain. | 17 U.S.C. § 107; limits of 17 U.S.C. § 105 and *Georgia v. Public.Resource.Org*, 590 U.S. 255 |
| 13 | Doxx individuals (home addresses, family members), surveil them, or conduct targeted harassment campaigns. | 18 U.S.C. § 2261A; state stalking and harassment laws |
| 14 | Condition publication, non-publication, delay, or removal on payment or anything of value. | 18 U.S.C. § 875(d) |
| 15 | Make false, exaggerated, or misleading statements in tips or referrals to federal agencies, OIGs, GAO, DOJ, or the FBI. | 18 U.S.C. § 1001 |
| 16 | Publicly disclose sealed qui tam information, or publish potential FCA allegations without considering the public disclosure bar. | 31 U.S.C. § 3730(b)(2), (e)(4) |

---

## 9. Primary-Source Verification Index

Every citation below was checked against the linked primary or official source, or an archived copy of one, on December 24, 2026 (ET).

| Authority | Citation | Verified source |
|---|---|---|
| *New York Times Co. v. Sullivan* | 376 U.S. 254 (1964) | https://www.law.cornell.edu/supremecourt/text/376/254 |
| *Curtis Publishing Co. v. Butts* / *AP v. Walker* | 388 U.S. 130 (1967) | https://www.law.cornell.edu/supremecourt/text/388/130 |
| *Gertz v. Robert Welch, Inc.* | 418 U.S. 323 (1974) | https://www.law.cornell.edu/supremecourt/text/418/323 |
| *Bartnicki v. Vopper* | 532 U.S. 514 (2001) | https://www.law.cornell.edu/supremecourt/text/532/514 |
| *Milkovich v. Lorain Journal Co.* | 497 U.S. 1 (1990) | https://www.law.cornell.edu/supremecourt/text/497/1 |
| *Hustler Magazine, Inc. v. Falwell* | 485 U.S. 46 (1988) | https://www.law.cornell.edu/supremecourt/text/485/46 |
| *Greenbelt Coop. Publ'g Ass'n v. Bresler* | 398 U.S. 6 (1970) | https://www.law.cornell.edu/supremecourt/text/398/6 |
| *Old Dominion Branch No. 496, Nat'l Ass'n of Letter Carriers v. Austin* | 418 U.S. 264 (1974) | https://www.law.cornell.edu/supremecourt/text/418/264 |
| Communications Decency Act § 230 | 47 U.S.C. § 230(c)(1), (c)(2), (e), (f)(3) | https://www.law.cornell.edu/uscode/text/47/230 |
| *Fair Housing Council of San Fernando Valley v. Roommates.com, LLC* | 521 F.3d 1157 (9th Cir. 2008) (en banc) | https://cdn.ca9.uscourts.gov/datastore/opinions/2008/04/02/0456916.pdf |
| MIT License | OSI text | https://opensource.org/license/mit |
| *Bernstein* (district court) | 922 F. Supp. 1426 (N.D. Cal. 1996); 945 F. Supp. 1279 (N.D. Cal. 1996); 974 F. Supp. 1288 (N.D. Cal. 1997) | https://www.eff.org/files/filenode/bernstein/960415.decision.html ; https://www.eff.org/files/filenode/bernstein/961206.decision.html ; https://www.eff.org/files/filenode/bernstein/970825.decision.html |
| *Bernstein* (9th Cir. panel, later withdrawn) | 176 F.3d 1132 (9th Cir. 1999) | https://www.eff.org/files/filenode/bernstein/19990506_circuit_decision.html |
| *Bernstein* (9th Cir. en banc order withdrawing panel opinion) | 192 F.3d 1308 (9th Cir. 1999) | https://web.archive.org/web/20150924032527/http://law.justia.com/cases/federal/appellate-courts/F3/192/1308/594128/ |
| *Junger v. Daley* | 209 F.3d 481 (6th Cir. 2000) | https://web.archive.org/web/20261214180300/https://law.justia.com/cases/federal/appellate-courts/F3/209/481/474128/ |
| Computer Fraud and Abuse Act | 18 U.S.C. § 1030(a)(2)(C), (e)(6), (g) | https://www.law.cornell.edu/uscode/text/18/1030 |
| *Van Buren v. United States* | 593 U.S. 374 (2021) | https://www.supremecourt.gov/opinions/20pdf/593us2r42_n7ip.pdf |
| *hiQ Labs, Inc. v. LinkedIn Corp.* (9th Cir. 2019) | 938 F.3d 985 | cited in N.D. Cal. Dkt. 329 |
| *LinkedIn Corp. v. hiQ Labs, Inc.* (GVR) | 141 S. Ct. 2752 (2021) | cited in N.D. Cal. Dkt. 329 |
| *hiQ Labs, Inc. v. LinkedIn Corp.* (9th Cir. on remand) | 31 F.4th 1180 (9th Cir. 2022) | https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf |
| *hiQ* N.D. Cal. dissolution order (Aug. 1, 2022) | No. 3:17-cv-03301-EMC, Dkt. 329 | https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.329.0.pdf |
| *hiQ* N.D. Cal. summary-judgment order (filed Nov. 4, 2022) | Dkt. 404 | https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.404.0.pdf |
| *hiQ* consent judgment (Dec. 8, 2022) | Dkt. 406 | https://storage.courtlistener.com/recap/gov.uscourts.cand.312704/gov.uscourts.cand.312704.406.0.pdf |
| FEC sale-or-use restriction | 52 U.S.C. § 30111(a)(4); 11 C.F.R. § 104.15 | https://www.law.cornell.edu/uscode/text/52/30111 ; https://www.law.cornell.edu/cfr/text/11/104.15 |
| FEC guidance | FEC Record (2018, 2009); AOs 1986-25, 2003-24 | https://www.fec.gov/updates/sale-or-use-contributor-information/ ; https://www.fec.gov/updates/using-information-obtained-from-fec-reports/ |
| DPPA | 18 U.S.C. §§ 2721, 2722, 2724, 2725 | https://www.law.cornell.edu/uscode/text/18/2721 ; https://www.law.cornell.edu/uscode/text/18/2722 ; https://www.law.cornell.edu/uscode/text/18/2724 ; https://www.law.cornell.edu/uscode/text/18/2725 |
| HIPAA | 42 U.S.C. § 1320d-6; 45 C.F.R. § 160.103 | https://www.law.cornell.edu/uscode/text/42/1320d-6 ; https://www.law.cornell.edu/cfr/text/45/160.103 |
| FERPA | 20 U.S.C. § 1232g; 34 C.F.R. §§ 99.1, 99.3 | https://www.law.cornell.edu/uscode/text/20/1232g ; https://www.law.cornell.edu/cfr/text/34/99.1 ; https://www.law.cornell.edu/cfr/text/34/99.3 |
| Tax confidentiality / public exempt-org returns | 26 U.S.C. §§ 6103, 7213, 6104 | https://www.law.cornell.edu/uscode/text/26/6103 ; https://www.law.cornell.edu/uscode/text/26/7213 ; https://www.law.cornell.edu/uscode/text/26/6104 |
| Copyright | 17 U.S.C. §§ 101, 105, 107 | https://www.law.cornell.edu/uscode/text/17/101 ; https://www.law.cornell.edu/uscode/text/17/105 ; https://www.law.cornell.edu/uscode/text/17/107 |
| *Georgia v. Public.Resource.Org, Inc.* | 590 U.S. 255 (2020) | https://www.supremecourt.gov/opinions/preliminaryprint/590US1PP_web.pdf |
| Stalking | 18 U.S.C. § 2261A | https://www.law.cornell.edu/uscode/text/18/2261A |
| Extortion | 18 U.S.C. § 875(d) | https://www.law.cornell.edu/uscode/text/18/875 |
| False statements | 18 U.S.C. § 1001 | https://www.law.cornell.edu/uscode/text/18/1001 |
| False Claims Act | 31 U.S.C. §§ 3729, 3730(b)–(e), (h) | https://www.law.cornell.edu/uscode/text/31/3729 ; https://www.law.cornell.edu/uscode/text/31/3730 |
| Inspector General Act (recodified) | 5 U.S.C. ch. 4, §§ 401–424; §§ 402, 407, 420 | https://www.law.cornell.edu/uscode/text/5/part-I/chapter-4 ; https://www.law.cornell.edu/uscode/text/5/407 |
| OIG hotline routing | Oversight.gov | https://www.oversight.gov/hotline |
| GAO FraudNet | GAO | https://www.gao.gov/about/what-gao-does/fraud |
| Media liability insurance (general) | INN case study | https://inn.org/resource/why-media-liability-insurance-is-key-to-making-sure-your-newsroom-continues-to-exist/ |

---

*Educational overview only. Not formal legal advice. Consult a licensed attorney in the relevant jurisdiction for advice on specific facts.*
