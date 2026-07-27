# Progressive Disclosure

Put the minimum needed to route and execute in `SKILL.md`. Push depth into
`references/` that load on demand.

---

## Load table (required for L1+)

Every L1+ skill should include a table like:

```markdown
### Reference loading

| When | Read |
|------|------|
| **Always** | constraints.md, qc-checklist.md |
| **Before coding** | output-template.md |
| **Stack = Nest** | nestjs-patterns.md |
| **As needed** | prompt-examples.md |
```

Rules:

- **Always** row ≤ 3 files
- Mutually exclusive stacks → “Then one of”
- Rare material → “Rarely” / “As needed”
- Links must be one level: `references/foo.md` from SKILL.md

---

## What belongs in SKILL.md

- Job statement + core principle
- Quiet defaults
- Default workflow checklist
- Non-negotiable evidence rules (summary)
- CLI cheatsheet (if any)
- Pointers to references

## What belongs in references/

- Long matrices, taxonomies, API details
- Full output templates
- Worked examples and prompt libraries
- Stack-specific patterns
- Extended anti-pattern catalogs

## What belongs in scripts/

- Validation, conversion, scaffolding, packing
- Anything where prose would be an unreliable substitute

---

## Splitting heuristics

| Symptom | Split |
|---------|-------|
| SKILL.md > 500 lines | Move sections to references; keep workflow skeleton |
| Reference > 400 lines | Split by mode/stack |
| Same prose in 2 files | One canonical reference; others link |
| Agent ignores deep rules | Promote a 5-line summary into SKILL.md Always load |

---

## Anti-patterns

- “See references/” with no load table
- Circular links between references
- Duplicating a full template in SKILL.md and again in references
- Empty stub files for “completeness”
