# w-MCP Demo 与 w-Time MCP

[English](../../../../../english/03-practice/03_tools/02_mcp/cases/00_mcp-server-demo/README.md) | 简体中文

## Cherry Studio 一次导入两个 Docker 服务

在同一台电脑上打开 Cherry Studio。进入 **设置 → MCP → 添加 → 从 JSON 导入**，清空输入框，粘贴下面完整的 JSON，点击确认。也可直接复制 [cherry-studio.json](cherry-studio.json) 的内容。无需填写 Python 路径、命令或密钥。

如果列表中已有同名条目，直接编辑它们，类型都选 **Streamable HTTP**，分别填入下面的地址。将旧的 stdio 时间服务停用，避免重复添加。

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

确认两个开关已开启。在对话里启用这两个服务，选择支持工具调用的模型。打开调用记录，核对工具名和结果。

| 服务 | 应显示的工具 | 测试提问 | 预期结果 |
|---|---|---|---|
| w-MCPDemo | `ping`、`add` | 请调用 add 计算 3 加 8。 | 11 |
| w-TimeMCP | `get_current_time`、`convert_time` | 请调用 convert_time，把 2026-12-17 上海时间 09:00 转成 UTC。 | 当天 01:00 UTC |

如果连接失败，在 `w-mcp-dev` 根目录检查容器和实际工具调用。

```bash
docker compose ps mcp-demo mcp-time
python3 mcp_ctl.py check mcp-demo mcp-time
```

**本机统一部署**　在 `w-mcp-dev` 根目录运行 `docker compose ps mcp-demo mcp-time`。状态为 `healthy` 时，跳过下方独立部署命令，直接运行客户端。不要在相同端口重复启动。

## 开发完成后，用 Docker Compose 部署

开发时，先用 stdio 测试时间工具，或直接运行 Demo 脚本。交付给多个本机客户端时，让 Docker 管理进程。即使关闭 Notebook，服务也会继续运行。客户端只需知道各自的 URL。

### 1. 启动两个服务

先启动 Docker，再从 `llm-agent-lab` 根目录进入本目录。两种语言共用 Compose 项目名 `w-agent-lab`，选一个目录操作即可。示例不需要模型或 API 密钥。

```bash
cd 03_实践篇/03_工具篇/02_mcp/cases/00_mcp-server-demo
docker compose config --quiet
docker compose up -d --build --wait
docker compose ps
```

**本机实测的构建方式。** 首次下载依赖超时，本机已有来自 `w-mcp-dev` 的可信镜像 `w-demo-mcp:latest`，包含 Python 3.12、MCP 1.30.0 和系统时区数据。下面两条命令复用该环境，重新打包当前目录的两个脚本。后续修改代码要继续使用这个基础镜像时，也执行这两条命令。新电脑使用上面的标准构建方式。

```bash
docker compose build --build-arg MCP_BASE=w-demo-mcp:latest
docker compose up -d --no-build --wait
```

| 服务 | 宿主机连接地址 | 工具 |
|---|---|---|
| `w-demo` | `http://127.0.0.1:16684/mcp` | `ping`、`add` |
| `w-time` | `http://127.0.0.1:16685/mcp` | `get_current_time`、`convert_time` |

[Dockerfile](Dockerfile) 使用 Python 3.12、安装 MCP SDK 并检查系统时区数据，以普通用户运行脚本。[compose.yaml](compose.yaml) 用两个独立容器运行相同的代码包。两个容器内部都能用 8000 端口，宿主机分别映射到 16684 和 16685。时间服务在容器内通过 `TIME_MCP_TRANSPORT=streamable-http` 切换传输方式，直接运行脚本仍默认使用 stdio。

### 2. 验证服务

```bash
curl -fsS http://127.0.0.1:16684/health
curl -fsS http://127.0.0.1:16685/health
```

两个服务都应显示 `healthy`，并返回 `ok: true`。这一步只检查 HTTP。打开 [实战 Notebook 第 8 步](../../extended.ipynb)，连接 `/mcp`，初始化会话，列出工具，再调用它们。应看到 `3 + 8 = 11`，上海 09:00 换算为 UTC 01:00。时间工具请显式传时区，容器的本地时间可能与电脑不同。

### 3. 接入客户端

在宿主机客户端中选择 Streamable HTTP，分别填入表中 URL，刷新工具清单。使用 LangChain 时，在已安装课程依赖的 Notebook 中运行以下代码。

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "w-demo": {"transport": "streamable_http", "url": "http://127.0.0.1:16684/mcp"},
    "w-time": {"transport": "streamable_http", "url": "http://127.0.0.1:16685/mcp"},
})
tools = await client.get_tools()
print(sorted(tool.name for tool in tools))
```

### 4. 更新与排错

代码会复制进镜像，修改后重新构建。只重启容器会沿用旧代码。

```bash
docker compose logs --tail=50 w-demo w-time
docker compose up -d --build --wait
```

- 端口冲突时先运行 `docker ps`。`w-mcp-dev` 的 Demo 和时间服务使用 16684 和 16685。只启动一份，或修改宿主机端口并同步客户端 URL。
- 连接失败时先查 `/health`，再检查客户端是否使用 `/mcp`。同一 Compose 网络内可用 `http://w-time:8000/mcp`。容器内的 `127.0.0.1` 指向容器自己。
- `docker compose stop` 暂停本组服务，`docker compose start` 恢复。结束实验并移除本组容器时才用 `docker compose down`。
- 两个端口只绑定本机。跨机器使用前要配置访问控制和 TLS，密钥通过运行时环境注入。不要把真实 `.env` 打包进镜像。

