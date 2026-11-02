---
name: up-license-agreem-6b33aa44
description: 'Produces a structured U.S. IP license agreement summary covering parties,
  grant scope, exclusivity, territory, financial terms, restrictions, IP management,
  risk allocation, and termination. Use when summarizing IP license agreements, extracting
  deal terms, or flagging licensing risks. Trigger keywords: license agreement, IP
  license, royalty, exclusivity, field of use, sublicense, audit, termination.'
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-license-agreem-6b33aa44
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: license-agreement-summary
language: en
description: >-
  Produces a structured U.S. IP license agreement summary covering parties,
  grant scope, exclusivity, territory, financial terms, restrictions, IP
  management, risk allocation, and termination. Use when summarizing IP
  license agreements, extracting deal terms, or flagging licensing risks.
  Trigger keywords: license agreement, IP license, royalty, exclusivity,
  field of use, sublicense, audit, termination.
tags:
  - agreement
  - summarization
  - summary
  - transactional
---

# IP License Agreement Summary

Produce a concise, decision-ready summary of the license deal and its risks.

## Prerequisites

1. Complete, executed agreement and all exhibits/schedules.
2. Amendments, side letters, or addenda.
3. Referenced policies or incorporated documents.
4. Definitions section or list of key defined terms.
5. Business context if available (product, market, commercialization plan).

## Output Structure / Process

1. **Deal Snapshot**

   Mark missing terms `Not specified`.

   | Item | Summary |
   | --- | --- |
   | Licensor | |
   | Licensee | |
   | Effective Date | |
   | Agreement Term | |
   | Renewal | |
   | Territory | |
   | Field of Use | |
   | Exclusivity | |
   | Licensed IP | |
   | Grant Scope | |
   | Sublicensing | |
   | Assignment / Change of Control | |
   | Governing Law | |
   | Dispute Resolution | |
   | Confidentiality | |
   | Notice Method | |

2. **Licensed IP Details**

   List each IP type, identifiers, ownership, and retained rights.

   | IP Type | Identifier / Description | Owner | Notes |
   | --- | --- | --- | --- |
   | Patents | | | |
   | Trademarks | | | |
   | Copyright | | | |
   | Trade Secrets | | | |
   | Know-How / Data | | | |

3. **Financial Terms**

   | Item | Summary |
   | --- | --- |
   | Upfront Fee | |
   | Running Royalty Rate | |
   | Royalty Base | |
   | Minimum Royalties | |
   | Milestones | |
   | Equity / Other Consideration | |
   | Reporting Frequency | |
   | Payment Timing | |
   | Audit Rights | |
   | Royalty Adjustments | |
   | Taxes / Withholding | |
   | Currency | |

4. **Performance Obligations**

   | Party | Obligations | Deadlines / Metrics |
   | --- | --- | --- |
   | Licensee | | |
   | Licensor | | |

5. **Restrictions and Use Limits**

   Include non-competes, field carve-outs, and no-challenge clauses.

   | Restriction | Applies To | Notes |
   | --- | --- | --- |
   | | | |

6. **IP Management and Enforcement**

   | Topic | Summary |
   | --- | --- |
   | Prosecution / Maintenance | |
   | Enforcement Rights | |
   | Defense of Infringement Claims | |
   | Improvements / Derivatives | |
   | Ownership of Improvements | |
   | Marking / Quality Control | |

7. **Risk Allocation**

   | Topic | Summary |
   | --- | --- |
   | Warranties | |
   | Disclaimers | |
   | Indemnities | |
   | Liability Cap | |
   | Exclusions from Cap | |
   | Insurance | |

8. **Termination and Effects**

   | Item | Summary |
   | --- | --- |
   | Termination for Breach | |
   | Termination for Convenience | |
   | Termination on Insolvency | |
   | Termination on Change of Control | |
   | Cure Periods | |
   | Wind-Down / Sell-Off | |
   | Sublicense Survival | |
   | Survival Clauses | |

9. **Key Dates and Notices**

   | Event | Date / Timing | Notice Requirement |
   | --- | --- | --- |
   | Renewal Deadline | | |
   | Milestone Dates | | |
   | Reporting Deadlines | | |
   | Cure Deadlines | | |

10. **Risk Flags and Ambiguities**

    Assign `High`, `Medium`, or `Low` severity.

    | Risk / Ambiguity | Severity | Why It Matters |
    | --- | --- | --- |
    | | | |

## Guidelines

- Prioritize contract language over assumptions; mark missing terms `Not specified`.
- Quote defined terms exactly; do not paraphrase scope or exclusivity.
- Flag unusual clauses: MFN, grant-back, no-challenge, broad audit rights, termination at will.
- Call out inconsistencies between exhibits and the main body.
- Assume U.S. context unless the agreement specifies otherwise.
- Do not provide legal advice; summarize and flag issues only.
