# Authoring Principles (Refined create-skill)

Cursor create-skill is the baseline when available
(`~/.cursor/skills-cursor/create-skill/SKILL.md` or an attached copy).

**If create-skill is missing:** treat this file plus
[output-templates.md](output-templates.md) and
[complexity-tiering.md](complexity-tiering.md) as the embedded baseline — continue
authoring; do not stop.

---

## 1. Concise is key

The context window is shared with history, other skills, and the user request.
Every token competes for space.

**Default assumption:** the agent is already smart. Only add knowledge it would
not already have (org conventions, fragile sequences, exact templates).

Challenge each paragraph:

- Does the agent need this explanation?
- Can we assume general knowledge?
- Does this justify its token cost?

**Good:** show the command / template / rule.  
**Bad:** lecture what a PDF is before showing `pdfplumber` usage.

---

## 2. Progressive disclosure

| Layer | Contents |
|-------|----------|
| `SKILL.md` | Job, principle, load table, workflow, must-not summary |
| `references/` | Deep patterns, templates, matrices, examples |
| `scripts/` | Deterministic execution (not prose substitutes) |

Keep references **one level deep** from SKILL.md. Deep trees cause partial reads.

Details: [progressive-disclosure.md](progressive-disclosure.md).

---

## 3. Degrees of freedom

| Freedom | When | Form |
|---------|------|------|
| High | Many valid approaches | Principles + checklist |
| Medium | Preferred shape, some variance | Templates / pseudocode |
| Low | Fragility or compliance | Scripts + fail-closed validate |

Match freedom to risk. Do not script taste. Do not prose-specify bit-packing.

---

## 4. Description quality

Third person, WHAT + WHEN, trigger terms, ≤1024 chars.
Full guide: [description-guide.md](description-guide.md).

---

## 5. Common skill patterns

Reuse the right pattern (from create-skill, refined):

| Pattern | Use when |
|---------|----------|
| **Template** | Output must share a fixed skeleton |
| **Examples** | Quality depends on seeing input→output pairs |
| **Workflow** | Multi-step with checklist progress |
| **Conditional workflow** | Mode/stack forks |
| **Feedback loop** | Edit → validate → fix until PASS |

---

## 6. Utility scripts advantages

Prefer scripts over asking the model to regenerate fragile code when:

- Consistency matters across runs
- Errors should be structured
- Token cost of inlining logic is high

Document: purpose, invocation, inputs/outputs, deps, execute vs read.

---

## 7. Terminology consistency

Pick one term and stick to it across SKILL.md + references + scripts + evals.

| Do | Don't mix |
|----|-----------|
| “skill directory” | folder / package / bundle interchangeably without definition |
| “reference” | doc / appendix / note for the same files |
| “validate” | check / lint / verify for the same gate |

---

## 8. Verbatim user text

If the user provides exact wording:

- Insert unchanged into the skill body or a dedicated reference
- Do not “improve” tone
- Do not add headings around it unless they asked

---

## 9. Refine ≠ contradict platform rules

Do not violate Cursor skill platform constraints (frontmatter fields, name
charset, skills-cursor reservation). Refinement means **packaging, tiering,
QC, and clarity** — not inventing unsupported metadata.
