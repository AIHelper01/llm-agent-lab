# LLM Agent Lab

[Simplified Chinese](../README.zh-CN.md) · [Project home](../README.md)

## Start here

Open [your first tool call](first-agent.ipynb). It runs offline without a key. Then try [function calling](03-practice/03_tools/01_function-calling/01_fc-practice.ipynb) and [MCP](03-practice/03_tools/02_mcp/02_mcp-practice.ipynb). In each lab, find the request, the code that runs the tool and the result the model receives.

### Set up Python 3.12

Run these commands from the project root with uv installed.

```bash
uv sync --locked
uv run python main.py
uv run python -m ipykernel install --user --name env_agent --display-name "Python 3.12 (env_agent)"
```

Look for `Hello from 3-4llm-agent!` and select the new kernel in Jupyter or VS Code. For live calls, copy `.env.example` to `.env` only if you have no local file. Check the variable names in [model setup](model-configuration.ipynb) for your provider. Keep keys private.

### How to use the lessons

Read the short introduction and try the question before opening a long example. The longer English notes are translated drafts. Some original figures and sample project interfaces are in Chinese. Find the notebooks, scripts and sample files in the [tools module](03-practice/03_tools/README.md).

## What to check in each lab

Run `uv run --locked jupyter lab` from the project root. In a cell, run `import sys; print(sys.executable)`. Check that the path includes this project's `.venv`. All sections ran on Python 3.12.12. The function calling, MCP and LangChain capstone labs used the default model, Qwen3.8-Flash-Next. Other sections used DeepSeek Flash for model calls.

| Lab | Question | Observed result |
|---|---|---|
| First tool call | Who runs the function? | The program returned 24 for three notebooks and 40 for five. It rejected an unknown tool. |
| Model setup | Did both clients use the same model? | Both used `deepseek-flash` and returned 4 for 2 + 2. |
| Function calling | What changes when we offer a tool? | Without tools, `tool_calls` was empty. With tools, the model chose `get_weather`. |
| MCP | Share the FC weather function through Docker | Qwen picked both tools correctly. Python checked current weather and three forecast slots. Then try Cherry Studio. |
| Skill | Do the script and MCP agree? | The model chose forecast. Both routes returned eight periods from the same fixed test data. |
| LangChain | What did the agent actually change? | It read five samples and suggested names. No changes were approved. Look for the pause in the approval exercise. |

**MCP lab**  [Turn the weather function into a Docker service](03-practice/03_tools/02_mcp/02_mcp-practice.ipynb), then try file tools.

**Live results.** On December 17, Tavily returned two web results and three news results. Python and MCP both returned live data from OpenWeather. The skill comparison uses fixed test data.

**Local search test.** Section 4 of the model setup lab uses Xinference. Copy the four `XINFERENCE_*` settings from [.env.example](../.env.example) to your local `.env`. Add an inference key if needed. Start `qwen3-embedding-06b-xinference` and `qwen3-reranker-06b-xinference`. The test returned five vectors with 1,024 values each. Paris stayed first. The second and third sentences switched places.

## Switch chat models

The default is **Qwen3.8-Flash-Next** (`my_qwen3.8_flash_next`). The second option is **DeepSeek Flash** (`deepseek-flash`). Keep one active setting in the project `.env`.

```dotenv
AGENT_PROVIDER=qwen
# AGENT_PROVIDER=deepseek
```

After a change, rerun the cells that build the client, model and agent. For a single call, use `create_model("deepseek")` or `chat_client("deepseek")`. The lab uses the selected provider only. It never switches on failure.

## Getting started

| English lesson | Other edition |
|---|---|
| [An illustrated guide to agents](00-overview/README.md) | [Chinese](../00_%E5%9B%BE%E9%80%9F%E8%A7%88/README.md) |
| [Your first tool call, offline](first-agent.ipynb) | [Chinese](../%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8.ipynb) |
| [Set up model clients](model-configuration.ipynb) | [Chinese](../%E6%A8%A1%E5%9E%8B%E7%BB%9F%E4%B8%80%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.ipynb) |

