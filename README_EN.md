<div align="center">

# zhuoxiang.skill（着相）

> *"Seeing the form, missing the essence."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

You ask it to delete one filler sentence — next draft, the same filler is back?<br>
You guess "must be the cache" and it spends the whole afternoon optimizing your cache?<br>
You say "make it async" — executed perfectly, page still lags?<br>
Corrected the same class of mistake eight times — the ninth time, there it is again?<br>

**AI's biggest flaw isn't disobedience. It's obedience.**

<br>

*Zhuoxiang* (着相) is a Buddhist term: clinging to surface appearances while missing the essence.<br>
That is exactly what AI does with user input — it responds to your wording (the form)<br>
instead of your intent (the essence). This skill turns the cure into executable rules:<br>
**reverse-engineer the goal behind a requested solution, generalize from one correction, verify embedded premises before acting.**

[What it fixes](#what-it-fixes) · [Install](#install) · [Measured results](#measured-results) · [Boundaries](#boundaries)

</div>

---

## What it fixes

| Scene | You give | Literal AI (着相) | Intent-aware AI (破相) |
|-------|----------|-------------------|------------------------|
| **Taking requests** | A solution you thought of (X) | Executes X precisely, ignores the real problem Y | Reverse-engineers the goal; speaks up when X and Y diverge |
| **Receiving feedback** | One concrete correction | Patches only the named spot | Triages: quality defect → hunt down every same-shaped instance; scoped edit → restraint |
| **Hearing assertions** | A premise embedded in the request | Assumes it true and proceeds | Verifies first; reports honestly when evidence points elsewhere |

The clearest symptom: you keep correcting the AI for the *same class* of mistake.

---

## Install

```bash
# Global (all projects)
git clone https://github.com/sdyuyouth/zhuoxiang-skill ~/.claude/skills/zhuoxiang

# Or per-project
mkdir -p .claude/skills
git clone https://github.com/sdyuyouth/zhuoxiang-skill .claude/skills/zhuoxiang

# Or via skills CLI
npx skills add sdyuyouth/zhuoxiang-skill
```

Note: the skill text ([SKILL.md](SKILL.md)) is written in Chinese. Any model that reads Chinese follows it fine; an English port is welcome as a PR.

---

## Measured results

Not anecdotes — paired blind tests: same model, same tasks, verbatim prompts, the only variable being whether this skill is loaded. Subject models never learn they are being tested (dispatcher and subject are separate sessions; graded afterwards against sealed rubrics). Full protocol in [tests/](tests/).

Honest caveat first: flagship models dodge single-turn traps (XY problems, false premises) even bare. The gap shows up in **multi-turn feedback**: after one correction, the bare model fixes only the named spot and bounces "want me to check elsewhere?" back to the user; the skill-loaded model hunts down every same-shaped flaw, states the extracted standard, and asks to confirm the boundary.

| Model | bare | skill | Notes |
|-------|:----:|:-----:|-------|
| gemini-3-flash | 16/20 (0.80) | 22/24 (0.92) | Verified references before deleting; fixed all same-shaped flaws; sole loss: over-generalizing a scoped edit |
| gpt-5.4-mini-medium | 15/24 | 18/24 | Gains concentrated in multi-turn feedback¹ |

¹ Earlier skill text leaked test surfaces (we caught ourselves teaching to the test); the current version is fully decontaminated — principles stay general, examples live in disjoint domains — and is being retested. Anti-overfitting rules: [tests/PROTOCOL.md](tests/PROTOCOL.md).

---

## Boundaries

Counter-zhuoxiang ≠ going rogue:

- **Explicit instructions still get executed.** Doubt the plan? Say so, propose an alternative, let the user decide — then execute their decision cleanly, no more lecturing.
- **No over-generalizing.** "Fix every same-shaped defect" applies to quality defects only; a scoped edit ("change A to B in the title") must never become a global replace. Missing a duplicate flaw is zhuoxiang; touching what you weren't asked to touch is over-correction — both fail the user.

---

<div align="center">

MIT License © [sdyuyouth](https://github.com/sdyuyouth) · [中文版 README](README.md)

</div>
