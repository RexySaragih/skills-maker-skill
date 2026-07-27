# Pattern Cookbook

Use the smallest pattern that fits. Combine freely.

---

## Template pattern

Fixed output skeleton (reports, commits, review format). Put the canonical
template in `references/output-template.md` for L1+; keep a short pointer in
SKILL.md.

## Examples pattern

When quality depends on seeing input→output pairs, add
`references/prompt-examples.md` with 3–6 concrete prompts.

## Workflow pattern

Multi-step jobs get a copy-paste checklist in SKILL.md (`Task Progress`).

## Conditional workflow

Stack/mode forks:

```markdown
1. Detect mode:
   **NestJS?** → nestjs-patterns.md
   **Express?** → express-patterns.md
```

## Feedback loop (required for L2+)

```markdown
1. Produce artifacts
2. Run validate/QC
3. On FAIL → fix → re-run
4. Ship only on PASS
```

## Quality pipeline (required for all tiers)

See [quality-pipeline.md](quality-pipeline.md). Every skill ends with a Final
quality gate — judgment skills use checklists; script skills use fail-closed
commands plus the checklist.

## Degrees of freedom

| Freedom | Form |
|---------|------|
| High | Principles + checklist |
| Medium | Templates |
| Low | Scripts + validate |

## Non-Python scripts

Prefer Python 3.9+ stdlib for portability. When the domain is clearly
shell/Node/etc.:

- Put executables under `scripts/` with shebang
- Document the exact command in SKILL.md
- Still provide a fail-closed validate step
- Declare runtime deps in README / requirements file