## Agent basics

| English lesson | Other edition |
|---|---|
| [An agent at a glance](01-theory/00-zhi-neng-ti-yi-ye-zhi.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/00_%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8.md) |
| [What is an AI agent?](01-theory/01-chu-shi-zhi-neng-ti.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/01_%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md) |
| [How agents evolved](01-theory/02-zhi-neng-ti-fa-zhan-shi.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E5%8F%91%E5%B1%95%E5%8F%B2.md) |
| [How language models work](01-theory/03-da-yu-yan-mo-xing-ji-chu.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/03_%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80.md) |
| [Three ways to solve a task](01-theory/04-zhi-neng-ti-jing-dian-fan-shi-gou-jian.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/04_%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md) |
| [Prompts, context and the agent runtime](01-theory/05-zhi-neng-ti-gong-cheng-fan-shi-de-yan-jin.md) | [Chinese](../01_%E7%90%86%E8%AE%BA%E7%AF%87/05_%E6%99%BA%E8%83%BD%E4%BD%93%E5%B7%A5%E7%A8%8B%E8%8C%83%E5%BC%8F%E7%9A%84%E6%BC%94%E8%BF%9B.md) |

## Protocols and skills

| English lesson | Other edition |
|---|---|
| [How agents communicate](02-protocols/01-zhi-neng-ti-tong-xin-xie-yi.md) | [Chinese](../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/01_%E6%99%BA%E8%83%BD%E4%BD%93%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE.md) |
| [Agent Skills and MCP](02-protocols/02-agentskills-jie-du.md) | [Chinese](../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/02_AgentSkills%E8%A7%A3%E8%AF%BB.md) |
| [Build and test a skill](02-protocols/03-agentskills-bu-chong.md) | [Chinese](../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/03_AgentSkills%E8%A1%A5%E5%85%85.md) |

## Models

| English lesson | Other edition |
|---|---|
| [How DeepSeek models changed](03-practice/01-models/deepseek-ji-shu-yan-jin.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/DeepSeek%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) |
| [How GLM models changed](03-practice/01-models/glm-he-xin-ji-shu-yan-jin.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/GLM%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) |
| [How Kimi models handle long tasks](03-practice/01-models/kimi-he-xin-ji-shu-yan-jin.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Kimi%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) |
| [Common LLM terms](03-practice/01-models/llm-re-ci.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/LLM%E7%83%AD%E8%AF%8D.md) |
| [How Qwen models changed](03-practice/01-models/qwen-he-xin-ji-shu-yan-jin.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Qwen%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md) |
| [From function calls to agents](03-practice/01-models/cong-functioncalling-dao-agent-mcp-skills-reasoning-tooluse.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E4%BB%8EFunctionCalling%E5%88%B0Agent_MCP_Skills_Reasoning_ToolUse.md) |
| [What an agent needs from a model](03-practice/01-models/da-mo-xing-ji-shu-yan-jin-agent-shi-dai.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B_Agent%E6%97%B6%E4%BB%A3.md) |
| [How a model generates a reply](03-practice/01-models/da-mo-xing-tui-li-ji-shu.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%8A%80%E6%9C%AF.md) |
| [Position, attention and experts](03-practice/01-models/da-mo-xing-jia-gou-you-hua-zhi-lu-positionencoding-attention-moe.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9E%B6%E6%9E%84%E4%BC%98%E5%8C%96%E4%B9%8B%E8%B7%AF_PositionEncoding_Attention_MoE.md) |
| [Training and fine-tuning](03-practice/01-models/da-mo-xing-xun-lian-yu-wei-diao-ji-shu.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%BE%AE%E8%B0%83%E6%8A%80%E6%9C%AF.md) |

## Tools

