# QC Checklist — Ship Gate

Prefer `skill-maker qc --skill-dir <path> --ship` for mechanical checks; use
this list for judgment.

---

## Mechanical (`qc --ship`)

- [ ] `SKILL.md` has `name`, `description`, `disable-model-invocation`
- [ ] `name` charset + folder match
- [ ] Description third person + WHEN triggers
- [ ] Core principle present
- [ ] **Final quality gate** present
- [ ] `SKILL.md` < 500 lines
- [ ] Linked references exist (fenced examples ignored)
- [ ] Tier-appropriate paths present
- [ ] No Windows-style paths
- [ ] No secret heuristics hits
- [ ] `evals/evals.json` when L1+ (strict)
- [ ] L3: README + `install.sh` with `set -euo pipefail`

## Authoring quality

- [ ] Complexity tier reported with rationale
- [ ] Generated skill includes its own Final quality gate
- [ ] Consistent terminology
- [ ] Verbatim user copy preserved
- [ ] No unfinished script stubs
- [ ] Name collision checked

## Scripts (L2+)

- [ ] Documented execute-vs-read
- [ ] Failures exit non-zero
- [ ] Feedback loop in SKILL.md

## Package (L3)

- [ ] README install/usage correct
- [ ] `install.sh --help` works
- [ ] `--project` / multi-target documented when relevant

## Final report

- [ ] Tier + why
- [ ] Paths
- [ ] `qc --ship` PASS
- [ ] Example invocation
