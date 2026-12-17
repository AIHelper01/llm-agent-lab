# w-MCP Demo and w-Time MCP

English | [Simplified Chinese](../../../../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/00_mcp-server-demo/README.md)

## Import both Docker servers in Cherry Studio

Open Cherry Studio on the same computer. Go to **Settings → MCP → Add → Import from JSON**. Clear the field, paste the full JSON below and confirm. You can also copy [cherry-studio.json](cherry-studio.json). No Python path, command or key is needed.

If these names already exist, edit the entries. Choose **Streamable HTTP** for both and use the URLs below. Disable any old stdio time entry to avoid duplicates.

```json
{
  "mcpServers": {
    "w-MCPDemo": {
      "type": "streamableHttp",
      "url": "http://127.0.0.1:16684/mcp"
    },
    "w-TimeMCP": {
      "type": "streamableHttp",
      "url": "http://127.0.0.1:16685/mcp"
    }
  }
}
```

Check that both servers are on. Enable them in chat and choose a model that can call tools. Expand the call record to check the name and result.

| Server | Tools | Test prompt | Expected result |
|---|---|---|---|
| w-MCPDemo | `ping`, `add` | Call add to calculate 3 plus 8. | 11 |
| w-TimeMCP | `get_current_time`, `convert_time` | Call convert_time to convert 09:00 in Shanghai on 2026-12-17 to UTC. | 01:00 UTC on the same day |

If a connection fails, check both containers and tools from the root of `w-mcp-dev`.

```bash
docker compose ps mcp-demo mcp-time
python3 mcp_ctl.py check mcp-demo mcp-time
```

**Shared classroom server.** In the `w-mcp-dev` folder, run `docker compose ps mcp-demo mcp-time`. If healthy, skip the standalone deployment below and go straight to the client. Do not start a second copy on the same ports.

## Deploy with Docker Compose after development

During development, test the time tools over stdio or run the demo script directly. When several local clients need the tools, let Docker keep the servers running. You can close the notebook. Each client only needs a URL.

### 1. Start both servers

Start Docker. From the root of `llm-agent-lab`, enter this folder. Both editions use the Compose project name `w-agent-lab`. Pick one folder and use it throughout. No model or API key is needed.

```bash
cd english/03-practice/03_tools/02_mcp/cases/00_mcp-server-demo
docker compose config --quiet
docker compose up -d --build --wait
docker compose ps
```

**Local build used in class.** The first download timed out. This machine already had a trusted `w-demo-mcp:latest` image from `w-mcp-dev` with Python 3.12, MCP 1.30.0 and time zone data. We used the commands below to build both services from the scripts in this folder. Use the same commands after edits if you want to keep this base image. For a new machine, use the standard build above.

```bash
docker compose build --build-arg MCP_BASE=w-demo-mcp:latest
docker compose up -d --no-build --wait
```

| Service | URL on the host | Tools |
|---|---|---|
| `w-demo` | `http://127.0.0.1:16684/mcp` | `ping`, `add` |
| `w-time` | `http://127.0.0.1:16685/mcp` | `get_current_time`, `convert_time` |

The [Dockerfile](Dockerfile) uses Python, the MCP SDK and time zone data. Both scripts run as a non-root user. [Compose](compose.yaml) starts two containers. Each has its own port 8000. The host maps these to 16684 and 16685. The time container sets `TIME_MCP_TRANSPORT=streamable-http`. The time script still uses stdio by default when run directly.

### 2. Check the servers

```bash
curl -fsS http://127.0.0.1:16684/health
curl -fsS http://127.0.0.1:16685/health
```

Both services should show `healthy` and return `ok: true`. This checks HTTP only. Open [step 8 in the notebook](../../extended.ipynb). Connect to `/mcp`, initialize a session, list tools and call them. Expect `3 + 8 = 11` and 09:00 in Shanghai to become 01:00 UTC. Always pass a time zone. The container may use a different local time.

### 3. Connect a client

On the host, select Streamable HTTP, enter each URL and refresh the tool list. For LangChain, run this example in a notebook with the course packages installed.

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "w-demo": {"transport": "streamable_http", "url": "http://127.0.0.1:16684/mcp"},
    "w-time": {"transport": "streamable_http", "url": "http://127.0.0.1:16685/mcp"},
})
tools = await client.get_tools()
print(sorted(tool.name for tool in tools))
```

### 4. Update and troubleshoot

The build copies code into the image. Rebuild after edits. A restart alone runs the old code.

```bash
docker compose logs --tail=50 w-demo w-time
docker compose up -d --build --wait
```

- If a port is busy, check `docker ps`. The demo and time servers in `w-mcp-dev` use 16684 and 16685. Run just one copy or change the host port and update the client URL.
- Check `/health` first. Then make sure the client uses `/mcp`. On the same Compose network, use `http://w-time:8000/mcp`. Inside a container, `127.0.0.1` points to that container.
- Use `docker compose stop` and `docker compose start` to pause and resume. Use `docker compose down` only when you want to remove these containers.
- Both ports are local to the host. Add access controls and TLS before sharing across machines. Pass secrets at runtime and keep the real `.env` out of the image.

