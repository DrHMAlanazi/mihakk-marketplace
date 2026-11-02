---
name: up-telecom-law-su-1ead2d93
description: Generates executive-level summaries of recent US telecommunications law
  developments covering spectrum rights, network access, privacy, infrastructure,
  and enforcement. Structures analysis by topic with compliance deadlines and business
  impact. Use when briefing counsel, regulatory teams, or executives on FCC rulemakings,
  net neutrality, CPNI, 5G deployment, robocall enforcement, or the broader telecom
  legal landscape.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-telecom-law-su-1ead2d93
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: telecom-law-summary
language: en
description: Generates executive-level summaries of recent US telecommunications law developments covering spectrum rights, network access, privacy, infrastructure, and enforcement. Structures analysis by topic with compliance deadlines and business impact. Use when briefing counsel, regulatory teams, or executives on FCC rulemakings, net neutrality, CPNI, 5G deployment, robocall enforcement, or the broader telecom legal landscape.
---

# Telecommunications Law Summary

Produces a structured executive briefing on recent US telecom law developments, organized by topic with business impact analysis and compliance requirements.

## Gather Before Starting

1. **Time scope** — period to cover (e.g., last quarter, YTD)
2. **Provider type** — wireline, wireless, cable, satellite, VoIP, or all
3. **Priority topics** — spectrum, privacy, infrastructure, etc., or cover all
4. **Audience** — in-house counsel, regulatory affairs, C-suite, or mixed

## Document Structure

| Section | Content |
|---------|---------|
| Executive Overview | Top developments + strategic implications (1 page) |
| Spectrum Rights | Licensing, auctions, sharing frameworks, buildout obligations |
| Network Access & Interconnection | Net neutrality, interconnection rates, pole attachments, common carrier |
| Privacy & Data Protection | CPNI rules, breach notification, state privacy laws, preemption |
| Infrastructure & Deployment | 5G, broadband investment, satellite internet, cybersecurity |
| Consumer Protection & Enforcement | Robocall enforcement, FTC/state AG actions |
| Cross-Regulatory Issues | M&A antitrust, securities disclosure, equipment procurement, national security |
| Compliance Calendar | Deadlines and effective dates quick-reference chart |

## Per-Development Analysis

For each development within a section:

- [ ] What changed from prior legal framework
- [ ] Which provider types are affected
- [ ] Required compliance actions or business adjustments
- [ ] Implementation timeline
- [ ] Pending litigation that could modify the outcome

Order developments by **business impact**, not chronologically.

## Forward-Looking Analysis (per section)

- Regulatory proceedings underway
- Pending legislation
- Legal uncertainty areas (conflicting decisions, regulatory gaps)
- Industry requests for clarification or reform

## Citations

| Source Type | Required Elements |
|-------------|-------------------|
| FCC Orders | Docket number, release date, order title |
| Court Decisions | Case name, court, date, reporter citation |
| Statutes/Regulations | Title, section, effective date if recent |
| Pending Proceedings | Docket number, status, expected timeline |

Mark unverified citations with `[VERIFY]`.

## Pitfalls and Checks

- Distinguish federal requirements from state-level patchwork; flag preemption conflicts
- Note jurisdiction-specific compliance traps for multi-state operators
- Identify both **legal risks** and **business opportunities** from regulatory changes
- Maintain neutral analytical posture — do not editorialize on policy merits
- When developments are contested or under review, present both sides and current procedural posture
- Target 8–15 pages; do not pad
- Write for dual audience: legally precise but accessible to business readers
