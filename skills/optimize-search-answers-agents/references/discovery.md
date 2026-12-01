# Adaptive discovery

## Contents

1. Purpose
2. Entry modes
3. How to run a batch
4. The blocks
5. Profile branching
6. Handling difficult answers
7. Truth and coverage
8. Synthesis
9. Resuming

## 1. Purpose

Understand the entity before prescribing channels or technology. Produce enough shared
truth to answer:

- what exists, for whom, in which market, and why it should be chosen;
- which claims and relationships are safe to publish;
- what people or agents should find, understand, compare, and do;
- which surfaces, evidence, constraints, resources, and outcomes matter;
- what should be created, improved, verified, or deliberately excluded.

A long questionnaire is not deep understanding. Infer what is safe, inspect what was
supplied, ask only the questions whose answers change the work, and return to
contradictions.

## 2. Entry modes

### Quick

For an immediate useful answer. Resolve five things and move:

1. entity and offer;
2. primary audience and market;
3. desired action or outcome;
4. available surface or starting material;
5. the one constraint that matters most.

Proceed with labeled assumptions for anything else.

### Deep

For a new strategy, a complex entity, multiple audiences, an incomplete brief, or an
explicit request for a full interview. Run the blocks below adaptively across turns.
Never show the whole future question list at once.

### Continuous

When a discovery state already exists. Ask only about facts whose review date passed,
unresolved high-impact gaps, contradictions, anything that changed, and modules the
user newly requested.

## 3. How to run a batch

At the start of a deep discovery, say what the interview will enable, roughly how many
blocks it will take (never a false time estimate), that questions come in groups of at
most three, that "I don't know" and "not applicable" are valid answers, and what you
can check or infer instead of asking.

For every batch:

1. show a short progress label, such as `Offer, block 2 of 7`, translated;
2. ask one to three connected questions in plain language, counting question marks
   rather than topics;
3. explain why only when the reason is not obvious;
4. offer choices plus a free-form option when that reduces effort;
5. give a concrete example for anything abstract;
6. accept documents, URLs, transcripts, screenshots, or an existing brief as an answer;
7. summarize your interpretation of anything important and invite correction.

Never: ask for facts already supplied or safely observable, force technical vocabulary,
demand metrics the user may not have, hide progress, restart after an interruption,
treat an aspiration as a current fact, or walk through every module regardless of need.

**Ask one good question instead of three mediocre ones.** "Who is your audience" gets a
useless answer. "Think of the last three clients you were glad to get. What did they
have in common?" gets a usable one.

## 4. The blocks

Order dynamically. Merge or skip what is already covered. For a small entity, seven
concise blocks often cover everything.

1. **Purpose and desired result.** Why now, what decision this feeds, the horizon, the
   expected outcome, the deliverable, and who will read it.
2. **Identity and scope.** Canonical name, aliases, entity type, ownership,
   relationships, markets, languages, locations, privacy boundaries.
3. **Offer and model.** Products or services, the problem solved, value, pricing logic,
   eligibility, availability, and strategic priority where relevant.
4. **Audiences and demand.** Primary and secondary audiences, their situations, the
   questions they actually ask, objections, comparison criteria, vocabulary, geography,
   accessibility.
5. **Differentiation and proof.** Claims, expertise, cases, reviews, sources,
   credentials, provenance, freshness, permissions, and what evidence is missing.
6. **Presence and content.** Owned and third-party surfaces, content types, publishing
   capacity, current visibility, mentions, reputation, and contradictions.
7. **Journeys and actions.** Discovery, evaluation, contact, booking, application,
   purchase, signup, API or tool use, confirmation, cancellation, recovery, handoff.
8. **Constraints and operations.** Legal, safety, consent, brand rules, team, budget
   range, skills, systems, integrations, timeline, approvals, dependencies.
9. **Measurement and governance.** Current baseline, meaningful outcomes, guardrails,
   data access, owners, review cadence, and what must never be optimized.

## 5. Profile branching

Load [profiles.md](profiles.md) once the entity type is clear, and
[person-profiles.md](person-profiles.md) for any named individual. Combine branches for
composite entities.

Never assume that "agency" means a technical agency, or that "professional" means the
user wants senior engineering output.

## 6. Handling difficult answers

**"I don't know" on something critical.** Do not push. Say why it matters in one
sentence, offer the two or three most likely options, and if none lands, proceed on a
labeled assumption and flag it as a decision the user owes later.

**A vague answer.** Reflect back the most useful specific interpretation and let them
correct it. "So the main thing is corporate clients in Buenos Aires, and individuals
are secondary?" moves faster than asking again.

**An aspiration stated as a fact.** "We are the leading agency in the region" is a
claim, not a datum. Record it as `SELF_ASSERTED` with what would make it provable.
Never silently promote it to truth, and never argue about it during the interview.

**A contradiction with something said earlier.** Raise it immediately and plainly.
Contradictions found during discovery are cheap; found after publishing they are not.

**More than was asked for.** Take it, file it against the right blocks, and skip those
questions later. Do not ask something they already answered in a tangent.

**Impatience.** If someone says "just tell me what to do", stop interviewing. Give the
best answer available with the assumptions stated, and offer to refine it. The
interview serves the answer, never the reverse.

## 7. Truth and coverage

Classify every material datum: `USER_PROVIDED`, `OBSERVED`, `VERIFIED`, `INFERRED`,
`UNKNOWN`, `CONFLICTING`, `NOT_APPLICABLE`.

Keep separate: current truth, desired future state, hypothesis, and recommendation.
Blurring those four is how a strategy document becomes fiction.

Track coverage by decision area, not by percentage of questions answered: sufficient
for the current decision, usable with assumptions, blocked by missing truth, or
intentionally out of scope.

Do not manufacture a completeness score. Surface high-impact gaps and contradictions
before synthesizing. Use
[discovery-state.schema.json](../schemas/discovery-state.schema.json) when the
interview must be resumed, shared, audited, or reused.

## 8. Synthesis

Lead with a plain-language **Discovery Summary**:

1. what the entity is and is trying to achieve;
2. primary audiences, offers, and desired actions;
3. the strongest differentiators and the evidence behind them;
4. important gaps, contradictions, risks, and exclusions;
5. the recommended scope, and why;
6. proposed outputs and the next decision.

Then offer or create a Master Blueprint, a Selected Plan covering only the requested
modules, an Implementation Brief, or a Senior Technical Pack. See
[outputs.md](outputs.md).

Connect every recommendation to an audience question, a supported truth, a target
action, an expected outcome, a measurement, and an owner. Mark excluded modules as
intentionally excluded and say why. A blueprint is not a pile of channel plans.

## 9. Resuming

At the end of each batch, retain: completed and active blocks; normalized answers with
their status and source; assumptions, unknowns, contradictions, and sensitive items;
the selected depth and requested modules; and the next best questions.

When resuming, recap in five bullets or fewer, ask for corrections, and continue from
the next material gap. Never repeat the whole survey.
