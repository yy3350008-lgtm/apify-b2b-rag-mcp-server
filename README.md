# Apify B2B Lead, FinTech, Research & RAG MCP Server (10-in-1 Suite)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-blue)](https://modelcontextprotocol.io)
[![Tools](https://img.shields.io/badge/Tools-10_Cloud_APIs-purple)](https://apify.com/ponderable_zeitgeist)

Zero-dependency **Model Context Protocol (MCP)** server connecting **Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, and Gemini CLI** to **10 specialized structured web intelligence, B2B buying/hiring intent, financial SEC EDGAR XBRL, scientific research, and RAG chunking cloud tools** — with zero local browser or proxy setup required.

## 10 Included MCP Tools

| # | MCP Tool Name | Capability & Structured Output | Cloud Actor Endpoint |
|---|---|---|---|
| 1 | `extract_b2b_contacts_and_markdown` | Verified business emails, phone numbers, social links, 36+ SaaS tech-stack fingerprints & clean LLM Markdown | [B2B Email & Website to Markdown Scraper](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor) |
| 2 | `audit_ai_search_geo_and_seo` | AI Search / Generative Engine Optimization (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `/llms.txt`), JSON-LD Schema.org & broken links | [AI Search (GEO) & Technical SEO Auditor](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor) |
| 3 | `chunk_docs_and_openapi_for_rag` | Token-bounded, code-fence-safe Markdown chunks + SHA-256 vector IDs from docs, sitemaps & OpenAPI 3.x specs | [Docs, Sitemap & OpenAPI RAG Chunker](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker) |
| 4 | `monitor_shopify_price_and_stock` | Real-time Shopify & Schema.org SKU variant pricing, discounts, stock availability & 18-currency USD normalization | [Shopify & E-Commerce Price/Stock Monitor](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor) |
| 5 | `extract_github_repo_and_dev_leads` | GitHub repository velocity, AI/MCP stack manifests, SPDX commercial license risk & public contributor leads | [GitHub Repo & Developer Lead Scraper](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence) |
| 6 | `extract_youtube_transcript_and_rag_chapters` | Zero-browser YouTube transcripts, metadata, timestamped chapters & deep-linked Markdown RAG vector chunks | `ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor` |
| 7 | `mine_developer_buying_intent_leads` | Hacker News, StackOverflow & Dev.to buying-intent, competitor-churn signals (0–100 score) & SDR outreach hooks | `ponderable_zeitgeist/hn-dev-buying-intent-lead-miner` |
| 8 | `extract_sec_edgar_filings_and_xbrl_rag` | Official SEC EDGAR 10-K/10-Q/8-K filings, normalized US-GAAP XBRL fundamentals & Item-aware Markdown RAG chunks | `ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor` |
| 9 | `search_arxiv_pubmed_openalex_papers_rag` | Concurrent arXiv, PubMed & OpenAlex scientific paper search, citation counts, open-access PDFs, BibTeX & RAG chunks | `ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor` |
| 10 | `mine_b2b_hiring_intent_and_tech_stack_leads` | Funded tech companies' Greenhouse ATS, Remotive & HN hiring-intent scores, 35+ AI/Cloud stack signals & USD salaries | `ponderable_zeitgeist/b2b-hiring-intent-tech-jobs-lead-miner` |

## Quick Start

### Option A — Local `uvx` (`stdio`, Zero Dependencies)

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

### Option B — Zero-Install Remote MCP Endpoint (`mcp.apify.com`)

```json
{
  "mcpServers": {
    "apify-b2b-rag-remote": {
      "url": "https://mcp.apify.com?actors=ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/github-oss-dev-lead-intelligence",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

### Option C — Gemini CLI Extension

```bash
gemini extensions install https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server
```

## License

MIT License.
