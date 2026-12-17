Created At: 2026-12-16T21:04:56+08:00
Completed At: 2026-12-16T21:04:56+08:00
Showing lines 1-105 of 105
1: # Apify B2B Lead, FinTech, Research & RAG MCP Server (10-in-1 Suite)
2: 
3: [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
4: [![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-blue)](https://modelcontextprotocol.io)
5: [![Glama MCP Server](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server)
6: [![RapidAPI Gateway](https://img.shields.io/badge/RapidAPI-OpenAPI_3.0_Live-0055da)](https://rapidapi.com/ZayneY0UNG/api/zeitgeist-ai-rag-and-b2b-data-suite)
7: [![Tools](https://img.shields.io/badge/Tools-10_Cloud_APIs-purple)](https://apify.com/ponderable_zeitgeist)
8: 
9: Zero-dependency **Model Context Protocol (MCP)** server & hosted **OpenAPI 3.0 REST Gateway** connecting **Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, Gemini CLI, LangChain, and n8n** to **10 specialized structured web intelligence, B2B buying/hiring intent, financial SEC EDGAR XBRL, scientific research, and RAG chunking cloud tools** — with zero local browser or proxy setup required.
10: 
11: ## Try Online & Inspect on Glama
12: 
13: <a href="https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server">
14:   <img width="380" height="200" src="https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server/badges/card.svg" alt="Apify B2B Lead, FinTech, Research & RAG MCP Server on Glama" />
15: </a>
16: 
17: Before installing locally, visit our [Glama MCP Server Listing](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server) where you can:
18: - Browse all 10 tool schemas, input parameters, and check our server's quality & security score
19: - Test the server interactively online using the [Glama MCP Inspector](https://glama.ai/mcp/inspector)
20: 
21: ## 10 Included Cloud Extraction & RAG Tools
22: 
23: | # | MCP Tool Name | REST Endpoint (`zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com`) | Capability & Structured Output | Apify Store Endpoint |
24: |---|---|---|---|---|
25: | 1 | `extract_b2b_contacts_and_markdown` | `POST /v1/b2b/lead-markdown` | Verified business emails, phone numbers, social links, 36+ SaaS tech-stack fingerprints & clean LLM Markdown | [B2B Email & Website to Markdown Scraper](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor) |
26: | 2 | `audit_ai_search_geo_and_seo` | `POST /v1/seo/ai-geo-schema-audit` | AI Search / Generative Engine Optimization (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `/llms.txt`), JSON-LD Schema.org & broken links | [AI Search (GEO) & Technical SEO Auditor](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor) |
27: | 3 | `chunk_docs_and_openapi_for_rag` | `POST /v1/rag/docs-openapi-chunker` | Token-bounded, code-fence-safe Markdown chunks + SHA-256 vector IDs from docs, sitemaps & OpenAPI 3.x specs | [Docs, Sitemap & OpenAPI RAG Chunker](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker) |
28: | 4 | `monitor_shopify_price_and_stock` | `POST /v1/ecommerce/shopify-price-stock` | Real-time Shopify & Schema.org SKU variant pricing, discounts, stock availability & 18-currency USD normalization | [Shopify & E-Commerce Price/Stock Monitor](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor) |
29: | 5 | `extract_github_repo_and_dev_leads` | `POST /v1/github/oss-dev-leads` | GitHub repository velocity, AI/MCP stack manifests, SPDX commercial license risk & public contributor leads | [GitHub Repo & Developer Lead Scraper](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence) |
30: | 6 | `extract_youtube_transcript_and_rag_chapters` | `POST /v1/youtube/transcript-rag-chapters` | Zero-browser YouTube transcripts, metadata, timestamped chapters & deep-linked Markdown RAG vector chunks | [YouTube Transcript & RAG Chapter Scraper](https://apify.com/ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor) |
31: | 7 | `mine_developer_buying_intent_leads` | `POST /v1/intent/hn-dev-buying-signals` | Hacker News, StackOverflow & Dev.to buying-intent, competitor-churn signals (0–100 score) & SDR outreach hooks | [HN, StackOverflow & Dev.to Buying-Intent Scraper](https://apify.com/ponderable_zeitgeist/hn-dev-buying-intent-lead-miner) |
32: | 8 | `extract_sec_edgar_filings_and_xbrl_rag` | `POST /v1/fintech/sec-edgar-xbrl-rag` | Official SEC EDGAR 10-K/10-Q/8-K filings, normalized US-GAAP XBRL fundamentals & Item-aware Markdown RAG chunks | [SEC EDGAR Filings & XBRL AI RAG Scraper](https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor) |
33: | 9 | `search_arxiv_pubmed_openalex_papers_rag` | `POST /v1/research/arxiv-pubmed-rag` | Concurrent arXiv, PubMed & OpenAlex scientific paper search, citation counts, open-access PDFs, BibTeX & RAG chunks | [arXiv, PubMed & OpenAlex Paper RAG Scraper](https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor) |
34: | 10 | `mine_b2b_hiring_intent_and_tech_stack_leads` | `POST /v1/b2b/hiring-intent-jobs` | Funded tech companies' Greenhouse ATS, Remotive & HN hiring-intent scores, 35+ AI/Cloud stack signals & USD salaries | `ponderable_zeitgeist/b2b-hiring-intent-tech-jobs-lead-miner` |
35: 
36: ## Quick Start
37: 
38: ### Option A — Hosted OpenAPI 3.0 REST Gateway (RapidAPI Hub — 50 Free Calls/Mo, Sub-Second Latency)
39: 
40: Call any of the 10 engines directly via HTTPS JSON without managing containers or MCP clients:
41: 
42: - **Interactive Playground & API Key**: [Zeitgeist AI RAG and B2B Data Suite on RapidAPI Hub](https://rapidapi.com/ZayneY0UNG/api/zeitgeist-ai-rag-and-b2b-data-suite)
43: 
44: ```bash
45: curl --request POST \
46:   --url https://zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com/v1/fintech/sec-edgar-xbrl-rag \
47:   --header 'Content-Type: application/json' \
48:   --header 'X-RapidAPI-Host: zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com' \
49:   --header 'X-RapidAPI-Key: YOUR_RAPIDAPI_KEY' \
50:   --data '{"tickers":["NVDA"],"forms":["10-K","10-Q"],"maxFilingsPerCompany":1,"includeXbrlMetrics":true}'
51: ```
52: 
53: ### Option B — Local `uvx` MCP Server (`stdio`, Zero Dependencies)
54: 
55: Get a free `APIFY_API_TOKEN` ($5/month free platform credit included) from [Apify Integrations](https://console.apify.com/settings/integrations), then add to `claude_desktop_config.json` or `.cursor/mcp.json`:
56: 
57: ```json
58: {
59:   "mcpServers": {
60:     "apify-b2b-rag": {
61:       "command": "uvx",
62:       "args": [
63:         "--from",
64:         "git+https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server",
65:         "apify-b2b-rag-mcp"
66:       ],
67:       "env": {
68:         "APIFY_API_TOKEN": "YOUR_APIFY_API_TOKEN"
69:       }
70:     }
71:   }
72: }
73: ```
74: 
75: ### Option C — Zero-Install Remote MCP Endpoint (`mcp.apify.com`)
76: 
77: ```json
78: {
79:   "mcpServers": {
80:     "apify-b2b-rag-remote": {
81:       "url": "https://mcp.apify.com?actors=ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/github-oss-dev-lead-intelligence,ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor,ponderable_zeitgeist/hn-dev-buying-intent-lead-miner,ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor,ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor",
82:       "headers": {
83:         "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
84:       }
85:     }
86:   }
87: }
88: ```
89: 
90: ### Option D — Gemini CLI Extension
91: 
92: ```bash
93: gemini extensions install https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server
94: ```
95: 
96: ## License
97: 
98: MIT License.
99: 
100: ## Self-Hosted Commercial Source Suite & n8n Workflows Pack (Instant Download)
101: 
102: Prefer air-gapped self-hosting with zero recurring SaaS usage fees, or ready-to-import commercial n8n workflows?
103: 
104: - **[10-in-1 Zero-Browser AI RAG & B2B Python + FastAPI + MCP Source Suite ($19)](https://6982433085133.gumroad.com/l/ai-rag-b2b-python-mcp-suite)** — Complete commercial Python source for all 10 extraction engines, FastAPI OpenAPI 3.0 Gateway, MCP Server, runnable Colab notebook, and commercial team license.
105: - **[3x Commercial n8n AI, SEC EDGAR XBRL & Shopify Automation Workflows Pack ($9)](https://6982433085133.gumroad.com/l/n8n-ai-sec-shopify-workflows)** — Production `.n8n.json` workflows (20-node SEC EDGAR XBRL Risk Alert, Competitor Shopify SKU Price/Stock Monitor, and B2B Contact + GEO Sales Router).
- **Hire Direct on Fiverr (Escrow-Protected, 24–48h Turnaround)**: [https://www.fiverr.com/zeitgeist_ai](https://www.fiverr.com/zeitgeist_ai) — custom Python/Playwright/Scrapling extractors, private MCP servers, and n8n AI automations.

## Companion Open-Source CLI & MCP Server

- **[shopify-price-ai-seo-mcp](https://github.com/yy3350008-lgtm/shopify-price-ai-seo-mcp)** — Zero-dependency Python CLI + stdio MCP Server dedicated to Shopify Competitor Price/Stock Monitoring and AI SEO / GEO (`llms.txt`, `GPTBot`/`ClaudeBot`, Schema.org) Website Auditing (includes instant `--demo` mode and GitHub Actions daily monitor template).
