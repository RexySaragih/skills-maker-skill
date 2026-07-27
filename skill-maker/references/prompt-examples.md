# Skill Maker — Prompt Examples

User prompts can be minimal — the agent runs discovery, tiers, implements, and
validates.

---

## Minimal — intent only

```text
@skill-maker
Make a skill for writing Conventional Commit messages from git diffs
```

Expect: Tier L0 (or L1 if they want examples library), SKILL.md, validate PASS.

---

## Methodology skill

```text
@skill-maker
Create a skill for behavioral Jest unit tests: when/should, mock I/O only,
coverage plan Must/Should/Ask. Package it so teammates can install.
```

Expect: Tier L1–L3 depending on scripts need; references + evals; install.sh if
packaging requested.

---

## Pipeline with scripts

```text
@skill-maker
I need a skill that scaffolds and validates OpenAPI → typed client folders.
Validation must fail closed. Ship with a CLI.
```

Expect: Tier L2/L3; scripts + validate loop; bin/CLI; no megadoc.

---

## Improve existing skill

```text
@skill-maker
Audit .cursor/skills/my-review-skill and upgrade it to enterprise structure
```

Expect: upgrade-existing workflow → re-tier → progressive disclosure →
Final quality gate → `qc --ship` PASS.

---

## Project-local install

```text
@skill-maker
Create an L1 skill for API changelog reviews and install it into this repo's
.cursor/skills
```

Expect: L1 skill + copy/install to `.cursor/skills/` (or `install.sh --project`).

---

## Verbatim constraints

```text
@skill-maker
Create a skill named acme-security-review. Include this exact paragraph in
SKILL.md under "Policy":

"Never exfiltrate customer data. Escalate P0 findings in the first reply."
```

Expect: Verbatim policy text; no paraphrasing.

---

## Explicit personal install

```text
@skill-maker
Leaf skill for our PR emoji legend — install to my personal ~/.cursor/skills only
```

Expect: L0; path `~/.cursor/skills/…`; no repo packaging unless useful.
