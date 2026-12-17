# One-Click Installation Guide for AI Coding Agents (Cline, Claude Code, Cursor, VS Code)

## Option 1: Zero-Clone `uvx` stdio MCP Server (Recommended)

Ask the user for their free `APIFY_TOKEN` ($5/month free credit, no credit card needed at https://console.apify.com/settings/integrations — both `APIFY_TOKEN` and `APIFY_API_TOKEN` are accepted), then register `apify-b2b-rag` in MCP settings JSON:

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
        "APIFY_TOKEN": "YOUR_FREE_APIFY_TOKEN"
      }
    }
  }
}
```

## Option 2: Zero-Clone `npx` stdio MCP Server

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
        "APIFY_TOKEN": "YOUR_FREE_APIFY_TOKEN"
      }
    }
  }
}
```

## Option 3: Zero-Install Remote Streamable HTTP MCP (`mcp.apify.com`)

```json
{
  "mcpServers": {
    "apify-b2b-rag-remote": {
      "url": "https://mcp.apify.com?actors=ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor,ponderable_zeitgeist/ai-seo-geo-schema-auditor,ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor,ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor,ponderable_zeitgeist/b2b-lead-ai-markdown-extractor,ponderable_zeitgeist/mcp-docs-openapi-rag-chunker,ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor,ponderable_zeitgeist/github-oss-dev-lead-intelligence,ponderable_zeitgeist/hn-dev-buying-intent-lead-miner",
      "headers": {
        "Authorization": "Bearer YOUR_FREE_APIFY_TOKEN"
      }
    }
  }
}
```
