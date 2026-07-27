# Install and Packaging (L3)

L3 skills ship as a **repo package** users can install into agent skill roots.

---

## Minimum package files

| File | Role |
|------|------|
| `README.md` | Philosophy, install, usage, layout, evals |
| `install.sh` | Idempotent install to skill directories |
| `<skill>/SKILL.md` | Agent entry |
| optional `bin/` | CLI on PATH |
| optional `requirements.txt` | Python deps |

---

## install.sh expectations

```bash
./install.sh          # default → ~/.cursor/skills (symlink)
./install.sh --copy   # copy instead of symlink
./install.sh --help
```

Recommended extras (when relevant):

- `--project` → `./.cursor/skills` (repo-local)
- `--claude` → `~/.claude/skills`
- `--codex` → `~/.agents/skills`
- `--kiro` → `~/.kiro/skills`
- `--no-bin` → skip CLI install

Directory copy is the default for Claude/Codex. Optional `.skill` archives are
product-specific — if you publish one, document the exact pack command in
README; do not require it for install.

Implementation rules:

- `set -euo pipefail`
- Resolve `SCRIPT_DIR` from BASH_SOURCE
- Replace existing symlink/copy cleanly
- Print where the skill landed
- Remind user to restart agent / new chat

---

## Storage targets

| Target | Path |
|--------|------|
| Cursor | `~/.cursor/skills/<name>` |
| Project-local | `<repo>/.cursor/skills/<name>` |
| Claude | `~/.claude/skills/<name>` (or `.skill` package if you publish one) |
| Codex | `~/.agents/skills/<name>` |

**Never** install into `~/.cursor/skills-cursor/`.

---

## README sections (recommended order)

1. One-line pitch + skill table
2. Core philosophy (short)
3. Install
4. Usage (`@skill` examples)
5. Directory layout
6. Evals
7. Non-goals (optional)

---

## Personal vs project vs package

| User intent | Deliver |
|-------------|---------|
| “Just for me” | L0–L2 into `~/.cursor/skills/` |
| “Commit to this app repo” | `.cursor/skills/<name>/` |
| “Share / publish” | L3 repo with `install.sh` |

Default for skill-maker: **L3-capable package** when the skill itself is L2+,
else the smallest tier that fits.
