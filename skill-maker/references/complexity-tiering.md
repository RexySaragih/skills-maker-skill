# Complexity Tiering — Content vs Packaging

Assign tiers **before** creating files. Prefer the **lowest content tier** that
stays reliable. Packaging is **orthogonal** — it does not imply scripts.

---

## Two axes

| Axis | Values | Meaning |
|------|--------|---------|
| **Content** | L0 / L1 / L2 | What lives inside `<skill>/` |
| **Packaging** | no / yes (`+pkg`) | Repo has `install.sh` (+ usually README) |

Labels:

| Label | Meaning |
|-------|---------|
| `L0` | Leaf SKILL.md only |
| `L1` | + `references/` (+ evals) |
| `L2` | + `scripts/` |
| `L1+pkg` | L1 content + installable package root |
| `L2+pkg` | L2 content + installable package root |
| `L3` (shorthand) | **packaged=yes** (any content) — use in `--expect-tier L3` |

`--tier L3` in scaffold means **content L2 + package** (scripts included).  
For installable reference skills: `--tier L1 --package` → `L1+pkg`.

---

## Content tier definitions

| Content | Artifacts | Typical skills |
|---------|-----------|----------------|
| **L0** | `SKILL.md` only | Commit format, short checklist |
| **L1** | + `references/` + `evals/` | Multi-step workflows, patterns |
| **L2** | + `scripts/` (+ CLI) | Validate/convert/pack; fail-closed gates |

## Packaging

Add when users need install across machines/products:

- `README.md`
- `install.sh` (`--copy`, `--project`, `--claude`, `--codex`, …)
- optional `bin/`, `requirements.txt`

Packaging **does not** require `scripts/`.

---

## Scoring checklist

### Signals for content L1+

- [ ] Workflow has ≥4 ordered steps or a checklist
- [ ] Multiple mutually exclusive modes/stacks
- [ ] Strict output template
- [ ] Non-obvious constraints / anti-patterns
- [ ] Material would push `SKILL.md` over ~200 lines if inlined

**≥2 yes → at least L1**

### Signals for content L2+

- [ ] Identical transform every run
- [ ] Ad-hoc generated code would be fragile
- [ ] Fail-closed machine-readable errors
- [ ] Bytes/files must not be invented by the model
- [ ] Edit → validate → fix loop

**≥2 yes → at least L2**

### Signals for packaging (`+pkg`)

- [ ] Install across Cursor / Claude / Codex / teammates
- [ ] Shared as a repo, not a pasted file
- [ ] First-class CLI on PATH (optional)
- [ ] Declared runtime deps (if any)

**≥2 yes → package** (keep content tier from above — do **not** force L2)

---

## Decision matrix (quick)

| User ask | Result |
|----------|--------|
| “PR comment style, just for me” | `L0` |
| “NestJS BDD patterns + templates” | `L1` |
| “Teammates should install the review skill” | `L1+pkg` |
| “Validate/scaffold X fail-closed” | `L2` or `L2+pkg` |
| “Ship CLI + install.sh + scripts” | `L2+pkg` (scaffold `--tier L3`) |

---

## Explicit non-goals

| Tier | Do **not** add |
|------|----------------|
| L0 | `references/`, `scripts/`, packaging |
| L1 | Scripts “just in case” |
| L2 | Unused CLI; unused deps |
| +pkg | Empty `scripts/` only to “look like L3” |

---

## Reporting format (required)

```text
Tier: L1+pkg — reference workflow; teammates install via install.sh; no scripts.
```

or:

```text
Content: L1 | Packaged: yes — …
```
