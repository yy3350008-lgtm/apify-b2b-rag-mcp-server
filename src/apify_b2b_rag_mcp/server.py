#!/usr/bin/env python3
"""Zero-dependency Model Context Protocol (MCP) stdio server & CLI wrapping 9 live public Apify Actors (+1 staged hiring-intent tool) with Zero-API-Key Direct Single-Site Stdlib Mode for B2B leads, Website-to-Markdown, AI Search (GEO/SEO/llms.txt), Shopify, SEC EDGAR XBRL, arXiv, GitHub & OpenAPI RAG."""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib as _hashlib
import html as _html
import json
import os
import re as _re
import sys
import time as _time
from typing import Any, Dict, List, Tuple
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as _ET

__version__ = "0.5.2"

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


AI_BOTS: Tuple[str, ...] = (
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "PerplexityBot",
    "Google-Extended",
    "Applebot-Extended",
    "CCBot",
    "Amazonbot",
    "Bytespider",
)

TECH_SIGNATURES: Tuple[Tuple[str, str], ...] = (
    ("Next.js", r"/_next/static|__NEXT_DATA__"),
    ("Nuxt", r"/_nuxt/|__NUXT__"),
    ("Astro", r"astro-island|/_astro/"),
    ("React", r"react(?:\.production|\.development|dom)|data-reactroot"),
    ("Vue.js", r"vue(?:\.runtime|\.global|\.min)?\.js|data-v-[0-9a-f]{6}"),
    ("Svelte", r"svelte-[a-z0-9]{5,}|__sveltekit"),
    ("Shopify", r"cdn\.shopify\.com|Shopify\.theme|myshopify\.com"),
    ("WordPress", r"/wp-content/|/wp-includes/"),
    ("Webflow", r"data-wf-site|webflow\.com"),
    ("Framer", r"framerusercontent\.com|data-framer-"),
    ("Tailwind CSS", r"tailwindcss|--tw-ring-color"),
    ("Cloudflare", r"cloudflare|cf-ray|challenges\.cloudflare\.com"),
    ("Vercel", r"x-vercel-id|vercel-insights|va\.vercel-scripts\.com"),
    ("Netlify", r"netlify|x-nf-request-id"),
    ("Stripe", r"js\.stripe\.com|stripe\.com/v3"),
    ("HubSpot", r"js\.hs-scripts\.com|hs-analytics|hbspt\.forms"),
    ("Intercom", r"widget\.intercom\.io|intercomSettings"),
    ("Segment", r"cdn\.segment\.com/analytics\.js"),
    ("PostHog", r"posthog\.com|app\.posthog\.com"),
    ("Google Tag Manager", r"googletagmanager\.com/gtm\.js"),
    ("Google Analytics", r"googletagmanager\.com/gtag/js|google-analytics\.com"),
    ("Plausible", r"plausible\.io/js/"),
    ("Sentry", r"browser\.sentry-cdn\.com|sentry\.io"),
    ("Clerk", r"clerk\.browser\.js|clerk\.accounts"),
    ("Supabase", r"supabase\.co"),
    ("Zendesk", r"static\.zdassets\.com"),
    ("Crisp", r"client\.crisp\.chat"),
    ("Algolia", r"algoliasearch|algolia\.net"),
    ("Hotjar", r"static\.hotjar\.com"),
    ("Fastly", r"x-fastly-request-id|fastly"),
)

EMAIL_IGNORE_SUFFIXES = (
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif", ".ico",
    ".css", ".js", ".mjs", ".map", ".woff", ".woff2", ".ttf",
)
EMAIL_IGNORE_DOMAINS = {
    "example.com", "example.org", "domain.com", "yourdomain.com",
    "email.com", "sentry.io", "wixpress.com", "sentry-next.wixpress.com",
}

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
        "price": "$5.00 / 1K filings (+$1.00/1K chunks)",
        "freeRuns": "~1,000 filings/mo free",
        "useCase": "Normalized US-GAAP XBRL (Revenue, YoY %, Margin, Cash, EPS) + ~450-token Item Markdown tables",
    },
    {
        "tool": "search_arxiv_pubmed_openalex_papers_rag",
        "slug": "arxiv-pubmed-research-paper-rag-extractor",
        "title": "arXiv, PubMed & OpenAlex Scientific Paper & BibTeX RAG",
        "price": "$3.00 / 1K papers",
        "freeRuns": "~1,660 papers/mo free",
        "useCase": "Concurrent academic search, impact scores, citation counts, open PDF links & BibTeX RAG chunks",
    },
    {
        "tool": "extract_b2b_contacts_and_markdown",
        "slug": "b2b-lead-ai-markdown-extractor",
        "title": "B2B Email, Phone, Tech Stack & Website-to-Markdown Scraper",
        "price": "$4.00 / 1K domains",
        "freeRuns": "~1,250 domains/mo free",
        "useCase": "Verified business emails, phones, social profiles, 30+ SaaS stack tags & clean LLM Markdown",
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
        "price": "$3.00 / 1K videos",
        "freeRuns": "~1,660 videos/mo free",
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
        "price": "$4.00 / 1K signals",
        "freeRuns": "~1,250 signals/mo free",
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
        "description": "Extract verified business emails, phones, social profiles, 30+ SaaS tech-stack signals, and clean LLM/RAG Markdown + llms.txt from company domains. Runs zero-API-key direct single-site mode out of the box, or multi-domain cloud crawling when APIFY_TOKEN is set.",
        "actorId": "ponderable_zeitgeist~b2b-lead-ai-markdown-extractor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Target company URLs or domains (e.g. ['https://apify.com'])."},
                "crawlContactPages": {"type": "boolean", "default": True},
                "maxPagesPerDomain": {"type": "integer", "default": 3, "minimum": 1, "maximum": 15},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample."},
            },
            "required": ["urls"],
        },
    },
    {
        "name": "audit_ai_search_geo_and_seo",
        "title": "AI Search (GEO), Technical SEO, llms.txt & Schema Auditor",
        "description": "Audit websites for AI Search citation readiness (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, /llms.txt), Technical SEO, and JSON-LD Schema.org. Runs zero-API-key direct single-site mode by default, or cloud batch mode with APIFY_TOKEN.",
        "actorId": "ponderable_zeitgeist~ai-seo-geo-schema-auditor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "urls": {"type": "array", "items": {"type": "string"}, "description": "Website URLs to audit (e.g. ['https://apify.com'])."},
                "checkLlmsTxt": {"type": "boolean", "default": True},
                "checkRobotsAiBots": {"type": "boolean", "default": True},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample."},
            },
            "required": ["urls"],
        },
    },
    {
        "name": "chunk_docs_and_openapi_for_rag",
        "title": "Docs, Sitemap & OpenAPI to Markdown RAG & MCP Chunker",
        "description": "Convert developer documentation, /llms.txt, sitemaps, and OpenAPI/Swagger specs into code-fence-safe Markdown chunks with SHA-256 vector IDs. Supports zero-API-key direct single-page/llms.txt/OpenAPI chunking or cloud sitemap crawling via APIFY_TOKEN.",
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
        "description": "Monitor Shopify and e-commerce product prices, size/color SKU variant stock availability, discounts, and USD-normalized pricing across 18 currencies. Supports zero-API-key direct single-store /products.json mode or cloud proxy batching with APIFY_TOKEN.",
        "actorId": "ponderable_zeitgeist~ecommerce-shopify-price-stock-monitor",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "productUrls": {"type": "array", "items": {"type": "string"}, "description": "Shopify storefront or product URLs to monitor (e.g. ['https://tentree.com'])."},
                "maxProductsPerStore": {"type": "integer", "default": 10, "minimum": 1, "maximum": 250},
                "targetCurrency": {"type": "string", "default": "USD"},
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample."},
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
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample."},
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
                "demo": {"type": "boolean", "default": False, "description": "Return instant offline sample."},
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
    return [u.strip() if str(u).strip().startswith(("http://", "https://")) else f"https://{str(u).strip()}" for u in raw_list if u and str(u).strip()]


def _browser_headers(accept: str = "text/html,application/json,*/*") -> Dict[str, str]:
    return {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        ),
        "Accept": accept,
        "Accept-Language": "en-US,en;q=0.9",
    }


