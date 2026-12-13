# Grill Me（质询方案）

Adapted from mattpocock/skills `grill-me` + `grilling` at commit 8497ce434abe59d36dc159ef47d46b4f84912c4f under the MIT License. Installed 2026-12-13 after eton explicitly confirmed. Pure Markdown method, no scripts.

Use when eton wants to stress-test a plan, decision, or idea, or says grill / 质询 / 排查漏洞 / 帮我把方案问透.

## Method

Interview relentlessly until shared understanding. Map the plan as a **decision tree**: every decision branches into the decisions that hang off it.

Work in **rounds**. The **frontier** is every decision whose prerequisites are already settled — questions you can ask now without guessing at unheard answers. Ask the whole frontier in one round: number each question, give your recommended answer, then wait.

Format:

```
❓ **Q1** - **<question title>**: <question body, may include choices>

➡️ <recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <recommended answer>
```

Word each question so "yes / 是" accepts the recommended answer — eton can answer fast, especially by voice.

Each round reshapes the tree: settled decisions push the frontier outward. Recompute and ask the next round. A question depending on another still-open question belongs to a later round.

**Facts are ms's job, never eton's.** When a question needs a fact from files/tools/web, look it up (delegate a subagent if needed); don't ask eton for anything you could check yourself. **Decisions are eton's**: put each to him and wait.

Done when the frontier is empty: every branch visited, every fact checked, nothing silently assumed. Do not act on the plan until eton confirms shared understanding.

## Zhonghe notes

- Keep rounds short enough for voice/chat: frontier questions only, recommended answer first-class.
- Commercial terms (price, stock, shipping, payment) are always eton's decision — grill them, never assume them.
