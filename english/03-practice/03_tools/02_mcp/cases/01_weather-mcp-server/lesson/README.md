# Weather MCP lab

[Simplified Chinese](../../../../../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/01_weather-mcp-server/lesson/README.md)

**Shared classroom server.** In the `w-mcp-dev` folder, run `docker compose ps mcp-weather-lab`. If healthy, skip the standalone deployment below and go straight to the client. Do not start a second copy on the same ports.

Open the [main notebook](../../../02_mcp-practice.ipynb). The [server](w-weather_server.py) offers current conditions and forecasts. The [client](w-weather_client.py) lists and calls both tools. Run one edition only.

Set `OPENWEATHER_API_KEY` in the project’s local `.env`. Run from the project root.

```bash
COMPOSE_FILE="english/03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/lesson/compose.yaml"
docker compose --env-file .env -f "$COMPOSE_FILE" up -d --build --wait
docker compose --env-file .env -f "$COMPOSE_FILE" ps
curl -fsS http://127.0.0.1:16686/health
uv run --locked python "english/03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/lesson/w-weather_client.py"
```

This computer had a trusted weather image. We used these two lines in place of the build and start command above. The image supplies the packages. The tool code comes from this folder.
```bash
docker compose --env-file .env -f "$COMPOSE_FILE" build --build-arg MCP_BASE=w-weather-mcp:latest
docker compose --env-file .env -f "$COMPOSE_FILE" up -d --no-build --wait
```

In Cherry Studio, use Streamable HTTP at `http://127.0.0.1:16686/mcp`. Expect only `get_weather` and `get_forecast`. Both take `location`. The port is local. The client needs no weather key.

Rebuild after edits. To check logs or stop this service, use the commands below.

```bash
docker compose --env-file .env -f "$COMPOSE_FILE" logs --tail=30
docker compose --env-file .env -f "$COMPOSE_FILE" stop
```
