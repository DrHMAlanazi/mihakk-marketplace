---
name: up-discovery-summ-1bf4124b
description: Summarizes discovery documents (interrogatories, RFPs, RFAs, depositions,
  privilege logs) into structured attorney-ready memoranda. Triggers when the user
  needs to summarize discovery materials, identify key admissions, spot response gaps,
  cross-reference answers, or prepare a discovery status report.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-discovery-summ-1bf4124b
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: discovery-summarization
language: en
description: Summarizes discovery documents (interrogatories, RFPs, RFAs, depositions, privilege logs) into structured attorney-ready memoranda. Triggers when the user needs to summarize discovery materials, identify key admissions, spot response gaps, cross-reference answers, or prepare a discovery status report.
tags:
  - analysis
  - litigation
  - memo
  - summarization
  - summary
---

# Discovery Summarization

Produce a structured discovery summary that surfaces key findings, identifies gaps, and supports motion practice, settlement, or trial preparation.

## Quick Start

1. Collect all discovery materials (interrogatories, RFPs, RFAs, deposition excerpts, privilege logs)
2. Confirm organizational approach: by discovery type or by legal issue
3. Follow the workflow below and deliver the output structure

## Workflow

1. **Review** all provided discovery documents
2. **Extract** key facts — admissions, dates, amounts, witness IDs, document references, objections
3. **Organize** by discovery type or legal issue, whichever better serves case strategy
4. **Cross-reference** responses against each other and against pleadings to surface inconsistencies
5. **Assess** completeness; flag deficiencies, evasive answers, and boilerplate objections

## Output Structure

### Executive Summary
- Discovery conducted (types, dates, volume)
- Top 3–5 significant findings
- Critical gaps or deficiencies

### Findings (by Discovery Type or Issue)

Per response:
- Request number + brief description
- Objections raised
- Substantive answer (summarized, not restated)
- Key admissions, witness IDs, or document references
- Cross-references to confirming or contradicting responses

### Privilege Log Analysis
- Categories of documents withheld
- Privileges asserted
- Potential challenges to privilege claims

### Strategic Assessment
- Admissions supporting or undermining case theories
- Factual disputes requiring resolution
- Recommended follow-up: supplemental discovery, meet-and-confer, motions to compel
- Priority-ranked next steps

## Pitfalls and Checks

- **Cite by number** — e.g., "Interrogatory No. 12"; include page references where available
- **Quote verbatim** for key admissions — use quotation marks
- **Organize thematically** (damages, liability, defenses) when more useful than chronological order
- **Flag non-compliance** — deficient or evasive responses violating discovery obligations
- **Note protective-order designations** — "Confidential", "AEO"
- **Stay objective** — identify both favorable and unfavorable information without advocacy

---

**Key changes:**

- **Description** tightened with parenthetical listing instead of verbose enumeration; added explicit "Triggers when" guidance
- **Added Quick Start** section for immediate orientation
- **Collapsed redundant overview** — the heading paragraph now does double duty as overview
- **Streamlined Output Structure** — shortened labels ("Per response" vs "For each response"), removed unnecessary sub-heading prose
- **Renamed "Guidelines" → "Pitfalls and Checks"** to match best-practice section naming
- **Reduced token count** throughout by trimming filler words while preserving all legal substance
