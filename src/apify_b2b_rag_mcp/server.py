#!/usr/bin/env python3
"""Zero-dependency Model Context Protocol (MCP) stdio server wrapping 10 specialized B2B lead, GEO/SEO, SEC EDGAR XBRL, arXiv/PubMed, YouTube, Shopify, GitHub & RAG tools on Apify."""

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
                "crawlContactPages": {"type": "boolean", "default": True, "description": "Whether to crawl /contact, /about, /pricing, and /llms.txt pages for deeper contact discovery."},
                "maxPagesPerDomain": {"type": "integer", "default": 3, "minimum": 1, "maximum": 15, "description": "Maximum number of internal pages to crawl per target domain."}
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
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Website URLs to audit for AI Search (GEO) and technical SEO readiness."},
                "checkBrokenLinks": {"type": "boolean", "default": True, "description": "Whether to verify outbound and internal links for HTTP 4xx/5xx errors."}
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
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Documentation, sitemap, /llms.txt, or OpenAPI JSON/YAML URLs to chunk for RAG."},
                "maxPages": {"type": "integer", "default": 10, "minimum": 1, "maximum": 100, "description": "Maximum documentation pages or endpoints to fetch and chunk."}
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
                "productUrls": {"type": "array", "items": {"type": "string"}, "description": "Shopify storefront or product URLs to monitor."},
                "targetCurrency": {"type": "string", "default": "USD", "description": "Three-letter ISO currency code for normalized price output (e.g. 'USD', 'EUR')."}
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
                "repositories": {"type": "array", "items": {"type": "string"}, "description": "GitHub repositories in 'owner/repo' or full GitHub URL format."},
                "enrichMaintainers": {"type": "boolean", "default": True, "description": "Whether to enrich public maintainer profiles, organizations, and contact links."}
            },
            "required": ["repositories"]
        },
    },
    {
        "name": "extract_youtube_transcript_and_rag_chapters",
        "title": "YouTube Transcript, Timestamped Chapters & AI RAG Scraper",
        "description": "Extract clean YouTube video transcripts, metadata, timestamped chapters, and deep-linked Markdown RAG chunks with SHA-256 vector IDs without a browser.",
        "actorId": "ponderable_zeitgeist~youtube-transcript-rag-chapter-extractor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "videoUrls": {"type": "array", "items": {"type": "string"}, "description": "YouTube watch URLs or 11-character video IDs."},
                "preferredLanguages": {"type": "array", "items": {"type": "string"}, "default": ["en", "zh-Hans", "zh"], "description": "Ordered list of preferred subtitle language codes."}
            },
            "required": ["videoUrls"]
        },
    },
    {
        "name": "mine_developer_buying_intent_leads",
        "title": "Hacker News, StackOverflow & Dev.to Buying-Intent Lead Miner",
        "description": "Mine Hacker News stories & comments, StackOverflow, and Dev.to for B2B SaaS buying intent, competitor-churn signals, pain points (0-100 score), and SDR outreach hooks.",
        "actorId": "ponderable_zeitgeist~hn-dev-buying-intent-lead-miner",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "keywords": {"type": "array", "items": {"type": "string"}, "description": "Competitor names, SaaS categories, or developer pain-point phrases to monitor."},
                "sources": {"type": "array", "items": {"type": "string"}, "default": ["hn_stories", "hn_comments", "devto", "stackoverflow"], "description": "Developer community sources to query concurrently."}
            },
            "required": ["keywords"]
        },
    },
    {
        "name": "extract_sec_edgar_filings_and_xbrl_rag",
        "title": "SEC EDGAR 10-K, 10-Q & 8-K Filings, US-GAAP XBRL & AI RAG Scraper",
        "description": "Extract official SEC EDGAR 10-K, 10-Q & 8-K filings, normalized US-GAAP XBRL financial metrics (Revenue, YoY, Net Income, Cash, Diluted EPS), and Item-aware Markdown RAG chunks.",
        "actorId": "ponderable_zeitgeist~sec-edgar-financial-filings-ai-rag-extractor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "tickersOrCiks": {"type": "array", "items": {"type": "string"}, "description": "US stock tickers (e.g. ['NVDA', 'AAPL', 'MSFT']) or 10-digit SEC CIKs."},
                "formTypes": {"type": "array", "items": {"type": "string"}, "default": ["10-K", "10-Q", "8-K"], "description": "SEC EDGAR filing form types to retrieve."}
            },
            "required": ["tickersOrCiks"]
        },
    },
    {
        "name": "search_arxiv_pubmed_openalex_papers_rag",
        "title": "arXiv, PubMed & OpenAlex Scientific Paper, Citation & AI RAG Scraper",
        "description": "Search arXiv, PubMed / Europe PMC, and OpenAlex concurrently for peer-reviewed scientific papers, citation counts, open-access PDFs, BibTeX, and vector-indexed RAG chunks.",
        "actorId": "ponderable_zeitgeist~arxiv-pubmed-research-paper-rag-extractor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "queries": {"type": "array", "items": {"type": "string"}, "description": "Scientific, AI/ML, quantitative finance, or biomedical search queries."},
                "sources": {"type": "array", "items": {"type": "string"}, "default": ["arxiv", "pubmed", "openalex"], "description": "Academic literature databases to query concurrently."}
            },
            "required": ["queries"]
        },
    },
    {
        "name": "mine_b2b_hiring_intent_and_tech_stack_leads",
        "title": "B2B Hiring-Intent, Tech-Stack & AI Job Board Lead Scraper",
        "description": "Mine funded tech companies' Greenhouse ATS job boards, Remotive, and Hacker News Who-is-Hiring for B2B hiring intent (0-100), 35+ AI/Cloud/Data tech-stack tags, USD salaries, and outreach hooks.",
        "actorId": "ponderable_zeitgeist~b2b-hiring-intent-tech-jobs-lead-miner",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "roleKeywords": {"type": "array", "items": {"type": "string"}, "description": "Target role or tech keywords (e.g. ['AI', 'Machine Learning', 'Data', 'Platform'])."},
                "greenhouseBoards": {"type": "array", "items": {"type": "string"}, "default": ["anthropic", "stripe", "cloudflare", "vercel"], "description": "Greenhouse ATS company board tokens to scan for live technical roles."}
            },
            "required": ["roleKeywords"]
        },
    },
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
    if name == "extract_github_repo_and_dev_leads":
        return {"repositories": args.get("repositories", []), "enrichMaintainers": args.get("enrichMaintainers", True)}
    if name == "extract_youtube_transcript_and_rag_chapters":
        return {"videoUrls": args.get("videoUrls", []), "preferredLanguages": args.get("preferredLanguages", ["en", "zh-Hans", "zh"])}
    if name == "mine_developer_buying_intent_leads":
        return {"keywords": args.get("keywords", []), "sources": args.get("sources", ["hn_stories", "hn_comments", "devto", "stackoverflow"])}
    if name == "extract_sec_edgar_filings_and_xbrl_rag":
        return {"tickersOrCiks": args.get("tickersOrCiks", []), "formTypes": args.get("formTypes", ["10-K", "10-Q", "8-K"])}
    if name == "search_arxiv_pubmed_openalex_papers_rag":
        return {"queries": args.get("queries", []), "sources": args.get("sources", ["arxiv", "pubmed", "openalex"])}
    return {
        "roleKeywords": args.get("roleKeywords", ["AI", "Data"]),
        "greenhouseBoards": args.get("greenhouseBoards", ["anthropic", "stripe", "cloudflare", "vercel"]),
    }


def call_apify_actor(actor_id: str, payload: Dict[str, Any]) -> Any:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Missing APIFY_API_TOKEN environment variable. Get a free token at https://console.apify.com/settings/integrations")
    url = f"https://api.apify.com/v2/acts/{urllib.parse.quote(actor_id)}/run-sync-get-dataset-items?token={urllib.parse.quote(token)}&timeout=120"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "apify-b2b-rag-mcp-server/1.1.1"}, method="POST")
    with urllib.request.urlopen(req, timeout=130) as resp:
        return json.loads(resp.read().decode("utf-8"))


def handle_request(msg: Dict[str, Any]) -> Dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    if req_id is None:
        return None
    if method == "initialize":
        client_pv = ((msg.get("params") or {}).get("protocolVersion") or "2024-11-05")
        pv = client_pv if client_pv in ("2024-11-05", "2025-03-26") else "2024-11-05"
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": pv,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "apify-b2b-rag-mcp-server", "version": "1.1.1"}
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
