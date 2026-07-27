# Package Layout Contracts

Layouts scale with tier. Create **only** the directories the tier needs.

---

## L0 — Leaf skill

```text
<skill-name>/
└── SKILL.md
```

Personal/project install: copy or symlink this folder into the skills root.

---

## L1 — References skill

```text
<skill-name>/
├── SKILL.md
├── references/
│   ├── agent-constraints.md      # recommended
│   ├── <domain>-*.md
│   └── prompt-examples.md        # recommended
└── evals/                        # recommended
    ├── evals.json
    └── files/                    # optional fixtures
```

---

## L2 — Scripts skill

```text
<skill-name>/
├── SKILL.md
├── references/
├── scripts/
│   ├── cli.py                    # optional unified entry
│   ├── validate_*.py             # or domain scripts
│   └── ...
└── evals/
    ├── evals.json
    └── files/
```

Document in SKILL.md whether agents **execute** or **read** each script.

---

## Packaging (`+pkg`) — orthogonal to content

Content may be L0, L1, or L2. Packaging adds repo root files:

```text
<repo>/
├── README.md
├── install.sh
├── requirements.txt              # if Python deps
├── bin/<cli-name>                # optional PATH wrapper
└── <skill-name>/
    ├── SKILL.md
    ├── references/               # if content L1+
    ├── scripts/                  # only if content L2
    └── evals/                    # if content L1+
```

Examples: `L1+pkg` (no scripts), `L2+pkg` (scripts + install).  
Scaffold: `--tier L1 --package` or `--tier L3` (L2+pkg).

`install.sh` should support at least:

- default: symlink/copy into `~/.cursor/skills`
- `--copy`
- optional: `--claude`, `--codex`, `--kiro` (or document why not)
- `--help`

CLI wrapper in `bin/` should resolve the skill's `scripts/cli.py` relative to
the repo, not a hard-coded machine path.

---

## Required files by tier

| File | L0 | L1 | L2 | +pkg |
|------|----|----|----|-----|
| `SKILL.md` | ✓ | ✓ | ✓ | ✓ |
| `references/` | | ✓ | ✓ | if content L1+ |
| `evals/evals.json` | | ✓ | ✓ | if content L1+ |
| `scripts/` | | | ✓ | only if content L2 |
| repo `README.md` | | | | ✓ |
| repo `install.sh` | | | | ✓ |
| repo `bin/` | | | | when CLI is first-class |

---

## Naming

| Item | Rule |
|------|------|
| Skill folder / `name` | `lowercase-hyphen`, ≤64, specific |
| References | `kebab-case.md`, verb or topic (`qc-checklist.md`) |
| Scripts | `snake_case.py` / `.sh`; verbs (`validate_skill.py`) |
| CLI | short, unique, matches skill brand when possible |

---

## SKILL.md structural contract (all tiers)

Frontmatter:

```yaml
---
name: skill-name
description: >-
  Third-person WHAT + WHEN with trigger terms.
disable-model-invocation: true   # prefer explicit true
---
```

Body (recommended order):

1. Title + one-line job
2. Core principle
3. **Reference loading** table (L1+)
4. Quiet defaults (if applicable)
5. Default workflow / checklist
6. Evidence / golden rules summary
7. **Final quality gate** (required — all tiers)
8. Links to references (one level from SKILL.md)

---

## Progressive file budget

| File | Soft budget |
|------|-------------|
| `SKILL.md` | < 500 lines (hard expectation) |
| Each reference | < 400 lines; split if larger |
| Script module | focused; extract `common.py` when shared |
