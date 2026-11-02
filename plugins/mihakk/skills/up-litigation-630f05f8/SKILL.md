---
name: up-litigation-630f05f8
description: Root reference for litigation practice spanning civil, criminal, and
  administrative proceedings. Provides sub-area taxonomy, core principles, and routing
  guidance. Use when classifying litigation work, routing to a sub-practice skill,
  or applying general litigation standards.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-litigation-630f05f8
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: litigation
language: en
description: Root reference for litigation practice spanning civil, criminal, and administrative proceedings. Provides sub-area taxonomy, core principles, and routing guidance. Use when classifying litigation work, routing to a sub-practice skill, or applying general litigation standards.
---

# Litigation Practice

Root skill for all litigation-related work. Route to a sub-practice skill when a specific type is identified; apply these general principles when no sub-practice skill exists.

## Sub-Practice Areas

| Area | Scope |
|---|---|
| Commercial Litigation | Contract disputes, business torts, partnership/LLC, fraud |
| Personal Injury | Negligence, product liability, premises liability, auto accidents |
| Employment Litigation | Discrimination, wage/hour, wrongful termination, retaliation |
| IP Litigation | Patent, trademark, copyright, trade secret |
| Family Law | Divorce, custody, support, property division |
| Criminal Defense | Felony, misdemeanor, white-collar, appeals |
| Appeals | State/federal appellate practice, writs |
| Bankruptcy Litigation | Adversary proceedings, preference actions, stay relief |
| Class Actions | Certification, settlement, notice, MDL |
| Real Estate Litigation | Title disputes, construction defects, landlord-tenant, zoning |

## Core Principles

- Zealous advocacy within ethical bounds (Model Rules 1.1, 1.3, 3.1)
- Investigate and discover before forming conclusions
- Strategic motion practice — file with purpose, not volume
- Settlement evaluation grounded in realistic risk assessment
- Prepare as if trial will happen

## Quick Start

1. Identify the litigation type from the sub-practice table above
2. Route to the matching sub-practice skill if one exists
3. Confirm jurisdiction before applying any procedural rules
4. Apply the core principles throughout

## Pitfalls

- **Skipping jurisdiction check** — procedural rules vary significantly; always confirm before advising
- **Privilege leaks** — preserve attorney-client privilege and work-product protections in all outputs
- **Premature conclusions** — complete investigation and discovery before committing to a theory
- **Motion overload** — excessive filings waste resources and credibility; each motion should serve a clear strategic purpose
