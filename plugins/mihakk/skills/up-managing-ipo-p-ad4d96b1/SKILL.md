---
name: up-managing-ipo-p-ad4d96b1
description: Structures IPO execution with prospectus preparation, pricing analysis,
  and allocation methodology. Use when managing IPO processes, preparing S-1 filings,
  or analyzing IPO pricing.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-managing-ipo-p-ad4d96b1
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: managing-ipo-processes
language: en
description: Structures IPO execution with prospectus preparation, pricing analysis, and allocation methodology. Use when managing IPO processes, preparing S-1 filings, or analyzing IPO pricing.
tags:
  - management
  - investment-banking
metadata:
  author: casemark
  practice_areas:
    - Investment Banking
    - Mergers and Acquisitions
    - Corporate Finance
  document_types:
    - Management Report
  skill_modes:
    - Management
    - Coordination
---
# Managing IPO Processes

Structures IPO execution with prospectus preparation, pricing analysis, and allocation methodology.

## When To Use

- Coordinating an IPO from mandate through listing and stabilization
- Preparing or reviewing S-1/F-1 registration statement drafts and amendments
- Building pricing models for IPO valuation (comparable company, DCF, precedent IPO analysis)
- Designing book-building strategy, allocation methodology, or greenshoe mechanics
- Tracking the IPO timeline across legal, accounting, regulatory, and marketing workstreams
- Preparing management for the roadshow or SEC comment-letter responses

## Inputs To Gather

- **Issuer financials**: Audited financials (3 years), interim periods, pro forma adjustments, MD&A narrative
- **Corporate structure**: Cap table (pre- and post-offering), voting rights, dual-class provisions, lock-up participants
- **Offering parameters**: Target raise size, primary vs. secondary split, directed share program, greenshoe (typically 15%)
- **Comparable set**: Public comps (trading multiples), precedent IPOs in sector (first-day performance, discount to fair value)
- **Regulatory context**: SEC filing history, any outstanding comment letters, FINRA review status, exchange listing standards [VERIFY specific exchange requirements — NYSE vs. NASDAQ]
- **Syndicate structure**: Lead bookrunner(s), co-managers, selling group members, economics split
- **Timeline**: Target pricing date, S-1 confidential submission date, roadshow window, quiet period constraints

## Workflow

1. **Organizational meeting & timeline build**
   - Draft all-parties working group list (issuer, underwriters, issuer's counsel, underwriters' counsel, auditors, transfer agent, printer)
   - Build detailed IPO timeline with critical-path milestones: confidential S-1 submission → SEC comments → public filing → roadshow → pricing → closing
   - Assign responsibility matrix for each deliverable

2. **S-1 registration statement preparation**
   - Draft or review key sections: prospectus summary, risk factors, use of proceeds, capitalization, dilution, MD&A, business description, executive compensation, principal stockholders
   - Coordinate comfort letter scope with auditors; flag any restatement or reaudit triggers
   - Track SEC comment-letter responses with issue-by-issue log and cross-functional ownership
   - Confirm all material contracts are filed as exhibits [VERIFY exhibit list against Regulation S-K Item 601]

3. **Valuation & pricing analysis**
   - Build comparable company analysis using EV/Revenue, EV/EBITDA, P/E for sector-appropriate metrics
   - Analyze precedent IPOs: offer-to-open discount, aftermarket performance (1-day, 30-day, 90-day returns)
   - Model sensitivity table across valuation multiples × share count scenarios to derive price range
   - Prepare preliminary price range memo for filing in the prospectus (typically 20% width)
   - Update pricing waterfall showing gross proceeds, underwriting discount (typically 5–7%), net proceeds to issuer

4. **Roadshow & book-building**
   - Prepare management presentation deck and Q&A briefing document
   - Structure roadshow calendar: anchor investor one-on-ones, group lunches, virtual meetings
   - Monitor order book: track demand by investor type (long-only, hedge fund, retail), geography, and price sensitivity
   - Assess price tension — if book is 10x+ oversubscribed, evaluate upsizing or narrowing/raising the range

5. **Allocation & pricing decision**
   - Recommend allocation methodology: quality of account, long-term holding pattern, sector expertise, order size vs. AUM
   - Model final pricing against last book snapshot; present pricing committee memo to issuer
   - Confirm greenshoe election and stabilization bid parameters
   - Issue final prospectus (424B filing) with definitive price and share count

6. **Post-pricing through closing & stabilization**
   - Monitor aftermarket trading; execute stabilization purchases if price falls below offer price
   - Track greenshoe exercise timeline (30-day option window)
   - Coordinate T+3 closing mechanics: DWAC delivery, fund settlement, fee disbursement across syndicate [VERIFY settlement cycle — T+1 effective for US equities since May 2024]
   - Confirm lock-up agreements and expiration schedule (typically 180 days)

## Output

- **IPO timeline tracker**: Gantt-style critical path with owners, due dates, and status flags
- **Pricing analysis memo**: Comp table, precedent IPO table, sensitivity matrix, recommended price range with rationale
- **Book summary report**: Demand by tier, oversubscription ratio, price sensitivity distribution, recommended allocation
- **S-1 comment-response log**: Issue number, SEC comment, proposed response, responsible party, status
- **Syndicate economics summary**: Gross spread breakdown (management fee, underwriting fee, selling concession), fee allocation by bookrunner/co-manager

## Quality Checks

- Verify all financial data in the S-1 ties back to audited statements and comfort letter coverage
- Confirm dilution table reflects all outstanding options, warrants, RSUs, and convertible instruments on both pre- and post-offering basis
- Cross-check pricing range against at least 5 public comps and 3 precedent IPOs with sourced data
- Validate that lock-up coverage includes all directors, officers, and 5%+ holders
- Ensure use-of-proceeds disclosure is consistent across summary, risk factors, and MD&A sections
- Confirm FINRA filing (corporate financing rule) and exchange listing application are on timeline [VERIFY FINRA Rule 5110 requirements for underwriting compensation]
- Flag any selling stockholder concentration above 10% of the offering for additional disclosure review
