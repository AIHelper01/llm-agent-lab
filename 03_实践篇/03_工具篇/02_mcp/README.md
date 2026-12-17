# Model Context Protocol

[English](../../../english/03-practice/03_tools/02_mcp/README.md) | 简体中文

[中文教程](01_mcp-theory.md) | [英文教程](../../../english/03-practice/03_tools/02_mcp/01_mcp-theory.md)

环境、示例和测试见[专题入口](../README.md)。

[中文实战](02_mcp-practice.ipynb) | [英文实战](../../../english/03-practice/03_tools/02_mcp/02_mcp-practice.ipynb)

## 先做哪一步？

1. 在 [实战 Notebook](02_mcp-practice.ipynb) 里运行 `list_tools()`，查看每个服务的工具名和必填参数。
2. 先故意少传参数，再修正。比较工具错误和正常返回。
3. 直接换算时区，再让 DeepSeek 从两个工具中选择。用程序核对两个时间。
4. 对比 [Skill 实验](../03_skills/01-skill-practice.ipynb) 中的脚本与 MCP 调用。

本次发现 28 个工具，包含基础示例 2 个、时间 2 个、天气 6 个和文件 18 个。实验只调用其中一部分。
