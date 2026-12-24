---
name: "Public-Records Entity Cross-Check"
description: "Use when linking vendors, contractors, donors, officials, or property owners across separate public-record datasets (payments, registries, campaign finance, deeds, courts) to resolve entities, test timing patterns, and build evidence chains with explicit confidence."
---
# Public-records entity cross-check

Cross-reference public records (payments, contracts, corporate filings, campaign finance, property and deed records, court records, web archives) to resolve entities across sources, build cross-links with explicit confidence, optionally test timing, and produce evidence chains where every claim traces to a record.

## 1. Plan the sources
List the sources that apply to the question. For each, note its access method, key fields, coverage dates, cross-reference keys (name, entity ID, address, officer), data-quality caveats, and legal or terms-of-use limits. Pick source pairs by shared join keys.

Save each source as a normalized table (CSV) with a header row. If a person or entity cannot appear in a source (for example, a private individual in a corporate-registrant search), record "0 rows, not applicable" rather than treating it as a negative finding.

## 2. Resolve entities across sources
Normalize names: uppercase, strip punctuation, strip entity suffixes (LLC, INC, CORP, CO) and leading zeros on IDs. Link on stable IDs (supplier, entity, or control number) as well as names, because names get truncated or renamed.

Match in three tiers:
| Tier | Method | Confidence |
|---|---|---|
| exact | Normalized strings equal | high |
| fuzzy | Same words in any order (sorted-token equality) | medium |
| token overlap | At least 60% token overlap and at least 2 shared tokens of 4+ characters | low |

Output cross-links with: match_type, confidence, left_name, right_name, normalized names, and source row references. Confirm medium and low matches with a second identifier (address, officer, registered agent, ID) before treating them as the same entity. Watch for unrelated homonyms.

## 3. Timing correlation (optional)
To test whether events (donations, filings) cluster near awards or payments:
- Join the two time series through the cross-links.
- Measure each event's distance to the nearest award for the same pair.
- Run a permutation test (for example, 1,000 shuffles with a fixed seed). The one-tailed p-value is the fraction of permutations whose mean distance is at most the observed one.
- Require at least 3 events per pair.

## 4. Evidence chain
Write each finding with: id, title, severity, confidence, summary, evidence[], sources[]. Every evidence item points to a specific row, page, or record in a source.

## Confidence and evidence discipline
- Every claim traces to a record. No unsupported assertions.
- The confidence tier travels with the claim: a fuzzy match is "probable", not "confirmed".
- Entity resolution produces candidates, not conclusions. A fuzzy match between similarly named entities is a lead, not a fact.
- High confidence requires 3 or more independent converging clues; medium needs 2 plus context; a single clue is low.
- Statistical significance is not wrongdoing. A low p-value means the timing is unlikely under chance; it does not establish misconduct.
- Public records can contain errors, stale data, or redactions.
- Say plainly when a source or tool was unavailable. Never invent matches.

## Legal and ethical note
Public records may still be rate-limited or restricted by terms of use. Cross-referencing public records about private individuals raises ethical issues. Produce evidence chains and leads, not accusations.

*Adapted from `NousResearch/hermes-agent` (`osint-investigation`, MIT license).*
