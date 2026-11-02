---
name: up-mining-land-us-aee2d8f2
description: Generates structured legal and regulatory summaries for mining and land
  use projects covering permits, environmental compliance, mineral rights, stakeholder
  obligations, and risk assessment. Use when summarizing mining regulations, land
  use permits, environmental compliance, mineral rights, natural resource extraction,
  reclamation obligations, or split estate disputes.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-mining-land-us-aee2d8f2
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: mining-land-use-summary
language: en
description: Generates structured legal and regulatory summaries for mining and land use projects covering permits, environmental compliance, mineral rights, stakeholder obligations, and risk assessment. Use when summarizing mining regulations, land use permits, environmental compliance, mineral rights, natural resource extraction, reclamation obligations, or split estate disputes.
tags:
  - analysis
  - regulatory
  - summarization
  - summary
---

# Mining and Land Use Regulatory Summary

Produces an actionable legal and regulatory summary for mining and land use matters — identifying permits, compliance obligations, property interests, and risks.

## Prerequisites

1. **Project documents** — permits, EIAs, regulatory correspondence, compliance reports
2. **Property records** — mineral rights, land use agreements, easements, title records
3. **Applicable regulations** — federal, state, and local statutes for the project jurisdiction
4. **Stakeholder information** — regulatory agencies, adjacent landowners, tribal governments if applicable

## Quick Start

1. Gather all project documents, property records, and applicable regulations.
2. Walk through each output section below, completing every applicable table.
3. Flag gaps with `[NEEDS INVESTIGATION]` and unverified citations with `[VERIFY]`.
4. Deliver the completed summary with a prioritized compliance roadmap.

## Output Structure

### 1. Executive Summary

| Element | Content |
|---|---|
| Project overview | Activity type, location, current phase |
| Critical issues | Top 3–5 legal/regulatory risks |
| Compliance status | Current posture across all regulatory domains |
| Immediate actions | Deadlines, pending applications, gaps |

### 2. Regulatory Framework

Identify all applicable laws by tier:

| Tier | Examples | Status |
|---|---|---|
| **Federal** | NEPA, CWA, CAA, ESA, SMCRA, NHPA | Applicable / N/A |
| **State** | State mining code, environmental statutes, water rights | Applicable / N/A |
| **Local** | Zoning ordinances, land disturbance permits, overlay districts | Applicable / N/A |

For each applicable law: cite current version, confirm applicability, note key obligations. Bluebook format.

### 3. Permitting Inventory

For each required permit:

| Field | Detail |
|---|---|
| Permit type | Mining, environmental, water discharge, air quality, land disturbance, special use |
| Issuing agency | |
| Status | Obtained / Pending / Not yet applied |
| Key conditions | |
| Review timeline & appeal rights | |
| Ongoing compliance obligations | |

### 4. Environmental Compliance

Assess each domain:

- [ ] **Water** — discharge limits, monitoring, NPDES permits
- [ ] **Air** — emission limits, monitoring, Title V applicability
- [ ] **Waste** — tailings, hazardous materials, disposal protocols
- [ ] **Reclamation** — bonding, reclamation plan, closure obligations
- [ ] **Species/habitat** — ESA § 7 consultation, critical habitat, biological assessments
- [ ] **Wetlands** — § 404 permits, mitigation requirements
- [ ] **Cultural resources** — § 106 review, ARPA compliance

Flag sensitive areas, protected species, and baseline monitoring gaps.

### 5. Land Use and Property Rights

| Question | Finding |
|---|---|
| Zoning designation | |
| Permitted as-of-right? | Yes / Conditional / Variance / Rezoning |
| Buffer/setback requirements | |
| Conflicting adjacent uses | |

| Interest | Owner | Scope | Encumbrances |
|---|---|---|---|
| Surface rights | | | |
| Mineral rights | | | |
| Water rights | | | |
| Access/easements | | | |

Flag split estate issues, severed interests, restrictive covenants, and all parties with legal standing.

### 6. Stakeholder Obligations

| Stakeholder | Legal basis | Consultation requirements | Status |
|---|---|---|---|
| Federal agencies | | | |
| State agencies | | | |
| Tribal governments | NHPA § 106, EO 13175 | | |
| Adjacent landowners | | | |
| Environmental orgs | | | |
| Local community | | | |

### 7. Risk Register

| Risk | Legal basis | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| Permit denial/conditions | | H/M/L | H/M/L | |
| Enforcement action | | H/M/L | H/M/L | |
| Citizen suit exposure | | H/M/L | H/M/L | |
| Property/mineral dispute | | H/M/L | H/M/L | |

Note pending litigation, administrative proceedings, or investigations.

### 8. Compliance Roadmap

| Priority | Action | Owner | Deadline | Dependencies |
|---|---|---|---|---|
| Urgent | | | | |
| Near-term | | | | |
| Ongoing | | | | |

## Guidelines

- Bluebook format for all citations; mark unverified with `[VERIFY]`.
- Label information gaps with `[NEEDS INVESTIGATION]` and specify what is needed.
- Flag ambiguous or discretionary requirements; recommend clarification steps (pre-application meetings, advisory opinions).
- Use plain language alongside legal terminology — audience includes non-lawyers.
- Do not assume federal preemption without analysis; state/local requirements frequently add obligations.
- Reclamation bonding varies significantly by jurisdiction — always verify current requirements.
- Tribal consultation is mandatory under federal law for projects with federal nexus; some states impose independent obligations.

---
