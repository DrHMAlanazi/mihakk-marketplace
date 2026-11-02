---
name: up-managing-opera-fd4cd640
description: Structures operating partner involvement with portfolio company assignment,
  initiative tracking, and impact measurement. Use when coordinating operating partners,
  tracking operational initiatives, or measuring portfolio support impact.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-managing-opera-fd4cd640
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: managing-operating-partner-engagement
language: en
description: Structures operating partner involvement with portfolio company assignment, initiative tracking, and impact measurement. Use when coordinating operating partners, tracking operational initiatives, or measuring portfolio support impact.
tags:
  - management
  - private-equity
  - portfolio
metadata:
  author: casemark
  practice_areas:
    - Private Equity
    - Leveraged Buyouts
    - Growth Equity
  document_types:
    - Management Report
  skill_modes:
    - Management
    - Coordination
---
# Managing Operating Partner Engagement

Structures operating partner involvement with portfolio company assignment, initiative tracking, and impact measurement.

## When To Use

- Assigning operating partners to new portfolio companies post-close or during a transition
- Building or updating an initiative tracker that maps operating partner activities to value-creation plans
- Preparing quarterly operating partner impact reports for the investment committee
- Evaluating whether an operating partner's engagement model (embedded vs. advisory) should change
- Reconciling operating partner time allocation across multiple portfolio companies

## Inputs To Gather

- **Portfolio company roster** — current companies, investment vintage, sector, and assigned deal team leads
- **Operating partner profiles** — functional expertise (commercial, operations, finance, technology, talent), sector depth, current allocation (% of time by portfolio company)
- **Value-creation plans (VCPs)** — board-approved initiative lists with target KPIs, timelines, and owners
- **Initiative status data** — progress against milestones, blockers, revised timelines, and realized vs. projected impact
- **Time and expense logs** — operating partner hours billed or allocated per company per quarter
- **Management feedback** — portfolio company CEO/CFO assessments of operating partner effectiveness (qualitative and scored)

## Workflow

1. **Map assignments** — For each portfolio company, confirm the assigned operating partner(s), their functional role, and the governance cadence (e.g., weekly stand-up, monthly steering committee, quarterly board attendance). Flag any company without a designated operating partner or with an overloaded partner (>3 active assignments).

2. **Align to value-creation plan** — Link each operating partner initiative to a specific VCP workstream and its target KPI. Confirm that every high-priority VCP initiative has an operating partner owner. Identify orphaned initiatives (no OP assigned) and redundant coverage (multiple OPs on the same workstream without clear lane separation).

3. **Build the initiative tracker** — For each initiative, capture:
   - Initiative name and VCP workstream
   - Operating partner owner
   - Status (not started / in progress / complete / stalled)
   - Key milestones with target and actual dates
   - Quantified impact target (e.g., $2M EBITDA uplift, 200 bps margin improvement)
   - Realized impact to date with supporting evidence
   - Blockers and escalation flags

4. **Score engagement effectiveness** — Apply a consistent rating framework:
   - **Impact delivery** — % of initiative targets achieved or on track
   - **Management alignment** — CEO/CFO satisfaction score (1–5) and qualitative themes
   - **Time efficiency** — hours invested relative to impact delivered
   - **Knowledge transfer** — evidence that capabilities are being built in-house, not just executed by the OP

5. **Identify rebalancing needs** — Flag situations requiring assignment changes:
   - Operating partner spread too thin (utilization >80% across portfolio)
   - Skill mismatch (e.g., commercial OP on a cost-restructuring initiative)
   - Portfolio company entering a new phase (e.g., shifting from organic growth to bolt-on integration) requiring different expertise
   - Persistent low management-alignment scores

6. **Compile reporting output** — Produce a consolidated engagement summary for the investment committee or fund leadership, organized by portfolio company, with drill-down by operating partner.

## Output

The deliverable is an **Operating Partner Engagement Report** containing:

- **Assignment matrix** — table of portfolio companies × operating partners with role, allocation %, and governance cadence
- **Initiative tracker summary** — aggregated status (on track / at risk / off track) with impact realized vs. target
- **Effectiveness scorecard** — per-OP and per-company ratings across the four scoring dimensions
- **Rebalancing recommendations** — specific reassignment or scope changes with rationale
- **Quarterly trend view** — comparison to prior period on initiative completion rate, impact delivery, and management satisfaction

## Quality Checks

- Every VCP high-priority initiative is mapped to exactly one operating partner owner
- Impact figures tie to portfolio company financials or operational data — mark any unverified figure with [VERIFY]
- Time allocation percentages across all assignments sum to ≤100% per operating partner
- Management feedback is sourced from named respondents, not inferred — flag missing feedback as a gap
- Rebalancing recommendations include both the proposed change and the expected effect on initiative coverage
- [VERIFY] that any fund-level reporting obligations (e.g., LP advisory committee disclosures on OP fees vs. fund expenses) are addressed per the fund's LPA terms
