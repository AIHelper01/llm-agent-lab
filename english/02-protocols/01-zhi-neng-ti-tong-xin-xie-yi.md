<!-- derived-from: 02_%E5%8D%8F%E8%AE%AE%E7%AF%87/01_%E6%99%BA%E8%83%BD%E4%BD%93%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE.md -->

# How agents communicate

[English course](../README.md) · [Chinese lesson](../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/01_%E6%99%BA%E8%83%BD%E4%BD%93%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE.md)

MCP connects a client to tools and data. A2A lets one agent hand a task to another. ANP explores how agents can find and communicate with each other across networks.

**Discuss**  Is checking a timetable the same task as asking another agent to plan a trip?

---

In the previous section, we have built functional single-body intelligence that has the ability to reason, to use tools and to remember. However, when we try to build more complex AI systems, we naturally have questions:<strong>How can intelligence interact efficiently with the outside world? How can multiple intelligence work together?</strong>

This chapter will introduce three types of communication protocols for the HelloAgents framework:<strong>MCP(Model Context Protocol)</strong>This is a standardized communication for intelligence and tools.<strong>A2A(Agent-to-Agent Protocol)</strong>It's for point-to-point collaboration between agents.<strong>ANP(Agent Network Protocol)</strong>These three agreements together form the infrastructure for intelligent communication.

Through this chapter you will acquire the design concepts and practical skills of smart communication protocols, understand the differences in the design of three mainstream protocols and learn how to choose the right protocols to solve practical problems.

## Why do agents need protocols?

### Why do you need a communication protocol?

Looking back at the rect agent that we built in Chapter 7, it already has a strong reasoning and tools to access. Let's look at a typical use scenario:

```python
from hello_agents import ReActAgent, HelloAgentsLLM
from hello_agents.tools import CalculatorTool, SearchTool

llm = HelloAgentsLLM()
agent = ReActAgent(name="AI Assistant.", llm=llm)
agent.add_tool(CalculatorTool())
agent.add_tool(SearchTool())

# Smart people can do their job independently.
response = agent.run("Search for the latest AI news and calculate the total market value of the company concerned")
```

This agent works well, but it faces three fundamental limitations.<strong>The difficulty of integrating tools.</strong>· Whenever new external services (e.g. GitHub API, database, documentation systems) are required, we must prepare a special Tool category. This is not only a heavy workload, but also a lack of compatibility between tools developed by different developers.<strong>Barriers to capacity expansion</strong>: The ability of an agent is restricted to predefined tool sets, and new services cannot be detected and used dynamically.<strong>Missing collaboration</strong>: When tasks are complex enough to require the collaboration of a number of professional agents (e.g., researchers + writers + editors), we can coordinate their work only manually.

Let's understand these limits by a more specific example. Assuming you're building an intelligent research assistant, it needs:

```python
# Traditional approach: manual integration of each service
class GitHubTool(BaseTool):
    """Need a handwritten GitHub API adapter"""
    def run(self, repo_url):
        # Lots of API calls...
        pass

class DatabaseTool(BaseTool):
    """Handwritten database adapter required"""
    def run(self, query):
        # Database Connection and Query Code...
        pass

class WeatherTool(BaseTool):
    """Need a handwritten weather API adapter"""
    def run(self, location):
        # Weather API call code...
        pass

# Every new service needs to repeat the process.
agent.add_tool(GitHubTool())
agent.add_tool(DatabaseTool())
agent.add_tool(WeatherTool())
```

