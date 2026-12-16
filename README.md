# Apify B2B Lead, FinTech, Research & RAG MCP Server (10-in-1 Suite)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-blue)](https://modelcontextprotocol.io)
[![Glama MCP Server](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server)
[![RapidAPI Gateway](https://img.shields.io/badge/RapidAPI-OpenAPI_3.0_Live-0055da)](https://rapidapi.com/ZayneY0UNG/api/zeitgeist-ai-rag-and-b2b-data-suite)
[![Tools](https://img.shields.io/badge/Tools-10_Cloud_APIs-purple)](https://apify.com/ponderable_zeitgeist)

Zero-dependency **Model Context Protocol (MCP)** server & hosted **OpenAPI 3.0 REST Gateway** connecting **Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, Gemini CLI, LangChain, and n8n** to **10 specialized structured web intelligence, B2B buying/hiring intent, financial SEC EDGAR XBRL, scientific research, and RAG chunking cloud tools** — with zero local browser or proxy setup required.

## Try Online & Inspect on Glama

<a href="https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server">
  <img width="380" height="200" src="https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server/badges/card.svg" alt="Apify B2B Lead, FinTech, Research & RAG MCP Server on Glama" />
</a>

Before installing locally, visit our [Glama MCP Server Listing](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server) where you can:
- Browse all 10 tool schemas, input parameters, and check our server's quality & security score
- Test the server interactively online using the [Glama MCP Inspector](https://glama.ai/mcp/inspector)

## 10 Included Cloud Extraction & RAG Tools

| # | MCP Tool Name | REST Endpoint (`zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com`) | Capability & Structured Output | Apify Store Endpoint |
|---|---|---|---|---|
| 1 | `extract_b2b_contacts_and_markdown` | `POST /v1/b2b/lead-markdown` | Verified business emails, phone numbers, social links, 36+ SaaS tech-stack fingerprints & clean LLM Markdown | [B2B Email & Website to Markdown Scraper](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor) |
| 2 | `audit_ai_search_geo_and_seo` | `POST /v1/seo/ai-geo-schema-audit` | AI Search / Generative Engine Optimization (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `/llms.txt`), JSON-LD Schema.org & broken links | [AI Search (GEO) & Technical SEO Auditor](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor) |
| 3 | `chunk_docs_and_openapi_for_rag` | `POST /v1/rag/docs-openapi-chunker` | Token-bounded, code-fence-safe Markdown chunks + SHA-256 vector IDs from docs, sitemaps & OpenAPI 3.x specs | [Docs, Sitemap & OpenAPI RAG Chunker](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker) |
| 4 | `monitor_shopify_price_and_stock` | `POST /v1/ecommerce/shopify-price-stock` | Real-time Shopify & Schema.org SKU variant pricing, discounts, stock availability & 18-currency USD normalization | [Shopify & E-Commerce Price/Stock Monitor](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor) |
| 5 | `extract_github_repo_and_dev_leads` | `POST /v1/github/oss-dev-leads` | GitHub repository velocity, AI/MCP stack manifests, SPDX commercial license risk & public contributor leads | [GitHub Repo & Developer Lead Scraper](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence) |
| 6 | `extract_youtube_transcript_and_rag_chapters` | `POST /v1/youtube/transcript-rag-chapters` | Zero-browser YouTube transcripts, metadata, timestamped chapters & deep-linked Markdown RAG vector chunks | [YouTube Transcript & RAG Chapter Scraper](https://apify.com/ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor) |
| 7 | `mine_developer_buying_intent_leads` | `POST /v1/intent/hn-dev-buying-signals` | Hacker News, StackOverflow & Dev.to buying-intent, competitor-churn signals (0–100 score) & SDR outreach hooks | [HN, StackOverflow & Dev.to Buying-Intent Scraper](https://apify.com/ponderable_zeitgeist/hn-dev-buying-intent-lead-miner) |
| 8 | `extract_sec_edgar_filings_and_xbrl_rag` | `POST /v1/fintech/sec-edgar-xbrl-rag` | Official SEC EDGAR 10-K/10-Q/8-K filings, normalized US-GAAP XBRL fundamentals & Item-aware Markdown RAG chunks | [SEC EDGAR Filings & XBRL AI RAG Scraper](https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor) |
| 9 | `search_arxiv_pubmed_openalex_papers_rag` | `POST /v1/research/arxiv-pubmed-rag` | Concurrent arXiv, PubMed & OpenAlex scientific paper search, citation counts, open-access PDFs, BibTeX & RAG chunks | [arXiv, PubMed & OpenAlex Paper RAG Scraper](https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor) |
| 10 | `mine_b2b_hiring_intent_and_tech_stack_leads` | `POST /v1/b2b/hiring-intent-jobs` | Funded tech companies' Greenhouse ATS, Remotive & HN hiring-intent scores, 35+ AI/Cloud stack signals & USD salaries | `ponderable_zeitgeist/b2b-hiring-intent-tech-jobs-lead-miner` |

## Quick Start

### Option A — Hosted OpenAPI 3.0 REST Gateway (RapidAPI Hub — 50 Free Calls/Mo, Sub-Second Latency)

Call any of the 10 engines directly via HTTPS JSON without managing containers or MCP clients:

- **Interactive Playground & API Key**: [Zeitgeist AI RAG and B2B Data Suite on RapidAPI Hub](https://rapidapi.com/ZayneY0UNG/api/zeitgeist-ai-rag-and-b2b-data-suite)

```bash
curl --request POST \
  --url https://zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com/v1/fintech/sec-edgar-xbrl-rag \
  --header 'Content-Type: application/json' \
  --header 'X-RapidAPI-Host: zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com' \
  --header 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
  --data '{"tickers":["NVDA"],"forms":["10-K","10-Q"],"maxFilingsPerCompany":1,"includeXbrlMetrics":true}'
```

### Option B — Local `uvx` MCP Server (`stdio`, Zero Dependencies)

Get a free `APIFY_API_TOKEN` ($5/month free platform credit included) from [Apify Integrations](https://console.apify.com/settings/integrations), then add to `claude_desktop_config.json` or `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "apify-b2b-rag": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server",
        "apify-b2b-rag-mcp"
      ],
      "env": {
        "APIFY_API_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option C — Zero-Install Remote MCP Endpoint (`mcp.apify.com`)

```json
{
  "mcpServers": {
    "apify-b2b-rag-remote": {
      "url": "https://mcp.apify.com?actors=ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/github-oss-dev-lead-intelligence,ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor,ponderable_zeitgeist/hn-dev-buying-intent-lead-miner,ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor,ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option D — Gemini CLI Extension

```bash
gemini extensions install https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server
```

## License

MIT License.

## Self-Hosted Commercial Source Suite & n8n Workflows Pack (Instant Download)

Prefer air-gapped self-hosting with zero recurring SaaS usage fees, or ready-to-import commercial n8n workflows?

- **[10-in-1 Zero-Browser AI RAG & B2B Python + FastAPI + MCP Source Suite ($19)](https://6982433085133.gumroad.com/l/ai-rag-b2b-python-mcp-suite)** — Complete commercial Python source for all 10 extraction engines, FastAPI OpenAPI 3.0 Gateway, MCP Server, runnable Colab notebook, and commercial team license.
- **[3x Commercial n8n AI, SEC EDGAR XBRL & Shopify Automation Workflows Pack ($9)](https://6982433085133.gumroad.com/l/n8n-ai-sec-shopify-workflows)** — Production `.n8n.json` workflows (20-node SEC EDGAR XBRL Risk Alert, Competitor Shopify SKU Price/Stock Monitor, and B2B Contact + GEO Sales Router).
