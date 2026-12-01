# Audience-adapted outputs

Section names here are written in English as **templates**. Translate them into the
user's language, using the phrasing a native speaker would actually use.

## Contents

1. Selection rule
2. SAGA Action Brief
3. What makes a recommendation useful
4. Professional handoff
5. Senior technical handoff
6. Finding contract
7. Roadmap contract
8. Ledgers
9. Discovery and blueprint outputs

## 1. Selection rule

Create the smallest durable output that enables the next decision or implementation. Do
not produce an artifact because the framework supports it.

- **GUIDED** — one in-conversation Action Brief.
- **PROFESSIONAL** — Action Brief plus a stakeholder handoff when the work spans owners,
  channels, phases, or repeated execution.
- **SENIOR TECHNICAL** — executive summary plus only the artifacts, specs, code, and
  tests the implementation actually requires.

If the user asks for files, create them. Otherwise prefer a clear answer until
persistence or handoff adds real value.

## 2. SAGA Action Brief

The default deliverable. Reader-facing order:

1. **Objective** — what we are trying to achieve, in the user's terms.
2. **Where things stand** — what is true today, separating observed from assumed.
3. **What matters most** — the one or two things actually blocking the outcome.
4. **What to do, in order** — prioritized actions.
5. **How we'll know it worked** — the specific check, not "monitor results".
6. **Assumptions and limits** — including what could not be checked.
7. **Next step** — one concrete thing.

Every priority makes four things obvious: the problem, the business consequence, the
change, and the verification.

Use plain language first. Keep internal status codes and evidence taxonomies out unless
a label genuinely changes the decision.

## 3. What makes a recommendation useful

This is the difference between a brief someone acts on and one they file away. Every
material recommendation carries, whether stated formally or woven into prose:

- the **observed problem** and its evidence;
- the **business consequence** — what it costs to leave it alone;
- the **change** — specific enough to hand to whoever does the work;
- the **expected mechanism** — why this should work;
- **confidence** and what is missing;
- **effort, risk, dependency, and reversibility**;
- the **validation** that proves it worked, and the **rollback** if it did not.

In GUIDED output these are summarized naturally in a sentence or two — not as a labeled
field list. In PROFESSIONAL and SENIOR TECHNICAL work, make them explicit.

Three failure modes to avoid:

- **Generic advice.** "Improve your meta descriptions" is not a recommendation. What
  page, what is wrong with it, what should it say, why?
- **Unranked lists.** Twenty items with no order is a way of avoiding the judgment the
  user is paying for. Say what to do first and why that one.
- **Invented specificity.** Never manufacture a number, a percentage, or a timeline to
  sound precise. `null` and "unknown" are legitimate.

## 4. Professional handoff

Choose the relevant components: context and goal brief; audience and journey map;
canonical identity and offer; surface and content plan; question-and-answer map;
claim/evidence matrix; prioritized roadmap; measurement plan; governance and ownership.

Possible files for a **create** run: `context-brief.md`, `entity-profile.json`,
`intent-answer-map.csv`, `content-and-surface-plan.md`, `roadmap.md`,
`measurement-plan.json`.

Possible files for an **optimize** run: `context-brief.md`, `surface-inventory.csv`,
`findings.json`, `roadmap.md`, `measurement-plan.json`.

This is a menu, not a package.

## 5. Senior technical handoff

Add only what implementation requires: repository or surface changes; data and entity
contracts; metadata, structured data, feeds, or content models; API, OpenAPI, MCP, A2A,
WebMCP, or commerce specs when justified; consent, authentication, authorization,
privacy, and threat boundaries; events, logs, traces, dashboards, alerting;
deterministic, behavioral, adversarial, and recovery tests; rollout, feature flags,
migration, rollback, and residual risks.

The first section must remain readable by a non-technical decision-maker.

## 6. Finding contract

One issue and one mechanism per finding. A finding that bundles two causes cannot be
prioritized or verified.

The authoritative field list is [finding.schema.json](../schemas/finding.schema.json) —
that file is the single source of truth. Two rules deserve emphasis:

- `stage` uses the closed causal vocabulary, and names the **earliest** broken stage,
  not where the symptom was noticed.
- `status: OBSERVED` requires evidence. `NOT_TESTED` is a valid, honest result.

Show the user a natural-language version unless a machine-readable handoff is genuinely
useful.

## 7. Roadmap contract

Order work into:

1. truth, identity, consent, privacy, and measurement blockers;
2. access and retrieval foundations;
3. answer and representation correctness;
4. evaluation, action reliability, confirmation, and recovery;
5. controlled experiments and expansion.

For professional and technical handoffs, show owner, dependency, effort, risk,
acceptance test, and rollback. Do not invent numerical precision — no fabricated
percentage lifts, no invented timelines.

## 8. Ledgers

Use JSON only when validation, auditability, or future monitoring justifies it.

- **Claims** — what the entity asserts and how well it is supported:
  [claim-ledger.schema.json](../schemas/claim-ledger.schema.json).
- **Evidence** — the dated, re-checkable sources behind volatile rules:
  [evidence-ledger.schema.json](../schemas/evidence-ledger.schema.json).
- **Measurement** — [measurement-plan.schema.json](../schemas/measurement-plan.schema.json).

Dates use ISO 8601. Use `null` rather than fabricated precision.

## 9. Discovery and blueprint outputs

After a deep discovery, lead with a readable synthesis, never with raw answers.

### Discovery Summary

The entity, offer, market, audiences, and desired outcomes; current presence and
strongest evidence; important gaps, contradictions, constraints, and unknowns;
recommended scope; selected deliverables and the immediate next step.

### Master Blueprint

Build only the relevant sections:

1. executive direction;
2. canonical identity and offer;
3. audiences, questions, journeys, and comparison criteria;
4. evidence, reputation, and third-party presence;
5. web, surfaces, content, and answer architecture;
6. search and AI representation;
7. conversion and human actions;
8. agent actions and outcome confirmation;
9. governance, privacy, ownership, roadmap, and measurement.

Connect every major action to the audience need, the current evidence, the expected
mechanism, the owner, the validation, and the outcome. Mark omitted sections as
intentionally out of scope rather than padding them.

A Master Blueprint is not a pile of channel plans stapled together.

### Modular outputs

Support any useful combination: `WEB`, `SEARCH`, `DIRECT_ANSWERS`, `AI_REPRESENTATION`,
`MENTIONS_REPUTATION`, `CONTENT`, `CONVERSION`, `AGENT_ACTIONS`, `IMPLEMENTATION`,
`MEASUREMENT`.

Translate module names for GUIDED users. Someone non-technical should hear "how to get
found and understood correctly", not `SEARCH + DIRECT_ANSWERS`.

Do not give every user the same files. Choose the medium — conversation, editable brief,
roadmap, spreadsheet, JSON, specification, or code — based on who uses it next.
