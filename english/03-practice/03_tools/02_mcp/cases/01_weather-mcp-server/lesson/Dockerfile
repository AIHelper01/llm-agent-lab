ARG MCP_BASE=python:3.12-slim
FROM ${MCP_BASE}
WORKDIR /lesson
RUN python -m pip install --disable-pip-version-check --timeout 120 "mcp==1.30.0" "requests==2.34.2"
COPY w-weather_server.py .
USER 65532:65532
EXPOSE 8000
CMD ["python", "w-weather_server.py"]
