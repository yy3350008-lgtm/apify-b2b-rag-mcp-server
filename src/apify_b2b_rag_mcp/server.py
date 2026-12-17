#!/usr/bin/env python3
"""Zero-dependency Model Context Protocol (MCP) stdio server & CLI wrapping 9 live public Apify Actors (+1 staged hiring-intent tool) for B2B leads, AI Search (GEO/SEO), SEC EDGAR XBRL, arXiv/PubMed, YouTube, Shopify, GitHub & OpenAPI RAG."""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List

__version__ = "0.4.0"

ACTOR_CATALOG: List[Dict[str, Any]] = [
    {
        "tool": "monitor_shopify_price_and_stock",
        "slug": "ecommerce-shopify-price-stock-monitor",
        "title": "Shopify Competitor Price, Discount & SKU Stock Monitor",
        "price": "$0.80 / 1K items",
        "freeRuns": "~6,250 items/mo free",
        "useCase": "Real-time Shopify prices, compare-at markdowns, SKU variant stock & 18-currency USD alerts",
    },
    {
        "tool": "audit_ai_search_geo_and_seo",
        "slug": "ai-seo-geo-schema-auditor",
        "title": "AI Search (GEO / AEO), llms.txt & Schema.org Auditor",
        "price": "$5.00 / 1K audits",
        "freeRuns": "~1,000 URLs/mo free",
        "useCase": "0-100 GEO readiness, /llms.txt, GPTBot/ClaudeBot/PerplexityBot rules & JSON-LD validation",
    },
    {
        "tool": "extract_sec_edgar_filings_and_xbrl_rag",
        "slug": "sec-edgar-financial-filings-ai-rag-extractor",
        "title": "SEC EDGAR 10-K / 10-Q / 8-K Filings & US-GAAP XBRL RAG",
        "price": "$3.00 / 1K chunks",
        "freeRuns": "~1,650 chunks/mo free",
        "useCase": "Normalized US-GAAP XBRL (Revenue, YoY %, Margin, Cash, EPS) + ~450-token Item Markdown tables",
    },
    {
        "tool": "search_arxiv_pubmed_openalex_papers_rag",
        "slug": "arxiv-pubmed-research-paper-rag-extractor",
        "title": "arXiv, PubMed & OpenAlex Scientific Paper & BibTeX RAG",
        "price": "$2.00 / 1K papers",
        "freeRuns": "~2,500 papers/mo free",
        "useCase": "Concurrent academic search, impact scores, citation counts, open PDF links & BibTeX RAG chunks",
    },
    {
        "tool": "extract_b2b_contacts_and_markdown",
        "slug": "b2b-lead-ai-markdown-extractor",
        "title": "B2B Email, Phone, Tech Stack & Website-to-Markdown Scraper",
        "price": "$4.00 / 1K domains",
        "freeRuns": "~1,250 domains/mo free",
        "useCase": "Verified business emails, phones, social profiles, 36+ SaaS stack tags & clean LLM Markdown",
    },
    {
        "tool": "chunk_docs_and_openapi_for_rag",
        "slug": "mcp-docs-openapi-rag-chunker",
        "title": "Docs, Sitemap & OpenAPI 3.x to Markdown RAG Chunker",
        "price": "$0.50 / 1K chunks",
        "freeRuns": "~10,000 chunks/mo free",
        "useCase": "Code-fence-safe Markdown chunks, SHA-256 vector IDs & MCP resource URIs from docs/OpenAPI",
    },
    {
        "tool": "extract_youtube_transcript_and_rag_chapters",
        "slug": "youtube-transcript-rag-chapter-extractor",
        "title": "YouTube Transcript, Timestamped Chapters & AI RAG Scraper",
        "price": "$1.50 / 1K videos",
        "freeRuns": "~3,300 videos/mo free",
        "useCase": "Browserless YouTube subtitles, metadata, chapters & timestamp-linked Markdown RAG chunks",
    },
    {
        "tool": "extract_github_repo_and_dev_leads",
        "slug": "github-oss-dev-lead-intelligence",
        "title": "GitHub Repo Intelligence, SPDX License & Dev Lead Scraper",
        "price": "$4.00 / 1K records",
        "freeRuns": "~1,250 records/mo free",
        "useCase": "GitHub velocity scores, AI/MCP stack detection, SPDX commercial license risk & contributor leads",
    },
    {
        "tool": "mine_developer_buying_intent_leads",
        "slug": "hn-dev-buying-intent-lead-miner",
        "title": "Hacker News, StackOverflow & Dev.to Buying-Intent Lead Miner",
        "price": "$3.00 / 1K signals",
        "freeRuns": "~1,650 signals/mo free",
        "useCase": "Competitor-churn mentions, 0-100 B2B buying-intent scores & personalized SDR outreach hooks",
    },
]

