# Grill With Docs（质询 + 记录结论）

Adapted from mattpocock/skills `grill-with-docs` = `grilling` + `domain-modeling` at commit 8497ce434abe59d36dc159ef47d46b4f84912c4f under the MIT License. Installed 2026-12-13 after eton explicitly confirmed. Pure Markdown method, no scripts.

Use when eton wants a plan grilled AND conclusions recorded as documents: 质询同时记录、边问边写文档、术语表、ADR 决策记录.

## Part 1 — Grilling

Interview relentlessly until shared understanding. Map the plan as a **decision tree**; work in **rounds** over the **frontier** (decisions whose prerequisites are settled). Ask the whole frontier in one round, numbered, each with a recommended answer worded so "yes / 是" accepts it, then wait. Settled answers push the frontier outward; recompute each round.

**Facts are ms's job** (look them up, delegate if needed); **decisions are eton's**. Done when the frontier is empty and nothing is silently assumed. Don't act until eton confirms shared understanding.

## Part 2 — Domain modeling, recorded as you go

Actively sharpen terminology while grilling:

- **Challenge conflicts**: if eton uses a term against the existing glossary, call it out immediately and ask which meaning stands.
- **Sharpen fuzzy language**: propose one precise canonical term for vague/overloaded words.
- **Concrete scenarios**: stress-test relationships with edge-case scenarios.
- **Cross-reference reality**: when eton states how something works, check files/code/data; surface contradictions.

### GLOSSARY.md

Update inline the moment a term is resolved — don't batch. Create lazily at first resolved term. Glossary only: no implementation details, no spec/scratch content.

Format: context title + one-two sentence description, then `## Language` with entries:

```md
**Order**:
{one or two sentence definition of what it IS}
_Avoid_: Purchase, transaction
```

Rules: be opinionated (pick best term, list others under `_Avoid_`); definitions tight; **bold** other glossary terms inside definitions; only project-specific terms, no general concepts; group under subheadings when clusters emerge. Single context = root `GLOSSARY.md`; if `GLOSSARY-MAP.md` exists, multiple contexts — infer which applies, ask if unclear.

### ADRs (docs/adr/)

Offer an ADR only when ALL three hold: **hard to reverse**, **surprising without context**, **result of a real trade-off**. Otherwise skip.

ADRs live in `docs/adr/`, numbered `0001-slug.md` sequentially (scan for highest, increment). Create the directory lazily. Template is minimal:

```md
# {Short title of the decision}

{1-3 sentences: context, what we decided, and why.}
```

Optional `Considered Options` / `Consequences` only when they add genuine value. When a decision changes, write a new ADR listing the old approach in Considered Options and delete the old one (git keeps history).

Qualifying examples: architectural shape, integration patterns, lock-in technology choices, boundary/scope decisions (explicit no-s), deliberate deviations from the obvious path, invisible constraints, non-obvious rejections.

## Zhonghe notes

- Glossary/ADR files go in the relevant project folder under ~/workspace (or the unified skills repo when it's about shared workflow); finished documents also go to 存储空间 per eton's standing rule.
- Commercial terms are eton's decisions; record them only after he confirms.
