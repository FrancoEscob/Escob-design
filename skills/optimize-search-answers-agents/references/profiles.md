# Entity profiles

Identify the entity before prescribing anything. Most entities combine profiles: a
model agency is a brand, a service business, a roster of people, a portfolio, an
international operation, and a booking flow at the same time. Load every profile that
applies rather than forcing one label.

Each profile below lists what must be resolved, what to prioritize, and the mistake
that is specific to that entity type.

## Website

Resolve the canonical domain, owner, purpose, locale, intended audiences, page types,
rendering model, and target actions.

Prioritize technical access, content architecture, answer coverage, faithful
representation, and outcome events, in that order.

**Specific mistake:** auditing the site as a set of pages instead of as the surface of
an entity that also exists on platforms the owner does not control.

## Brand or organization

Resolve the organization, offers, names, subsidiaries, locations, products,
spokespeople, official profiles, independent evidence, and reputation-sensitive claims.

Prioritize cross-surface identity consistency and published comparison criteria.

**Specific mistake:** manufacturing consensus. A brand cannot establish its own market
position by asserting it. See [mentions.md](mentions.md).

## Person

Treat personal brands, creators, public figures, politicians, artists, experts, and
executives as distinct person profiles, never as a brand with a face. Resolve subtype,
role, audiences, intended outcome, evidence, time-sensitivity, consent, and the
public/private boundary before optimizing anything.

Read [person-profiles.md](person-profiles.md) for the full treatment.

**Specific mistake:** assuming the person sells something and wants maximum exposure.
Ask what improvement means to them first.

## Local business

Resolve service area, hours, categories, availability, and how someone actually
contacts or books.

Prioritize name, address, and service-area consistency across every platform profile,
then hours and categories, then reviews with real provenance, then the contact and
booking action.

**Specific mistake:** generating location pages for areas the business does not
genuinely serve, and inventing reviews. Both are detectable and both are worse than
having fewer pages.

## Ecommerce

Resolve product identity, variant modeling, price, currency, inventory, shipping,
returns, and merchant policies.

Prioritize feed freshness and accuracy, then checkout state, payment authorization,
order confirmation, cancellation, and post-purchase support.

Evaluate ACP, UCP, and AP2 only after the catalog, feed, and checkout fundamentals
work. See [protocols.md](protocols.md).

**Specific mistake:** a stale feed. It does not merely fail to help, it actively
publishes wrong prices and availability into systems that will quote them.

## SaaS or API

Resolve use cases, constraints, pricing and limits, and what the product explicitly
does not do.

Prioritize documentation, changelog, OpenAPI, stable identifiers, auth and scopes,
sandbox access, structured errors, idempotency, rate limits, webhooks, and an
observable completion state.

**Specific mistake:** documenting endpoints without documenting terminal states. An
agent that cannot confirm whether the thing happened cannot use the API safely.

## Agent, MCP, or A2A service

Resolve owner, purpose, capabilities, explicit non-capabilities, trust boundary, data
access, auth, scopes, version, endpoints, supported media, task lifecycle, errors,
human approval, and revocation.

**Specific mistake:** putting secrets or private capabilities in public metadata.
Anything in a manifest is public.

## Talent or model agency

A composite profile with two-sided acquisition. Model all of it:

- the umbrella brand and service business;
- a roster of people, each with individual identity and consent boundaries;
- a visual portfolio with rights, attribution, accessibility, and freshness;
- a local or international representation and booking operation.

Three distinct journeys, which must not be merged:

1. a client or casting team evaluating fit, market, category, availability, usage
   rights, territory, and how to book;
2. prospective talent evaluating legitimacy, representation terms, application
   requirements, privacy, safety, and what response to expect;
3. represented talent needing accurate, consented profiles and a way to update them.

Prioritize canonical agency identity and official contact; a filterable roster with
stable profile URLs; visible profile data that matches its structured data; image
licensing, consent, and a removal or update workflow; a booking flow with
confirmation, status, cancellation, and human handoff; an application flow for talent
kept separate from client booking; testimonials and client logos used with permission;
accessibility beyond a purely visual portfolio; and privacy-safe analytics.

Never imply exclusive representation, current availability, client work, measurements,
location, travel status, age, or booking terms without current authorized evidence.

**Consent is revocable, and that applies to adults too.** Represented talent of any
age retains rights over their own visibility, not only over their images. Every roster
requires:

- a standing, low-friction channel to withdraw or narrow consent at any time, usable
  by the person themselves and, for a minor, by their guardian;
- a documented response: what comes down, from where, within what time, including
  cached copies and third-party republication;
- an end-of-representation workflow that removes or de-indexes profiles when someone
  leaves, rather than leaving a stale page ranking for their name for years;
- consent recorded as current and traceable, not collected once and assumed
  permanent.

Discoverability that a person cannot revoke is not consent, it is exposure.

For minors, add: guardian consent **plus the minor's own age-appropriate assent**,
minimum necessary public data, no precise location or routine information, no
automated path by which an external system can contact or schedule them, and
applicable legal review of work permits, hour limits, and reinforced data processing.

**Specific mistake:** treating the roster as a product catalog. These are people with
individual rights over their own images, data, and continued visibility.

## Public or high-stakes organization

Resolve authority, jurisdiction, the official-source hierarchy, accessibility,
language, service eligibility, forms, deadlines, policy dates, archival status,
privacy, and safe human escalation.

Treat legal, medical, financial, education, and benefits information as high-stakes:
exactness outranks discoverability, and an out-of-date deadline or eligibility rule
causes direct harm.

**Specific mistake:** optimizing engagement on a channel whose job is to deliver
correct information to someone who needs it.
