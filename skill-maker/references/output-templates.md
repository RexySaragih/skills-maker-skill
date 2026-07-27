# Output Templates by Tier

Use these skeletons when implementing. Delete unused sections; do not leave
placeholder stubs. Every tier includes a **Final quality gate**.

---

## L0 — SKILL.md only

```markdown
---
name: commit-msg
description: >-
  Generate Conventional Commit messages from staged diffs. Use when the user
  asks for a commit message or to summarize staged changes.
disable-model-invocation: true
---

# Commit Message Helper

**Core principle:** Subject carries the change; body only when the why is unclear.

## Instructions

1. Read staged diff
2. Draft subject ≤50 chars, imperative mood
3. Add body only when needed
4. Run Final quality gate before claiming done

## Format

    type(scope): short summary

    Optional body explaining why.

## Final quality gate (required)

    Quality Progress:
    - [ ] Deliverables exist at stated paths
    - [ ] Constraints / must-not rules respected
    - [ ] Manual QC checklist complete
    - [ ] Fix failures until PASS
    - [ ] Hand off: paths, verdict, open questions
```

---

## L1 — With references

Frontmatter + core principle + Reference loading table + workflow, then:

```markdown
### Reference loading

| When | Read |
|------|------|
| **Always** | agent-constraints.md, qc-checklist.md |
| **As needed** | prompt-examples.md |
```

(Use real relative links like `references/agent-constraints.md` from SKILL.md.)

Include **Final quality gate** before handoff.

---

## L2 — Scripts + references

SKILL.md must include CLI/utility scripts **and** Final quality gate:

```bash
python3 scripts/validate.py --path ./out
```

Feedback loop: produce → validate → fix → PASS → hand off.

---

## L3 — Repo package extras

Root `README.md` + `install.sh` (support `--copy`, `--project`, `--claude`,
`--codex` when relevant). Skill folder still follows L1 or L2 content rules.
See install-packaging.md.

---

## Frontmatter defaults

| Field | Default |
|-------|---------|
| `disable-model-invocation` | `true` (explicit) |
| `name` | folder name, kebab-case |
| `description` | folded `>-` when multi-line |
