---
name: up-engagement-let-c4b4db76
description: Reviews attorney engagement letters for completeness, fee clarity, scope
  definition, and potential client-side risks. Flags missing provisions, ambiguous
  terms, and unusual fee arrangements. Use when the user mentions "engagement letter",
  "retainer agreement", "fee agreement review", "scope of representation", or needs
  to evaluate terms before signing or sending an engagement letter.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-engagement-let-c4b4db76
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: engagement-letter-review
language: en
description: Reviews attorney engagement letters for completeness, fee clarity, scope definition, and potential client-side risks. Flags missing provisions, ambiguous terms, and unusual fee arrangements. Use when the user mentions "engagement letter", "retainer agreement", "fee agreement review", "scope of representation", or needs to evaluate terms before signing or sending an engagement letter.
tags:
  - transactional
  - agreement
  - analysis
---

# Engagement Letter Review

Reviews attorney engagement letters and retainer agreements to ensure they are complete, clearly scoped, and protect both attorney and client interests.

## What It Analyzes

### Fee Structure
- Fee type identification (hourly, flat, contingency, hybrid, subscription)
- Rate clarity and billing increment disclosure
- Expense and cost-advancement terms
- Fee modification or escalation provisions
- Trust account and retainer replenishment terms

### Scope of Representation
- Matter description specificity
- Excluded matters and carve-outs
- Conditions that trigger scope expansion
- Multi-party representation disclosures

### Term and Termination
- Duration and renewal terms
- Withdrawal and termination rights (both sides)
- File retention and return obligations
- Post-termination fee obligations (liens, outstanding balances)

### Risk Provisions
- Limitation of liability clauses
- Arbitration or dispute resolution clauses
- Conflict waiver language
- Consent-to-disclose provisions
- Insurance and indemnification terms

### Compliance
- Jurisdiction-specific requirements (trust accounts, fee disclosures)
- Required disclosures for contingency arrangements
- Client rights notices

## Output

Returns a structured assessment with:
- **Completeness score** — percentage of standard provisions present
- **Risk flags** — ranked by severity (high/medium/low)
- **Missing provisions** — recommended additions
- **Ambiguous terms** — language that could create disputes
- **Comparison notes** — how terms compare to standard market practice

## Usage

Provide the engagement letter text or document. Optionally specify:
- **Perspective**: `attorney` (drafting) or `client` (reviewing incoming)
- **Jurisdiction**: state or jurisdiction for compliance checks
- **Practice area**: to calibrate scope expectations (e.g., litigation vs. corporate)

## Example Prompts

- "Review this engagement letter — am I missing anything before I send it?"
- "Flag any unusual terms in this retainer agreement"
- "Does this engagement letter comply with California rules?"
- "Compare the fee structure here to standard market terms for IP litigation"
