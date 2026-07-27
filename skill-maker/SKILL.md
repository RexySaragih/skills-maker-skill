---
name: skill-maker
description: >-
  Author enterprise-grade Cursor Agent Skills: discovery, complexity tiering
  (markdown-only vs references vs scripts/CLI), progressive disclosure,
  packaging (install.sh, evals, bin), upgrade/audit existing skills, and a
  mandatory Final quality gate (validate/qc). Use when the user asks to create
  a skill, author SKILL.md, scaffold a skill package, improve an existing
  skill, or mentions skill-maker / make a skill / skill authoring. Baseline is
  Cursor create-skill; refine to match output expectations below. Do not use
  for application feature code unrelated to authoring or packaging skills.
disable-model-invocation: true
---

# Skill Maker — Enterprise Skill Authoring

Build **installable, agent-reliable skills** — not one-off markdown dumps.

**Core principle:** Start from Cursor's create-skill baseline, then **refine**
for progressive disclosure, complexity-appropriate packaging, and a mandatory
**Final quality gate**. Never ship without a tier decision and `qc --ship` PASS.

**Creativity with a leash:** expand structure only when the domain needs it;
prefer fewer files with clear load rules over speculative scaffolding.

### Reference loading

| When | Read |
|------|------|
| **Always** | [complexity-tiering.md](references/complexity-tiering.md), [agent-constraints.md](references/agent-constraints.md), [quality-pipeline.md](references/quality-pipeline.md) |
| **Before writing files** | [package-layout.md](references/package-layout.md), [output-templates.md](references/output-templates.md), [discovery.md](references/discovery.md) |
| **Authoring craft** | [authoring-principles.md](references/authoring-principles.md), [description-guide.md](references/description-guide.md) |
| **As needed** | [progressive-disclosure.md](references/progressive-disclosure.md), [pattern-cookbook.md](references/pattern-cookbook.md), [scripts-and-cli.md](references/scripts-and-cli.md), [install-packaging.md](references/install-packaging.md), [multi-skill-packages.md](references/multi-skill-packages.md), [upgrade-existing.md](references/upgrade-existing.md), [security.md](references/security.md), [evals-guide.md](references/evals-guide.md), [qc-checklist.md](references/qc-checklist.md) |
| **Examples** | [prompt-examples.md](references/prompt-examples.md), [worked-example.md](references/worked-example.md), [anti-patterns.md](references/anti-patterns.md) |

**CLI (preferred):** after `./install.sh`, use `skill-maker <command>`. Fallback:
`python3 <this-skill>/scripts/cli.py <command>`. Needs Python 3.9+.

```bash
skill-maker doctor
skill-maker scaffold --name my-skill --tier L1 --out ./my-skill
skill-maker scaffold --name my-skill --tier L1 --package --out ./my-skill-pkg   # L1+pkg
skill-maker scaffold --name my-skill --tier L3 --out ./my-skill-pkg            # L2+pkg
skill-maker validate --skill-dir ./my-skill --strict
skill-maker qc --skill-dir ./my-skill --ship
skill-maker qc --skill-dir ./my-skill --ship --package-root .
skill-maker evals
```

---

## Baseline → refine (non-negotiable)

1. **Load Cursor create-skill baseline** — prefer
   `~/.cursor/skills-cursor/create-skill/SKILL.md` or the user's attached
   create-skill. **If missing/unreadable**, use
   [authoring-principles.md](references/authoring-principles.md) +
   [output-templates.md](references/output-templates.md) as the embedded
   baseline (do not block authoring).
2. **Refine for this skill's output expectations** — apply tiering, package
   layout, templates, constraints, security, and the quality pipeline. Prefer
   this skill when the two disagree on packaging, structure, or validation.
3. **Preserve verbatim user copy** — exact wording stays exact.

---

## Quiet defaults (do not interrogate)

State defaults in one short line. Only ask when a wrong choice ships the wrong
skill.

| Field | Default when unspecified |
|-------|--------------------------|
| Storage | skill folder in the current workspace (not forced L3) |
| Packaging | add `README` + `install.sh` only if user wants to share/install across machines or said “package/ship” |
| Invocation | `disable-model-invocation: true` |
| Tier | decide via complexity gate (never default to L3) |
| Evals | `evals/evals.json` for L1+ |
| Scripts | only if tier ≥ L2 |
| Quality gate | **always** — every skill gets a Final quality gate |

Ask when: storage is ambiguous **and** personal vs project vs package would
change paths; or domain is too unclear to score a tier; or name collides.

