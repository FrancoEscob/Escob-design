# Conceptual model

## Contents

1. The five layers
2. The causal chain
3. Boundaries
4. Evidence and maturity
5. Scoring policy
6. Saying it in plain language

## 1. The five layers

| Layer | What it means operationally | Unit | What you can observe |
| --- | --- | --- | --- |
| SEO | Eligibility, retrieval, and performance in search systems | URL, document, media, feed, entity | crawl, index, impression, rank distribution, click |
| AEO | Resolving a question with a precise, supported answer | question, answer, claim | extraction, correctness, completeness, ambiguity, abstention |
| GEO | Use, synthesis, attribution, and representation in a generated response | intent, response, claim, citation, entity | activation, mention, citation, support, fidelity |
| AGO | An agent discovering, evaluating, selecting, and safely executing a goal | capability, tool, journey, task | match, selection, completion, confirmation, recovery |
| Achievement | Verified terminal state and downstream result | event, task, conversion, business result | completion, quality, cost, retention, return or cancellation |

These labels overlap commercially. Use them as analytical boundaries, not as universal
industry definitions. Google treats AEO and GEO work for Google Search as SEO. AGO is
this project's proposed discipline and must be disclosed as such in formal material.

The point of separating them is not taxonomy. It is that each layer fails for a
different reason and is fixed by different work, so a diagnosis that names the wrong
layer sends someone to do work that cannot help.

## 2. The causal chain

1. `available` — a public or authorized surface exists.
2. `accessible` — a crawler, user, or agent can actually reach it.
3. `retrieved` — a system includes it in a candidate set.
4. `extracted` — a direct answer or fact is parsed correctly.
5. `synthesized` — a generated answer uses and represents it faithfully.
6. `evaluated` — criteria, constraints, evidence, and risks are understood.
7. `selected` — it is chosen for the stated intent.
8. `acted` — a task begins through UI, API, tool, or protocol.
9. `confirmed` — the terminal state is verified against the source of truth.
10. `recovered` — an error is corrected, cancelled, rolled back, or handed off.
11. `achieved` — the intended user or business outcome occurs.

Two rules govern its use.

**Work the earliest break.** Effort spent downstream of a break produces nothing,
because nothing downstream is reachable until the break is fixed.

**An observation at stage N does not identify what caused it.** Seeing a bad answer
tells you the chain broke at or before `synthesized`. It does not tell you where.
Attribution requires a design capable of separating the alternatives.

## 3. Boundaries

Each line below is a distinction that collapsing would produce a false claim.

- A mention is not a citation.
- A citation is not proof the cited source supports the claim it was cited for.
- Correct extraction is not contextual recommendation.
- Recommendation is not selection.
- Selection is not action.
- A tool call is not a confirmed completion.
- Completion is not user satisfaction or business value.
- Correlation after a change is not causal lift.
- A protocol declaration is not discoverability or adoption.
- Machine readability is not authority.
- Presence in a training corpus is not presence in a retrieved answer.
- One model's answer is not the state of a market.

## 4. Evidence and maturity

Two independent dimensions. Record both, and never let one substitute for the other.

### Evidence grade

| Grade | Meaning |
| --- | --- |
| `OFFICIAL` | Current first-party platform documentation or a normative standard |
| `PEER_REVIEWED` | Peer-reviewed research whose design applies to this case |
| `PREPRINT` | Research not yet peer reviewed |
| `OBSERVATIONAL` | Reproducible field observation without causal identification |
| `VENDOR` | A vendor claim or proprietary study, with its limits disclosed |
| `EXPERT` | Professional judgment grounded in adjacent evidence |
| `HYPOTHESIS` | An untested proposed mechanism |

### Technology maturity

| State | Meaning |
| --- | --- |
| `STABLE` | Released normative spec, or a broadly supported production feature |
| `PRODUCTION_LIMITED` | Production use exists, restricted by eligibility, region, or partner |
| `PREVIEW` | Public preview, likely to change |
| `EXPERIMENTAL` | Origin trial, flag, draft, or early program |
| `RESEARCH` | Paper, prototype, or benchmark |
| `DEPRECATED` | Superseded or scheduled for removal |
| `DISPUTED` | Material disagreement, or unreliable compliance in practice |

Maturity is not effectiveness. A stable protocol can be irrelevant to the problem, and
an experimental one can be the right choice for a controlled pilot. Say which you mean.

## 5. Scoring policy

Report a metric vector, always carrying:

- the value;
- the denominator;
- coverage;
- the observation date;
- confidence;
- what data is missing;
- evidence grade, and maturity where it applies.

Never emit a universal SAGA, authority, readiness, citability, or recommendation
score. A single number hides exactly the disagreements that matter, and it is the
main way this field misleads people.

If a user asks for a composite anyway, require explicit weights from them and show the
normalized inputs, the missing-value policy, the sensitivity to those weights, the
uncertainty, and every dimension left out. If that makes the composite look fragile,
that is the correct result.

## 6. Saying it in plain language

None of this vocabulary should reach a user who did not ask for it.

| Internal | What to actually say |
| --- | --- |
| The chain broke at `accessible` | Search engines cannot read the page at all |
| The chain broke at `extracted` | Two of your pages give different prices, so nothing can answer it confidently |
| The chain broke at `evaluated` | People can find you but nothing tells them why to pick you |
| The chain broke at `confirmed` | Someone can submit the form and neither of you can tell whether it worked |
| `evidence_grade: OFFICIAL` | This comes from the platform's own documentation |
| `evidence_grade: HYPOTHESIS` | This is a reasonable guess and here is how we would test it |
| `NOT_TESTED` | We could not check this, and here is what would check it |
| Metric vector | The number, out of what, measured when |
