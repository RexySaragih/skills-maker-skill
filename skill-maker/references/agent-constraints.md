# Agent Constraints — Tier First, QC Always

**Skill:** `skill-maker`. When in doubt, **lower the tier** and run
`qc --ship` — never ship speculative scripts or megadoc skills.

---

## Golden rules

| # | Rule |
|---|------|
| 1 | **Read create-skill baseline** before inventing structure |
| 2 | **Refine** with this skill's layout, tiering, and QC |
| 3 | **Tier before files** — state L0–L3 with rationale before scaffolding |
| 4 | **One job per skill** — split unrelated workflows |
| 5 | **Verbatim user copy** — exact wording stays exact |
| 6 | **Progressive disclosure** — SKILL.md routes; references deepen |
| 7 | **References one level deep from SKILL.md** |
| 8 | **Scripts only when earned** — deterministic, documented, fail-closed |
| 9 | **Final quality gate on every skill** — including generated ones |
| 10 | **`skill-maker qc --ship` before done** |
| 11 | **Never write to** `~/.cursor/skills-cursor/` |
| 12 | **No secrets** in skill files |
| 13 | **No time-bomb docs** |
| 14 | **No Windows-style paths** |
| 15 | **Description = WHAT + WHEN** in third person |
| 16 | **Quiet defaults** — do not force L3 packaging |

---

## What the agent may do

- Infer requirements; use AskQuestion when available
- Choose L0–L3 and explain briefly
- Scaffold, write refs/scripts, upgrade existing skills
- Run `skill-maker` CLI (`doctor`, `scaffold`, `validate`, `qc`)

## What the agent must not do

| Anti-pattern | Why |
|--------------|-----|
| Skip complexity gate | Wrong structure |
| Copy create-skill unchanged as deliverable | Baseline only |
| Add scripts for “future flexibility” | YAGNI |
| Megadoc SKILL.md (>500 lines) | Context bloat |
| Nested reference chains from SKILL.md | Partial reads |
| Vague names (`helper`, `utils`) | Discovery fails |
| First-person descriptions | Wrong injection voice |
| Placeholder / unfinished script stubs | Ships broken skill |
| Skip Final quality gate | Silent defects |
| Claim PASS without running qc/validate | Lies to user |
| Force L3 for every leaf skill | Over-packaging |
| Reference private sample repos as required | Users may lack them |

---

## When to ask the user

Ask if purpose is ambiguous, storage changes paths with no signal, name
collides, or verbatim legal text is incomplete.

Do **not** ask for permission to read create-skill, a full file tree, or
scenario lists for evals.

---

## Reporting

1. Tier + why
2. Paths
3. `qc --ship` verdict
4. Install / usage one-liner
5. Open questions
