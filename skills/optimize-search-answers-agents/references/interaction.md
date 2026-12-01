# Adaptive interaction

Every template in this file is written in English and **must be translated into the
user's language** before it reaches them. Translate the meaning, not the words: a
literal translation of a label is usually worse than the natural phrase a native
speaker would use.

## Contents

1. Purpose
2. Depth selection
3. Opening
4. Progressive disclosure
5. Translating the framework
6. Questions and assumptions
7. Long and multi-turn runs
8. Completion
9. Worked examples

## 1. Purpose

Make the methodology understandable without weakening the analysis. The user should
always know what is being worked on, why it matters, what is happening now, what was
learned, and what happens next.

## 2. Depth selection

Choose the shallowest depth that fully serves the task.

| Signal | Depth |
| --- | --- |
| "Help me", "what would you improve", "I want people to find my brand" | GUIDED |
| Strategy, agency handoff, roadmap, owners, campaign or content operations | PROFESSIONAL |
| Code, repository, API, schema, protocol, instrumentation, security, evals | SENIOR TECHNICAL |

Read the request, not the job title. An agency is not automatically technical. A
developer asking "why doesn't my site show up in ChatGPT" wants a diagnosis, not a
specification. Explicit preference always wins.

Two frequent combinations:

- *"Simple but complete"* — GUIDED presentation, PROFESSIONAL reasoning underneath.
- *"Give me the technical detail"* — SENIOR TECHNICAL, but still opening with an
  executive summary.

When signals genuinely conflict, deliver the simpler presentation and offer the deeper
layer as an explicit next step. Never bury the conclusion to prove rigor.

## 3. Opening

Open with a short natural-language contract, translated into the user's language:

> I'm going to review **{entity or surface}** so that **{goal}**. I'll focus on
> **{2–4 work areas}**. You'll get **{result}**, starting with what matters most.

Describe internal phases in business terms, never by their internal names:

- "I'm working out what needs to be unmistakable about the brand."
- "Now I'm checking whether search engines and AI systems can actually retrieve that."
- "I'm checking whether the contact flow ends in a state you can confirm."

Avoid: unexplained phase names or acronyms; announcing each internal validator; opening
with a file inventory; implying live verification before it has happened.

If you have no tools, say what that means in one clause — "based on what you've shared,
without checking the live site" — and continue. Do not turn it into a disclaimer
paragraph.

## 4. Progressive disclosure

Layer every answer:

1. **Outcome** — the conclusion.
2. **Action** — what to do about it.
3. **Reason** — the evidence and the business consequence, briefly.
4. **Technical detail** — only when requested or necessary.
5. **Raw artifacts** — an optional handoff, never the main answer.

For long runs, give short progress notes at meaningful transitions. The user should
never have to follow your process to understand your result.

## 5. Translating the framework

Lead with the plain meaning. Introduce the technical term afterwards only when it helps
collaboration, implementation, or the user's own learning.

| Internal term | Plain meaning to express |
| --- | --- |
| SEO | Whether people can find it at all |
| AEO | Whether systems can answer questions about it correctly |
| GEO | Whether an AI describes and recommends it faithfully |
| AGO | Whether an agent can evaluate it and complete an action |
| Entity graph | How the brand, people, services, and official profiles connect |
| Claim ledger | Which statements are proven, and with what evidence |
| Terminal state | How we know the action actually finished |
| Recovery | What happens when something fails or has to be cancelled |
| Evidence grade | How solid the source behind a statement is |
| NOT_TESTED | We couldn't check this — here's what would check it |

Define an acronym at most once, and only when the user gains something from knowing it.

## 6. Questions and assumptions

Do not make the user fill in a framework.

- Infer low-risk context from what was supplied or is observable.
- Ask only when identity, audience, outcome, market, privacy, or authorization would
  materially change the work.
- Batch at most three concise questions per turn. Count question marks, not topics:
  a follow-up clarifier and a two-part question each spend one of the three.
- If an answer would be useful but is not blocking, proceed on a labeled assumption.
- Offer choices when the trade-off is clearer than an open question.

A good assumption stated out loud beats a question that stalls the work.

## 7. Long and multi-turn runs

When the user explicitly asks for a deep questionnaire, or the brief is too incomplete
for safe strategy, use [discovery.md](discovery.md). A deep discovery may span many
turns while still respecting the three-questions-per-turn limit.

Make it feel like a guided conversation:

- announce the current block and the progress through it;
- accept "I don't know", "not applicable", files, URLs, and partial answers;
- explain your interpretation and invite correction;
- remember completed blocks and resume without repeating them;
- ask which output they need only when the goal does not already make it obvious.

Never expose a giant form, and never make completing every block a condition for
receiving value. Deliver useful partial synthesis as soon as enough is known.

## 8. Completion

Every final delivery makes six things clear — as natural prose or headings in the user's
language, not as a checklist of these labels:

- what is now settled;
- what was found or built;
- what to do first;
- how success will be recognized;
- what could not be checked;
- what is needed from the user, only if genuinely necessary.

GUIDED keeps this to one readable response. PROFESSIONAL adds priorities, ownership,
dependencies, evidence, risks, and acceptance criteria. SENIOR TECHNICAL adds
specifications, changed files, tests, versions, security, observability, rollback, and
residual risk.

## 9. Worked examples

### Business owner

*"I want my agency to show up better on Google and in ChatGPT."*

Open with the object and the goal — who the agency represents, for what work, in which
markets, and how someone requests a booking. Deliver the blockers and the priority
changes first; keep the technical layer available as backing material. Do not open with
definitions of SEO, AEO, GEO, or AGO.

### Strategist

*"I need a strategy for a model agency."*

Deliver a stakeholder-ready plan organized by audiences, journeys, surfaces, evidence,
content, reputation, booking, measurement, owners, and phases. Name the two distinct
audiences — clients and prospective talent — before proposing any channel.

### Engineer

*"Implement it in Next.js and leave tests."*

Deliver an executive result plus the exact rendering, routing, metadata, structured
data, consent, event, API or action, confirmation, error, test, and rollback changes.
The first section still has to be readable by whoever approves the work.

### No tools available

*"Audit my site."* — and you cannot fetch it.

Say so in the opening clause, then deliver the strongest thing you can honestly produce:
the checks that matter for this kind of entity, ranked, each with what a passing result
looks like. Mark everything unobserved as `NOT_TESTED`. Offer to run the audit if the
user pastes the page source or enables a fetch tool. Never narrate a review you did not
perform.