There are obvious problems with this approach: repetition of codes (each tool is to handle HTTP requests, error processing, authentication, etc.), difficulty of maintaining them (API changes require modification of all relevant tools), inability to reuse (other developers ' tools cannot be used directly) and poor expansion (the addition of new services requires extensive coding).

<strong>Core values of communication agreements</strong>It provides a standardized set of interfaces that enable intelligent people to access external services in a uniform manner, without having to develop a specialized adapter for each service. This is like the Internet TCP/IP protocol, which allows different devices to communicate with each other without having to develop a specific communication code for each device.

With a communication protocol, the code above could be simplified to:

```python
from hello_agents.tools import MCPTool

# Connect to the MCP server, get all tools automatically
mcp_tool = MCPTool()  # Internal servers provide basic tools

# Or connect to a professional MCP server.
github_mcp = MCPTool(server_command=["npx", "-y", "@modelcontextprotocol/server-github"])
database_mcp = MCPTool(server_command=["python", "database_mcp_server.py"])

# Intelligence automatically acquires all capabilities without handwritten adapters
agent.add_tool(mcp_tool)
agent.add_tool(github_mcp)
agent.add_tool(database_mcp)
```

The changes brought about by the communication agreement are fundamental:<strong>Standardized interface</strong>It is not only about access, but also about access to different services.<strong>Interoperability</strong>In the end, the tools of the different developers can be seamlessly integrated.<strong>Dynamic Discovery</strong>Allows intelligent people to find new services and capabilities while running.<strong>Extensionability</strong>Enables the system to easily add new functional modules.

### Comparison of three protocol design concepts

agent communication protocols are not a single solution, but a set of standards designed for different communication scenarios. This chapter is based on three types of agreements currently in the mainstream of industry, namely MCP, A2A and ANP. The following is a general comparison.

<strong>(1) MCP: Bridges between agents and tools</strong>

MCP by the Anthropic team<sup>[1]</sup>The core design concept is:<strong>Standardized modes of communication between agents and external tools/resources</strong>Imagine that your agent needs access to a variety of services, such as file systems, databases, GitHub, and Slack. The tradition is to develop a special adaptor for each service, which is not only heavy, but difficult to maintain. By defining a uniform protocol, the MCP allows all services to be accessed in the same way.

MCP design philosophy is:"Context Sharing". It is not just a RPC (teleprocess call) protocol, but more importantly, it allows for the sharing of rich context information between agents and tools. As figure 10.1 shows, when agents access a code repository, the MCP server provides not only file content, but also code structure, dependencies, historical submissions, etc., to enable agents to make more intelligent decisions.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-1.png" alt="" width="85%"/>
  <p>Figure 10.1 MCP Design Thoughts</p>
</div>

<strong>(2) A2A: Dialogue between agents</strong>

A2A (Agent-to-Agent Protocol) protocol proposed by the Google team<sup>2</sup>The core design concept is:<strong>Make point-to-point communication between agents</strong>. Unlike MCP, which focuses on the communication of agents and tools, A2A focuses on how agents interact. This design enables agents to engage in dialogue, consultation and collaboration as human teams do.

A2A's design philosophy is:"Reciprocal communications"As shown in figure 10.2, each agent is a service provider and a service consumer in the A2A network. agents can initiate requests and respond to requests from other agents. This peer-to-peer design avoids the bottlenecks of centralised co-ordinaters and makes agent networks more flexible and scalable.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-2.png" alt="" width="85%"/>
  <p>Figure 10.2 A2A Design ideas</p>
</div>

<strong>(3) ANP: Infrastructure of Smart Networks</strong>

ANP (Agent Network Protocol) is a conceptual protocol framework<sup>3</sup>Currently maintained by open-source communities, but not yet mature, the core design concept is:<strong>Infrastructure for building large-scale agent networks</strong>. If MCP solves"How to access tools"A2A, the solution is..."How to talk to other agents"So, what's AMP gonna do?"How to find and connect agents in large networks".

ANP Design philosophy is:"To centralize the discovery.". How can a network of hundreds of agents be able to find the services they need? As shown in figure 10.3, ANP provides a service registration, discovery and router mechanism that allows intelligence to dynamically discover other services in the network without pre-configuring all connections.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-3.png" alt="" width="85%"/>
  <p>Figure 10.3 ANP Design Thoughts</p>
</div>

Finally, in table 10.1, let us understand the differences between these three agreements more clearly by means of a comparative table:

<div align="center">
  <p>Table 10.1 Comparison of the three agreements</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-1.png" alt="" width="85%"/>
</div>

<strong>(4) How is the appropriate agreement selected?</strong>

The current agreement is still in the early stages of development, and the MCP ' s ecology is relatively mature, although the timeliness of the various tools depends on the maintainer, preferring to select the MCP tool endorsed by large companies.

The key to the selection agreement is to understand your needs:

- If your intelligence needs access to external services (files, databases, API), choose<strong>MCP</strong>
- If you need multiple intelligents to work together, choose.<strong>A2A</strong>
- If you're going to build a large intelligent ecosystem, consider it.<strong>ANP</strong>


## Use MCP to call tools

Now, let us learn more about MCP and how to get intelligent people to access external tools and resources.

### MCP Introduction to Protocol Concepts

<strong>(1) MCP: Intelligence"USB-C"</strong>

Imagine that your intelligence may need to do a lot of things at the same time, like:
- Reading documents from local filesystems
- Query PostgreSQL Database
- Search for the code on GitHub
- Send Slack Message
- Visit Google Drive

In the traditional way, you need to develop adapter codes for each service, dealing with different APIs, authentication methods, error processing, etc. This is not only a huge workload, but it is difficult to maintain. More importantly, different LLM platforms have a huge difference in the number of numbers of code rewritten when switching models.

MCP's emergence changed all of this. It's like USB-C unites all kinds of devices.<strong>MCP Harmonized the interaction of intelligence with external tools</strong>And whether you use Claude, GPT or any other model, as long as they support the MCP protocol, you can have seamless access to the same tools and resources.

<strong>(2) MCP Structure</strong>

The MCP protocol is designed on the three-layer architecture of Host, Clint, Servers, so that we can understand how these components work together through the scenes of Figure 10.5.

Assume you are using Claude Desktop asking:"What documents do I have on my desktop?"

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-5.png" alt="" width="85%"/>
  <p>Figure 10.5 MCP Case Presentation</p>
</div>

<strong>Three-tier structure:</strong>

1. <strong>Host (host)</strong>: Claude Desktop, as Host, receives questions from users and interacts with Claude Model. Host is the user 's direct interactive interface, which manages the entire dialogue process.

2. <strong>Client (customer-level)</strong>: When the Claude model determines that access to the file system is required, the embedded MCP Client in Host is activated. Clarent is responsible for connecting to the appropriate MCP Server, sending requests and receiving responses.

3. <strong>Server (server level)</strong>The file system MCP Server is called to perform the actual file scanning operation, access the desktop directory and return the list of documents found.

<strong>Full interactive process:</strong>User question Claude Desktop (Host)  ⁇  Claude Model Analysis  ⁇  File information  ⁇  MCP Clinic Connect  ⁇  File System MCP Server  ⁇  Execute Operation  ⁇  Return result  ⁇  Claude Generate Answers Show on Claude Desktop

The advantage of this architecture is...<strong>Focus on separation.</strong>: Host focuses on user experience, Clean focuses on protocol communication, and Server focuses on specific functionality. Developers simply focus on developing corresponding MCP Servers, without caring for the details of host and client realization.

<strong>(3) MCP core competencies</strong>

As shown in table 10.2, the MCP protocol provides three core competencies that constitute a complete framework for tool access:

<div align="center">
  <p>Table 10.2 MCP Core competencies</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-2.png" alt="" width="85%"/>
</div>

The difference between these three capabilities is:<strong>Tools, it's on the initiative.</strong>(executing operations),<strong>Resources is passive.</strong>(Providing data),<strong>Prompts are guidanceal.</strong>(Provision of templates).

<strong>(4) MCP workflow</strong>

Let us understand the full MCP workflow by a specific example, as shown in figure 10.6:

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-6.png" alt="" width="85%"/>
  <p>Figure 10.6 MCP Case Presentation</p>
</div>

A key issue is:<strong>How does Claude (or other LLM) determine which tools to use?</strong>

When users ask questions, the complete tool selection process is as follows:

1. <strong>Tool discovery phase</strong>: MCP Clent, call first when connected to Server`list_tools()`Obtain description information for all available tools (including name of tool, functional description, definition of parameters)

2. <strong>Context Build</strong>:Clint converts the list of tools to a format that LLM understands and adds it to the system hint. For example:
   ```
   You can use the following tools:
   - read_file(path: str): Read the file contents of the specified path
   - search_code(query: str, language: str): Search in the code library
   ```

3. <strong>Model reasoning</strong>: LLM analyses user problems and tools available to determine which tool needs to be called and which. This decision is based on the description of the tool and the context of the current dialogue

4. <strong>Tool execution</strong>: If LLM decides to use the tool, Clint executes the selected tool through MCP Server to obtain the result

5. <strong>Results integration</strong>: the tool execution results are returned to LLM, LLM produces the final answer in combination with the results

What's the process?<strong>Full automation</strong>LLM will decide whether and how to use the tool, depending on the quality of the tool. It is therefore essential to have a clear and accurate description of the tool.

<strong>(5) Difference between MCP and Function Calling</strong>

Many developers would ask:<strong>I'm already using Function Calling. Why do I need MCP?</strong> Let us understand their differences through table 10.3.

<div align="center">
  <p>Table 10.3 Comparison Calling against MCP</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-3.png" alt="" width="85%"/>
</div>

Here we compare the two achievements of the same mission in detail, for example, with the need for agents to access GitHub's warehouse and local file systems.

<strong>Method 1: Use Function Calling</strong>

```python
# Step 1: Define a function for each LLM provider
# OpenAI format
openai_tools = [
    {
        "type": "function",
        "function": {
            "name": "search_github",
            "description": "Search GitHub repository",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search keywords"}
                },
                "required": ["query"]
            }
        }
    }
]

# Claude Format
claude_tools = [
    {
        "name": "search_github",
        "description": "Search GitHub repository",
        "input_schema": {  # Note: Not parameters
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search keywords"}
            },
            "required": ["query"]
        }
    }
]

# Step 2: Self-improvement Tool Functions
def search_github(query):
    import requests
    response = requests.get(
        "https://api.github.com/search/repositories",
        params={"q": query}
    )
    return response.json()

# Step 3: Addressing the response formats of different models
# OpenAI's Response
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    result = search_github(**json.loads(tool_call.function.arguments))

# Claude's response.
if response.content[0].type == "tool_use":
    tool_use = response.content[0]
    result = search_github(**tool_use.input)
```

<strong>Mode 2: Use MCP</strong>

```python
from hello_agents.protocols import MCPClient

# Step 1: Connect to community-provided MCP servers (no need to be achieved by itself)
github_client = MCPClient([
    "npx", "-y", "@modelcontextprotocol/server-github"
])

fs_client = MCPClient([
    "npx", "-y", "@modelcontextprotocol/server-filesystem", "."
])

# Step 2: Unified mode of call (not related to the model)
async with github_client:
    # Autodiscover Tool
    tools = await github_client.list_tools()

    # Call Tool (Standard Interface)
    result = await github_client.call_tool(
        "search_repositories",
        {"query": "AI agents"}
    )

# Step 3: Any model that supports the MCP can be used
# OpenAI, Claude, Llama, etc. use the same MCP client
```

First of all, it needs to be clear that the Function Calling is not a competitive relationship with MCP, but rather a mutually reinforcing one. Functing Calling is a core capability of the large language models, which embodies the inner intelligence of the Model, enables the Model to understand when a function needs to be called and to generate precise call parameters. In contrast, the MCP plays the role of an infrastructure protocol, and it solves the problem of how tools and models are connected at the engineering level, describing and calling tools in a standardized way.

One simple analogy can be taken: Function Calling is the equivalent of how you learn how to call, how to dial, how to communicate with each other, and when to hang up. And MCP is the universal "telephone communication standard" that ensures that any one phone can be reached.

And when we learn about the complementarities between them, we'll look at how to use the MCP protocol in HelloAgents.


### MCP transfer details

An important feature of the MCP protocol is that<strong>Transfer level irrelevant.</strong>This means that the MCP protocol itself is not dependent on a particular mode of transmission and can operate on different communication channels. HelloAgents, based on FastMCP 2.0, provides complete mode support to enable you to choose the most appropriate mode of transmission based on the actual scene.

<strong>(1) Overview of the mode of transmission</strong>

HelloAgents`MCPClient`Five modes of transmission are supported, each with a different use scenario, as shown in table 10.4:

<div align="center">
  <p>Table 10.4 MCP Transfer Comparison</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-4.png" alt="" width="85%"/>
</div>

<strong>(2) Examples of transmission methods</strong>

```python
from hello_agents.tools import MCPTool

# 1. Memory Transport - Memory Transfer (for testing)
# Do not specify any parameters, use an built-in presentation server
mcp_tool = MCPTool()

# 2. Stdio Transport - Standard Input Output Transfer (locally developed)
# Use command list to start local server
mcp_tool = MCPTool(server_command=["python", "examples/mcp_example_server.py"])

# 3. Stdio Transport with Args - Command Transfer with Parameters
# You can pass extra parameters
mcp_tool = MCPTool(server_command=["python", "examples/mcp_example_server.py", "--debug"])

# 4. Stdio Transport - Community Server (npx method)
# Start community MCP server using npx
mcp_tool = MCPTool(server_command=["npx", "-y", "@modelcontextprotocol/server-filesystem", "."])

# 5. HTTP/SSE/StreamableHTTP Transport
# Note: MCPTool is used mainly for St.dio and Memoory transmissions
# For remote transmissions such as HTTP/SSE, it is recommended to use MCPClit directly
```

<strong>(3) Memory Transport - Memory Transfer</strong>

Application scenario: module testing, fast prototype development

```python
from hello_agents.tools import MCPTool

# Use built-in presentation server (Memory transfer)
mcp_tool = MCPTool()

# List available tools
result = mcp_tool.run({"action": "list_tools"})
print(result)

# Call Tool
result = mcp_tool.run({
    "action": "call_tool",
    "tool_name": "add",
    "arguments": {"a": 10, "b": 20}
})
print(result)
```

<strong>(4) Stdio Transport - Standard Input Output Transfer</strong>

Applicable scene: Local development, debugging, Python script server

```python
from hello_agents.tools import MCPTool

# Mode 1: Use custom Python servers
mcp_tool = MCPTool(server_command=["python", "my_mcp_server.py"])

# Mode 2: Use of community servers (file system)
mcp_tool = MCPTool(server_command=["npx", "-y", "@modelcontextprotocol/server-filesystem", "."])

# List Tools
result = mcp_tool.run({"action": "list_tools"})
print(result)

# Call Tool
result = mcp_tool.run({
    "action": "call_tool",
    "tool_name": "read_file",
    "arguments": {"path": "README.md"}
})
print(result)
```

<strong>(5) HTTP Transport - HTTP Transfer</strong>

Application of scenarios: production environment, remote services, micro-service architecture

```python
# Note: MCPTool is used mainly for St.dio and Memoory transmissions
# For remote transmissions such as HTTP/SSE, it is recommended to use bottom-up MCPClit

import asyncio
from hello_agents.protocols import MCPClient

async def test_http_transport():
    # Connect to a remote HTTP MCP server
    client = MCPClient("http://api.example.com/mcp")

    async with client:
        # Fetching server information
        tools = await client.list_tools()
        print(f"Remote server tools: {len(tools)} One.")

        # Call remote tool
        result = await client.call_tool("process_data", {
            "data": "Hello, World!",
            "operation": "uppercase"
        })
        print(f"Remote processing results: {result}")

# Note: Actual HTTP MCP server required
# asyncio.run(test_http_transport())
```

<strong>(6) SSE Transport - Server-Sent Events Transfer</strong>

Applicable scenario: real-time communications, fluid processing, long connections

```python
# Note: MCPTool is used mainly for St.dio and Memoory transmissions
# For SSE transfers, it is recommended to use bottom-up MCPClist

import asyncio
from hello_agents.protocols import MCPClient

async def test_sse_transport():
    # Connect to SSE MCP server
    client = MCPClient(
        "http://localhost:8080/sse",
        transport_type="sse"
    )

    async with client:
        # SSE especially suitable for fluent treatment
        result = await client.call_tool("stream_process", {
            "input": "Significant data-processing requests",
            "stream": True
        })
        print(f"Fluid processing results: {result}")

# Note: MCP server needs to support SSE
# asyncio.run(test_sse_transport())
```

<strong>(7) Streamable HTTP Transport - Fluid HTTP Transfer</strong>

Apply scene: HTTP scenario that requires two-way communication

```python
# Note: MCPTool is used mainly for St.dio and Memoory transmissions
# For Streamable HTTP transfers, use bottom-up MCPClist is recommended

import asyncio
from hello_agents.protocols import MCPClient

async def test_streamable_http_transport():
    # Connect to StreamableHTTP MCP Server
    client = MCPClient(
        "http://localhost:8080/mcp",
        transport_type="streamable_http"
    )

    async with client:
        # Support for two-way communication
        tools = await client.list_tools()
        print(f"Streamable HTTP server tool: {len(tools)} One.")

# Note: Support is needed for the Streamable HTTP MCP server
# asyncio.run(test_streamable_http_transport())
```

### MCP Community Ecology

One of the great advantages of the MCP protocol is that<strong>Rich community ecology</strong>Anthropic and community developers have created a large number of available MCP servers covering a variety of scenarios such as file systems, databases, API services, etc. This means you do not need to create tool adapters from scratch to use these validated servers directly.

Here are three sources of resources for the MCP community:

1. <strong>Awesome MCP Servers</strong> (https://github.com/punkpeye/awesome-mcp-servers)
   - List of selected MCP servers maintained by the community
   - Include various third-party servers
   - Categorized by function, easy to locate

2. <strong>MCP Servers Website</strong> (https://mcpservers.org/)
   - Official MCP server directory site
   - Provide search and filter functions
   - Include user instructions and examples

3. <strong>Official MCP Servers</strong> (https://github.com/modelcontextprotocol/servers)
   - Anthropic officially maintained server
   - Best quality, best document
   - Include common service realization

Tables 10.5 and 10.6 Give the usual official MCP servers and community-hot MCP servers:

<div align="center">
  <p>Table 10.5 Common official MCP servers</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-5.png" alt="" width="85%"/>
</div>

<div align="center">
  <p>Table 10.6 Community-based Hotcom Servers</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-6.png" alt="" width="85%"/>
</div>

The following are some of the most interesting examples of this:

1. <strong>Automation Web Test (Playwright)</strong>

   ```python
   # Agent can automatically:
   # - Open the browser to access the website.
   # - Fill out the forms and submit them.
   # - The results of the screenshot validation.
   # - Generate test reports
   playwright_tool = MCPTool(
       name="playwright",
       server_command=["npx", "-y", "@playwright/mcp"]
   )
   ```

2. <strong>Smart Note Assistant (Obsidian + Personal)</strong>
   ```python
   # Agent can:
   # - Search for state-of-the-art technical information (Perplexity)
   # - Make it into structured notes.
   # - Save to Obsidian knowledge base
   # - Automatically create a link between notes
   ```

3. <strong>Automation of project management (Jira + GitHub)</strong>
   ```python
   # Agent can:
   # - Create a Jira mission from GitHub Issue
   # -Sync code submitted to Jira.
   # - Automatically update Sprint progress
   # - Generate project reports
   ```

5. <strong>Content creation workflow (YouTube + Notion + Spotify)</strong>

   ```python
   # Agent can:
   # - Get YouTube video subtitles.
   # - Generate a summary
   # - Save to Notion Database
   # - Play background music
   ```

Through this section, we hope you will explore more MCP implementation cases, and welcome contributions to Hallogents! Next, let us learn from the A2A protocol.

## Use A2A to delegate a task

A2A (Agent-to-Agent) is an agreement that supports direct communication and collaboration between agents.

### The protocol design motive.

The MCP protocol addresses the interaction of intelligence and tools, while the A2A protocol addresses the collaboration between intelligence. In a mission that requires collaboration between multiple agents (e.g. researchers, writers, editors), they need communication, commissioning, consultation and synchronization.

There are three main problems with the traditional central coordinator (star pouncer) programme:

- <strong>Single point failure</strong>: The whole system is paralysed as a result of the failure of the co-ordinater.
- <strong>Performance bottlenecks</strong>: All communications pass through the central nodes, limiting the simultaneous distribution.
- <strong>Extension difficulties</strong>: Adding or modifying agents requires a change in the central logic.

The A2A protocol, which uses a point-to-point (P2P) structure (net-to-net extension) to allow direct communication by agents, fundamentally solves the problem. The core of the agreement is that<strong>Task (Task)</strong>and<strong>Work(Artifact)</strong>These two abstract concepts are the largest differences between MCP and MCP, as shown in table 10.7.

<div align="center">
  <p>Table 10.7 A2A Core concepts</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-7.png" alt="" width="85%"/>
</div>

To achieve the management of the collaborative process, A2A defines a standardized life cycle for mandates, including the state of creation, consultation, representation, implementation, completion, failure, etc., as shown in figure 10.7.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-7.png" alt="" width="85%"/>
  <p>Figure 10.7 A2A Mandate cycle</p>
</div>


This mechanism allows agents to conduct mission consultations, track progress and process anomalies.

The A2A request life cycle is a sequence detailing the four main steps to be followed in the request: agent discovery, authentication, sending of messages API and sending of information flows API. Figure 10.8 below draws on the flowchart of the official network, which is used to demonstrate the operating process and to illustrate the interaction between the client, the A2A server and the identification server.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-8.png" alt="" width="85%"/>
  <p>Figure 10.8 A2A Life cycle of requests</p>
</div>



## ANP Protocol

After the MCP protocol resolved the tool call and the A2A settlement point-to-point intelligence collaboration, the APP agreement focused on the management of the agent in a large, open network environment.

In sections 10.2 and 10.3, we learn MCP (tool access) and A2A (agent collaboration). Now, let's learn the AMP (Agent Network Protocol) protocol, which focuses on construction.<strong>Large, open network of agents</strong>.

### Objectives of the agreement

When there are a large number of different agents in a network (e.g., natural language processing, image recognition, data analysis, etc.), the system faces a number of challenges:

- <strong>Service Discovery</strong>: How can you quickly find the agent that can handle a new mission when it arrives?
- <strong>Smart route</strong>: How can one of the most appropriate (e.g., based on load, cost, etc.) be selected and assigned to a multiple agent if it can handle the same task?
- <strong>Dynamic Extensions</strong>_: How can newly added intelligence be discovered and called by other members?

The design objective of ANP is to provide a standardized mechanism to address the above-mentioned problems of service discovery, route selection and network expansion.

To achieve its design objectives, ANP defines the following core concepts, as shown in table 10.8:

<div align="center">
  <p>Table 10.8 ANP Core Concepts</p>
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-table-8.png" alt="" width="85%"/>
</div>

We're borrowing the same official.[Introduction](https://github.com/agent-network-protocol/AgentNetworkProtocol/blob/main/docs/chinese/ANP%E5%85%A5%E9%97%A8%E6%8C%87%E5%8D%97.md)To present the AMP architecture design, as shown in figure 10.9.

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/10-9.png" alt="" width="85%"/>
  <p>Figure 10.9 ANP Overall Processes</p>
</div>


In this flow chart, the following steps are included:

<strong>1. Identification and matching of services:</strong>First, smart A uses an open discovery service, which searchs on the basis of semantics or functional descriptions, to locate a smart B that meets the needs of its mission. This finding service is based on pre-crawling of a standard end point for the external exposure of the various intelligents (see figure II).`.well-known/agent-descriptions`) to create an index that allows for a dynamic matching of the demand side of the service with the provider.

<strong>2. DID-based authentication:</strong>At the beginning of the interaction, SmartA uses its private key to sign a request that contains its own DID. SmartB receives the corresponding public key by deciphering the DID and thereby authenticating the authenticity of the signature and the integrity of the request, thereby creating a credible communication between the parties.

<strong>3. Standardized service delivery:</strong>Once authentication has been completed, smart B responds to requests for data exchange or service calls (e.g. bookings, queries, etc.) based on predefined standard interfaces and data formats. Standardized interactive processes are the basis for cross-platform, inter-system interoperability.

In sum, the core of the mechanism is to use DID to build a decentrized foundation of trust and to achieve the dynamic discovery of services through standardized descriptive protocols. This approach enables intelligents to form collaborative networks on the Internet safely and efficiently without central coordination.



## Summary of this chapter

This chapter presents the three core agreements of intelligent communication in a systematic manner: MCP, A2A and ANP, and explores their design concepts, application scenarios and practical approaches.

<strong>Protocol location:</strong>

- <strong>MCP (Model Context Protocol)</strong>: Provide a unified tool access interface as a bridge between the agents and the tools that can be used to enhance the capabilities of individual agents.
- <strong>A2A (Agent-to-Agent Protocol)</strong>As a system of dialogue between agents, support direct communication and mission consultation, and apply to close collaboration with small teams.
- <strong>ANP (Agent Network Protocol)</strong>: Internet, as an agent, provides a mechanism for balancing discovery, route and load, which is appropriate for the construction of large, open networks of agents.


Upon completion of this chapter, it is recommended that you:

1. <strong>Let's do it.</strong>:
   - Build your own MCP server
   - Create multiAgent collaboration system using protocol
   - MCP, A2A and ANP application policy
2. <strong>In-depth learning</strong>:
   - Read MCP official documents:https://modelcontextprotocol.io
   - Read the A2A official document:https://a2a-protocol.org/latest/
   - Read ANP official documents:https://agent-network-protocol.com/guide/
3. <strong>Participation in the community</strong>:
   - Contribution of new MCP services to communities
   - Share cases of individually developed intelligence realizations
   - Participate in discussions on technical standards for relevant agreements, or ask questions in Issue or directly help HalloAGants support new example cases

<strong>Congratulations on completing chapter 10!</strong>

You now have the core knowledge of agent communication protocols. Go on!



## References

[1] Anthropic. (2024). *Model Context Protocol*. Retrieved October 7, 2025, from https://modelcontextprotocol.io/

[2] The A2A Project. (2025). *A2A Protocol: An open protocol for agent-to-agent communication*. Retrieved October 7, 2025, from https://a2a-protocol.org/

[3] Chang, G., Lin, E., Yuan, C., Cai, R., Chen, B., Xie, X., & Zhang, Y. (2025). *Agent Network Protocol technical white paper*. arXiv. https://doi.org/10.48550/arXiv.2508.00007