DEMO_SAMPLES: Dict[str, Any] = {
    "monitor_shopify_price_and_stock": [
        {
            "storeDomain": "tentree.com",
            "productTitle": "Nimbus Insulated Rain Jacket",
            "sku": "TCW5970-0164-XS",
            "price": 222.4,
            "compareAtPrice": 278.0,
            "discountPct": 20,
            "currency": "USD",
            "inStock": True,
            "availableVariants": 5,
            "alertFlags": ["DISCOUNT_15PCT_PLUS"],
        }
    ],
    "audit_ai_search_geo_and_seo": [
        {
            "domain": "apify.com",
            "grade": "A+",
            "overallScore": 97,
            "geoScore": 94,
            "seoScore": 100,
            "hasLlmsTxt": True,
            "allowedAiBotsCount": 10,
            "schemaTypes": ["Organization", "SoftwareApplication", "WebSite"],
        }
    ],
    "extract_sec_edgar_filings_and_xbrl_rag": [
        {
            "ticker": "NVDA",
            "companyName": "NVIDIA CORP",
            "formType": "10-Q",
            "filingDate": "2026-12-09",
            "revenueUsd": 215938000000,
            "revenueYoyPct": 65.47,
            "operatingMarginPct": 60.38,
            "netIncomeUsd": 120067000000,
            "dilutedEps": 4.90,
            "mcpResourceUri": "sec://NVDA/10-Q/0001045810-26-000101#chunk-1",
        }
    ],
    "search_arxiv_pubmed_openalex_papers_rag": [
        {
            "sourceDb": "arXiv",
            "externalId": "2506.06962v3",
            "title": "AR-RAG: Autoregressive Retrieval Augmentation for Image Generation",
            "publicationYear": 2025,
            "impactScore": 41,
            "pdfUrl": "https://arxiv.org/pdf/2506.06962v3.pdf",
            "mcpResourceUri": "paper://arxiv/2506.06962v3",
        }
    ],
}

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
                "maxPagesPerDomain": {"type": "integer", "default": 3, "minimum": 1, "maximum": 15},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample without APIFY_TOKEN."},
            },
            "required": ["urls"],
        },
    },
    {
        "name": "audit_ai_search_geo_and_seo",
        "title": "AI Search (GEO), Technical SEO, llms.txt & Schema Auditor",
        "description": "Audit websites for AI Search citation readiness (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, /llms.txt), Technical SEO, and JSON-LD Schema.org.",
        "actorId": "ponderable_zeitgeist~ai-seo-geo-schema-auditor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Website URLs to audit (e.g. ['https://apify.com'])."},
                "checkLlmsTxt": {"type": "boolean", "default": True},
                "checkRobotsAiBots": {"type": "boolean", "default": True},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample without APIFY_TOKEN."},
            },
            "required": ["urls"],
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
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Documentation, sitemap, /llms.txt, or OpenAPI URLs to chunk for RAG."},
                "maxPages": {"type": "integer", "default": 10, "minimum": 1, "maximum": 100},
                "demo": {"type": "boolean", "default": False},
            },
            "required": ["urls"],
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
                "productUrls": {"type": "array", "items": {"type": "string"}, "description": "Shopify storefront or product URLs to monitor (e.g. ['https://tentree.com'])."},
                "maxProductsPerStore": {"type": "integer", "default": 10, "minimum": 1, "maximum": 250},
                "targetCurrency": {"type": "string", "default": "USD"},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample without APIFY_TOKEN."},
            },
            "required": ["productUrls"],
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
                "extractDeveloperLeads": {"type": "boolean", "default": True},
                "demo": {"type": "boolean", "default": False},
            },
            "required": ["repositories"],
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
                "preferredLanguages": {"type": "array", "items": {"type": "string"}, "default": ["en", "zh-Hans", "zh"]},
                "demo": {"type": "boolean", "default": False},
            },
            "required": ["videoUrls"],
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
                "keywords": {"type": "array", "items": {"type": "string"}, "description": "Competitor names, SaaS categories, or developer pain-point phrases."},
                "sources": {"type": "array", "items": {"type": "string"}, "default": ["hn_stories", "hn_comments", "devto", "stackoverflow"]},
                "demo": {"type": "boolean", "default": False},
            },
            "required": ["keywords"],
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
                "formTypes": {"type": "array", "items": {"type": "string"}, "default": ["10-K", "10-Q", "8-K"]},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample without APIFY_TOKEN."},
            },
            "required": ["tickersOrCiks"],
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
                "sources": {"type": "array", "items": {"type": "string"}, "default": ["arxiv", "pubmed", "openalex"]},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample without APIFY_TOKEN."},
            },
            "required": ["queries"],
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
                "roleKeywords": {"type": "array", "items": {"type": "string"}},
                "greenhouseBoards": {"type": "array", "items": {"type": "string"}, "default": ["anthropic", "stripe", "cloudflare", "vercel"]},
                "demo": {"type": "boolean", "default": False},
            },
            "required": ["roleKeywords"],
        },
    },
]


