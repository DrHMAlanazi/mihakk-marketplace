---
name: up-analyzing-just-02bba24c
description: Evaluates just transition implications of decarbonization with workforce
  impact and community assessment. Use when analyzing just transition, assessing workforce
  impacts, or evaluating community effects.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-analyzing-just-02bba24c
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: analyzing-just-transition
language: en
description: Evaluates just transition implications of decarbonization with workforce impact and community assessment. Use when analyzing just transition, assessing workforce impacts, or evaluating community effects.
tags:
  - analysis
  - sustainable-finance
metadata:
  author: casemark
  practice_areas:
    - ESG
    - Impact Investing
    - Sustainable Finance
  document_types:
    - Analysis Report
  skill_modes:
    - Analysis
---
# Analyzing Just Transition

## When To Use

- Evaluating decarbonization strategies for workforce displacement risks and community economic impacts
- Assessing an investment, fund, or portfolio against just transition principles (ILO Guidelines, Climate Action 100+, GFANZ framework)
- Scoring or benchmarking corporate or sovereign transition plans on social equity dimensions
- Due diligence on transition bonds, sustainability-linked instruments, or climate funds with just transition commitments
- Reviewing community benefit agreements, reskilling programs, or regional economic diversification plans tied to fossil-fuel phase-outs

## Inputs To Gather

- **Transition plan or decarbonization strategy** — corporate net-zero roadmap, sovereign NDC, or fund-level climate policy
- **Workforce data** — employment figures by sector, region, and skill level for affected industries (coal, oil & gas, heavy manufacturing)
- **Community economic profile** — regional GDP dependency on carbon-intensive sectors, tax revenue exposure, demographic data
- **Stakeholder engagement records** — union consultations, community hearings, indigenous-rights assessments
- **Existing commitments** — reskilling budgets, severance packages, regional reinvestment pledges, social bond proceeds allocation
- **Framework alignment target** — specify which standard(s) apply (ILO Just Transition Guidelines, EU Taxonomy social minimum safeguards, GFANZ, Climate Bonds Initiative Just Transition criteria) [VERIFY applicable framework version]

## Workflow

1. **Define scope and boundaries**
   - Identify the entity (company, sovereign, fund) and the specific transition action (plant closure, fuel switching, portfolio decarbonization)
   - Map the geographic regions and labor markets directly and indirectly affected
   - Confirm the just transition framework(s) against which the analysis is benchmarked

2. **Profile workforce exposure**
   - Quantify direct jobs at risk by facility, sector, and timeline (near-term vs. long-term phase-out)
   - Assess indirect and induced employment effects using regional multipliers where available
   - Categorize workforce by transferability of skills — identify roles with high portability to clean-energy sectors vs. roles requiring significant reskilling
   - Flag concentration risk: regions where a single employer or sector accounts for >20% of local employment

3. **Assess community and economic impact**
   - Calculate fiscal dependency — share of local/regional tax revenue tied to carbon-intensive operations
   - Identify critical public services (schools, healthcare) funded by at-risk tax base
   - Evaluate supply-chain ripple effects on local SMEs and service businesses
   - Note any environmental justice overlap — communities with pre-existing pollution burden, low income, or marginalized populations

4. **Evaluate transition plan adequacy**
   - Map stated commitments against ILO or chosen framework pillars: social dialogue, social protection, reskilling, economic diversification, green job creation
   - Score each pillar on specificity (vague pledge vs. funded program with KPIs), timeline, and budget adequacy
   - Check for stakeholder inclusivity — were affected workers, unions, local government, and indigenous groups consulted?
   - Identify gaps: missing reskilling pathways, unfunded severance, absence of regional reinvestment strategy

5. **Benchmark and rate**
   - Compare against peer entities (sector averages, best-in-class examples)
   - Assign a qualitative or quantitative just transition score (e.g., strong / adequate / weak, or numeric scale aligned to the investor's rubric)
   - Highlight material ESG risks if transition plan fails to address workforce/community impacts (reputational risk, regulatory risk, stranded-community risk)

6. **Formulate recommendations**
   - Prioritize gaps by severity and feasibility of remediation
   - Suggest concrete actions: establish worker retraining fund of $X, commit to community reinvestment equivalent to Y% of capex savings, create tripartite oversight committee
   - Identify engagement asks for investors (shareholder resolutions, bondholder covenant enhancements)

## Output

Produce a structured **Just Transition Analysis Report** containing:

- **Executive Summary** — entity, transition action, overall just transition rating, and top-3 findings
- **Workforce Impact Assessment** — quantified job-at-risk figures, skill transferability matrix, concentration risk flags
- **Community Economic Impact** — fiscal dependency metrics, environmental justice overlay, supply-chain effects
- **Transition Plan Scorecard** — pillar-by-pillar evaluation with gap analysis
- **Peer Benchmarking** — comparative positioning table
- **Recommendations and Engagement Priorities** — ranked action items with suggested timelines
- **Data Limitations and Assumptions** — all unverified inputs marked with [VERIFY]

## Quality Checks

- All workforce figures are sourced and timestamped; estimates are clearly labeled as such
- Framework version and jurisdiction are specified — ILO guidelines, EU Taxonomy thresholds, and national regulations vary significantly [VERIFY local labor law requirements and social safeguard standards]
- Community impact analysis accounts for both direct and indirect effects, not just headline job losses
- Stakeholder consultation assessment distinguishes between genuine social dialogue and token engagement
- Recommendations are specific and actionable, not generic calls to "engage stakeholders"
- Environmental justice dimensions are addressed where the affected community has pre-existing vulnerability
- Rating methodology is transparent and consistently applied across comparable analyses
