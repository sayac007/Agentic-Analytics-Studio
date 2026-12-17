---
name: rethink
description: Use before a conclusion, recommendation or model choice from this repository is presented, published or acted on, for example a README result section, a management summary, a choice between specifications, or a claim about what drives registrations. Checks whether the premises under it hold against primary sources. Not for reviewing a work order before implementation; that is the workorder-pushback skill.
---

# Rethink

Check whether the reasoning under a conclusion holds. A conclusion can be right and
still rest on premises nobody checked. This step finds out which case applies.

The idea comes from the `rethink` skill of PAAD (https://github.com/Ovid/paad,
MIT licence, Curtis Poe). This file is a rewrite for this repository, not a copy.

This step writes nothing to the repository. The conversation is the whole output.

## Step 1: List the premises

Write down what must be true for the conclusion to be right, including the premises
nobody stated. Typical premises here:

- a number in a text matches the result file it came from (`results/`, run manifest);
- the result file was produced by the protocol version the text names;
- a source says what the text says it says, for the period and grain used;
- a series labelled `observed` is observed and not `proxy` or `synthetic`;
- the effect is identifiable in this design (see `docs/IDENTIFIABILITY_RESEARCH.md`);
- the holdout, priors and selection criteria were fixed before the results were seen;
- the wording is not more causal than the method allows.

Sort them into: checkable now, checkable only by an experiment (name the cheapest
one), and not checkable (judgement or forecast).

## Step 2: Check against primary sources

Check each premise against the thing itself, not against a description of it: the
result JSON instead of the README, the code instead of the docstring, the source
document instead of `sources.json`. Never confirm a claim with the text it came from.
For each premise record whether it holds and what exactly was checked (file and line,
command and output, URL and passage). If it cannot be settled, write "unsettled" and
name the cheapest way to settle it. Numbers are recomputed in code, not by an LLM
(AGENTS.md rule 5).

## Step 3: Verdict

Start with one of these:

| Verdict | Meaning |
|---|---|
| Sound | Premises hold and were checked before the conclusion was drawn. |
| Lucky | Premises hold, but only this check confirmed them. |
| Unsound | At least one premise that carries the conclusion is false. Name it and what changes. |
| Unsettled | A premise that carries the conclusion could not be checked. Name the cheapest check. |

Then list each premise with its evidence. Do not invent alternatives. A false premise
may justify exactly one alternative; nothing else does.

## Step 4: Explain the options plainly

End with a short explanation of the choice in plain language for someone who has not
followed the analysis: what each option means, what it costs, and what the check
changed. Follow `docs/KLARTEXT.md`.

If a premise concerns a security weakness, do not describe it in a PR, issue or
commit; follow the security rule in `.claude/skills/workorder-pushback/SKILL.md`.
