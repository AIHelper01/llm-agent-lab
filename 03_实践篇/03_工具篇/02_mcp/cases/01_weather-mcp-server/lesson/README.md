# 天气 MCP 课堂版

[English](../../../../../../english/03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/lesson/README.md)

**本机统一部署**　在 `w-mcp-dev` 根目录运行 `docker compose ps mcp-weather-lab`。状态为 `healthy` 时，跳过下方独立部署命令，直接运行客户端。不要在相同端口重复启动。

先打开[核心 Notebook](../../../02_mcp-practice.ipynb)。[服务端](w-weather_server.py) 发布实况和预报两个工具，[客户端](w-weather_client.py) 列出工具并依次调用。两个版本共用端口，选一份运行。

从项目根目录执行。先在本地 `.env` 设置 `OPENWEATHER_API_KEY`。

```bash
COMPOSE_FILE="03_实践篇/03_工具篇/02_mcp/cases/01_weather-mcp-server/lesson/compose.yaml"
docker compose --env-file .env -f "$COMPOSE_FILE" up -d --build --wait
docker compose --env-file .env -f "$COMPOSE_FILE" ps
curl -fsS http://127.0.0.1:16686/health
uv run --locked python "03_实践篇/03_工具篇/02_mcp/cases/01_weather-mcp-server/lesson/w-weather_client.py"
```

本机已有可信的天气镜像，用下面两行替代上面的构建启动命令。只复用依赖，工具代码来自当前目录。
```bash
docker compose --env-file .env -f "$COMPOSE_FILE" build --build-arg MCP_BASE=w-weather-mcp:latest
docker compose --env-file .env -f "$COMPOSE_FILE" up -d --no-build --wait
```

Cherry Studio 选择 Streamable HTTP，连接 `http://127.0.0.1:16686/mcp`。应只看到 `get_weather`、`get_forecast`。两个工具都接收 `location`。只绑定本机，无需向客户端提供密钥。

修改脚本后重新构建。检查日志或停止本组服务时使用下列命令。

```bash
docker compose --env-file .env -f "$COMPOSE_FILE" logs --tail=30
docker compose --env-file .env -f "$COMPOSE_FILE" stop
```
