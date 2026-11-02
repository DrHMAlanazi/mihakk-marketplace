---
name: up-legal-mdl-audi-245269aa
description: 'Audits legal AI outputs and workflows for honest compression: unnecessary
  complexity, false simplicity, excessive caveats, hidden uncertainty and poor cost
  per legally acceptable output.'
---

# Mihakk source workflow

First read and apply the Saudi scope and safety protocol in ../instructions/references/council-protocol.md. All original instructions are reproduced below in full. Foreign-law rules are not Saudi authority; do not invoke APIs or remote connectors.

If the workflow needs its supporting files, run the bundled standard-library helper:

```sh
python ../precedent-research/scripts/prepare_library.py --skill up-legal-mdl-audi-245269aa
```

Run the command from this skill directory, replacing the helper path with its installed absolute path when necessary. Use the returned original_skill and resource_base for all relative resource references in the original. The embedded resource container includes every original supporting file; it does not download anything. Without Python, use the full inline instructions and disclose that archived supporting resources cannot be materialized.

Original upstream file, including its complete description and instructions:

---
name: "legal-mdl-audit-ignacio-adrian-lerer"
description: "Audits legal AI outputs and workflows for honest compression: unnecessary complexity, false simplicity, excessive caveats, hidden uncertainty and poor cost per legally acceptable output."
license: agpl-3.0
metadata:
  author: "Ignacio Adrián Lerer"
  license: "agpl-3.0"
  version: "2026-05-31"
---

# Legal MDL Audit

## What this skill does

This skill reviews whether a legal AI answer, prompt, workflow, benchmark result, contract review, memo, compliance report, or agent chain is as simple as it can safely be.

It is inspired by Minimum Description Length: good legal reasoning should explain more with less structure, but never by hiding material uncertainty.

## Audit categories

Classify the material as:

- APPROVE: lean and still legally safe.
- APPROVE WITH CONSTRAINTS: complexity is justified, but reliance needs stated limits.
- REWRITE: the output is too complex, repetitive, expensive, or hard to audit.
- QUARANTINE: the output is falsely simple and hides material uncertainty.

## Checklist

Review:

1. Rules: how many legal propositions are needed?
2. Exceptions: how many carve-outs or qualifications are doing real work?
3. Conditions: what facts, dates, forums, sources or procedural states must hold?
4. Sources: are citations enough, excessive, or missing?
5. Uncertainty: what must remain visible?
6. Workflow cost: how many model/tool/human steps were needed?
7. Output value: did added complexity improve legal acceptability?

## Output format

Return:

1. Verdict.
2. Complexity drivers.
3. Hidden uncertainty or omitted hard cases.
4. What can be simplified.
5. What must not be removed.
6. Safer shorter version, if requested.

## Rules

- Do not reward short answers that erase legal uncertainty.
- Do not reward long answers that add caveats without improving reliance.
- Prefer cost per legally acceptable output over cost per token or API call.
- Preserve source gaps, authority boundaries and human-review gates.
