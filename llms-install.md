# One-Click Installation Guide for AI Coding Agents (Cline, Claude Code, Cursor)

## Option 1: Zero-Dependency Python stdio MCP Server (`uvx` or `pipx`)

Ask the user for their `APIFY_API_TOKEN` (free $5/month credit at https://console.apify.com/settings/integrations), then register `apify-b2b-rag` in the MCP settings JSON:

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

## Option 2: Zero-Install Remote Streamable MCP (`mcp.apify.com`)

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

## Option 3: Hosted OpenAPI 3.0 REST Gateway (RapidAPI Hub — 50 Free Calls/Month)

- Playground & Key: https://rapidapi.com/ZayneY0UNG/api/zeitgeist-ai-rag-and-b2b-data-suite
- Host: `zeitgeist-ai-rag-and-b2b-data-suite.p.rapidapi.com`