## 开发阶段的本地运行方式

依赖 Python 3.12 与 `mcp>=1.12,<2`；`w-time_mcp_server.py` 另需 `tzdata`。

### 方式一：pip 装进现有环境

```bash
python -m pip install "mcp>=1.12,<2" tzdata
```

`tzdata` 为没有系统时区数据库的环境（常见于 Windows）提供 IANA 数据。UTC 和服务器本地时间不依赖它。

### 方式二：uv 临时环境免安装启动

不污染当前 Python，一条命令起服务：

```bash
# HTTP 演示服务（tool / resource / prompt）
uv run --no-project --with "mcp>=1.12,<2" python w-mcp_demo_server.py

# stdio 时间服务
uv run --no-project --with "mcp>=1.12,<2" --with tzdata python w-time_mcp_server.py
```

### 方式三：uv 固定虚拟环境

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/bin/python "mcp>=1.12,<2" tzdata
uv run --python .venv/bin/python w-mcp_demo_server.py
```

要复用本仓库配套内核环境，把 `.venv/bin/python` 换成该环境的绝对路径即可，
例如 `uv pip install --python <你的路径>/env_agent_uv/.venv/bin/python "mcp>=1.12,<2" tzdata`。

## HTTP 基础示例

```bash
python w-mcp_demo_server.py
```

服务标识 `w-MCPDemo`，默认地址 `http://127.0.0.1:8000/mcp`。
`DEMO_MCP_HOST` 默认 0.0.0.0，仅本机可设 127.0.0.1；`DEMO_MCP_PORT` 默认 8000，无效值回退默认。
keep-alive 和优雅关闭等待分别为 1、2 秒。Host/Origin 校验沿用 FastMCP 默认，不新增鉴权。

| 能力 | 行为 |
| --- | --- |
| `ping()` | 返回服务名、传输和端口 |
| `add(a,b)` | 整数相加，返回不区分语言的数字 |
| `greeting://Alice` | 英文问候 resource |
| `greeting://Alice/en`、`greeting://Alice/zh` | 按 URI 选择语言 |
| `greet_user(name, style="friendly", language="en")` | 生成问候指令，支持 friendly/formal/casual，未知风格回退 friendly |

姓名保留原文，必须有非空白字符且不超过 200 字符。校验错误由 MCP 返回。
语言放入 resource URI，以匹配模板参数；prompt 返回写作指令，不是模型生成的最终问候。

## stdio 时间工具

```bash
python w-time_mcp_server.py
```

服务标识 `w-TimeMCP`，由 MCP 客户端启动并管理标准流；不要向 stdout 添加普通日志。

| 工具 | 行为 |
| --- | --- |
| `get_current_time(timezone_name="", language="en")` | 默认服务器本地时间；可选择 UTC 或 IANA 时区；返回带偏移 ISO-8601、Unix 时间戳、UTC 偏移及兼容的 current_time 字段 |
| `convert_time(iso_time, to_timezone="UTC", from_timezone="", language="en")` | 转换 ISO-8601 时间；无偏移输入必须提供源时区 |

显式 UTC 偏移不能与 from_timezone 同时使用。夏令时造成的歧义时刻或不存在时刻会拒绝，需用显式偏移选择具体瞬间。
无效时区返回本地化错误；也可能需要安装时区数据。服务器时钟不一定与客户端本地时间相同。

## Codex 连接同一组 Docker 服务

```toml
[mcp_servers.w-MCPDemo]
url = "http://127.0.0.1:16684/mcp"

[mcp_servers.w-TimeMCP]
url = "http://127.0.0.1:16685/mcp"
```

### Codex 本地脚本开发模式（选做）

Streamable HTTP 服务一行添加，`codex mcp list` 校验：

```bash
codex mcp add w-MCPDemo --url http://127.0.0.1:8000/mcp
codex mcp list
```

也可以直接写 `~/.codex/config.toml`。Codex 用 `url` 表示 Streamable HTTP，
用 `command` + `args` 表示 stdio：

```toml
[mcp_servers.w-MCPDemo]
url = "http://127.0.0.1:8000/mcp"

[mcp_servers.w-TimeMCP]
command = "uv"
args = [
  "run", "--no-project",
  "--with", "mcp>=1.12,<2", "--with", "tzdata",
  "python", "/绝对路径/w-time_mcp_server.py",
]
startup_timeout_sec = 20
```

改完配置需重启 Codex 才会重新加载工具列表。只想暴露部分工具时，可加
`enabled_tools = ["ping", "add"]`。

## 验证

父级 `mcp` 目录的联合测试还需安装 python-dotenv、requests：

```bash
python -B -m unittest -v test_weather_demo test_bilingual_tools
```

覆盖中英文、真实 HTTP tools/resources/prompts、stdio 时间调用、UTC/IANA 转换及夏令时边界。
天气使用本地模拟数据。见 [Showcase](SHOWCASE.md)。