## Local development

Requirements: Python 3.12 and `mcp>=1.12,<2`; `w-time_mcp_server.py` also needs `tzdata`.

### Option 1: pip into an existing environment

```bash
python -m pip install "mcp>=1.12,<2" tzdata
```

`tzdata` supplies IANA timezone data on systems without a timezone database,
including many Windows installations. UTC and server-local time do not need it.

### Option 2: uv ephemeral run, no installation

Nothing touches the current Python interpreter:

```bash
# HTTP demo server (tool / resource / prompt)
uv run --no-project --with "mcp>=1.12,<2" python w-mcp_demo_server.py

# stdio time server
uv run --no-project --with "mcp>=1.12,<2" --with tzdata python w-time_mcp_server.py
```

### Option 3: uv with a pinned virtual environment

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python "mcp>=1.12,<2" tzdata
uv run --python .venv/bin/python w-mcp_demo_server.py
```

To reuse the companion course kernel environment, replace `.venv/bin/python` with
that environment's absolute path, for example
`uv pip install --python <your-path>/env_agent_uv/.venv/bin/python "mcp>=1.12,<2" tzdata`.

## HTTP demonstration

```bash
python w-mcp_demo_server.py
```

Server name: `w-MCPDemo`. Default URL: `http://127.0.0.1:8000/mcp`.
`DEMO_MCP_HOST` defaults to `0.0.0.0`; set it to `127.0.0.1` for local-only use.
`DEMO_MCP_PORT` defaults to 8000; invalid values fall back to 8000.
Keep-alive and graceful-shutdown timeouts are one and two seconds.
Host/Origin checks follow FastMCP's defaults; no authentication is added.

| Capability | Behavior |
| --- | --- |
| Tool `ping()` | Server identity, transport and port |
| Tool `add(a, b)` | Add integers; returns a language-neutral integer |
| Resource `greeting://Alice` | English greeting |
| Resource `greeting://Alice/en`, `greeting://Alice/zh` | Select the greeting language explicitly |
| Prompt `greet_user(name, style="friendly", language="en")` | Friendly, formal or casual greeting instructions; unknown styles fall back to friendly |

Names retain their original text and must contain a non-whitespace character,
with a maximum length of 200 characters. Validation errors are reported by MCP.
The language is part of localized resource URIs because template variables must
match function parameters. Prompts are instructions, not generated greetings.

## Time tools over stdio

```bash
python w-time_mcp_server.py
```

Server name: `w-TimeMCP`. Let an MCP client launch it and own its standard streams.
Do not use stdout for extra logging.

| Tool | Behavior |
| --- | --- |
| `get_current_time(timezone_name="", language="en")` | Server-local time by default, or UTC/IANA zone; aware ISO-8601, Unix timestamp, UTC offset and legacy current_time field |
| `convert_time(iso_time, to_timezone="UTC", from_timezone="", language="en")` | Convert an ISO-8601 timestamp; naive input requires a source zone |

An explicit UTC offset and `from_timezone` cannot be combined. Ambiguous or
nonexistent daylight-saving local times are rejected: supply an explicit offset
when selecting one of the repeated instants. Invalid zones return a localized
error and may indicate that timezone data needs installation. The server clock
belongs to the server machine, not necessarily the client's timezone.

## Connect Codex to the same Docker servers

```toml
[mcp_servers.w-MCPDemo]
url = "http://127.0.0.1:16684/mcp"

[mcp_servers.w-TimeMCP]
url = "http://127.0.0.1:16685/mcp"
```

### Codex with local scripts (optional)

Add the Streamable HTTP server in one line and confirm with `codex mcp list`:

```bash
codex mcp add w-MCPDemo --url http://127.0.0.1:8000/mcp
codex mcp list
```

Alternatively edit `~/.codex/config.toml` directly. Codex uses `url` for
Streamable HTTP and `command` plus `args` for stdio:

```toml
[mcp_servers.w-MCPDemo]
url = "http://127.0.0.1:8000/mcp"

[mcp_servers.w-TimeMCP]
command = "uv"
args = [
  "run", "--no-project",
  "--with", "mcp>=1.12,<2", "--with", "tzdata",
  "python", "/absolute/path/w-time_mcp_server.py",
]
startup_timeout_sec = 20
```

Restart Codex after editing the config so tool lists reload. To expose only some
tools, add `enabled_tools = ["ping", "add"]`.

## Validation

From the parent `mcp` directory, install `python-dotenv requests` as well for the
combined weather/file regression suite, then run:

```bash
python -B -m unittest -v test_weather_demo test_bilingual_tools
```

Tests cover both languages, live HTTP MCP tools/resources/prompts, stdio time
calls, UTC/IANA conversion and daylight-saving boundaries. They use local
fixtures rather than live weather data. See [Showcase](SHOWCASE.md).