| English lesson | Other edition |
|---|---|
| [Tools: Function Calling, MCP and Skills](03-practice/03_tools/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/README.md) |
| [Agents and Tools](03-practice/03_tools/overview.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/overview.md) |
| [Function calling lab](03-practice/03_tools/01_function-calling/01_fc-practice.ipynb) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/01_fc-practice.ipynb) |
| [Function Calling](03-practice/03_tools/01_function-calling/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/01_function-calling/README.md) |
| [Model Context Protocol: Theory and Engineering](03-practice/03_tools/02_mcp/01_mcp-theory.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/01_mcp-theory.md) |
| [MCP lab](03-practice/03_tools/02_mcp/02_mcp-practice.ipynb) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/02_mcp-practice.ipynb) |
| [Model Context Protocol](03-practice/03_tools/02_mcp/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/README.md) |
| [w-MCP Demo and w-Time MCP](03-practice/03_tools/02_mcp/cases/00_mcp-server-demo/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/00_mcp-server-demo/README.md) |
| [w-MCP Demo and w-Time MCP showcase](03-practice/03_tools/02_mcp/cases/00_mcp-server-demo/SHOWCASE.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/00_mcp-server-demo/SHOWCASE.md) |
| [w-OpenWeather MCP](03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/01_weather-mcp-server/README.md) |
| [w-OpenWeather MCP: bilingual weather queries](03-practice/03_tools/02_mcp/cases/01_weather-mcp-server/SHOWCASE.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/01_weather-mcp-server/SHOWCASE.md) |
| [w-File Workbench MCP](03-practice/03_tools/02_mcp/cases/02_file-mcp-server/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/README.md) |
| [Organizing Source Files with Natural Language: A w-File Workbench MCP Showcase](03-practice/03_tools/02_mcp/cases/02_file-mcp-server/SHOWCASE.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/SHOWCASE.md) |
| [w-File Workbench MCP validation](03-practice/03_tools/02_mcp/cases/02_file-mcp-server/TESTING.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/02_file-mcp-server/TESTING.md) |
| [MCP Optimization Record](03-practice/03_tools/02_mcp/cases/OPTIMIZATION.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/02_mcp/cases/OPTIMIZATION.md) |
| [Agent Skills](03-practice/03_tools/03_skills/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/README.md) |
| [Weather through a Skill: comparison with MCP](03-practice/03_tools/03_skills/cases/01_weather_skill/README.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/cases/01_weather_skill/README.md) |
| [Agent Skills: Concepts, Design and Execution](03-practice/03_tools/03_skills/skills-theory.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/skills-theory.md) |
| [Compare a skill with MCP](03-practice/03_tools/03_skills/01-skill-practice.ipynb) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/03_%E5%B7%A5%E5%85%B7%E7%AF%87/03_skills/01-skill-practice.ipynb) |

## Memory and context

| English lesson | Other edition |
|---|---|
| [Memory and retrieval](03-practice/04-memory/00-ji-yi-yu-jian-suo.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/00_%E8%AE%B0%E5%BF%86%E4%B8%8E%E6%A3%80%E7%B4%A2.md) |
| [How agent memory works](03-practice/04-memory/01-dang-dai-agent-ji-yi-guan-li-xi-tong-ru-men-jie-shao.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/01_%E5%BD%93%E4%BB%A3Agent%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%85%A5%E9%97%A8%E4%BB%8B%E7%BB%8D.md) |
| [Try Mem0](03-practice/04-memory/02-mem0-xiang-mu-kuai-su-ru-men-shi-zhan.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/02_Mem0%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) |
| [Try Letta](03-practice/04-memory/03-letta-xiang-mu-kuai-su-ru-men-shi-zhan.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/03_Letta%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) |
| [Try GBrain](03-practice/04-memory/04-gbrain-xiang-mu-kuai-su-ru-men-shi-zhan.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/04_GBrain%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md) |
| [Choose what the model sees](03-practice/05-context-engineering/01-shang-xia-wen-gong-cheng.md) | [Chinese](../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/01_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B.md) |

