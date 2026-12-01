# Implementation patterns

## Contents

1. Start with the contradiction audit
2. Search foundation
3. Canonical answer system
4. Evidence graph
5. Machine-readable interfaces
6. Crawler controls
7. Anti-patterns

## 1. Start with the contradiction audit

Before anything else, find where the entity contradicts itself. It is the cheapest
check available and it is almost always where the damage is.

For each fact that matters (price, hours, turnaround, coverage area, eligibility,
capacity, current role, availability), collect every place it appears: the site, the
platform profiles, the directories, the documentation, the PDF someone published in
2023, the third-party listings. Then compare.

A contradicted fact cannot be answered confidently by any system. It is worse than a
missing fact, because a missing fact produces an abstention while a contradicted one
produces a confident wrong answer that someone acts on.

Record each one as: the fact, every location and its stated value, which one is true,
who can change the others, and the expected latency of each correction.

Fix contradictions before adding anything new. Publishing more content on top of a
contradicted base multiplies the problem.

## 2. Search foundation

Nothing below matters if these fail.

- Return meaningful content and correct status codes without requiring fragile
  interaction. If the primary content only exists after a click, a scroll, or a
  script that a fetcher will not run, treat it as absent.
- Preserve an indexable textual equivalent for meaningful visual or interactive
  content. An image of your price list is not a price list.
- Maintain crawl controls, canonicals, sitemap coverage, internal links, and locale
  or hreflang where applicable. One canonical target per piece of content, and it must
  agree with the sitemap and the internal links pointing at it.
- Use titles and headings that describe what the page is actually for. Six pages
  titled the same thing compete with each other and none of them reads as the answer
  to a specific question.
- Improve performance and accessibility because users need it. Do not claim a direct
  generative ranking effect from either without evidence.
- Apply structured data only for supported types and only for facts visible on the
  page.
- Maintain current vertical feeds when a product, local, job, event, or media
  ecosystem depends on them. A stale feed is an active source of wrong answers.

### Common symptoms and their real cause

| Symptom | Usual cause | Stage |
| --- | --- | --- |
| Nothing indexed | Blocked, non-200, or content only exists after script execution | `accessible` |
| Indexed but never shown | No page targets the question anyone actually asks | `retrieved` |
| Wrong facts in answers | Contradiction across surfaces, or stale third-party data | `extracted` |
| Right facts, wrong framing | No comparison or selection criteria published anywhere | `evaluated` |
| Chosen, then nothing happens | The action requires interaction a machine cannot complete | `acted` |
| Cannot tell if it worked | No confirmable terminal state exists | `confirmed` |

## 3. Canonical answer system

Create one answer record per stable question:

- the canonical question and its real-world variants;
- audience and intent;
- the short answer, stated plainly;
- the qualifiers and exceptions that make it true;
- linked claims and evidence;
- owner and review date;
- the canonical public surface where it lives;
- what must never be included, for privacy or legal reasons.

Write for a human reader. Do not optimize arbitrary token, sentence, or paragraph
lengths as if they were universal rules; no platform documents such a threshold.

The qualifier is not optional decoration. "USD 24 per month" and "USD 24 per
workspace per month, taxes excluded, billed monthly" are different claims, and the
second one is the one that survives being quoted by a system that strips context.

Include the questions you would rather not answer. If pricing, eligibility, or
turnaround has no canonical answer, the answer gets invented somewhere else.

## 4. Evidence graph

Represent:

`entity → makes claim → supported by evidence → published on surface → valid during
time range → reviewed by owner`

Prefer direct first-party evidence for owned facts, and independent evidence for
comparative or reputation claims. A self-assertion never establishes market
leadership, quality, or consensus, no matter how it is worded.

Every volatile claim carries a review date. A claim whose review date has passed is
treated as unverified until rechecked, not as still true.

## 5. Machine-readable interfaces

Choose the least complex reliable interface. Each step up costs maintenance and adds
failure modes.

1. semantic HTML and accessible forms;
2. stable URLs, feeds, and downloadable data;
3. a documented HTTP API with OpenAPI and JSON Schema;
4. browser-scoped WebMCP for visible page tools;
5. MCP for host-to-service context and tools;
6. A2A for remote agent collaboration and long-running tasks;
7. a vertical commerce or payment protocol when the ecosystem requires it.

See [protocols.md](protocols.md) for when each is appropriate and how mature it is.

For every exposed action, define:

- its exact purpose, and explicitly what it does not do;
- typed required and optional inputs, with constraints and examples;
- authorization and scopes;
- a dry-run or quote step where the action has material consequences;
- idempotency and replay behavior;
- the terminal success state, and how a caller confirms it;
- a structured error taxonomy, not prose error strings;
- cancel, retry, rollback, and human-handoff behavior;
- version and deprecation policy;
- trace identifiers that carry no sensitive payload.

An action without a confirmable terminal state is not usable by an agent, whatever
protocol wraps it.

## 6. Crawler controls

Maintain a matrix by role, because one robots rule does not govern all of them:

- search indexing;
- model training;
- user-triggered fetch or browse;
- previews and snippets;
- platform-specific commerce or feed ingestion.

Verify current user agents and behavior from official documentation before writing a
rule ([sources.md](sources.md)). Blocking training while intending to allow answer
citation, or the reverse, is a common and expensive mistake.

`llms.txt` may be a voluntary documentation-discovery aid for consumers that support
it. It is not a ranking requirement, not an AI-feature requirement, and not a
substitute for crawlable pages, sitemaps, feeds, or APIs.

## 7. Anti-patterns

Reject these, and name the alternative rather than only refusing:

| Do not | Instead |
| --- | --- |
| Keyword-stuffed or templated location pages | One real page per location with genuinely distinct information |
| Structured data asserting what the page does not show | Publish the fact visibly, then mark it up |
| FAQ blocks written for markup rather than for readers | Answer the questions people actually ask, in prose |
| Scaled thin content across an intent list | Fewer pages that fully resolve a question |
| Hidden text, cloaking, or doorway pages | Nothing. There is no legitimate version |
| Padding an answer to hit a length target | The shortest complete answer with its qualifiers |
| Publishing an unverified claim to look competitive | State what is provable, and what evidence would extend it |
