# Quality Pipeline — Required End Gate

Every skill authored with skill-maker must end runs with a **Final quality
gate**. This applies to skill-maker itself and to every skill it generates.

---

## Non-negotiable

- Do **not** tell the user “done” until the gate PASSes
- L2+ skills: run the skill’s validate/QC command (fail-closed)
- L0–L1 skills: complete the Quality Progress checklist (+ manual QC file)
- On FAIL: fix → re-run → only then hand off

---

## Canonical Quality Progress block

Embed this (or an equivalent) in every generated `SKILL.md`:

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] Run the skill's validate/QC command (or manual QC checklist for L0)
- [ ] Fix failures and re-run until PASS
- [ ] Hand off: paths, verdict, open questions
```

Use a real section heading so detectors pass:

- `## Final quality gate (required)` or
- a `Quality Progress:` checklist block

Mere prose mentioning “quality gate” does **not** count.

---

## skill-maker authoring pipeline (this skill)

```text
Task Progress:
- [ ] Read create-skill baseline
- [ ] Discovery
- [ ] Complexity gate (L0–L3)
- [ ] Design + collision check
- [ ] Implement (tier-appropriate only)
- [ ] skill-maker validate --skill-dir … --strict
- [ ] skill-maker qc --skill-dir … --ship
- [ ] Hand off
```

Ship command:

```bash
skill-maker qc --skill-dir <path> --ship [--package-root <repo>]
```

`qc --ship` implies strict validate + quality-gate marker check + reminders.

---

## Generated-skill pipelines

| Tier | Final gate |
|------|------------|
| L0 | Quality Progress checklist + `references/qc-checklist.md` if present |
| L1 | Quality Progress + qc-checklist.md |
| L2 | `python3 scripts/validate.py …` or CLI validate, then Quality Progress |
| L3 | Same as L2 + install/README sanity (`skill-maker qc` when authoring) |

---

## Reporting

Always end with:

1. Gate verdict (`PASS` / `FAIL`)
2. Command(s) run
3. Artifact paths
4. Open questions (if any)
