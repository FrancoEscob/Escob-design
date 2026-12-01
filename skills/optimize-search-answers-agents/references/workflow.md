# SAGA workflow

The single definition of how a run executes. `SKILL.md` names the operations; this file
defines them.

## Contents

1. Two shared phases
2. DISCOVER
3. CREATE
4. OPTIMIZE
5. VERIFY
6. MONITOR
7. Implementing a change
8. Prioritization

## 1. Two shared phases

Every operation begins with these. They are phases, not deliverables — most runs pass
through them in a few sentences of reasoning, not in a document.

### Frame

Resolve the unit of work:

`entity + offer + audiences + evidence + surfaces + questions + actions + outcomes`

Then settle the entity, market, intent, target action, terminal state, privacy
boundary, and available evidence. Select the profile from
[profiles.md](profiles.md), adding [person-profiles.md](person-profiles.md) for any
named individual. An entity can combine profiles: a model agency is simultaneously a
brand, a service business, a roster of people, a portfolio, an international operation,
and a booking flow.

**Stop** if identity confusion would make a public recommendation unsafe. Ask instead.

Create `entity-profile.json` only for PROFESSIONAL or SENIOR TECHNICAL handoff, or when
structured reuse genuinely justifies it — schema:
[entity-profile.schema.json](../schemas/entity-profile.schema.json).

### Research proportionally

Investigate only what the decision requires. Depending on the run, that means some of:

- demand language and the questions the audience actually asks;
- access, retrieval, rendering, canonicalization, and content architecture;
- canonical answers, ambiguity, claims, evidence, and freshness;
- current generative mentions, citations, omissions, and contradictions, when testable;
- third-party presence and reputation — see [mentions.md](mentions.md);
- comparison and selection criteria;
- human and agent actions, constraints, confirmations, and recovery;
- platform eligibility, protocols, and measurement.

Use current primary sources for platform behavior and standards
([sources.md](sources.md)). A live engine output is a dated observation, not stable
truth. Never turn a vendor visibility score, a search-volume estimate, or a single model
response into a fact.

## 2. DISCOVER

Use when the entity, business, goal, audience, truth, constraints, or requested output
is insufficiently understood — or when the user explicitly asks to be interviewed.

Follow [discovery.md](discovery.md): quick, deep, or continuous. At most three connected
questions per turn. Preserve state when reuse matters. Synthesize before prescribing.

## 3. CREATE

Use for a new entity, an insufficient presence, or a deliberate rebuild.

Design, in this order:

1. canonical entity surface and cross-surface roles;
2. information architecture and internal linking;
3. canonical answer system — one answer record per stable question;
4. evidence-backed content and an author model;
5. structured data and feeds;
6. third-party presence plan;
7. human and agent journeys;
8. measurement and experiment baseline;
9. an interface or protocol only when justified.

Everything is a draft until publication is authorized. Building from zero does not
license inventing claims.

## 4. OPTIMIZE

Use for an existing presence.

Audit each causal stage and write **one finding per distinct mechanism**. Keep these
separate — they have different fixes:

- a missing surface;
- a retrieval failure;
- an answer ambiguity;
- a representation error;
- a selection mismatch;
- an interaction failure;
- an outcome instrumentation gap.

Diagnose along the chain and find the **earliest** meaningful blocker plus its business
consequence:

`available → accessible → retrieved → extracted → synthesized → evaluated → selected →
acted → confirmed → recovered → achieved`

For agentic action specifically, evaluate seven gates: discover, understand, evaluate,
select, act, confirm, recover-or-hand-off. Semantic HTML and deterministic, accessible
human flows are the baseline — do not recommend advanced agent protocols while content,
evidence, accessibility, or human flows are broken. See
[implementation.md](implementation.md) and [protocols.md](protocols.md) when the work
reaches that layer.

## 5. VERIFY

Run deterministic checks before behavioral ones. Cheap and certain first:

1. syntax, crawl, rendering, metadata, structured data, and contract validation;
2. visible-content and machine-readable consistency;
3. retrieval and direct-answer extraction, including correct abstention;
4. controlled generative prompts with claim and citation checks;
5. browser, API, or tool task completion;
6. confirmation and recovery;
7. before/after measurement with denominators and unchanged controls where feasible.

See [measurement.md](measurement.md). Never use the same model as both sole optimizer
and sole judge. Keep any controlled or pre-production testing strictly separate from
claims about public search visibility: passing a fixture is not evidence of being
found by a real engine.

Report what you could not check as `NOT_TESTED`, with the check that would resolve it.

## 6. MONITOR

Track source freshness, platform changes, representation drift, protocol compatibility,
task reliability, and outcomes. Re-baseline when engines, models, surfaces, or test
conditions change materially — a comparison across a platform change is not a
comparison.

Run `scripts/check_source_freshness.py` against the evidence ledger on the review
cadence rather than waiting for a recommendation to fail.

## 7. Implementing a change

Only with authorization. For each change:

1. write the change contract — what changes, why, expected mechanism, blast radius;
2. obtain explicit authority;
3. apply the **smallest reversible change**;
4. log the exact intervention and its date;
5. preserve a rollback path.

Publishing, deployment, outreach, profile changes, and transactions stay drafts until
explicitly authorized.

For consequential actions require: least privilege, explicit confirmation, idempotency,
replay protection, cancellation, timeouts, safe retry, structured errors,
source-of-truth confirmation, privacy-safe logs, and human escalation.

## 8. Prioritization

Order work with explicit, project-specific values:

`priority ∝ business relevance × expected effect × evidence confidence × reversibility`

`priority ∝ 1 / (effort × risk × dependency uncertainty)`

This is an ordering aid, not an empirical probability. Never present it as a score, and
never let a formula override the judgment of which single thing to do first.
