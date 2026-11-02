---
name: up-nda-summary-82fe7d09
description: Generates structured summaries of Non-Disclosure Agreements, extracting
  parties, confidential information scope, permitted disclosures, term/survival, breach
  remedies, and risk flags. Use when summarizing NDAs, reviewing confidentiality agreements,
  distilling NDA obligations, or onboarding stakeholders to NDA terms.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-nda-summary-82fe7d09
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: nda-summary
language: en
description: Generates structured summaries of Non-Disclosure Agreements, extracting parties, confidential information scope, permitted disclosures, term/survival, breach remedies, and risk flags. Use when summarizing NDAs, reviewing confidentiality agreements, distilling NDA obligations, or onboarding stakeholders to NDA terms.
---

# NDA Summary

Distills an NDA into a structured, scannable reference covering material terms, obligations, and risk areas.

## Prerequisites

- Complete NDA (executed or near-final draft)
- Any amendments or side letters modifying original terms

## Quick Start

1. Read the full NDA and any amendments
2. Extract terms into each section below, citing section numbers
3. Flag gaps, ambiguities, and non-market terms in Risk Flags
4. Mark silent topics as **[NOT ADDRESSED]** and uncertain citations as **[VERIFY]**

## Output Sections

### 1. Overview

Extract: parties (full legal names, Disclosing/Receiving/Mutual roles), effective date, purpose/context, agreement type (unilateral/mutual), governing law and venue.

### 2. Confidential Information

Extract:
- **Definition** — quote or paraphrase with scope
- **Categories** — listed categories from agreement
- **Exclusions** — publicly available, independently developed, prior knowledge, authorized disclosure
- **Standard of care** — same-as-own / reasonable care / heightened
- **Marking requirements** — written marking, oral designation follow-up

### 3. Disclosure Parameters

Extract:
- **Permitted recipients** — employees, contractors, advisors, affiliates; note need-to-know or binding requirements
- **Permitted uses** — evaluation, due diligence, project scope
- **Prohibited uses** — reverse engineering, competitive use, etc.
- **Compelled disclosure** — legal process / regulatory; note advance-notice and protective-order rights

### 4. Term and Survival

Extract: agreement duration, survival period post-termination, return/destruction requirements and certification obligations.

### 5. Breach Remedies

For each, note whether present (Y/N) and details:
- **Injunctive relief** — bond waiver?
- **Liquidated damages** — amount/formula
- **Indemnification** — scope, legal fees
- **Liability cap** — amount, exclusions (consequential, punitive)
- **Dispute resolution** — arbitration, mediation, forum

### 6. Additional Terms

Extract if present: non-solicitation/non-compete, IP ownership or licensing, representations re authority to disclose, assignment restrictions, third-party beneficiary provisions.

### 7. Risk Flags

- [ ] **Unusual terms** — deviations from market-standard NDAs
- [ ] **Onerous obligations** — asymmetric burdens, broad definitions, long survival
- [ ] **Ambiguities** — vague definitions, internal inconsistencies
- [ ] **Gaps** — missing standard of care, survival period, return/destruction, compelled-disclosure carve-out
- [ ] **Enforceability concerns** — overbroad scope, unreasonable duration

## Pitfalls

- **Silent topics**: Always flag missing standard of care, survival period, and return/destruction — these are the most commonly omitted
- **Quoting vs. paraphrasing**: Quote definitions and key obligations exactly; paraphrase elsewhere for brevity
- **No legal advice**: Flag issues for attorney review — do not opine on enforceability
- **Section citations**: Every extracted term must reference a section number or page
- **Length**: Target 1–3 pages depending on NDA complexity
