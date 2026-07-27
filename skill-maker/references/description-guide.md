# Description Guide

The `description` field is how agents discover the skill. Treat it as a
product surface, not a subtitle.

---

## Requirements

| Rule | Detail |
|------|--------|
| Person | Third person (“Processes…”, “Authors…”) |
| Length | Non-empty, ≤1024 characters |
| WHAT | Concrete capabilities |
| WHEN | Trigger scenarios / user phrases |
| Triggers | Include likely user words (`@name`, “write tests”, “make a skill”) |
| Boundaries | Optional “Do not use for…” when false positives are likely |

---

## Shape (recommended)

```text
<WHAT in 1–2 clauses>. Use when <WHEN / trigger phrases>.
[Optional: Prefer X. Do not use for Y.]
```

YAML folding is fine:

```yaml
description: >-
  Authors enterprise Cursor skills with complexity tiering and validation.
  Use when the user asks to create a skill, author SKILL.md, or mentions
  skill-maker. Do not use for application feature code unrelated to skills.
```

---

## Examples

```yaml
# Good — specific + triggers
description: >-
  Extract text and tables from PDF files, fill forms, merge documents. Use
  when working with PDF files or when the user mentions PDFs, forms, or
  document extraction.

# Good — skill authoring
description: >-
  Author enterprise-grade Cursor Agent Skills with tiering, packaging, and
  validation. Use when creating a skill, writing SKILL.md, or scaffolding
  a skill package.

# Bad — vague
description: Helps with documents.

# Bad — second person
description: You can use this to process Excel files.

# Bad — first person
description: I help you write better commits.
```

---

## Trigger term brainstorm

List 5–10 phrases a user might say, then ensure ≥3 appear in the description:

- Direct: “create a skill”, “SKILL.md”
- Synonyms: “agent skill”, “cursor skill”, “skill package”
- Mentions: `@skill-maker`, skill name brand
- Adjacent: “installable skill”, “skill evals”

---

## Anti-patterns

| Bad | Why |
|-----|-----|
| Marketing fluff | Wastes discovery tokens |
| No WHEN clause | Over/under triggering |
| Listing every reference file | Too long; put in body |
| Duplicating the entire SKILL.md | Description ≠ manual |
