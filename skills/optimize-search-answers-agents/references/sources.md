# Primary-source baseline

Every URL here was reachable on **2026-07-27**. Open the current page before
implementing anything version-sensitive: this file records where the truth lives, not
what it said on a given day.

Cite a source only for what it actually covers. A rule verified for one engine, one
locale, or one plan does not generalize to the others.

## Search and answer systems

- Google, optimizing for AI experiences:
  https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google, robots meta and `data-nosnippet`:
  https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
- Google, the full crawler and user-agent list, including `Google-Extended`:
  https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers
- Google, structured data features that are actually supported:
  https://developers.google.com/search/docs/appearance/structured-data/search-gallery
- Bing webmaster guidelines:
  https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a
- OpenAI crawler controls:
  https://developers.openai.com/api/docs/bots
- Anthropic crawler controls:
  https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Perplexity crawlers:
  https://docs.perplexity.ai/docs/resources/perplexity-crawlers

Use the crawler pages rather than assumptions. Indexing, training, and user-triggered
fetching are separate roles with separate user agents, and blocking one does not
block the others.

## Vocabularies

- Schema.org, the full type hierarchy: https://schema.org/docs/schemas.html

Schema.org defines far more than any search engine renders. What Schema.org allows and
what a platform supports are different questions, so check the platform's own feature
list before promising a result.

## Interface and agent protocols

- OpenAPI versions: https://spec.openapis.org/oas/
- JSON Schema current released draft: https://json-schema.org/specification
- MCP released specification: https://modelcontextprotocol.io/specification/2025-11-25
- MCP Registry charter:
  https://modelcontextprotocol.io/community/working-groups/registry
- A2A latest released specification: https://a2a-protocol.org/latest/specification/
- WebMCP: https://developer.chrome.com/docs/ai/webmcp

## Commerce and payments

- OpenAI ACP: https://developers.openai.com/commerce
- ACP specification: https://www.agenticcommerce.dev/docs
- Google UCP: https://developers.google.com/merchant/ucp
- AP2: https://ap2-protocol.org/

## Skill and agent formats

- Agent Skills, format and behavior:
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt

## Contested or frequently misrepresented

- `llms.txt` proposal: https://llmstxt.org/

This is a voluntary proposal, not a platform requirement. No major search engine
documents it as a ranking or eligibility signal. Present it as optional documentation
discovery for consumers that choose to support it, and never as something a site
needs in order to appear in AI answers.

## Research

- GEO, KDD 2024: https://arxiv.org/abs/2311.09735

Research establishes bounded observations under a stated design. It does not establish
a universal platform guarantee, and a result from one model, corpus, or year does not
transfer without argument.

## Keeping this current

Run the freshness check against a deliverable's evidence ledger rather than trusting
this file's date:

```bash
python scripts/check_source_freshness.py <deliverable>/evidence-ledger.json
```

Suggested maximum intervals, from [evidence-safety.md](evidence-safety.md): before
every production change for platform eligibility or security; 30 days for experiments,
previews, crawlers, and commerce programs; 90 days for stable official guidance.
