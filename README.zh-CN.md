# LLM Agent Lab

[中文项目说明](README.md) · [English](english/README.md)

## 第一次上课

先用[离线实验](快速入门.ipynb)看一次工具调用，再做[函数调用](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/01_fc-practice.ipynb)和 [MCP](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/02_mcp-practice.ipynb)。最后让学生解释，哪一步是模型提出的请求，哪一步是程序执行的结果。

[安装与环境准备](README.md#快速开始) · [模型配置](%E6%A8%A1%E5%9E%8B%E7%BB%9F%E4%B8%80%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.ipynb) · [工具专题](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/README.md)

## 课堂路线与实测结果

从仓库根目录执行 `uv run --locked jupyter lab`。选择项目环境，在一个单元中运行 `import sys; print(sys.executable)`，确认路径包含本项目的 `.venv`。本次分章节使用 Python 3.12.12 实跑。函数调用、MCP 和 LangChain 综合实战使用默认模型 Qwen3.8-Flash-Next，其他章节的模型请求使用 DeepSeek Flash。

| 任务 | 观察什么 | 本次结果 |
|---|---|---|
| 离线入门 | 请求和执行分别由谁完成 | 3 × 8 得到 24，换成 5 本得到 40，未知工具返回错误 |
| 模型配置 | SDK 与 LangChain 是否走同一路线 | 都使用 `deepseek-flash`，2 + 2 都回答 4 |
| 函数调用 | 比较有无工具时的回答 | 没有工具时 `tool_calls` 为空。提供函数后模型选择了 `get_weather` |
| MCP | 把 FC 天气函数封装成服务，部署后接入两个客户端 | Qwen 选对两个天气工具，Python 实测当前天气和 3 个预报时段，Cherry Studio 按步骤练习 |
| Skill | 区分模型选择与工具执行 | 模型选择 forecast。固定测试数据中，脚本和 MCP 都得到 8 个预报时段 |
| LangChain | 检查工具结果、记忆与审批 | 读取 5 个样例，生成改名建议，未批准修改。审批中断可在消息中查看 |

**MCP 主线**　[从天气函数到 Docker 服务](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/02_mcp-practice.ipynb)，再拓展到文件操作。

**实测结果**　12 月 17 日复跑 Tavily，普通搜索返回 2 条结果，新闻搜索返回 3 条。Python 和 MCP 天气查询均通过 OpenWeather 实测。Skill 的固定测试数据只用于对照。

**本地检索实测**　模型配置第 4 节使用本机 Xinference。将 [.env.example](.env.example) 中的四项 `XINFERENCE_*` 配置复制到本地 `.env`，按需填写推理密钥。运行前确认 `qwen3-embedding-06b-xinference` 和 `qwen3-reranker-06b-xinference` 均已启动。 本次生成了 5 个 1024 维向量，重排后巴黎仍排第一，第二、三名交换了位置。

## 切换聊天模型

默认用 **Qwen3.8-Flash-Next**（`my_qwen3.8_flash_next`）。备选 **DeepSeek Flash**（`deepseek-flash`）。在仓库根目录 `.env` 里只保留一行选择器。

```dotenv
AGENT_PROVIDER=qwen
# AGENT_PROVIDER=deepseek
```

切换后重新运行创建客户端、模型和 Agent 的单元。也可单次调用 `create_model("deepseek")` 或 `chat_client("deepseek")`。只读取所选服务的密钥。不会自动切换。

## 入门

| 中文课程 | 对照 |
|---|---|
| [智能体图解](00_%E5%9B%BE%E9%80%9F%E8%A7%88/README.md) | [English](english/00-overview/README.md) |
| [离线实验：第一次工具调用](%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8.ipynb) | [English](english/first-agent.ipynb) |
| [模型统一配置](%E6%A8%A1%E5%9E%8B%E7%BB%9F%E4%B8%80%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.ipynb) | [English](english/model-configuration.ipynb) |

## 理论

| 中文课程 | 对照 |
|---|---|
| [智能体速览](01_%E7%90%86%E8%AE%BA%E7%AF%87/00_%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8.md) | [English](english/01-theory/00-zhi-neng-ti-yi-ye-zhi.md) |
| [初识智能体](01_%E7%90%86%E8%AE%BA%E7%AF%87/01_%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md) | [English](english/01-theory/01-chu-shi-zhi-neng-ti.md) |
| [智能体发展史](01_%E7%90%86%E8%AE%BA%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E5%8F%91%E5%B1%95%E5%8F%B2.md) | [English](english/01-theory/02-zhi-neng-ti-fa-zhan-shi.md) |
| [大语言模型基础](01_%E7%90%86%E8%AE%BA%E7%AF%87/03_%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80.md) | [English](english/01-theory/03-da-yu-yan-mo-xing-ji-chu.md) |
| [经典智能体范式](01_%E7%90%86%E8%AE%BA%E7%AF%87/04_%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md) | [English](english/01-theory/04-zhi-neng-ti-jing-dian-fan-shi-gou-jian.md) |
| [从提示词到运行环境](01_%E7%90%86%E8%AE%BA%E7%AF%87/05_%E6%99%BA%E8%83%BD%E4%BD%93%E5%B7%A5%E7%A8%8B%E8%8C%83%E5%BC%8F%E7%9A%84%E6%BC%94%E8%BF%9B.md) | [English](english/01-theory/05-zhi-neng-ti-gong-cheng-fan-shi-de-yan-jin.md) |

## 协议

| 中文课程 | 对照 |
|---|---|
| [智能体通信协议](02_%E5%8D%8F%E8%AE%AE%E7%AF%87/01_%E6%99%BA%E8%83%BD%E4%BD%93%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE.md) | [English](english/02-protocols/01-zhi-neng-ti-tong-xin-xie-yi.md) |
| [Skills 与 MCP](02_%E5%8D%8F%E8%AE%AE%E7%AF%87/02_AgentSkills%E8%A7%A3%E8%AF%BB.md) | [English](english/02-protocols/02-agentskills-jie-du.md) |
| [Skills 补充实践](02_%E5%8D%8F%E8%AE%AE%E7%AF%87/03_AgentSkills%E8%A1%A5%E5%85%85.md) | [English](english/02-protocols/03-agentskills-bu-chong.md) |

## 模型

| 中文课程 | 对照 |
|---|---|
| [DeepSeek 技术演进](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/DeepSeek%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) | [English](english/03-practice/01-models/deepseek-ji-shu-yan-jin.md) |
| [GLM 技术演进](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/GLM%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) | [English](english/03-practice/01-models/glm-he-xin-ji-shu-yan-jin.md) |
| [Kimi 技术演进](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Kimi%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) | [English](english/03-practice/01-models/kimi-he-xin-ji-shu-yan-jin.md) |
| [大模型术语](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/LLM%E7%83%AD%E8%AF%8D.md) | [English](english/03-practice/01-models/llm-re-ci.md) |
| [Qwen 技术演进](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Qwen%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) | [English](english/03-practice/01-models/qwen-he-xin-ji-shu-yan-jin.md) |
| [从函数调用到智能体](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E4%BB%8EFunctionCalling%E5%88%B0Agent_MCP_Skills_Reasoning_ToolUse.md) | [English](english/03-practice/01-models/cong-functioncalling-dao-agent-mcp-skills-reasoning-tooluse.md) |
| [面向智能体的模型能力](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B_Agent%E6%97%B6%E4%BB%A3.md) | [English](english/03-practice/01-models/da-mo-xing-ji-shu-yan-jin-agent-shi-dai.md) |
| [大模型推理](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%8A%80%E6%9C%AF.md) | [English](english/03-practice/01-models/da-mo-xing-tui-li-ji-shu.md) |
| [位置编码、注意力与专家模型](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9E%B6%E6%9E%84%E4%BC%98%E5%8C%96%E4%B9%8B%E8%B7%AF_PositionEncoding_Attention_MoE.md) | [English](english/03-practice/01-models/da-mo-xing-jia-gou-you-hua-zhi-lu-positionencoding-attention-moe.md) |
| [训练与微调](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%BE%AE%E8%B0%83%E6%8A%80%E6%9C%AF.md) | [English](english/03-practice/01-models/da-mo-xing-xun-lian-yu-wei-diao-ji-shu.md) |

## 工具

| 中文课程 | 对照 |
|---|---|
| [工具专题导航](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/README.md) | [English](english/03-practice/03_tools/README.md) |
| [工具使用概览](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/overview.md) | [English](english/03-practice/03_tools/overview.md) |
| [函数调用实验](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/01_fc-practice.ipynb) | [English](english/03-practice/03_tools/01_function-calling/01_fc-practice.ipynb) |
| [函数调用概览](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/README.md) | [English](english/03-practice/03_tools/01_function-calling/README.md) |
| [MCP 原理](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/01_mcp-theory.md) | [English](english/03-practice/03_tools/02_mcp/01_mcp-theory.md) |
| [MCP 实验](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/02_mcp-practice.ipynb) | [English](english/03-practice/03_tools/02_mcp/02_mcp-practice.ipynb) |
| [MCP 导航](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/README.md) | [English](english/03-practice/03_tools/02_mcp/README.md) |
| [基础服务与时间服务](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/00_mcp-server-demo/README.md) | [English](english/03-practice/03_tools/02_mcp/cases/00_mcp-server-demo/README.md) |
| [时间服务演示](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/00_mcp-server-demo/SHOWCASE.md) | [English](english/03-practice/03_tools/02_mcp/cases/00_mcp-server-demo/SHOWCASE.md) |
| [天气服务](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/01_weather-mcp-server/README.md) | [English](english/03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/README.md) |
| [天气查询演示](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/01_weather-mcp-server/SHOWCASE.md) | [English](english/03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/SHOWCASE.md) |
| [文件工作台](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/README.md) | [English](english/03-practice/03_tools/02_mcp/cases/02_file-mcp-server/README.md) |
| [文件整理演示](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/SHOWCASE.md) | [English](english/03-practice/03_tools/02_mcp/cases/02_file-mcp-server/SHOWCASE.md) |
| [文件工作台测试](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/TESTING.md) | [English](english/03-practice/03_tools/02_mcp/cases/02_file-mcp-server/TESTING.md) |
| [MCP 优化记录](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/OPTIMIZATION.md) | [English](english/03-practice/03_tools/02_mcp/cases/OPTIMIZATION.md) |
| [Skills 导航](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/README.md) | [English](english/03-practice/03_tools/03_skills/README.md) |
| [天气 Skill 与 MCP 对比](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/cases/01_weather_skill/README.md) | [English](english/03-practice/03_tools/03_skills/cases/01_weather_skill/README.md) |
| [Skills 原理与实践](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/skills-theory.md) | [English](english/03-practice/03_tools/03_skills/skills-theory.md) |
| [Skill 与 MCP 对照实验](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/01-skill-practice.ipynb) | [English](english/03-practice/03_tools/03_skills/01-skill-practice.ipynb) |

## 记忆与上下文

| 中文课程 | 对照 |
|---|---|
| [记忆与检索](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/00_%E8%AE%B0%E5%BF%86%E4%B8%8E%E6%A3%80%E7%B4%A2.md) | [English](english/03-practice/04-memory/00-ji-yi-yu-jian-suo.md) |
| [记忆系统入门](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/01_%E5%BD%93%E4%BB%A3Agent%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%85%A5%E9%97%A8%E4%BB%8B%E7%BB%8D.md) | [English](english/03-practice/04-memory/01-dang-dai-agent-ji-yi-guan-li-xi-tong-ru-men-jie-shao.md) |
| [Mem0 入门](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/02_Mem0%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) | [English](english/03-practice/04-memory/02-mem0-xiang-mu-kuai-su-ru-men-shi-zhan.md) |
| [Letta 入门](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/03_Letta%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) | [English](english/03-practice/04-memory/03-letta-xiang-mu-kuai-su-ru-men-shi-zhan.md) |
| [GBrain 入门](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/04_GBrain%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) | [English](english/03-practice/04-memory/04-gbrain-xiang-mu-kuai-su-ru-men-shi-zhan.md) |
| [上下文工程](03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/01_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B.md) | [English](english/03-practice/05-context-engineering/01-shang-xia-wen-gong-cheng.md) |

## 综合项目

| 中文课程 | 对照 |
|---|---|
| [低代码方案设计](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) | [English](english/04-capstone/00-design-patterns/01-ji-yu-di-dai-ma-ping-tai-de-zhi-neng-ti-da-jian.md) |
| [开发框架方案设计](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/02_%E5%9F%BA%E4%BA%8E%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E7%9A%84%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) | [English](english/04-capstone/00-design-patterns/02-ji-yu-kai-fa-kuang-jia-de-de-zhi-neng-ti-da-jian.md) |
| [用 Dify 搭建智能体](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) | [English](english/04-capstone/04-dify/01-ji-yu-di-dai-ma-ping-tai-de-zhi-neng-ti-da-jian.md) |
| [Dify 工作流速览](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/02_Dify%E6%9E%84%E5%BB%BA%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8%E9%80%9F%E9%80%9A.md) | [English](english/04-capstone/04-dify/02-dify-gou-jian-zhi-neng-ti-yi-ye-zhi-su-tong.md) |
| [图表练习数据](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/yml/echart%E6%95%B0%E6%8D%AE%E5%8F%AF%E8%A7%86%E5%8C%96%E5%8A%A9%E6%89%8Bdemo%E6%95%B0%E6%8D%AE.md) | [English](english/04-capstone/04-dify/monthly-sales.md) |
| [OpenClaw 安装与调试](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/05_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Openclaw/OpenClaw%EF%BC%88%E5%B0%8F%E9%BE%99%E8%99%BE%EF%BC%89%E5%AE%89%E8%A3%85%E8%B0%83%E8%AF%95%E4%B8%80%E9%A1%B5%E7%BA%B8.md) | [English](english/04-capstone/05-openclaw/openclaw-xiao-long-xia-an-zhuang-tiao-shi-yi-ye-zhi.md) |
| [LangChain 智能体综合实验](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/06_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Langchain/01_Agent%E5%AE%9E%E8%B7%B5-LangChain1.0.ipynb) | [English](english/04-capstone/06-langchain/01-agent-practice-langchain.ipynb) |
| [智能旅行助手](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/01_%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md) | [English](english/04-capstone/07-case-studies/01-zhi-neng-lv-xing-zhu-shou.md) |
| [旅行助手项目说明](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/helloagents-trip-planner/README.md) | [English](english/04-capstone/07-case-studies/helloagents-trip-planner/README.md) |
| [Codex 案例](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Case.md) | [English](english/04-capstone/08-codex/Case.md) |
| [Codex 安装与模型接入](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E5%AE%9E%E8%B7%B5.md) | [English](english/04-capstone/08-codex/codex-shi-jian.md) |
| [Codex 原理](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E7%90%86%E8%AE%BA.md) | [English](english/04-capstone/08-codex/codex-li-lun.md) |
| [Codex 配置与权限](04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E9%87%8D%E8%A6%81%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.md) | [English](english/04-capstone/08-codex/codex-zhong-yao-pei-zhi-shuo-ming.md) |

## 拓展

| 中文课程 | 对照 |
|---|---|
| [构建智能体框架](05_%E6%8B%93%E5%B1%95%E7%AF%87/01_%E6%9E%84%E5%BB%BA%E4%BD%A0%E7%9A%84Agent%E6%A1%86%E6%9E%B6.md) | [English](english/05-extensions/01-gou-jian-ni-de-agent-kuang-jia.md) |
| [智能体评估](05_%E6%8B%93%E5%B1%95%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md) | [English](english/05-extensions/02-zhi-neng-ti-xing-neng-ping-gu.md) |
| [智能体产品体验](05_%E6%8B%93%E5%B1%95%E7%AF%87/03_%E6%99%BA%E8%83%BD%E4%BD%93%E4%BA%A7%E5%93%81%E4%BD%93%E9%AA%8C.md) | [English](english/05-extensions/03-zhi-neng-ti-chan-pin-ti-yan.md) |
