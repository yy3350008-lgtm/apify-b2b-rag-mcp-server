# Apify B2B Lead, Shopify, AI Search (GEO), SEC EDGAR XBRL & Scientific RAG MCP Server (9-in-1 Suite)

<!-- mcp-name: io.github.yy3350008-lgtm/apify-b2b-rag-mcp-server -->

[![Official MCP Registry v0.5.2](https://img.shields.io/badge/MCP_Registry-Official_v0.5.2-6e56cf?logo=anthropic)](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.yy3350008-lgtm%2Fapify-b2b-rag-mcp-server/versions/latest)
[![Glama MCP Server](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-1--Click_Install_MCP-007ACC?logo=visualstudiocode)](https://vscode.dev/redirect/mcp/install?name=apify-b2b-rag&config=%7B%22name%22%3A%22apify-b2b-rag%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22https%3A//github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl%22%2C%22apify-b2b-rag-mcp-server%22%5D%2C%22env%22%3A%7B%22APIFY_TOKEN%22%3A%22%22%7D%7D)
[![Install in VS Code Insiders](https://img.shields.io/badge/VS_Code_Insiders-Install_MCP-24bfa5?logo=visualstudiocode)](https://insiders.vscode.dev/redirect/mcp/install?name=apify-b2b-rag&config=%7B%22name%22%3A%22apify-b2b-rag%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22--from%22%2C%22https%3A//github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl%22%2C%22apify-b2b-rag-mcp-server%22%5D%2C%22env%22%3A%7B%22APIFY_TOKEN%22%3A%22%22%7D%7D)
[![Install in Cursor](https://img.shields.io/badge/Cursor-1--Click_Install_MCP-000000?logo=cursor)](https://cursor.com/en/install-mcp?name=apify-b2b-rag&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyItLWZyb20iLCJodHRwczovL2dpdGh1Yi5jb20veXkzMzUwMDA4LWxndG0vYXBpZnktYjJiLXJhZy1tY3Atc2VydmVyL3JlbGVhc2VzL2xhdGVzdC9kb3dubG9hZC9hcGlmeV9iMmJfcmFnX21jcF9zZXJ2ZXItMC41LjItcHkzLW5vbmUtYW55LndobCIsImFwaWZ5LWIyYi1yYWctbWNwLXNlcnZlciJdLCJlbnYiOnsiQVBJRllfVE9LRU4iOiIifX0%3D)
[![Release v0.5.2](https://img.shields.io/badge/Release-v0.5.2_(.whl_%2B_.mcpb)-blue)](https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**[English](README.md) · [简体中文 Showcase](README_ZH.md) · [Get Free `$5/mo` `APIFY_TOKEN` (No Credit Card)](https://console.apify.com/settings/integrations) · [SEC XBRL Benchmark on DEV.to](https://dev.to/yy3350008lgtm/stop-feeding-15-mb-ixbrl-html-to-llms-zero-clone-sec-edgar-xbrl-arxivpubmed-rag-via-mcp-in-1-3706) · [Shopify & GEO CI Guide on DEV.to](https://dev.to/yy3350008lgtm/automated-shopify-competitor-price-drift-ai-search-llmstxt-geo-ci-gate-in-1-line-503k)**

![Terminal Demo](assets/terminal-demo.svg)

## 1-Command Zero-Clone & Zero-API-Key Live Quickstart (`v0.5.2`)

**New in `v0.5.2` — Zero-API-Key Direct Single-Site Mode:** Extract **live** B2B emails, phones, social links, 30+ SaaS tech-stack tags, clean LLM/RAG Markdown, `/llms.txt` + `0–100` AI Search (GEO) audits, and RAG chunks on any public website immediately with **zero API keys** and **zero dependencies**. Need multi-domain batching (100+ sites), deep contact crawling, or residential anti-bot proxies? Set a free `APIFY_TOKEN` (**$5/month free starter credit, no credit card**) to auto-switch to Apify Cloud:

```bash
# 1) Zero-Clone & Zero-API-Key LIVE Single-Site Run (<1s via prebuilt wheel or git, no token needed)
uvx https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl b2b https://apify.com --format markdown
uvx https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl geo https://apify.com --format markdown
uvx https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl chunk https://apify.com/llms.txt --format markdown

# 2) npx — Node.js / TypeScript environments (uses system Python 3.10+)
npx -y github:yy3350008-lgtm/apify-b2b-rag-mcp-server demo

# 3) pip — Virtualenv / global CLI install
pip install https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify_b2b_rag_mcp_server-0.5.2-py3-none-any.whl
apify-b2b-rag-mcp-server demo
```

- **1-Click Free Token (`APIFY_TOKEN` or `APIFY_API_TOKEN` — both supported):** **[Copy your free token at Apify Console → Integrations](https://console.apify.com/settings/integrations)** (`$5/month` recurring free credit covers **1,000 to 10,000+ items/month**, no card needed).
- **1-Click Claude Desktop Extension (`.mcpb`):** Download [`apify-b2b-rag-mcp-server.mcpb`](https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server/releases/latest/download/apify-b2b-rag-mcp-server.mcpb) and double-click to install.

---

## 9 Live Public Cloud Actors — Free Browser Playground & Panorama Comparison

Click any Actor below to **test it free in your browser right now** (zero CLI or code required), or invoke it from Claude, Cursor, Windsurf, VS Code, Cline, Gemini CLI, LangChain, or n8n:

| # | Cloud Actor (Click to Try Free in Browser) | MCP Tool Name | Monthly Free Quota (`$5` Free Tier) | Structured Output & Primary Use Case |
|---|---|---|---|---|
| 1 | **[Shopify Competitor Price, Discount & SKU Monitor](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor)** | `monitor_shopify_price_and_stock` | **~6,250 items/mo free** (`$0.80/1K`) | Real-time Shopify prices, `compare_at` markdowns, SKU variant stock & 18-currency USD alerts |
| 2 | **[AI Search (GEO / AEO), `llms.txt` & Schema Auditor](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor)** | `audit_ai_search_geo_and_seo` | **~1,000 URLs/mo free** (`$5.00/1K`) | `0–100` GEO readiness score, `/llms.txt`, `GPTBot`/`ClaudeBot`/`PerplexityBot` & JSON-LD audit |
| 3 | **[SEC EDGAR 10-K/10-Q/8-K & US-GAAP XBRL RAG](https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor)** | `extract_sec_edgar_filings_and_xbrl_rag` | **~1,000 filings/mo free** (`$5.00/1K` filings + `$1.00/1K` chunks) | Normalized US-GAAP XBRL (`Revenue`, `YoY %`, `Op Margin`, `Cash`, `EPS`) + ~450-token Item tables |
| 4 | **[arXiv, PubMed & OpenAlex Paper & BibTeX RAG](https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor)** | `search_arxiv_pubmed_openalex_papers_rag` | **~1,660 papers/mo free** (`$3.00/1K` papers) | Concurrent literature search, impact scores, citation counts, open PDF URLs & BibTeX RAG chunks |
| 5 | **[B2B Email, Phone, Stack & Website-to-Markdown](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor)** | `extract_b2b_contacts_and_markdown` | **~1,250 domains/mo free** (`$4.00/1K`) | Verified business emails, phone numbers, social links, 36+ SaaS stack tags & clean LLM Markdown |
| 6 | **[Docs, Sitemap & OpenAPI 3.x RAG Chunker](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker)** | `chunk_docs_and_openapi_for_rag` | **~10,000 chunks/mo free** (`$0.50/1K`) | Code-fence-safe Markdown chunks, SHA-256 vector IDs & MCP resource URIs from docs/OpenAPI specs |
| 7 | **[YouTube Transcript, Chapters & AI RAG Scraper](https://apify.com/ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor)** | `extract_youtube_transcript_and_rag_chapters` | **~1,660 videos/mo free** (`$3.00/1K` videos) | Browserless YouTube transcripts, metadata, timestamped chapters & deep-linked RAG vector chunks |
| 8 | **[GitHub Repo Intelligence, SPDX & Dev Leads](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence)** | `extract_github_repo_and_dev_leads` | **~1,250 records/mo free** (`$4.00/1K`) | GitHub repo momentum, AI/MCP stack detection, SPDX commercial license risk & contributor leads |
| 9 | **[HN, StackOverflow & Dev.to Buying-Intent Miner](https://apify.com/ponderable_zeitgeist/hn-dev-buying-intent-lead-miner)** | `mine_developer_buying_intent_leads` | **~1,250 signals/mo free** (`$4.00/1K` signals) | Competitor-churn threads, `0–100` B2B buying-intent scores & personalized SDR outreach hooks |

---

## Connect to Claude Desktop, Cursor, Windsurf, Cline & VS Code

Grab your free API token at **[Apify Console → Integrations](https://console.apify.com/settings/integrations)** (both `APIFY_TOKEN` and `APIFY_API_TOKEN` environment variable names work automatically):

### Option A — Zero-Clone `uvx` stdio MCP (Recommended)
```json
{
  "mcpServers": {
    "apify-b2b-rag": {
      "command": "uvx",
      "args": [
        "git+https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server",
        "mcp"
      ],
      "env": {
        "APIFY_TOKEN": "apify_api_your_free_token_here"
      }
    }
  }
}
```

### Option B — Zero-Clone `npx` stdio MCP
```json
{
  "mcpServers": {
    "apify-b2b-rag": {
      "command": "npx",
      "args": [
        "-y",
        "github:yy3350008-lgtm/apify-b2b-rag-mcp-server",
        "mcp"
      ],
      "env": {
        "APIFY_TOKEN": "apify_api_your_free_token_here"
      }
    }
  }
}
```

### Option C — Zero-Install Remote Streamable HTTP MCP (`mcp.apify.com`)
```json
{
  "mcpServers": {
    "apify-b2b-rag-remote": {
      "url": "https://mcp.apify.com?actors=ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor,ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor,ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor,ponderable_zeitgeist/github-oss-dev-lead-intelligence,ponderable_zeitgeist/hn-dev-buying-intent-lead-miner",
      "headers": {
        "Authorization": "Bearer apify_api_your_free_token_here"
      }
    }
  }
}
```

### Option D — Gemini CLI & Glama Online Inspector
- **Gemini CLI:** `gemini extensions install https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server`
- **Glama Online Inspector:** [https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server)

---

## Companion Focused Zero-Clone CLI + GitHub Action Packages

Prefer a focused lightweight CLI + GitHub Action for CI/CD pipelines?
- **[`shopify-price-ai-seo-mcp`](https://github.com/yy3350008-lgtm/shopify-price-ai-seo-mcp)** — Dedicated Shopify Competitor Price/Stock Monitor & AI Search (`llms.txt` / GEO / Schema.org) PR CI Gate (`--fail-under-geo-score 80`).
- **[`sec-edgar-arxiv-rag-mcp`](https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp)** — Dedicated SEC EDGAR `10-K`/`10-Q` US-GAAP XBRL Peer Benchmark & arXiv / PubMed / OpenAlex Literature RAG CLI + MCP.

---

## Self-Hosted Commercial Source Suite & Ready-to-Import n8n Workflows

Prefer **air-gapped self-hosting** (zero recurring cloud API usage fees) or **ready-to-import `.n8n.json` automation workflows**?

- **[10-in-1 Zero-Browser AI RAG & B2B Python + FastAPI + MCP Source Suite ($19)](https://6982433085133.gumroad.com/l/ai-rag-b2b-python-mcp-suite)** — Complete standalone commercial Python source for all 10 extraction engines (SEC EDGAR XBRL, Shopify SKU, AI Search/GEO, arXiv/PubMed, B2B Contacts, OpenAPI RAG, YouTube, GitHub, HN Buying Intent), unified FastAPI OpenAPI 3.0 Gateway, stdio MCP Server, and runnable Google Colab notebook.
- **[3x Commercial n8n AI, SEC EDGAR XBRL & Shopify Automation Workflows Pack ($9)](https://6982433085133.gumroad.com/l/n8n-ai-sec-shopify-workflows)** — Production `.n8n.json` templates: 20-Node SEC EDGAR XBRL Financial Risk Alert -> Slack/Sheets, Competitor Shopify Multi-Variant Price-Drop & Restock Monitor -> Slack/Gmail, and Inbound Domain B2B Contact + GEO Score Sales Router.

## License

MIT — [LICENSE](LICENSE)
