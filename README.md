# Skill Maker Skills

Installable agent skills for **enterprise-grade Cursor skill authoring**.

Start from Cursor's create-skill baseline, then refine with complexity tiering
(markdown-only → references → scripts/CLI → installable packages), progressive
disclosure, evals, and a mandatory **Final quality gate** (`skill-maker qc --ship`).

| Skill | Use for |
|-------|---------|
| `skill-maker` | Author, scaffold, validate, and QC Cursor Agent Skills |

### Core philosophy

> **Baseline, then refine.**  
> **Tier before files.**  
> **Quality gate before done.**

- Complexity gate assigns **L0–L3** before scaffolding
- Prefer the **lowest** tier that stays reliable
- Every generated skill includes a **Final quality gate**
- Scripts only for deterministic, fail-closed work

**Agent constraints:** [skill-maker/references/agent-constraints.md](skill-maker/references/agent-constraints.md)

---

## Install

```bash
cd /path/to/skill-maker-skills
chmod +x install.sh bin/skill-maker
./install.sh          # skill → ~/.cursor/skills + CLI → ~/.local/bin/skill-maker
./install.sh --copy
./install.sh --project
./install.sh --claude
./install.sh --codex
./install.sh --no-bin # skill only
```

Ensure `~/.local/bin` is on your `PATH`. Python 3.9+ (stdlib only).

---

## CLI

```bash
skill-maker doctor
skill-maker scaffold --name my-skill --tier L1 --out ./my-skill
skill-maker validate --skill-dir ./my-skill --strict
skill-maker qc --skill-dir ./my-skill --ship
skill-maker qc --skill-dir ./skill-maker --ship --package-root .
skill-maker evals          # mechanical fixture checks
```

Fallback:

```bash
python3 skill-maker/scripts/cli.py doctor
```

---

## Usage (agent)

```text
@skill-maker
Make a skill for writing Conventional Commit messages from git diffs
```

The agent should read create-skill, assign a tier, implement only that tier,
embed a Final quality gate, run `skill-maker qc --ship`, then hand off.

More: [skill-maker/references/prompt-examples.md](skill-maker/references/prompt-examples.md) ·
[worked-example.md](skill-maker/references/worked-example.md)

---

## Directory layout

```text
skill-maker-skills/
├── README.md
├── LICENSE
├── install.sh
├── bin/skill-maker
└── skill-maker/
    ├── SKILL.md
    ├── references/          # tiering, quality pipeline, upgrade, security, …
    ├── scripts/             # doctor, scaffold, validate, qc, cli
    └── evals/
        ├── evals.json
        └── files/           # L0/L1/L2 + negative fixtures
```

---

## Evals

See [skill-maker/evals/evals.json](skill-maker/evals/evals.json). Includes
happy paths, L3 packaging, over-tier negative, missing-gate FAIL fixture, and
upgrade flow.

---

## Complexity tiers (quick)

| Label | Ship |
|-------|------|
| **L0** | `SKILL.md` + Final quality gate |
| **L1** | + `references/` + evals |
| **L2** | + `scripts/` + validate loop |
| **L1+pkg / L2+pkg** | content tier + `README` / `install.sh` (scripts only if L2) |

See [VERSION](VERSION) / [CHANGELOG.md](CHANGELOG.md).

---

## Non-goals

- Replacing Cursor's built-in create-skill path (this **refines** it)
- Forcing scripts or L3 packaging onto every skill
- Hosted skill marketplaces / SaaS
- Writing into `~/.cursor/skills-cursor/`
