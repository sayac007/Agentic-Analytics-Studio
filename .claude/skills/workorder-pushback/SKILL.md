---
name: workorder-pushback
description: Use before implementing a work order, protocol or model proposal in this repository (workorders/, docs/*_PROTOCOL.md), or when the owner asks to challenge one. Finds contradictions with the repository, data-rights and provenance gaps, identifiability and model-honesty problems, and scope that breaks "one task, one PR". Not for checking results or conclusions after a run; that is the rethink skill.
---

# Work order pushback

Challenge a work order or protocol before anyone builds it. Errors in a work order
are the most expensive ones in this repository: a protocol that is executed and
frozen cannot be quietly corrected afterwards (AGENTS.md rule 6).

The idea comes from the `pushback` skill of PAAD (https://github.com/Ovid/paad,
MIT licence, Curtis Poe). This file is a rewrite for this repository, not a copy.

## Input

1. A path given by the owner: use it.
2. Otherwise the work order discussed in the conversation: confirm it with the owner.
3. Otherwise the most recently changed file in `workorders/` or `docs/*_PROTOCOL.md`:
   name it and ask.

Read AGENTS.md, `docs/DATA_POLICY.md`, `docs/STATISTICAL_CONTRACTS.md` and every
document the work order names as prerequisite reading.

## Step 1: Reality check

Run `git log --oneline -50` (more if the work order is older than those commits) and
read the diffs of commits that touch what the work order relies on. Check every file,
column, schema, source, protocol version and result the work order names. Report
conflicts first, each with: what the work order assumes, what the repository shows
(file, commit, date), and the consequence. Ask how to resolve them before going on.
If there is no conflict, say so in one line.

## Step 2: Scope

AGENTS.md rule 1 requires one task per PR. Flag a work order that bundles questions
with different goals, for example data acquisition plus a new model plus UI work.
Propose a split where each part is useful alone. If the parts depend on each other,
say why splitting does not help. Do not count requirements; estimate which modules
the change touches.

## Step 3: Critique

Check these categories. The first six are specific to this repository.

| Category | What to look for |
|---|---|
| Provenance and rights | A column or source without `observed`/`synthetic`/`proxy` status, source URL, access date, licence or reuse status (AGENTS.md rule 3). Redistribution of data whose rights are not admitted. |
| Model honesty | A proxy named as media spend or causal effect; synthetic or semi-synthetic results that could be read as observed Tesla effects (rule 4); a causal claim without the owner's approval (rule 7). |
| Identifiability | More parameters than the data can carry; collinear drivers such as policy dates and quarter-end waves; no recovery benchmark or prior check for an effect the work order wants to estimate. Name the observation count per parameter. |
| Evaluation and leakage | Holdout chosen after seeing results; data vintages mixed; selection criteria, parameter bounds or stability diagnostics missing or set so that a desired result comes out (rule 6). |
| Determinism | Numbers that an LLM would produce or edit instead of code (rule 5); missing seeds, lock files or exact commands. |
| Contracts | Inputs or outputs not covered by `contracts/` or a documented schema; a second reference implementation of a transform (rule 9). |
| Contradictions | Requirements that conflict with each other or with the repository. |
| Ambiguity | Terms or acceptance criteria that two implementers would read differently, so the first one to type decides. |
| Omissions | A needed step the work order leaves open, such as missing-value handling, sources hidden in KBA `SONSTIGE`, or a fallback when a source is unreachable. |
| Security | Secrets, credentials, the Azure deployment, data exposure, injection surfaces. See "Security findings" below. |

Every finding must take this form before it is shown: "If the work order is executed
as written, Y happens, because Z." Y is a concrete consequence (a wrong estimate, an
unreproducible result, a licence breach, a rewrite). Z names the evidence: file and
line, command and output, commit, or the step an implementer would take and why the
work order leaves it open. Drop every finding where Y or Z is missing, and say how
many candidates were dropped and why.

If a fact that is not in the repository would change a finding's severity (a
deadline, the intended audience, a data-provider agreement), name that fact and say
what the finding becomes in either case.

## Step 4: One finding at a time

Sort findings by severity. Present one finding, with options ordered from best to
worst and a recommendation. Wait for the owner's decision. A question or objection
from the owner is not a decision: answer it and put the options again. The owner
can stop at any time with "good enough" or "stop".

## Step 5: Result

Default: update the work order with the agreed changes and write no report. Change
only what was discussed. Write requirements, not weaknesses: "the access log must not
contain tokens", not "the access log currently leaks tokens". After a stop, ask
before editing.

Write a report only when the owner asks for one or when findings stayed undiscussed.
Path: `reviews/pushback/<work-order-name>-<YYYY-MM-DD>.md`. Follow `docs/KLARTEXT.md`.

## Security findings

This repository is public. A finding that would help an attacker (credentials,
Azure deployment, authentication of the Studio, injection, data exposure) never goes
into a committed file, a commit message, a PR description or an issue.

- Write it to `reviews/security/<work-order-name>-<YYYY-MM-DD>.md`. That folder is
  ignored by Git through `.gitignore`.
- Before writing, run `git check-ignore -q reviews/security/x` and
  `git ls-files reviews/security`. If the first fails or the second lists a file,
  write nothing and tell the owner.
- In the work order or report write only one line:
  `N security finding(s) in reviews/security/ (not committed)`.
