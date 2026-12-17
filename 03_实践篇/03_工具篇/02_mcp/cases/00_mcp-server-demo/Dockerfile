ARG MCP_BASE=python:3.12-slim
FROM ${MCP_BASE}
WORKDIR /course
RUN --mount=type=cache,target=/root/.cache/pip \
    python -m pip install --disable-pip-version-check --timeout 120 "mcp==1.30.0" && \
    python -c "from zoneinfo import ZoneInfo; ZoneInfo('Asia/Shanghai')"
COPY w-mcp_demo_server.py w-time_mcp_server.py ./
ENV PYTHONDONTWRITEBYTECODE=1 DEMO_MCP_HOST=0.0.0.0 DEMO_MCP_PORT=8000
USER 65532:65532
EXPOSE 8000
CMD ["python", "w-mcp_demo_server.py"]