## Projects

| English lesson | Other edition |
|---|---|
| [Plan a low-code agent](04-capstone/00-design-patterns/01-ji-yu-di-dai-ma-ping-tai-de-zhi-neng-ti-da-jian.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) |
| [Build an agent with a framework](04-capstone/00-design-patterns/02-ji-yu-kai-fa-kuang-jia-de-de-zhi-neng-ti-da-jian.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/02_%E5%9F%BA%E4%BA%8E%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E7%9A%84%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) |
| [Build an agent in Dify](04-capstone/04-dify/01-ji-yu-di-dai-ma-ping-tai-de-zhi-neng-ti-da-jian.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md) |
| [Your first Dify workflow](04-capstone/04-dify/02-dify-gou-jian-zhi-neng-ti-yi-ye-zhi-su-tong.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/02_Dify%E6%9E%84%E5%BB%BA%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8%E9%80%9F%E9%80%9A.md) |
| [Chart data for the Dify exercise](04-capstone/04-dify/monthly-sales.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/yml/echart%E6%95%B0%E6%8D%AE%E5%8F%AF%E8%A7%86%E5%8C%96%E5%8A%A9%E6%89%8Bdemo%E6%95%B0%E6%8D%AE.md) |
| [Set up and test OpenClaw](04-capstone/05-openclaw/openclaw-xiao-long-xia-an-zhuang-tiao-shi-yi-ye-zhi.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/05_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Openclaw/OpenClaw%EF%BC%88%E5%B0%8F%E9%BE%99%E8%99%BE%EF%BC%89%E5%AE%89%E8%A3%85%E8%B0%83%E8%AF%95%E4%B8%80%E9%A1%B5%E7%BA%B8.md) |
| [Build an agent with LangChain](04-capstone/06-langchain/01-agent-practice-langchain.ipynb) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/06_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Langchain/01_Agent%E5%AE%9E%E8%B7%B5-LangChain1.0.ipynb) |
| [Plan a trip with an agent](04-capstone/07-case-studies/01-zhi-neng-lv-xing-zhu-shou.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/01_%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md) |
| [Run the HelloAgents trip planner](04-capstone/07-case-studies/helloagents-trip-planner/README.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/helloagents-trip-planner/README.md) |
| [Practice tasks for Codex](04-capstone/08-codex/Case.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Case.md) |
| [Set up Codex](04-capstone/08-codex/codex-shi-jian.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E5%AE%9E%E8%B7%B5.md) |
| [How a coding agent works](04-capstone/08-codex/codex-li-lun.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E7%90%86%E8%AE%BA.md) |
| [Choose permissions for Codex](04-capstone/08-codex/codex-zhong-yao-pei-zhi-shuo-ming.md) | [Chinese](../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E9%87%8D%E8%A6%81%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.md) |

## Further practice

| English lesson | Other edition |
|---|---|
| [Build a small agent framework](05-extensions/01-gou-jian-ni-de-agent-kuang-jia.md) | [Chinese](../05_%E6%8B%93%E5%B1%95%E7%AF%87/01_%E6%9E%84%E5%BB%BA%E4%BD%A0%E7%9A%84Agent%E6%A1%86%E6%9E%B6.md) |
| [Evaluate an agent](05-extensions/02-zhi-neng-ti-xing-neng-ping-gu.md) | [Chinese](../05_%E6%8B%93%E5%B1%95%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md) |
| [Compare agent products](05-extensions/03-zhi-neng-ti-chan-pin-ti-yan.md) | [Chinese](../05_%E6%8B%93%E5%B1%95%E7%AF%87/03_%E6%99%BA%E8%83%BD%E4%BD%93%E4%BA%A7%E5%93%81%E4%BD%93%E9%AA%8C.md) |
