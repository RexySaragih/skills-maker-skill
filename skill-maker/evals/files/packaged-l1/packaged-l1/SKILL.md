---
name: packaged-l1
description: >-
  Review pull requests with severity labels in an installable reference skill.
  Use when reviewing PRs via a packaged L1 skill fixture for skill-maker evals.
disable-model-invocation: true
---

# Packaged L1 Review

**Core principle:** Reference-only skill that ships with install.sh — no scripts.

### Reference loading

| When | Read |
|------|------|
| **Always** | [agent-constraints.md](references/agent-constraints.md), [qc-checklist.md](references/qc-checklist.md) |
| **As needed** | [prompt-examples.md](references/prompt-examples.md) |

## Default workflow

```text
Task Progress:
- [ ] Read the diff
- [ ] File findings by severity
- [ ] Final quality gate
```

## Final quality gate (required)

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] QC checklist complete
- [ ] Fix failures until PASS
- [ ] Hand off: paths, verdict, open questions
```
