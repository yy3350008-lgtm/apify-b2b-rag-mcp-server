FROM python:3.12-slim
LABEL io.modelcontextprotocol.server.name="io.github.yy3350008-lgtm/apify-b2b-rag-mcp-server"
LABEL org.opencontainers.image.source="https://github.com/yy3350008-lgtm/apify-b2b-rag-mcp-server"
LABEL org.opencontainers.image.description="Zero-dependency 9-in-1 MCP Server & CLI for B2B Leads, Shopify, GEO, SEC XBRL & Scientific RAG"
LABEL org.opencontainers.image.licenses="MIT"

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src

ENV PYTHONUNBUFFERED=1 \
    PYTHONIOENCODING=utf-8 \
    PYTHONPATH=/app/src

RUN useradd --create-home --shell /bin/sh mcpuser && chown -R mcpuser:mcpuser /app
USER mcpuser

ENTRYPOINT ["python3", "/app/src/apify_b2b_rag_mcp/server.py", "mcp"]
