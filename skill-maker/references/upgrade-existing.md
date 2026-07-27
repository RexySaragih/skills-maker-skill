# Upgrade / Audit Existing Skills

Use when the user asks to audit, improve, migrate, or “enterprise-ify” an
existing skill — not only greenfield creation.

---

## Upgrade workflow

```text
Upgrade Progress:
- [ ] Locate skill dir (project / ~/.cursor/skills / repo package)
- [ ] Read current SKILL.md + tree
- [ ] Score complexity → target tier (may differ from current layout)
- [ ] Diff gaps vs package-layout + quality-pipeline
- [ ] Migrate files (split megadoc, add refs/scripts/evals as needed)
- [ ] Preserve verbatim user/policy text
- [ ] skill-maker qc --skill-dir … --ship
- [ ] Report before/after tier + paths
```

---

## Common migrations

| From | To | Actions |
|------|----|---------|
| Megadoc SKILL.md | L1 | Extract references; add load table; keep SKILL.md < 500 lines |
| L0 missing gate | L0+ | Add Final quality gate block |
| Ad-hoc scripts in prose | L2 | Move to `scripts/`; document execute-vs-read |
| Single folder shared loosely | L3 | Add README + install.sh (+ bin if CLI) |
| No evals | L1+ | Add `evals/evals.json` (+ fixtures if testable) |

---

## Do not

- Delete working domain rules while restructuring
- Upgrade tier without signals (YAGNI)
- Overwrite user verbatim policy text
- Claim done without `skill-maker qc --ship`
