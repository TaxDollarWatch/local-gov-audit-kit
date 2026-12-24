---
name: "Reproducible Data Analysis"
description: "Use when acquiring, cleaning, joining, or analyzing public datasets or spreadsheets for an investigative finding that must be reproducible, reconciled to control totals, and traceable claim by claim."
---
# Reproducible data analysis

Goal: a defensible finding, a reproducible analysis, and an honest account of the data's limits. Keep observations separate from interpretation. Correlation does not establish causation.

## Reporting process
1. Define the question.
2. Form a testable hypothesis without treating it as the expected answer.
3. Acquire the most direct, authoritative data available.
4. Preserve the raw data before cleaning.
5. Clean and validate with reproducible code.
6. Analyze with denominators, uncertainty, and relevant comparisons.
7. Test the result against records and independent sources.
8. Present the finding, its context, limitations, and methodology.

## Provenance rules
- Keep raw inputs immutable; never overwrite raw data with cleaned output.
- Record source URLs, publisher, access time, coverage dates, license, and retrieval commands.
- Keep data dictionaries and source documentation.
- Log every exclusion, correction, join key, transformation, and manual change.
- Check whether a dataset changed after retrieval before relying on it.
- Keep credentials and restricted data out of shared artifacts; minimize personal data.

## Validation before analysis
- Expected rows, columns, types, units, encodings, and date ranges.
- Duplicate identifiers, missing values, invalid categories, and impossible values.
- Join cardinality and unmatched records.
- Denominators and population coverage.
- Geographic and time-period consistency.
- Totals reconciled against an independent source or published control total.

Cleaning checks worth running:
- Normalize names (case, "LAST, FIRST" vs "First Last", punctuation, entity suffixes).
- Parse mixed date formats explicitly and count the failures.
- Flag statistical outliers (IQR or z-score) for review rather than dropping them.
- Flag fuzzy near-duplicate names for manual review; do not merge them automatically.

## After analysis
- Reproduce each key number from a clean run or an independent calculation, and investigate any difference before reporting.
- Report counts together with rates or denominators.
- Compare like time periods, and adjust money for inflation when relevant.
- Test sensitivity to reasonable definitions and exclusions.
- Use language that matches the strength of the evidence.
- Review generated code and rerun every result; generated code does not verify data.

## Artifact contract
Keep these together, or link them from one record:
- untouched raw data or a retrieval manifest;
- cleaning and analysis code;
- a documented environment;
- processed data needed to reproduce results;
- a claim ledger linking each material finding to its calculation and source fields;
- charts with source, units, time period, and notes.

## Done only when
- A clean run reproduces each material number.
- Each material claim links to a calculation and a source.
- Independent checks support the central finding.
- Conflicting results and limitations stay visible.
- Charts use honest scales, labels, units, and denominators.

Stop before buying data, using credentials, contacting anyone, publishing, or making an irreversible change to source records.

*Adapted from `jamditis/claude-skills-journalism` (`data-journalism`, MIT license).*
