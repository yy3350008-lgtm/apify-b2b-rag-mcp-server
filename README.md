# Apify B2B Lead, AI SEO (GEO), RAG Chunker & E-Commerce MCP Server

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-blue.svg)](https://modelcontextprotocol.io)

Zero-dependency **Model Context Protocol (MCP)** server (supports both local stdio via uvx / Python and zero-install Remote SSE via mcp.apify.com) giving Claude Desktop, Cursor, Windsurf, Cline, and Gemini CLI instant access to 5 ultra-fast, browserless HTTP data intelligence tools:

| MCP Tool | What It Does | Underlying Apify Store Actor |
| :--- | :--- | :--- |
| extract_b2b_contacts_and_markdown | Extracts verified business emails, phones, LinkedIn/X profiles, 36+ SaaS tech-stack signals & clean LLM Markdown / llms.txt from domains | [B2B Email, Contact, Tech Stack & Website to Markdown Scraper](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor) |
| audit_ai_search_geo_and_seo | Audits URLs for AI Search citation readiness (GPTBot, ClaudeBot, PerplexityBot, /llms.txt), On-Page SEO, broken links & Schema.org | [AI Search (GEO), Technical SEO, llms.txt & Schema Auditor](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor) |
| chunk_docs_and_openapi_for_rag | Converts developer docs, /llms.txt, sitemaps & OpenAPI/Swagger specs into code-fence-safe Markdown chunks with SHA-256 vector IDs | [Docs, Sitemap & OpenAPI to Markdown RAG & MCP Chunker](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker) |
| monitor_shopify_price_and_stock | Tracks Shopify & e-commerce prices, SKU size/color variant inventory, discounts & 18-currency USD normalization | [Shopify & E-Commerce Price, Stock & Variant Scraper](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor) |
| extract_github_repo_and_dev_leads | Extracts GitHub repo growth velocity, AI/MCP stack fingerprints, SPDX commercial license risk & B2B maintainer leads | [GitHub Repo, Tech Stack, License & Developer Lead Scraper](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence) |

## Quick Start

Get a free API token (includes $5/month free Apify platform credits) at [Apify Console Integrations](https://console.apify.com/settings/integrations).

### Option A: Local stdio via uvx (Claude Desktop / Cursor / Windsurf / Cline)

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

### Option B: Zero-Install Remote SSE Server (mcp.apify.com)

```json
{
  "mcpServers": {
    "apify-b2b-rag-remote": {
      "url": "https://mcp.apify.com/sse?actors=ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/github-oss-dev-lead-intelligence",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

## License

MIT