---

## Default agent loop

Copy and track:

```text
Task Progress:
- [ ] Read Cursor create-skill baseline
- [ ] Discovery (purpose, triggers, domain, storage, verbatim) — see discovery.md
- [ ] Complexity gate → L0 / L1 / L2 / L3 (report to user)
- [ ] Name collision check
- [ ] Design name + description + file plan for that tier only
- [ ] Scaffold / write SKILL.md + refs (+ scripts if L2+)
- [ ] Ensure Final quality gate block exists in the new skill
- [ ] skill-maker validate --skill-dir … --strict
- [ ] skill-maker qc --skill-dir … --ship
- [ ] Hand off paths + example prompt + gate verdict
```

**Upgrade / audit path:** if the user points at an existing skill, follow
[upgrade-existing.md](references/upgrade-existing.md) instead of greenfield,
then still finish with `qc --ship`.

### Step 1 — Discovery

See [discovery.md](references/discovery.md). Infer first; use AskQuestion when
available for storage / scripts-needed / auto-invoke.

### Step 2 — Complexity gate (required — report before writing)

Score with [complexity-tiering.md](references/complexity-tiering.md). Example:

```text
Tier: L1 (references) — multi-step workflow + patterns; no deterministic
transforms → markdown + references/ only.
```

| Content | Ship |
|---------|------|
| **L0** | `SKILL.md` only (+ Final quality gate) |
| **L1** | + `references/` + `evals/` |
| **L2** | + `scripts/` (+ thin CLI) |
| **+pkg** | orthogonal: repo `README.md` + `install.sh` (any content). Scaffold: `--package` or `--tier L3` (= L2+pkg) |

### Step 3 — Design

1. `name`: kebab-case, ≤64 chars, specific
2. `description`: third person WHAT + WHEN — [description-guide.md](references/description-guide.md)
3. File plan for **chosen tier only** — [package-layout.md](references/package-layout.md)
4. Patterns from [pattern-cookbook.md](references/pattern-cookbook.md)

### Step 4 — Implement

1. Scaffold with `skill-maker scaffold` or write from [output-templates.md](references/output-templates.md)
2. Every generated `SKILL.md` must include a **Final quality gate** (see
   [quality-pipeline.md](references/quality-pipeline.md))
3. L2+: real fail-closed scripts — no unfinished stubs
4. L3: README + install.sh (`--project` / `--claude` / `--codex` as needed)
5. No secrets — [security.md](references/security.md)
6. Keep `SKILL.md` under 500 lines

### Step 5 — Final quality gate (required)

```bash
skill-maker validate --skill-dir <path> --strict [--package-root <repo>]
skill-maker qc --skill-dir <path> --ship [--package-root <repo>]
```

On FAIL: fix → re-run. **Only hand off on PASS.**

Manual items: [qc-checklist.md](references/qc-checklist.md).

### Step 6 — Hand off

1. Tier + why
2. Paths
3. `qc --ship` verdict
4. Install command (if any)
5. Example `@skill-name` prompt
6. Open questions

---

## Evidence rules (non-negotiable)

1. **Baseline first** — read create-skill before inventing structure
2. **Tier before files** — state L0–L3 before scaffolding
3. **One job per skill** — split unrelated workflows
4. **Progressive disclosure** — SKILL.md routes; references deepen
5. **References one level deep from SKILL.md**
6. **Scripts earn their keep** — deterministic, documented, fail-closed
7. **Quality gate always** — generated skills + this skill
8. **`qc --ship` before done**
9. **No secrets / no `skills-cursor` installs**
10. See [agent-constraints.md](references/agent-constraints.md)

---

## Storage locations

| Type | Path | Scope |
|------|------|-------|
| Personal | `~/.cursor/skills/<name>/` | All projects |
| Project | `.cursor/skills/<name>/` | This repo |
| Package | `<repo>/<name>/` + `install.sh` | Distributable |

**Never** write skills into `~/.cursor/skills-cursor/`.

---

## Final quality gate (this skill)

```text
Quality Progress:
- [ ] Deliverables exist at stated paths
- [ ] Constraints / must-not rules respected
- [ ] skill-maker validate --strict PASS
- [ ] skill-maker qc --ship PASS
- [ ] Hand off: paths, verdict, open questions
```

---

## Additional resources

- Quality pipeline: [quality-pipeline.md](references/quality-pipeline.md)
- Worked example: [worked-example.md](references/worked-example.md)
- Anti-patterns: [anti-patterns.md](references/anti-patterns.md)
