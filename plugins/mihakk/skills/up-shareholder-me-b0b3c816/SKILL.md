---
name: up-shareholder-me-b0b3c816
description: Generates structured, record-quality summaries of shareholder meetings
  from minutes, transcripts, and related materials. Triggers when the user provides
  shareholder meeting documents and requests a summary, minute-book entry, or governance
  record covering metadata, resolutions, voting outcomes, and dissents.
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-shareholder-me-b0b3c816
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: shareholder-meeting-summary
language: en
description: Generates structured, record-quality summaries of shareholder meetings from minutes, transcripts, and related materials. Triggers when the user provides shareholder meeting documents and requests a summary, minute-book entry, or governance record covering metadata, resolutions, voting outcomes, and dissents.
tags:
  - corporate
  - summarization
  - summary
---

# Shareholder Meeting Summary

Produces a structured summary of a shareholder meeting suitable for minute books, SEC filings, and governance compliance.

## Prerequisites

1. **Meeting materials** — minutes, transcripts, recordings, presentation decks, or correspondence
2. **Corporate context** — company legal name, jurisdiction, relevant bylaw provisions (quorum and voting thresholds)

## Quick Start

1. Collect all meeting materials and corporate context.
2. Extract meeting metadata and build the attendance table.
3. Summarize each agenda item with resolution text and voting results.
4. Document any dissents, appraisal rights, or procedural irregularities.
5. Record closing business and adjournment time.

## Output Structure

### 1. Meeting Metadata

| Field | Content |
|---|---|
| Corporation | Full legal name |
| Meeting type | Annual / Special (state purpose if special) |
| Date & time | Start and adjournment times |
| Location | Physical address or virtual platform |
| Presiding officer | Name and title |
| Secretary / recorder | Name and title |
| Quorum | Present shares vs. required threshold; determination method |

Attendance table:

| Name | Role | Shares Represented | Present / Proxy |
|---|---|---|---|

### 2. Agenda Items

For each item, in sequence:

- **Item number and title**
- **Substance** — what was proposed or presented
- **Material discussion** — key arguments for/against (factual only)
- **Management recommendation** (if shareholder proposal)
- **Resolution text** — full operative language for adopted resolutions
- **Voting results:**

| For | Against | Abstain | Broker Non-Votes | Method | Result |
|---|---|---|---|---|---|

### 3. Special Documentation

Capture if present:

- Dissenting shareholder statements (verbatim or detailed summary)
- Exercise of appraisal rights
- Demands for record inspection
- Fiduciary duty concerns raised
- Procedural irregularities or challenges
- Contested elections

### 4. Closing

- Other business conducted
- Announcements (future meetings, corporate actions)
- Time of adjournment

## Pitfalls and Checks

- **Neutral tone** — document what was said and decided; never editorialize unless the official minutes use specific language
- **Vote precision** — verify all counts and percentages; attribute each tally to its specific resolution
- **Flag gaps** — if materials omit vote counts or details, note the limitation explicitly rather than assuming
- **High-scrutiny items** — apply extra care to mergers, charter/bylaw amendments, director elections, executive compensation, and related-party transactions
- **No editorial commentary** — report irregularities and objections objectively
- **Consistent format** — use tabular presentation for all voting results
