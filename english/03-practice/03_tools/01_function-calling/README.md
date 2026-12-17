# Function Calling

English | [Simplified Chinese](../../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/README.md)

[English tutorial](01_fc-practice.ipynb) | [Chinese tutorial](../../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/01_fc-practice.ipynb)

The default is **Qwen3.8-Flash-Next** (`my_qwen3.8_flash_next`). The second option is **DeepSeek Flash** (`deepseek-flash`). Keep one active setting in the project `.env`.

```dotenv
AGENT_PROVIDER=qwen
# AGENT_PROVIDER=deepseek
```

After a change, rerun the cells that build the client, model and agent. For a single call, use `create_model("deepseek")` or `chat_client("deepseek")`. The lab uses the selected provider only. It never switches on failure.

This run used Qwen3.8-Flash-Next in the project uv environment on 2026-12-17. Compare the reply without tools with the function name and arguments in the next call. This run used live weather data from OpenWeather.

See the [topic index](../README.md) for setup, runnable examples and tests.

**Lab order**  Understand agents → test both APIs → define the function and inputs → ask the same question twice → run the tool and return its result → compare one tool with two → [Move on to MCP](../02_mcp/02_mcp-practice.ipynb).
