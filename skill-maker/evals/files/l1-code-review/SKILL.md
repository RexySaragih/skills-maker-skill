---
name: l1-code-review
description: >-
  Review pull requests for correctness, security, and maintainability. Use when
  reviewing PRs, examining diffs, or when the user asks for a code review.
disable-model-invocation: true
---

# Code Review

**Core principle:** Prefer line-tied findings over generic advice.

### Reference loading

| When | Read |
|------|------|
| **Always** | [agent-constraints.md](references/agent-constraints.md), [qc-checklist.md](references/qc-checklist.md) |
| **As needed** | [prompt-examples.md](references/prompt-examples.md) |

## Default workflow

```text
Task Progress:
- [ ] Read the diff
- [ ] Check correctness, security, tests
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

## Additional resources

- Constraints: [agent-constraints.md](references/agent-constraints.md)
