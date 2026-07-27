# Multi-Skill Packages & Project Install

---

## Repo with multiple skills

```text
my-skills/
├── README.md
├── install.sh          # SKILLS=(skill-a skill-b)
├── bin/                # optional CLIs
├── skill-a/
│   └── SKILL.md
└── skill-b/
    └── SKILL.md
```

`install.sh` should loop `SKILLS=(…)` and link/copy each folder. Keep a skill
table in README.

One job per skill folder — do not merge unrelated workflows into one SKILL.md.

---

## Storage targets

| Target | Path | When |
|--------|------|------|
| Personal | `~/.cursor/skills/<name>/` | User-only, all projects |
| Project | `<repo>/.cursor/skills/<name>/` | Shared with repo collaborators |
| Package | `<repo>/<name>/` + `install.sh` | Distributable L3 |

### Project install

```bash
./install.sh --project    # copies into ./.cursor/skills
# or manually:
mkdir -p .cursor/skills && cp -R ./my-skill .cursor/skills/
```

Quiet default for skill-maker authoring:

- Vague “make a skill” + no share intent → personal **or** single skill folder
  in the current workspace (state which)
- “Ship / share / installable” → L3 package
- “Commit into this app” → `.cursor/skills/`

Do **not** force L3 packaging for every leaf skill.

---

## Claude / Codex notes

- `--claude` / `--codex` copy into that product’s skills root
- Optional `.skill` zip packaging is product-specific; if you publish a
  `.skill` archive, document the exact pack command in README. Directory copy
  is the default supported by this skill’s `install.sh`.
