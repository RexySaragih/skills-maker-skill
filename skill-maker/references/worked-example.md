# Worked Example — L1+pkg Code Review Skill

End-to-end authoring walkthrough (condensed).

---

## User ask

```text
@skill-maker
Make a skill for PR code review with severity labels. Teammates should install it.
```

## Agent reasoning

1. Baseline: read create-skill
2. Discovery: review workflow; installable → **package**; no deterministic transforms
3. **Content L1** (references + evals). **Packaged yes** → label **`L1+pkg`**
4. Name: `code-review`
5. Scaffold:

```bash
skill-maker scaffold --name code-review --tier L1 --package --out ./code-review-skills
```

Layout:

```text
code-review-skills/
├── README.md
├── install.sh
└── code-review/
    ├── SKILL.md          # includes Final quality gate
    ├── references/
    └── evals/
```

No `scripts/` — packaging does not require scripts.

6. QC:

```bash
skill-maker qc --skill-dir ./code-review-skills/code-review --ship \
  --package-root ./code-review-skills --expect-tier L3
# expect-tier L3 means packaged=yes; content may be L1
# or: --expect-tier L1  (matches content; packaging still checked via package-root)
```

7. Hand off: `L1+pkg`, paths, `./install.sh`, example `@code-review review this diff`

---

## Minimal L0 contrast

Ask: “leaf skill for commit subjects only, just for me”

→ Content **L0**, not packaged, path `~/.cursor/skills/commit-msg/`, Final quality
gate, then `skill-maker qc --ship`.

---

## L2+pkg contrast

Ask: “fail-closed validate + CLI + share with team”

→ `--tier L3` (content L2 + package) or `--tier L2 --package`.
