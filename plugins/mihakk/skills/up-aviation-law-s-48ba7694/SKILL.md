---
name: up-aviation-law-s-48ba7694
description: Produces structured aviation law summaries with Bluebook citations covering
  U.S. and international regulatory frameworks, treaties, and case law. Use when drafting
  an aviation law summary, FAA/DOT/TSA compliance overview, Montreal/Warsaw Convention
  liability analysis, air service agreement review, accident liability synopsis, or
  aviation regulatory research memo.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-aviation-law-s-48ba7694
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: aviation-law-summary
language: en
description: Produces structured aviation law summaries with Bluebook citations covering U.S. and international regulatory frameworks, treaties, and case law. Use when drafting an aviation law summary, FAA/DOT/TSA compliance overview, Montreal/Warsaw Convention liability analysis, air service agreement review, accident liability synopsis, or aviation regulatory research memo.
---

# Aviation Law Summary

Structured, citation-ready summary of aviation law authorities and operational impacts for a specified topic.

## Prerequisites

Gather before starting:

1. **Topic scope** — precise issue (e.g., accident liability, slot allocation, UAS operations, air service agreements)
2. **Jurisdiction** — U.S. federal, international, or mixed; list relevant countries
3. **Sources** — uploaded materials, known cases, regulations, treaties, agency actions
4. **Time horizon** — whether current updates or pending rules must be covered
5. **Citation standard** — Bluebook required; mark uncertain citations `[VERIFY]`

## Quick Start

1. Extract and summarize authorities from provided materials first.
2. Supplement with external sources only for currentness or gap-filling.
3. Verify each authority for jurisdiction, holding, and citation accuracy.
4. Populate sections per the output structure below.
5. Produce a complete Table of Authorities.

## Output Structure

Deliver sections in this order:

| Section | Contents |
|---|---|
| Executive Overview | Core issue, governing regimes, 3–5 key takeaways |
| Regulatory Framework | Statutes/regulations, agency authority, jurisdictional reach, conflicts |
| Treaty & International Regime | Conventions, bilateral agreements, preemption/interaction with domestic law |
| Case Law Analysis | Landmark and recent cases, holdings, reasoning, circuit splits, open questions |
| Liability & Remedies | Caps, defenses, notice requirements, damages, preemption |
| Enforcement & Procedure | Agency tools, penalty ranges, certificate actions, appeals |
| Operational Implications | Compliance duties, documentation, reporting, risk controls |
| Emerging/Unsettled Issues | Novel tech, pending rules, legislative initiatives |
| Practical Recommendations | Action items, monitoring items, counsel-review flags |
| Table of Authorities | All citations in Bluebook format |

## Checklists

### Regulatory Analysis

- [ ] Identify governing agencies and delegated authority
- [ ] Distinguish domestic vs. international applicability
- [ ] Note preemption or conflict points
- [ ] Identify operational requirements (licensing, certification, maintenance, safety)
- [ ] Flag reporting or recordkeeping obligations
- [ ] Include recent amendments or proposed rules if in scope

### Liability Regime Coverage

- [ ] Warsaw Convention applicability and limits
- [ ] Montreal Convention applicability and limits
- [ ] Domestic statutory regimes (e.g., GARA) and scope
- [ ] Circumstances negating liability caps
- [ ] Interaction between regulatory compliance and tort standards

### Case Analysis Template

| Case | Citation | Court | Key Facts | Issue | Holding | Reasoning | Impact |
|---|---|---|---|---|---|---|---|

### Table of Authorities Format
