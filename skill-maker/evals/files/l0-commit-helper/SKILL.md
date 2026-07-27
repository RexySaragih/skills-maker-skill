---
name: l0-commit-helper
description: >-
  Generate Conventional Commit messages from staged git diffs. Use when the
  user asks for a commit message or to summarize staged changes.
disable-model-invocation: true
---

# Commit Helper

**Core principle:** Subject carries the why-shaped change; body only when needed.

## Instructions

1. Read staged diff (`git diff --cached`)
2. Choose type/scope from the diff
3. Write imperative subject ≤50 chars
4. Add a short body only when the motivation is not obvious
5. Run Final quality gate before claiming done

## Format

```text
type(scope): short summary

Optional body explaining why.
```

## Final quality gate (required)

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] Manual QC complete (subject length, imperative mood)
- [ ] Fix failures until PASS
- [ ] Hand off: paths, verdict, open questions
```
