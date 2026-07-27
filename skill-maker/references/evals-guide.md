# Evals Guide

Evals encode **how to know the skill worked**. Add them for L1+; required for
L2/L3 in this authoring standard.

---

## Layout

```text
<skill>/evals/
├── evals.json
└── files/                 # optional portable fixtures
    └── <fixture-name>/
```

---

## evals.json shape

```json
{
  "skill_name": "my-skill",
  "evals": [
    {
      "id": 1,
      "name": "short-kebab-name",
      "prompt": "What the grading agent is asked to do…",
      "expected_output": "Narrative of a good run…",
      "files": ["evals/files/…"],
      "expectations": [
        "Observable behavior 1",
        "Observable behavior 2"
      ]
    }
  ]
}
```

---

## Writing good expectations

| Good | Bad |
|------|-----|
| “Agent reported tier L1 before writing files” | “Agent did a good job” |
| “SKILL.md contains a Reference loading table” | “Docs are nice” |
| “validate exits 0” | “Should work” |

Expectations should be **gradable** from transcripts + files.

---

## Fixture rules

- Keep fixtures **portable mini cases**, not real private projects
- Pin the prompt to the fixture directory (“do not search outside”)
- Prefer tiny files that still exercise the branch you care about
- No secrets, tokens, or production data

---

## Coverage targets for a new skill

Aim for ≥3 evals covering:

1. Happy path / minimal prompt
2. An edge mode (extend existing, low-signal input, alternate stack)
3. A must-not / constraint (no placeholders, no over-tier scripts, etc.)

---

## Skill-maker meta-evals

When authoring with skill-maker, include evals that check:

- Complexity gate was performed
- Tier matches signals (content vs packaging)
- `qc --ship` PASS
- No writes to `skills-cursor`

## Running evals

```bash
skill-maker evals
```

Runs **mechanical** fixture checks (qc PASS/FAIL on fixtures). Remaining evals
are **agent-only** — grade from transcripts against `expectations` in
`evals.json`. `skill-maker doctor` includes mechanical evals.