def _http_fetch(url: str, accept: str = "text/html,application/json,*/*", timeout: int = 18, max_bytes: int = 900_000, extra_headers: Dict[str, str] | None = None) -> Dict[str, Any]:
    hdrs = _browser_headers(accept=accept)
    if extra_headers:
        hdrs.update(extra_headers)
    req = urllib.request.Request(url, headers=hdrs)
    t0 = _time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(max_bytes) if max_bytes > 0 else resp.read()
            headers_lc = {k.lower(): v for k, v in resp.headers.items()}
            return {
                "ok": True,
                "status": int(getattr(resp, "status", 200) or 200),
                "final_url": str(resp.geturl() or url),
                "elapsed_ms": int(round((_time.perf_counter() - t0) * 1000)),
                "headers": headers_lc,
                "text": raw.decode("utf-8", errors="replace"),
            }
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            try:
                no_px = urllib.request.build_opener(urllib.request.ProxyHandler({}))
                with no_px.open(urllib.request.Request(url, headers=hdrs), timeout=14) as r2:
                    raw2 = r2.read(max_bytes) if max_bytes > 0 else r2.read()
                    return {
                        "ok": True,
                        "status": int(getattr(r2, "status", 200) or 200),
                        "final_url": str(r2.geturl() or url),
                        "elapsed_ms": int(round((_time.perf_counter() - t0) * 1000)),
                        "headers": {k.lower(): v for k, v in r2.headers.items()},
                        "text": raw2.decode("utf-8", errors="replace"),
                    }
            except Exception:
                pass
        body = ""
        try:
            body = exc.read(30_000).decode("utf-8", errors="replace")
        except Exception:
            pass
        return {
            "ok": False,
            "status": int(exc.code),
            "final_url": str(exc.geturl() or url),
            "elapsed_ms": int(round((_time.perf_counter() - t0) * 1000)),
            "headers": {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {},
            "text": body,
        }
    except Exception as exc:
        return {
            "ok": False,
            "status": 0,
            "final_url": url,
            "elapsed_ms": int(round((_time.perf_counter() - t0) * 1000)),
            "headers": {},
            "text": "",
            "error": str(exc),
        }


def html_to_clean_markdown(raw_html: str, base_url: str = "") -> Tuple[str, str]:
    """Convert raw HTML to clean LLM/RAG Markdown using Python stdlib only."""
    title_m = _re.search(r"<title[^>]*>(.*?)</title>", raw_html, flags=_re.IGNORECASE | _re.DOTALL)
    title = _re.sub(r"\s+", " ", _html.unescape(title_m.group(1))).strip() if title_m else ""

    body = _re.sub(r"(?is)<!--.*?-->", " ", raw_html)
    body = _re.sub(r"(?is)<(script|style|noscript|svg|canvas|iframe|head)[^>]*>.*?</\1>", " ", body)

    def _repl_pre(m: _re.Match[str]) -> str:
        inner = _re.sub(r"<[^>]+>", "", m.group(1))
        return f"\n```\n{_html.unescape(inner).strip()}\n```\n"

    body = _re.sub(r"(?is)<pre[^>]*>(.*?)</pre>", _repl_pre, body)

    for lvl in range(1, 5):
        hashes = "#" * lvl
        body = _re.sub(
            rf"(?is)<h{lvl}\b[^>]*>(.*?)</h{lvl}>",
            lambda m, h=hashes: f"\n\n{h} " + _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", _html.unescape(m.group(1)))).strip() + "\n\n",
            body,
        )

    def _repl_link(m: _re.Match[str]) -> str:
        href = m.group(1).strip()
        label = _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", _html.unescape(m.group(2)))).strip()
        if not label or href.startswith(("javascript:", "#")):
            return label
        if base_url and href.startswith("/"):
            href = urllib.parse.urljoin(base_url, href)
        return f"[{label}]({href})"

    body = _re.sub(r"""(?is)<a\b[^>]*href=["']([^"']+)["'][^>]*>(.*?)</a>""", _repl_link, body)
    body = _re.sub(r"(?is)<li\b[^>]*>(.*?)</li>", lambda m: "\n- " + _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", _html.unescape(m.group(1)))).strip(), body)
    body = _re.sub(r"(?i)<br\s*/?>|</p>|</div>|</section>|</article>|</tr>", "\n", body)
    body = _re.sub(r"<[^>]+>", " ", body)
    text = _html.unescape(body)

    lines: List[str] = []
    for ln in text.splitlines():
        cleaned = _re.sub(r"[ \t]+", " ", ln).strip()
        if cleaned:
            lines.append(cleaned)
        elif lines and lines[-1] != "":
            lines.append("")
    md = "\n".join(lines).strip()
    if title and not md.startswith(f"# {title}"):
        md = f"# {title}\n\n{md}"
    return title, md[:16000]


def extract_b2b_signals_from_html(raw_html: str, headers: Dict[str, str] | None = None) -> Dict[str, Any]:
    """Extract business emails, phones, social links, and SaaS tech-stack fingerprints from HTML & HTTP headers."""
    hdr_blob = " ".join(f"{k}:{v}" for k, v in (headers or {}).items())
    combined = f"{hdr_blob}\n{raw_html}"

    # Emails (mailto: + visible text regex)
    raw_emails = set(_re.findall(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,12}", raw_html))
    clean_emails: List[str] = []
    for em in sorted({e.lower().strip(".") for e in raw_emails}):
        dom = em.split("@", 1)[-1]
        if dom in EMAIL_IGNORE_DOMAINS:
            continue
        if any(em.endswith(sfx) for sfx in EMAIL_IGNORE_SUFFIXES):
            continue
        if _re.search(r"\d{4,}x\d+", em):
            continue
        clean_emails.append(em)

    # Phones (tel: links first for high precision)
    tel_links = _re.findall(r"""href=["']tel:([^"']+)["']""", raw_html, flags=_re.IGNORECASE)
    phones = sorted({_re.sub(r"[^\d+\-() ]", "", p).strip() for p in tel_links if len(_re.sub(r"\D", "", p)) >= 7})[:10]

    # Social profiles
    socials: Dict[str, str] = {}
    social_patterns = {
        "linkedin": r"""https?://(?:www\.)?linkedin\.com/(?:company|in)/[A-Za-z0-9_\-%]+""",
        "x_twitter": r"""https?://(?:www\.)?(?:x|twitter)\.com/[A-Za-z0-9_]{2,30}""",
        "github": r"""https?://(?:www\.)?github\.com/[A-Za-z0-9_.\-]+""",
        "youtube": r"""https?://(?:www\.)?youtube\.com/(?:@[A-Za-z0-9_.\-]+|channel/[A-Za-z0-9_\-]+|c/[A-Za-z0-9_\-]+)""",
        "discord": r"""https?://(?:www\.)?discord\.(?:gg|com/invite)/[A-Za-z0-9_\-]+""",
    }
    for key, pat in social_patterns.items():
        matches = _re.findall(pat, raw_html, flags=_re.IGNORECASE)
        filtered = [m for m in matches if not m.lower().endswith(("/share", "/intent", "/home", "/login"))]
        if filtered:
            socials[key] = filtered[0]

    # Tech stack signals
    tech_stack: List[str] = []
    for label, pat in TECH_SIGNATURES:
        if _re.search(pat, combined, flags=_re.IGNORECASE):
            tech_stack.append(label)

    return {
        "emails": clean_emails[:20],
        "phones": phones,
        "socialProfiles": socials,
        "techStack": sorted(set(tech_stack)),
    }


def _looks_like_text_file(res: Dict[str, Any]) -> bool:
    if not res.get("ok") or int(res.get("status") or 0) != 200:
        return False
    ctype = str((res.get("headers") or {}).get("content-type") or "").lower()
    txt = str(res.get("text") or "").lstrip()
    if len(txt) < 16:
        return False
    low = txt[:200].lower()
    if "text/html" in ctype or low.startswith("<!doctype html") or low.startswith("<html"):
        return False
    return True


def parse_robots_ai_bots(robots_txt: str) -> Tuple[Dict[str, str], List[str], bool]:
    groups: List[Tuple[List[str], List[Tuple[str, str]]]] = []
    cur_agents: List[str] = []
    cur_rules: List[Tuple[str, str]] = []
    has_sitemap = False
    for raw_line in robots_txt.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        k, v = line.split(":", 1)
        key, val = k.strip().lower(), v.strip()
        if key == "sitemap" and val:
            has_sitemap = True
            continue
        if key == "user-agent":
            if cur_rules:
                groups.append((cur_agents, cur_rules))
                cur_agents, cur_rules = [], []
            cur_agents.append(val.lower())
        elif key in ("allow", "disallow"):
            if not cur_agents:
                cur_agents = ["*"]
            cur_rules.append((key, val))
    if cur_agents or cur_rules:
        groups.append((cur_agents, cur_rules))

    def _eval(rules: List[Tuple[str, str]]) -> bool:
        best_len, allowed = -1, True
        for directive, pattern in rules:
            p = pattern.strip()
            if not p:
                continue
            if p == "/" or "/".startswith(p.rstrip("*")):
                if len(p) > best_len or (len(p) == best_len and directive == "allow"):
                    best_len = len(p)
                    allowed = (directive == "allow")
        return allowed

    wildcard_rules: List[Tuple[str, str]] = []
    bot_specific: Dict[str, List[Tuple[str, str]]] = {}
    for agents, rules in groups:
        if "*" in agents:
            wildcard_rules.extend(rules)
        for bot in AI_BOTS:
            bl = bot.lower()
            if any(a == bl or bl.startswith(a.rstrip("*")) for a in agents if a != "*"):
                bot_specific.setdefault(bot, []).extend(rules)

    wildcard_ok = _eval(wildcard_rules) if wildcard_rules else True
    access: Dict[str, str] = {}
    blocked: List[str] = []
    for bot in AI_BOTS:
        if bot in bot_specific:
            ok = _eval(bot_specific[bot])
            access[bot] = "allowed_explicit" if ok else "blocked_explicit"
            if not ok:
                blocked.append(bot)
        else:
            access[bot] = "allowed_wildcard" if wildcard_ok else "blocked_wildcard"
            if not wildcard_ok:
                blocked.append(bot)
    return access, blocked, has_sitemap


def _extract_jsonld_types(html_text: str) -> List[str]:
    types: set[str] = set()
    pattern = _re.compile(r"""<script[^>]+type=["']application/ld\+json["'][^>]*>(.*?)</script>""", _re.IGNORECASE | _re.DOTALL)

    def _walk(node: Any) -> None:
        if isinstance(node, dict):
            t = node.get("@type")
            if isinstance(t, str) and t.strip():
                types.add(t.strip())
            elif isinstance(t, list):
                for it in t:
                    if isinstance(it, str) and it.strip():
                        types.add(it.strip())
            for val in node.values():
                if isinstance(val, (dict, list)):
                    _walk(val)
        elif isinstance(node, list):
            for it in node:
                _walk(it)

    for block in pattern.findall(html_text):
        try:
            _walk(json.loads(block.strip()))
        except Exception:
            pass
    return sorted(types)


def direct_b2b_single_site(url: str, crawl_contact: bool = True, batch_note: str = "") -> Dict[str, Any]:
    norm = _normalize_urls([url])[0]
    res = _http_fetch(norm, timeout=18, max_bytes=900_000)
    if not res["ok"]:
        err = res.get("error") or f"HTTP {res['status']}"
        raise RuntimeError(
            f"Direct single-site fetch to {norm} returned {err}. "
            "For Cloudflare/anti-bot protected domains or multi-domain batch crawls, set APIFY_TOKEN "
            "($5/mo free credit, no card at https://console.apify.com/settings/integrations) to switch to Apify Cloud residential proxies."
        )
    final_url = res["final_url"]
    parsed = urllib.parse.urlparse(final_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"
    domain = parsed.netloc.lower().removeprefix("www.")

    title, md = html_to_clean_markdown(res["text"], base_url=origin)
    signals = extract_b2b_signals_from_html(res["text"], headers=res.get("headers"))

    # Light single-hop /contact check if 0 emails found on homepage and crawl_contact=True
    if crawl_contact and not signals["emails"]:
        c_res = _http_fetch(f"{origin}/contact", timeout=6, max_bytes=350_000)
        if c_res["ok"] and c_res["status"] == 200:
            c_sig = extract_b2b_signals_from_html(c_res["text"], headers=c_res.get("headers"))
            signals["emails"] = sorted(set(signals["emails"] + c_sig["emails"]))[:20]
            signals["phones"] = sorted(set(signals["phones"] + c_sig["phones"]))[:10]
            for k, v in c_sig["socialProfiles"].items():
                signals["socialProfiles"].setdefault(k, v)

    llms_res = _http_fetch(f"{origin}/llms.txt", accept="text/plain,text/markdown,*/*", timeout=6, max_bytes=120_000)
    has_llms = _looks_like_text_file(llms_res)

    record: Dict[str, Any] = {
        "mode": "direct_stdlib_single_site",
        "domain": domain,
        "url": final_url,
        "statusCode": res["status"],
        "responseTimeMs": res["elapsed_ms"],
        "title": title,
        "emails": signals["emails"],
        "phones": signals["phones"],
        "socialProfiles": signals["socialProfiles"],
        "techStack": signals["techStack"],
        "hasLlmsTxt": has_llms,
        "estimatedMarkdownTokens": max(1, len(md) // 4),
        "cleanMarkdown": md,
        "cloudBatchUpgrade": (
            batch_note
            or "Set APIFY_TOKEN ($5/mo free credit, no card: https://console.apify.com/settings/integrations) "
               "to crawl 100+ domains concurrently with multi-page contact discovery & residential proxies."
        ),
    }
    return record


def direct_geo_seo_single_site(url: str, check_llms: bool = True, check_bots: bool = True, batch_note: str = "") -> Dict[str, Any]:
    norm = _normalize_urls([url])[0]
    res = _http_fetch(norm, timeout=18, max_bytes=900_000)
    final_url = res["final_url"]
    parsed = urllib.parse.urlparse(final_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"
    domain = parsed.netloc.lower().removeprefix("www.")
    html_text = res["text"]

    has_robots, robots_txt = False, ""
    if check_bots:
        r_res = _http_fetch(f"{origin}/robots.txt", accept="text/plain,*/*", timeout=8, max_bytes=150_000)
        if _looks_like_text_file(r_res):
            has_robots, robots_txt = True, r_res["text"]

    has_llms, has_llms_full = False, False
    if check_llms:
        has_llms = _looks_like_text_file(_http_fetch(f"{origin}/llms.txt", accept="text/plain,*/*", timeout=8, max_bytes=150_000))
        has_llms_full = _looks_like_text_file(_http_fetch(f"{origin}/llms-full.txt", accept="text/plain,*/*", timeout=6, max_bytes=150_000))

    ai_access, blocked_bots, has_sitemap = (
        parse_robots_ai_bots(robots_txt) if (check_bots and has_robots) else ({b: "allowed_no_robots" for b in AI_BOTS}, [], False)
    )
    if not has_sitemap:
        sm = _http_fetch(f"{origin}/sitemap.xml", accept="application/xml,text/xml,*/*", timeout=6, max_bytes=30_000)
        has_sitemap = bool(sm["ok"] and sm["status"] == 200 and ("<urlset" in sm["text"].lower() or "<sitemapindex" in sm["text"].lower()))

    allowed_cnt = len(AI_BOTS) - len(blocked_bots)
    schema_types = _extract_jsonld_types(html_text)
    title_m = _re.search(r"<title[^>]*>(.*?)</title>", html_text, flags=_re.IGNORECASE | _re.DOTALL)
    title_txt = _re.sub(r"\s+", " ", _html.unescape(title_m.group(1))).strip() if title_m else ""
    has_desc = bool(_re.search(r"""<meta[^>]+name=["']description["'][^>]+content=["'][^"']{20,}["']""", html_text, flags=_re.IGNORECASE))
    has_h1 = bool(_re.search(r"<h1\b[^>]*>.*?</h1>", html_text, flags=_re.IGNORECASE | _re.DOTALL))
    has_canon = bool(_re.search(r"""<link[^>]+rel=["'][^"']*canonical[^"']*["']""", html_text, flags=_re.IGNORECASE))
    has_qa = bool(_re.search(r"<h[23]\b[^>]*>[^<]*\?</h[23]>", html_text, flags=_re.IGNORECASE)) or ("FAQPage" in schema_types)

    seo_score = (
        (25 if 200 <= res["status"] < 300 else 0)
        + (20 if title_txt else 0)
        + (20 if has_desc else 0)
        + (15 if has_h1 else 0)
        + (10 if has_canon else 0)
        + (10 if has_sitemap else 0)
    )
    geo_score = (
        int(round(35.0 * (allowed_cnt / len(AI_BOTS))))
        + (25 if has_llms else 0)
        + (5 if has_llms_full else 0)
        + (25 if schema_types else 0)
        + (15 if has_qa else 0)
    )
    seo_score = min(100, seo_score)
    geo_score = min(100, geo_score)
    overall = int(round(0.55 * geo_score + 0.45 * seo_score))
    grade = "A+" if overall >= 93 else ("A" if overall >= 85 else ("B" if overall >= 75 else ("C" if overall >= 60 else ("D" if overall >= 45 else "F"))))

    out: Dict[str, Any] = {
        "mode": "direct_stdlib_single_site",
        "domain": domain,
        "url": final_url,
        "statusCode": res["status"],
        "responseTimeMs": res["elapsed_ms"],
        "title": title_txt,
        "grade": grade,
        "overallScore": overall,
        "geoScore": geo_score,
        "seoScore": seo_score,
        "hasLlmsTxt": has_llms,
        "hasLlmsFullTxt": has_llms_full,
        "hasRobotsTxt": has_robots,
        "hasSitemapXml": has_sitemap,
        "allowedAiBotsCount": allowed_cnt,
        "blockedAiBots": blocked_bots,
        "aiCrawlerAccess": ai_access,
        "schemaTypes": schema_types,
    }
    if batch_note:
        out["cloudBatchUpgrade"] = batch_note
    return out


def chunk_markdown_for_rag(md_text: str, source_url: str, max_chars: int = 1800) -> List[Dict[str, Any]]:
    sections = _re.split(r"(?m)(?=^#{1,3}\s+)", md_text)
    chunks: List[Dict[str, Any]] = []
    parsed = urllib.parse.urlparse(source_url)
    dom = parsed.netloc.lower().removeprefix("www.") or "doc"
    for sec in sections:
        s = sec.strip()
        if not s:
            continue
        heading_m = _re.match(r"^#{1,3}\s+(.+)$", s.splitlines()[0])
        sec_title = heading_m.group(1).strip()[:80] if heading_m else "Overview"
        for offset in range(0, len(s), max_chars):
            piece = s[offset:offset + max_chars].strip()
            if not piece:
                continue
            idx = len(chunks) + 1
            cid = _hashlib.sha256(f"{source_url}#{idx}:{piece[:120]}".encode("utf-8")).hexdigest()[:16]
            chunks.append({
                "chunkIndex": idx,
                "chunkId": f"rag-{cid}",
                "mcpResourceUri": f"docs://{dom}/chunk-{idx}#{cid}",
                "sourceUrl": source_url,
                "sectionTitle": sec_title,
                "estimatedTokens": max(1, len(piece) // 4),
                "markdownChunk": piece,
            })
            if len(chunks) >= 12:
                return chunks
    return chunks


def direct_chunk_docs_single_url(url: str) -> List[Dict[str, Any]]:
    norm = _normalize_urls([url])[0]
    res = _http_fetch(norm, accept="application/json,text/markdown,text/html,*/*", timeout=18, max_bytes=900_000)
    if not res["ok"]:
        raise RuntimeError(f"Direct fetch to {norm} failed ({res.get('error') or res['status']}). Set APIFY_TOKEN for cloud sitemap crawling.")
    ctype = str((res.get("headers") or {}).get("content-type") or "").lower()
    raw = res["text"]
    if "json" in ctype or raw.lstrip().startswith("{"):
        try:
            spec = json.loads(raw)
            if isinstance(spec, dict) and ("openapi" in spec or "swagger" in spec):
                info = spec.get("info") or {}
                lines = [f"# {info.get('title', 'OpenAPI Specification')} (v{info.get('version', '1.0')})", info.get("description", "")]
                for path_k, methods in (spec.get("paths") or {}).items():
                    if isinstance(methods, dict):
                        for m_k, op in methods.items():
                            if isinstance(op, dict):
                                lines.append(f"## {m_k.upper()} `{path_k}` — {op.get('summary', '')}\n{op.get('description', '')}")
                return chunk_markdown_for_rag("\n\n".join(lines), res["final_url"])
        except Exception:
            pass
    if "html" in ctype or "<html" in raw[:400].lower():
        _, md = html_to_clean_markdown(raw, base_url=res["final_url"])
    else:
        md = raw[:20000]
    return chunk_markdown_for_rag(md, res["final_url"])


def direct_shopify_single_store(url: str, max_products: int = 5, currency: str = "USD") -> List[Dict[str, Any]]:
    norm = _normalize_urls([url])[0]
    parsed = urllib.parse.urlparse(norm)
    base = f"{parsed.scheme}://{parsed.netloc}"
    lim = max(1, min(int(max_products), 50))
    res = _http_fetch(f"{base}/products.json?limit={lim}", accept="application/json,*/*", timeout=18, max_bytes=2_000_000)
    if not res["ok"]:
        res = _http_fetch(f"{base}/collections/all/products.json?limit={lim}", accept="application/json,*/*", timeout=18, max_bytes=2_000_000)
    if not res["ok"]:
        raise RuntimeError(f"Direct Shopify /products.json on {base} returned HTTP {res['status']}. Set APIFY_TOKEN for cloud proxy extraction.")
    dom = urllib.parse.urlparse(res["final_url"]).netloc.lower().removeprefix("www.")
    prods = (json.loads(res["text"]).get("products") or [])[:lim]
    out: List[Dict[str, Any]] = []
    for p in prods:
        variants = p.get("variants") or []
        if not variants:
            continue
        avail = [v for v in variants if v.get("available", True)]
        v0 = avail[0] if avail else variants[0]
        price = float(v0["price"]) if v0.get("price") else None
        cmp_p = float(v0["compare_at_price"]) if v0.get("compare_at_price") else None
        disc = round(((cmp_p - price) / cmp_p) * 100.0, 1) if (price and cmp_p and cmp_p > price) else 0.0
        alerts = (["DISCOUNT_15PCT_PLUS"] if disc >= 15.0 else []) + (["OUT_OF_STOCK"] if not avail else [])
        out.append({
            "mode": "direct_stdlib_single_store",
            "storeDomain": dom,
            "productTitle": p.get("title"),
            "sku": v0.get("sku") or "",
            "price": price,
            "compareAtPrice": cmp_p,
            "discountPct": disc,
            "currency": currency.upper(),
            "inStock": bool(avail),
            "availableVariants": len(avail),
            "totalVariants": len(variants),
            "alertFlags": alerts,
            "productUrl": f"{base}/products/{p.get('handle', '')}",
        })
    return out


def _direct_keyless_dispatch(tname: str, targs: Dict[str, Any], actor_id: str) -> Any:
    slug = actor_id.split("~")[-1]
    store_url = f"https://apify.com/ponderable_zeitgeist/{slug}"
    one_click_url = f"https://console.apify.com/actors/ponderable_zeitgeist~{slug}/input"
    upgrade_tip = (
        f"Direct single-target mode active (APIFY_TOKEN not set). "
        f"1-Click Cloud Batch Run ($5/mo free credit, no card): {one_click_url} | "
        f"Or set APIFY_TOKEN (https://console.apify.com/settings/integrations | Store: {store_url})."
    )

    if tname == "extract_b2b_contacts_and_markdown":
        urls = _normalize_urls(targs.get("urls") or ["https://apify.com"])
        note = f"Processed first domain ({urls[0]}) in zero-key single-site mode ({len(urls)} requested). {upgrade_tip}" if len(urls) > 1 else upgrade_tip
        res_items = [direct_b2b_single_site(urls[0], crawl_contact=bool(targs.get("crawlContactPages", True)), batch_note=note)]
        res_items[0]["oneClickCloudBatchUrl"] = one_click_url
        return res_items

    if tname == "audit_ai_search_geo_and_seo":
        urls = _normalize_urls(targs.get("urls") or ["https://apify.com"])
        note = f"Audited first URL ({urls[0]}) in zero-key single-site mode ({len(urls)} requested). {upgrade_tip}" if len(urls) > 1 else upgrade_tip
        res_items = [direct_geo_seo_single_site(
            urls[0],
            check_llms=bool(targs.get("checkLlmsTxt", True)),
            check_bots=bool(targs.get("checkRobotsAiBots", True)),
            batch_note=note,
        )]
        res_items[0]["oneClickCloudBatchUrl"] = one_click_url
        return res_items

    if tname == "chunk_docs_and_openapi_for_rag":
        urls = _normalize_urls(targs.get("urls") or ["https://apify.com/llms.txt"])
        chunks = direct_chunk_docs_single_url(urls[0])
        if chunks and isinstance(chunks[0], dict):
            chunks[0]["oneClickCloudBatchUrl"] = one_click_url
            if len(urls) > 1:
                chunks[0]["cloudBatchUpgrade"] = f"Chunked first URL ({urls[0]}) of {len(urls)} requested. {upgrade_tip}"
        return chunks

    if tname == "monitor_shopify_price_and_stock":
        urls = _normalize_urls(targs.get("productUrls") or targs.get("storeUrls") or ["https://tentree.com"])
        prods = direct_shopify_single_store(urls[0], max_products=int(targs.get("maxProductsPerStore", 5)), currency=str(targs.get("targetCurrency", "USD")))
        if prods and isinstance(prods[0], dict):
            prods[0]["oneClickCloudBatchUrl"] = one_click_url
            if len(urls) > 1:
                prods[0]["cloudBatchUpgrade"] = f"Monitored first store ({urls[0]}) of {len(urls)} requested. {upgrade_tip}"
        return prods

    if tname == "extract_github_repo_and_dev_leads":
        repos = targs.get("repositories") or ["modelcontextprotocol/servers"]
        r0 = str(repos[0]).strip().removeprefix("https://github.com/").strip("/")
        res = _http_fetch(f"https://api.github.com/repos/{r0}", accept="application/vnd.github+json", timeout=12)
        if not res["ok"]:
            raise RuntimeError(f"GitHub REST lookup failed ({res['status']}). {upgrade_tip}")
        d = json.loads(res["text"])
        return [{
            "mode": "direct_stdlib_single_repo",
            "fullName": d.get("full_name"),
            "stars": d.get("stargazers_count"),
            "forks": d.get("forks_count"),
            "openIssues": d.get("open_issues_count"),
            "language": d.get("language"),
            "spdxLicense": (d.get("license") or {}).get("spdx_id"),
            "topics": d.get("topics") or [],
            "pushedAt": d.get("pushed_at"),
            "oneClickCloudBatchUrl": one_click_url,
            "cloudBatchUpgrade": f"Fetched 1/{len(repos)} repos in zero-key mode. {upgrade_tip}" if len(repos) > 1 else upgrade_tip,
        }]

    if tname == "mine_developer_buying_intent_leads":
        kws = targs.get("keywords") or ["web scraping mcp"]
        q = urllib.parse.urlencode({"query": str(kws[0]), "tags": "story", "hitsPerPage": "5"})
        res = _http_fetch(f"https://hn.algolia.com/api/v1/search?{q}", accept="application/json", timeout=12)
        hits = (json.loads(res["text"]).get("hits") or []) if res["ok"] else []
        return [
            {
                "mode": "direct_stdlib_hn_preview",
                "source": "hn_stories",
                "title": h.get("title"),
                "author": h.get("author"),
                "points": h.get("points"),
                "numComments": h.get("num_comments"),
                "url": h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "oneClickCloudBatchUrl": one_click_url,
            }
            for h in hits[:5]
        ]

    if tname == "extract_sec_edgar_filings_and_xbrl_rag":
        tickers = [str(x).strip().upper() for x in (targs.get("tickersOrCiks") or ["NVDA"]) if str(x).strip()]
        sec_ua = {"User-Agent": os.environ.get("SEC_USER_AGENT", f"ApifyB2BRagMcp/{__version__} (opensource@github.com)")}
        tmap_res = _http_fetch("https://www.sec.gov/files/company_tickers.json", accept="application/json", timeout=15, max_bytes=2_500_000, extra_headers=sec_ua)
        if not tmap_res["ok"]:
            raise RuntimeError(f"SEC ticker lookup returned HTTP {tmap_res['status']}. {upgrade_tip}")
        tmap = json.loads(tmap_res["text"])
        cik10, title = None, tickers[0]
        for entry in (tmap.values() if isinstance(tmap, dict) else tmap):
            if str(entry.get("ticker", "")).upper() == tickers[0] or str(entry.get("cik_str", "")).zfill(10) == tickers[0].zfill(10):
                cik10 = str(entry["cik_str"]).zfill(10)
                title = str(entry.get("title") or tickers[0])
                break
        if not cik10:
            raise RuntimeError(f"Ticker {tickers[0]} not found in SEC EDGAR. {upgrade_tip}")
        sub_res = _http_fetch(f"https://data.sec.gov/submissions/CIK{cik10}.json", accept="application/json", timeout=15, max_bytes=1_500_000, extra_headers=sec_ua)
        recent = ((json.loads(sub_res["text"]).get("filings") or {}).get("recent") or {}) if sub_res["ok"] else {}
        return [{
            "mode": "direct_stdlib_single_ticker",
            "ticker": tickers[0],
            "cik": cik10,
            "companyName": title,
            "latestForm": (recent.get("form") or ["10-K"])[0],
            "latestFilingDate": (recent.get("filingDate") or [""])[0],
            "oneClickCloudBatchUrl": one_click_url,
            "cloudBatchUpgrade": f"Extracted 1/{len(tickers)} tickers in zero-key mode. {upgrade_tip}" if len(tickers) > 1 else upgrade_tip,
        }]

    if tname == "search_arxiv_pubmed_openalex_papers_rag":
        queries = targs.get("queries") or ["retrieval augmented generation"]
        qs = urllib.parse.urlencode({"search_query": f"all:{queries[0]}", "start": "0", "max_results": "3"})
        res = _http_fetch(f"https://export.arxiv.org/api/query?{qs}", accept="application/xml,*/*", timeout=15)
        if not res["ok"]:
            raise RuntimeError(f"arXiv lookup failed ({res['status']}). {upgrade_tip}")
        root = _ET.fromstring(res["text"].encode("utf-8", errors="replace"))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        papers = []
        for entry in root.findall("a:entry", ns):
            aid_url = (entry.findtext("a:id", default="", namespaces=ns) or "").strip()
            aid = aid_url.rsplit("/abs/", 1)[-1]
            papers.append({
                "mode": "direct_stdlib_arxiv",
                "sourceDb": "arXiv",
                "externalId": aid,
                "title": _re.sub(r"\s+", " ", entry.findtext("a:title", default="", namespaces=ns) or "").strip(),
                "publishedDate": (entry.findtext("a:published", default="", namespaces=ns) or "")[:10],
                "pdfUrl": f"https://arxiv.org/pdf/{aid}.pdf",
                "oneClickCloudBatchUrl": one_click_url,
            })
        return papers

    raise RuntimeError(
        f"Tool '{tname}' requires cloud browserless residential proxies for reliable extraction. "
        f"1-Click Cloud Run ($5/mo free credit, no card): {one_click_url} "
        f"or set APIFY_TOKEN at https://console.apify.com/settings/integrations (or pass demo=true)."
    )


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
            f"1) Try free in browser: {store_url}  "
            f"2) Grab a free Apify API token ($5/mo free credits, no card) at: https://console.apify.com/settings/integrations"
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


def invoke_tool(tname: str, targs: Dict[str, Any]) -> Any:
    spec = next((t for t in TOOLS if t["name"] == tname), None)
    if not spec:
        raise KeyError(f"Unknown tool: {tname}")
    if targs.get("demo"):
        return DEMO_SAMPLES.get(tname) or [{"demo": True, "tool": tname, "tryLiveInBrowser": f"https://apify.com/ponderable_zeitgeist/{spec['actorId'].split('~')[-1]}"}]
    if _resolve_apify_token():
        return call_apify_actor(spec["actorId"], _build_payload(tname, targs))
    return _direct_keyless_dispatch(tname, targs, spec["actorId"])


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
        tname = str(params.get("name") or "")
        targs = params.get("arguments") or {}
        if not any(t["name"] == tname for t in TOOLS):
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {tname}"}}
        try:
            items = invoke_tool(tname, targs)
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": json.dumps(items, ensure_ascii=False, indent=2)}], "isError": False}}
        except Exception as exc:
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": f"Error invoking {tname}: {exc}"}], "isError": True}}
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def render_b2b_markdown(rec: Dict[str, Any]) -> str:
    emails = ", ".join(rec.get("emails") or []) or "None on landing/contact page"
    phones = ", ".join(rec.get("phones") or []) or "-"
    socials = ", ".join(f"{k}: {v}" for k, v in (rec.get("socialProfiles") or {}).items()) or "-"
    stack = ", ".join(rec.get("techStack") or []) or "Standard HTML/JS"
    llms = "Yes" if rec.get("hasLlmsTxt") else "Missing"
    preview = "\n".join((rec.get("cleanMarkdown") or "").splitlines()[:18])
    return "\n".join([
        f"### B2B Signals, Tech Stack & Clean RAG Markdown — `{rec.get('domain')}`",
        "",
        "| Field | Extracted Value |",
        "|---|---|",
        f"| **URL / Status** | {rec.get('url')} (`HTTP {rec.get('statusCode')}`, `{rec.get('responseTimeMs')} ms`) |",
        f"| **Title** | {rec.get('title') or '-'} |",
        f"| **Emails** | {emails} |",
        f"| **Phones** | {phones} |",
        f"| **Social Profiles** | {socials} |",
        f"| **Tech Stack Signals** | {stack} |",
        f"| **`/llms.txt` & Tokens** | `{llms}` (~{rec.get('estimatedMarkdownTokens', 0)} Markdown tokens) |",
        "",
        "#### Clean Markdown Excerpt",
        "",
        preview,
        "",
        f"> **Scale to 100+ Domains / Multi-Page Crawl:** {rec.get('cloudBatchUpgrade', '')}",
    ])


def render_geo_markdown(rec: Dict[str, Any]) -> str:
    llms = "Yes" if rec.get("hasLlmsTxt") else "Missing"
    schemas = ", ".join(rec.get("schemaTypes") or []) or "None"
    blocked = ", ".join(rec.get("blockedAiBots") or []) or "0 blocked (10/10 AI bots allowed)"
    return "\n".join([
        f"### AI Search (GEO), `llms.txt` & Schema.org Audit — `{rec.get('domain')}`",
        "",
        "| Domain | Grade | Overall | GEO Score | SEO Score | `llms.txt` | AI Crawlers | JSON-LD Schemas |",
        "|---|---:|---:|---:|---:|---|---|---|",
        f"| {rec.get('domain')} | **{rec.get('grade')}** | {rec.get('overallScore')}/100 | {rec.get('geoScore')}/100 | {rec.get('seoScore')}/100 | {llms} | {blocked} | {schemas} |",
    ])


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
        "Run live with zero API keys: `apify-b2b-rag-mcp-server b2b https://apify.com` or `apify-b2b-rag-mcp-server geo https://apify.com`",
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
    if not args_in:
        return run_mcp_stdio()

    p = argparse.ArgumentParser(
        prog="apify-b2b-rag-mcp-server",
        description="Zero-dependency, Zero-API-Key 9-in-1 B2B, Website-to-Markdown, AI Search (GEO), Shopify, SEC EDGAR XBRL & Scientific RAG MCP Server & CLI.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("mcp", help="Start stdio Model Context Protocol (MCP) JSON-RPC 2.0 server (default when no args)")
    sub.add_parser("list", help="Print all 9 live public Apify Actors with free browser playground URLs")

    sp_demo = sub.add_parser("demo", help="Run instant offline demo preview across Shopify, GEO, SEC XBRL & arXiv RAG")
    sp_demo.add_argument("--format", choices=("markdown", "json"), default="markdown")

    sp_b2b = sub.add_parser("b2b", help="Zero-API-key live single-site B2B contacts, tech stack, social & clean Markdown extraction")
    sp_b2b.add_argument("url", nargs="?", default="https://apify.com", help="Target company URL or domain")
    sp_b2b.add_argument("--format", choices=("markdown", "json"), default="markdown")

    sp_geo = sub.add_parser("geo", help="Zero-API-key live single-site AI Search (GEO), llms.txt, robots.txt AI bots & JSON-LD audit")
    sp_geo.add_argument("url", nargs="?", default="https://apify.com", help="Target website URL")
    sp_geo.add_argument("--format", choices=("markdown", "json"), default="markdown")

    sp_chk = sub.add_parser("chunk", help="Zero-API-key live single-URL docs / llms.txt / OpenAPI 3.x to Markdown RAG chunker")
    sp_chk.add_argument("url", nargs="?", default="https://apify.com/llms.txt", help="Docs, llms.txt, or OpenAPI URL")
    sp_chk.add_argument("--format", choices=("markdown", "json"), default="json")

    parsed = p.parse_args(args_in)
    if parsed.cmd in (None, "mcp"):
        return run_mcp_stdio()
    if parsed.cmd == "list":
        print(render_catalog_markdown())
        return 0
    if parsed.cmd == "demo":
        print(json.dumps(DEMO_SAMPLES, indent=2, ensure_ascii=False) if parsed.format == "json" else render_demo_markdown())
        return 0
    if parsed.cmd == "b2b":
        rows = invoke_tool("extract_b2b_contacts_and_markdown", {"urls": [parsed.url]})
        rec = rows[0] if isinstance(rows, list) and rows else rows
        print(json.dumps(rows, indent=2, ensure_ascii=False) if parsed.format == "json" else render_b2b_markdown(rec))
        return 0
    if parsed.cmd == "geo":
        rows = invoke_tool("audit_ai_search_geo_and_seo", {"urls": [parsed.url]})
        rec = rows[0] if isinstance(rows, list) and rows else rows
        print(json.dumps(rows, indent=2, ensure_ascii=False) if parsed.format == "json" else render_geo_markdown(rec))
        return 0
    if parsed.cmd == "chunk":
        chunks = invoke_tool("chunk_docs_and_openapi_for_rag", {"urls": [parsed.url]})
        if parsed.format == "markdown":
            for c in chunks[:5]:
                print(f"### Chunk #{c['chunkIndex']} (`{c['chunkId']}`, ~{c['estimatedTokens']} tokens) — {c['sectionTitle']}\n\n{c['markdownChunk']}\n")
        else:
            print(json.dumps(chunks, indent=2, ensure_ascii=False))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
