# Third-party presence, mentions, and reputation

## Contents

1. Why owned surfaces are not enough
2. Source classes
3. Entity reconciliation
4. Earning presence
5. Prohibited tactics
6. Correcting what is already wrong
7. Measurement

## 1. Why owned surfaces are not enough

Generative and answer systems assemble a response from many documents, most of which the
entity does not control. A perfect website establishes what is *true* and gives every
other source something correct to agree with. It rarely, by itself, establishes what is
*said* about the entity.

This is the layer where most presence work fails: the site gets fixed, the third-party
record stays stale, contradictory, or absent, and the AI answer keeps reflecting the
third-party record.

Two consequences:

- For **comparative, reputational, or "best X" intents**, independent sources usually
  matter more than owned ones. A self-assertion cannot establish market position.
- For **identity and factual intents**, owned sources should be canonical and everything
  else should be consistent with them.

Fix contradiction before pursuing volume. One stale third-party profile stating a former
role, a closed location, or an old price does more damage than ten missing mentions.

## 2. Source classes

Each class answers a different kind of question. Do not treat them as interchangeable
"mentions".

| Class | Examples | Best for | Watch for |
| --- | --- | --- | --- |
| Encyclopedic / structured | Wikipedia, Wikidata, national registries | Identity, disambiguation, stable facts | Strict notability and conflict-of-interest rules |
| Community discussion | Reddit, Hacker News, Stack Overflow, vertical forums | Real audience language, objections, comparisons | Astroturfing is detectable and reputationally fatal |
| Video and audio | YouTube, podcasts | Demonstration, how-to intent, transcript-based retrieval | Transcripts and descriptions carry the retrievable text |
| Industry directories and comparators | Category listings, marketplaces, review platforms | Selection and shortlist intent | Data staleness; category miscategorization |
| Press and independent editorial | Trade press, local press, general media | Third-party credibility, notability evidence | Sponsored content presented as editorial |
| Professional and code platforms | LinkedIn, GitHub, package registries, docs hosts | Expertise, authorship, technical evaluation | Abandoned profiles reading as inactivity |
| Official records | Regulators, courts, electoral authorities, company registries | High-stakes verifiable status | Jurisdiction and effective dates |

Which classes matter is decided by the audience's actual question, not by reach. For a
local service business, the directory and review classes usually outrank press. For a
developer tool, community and code platforms usually outrank everything else.

## 3. Entity reconciliation

Before pursuing new mentions, make the entity resolvable:

- one canonical name plus a known, documented alias set;
- an explicit official-account graph, so impersonators and homonyms are separable;
- consistent core facts — role, category, location granularity, offer, status — across
  every surface the entity does control;
- a public disambiguation route when a homonym exists.

Wikidata and Wikipedia are reconciliation infrastructure, not a marketing channel.
Both apply notability standards the entity must genuinely meet, and both restrict
editing by people with a conflict of interest. Never edit an article about your own
entity: use the talk page, disclose the relationship, and supply independent sources.
Publishing verifiable, independently-covered facts is what makes an entry possible —
attempting to create one directly is how entities get flagged.

## 4. Earning presence

Order the work by what the audience is actually trying to decide:

1. **Correct the record.** Fix stale, wrong, or contradictory third-party facts first.
2. **Claim and complete** the profiles that already rank or already get cited for the
   entity's category.
3. **Be genuinely useful where the question is asked.** Participate with a disclosed
   identity where the entity has real expertise. One substantive answer beats fifty
   promotional posts.
4. **Create citable primary material** — original data, documented methods, reproducible
   results, clear definitions. Independent sources cite things that are worth citing.
5. **Earn independent coverage** through work that merits it, not through volume.

Presence in a source class is a hypothesis about how the audience decides, and it should
be recorded as such: expected mechanism, confidence, and the observation that would
disconfirm it.

## 5. Prohibited tactics

Never recommend, produce, or assist with:

- astroturfing, sockpuppets, or coordinated inauthentic posting;
- fake, incentivized-without-disclosure, or purchased reviews;
- paid placements presented as organic or editorial;
- fabricated endorsements, testimonials, client lists, or press quotes;
- conflict-of-interest editing of encyclopedic sources;
- review gating that solicits only positive feedback;
- manufactured consensus of any kind.

These fail on ethics, on platform policy, and increasingly on detection. They also poison
the exact corpus the entity is trying to be represented well in.

Discussing these tactics for detection, threat modeling, or defensive response is
legitimate. Providing operational instructions is not.

## 6. Correcting what is already wrong

For each incorrect third-party fact, record: the surface, the exact claim, the correct
claim, the primary evidence, the platform's correction mechanism, who owns the request,
and the expected latency.

Distinguish what is achievable:

- **Correctable** — your own claimed profiles and listings.
- **Requestable** — platform correction processes, editorial corrections, right of reply.
- **Not controllable** — independent editorial judgment, third-party opinion, documented
  criticism, other people's posts.

Never suppress lawful criticism or present removal as an available outcome when it is
not. For a person, weigh the correction against re-amplifying the original.

## 7. Measurement

Keep four things separate — collapsing them is the standard error in this field:

- **Mention** — the entity appears.
- **Citation** — a source is linked or attributed.
- **Support** — the cited source actually contains the claim it was cited for.
- **Representation** — the entity is described accurately and in the right context.

An increase in mentions with flat support or degraded representation is not progress.

Observe with the unit from [measurement.md](measurement.md), and treat every generative
observation as dated and conditional on engine, locale, and account state. Vendor
"visibility", "share of voice", and "authority" scores are unweighted proxies: report the
underlying counts and denominators instead, and never convert one model response into a
claim about durable reputation.

Useful metrics: contradiction rate across surfaces, stale-fact count, identity confusion
rate, correction latency, independent-source coverage by intent family, and
`claim_citation_alignment`.
