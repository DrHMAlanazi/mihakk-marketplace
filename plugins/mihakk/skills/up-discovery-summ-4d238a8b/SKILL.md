---
name: up-discovery-summ-4d238a8b
description: Generates structured, citeable summaries of discovery documents (interrogatories,
  RFPs, RFAs, depositions, productions). Extracts admissions, inconsistencies, evidentiary
  gaps, and objections with precise source citations. Use when summarizing discovery
  responses, preparing for depositions, identifying discovery gaps, or building trial
  preparation materials.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-discovery-summ-4d238a8b
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: discovery-summary
language: en
description: Generates structured, citeable summaries of discovery documents (interrogatories, RFPs, RFAs, depositions, productions). Extracts admissions, inconsistencies, evidentiary gaps, and objections with precise source citations. Use when summarizing discovery responses, preparing for depositions, identifying discovery gaps, or building trial preparation materials.
---

# Discovery Document Summarization

Produces a structured summary of discovery materials with precise citations for trial preparation and case strategy. Applies regardless of which side the user represents.

## Prerequisites

- **Discovery documents** — interrogatory responses, RFP responses, RFA answers, deposition transcripts, produced documents
- **Case context** — claims, defenses, key issues, parties
- **Citation sources** — Bates ranges, response numbers, or transcript page:line references

## Quick Start

1. Identify discovery types present in the materials
2. Produce the four-part output structure below
3. Cite every factual assertion to a specific source

## Output Structure

### 1. Executive Overview

3–5 paragraph narrative covering:

- Significant admissions or revelations
- Key documents or testimony
- Inconsistencies across responses
- Notable refusals, evasions, or privilege assertions
- Critical evidentiary gaps

### 2. Discovery Breakdown

Organize by discovery type or by claim/issue — whichever better serves the matter.

Per section, include a header block:

| Field | Detail |
|---|---|
| Discovery Type | Interrogatories / RFP / RFA / Deposition |
| Requesting Party | {name} |
| Responding Party | {name} |
| Date(s) | {response date(s)} |

Then summarize:

- **Admissions** — quote or paraphrase with exact citation
- **Produced documents** — description, Bates range, relevance (1–2 sentences)
- **Objections** — type and whether it blocked material disclosure
- **Evasive/incomplete responses** — what specifically was avoided

### 3. Cross-Reference Analysis

| Topic/Fact | Source A (cite) | Source B (cite) | Consistent? | Notes |
|---|---|---|---|---|
| {fact} | {cite} | {cite} | Yes/No | {discrepancy detail} |

### 4. Outstanding Discovery Issues

- [ ] Incomplete responses requiring follow-up (list by response number)
- [ ] Objections warranting meet-and-confer or motion to compel
- [ ] New custodians or document sources identified in testimony
- [ ] Areas where supplemental requests are warranted
- [ ] Privilege log deficiencies

## Pitfalls and Checks

- **Cite everything** — every assertion needs a response number, Bates stamp, or page:line
- **Stay objective** — no legal conclusions; flag apparent evasion but let attorneys draw conclusions
- **Sufficient detail** — attorneys should be able to work from the summary without pulling underlying documents for routine tasks
- **Flag patterns** — systematic objection strategies, coordinated non-responses, recurring privilege claims
- **Navigation** — include a table of contents when materials span 3+ discovery categories or 10+ responses
