# Apify B2B 获客、Shopify 价格监控、AI 搜索 (GEO)、SEC 美股财报 XBRL 与科研论文 RAG — 9 合 1 零克隆 MCP Server

[English README](README.md) · [免费领取 `$5/月` `APIFY_TOKEN`（无需绑卡）](https://console.apify.com/settings/integrations) · [Glama 在线体验](https://glama.ai/mcp/servers/yy3350008-lgtm/apify-b2b-rag-mcp-server)

![Terminal Demo](assets/terminal-demo.svg)

## 10 秒零克隆一键体验（无需 `git clone`，零第三方依赖）

```bash
uvx git+https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server demo
uvx git+https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server list
npx -y github:yy3350008-lgtm/apify-b2b-rag-mcp-server demo
```

## 9 款已上线云端 Actor 免安装浏览器试用全景表（每月 `$5` 免费额度，无需信用卡）

| # | 云端工具（点击直接在浏览器免费试跑） | MCP 工具名 | 每月免费额度（`$5` 免费档） | 核心结构化输出 |
|---|---|---|---|---|
| 1 | **[Shopify 竞品价格、折扣与 SKU 库存监控](https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor)** | `monitor_shopify_price_and_stock` | **~6,250 条/月免费** | 实时价格、划线折扣率、SKU 库存与 18 币种 USD 换算告警 |
| 2 | **[AI 搜索 (GEO/AEO)、`llms.txt` 与 Schema 审计](https://apify.com/ponderable_zeitgeist/ai-seo-geo-schema-auditor)** | `audit_ai_search_geo_and_seo` | **~1,000 页/月免费** | `0–100` GEO 评分、`/llms.txt`、10 大 AI 爬虫权限与 JSON-LD 校验 |
| 3 | **[SEC EDGAR 美股 10-K/10-Q XBRL 财报 RAG](https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor)** | `extract_sec_edgar_filings_and_xbrl_rag` | **~1,000 份财报/月免费** (`$5.00/1K`) | 标准化 US-GAAP XBRL 核心财务指标 + ~450 token 财报章节分块 |
| 4 | **[arXiv / PubMed / OpenAlex 学术论文与 BibTeX RAG](https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor)** | `search_arxiv_pubmed_openalex_papers_rag` | **~1,660 篇/月免费** (`$3.00/1K`) | 跨库并发检索、影响力评分、引用数、开放 PDF 直链与 BibTeX |
| 5 | **[B2B 企业邮箱、电话、技术栈与网页转 Markdown](https://apify.com/ponderable_zeitgeist/b2b-lead-ai-markdown-extractor)** | `extract_b2b_contacts_and_markdown` | **~1,250 站/月免费** | 企业邮箱/电话、社交主页、36+ SaaS 技术栈指纹与纯净 Markdown |
| 6 | **[开发者文档、Sitemap 与 OpenAPI 3.x RAG 分块器](https://apify.com/ponderable_zeitgeist/mcp-docs-openapi-rag-chunker)** | `chunk_docs_and_openapi_for_rag` | **~10,000 块/月免费** | 代码块不截断 Markdown 分块、SHA-256 向量 ID 与 MCP 资源信封 |
| 7 | **[YouTube 字幕、时间戳章节与 AI RAG 提取器](https://apify.com/ponderable_zeitgeist/youtube-transcript-rag-chapter-extractor)** | `extract_youtube_transcript_and_rag_chapters` | **~1,660 条视频/月免费** (`$3.00/1K`) | 免浏览器提取多语种字幕、章节节点与带时间戳直链的 RAG 分块 |
| 8 | **[GitHub 开源仓情报、SPDX 许可证风险与开发者线索](https://apify.com/ponderable_zeitgeist/github-oss-dev-lead-intelligence)** | `extract_github_repo_and_dev_leads` | **~1,250 条/月免费** | 增长动量评分、AI/MCP 技术栈识别、商用合规风险与维护者联系方式 |
| 9 | **[HN / StackOverflow / Dev.to 购买意向线索挖掘](https://apify.com/ponderable_zeitgeist/hn-dev-buying-intent-lead-miner)** | `mine_developer_buying_intent_leads` | **~1,250 条线索/月免费** (`$4.00/1K`) | 竞品流失吐槽检索、`0–100` 购买意向打分与 SDR 破冰话术 |
