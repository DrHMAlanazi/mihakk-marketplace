---
name: up-article-summar-4e0915ad
description: Generates structured 500-800 word summaries of legal articles distilling
  thesis, methodology, arguments, authorities, conclusions, and significance. Triggers
  when summarizing legal scholarship, reviewing law review articles, preparing literature
  reviews, or triaging articles for full reading.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-article-summar-4e0915ad
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: article-summary
language: en
description: Generates structured 500-800 word summaries of legal articles distilling thesis, methodology, arguments, authorities, conclusions, and significance. Triggers when summarizing legal scholarship, reviewing law review articles, preparing literature reviews, or triaging articles for full reading.
tags:
  - analysis
  - corporate
  - summarization
  - summary
---

# Legal Article Summary

Produces a structured summary (500–800 words) of a legal article that works as both a standalone reference and a read/skip triage tool.

## Prerequisites

- Full article text or sufficient excerpts covering thesis, methodology, arguments, and conclusions
- Citation info: author(s), title, journal, volume, year
- Target audience: academic, practitioner, or general (defaults to practitioner)

## Quick Start

1. Collect the article text and citation details
2. Classify the article type (doctrinal / empirical / policy / comparative / theoretical)
3. Produce the header block and six summary sections below
4. Verify summarized points against the original before delivering

## Output Format

### Header Block

| Field | Content |
|-------|---------|
| Citation | Bluebook or jurisdiction-appropriate format |
| Author(s) | Name(s) and affiliation if relevant |
| Publication | Journal/venue and date |
| Article Type | Doctrinal / Empirical / Policy / Comparative / Theoretical |

### Summary Sections (500–800 words total)

**1. Thesis & Research Question** — Central argument in 1-2 sentences. Identify the legal problem: doctrinal gap, policy critique, empirical question, or theoretical development.

**2. Methodology & Approach** — Method (case law analysis, statutory interpretation, comparative, empirical, theoretical). Note dataset, jurisdiction scope, or time period if applicable.

**3. Key Arguments & Findings** — Major points in logical sequence mirroring the author's reasoning. Use numbered list for distinct arguments. Preserve the author's emphasis; reflect counterarguments if substantially treated.

**4. Authorities & Precedents** — Key cases, statutes, regulations, or principles forming the analytical foundation. Note usage: supporting, distinguishing, or criticizing.

**5. Conclusions & Recommendations** — Separate analytical findings (evidence-supported) from normative proposals (reform/practice changes). Note stated limitations or areas for further research.

**6. Significance & Implications** — Relationship to existing scholarship (confirms, challenges, extends). Practical impact on practice, judicial decisions, legislation, or regulatory policy. Novel contributions.

## Pitfalls

- **Editorializing** — present arguments faithfully; no evaluative commentary unless requested
- **Flattening hedges** — preserve modal language ("may," "suggests," "could"); do not convert tentative conclusions into definitive statements
- **Over-quoting** — use direct quotes sparingly, only when phrasing is particularly significant
- **Oversimplifying** — preserve qualifications, conditions, and nuanced reasoning
- **Conflating arguments** — verify each summarized point maps to a distinct original argument
- **Terminology drift** — match the article's legal terms; briefly gloss highly specialized concepts essential to the core argument
