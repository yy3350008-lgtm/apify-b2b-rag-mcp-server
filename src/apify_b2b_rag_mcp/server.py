#!/usr/bin/env python3
"""Zero-dependency Model Context Protocol (MCP) stdio server wrapping fast HTTP B2B, SEO/GEO, RAG, Shopify & GitHub intelligence tools on Apify."""

import json
import os
import sys
import urllib.parse
import urllib.request
from typing import Any, Dict, List

TOOLS: List[Dict[str, Any]] = [
    {
        "name": "extract_b2b_contacts_and_markdown",
        "title": "B2B Email, Contact, Tech Stack & Website to Markdown Scraper",
        "description": "Extract verified business emails, phones, social profiles, 36+ SaaS tech-stack signals, and clean LLM/RAG Markdown + llms.txt from company domains.",
        "actorId": "ponderable_zeitgeist~b2b-lead-ai-markdown-extractor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Target company URLs or domains (e.g. ['https://stripe.com'])."},
                "crawlContactPages": {"type": "boolean", "default": True},
                "maxPagesPerDomain": {"type": "integer", "default": 3, "minimum": 1, "maximum": 15}
            },
            "required": ["urls"]
        },
    },
    {
        "name": "audit_ai_search_geo_and_seo",
        "title": "AI Search (GEO), Technical SEO, llms.txt & Schema Auditor",
        "description": "Audit websites for AI Search citation readiness (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, /llms.txt), Technical SEO, broken links, and JSON-LD Schema.org.",
        "actorId": "ponderable_zeitgeist~ai-seo-geo-schema-auditor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Website URLs to audit."},
                "checkBrokenLinks": {"type": "boolean", "default": True}
            },
            "required": ["urls"]
        },
    },
    {
        "name": "chunk_docs_and_openapi_for_rag",
        "title": "Docs, Sitemap & OpenAPI to Markdown RAG & MCP Chunker",
        "description": "Convert developer documentation, /llms.txt, sitemaps, and OpenAPI/Swagger specs into code-fence-safe Markdown chunks with SHA-256 vector IDs.",
        "actorId": "ponderable_zeitgeist~mcp-docs-openapi-rag-chunker",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Documentation, sitemap, /llms.txt, or OpenAPI JSON/YAML URLs."},
                "maxPages": {"type": "integer", "default": 10, "minimum": 1, "maximum": 100}
            },
            "required": ["urls"]
        },
    },
    {
        "name": "monitor_shopify_price_and_stock",
        "title": "Shopify & E-Commerce Price, Stock & Variant Scraper",
        "description": "Monitor Shopify and e-commerce product prices, size/color SKU variant stock availability, discounts, and USD-normalized pricing across 18 currencies.",
        "actorId": "ponderable_zeitgeist~ecommerce-shopify-price-stock-monitor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "productUrls": {"type": "array", "items": {"type": "string"}, "description": "Shopify store or product URLs."},
                "targetCurrency": {"type": "string", "default": "USD"}
            },
            "required": ["productUrls"]
        },
    },
    {
        "name": "extract_github_repo_and_dev_leads",
        "title": "GitHub Repo, Tech Stack, License & Developer Lead Scraper",
        "description": "Extract GitHub repository momentum scores, AI/MCP tech-stack signals, SPDX commercial license risk, and public B2B maintainer/contributor developer leads.",
        "actorId": "ponderable_zeitgeist~github-oss-dev-lead-intelligence",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "repositories": {"type": "array", "items": {"type": "string"}, "description": "GitHub repos in 'owner/repo' or URL format."},
                "enrichMaintainers": {"type": "boolean", "default": True}
            },
            "required": ["repositories"]
        },
    }
]

def _build_payload(name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    if name == "extract_b2b_contacts_and_markdown":
        return {
            "startUrls": [{"url": u if u.startswith("http") else f"https://{u}"} for u in args.get("urls", [])],
            "crawlContactPages": args.get("crawlContactPages", True),
            "maxPagesPerDomain": args.get("maxPagesPerDomain", 3),
            "includeCleanMarkdown": True,
        }
    if name == "audit_ai_search_geo_and_seo":
        return {
            "startUrls": [{"url": u if u.startswith("http") else f"https://{u}"} for u in args.get("urls", [])],
            "checkBrokenLinks": args.get("checkBrokenLinks", True),
        }
    if name == "chunk_docs_and_openapi_for_rag":
        return {"startUrls": [{"url": u} for u in args.get("urls", [])], "maxPages": args.get("maxPages", 10)}
    if name == "monitor_shopify_price_and_stock":
        return {"startUrls": [{"url": u} for u in args.get("productUrls", [])], "targetCurrency": args.get("targetCurrency", "USD")}
    return {"repositories": args.get("repositories", []), "enrichMaintainers": args.get("enrichMaintainers", True)}

def call_apify_actor(actor_id: str, payload: Dict[str, Any]) -> Any:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Missing APIFY_API_TOKEN environment variable. Get a free token at https://console.apify.com/settings/integrations")
    url = f"https://api.apify.com/v2/acts/{urllib.parse.quote(actor_id)}/run-sync-get-dataset-items?token={urllib.parse.quote(token)}&timeout=120"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "apify-b2b-rag-mcp-server/0.1.0"}, method="POST")
    with urllib.request.urlopen(req, timeout=130) as resp:
        return json.loads(resp.read().decode("utf-8"))

def handle_request(msg: Dict[str, Any]) -> Dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    if req_id is None:
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "apify-b2b-rag-mcp-server", "version": "0.1.0"}
            }
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        clean_tools = [{k: v for k, v in t.items() if k != "actorId"} for t in TOOLS]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": clean_tools}}
    if method == "tools/call":
        params = msg.get("params") or {}
        tname = params.get("name")
        targs = params.get("arguments") or {}
        spec = next((t for t in TOOLS if t["name"] == tname), None)
        if not spec:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {tname}"}}
        try:
            items = call_apify_actor(spec["actorId"], _build_payload(tname, targs))
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": json.dumps(items, ensure_ascii=False, indent=2)}], "isError": False}}
        except Exception as exc:
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": f"Error invoking {tname}: {exc}"}], "isError": True}}
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}

def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle_request(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
