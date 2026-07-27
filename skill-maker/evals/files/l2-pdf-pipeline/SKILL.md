---
name: l2-pdf-pipeline
description: >-
  Extract and validate PDF text artifacts with a fail-closed local validate
  step. Use when the user asks to process PDFs through a skill pipeline or
  mentions pdf validate/scaffold workflows.
disable-model-invocation: true
---

# PDF Pipeline

**Core principle:** Generate reviewable extracts; ship only after validate PASS.

### Reference loading

| When | Read |
|------|------|
| **Always** | [agent-constraints.md](references/agent-constraints.md), [qc-checklist.md](references/qc-checklist.md) |
| **As needed** | [prompt-examples.md](references/prompt-examples.md) |

**CLI:** `python3 scripts/cli.py validate --path <artifact>`

## Default workflow

```text
Task Progress:
- [ ] Collect PDF inputs
- [ ] Produce extract artifacts
- [ ] python3 scripts/validate.py --path …
- [ ] Final quality gate (must PASS)
```

## Utility scripts

**validate.py** — execute as the ship gate:

```bash
python3 scripts/validate.py --path ./out
```

## Final quality gate (required)

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] validate.py PASS
- [ ] Fix failures and re-run until PASS
- [ ] Hand off: paths, verdict, open questions
```