def _normalize_urls(raw_list: List[str]) -> List[str]:
    return [u if u.startswith("http") else f"https://{u}" for u in raw_list if u and str(u).strip()]


def _build_payload(name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    if name == "extract_b2b_contacts_and_markdown":
        urls = _normalize_urls(args.get("urls", []))
        return {
            "startUrls": [{"url": u} for u in urls],
            "crawlContactPages": args.get("crawlContactPages", True),
            "maxPagesPerDomain": args.get("maxPagesPerDomain", 3),
            "includeCleanMarkdown": True,
        }
    if name == "audit_ai_search_geo_and_seo":
        urls = _normalize_urls(args.get("urls", []))
        return {
            "urls": urls,
            "maxPages": max(1, len(urls)),
            "checkLlmsTxt": bool(args.get("checkLlmsTxt", True)),
            "checkRobotsAiBots": bool(args.get("checkRobotsAiBots", True)),
        }
    if name == "chunk_docs_and_openapi_for_rag":
        urls = _normalize_urls(args.get("urls", []))
        return {"startUrls": [{"url": u} for u in urls], "maxPages": args.get("maxPages", 10)}
    if name == "monitor_shopify_price_and_stock":
        urls = _normalize_urls(args.get("productUrls") or args.get("storeUrls") or [])
        return {
            "storeUrls": urls,
            "maxProductsPerStore": int(args.get("maxProductsPerStore", 10)),
            "targetCurrency": str(args.get("targetCurrency", "USD")).upper(),
        }
    if name == "extract_github_repo_and_dev_leads":
        return {
            "repositories": args.get("repositories", []),
            "extractDeveloperLeads": bool(args.get("extractDeveloperLeads", args.get("enrichMaintainers", True))),
            "detectTechStack": True,
            "auditCommercialLicense": True,
        }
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


def _resolve_apify_token() -> str:
    return (os.environ.get("APIFY_TOKEN") or os.environ.get("APIFY_API_TOKEN") or "").strip()


def call_apify_actor(actor_id: str, payload: Dict[str, Any]) -> Any:
    token = _resolve_apify_token()
    slug = actor_id.split("~")[-1]
    store_url = f"https://apify.com/ponderable_zeitgeist/{slug}"
    if not token:
        raise RuntimeError(
            f"APIFY_TOKEN (or APIFY_API_TOKEN) is not set. "
            f"1) Try this Actor free in your browser: {store_url}  "
            f"2) Or grab a free Apify API token ($5/month free credits = ~1,000-10,000+ free items/mo, no credit card) at: "
            f"https://console.apify.com/settings/integrations  "
            f"3) Or pass demo=true for an instant offline sample."
        )
    qs = urllib.parse.urlencode({"token": token, "clean": "true", "timeout": "120"})
    url = f"https://api.apify.com/v2/acts/{urllib.parse.quote(actor_id)}/run-sync-get-dataset-items?{qs}"
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": f"apify-b2b-rag-mcp-server/{__version__}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=130) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"Apify API HTTP {exc.code} ({store_url}): {detail}") from exc


