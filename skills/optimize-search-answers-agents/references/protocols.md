# Protocol selection and maturity

Versions verified **2026-07-27**. Recheck [sources.md](sources.md) before implementing.

## 1. First, do you need one?

Most entities that ask for an agent protocol need something earlier in the chain. Work
through this before proposing any of them.

1. **Can a person complete the task in a browser today?** If not, fix that first. Every
   protocol below assumes a working underlying operation, and none of them creates one.
2. **Is the information correct and non-contradictory?** A protocol exposes your data
   faster, including the wrong parts.
3. **Does the action have a confirmable terminal state?** If nobody can verify whether
   the thing happened, exposing it to an agent makes an unverifiable action easier to
   trigger, which is worse than not exposing it.
4. **Does a client actually exist?** A declared interface nobody consumes is
   maintenance cost with no discovery benefit. Name the consumer before building.

If any of the first three fails, the answer is not a protocol. Say so plainly, and say
what to fix instead.

## 2. The options

| Interface | Best fit | Maturity | Do not confuse with |
| --- | --- | --- | --- |
| Semantic web UI | Human-first and browser-agent tasks | Stable baseline | Guaranteed agent success |
| OpenAPI 3.2.0 | Language-neutral HTTP API description | Stable spec | Discovery or authorization by itself |
| JSON Schema 2020-12 | Typed data contracts | Stable spec | Workflow semantics |
| MCP 2025-11-25 | Host-to-server resources, prompts, and tools | Stable released spec, ecosystem still moving | Search ranking, or A2A |
| MCP Registry | Public MCP server metadata discovery | Preview or ecosystem service, verify current guarantees | Endorsement or secure installation |
| A2A 1.0 | Independent agents, task lifecycle, streaming, delegation | Stable released spec | Tool calling inside one host |
| WebMCP | Visible browser-context tools declared by a page | Experimental proposed standard | Headless API or global discovery |
| ACP | Product feed and agentic checkout in the OpenAI ecosystem | Production-limited, participation rules apply | Generic payment authorization |
| UCP | Agentic commerce on Google surfaces, and interoperable commerce | Production-limited, newer open standard | Generic web SEO |
| AP2 0.2 | Verifiable user intent and payment mandates | Emerging open protocol | Catalog, discovery, or checkout on its own |

## 3. Choosing

- Start with an accessible UI, accurate data, feeds, and a documented API. This covers
  the large majority of real cases.
- Use **OpenAPI** for deterministic HTTP operations consumed by many clients.
- Use **MCP** when an AI host needs governed tools and resources, and the hosts you
  care about support it.
- Use **A2A** when an independently operated agent delegates to or collaborates with
  another, especially for long-running task lifecycles.
- Use **WebMCP** when a visible page must expose in-context operations and an eligible
  browser runtime exists. It needs an open browsing context and a direct visit, so it
  is not a discovery mechanism. Always keep a normal accessible flow as the fallback.
- Use **ACP** for OpenAI-oriented product discovery and checkout, when the merchant and
  region are eligible.
- Use **UCP** for Google-oriented commerce surfaces or a compatible open commerce path.
- Use **AP2** when verifiable payment authorization, mandates, and accountability are
  the actual problem. It pairs with commerce infrastructure rather than replacing it.

Several can coexist. What must not coexist is two state machines for the same
operation without a single source of truth, which is how an agent and a human end up
disagreeing about whether an order exists.

## 4. Contract requirements

Whichever you choose, pin the supported version and validate schemas against that
pinned version. Document capability negotiation, authentication, authorization,
scopes, consent, task state, timeouts, retry, idempotency, cancellation, error
mapping, observability, privacy, security review, and deprecation policy.

Treat any post-baseline draft or release candidate as separate from the latest
released spec until you have verified its release date and compatibility yourself.

## 5. Reporting maturity honestly

When a recommendation depends on a `PREVIEW`, `EXPERIMENTAL`, or `PRODUCTION_LIMITED`
interface, say so in the recommendation itself, not in a footnote. Include what
eligibility it requires, what happens if the program changes, and what the fallback is.

Never recommend a protocol because it is new, and never present adoption of one as
evidence of visibility, authority, or readiness. Declaring an interface is not the
same as anyone using it.
