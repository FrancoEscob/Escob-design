# Measurement and experimentation

## Contents

1. When there is no data at all
2. Unit of observation
3. Metric families
4. Experiment design
5. Agent task testing
6. Reporting

## 1. When there is no data at all

This is the common case, not the exception. Most entities arriving here have no
analytics access, no baseline, and no prior measurement. Do not treat that as a blocker
and do not invent numbers to fill it.

What to do instead, in order:

1. **Capture what is observable right now, with dates.** Which pages return content,
   which facts contradict each other, which profiles exist, whether the contact flow
   reaches a confirmable state. All of it is `OBSERVED` and all of it is a baseline.
2. **Write the measurement plan anyway**, marking unavailable metrics as
   `available: false`. They stay in the plan and get reported as `NOT_TESTED`. A plan
   that only contains measurable things silently redefines the goal as whatever is easy
   to count.
3. **Name the smallest instrumentation that unlocks the real outcome.** Usually one
   event on one form, plus a confirmation the user can see. That single change is often
   worth more than everything else on the roadmap, because without it nothing later can
   be evaluated.
4. **Say plainly what cannot be known yet.** "We cannot tell whether anyone is
   completing this" is a finding, and often the most important one.

Never report a rate you did not measure. Never estimate a percentage to sound precise.
`null` and "unknown" are legitimate values.

## 2. Unit of observation

For generative systems:

`intent family × prompt or paraphrase × engine × surface × locale × account state × time`

For agents, add:

`interface × protocol version × auth state × task variant × environment`

Every dimension you leave out is a dimension that can move the result without you
knowing. A result reported without engine, locale, account state, and date is not
comparable to any other result, including a later run of the same test.

## 3. Metric families

### Search

Index coverage, impressions, rank distributions, click-through rate, organic sessions,
crawl and render errors, and organic outcomes.

### Direct answers

`answer_coverage`, `extraction_accuracy`, `claim_support_rate`,
`qualifier_retention_rate`, `ambiguity_resolution_rate`, `correct_abstention_rate`,
`freshness_accuracy`.

`correct_abstention_rate` deserves attention: a system that confidently answers a
question your evidence cannot support is failing, even though it looks like success.

### Generative representation

`activation_rate`, `retrieval_presence_rate` where observable, `entity_mention_rate`,
`domain_citation_rate`, `claim_citation_alignment`, `entity_accuracy_rate`,
`subquestion_coverage`, `representation_consistency`, and AI referrals.

`claim_citation_alignment` is the one that matters most and is measured least. A rise
in citations with flat alignment means you are being cited for things your sources do
not actually support.

### Agent goals

`capability_discovery_rate`, `capability_match_rate`, `selection_rate`,
`task_start_rate`, `task_completion_rate`, `first_pass_success_rate`,
`confirmation_accuracy`, `recovery_success_rate`, `human_handoff_rate`,
`policy_violation_rate`, plus steps, latency, and cost per confirmed goal.

Derive `policy_violation_rate` from an action log. A self-reported violation count
measures honesty, not safety.

### Achievement

Confirmed conversion or service completion, quality, cancellation and return rate,
satisfaction, retention, revenue or savings. Every one with a denominator and a stated
attribution rule.

### Political outcomes

Match the measurement to the declared mode:

- **Inform:** identity accuracy, proposal comprehension, source recognition, civic task
  completion, correction rate.
- **Persuade:** message comprehension, argument recall, issue association,
  consideration, aggregate preference movement.
- **Build consensus:** stakeholder participation, documented common ground, verified
  commitments or endorsements, unresolved objections.
- **Mobilize:** verified volunteer, event, donation, advocacy, registration, or voting
  information completion.
- **Grow support:** awareness, favorability, declared support, vote intention, and
  supporter conversion, with disclosed sampling, question wording, dates, uncertainty,
  and legal constraints.

Impressions, rankings, mentions, sentiment, clicks, and AI citations are leading
proxies. None of them is evidence of persuasion or electoral effect. Never report
inferred individual political beliefs or a targetable sensitive profile.

## 4. Experiment design

Define the hypothesis, mechanism, treatment, unit, baseline, control, sample plan,
primary metric, guardrails, stopping rule, and analysis **before** changing anything in
production. A plan written afterwards is a rationalization.

Operational defaults, which are starting points and not scientific thresholds:

- smoke: 10 intents × 3 paraphrases × 2 repeats;
- standard: 25 intents × 4 paraphrases × 3 repeats;
- longitudinal: a fixed standard panel repeated weekly for at least 8 observations.

Increase the sample for noisy or high-stakes claims. Preserve the prompt set verbatim
so later runs are comparable. Record null outputs rather than discarding them.
Randomize order when platform state could bias the result. Blind-review a sample by
hand.

Never use one model as both the sole optimizer and the sole judge.

Re-baseline when engines, models, surfaces, or test conditions change materially. A
before-and-after comparison that spans a platform update is not a comparison.

## 5. Agent task testing

For each goal:

1. discover a valid option;
2. obtain current requirements and constraints;
3. compare alternatives;
4. select, with stated reasons;
5. request or simulate authorization;
6. execute in a sandbox;
7. confirm against the source of truth;
8. inject a safe failure;
9. recover, cancel, or hand off;
10. verify the logs contain no unnecessary sensitive data.

Run the variants that actually apply: browser without structured tools, browser with
WebMCP, API, MCP, A2A, vertical protocol. Do not score an unavailable interface as a
failure; record it as not applicable.

## 6. Reporting

Report absolute counts alongside rates, always with denominators. Include dates,
engines and versions where known, locale, account state, coverage gaps, and confidence
intervals where they are justified.

Separate practical significance from statistical noise, and separate leading proxies
from verified outcomes. State the alternative explanations you could not rule out.

If a change coincided with a platform update, a seasonal shift, or another change
shipping in the same window, say so. An uncontrolled improvement is still worth
reporting, but reporting it as caused by your change is the single most common
dishonesty in this field.
