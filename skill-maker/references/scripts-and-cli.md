# Scripts and CLI (L2+)

Add scripts only when complexity tiering says **L2+**. Scripts are for
deterministic work; markdown is for judgment.

---

## When scripts are justified

- Validation / lint of skill outputs or domain artifacts
- Scaffolding identical trees
- Binary or file transforms (images, pdfs, archives)
- Fail-closed gates in a feedback loop
- Token-heavy logic the model would re-implement poorly

## When scripts are NOT justified

- Taste, design, or code review opinions
- One-line shell aliases with no logic
- Wrappers that only call an API the agent can call directly
- “Future” utilities with no current caller

---

## Script contract

Each script must:

1. Be invocable from the skill directory with a documented command
2. Use `argparse` (or equivalent) with `--help`
3. Exit `0` on success, non-zero on failure
4. Print actionable errors to stderr
5. Avoid Windows-style paths
6. Declare deps in repo `requirements.txt` (L3) or in SKILL.md

### Execute vs read

In SKILL.md, state clearly:

```markdown
## Utility scripts

**validate_skill.py** — execute to gate shipping:
`python3 scripts/validate_skill.py --skill-dir ./my-skill --strict`

**prompt-examples.md** — read as reference; do not execute.
```

---

## CLI shape (recommended)

Unified entry:

```text
scripts/cli.py <command> [args]
```

Commands typically:

| Command | Purpose |
|---------|---------|
| `doctor` | Env + self-check |
| `scaffold` | Create tier-appropriate tree |
| `validate` | Structural/contract checks |
| `qc` | Final quality gate (`--ship` for release) |

Non-Python scripts are allowed when the domain requires them — see
[pattern-cookbook.md](pattern-cookbook.md). Still document invoke commands and
keep a fail-closed validate step.

Optional repo wrapper:

```text
bin/<cli-name>  →  forwards to scripts/cli.py
```

Install symlink to `~/.local/bin` from `install.sh` when CLI is first-class.

---

## Implementation tips

- Share helpers in `scripts/common.py`
- Prefer stdlib-only when possible (fewer install failures)
- Never network by default in validate/scaffold
- Keep scripts focused; one primary job each
- Include a `doctor` that checks Python version and importability

---

## Feedback loop pattern

```text
1. Write / edit skill files
2. Run: skill-maker validate --skill-dir … --strict
3. On FAIL → fix → re-run
4. Ship only on PASS
```
