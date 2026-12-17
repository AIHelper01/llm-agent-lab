# Function Calling

[English](../../../english/03-practice/03_tools/01_function-calling/README.md) | 简体中文

[中文教程](01_fc-practice.ipynb) | [英文教程](../../../english/03-practice/03_tools/01_function-calling/01_fc-practice.ipynb)

默认用 **Qwen3.8-Flash-Next**（`my_qwen3.8_flash_next`）。备选 **DeepSeek Flash**（`deepseek-flash`）。在仓库根目录 `.env` 里只保留一行选择器。

```dotenv
AGENT_PROVIDER=qwen
# AGENT_PROVIDER=deepseek
```

切换后重新运行创建客户端、模型和 Agent 的单元。也可单次调用 `create_model("deepseek")` 或 `chat_client("deepseek")`。只读取所选服务的密钥。不会自动切换。

2026-12-17 在项目 uv 环境中使用 Qwen3.8-Flash-Next 实跑。先看无工具时的回答，再检查模型选择的函数和参数。本次通过 OpenWeather 查询实时天气。

环境、示例和测试见[专题入口](../README.md)。

**课堂顺序**　理解智能体 → 测试模型和天气接口 → 定义函数与参数 → 同题对照 → 分步执行和回传 → 完整单工具与多工具示例 → [过渡到 MCP](../02_mcp/02_mcp-practice.ipynb)。