def handle_request(msg: Dict[str, Any]) -> Dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    if method == "notifications/initialized" or req_id is None:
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
                "serverInfo": {"name": "apify-b2b-rag-mcp-server", "version": __version__},
            },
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
        if targs.get("demo"):
            sample = DEMO_SAMPLES.get(tname) or [{"demo": True, "tool": tname, "tryLiveInBrowser": f"https://apify.com/ponderable_zeitgeist/{spec['actorId'].split('~')[-1]}"}]
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": json.dumps(sample, ensure_ascii=False, indent=2)}], "isError": False}}
        try:
            items = call_apify_actor(spec["actorId"], _build_payload(tname, targs))
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": json.dumps(items, ensure_ascii=False, indent=2)}], "isError": False}}
        except Exception as exc:
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": f"Error invoking {tname}: {exc}"}], "isError": True}}
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def render_catalog_markdown() -> str:
    lines = [
        "### 9 Live Public Cloud Actors — Instant Free Browser Playground ($5/mo Free Apify Credit, No Card)",
        "",
        "| # | Cloud Actor & Free Browser Playground | MCP Tool | Free Monthly Tier | Core Output |",
        "|---|---|---|---|---|",
    ]
    for idx, c in enumerate(ACTOR_CATALOG, 1):
        url = f"https://apify.com/ponderable_zeitgeist/{c['slug']}"
        lines.append(f"| {idx} | [{c['title']}]({url}) | `{c['tool']}` | **{c['freeRuns']}** ({c['price']}) | {c['useCase']} |")
    lines.append("")
    lines.append("Get your free `APIFY_TOKEN` in 10s (no credit card): https://console.apify.com/settings/integrations")
    return "\n".join(lines)


def render_demo_markdown() -> str:
    sh = DEMO_SAMPLES["monitor_shopify_price_and_stock"][0]
    geo = DEMO_SAMPLES["audit_ai_search_geo_and_seo"][0]
    sec = DEMO_SAMPLES["extract_sec_edgar_filings_and_xbrl_rag"][0]
    pap = DEMO_SAMPLES["search_arxiv_pubmed_openalex_papers_rag"][0]
    return "\n".join([
        "### Zero-Clone Suite Offline Demo Preview (4 Sample Engines)",
        "",
        f"1. **Shopify Price/Stock (`ecommerce-shopify-price-stock-monitor`)**: `{sh['storeDomain']}` — {sh['productTitle']} | **{sh['price']} {sh['currency']}** (`-{sh['discountPct']}%`, `{sh['alertFlags'][0]}`)",
        f"2. **AI Search / GEO (`ai-seo-geo-schema-auditor`)**: `{geo['domain']}` — Grade **{geo['grade']}** (`Overall {geo['overallScore']}/100`, `GEO {geo['geoScore']}/100`, `llms.txt: Yes`)",
        f"3. **SEC EDGAR XBRL (`sec-edgar-financial-filings-ai-rag-extractor`)**: **{sec['ticker']}** `{sec['formType']}` ({sec['filingDate']}) — Rev **${sec['revenueUsd']/1e9:.2f}B** (`+{sec['revenueYoyPct']}% YoY`), Op Margin **{sec['operatingMarginPct']}%**, EPS **{sec['dilutedEps']}**",
        f"4. **Scientific RAG (`arxiv-pubmed-research-paper-rag-extractor`)**: `[{pap['sourceDb']} {pap['publicationYear']}]` {pap['title']} (`Impact: {pap['impactScore']}`) — {pap['pdfUrl']}",
        "",
        "Run live on any domain, ticker, or research topic: grab a free APIFY_TOKEN ($5/mo free credits, no card) at https://console.apify.com/settings/integrations",
    ])


def run_mcp_stdio() -> int:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except json.JSONDecodeError:
            continue
        resp = handle_request(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


def main(argv: List[str] | None = None) -> int:
    args_in = sys.argv[1:] if argv is None else argv
    # Backward compatibility: default no-argument invocation starts stdio MCP server immediately!
    if not args_in:
        return run_mcp_stdio()

    p = argparse.ArgumentParser(
        prog="apify-b2b-rag-mcp-server",
        description="Zero-dependency 9-in-1 B2B, Shopify, AI Search (GEO), SEC EDGAR XBRL & Scientific RAG MCP Server & CLI.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("mcp", help="Start stdio Model Context Protocol (MCP) JSON-RPC 2.0 server (default when no args)")
    sub.add_parser("list", help="Print all 9 live public Apify Actors with free browser playground URLs")
    sp_demo = sub.add_parser("demo", help="Run instant offline demo preview across Shopify, GEO, SEC XBRL & arXiv RAG")
    sp_demo.add_argument("--format", choices=("markdown", "json"), default="markdown")

    parsed = p.parse_args(args_in)
    if parsed.cmd in (None, "mcp"):
        return run_mcp_stdio()
    if parsed.cmd == "list":
        print(render_catalog_markdown())
        return 0
    if parsed.cmd == "demo":
        if parsed.format == "json":
            print(json.dumps(DEMO_SAMPLES, indent=2, ensure_ascii=False))
        else:
            print(render_demo_markdown())
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
