<!-- derived-from: 05_%E6%8B%93%E5%B1%95%E7%AF%87/01_%E6%9E%84%E5%BB%BA%E4%BD%A0%E7%9A%84Agent%E6%A1%86%E6%9E%B6.md -->

# Build a small agent framework

[English course](../README.md) · [Chinese lesson](../../05_%E6%8B%93%E5%B1%95%E7%AF%87/01_%E6%9E%84%E5%BB%BA%E4%BD%A0%E7%9A%84Agent%E6%A1%86%E6%9E%B6.md)

Start with a model call. Add a tool registry, a place to store results and a rule for stopping. Test a missing tool before adding more features.

**Discuss**  How does the program avoid repeating the same failed call?

---

In the previous section, we have explained the basics of intelligence and experienced the development benefits of the mainstream framework. Starting with this chapter, we will enter a more challenging and valuable phase:**Building an agent framework from scratch — HelloAgents**.

To ensure consistency and replicability of the learning process, HelloAgents will develop in an iterative version. Each chapter will add a new functional module to the previous chapter, and will link intellectually relevant knowledge points. Ultimately, we will use this self-built framework to efficiently implement the high-level application cases in subsequent chapters of this book.

## 7.1 Framework overall architecture design

### 7.1.1 Reasons for self-establishment of the Agent framework

Today, with the rapid development of smart technology, there are many mature Agent frameworks on the market. Then why should we build a new framework from scratch?

(1) Rapid iterativeity and limitations of the market-based framework

The area of agent is a fast-growing area, with new concepts emerging at any time, and each framework designed for agents has its own location and understanding, although the core knowledge points of agents are consistent.

- **It's too abstract to be complex.**• Many frameworks have introduced abstract layers and configurations in pursuit of interoperability. In the case of LangChain, the chain-based call mechanism, while flexible, is steep for beginners and often requires a large number of concepts to be understood in order to perform simple tasks.
- **It's the instability of a fast-oversizing generation.**Commercialization frameworks change frequently in order to take over the market. Developers are often plagued by the unserviceability of the code after the version has been upgraded, and maintenance costs are high.
- **The logic of black boxing**Many frameworks overstretch core logic, developers have difficulty understanding the internal working mechanisms of Agent, and lack the capacity to customize in depth. Problems can only be encountered by relying on documentation and community support, especially if the community is not sufficiently active, and one feedback may be too long and unenhanced to influence the efficiency of subsequent development.
- **Complexity of dependency**: A mature framework often carries a large number of relying packages, installs large packages, and there may be conflicts of reliance where use needs to be done in conjunction with other project codes.

(2) The ability to leapfrog from user to builder

Build your own Agent frame, actually from"User"Align"Builder"The process of transformation. The value of this transformation is long-term.

- **Deep understanding of Agent's work.**: By achieving each component by hand, developers can truly understand Agent's thinking process, the mechanism for using tools, and the good and bad of design models.
- **Acquiring full control**: Self-established frameworks mean that each line of codes is fully controlled and that they are tailored to specific needs and are not bound by the design concept of a third-party framework.
- **System design capacity development**: The framework construction process involves core software engineering skills such as modular design, abstract interfaces, error processing, etc., which are important for the long-term growth of developers.

(3) Need for customized demand and depth capture

In practical applications, the demand for agents varies greatly from scene to scene, often requiring secondary development based on a common framework.

- **Optimizing needs in specific areas**: The vertical areas of finance, health, education often require targeted warning templates, the integration of special tools, and customized security strategies.
- **Accurate control of performance and resources**: In the production environment, there are strict requirements for response time, memory occupancy and co-processing capacity, and common frameworks"One cut."Programmes often fail to meet the precise needs.
- **Transparency requirements for learning and teaching**In our teaching landscape, learners are looking forward to seeing clearly each step of the construction of an agent and to understanding the working mechanisms of different paradigms, which requires a high degree of observability and interpretability of the framework.

### 7.1.2 Design concepts for the HelloAgents Framework

The key to building a new Agent framework is not how many functions it will function, but whether the concept really addresses the pain of the existing framework. The HelloAgents framework is designed around a central issue: how can learners be able to work quickly and understand how Agent works?

When you first approach any mature framework, you may be attracted to its rich functionality, but soon you will find a problem: a simple task often involves understanding a dozen different concepts: Chain, Agent, Tool, Memory, Retriever. Each concept has its own abstract layer, and the learning curve becomes extremely steep. This complexity, while it brings powerful functionality, also becomes an obstacle for beginners. The HalloAgents framework attempts to strike a balance between functional integrity and learning-friendly, forming four core design concepts.

(1) Balance between lightweight and teaching friendly

A good learning framework should be fully readable. HelloAgents separates the core code from the chapter, based on the simple principle that any developer with a certain programming base should be able to fully understand its workings within a reasonable period of time. In terms of reliance management, the framework adopts a very simple strategy. It does not introduce any heavy reliance, except for OpenAI's official SDK and a few of the necessary foundations.

(2) Practical choice based on standard API

OpenAI's API has become an industry standard, and almost all mainstream LLM providers are trying to make the interface compatible. HelloAgents choose to build an abstract interface above this standard instead of re-engineering it. The decision is motivated by a number of motives. First, compatibility is guaranteed, and when you have mastered the methodology used by HoloAgents, moving to other frameworks or integrating them into existing projects, the API calls logic is perfectly consistent. Second, learning costs are reduced. You do not need to learn new conceptual models, because all operations are based on standard interfaces that you already know.

(3) Careful design of progressive learning paths

HelloAgents provides a clear learning path. We will keep the learning code for each chapter as a historical version that can be downloaded from the pip, so there is no need to worry about the cost of using the code, because each core function will be created by yourself. This design will enable you to move forward according to your needs and rhythm. Each step of upgrading is natural, and does not create a conceptual leap or understanding of the faults. It is worth mentioning that our chapter is based on the first six chapters.

(4) Unified "tools" abstract: everything is a tool

In order to fully implement the concept of lightweight and teaching-friendly, the HelloAgents have made a key simplification in their structure: all but the core Agent category is Tools. Modules such as Memory (Memory), RAG (Retrievation Enhancement Generation), RL (Enhanced Learning), MCP (Agreement) and others, which require independent learning in many other frameworks, are all unified and abstract as "tools" in the HoloAgents. The design was originally designed to eliminate unnecessary abstractions and allow learners to return to the core logic of the most intuitive "smart appliance tool" in order to truly achieve a rapid and deeper understanding of unity.

### 7.1.3 Learning objectives of this chapter

Let's look at the core of Chapter VII learning:

```
hello-agents/
├── hello_agents/
│   │
│   ├── core/                     # Core frame level
│   │   ├── agent.py              # Agent base category
│   │   ├── llm.py                # HelloAgentsLLM Unified Interface
│   │   ├── message.py            # Message System
│   │   ├── config.py             # Configuration Management
│   │   └── exceptions.py         # Anomalous system.
│   │
│   ├── agents/                   # Agent Implementation Layer
│   │   ├── simple_agent.py       # SimpleAgent
│   │   ├── react_agent.py        # ActAgent Achieved
│   │   ├── reflection_agent.py   # ReflectAgent
│   │   └── plan_solve_agent.py   # PlanAndSolveAgent
│   │
│   ├── tools/                    # Tool System Layer
│   │   ├── base.py               # Tool Base Category
│   │   ├── registry.py           # Tool registration mechanism
│   │   ├── chain.py              # Tool chain management system
│   │   ├── async_executor.py     # Step Tool Executor
│   │   └── builtin/              # Internal Tool Set
│   │       ├── calculator.py     # Calculator Tool
│   │       └── search.py         # Search Tool
└──
```

We need to build a clear blueprint for the architecture before we start working on specific codes."Layering, single duties, unified interface"Core principles, which maintain the organization of the code and facilitate its expansion by chapter.

**Quick Start: Installation of the HelloAgents Framework**

In order to enable readers to experience the full functionality of this chapter quickly, we provide a Python package that can be installed directly.

```bash
# Hello-agents frame code can be accessed at:https://github.com/jjyaoao/helloagents
# Python version required > = 3.10
pip install "hello-agents==0.1.1"
```

The study of this chapter can be carried out in two ways:

1. **Experiential learning**: Direct use`pip`Install frames, run example codes, quickly experience functions
2. **In-depth learning**: Follow the contents of this chapter and achieve each component from zero, with a deeper understanding of the design thinking and details of the framework

We recommend it."First experience, then reality."This way of learning is both practical and effective. If you want to know more about how the framework works, or if you want to be involved in its development, you can access this.[GitHub Warehouse](https://github.com/jjyaoao/helloagents).

Before we start, let's experience the use of Hello-agents to build simple agents!

```python
# Configures the large model API in .env under the same folder, which can be consulted by .env.example with the code folder, or by reusing the .env files from the previous chapters.
from hello_agents import SimpleAgent, HelloAgentsLLM
from dotenv import load_dotenv

# Loading Environment Variables
load_dotenv()

# Create LLM Example - Frame AutoSpecifyProvider
llm = HelloAgentsLLM()

# or manually specify the programr (optional)
# llm = HelloAgentsLLM(provider="modelscope")

# Create SimpleAgent
agent = SimpleAgent(
    name="AI Assistant.",
    llm=llm,
    system_prompt="You're a useful assistant to AI."
)

# Basic dialogue
response = agent.run("Hello! Please introduce yourself.")
print(response)

# Add Tool Functions (optional)
from hello_agents.tools import CalculatorTool
calculator = CalculatorTool()
# MySimpleAgent, which needs to be called in 7.4.1, will be supported in subsequent sections
# agent.add_tool(calculator)

# Now we can use the tools.
response = agent.run("Please help me calculate 2+3*4")
print(response)

# View Dialog History
print(f"History messages: {len(agent.get_history())}")
```



## 7.2 HelloAgentsLLM Extension

This section will be created in Section 4.1.3 `HelloAgentsLLM` This upgrade will be based on the following three objectives:

1. **Multi-provider support**: To achieve a seamless switch between various mainstream LLM service providers, including OpenAI, ModelScope, and IQAI, and avoid binding frameworks with specific suppliers.
2. **Local model integration**Introduction of two high-performance local deployment programmes, VLLM and Ollama, as a supplement to the production level of the Hugging Face Transports programme in section 3.2.3, to meet the need for data privacy and cost control.
3. **Automatic detection mechanism**: Establish an automated identification mechanism that allows the framework to extrapolate the type of LLM service used based on environmental information intelligence and to simplify the user configuration process.

### 7.2.1 Support to multiple providers

We defined it earlier. `HelloAgentsLLM` Classes, passed. `api_key` and `base_url` These two core parameters, which connect to any service that is compatible with the OpenAI interface, are theoretically universal, but there are differences between different service providers in terms of environmental variable naming, default API addresses, and recommended models in practical applications. If a user is required to search and modify the code manually for each switch, this will greatly affect the development efficiency. `provider`And the idea for improvement is: `HelloAgentsLLM` In-house processing of the configuration details of the different service providers, thus providing users with a unified, concise call experience. The details of the realization are detailed in section 7.2.3, "Auto-Detective Mechanism", where we focus first on how to use this mechanism to expand the framework.

Now, we'll show you how to inherit. `HelloAgentsLLM`We want readers to learn not only how to use the framework, but also how to expand it. Direct modification of installed reservoirs is an unrecommended practice, as it makes it difficult to upgrade the subsequent reservoirs.

(1) Create custom LLM class and inherit

Suppose we have one in our project catalogue. `my_llm.py` File. We start with `hello_agents` Library Import `HelloAgentsLLM` Base class, then create a name `MyLLM` The new class inherited it.

```python
# my_llm.py
import os
from typing import Optional
from openai import OpenAI
from hello_agents import HelloAgentsLLM

class MyLLM(HelloAgentsLLM):
    """
    A custom one.LLMClient, increase by inheritanceModelScopeSupport.
    """
    pass # Leave it for now.
```

(2) Rewrite `__init__` Methodology to support new suppliers

Next, we're... `MyLLM` Rewrite in Class `__init__` Method. Our goal is: when the user enters `provider="modelscope"` , implement our own defined logic; otherwise, call parent `HelloAgentsLLM` The original logic allowed it to continue supporting other built-in suppliers, such as OpenAI.

```python
class MyLLM(HelloAgentsLLM):
    def __init__(
        self,
        model: Optional[str] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        provider: Optional[str] = "auto",
        **kwargs
    ):
        # Check if provider is dealing with the 'modelscope' we want.
        if provider == "modelscope":
            print("Using custom ModelScope Projecter")
            self.provider = "modelscope"

            # Could not close temporary folder:
            self.api_key = api_key or os.getenv("MODELSCOPE_API_KEY")
            self.base_url = base_url or "https://api-inference.modelscope.cn/v1/"

            # Could not close temporary folder: %s
            if not self.api_key:
                raise ValueError("ModelScope API key not found. Please set MODELSCOPE_API_KEY environment variable.")

            # Set default models and other parameters
            self.model = model or os.getenv("LLM_MODEL_ID") or "Qwen/Qwen2.5-VL-72B-Instruct"
            self.temperature = kwargs.get('temperature', 0.7)
            self.max_tokens = kwargs.get('max_tokens')
            self.timeout = kwargs.get('timeout', 60)

            # Create OpenAI client instance using the obtained arguments
            self._client = OpenAI(api_key=self.api_key, base_url=self.base_url, timeout=self.timeout)

        else:
            # If not modelscope, use the original parent logic to handle it.
            super().__init__(model=model, api_key=api_key, base_url=base_url, provider=provider, **kwargs)

```

This code shows the idea of rewrite: we intercepted it. `provider="modelscope"` in all other cases `super().__init__(...)` Returns to the parent, retaining the full functionality of the original frame.

(3) Use custom `MyLLM` Category

Now, we can use the business logic of the project, like the original. `HelloAgentsLLM` Use our own. `MyLLM` Class.

First of all, yes. `.env` File to configure the API key for ModelScope:

```bash
# .env file
MODELSCOPE_API_KEY="your-modelscope-api-key"
```

Then import and use in the main program `MyLLM`:

```python
# my_main.py
from dotenv import load_dotenv
from my_llm import MyLLM # Note: This is where we import our own class.

# Loading Environment Variables
load_dotenv()

# Examples to rewrite our client and specify the program
llm = MyLLM(provider="modelscope")

# Prepare the message.
messages = [{"role": "user", "content": "Hello, please introduce yourself."}]

# Call initiated, the relevant methods are inherited from the parent and no rewrite is required
response_stream = llm.think(messages)

# Print Response
print("ModelScope Response:")
for chunk in response_stream:
    # chunk has already printed it in my_llm library. It's just a pass.
    # print(chunk, end="", flush=True)
    pass
```

We're not changing through these steps. `hello-agents` With the source code, it has been successful in expanding its new functionality. This method not only ensures the cleanness and maintenance of the code, but also makes it possible to upgrade in the future. `hello-agents` When we're in the library, we don't lose our customization.

### 7.2.2 Local model calls

In section 3.2.3, we have learned how to use the Hugging Face Transports Library to directly run open source models locally. This method is well suited for entry learning and functional validation, but its bottom-level realization is limited in its ability to handle high-level simultaneous requests and is not usually the preferred option in the production environment.

In order to achieve high performance, production-level model reasoning services locally, communities emerge such excellent tools as VLLM and Ollama. They significantly increase the volume of throughput and operation of models through successive batching, PagedAttention, and encapsulate models as OpenAI-compatible API services. This means that we can integrate them seamlessly into an API service. `HelloAgentsLLM` Medium.

**VLLM**

VLLM is a high-performance Python library designed for LLM reasoning. It achieves several times more throughput than standard Transformers by advanced technology such as PagedAttention. The following is the complete step of local deployment of a VLM service:

First, you need to install VLLM according to your hardware environment (especially CUDA version).[Official documents](https://docs.vllm.ai/en/latest/getting_started/installation.html)Installs to avoid mismatches.

```python
pip install vllm
```

Once installed, an API service compatible with OpenAI can be started using the following commands. VLLM will automatically download the specified model weights from Hughes Face Hub (if they do not exist locally). We still use the Qwen1.5-0.5B-Chat model as an example:

```
# Start VLLM service and load Qwen1.5-0.5B-Chat model
python -m vllm.entrypoints.openai.api_server \
    --model Qwen/Qwen1.5-0.5B-Chat \
    --host 0.0.0.0 \
    --port 8000
```

When the service starts, it'll be there. `http://localhost:8000/v1` An API compatible with OpenAI is available on the address.

**Ollama**

Ollama further streamlines the management and deployment of local models by encapsulating them in a command, including downloads, configurations and service start-ups, which are very suitable for quick start. [Official website](https://ollama.com)Downloads and installs a client for your operating system.

When installed, the terminal is opened and a model can be downloaded and run (in the case of Llama 3). Ollama automatically processes the downloading, service encapsulation and hardware acceleration configuration of the model.

```
# The first run will automatically download the model and then the service will be started directly.
ollama run llama3
```

When you see the interactive hint of the model at the terminal, the service has been successfully started in the back. Ollama default will `http://localhost:11434/v1` Address that exposes OpenAI compatible API interface.

**Access `HelloAgentsLLM`**

Because both VLLM and Ollama follow industry standards API, connect them. `HelloAgentsLLM` The process is very simple. We just need to see them as a new one when it comes to exampleing clients. `provider` It's all right.

For example, local connection. **VLLM** Services:

```python
llm_client = HelloAgentsLLM(
    provider="vllm",
    model="Qwen/Qwen1.5-0.5B-Chat", # Need to be consistent with the model specified at service startup
    base_url="http://localhost:8000/v1",
    api_key="vllm" # Local services usually do not need real API Key, and can fill any non-empty string
)
```

Alternatively, zero code changes are achieved by setting environmental variables and allowing the client to automatically detect them:

```bash
# Setup in .env file
LLM_BASE_URL="http://localhost:8000/v1"
LLM_API_KEY="vllm"

# Python, you can just get a direct example in the code.
llm_client = HelloAgentsLLM() # Automatically detect as vllm
```

Same thing. Local connection. **Ollama** The service is also simple:

```python
llm_client = HelloAgentsLLM(
    provider="ollama",
    model="llama3", # Needs and `ollama run` The specified model is consistent
    base_url="http://localhost:11434/v1",
    api_key="ollama" # Even local services don't need to be real, Key.
)
```

This uniform design allows our smart core code to switch freely between cloud API and local models. This provides great flexibility in the development, deployment, cost control and protection of data privacy for subsequent applications.

### 7.2.3 Automatic detection mechanisms

In order to minimize the user burden of configuration and to follow the principle of "agreement over configuration",`HelloAgentsLLM` Two core support methods have been designed internally:`_auto_detect_provider` and `_resolve_credentials`They work together.`_auto_detect_provider` is responsible for extrapolating service providers based on environmental information, and `_resolve_credentials` is the result of an extrapolation.

`_auto_detect_provider` The methodology is responsible for attempting to automatically extrapolate service providers according to environmental information according to the following priority order:

1. **Highest priority: examination of environmental variables for specific service providers** This is the most direct and reliable basis for your judgment. `MODELSCOPE_API_KEY`, `OPENAI_API_KEY`, `ZHIPU_API_KEY` Waiting for an environmental variable to exist. Once any one is found, the corresponding service provider is identified immediately.

2. **Sub-high priority: based on `base_url` Make a judgment.** If the user does not set the service provider's key, but sets it for general use `LLM_BASE_URL`, the frame will then solve this URL.

   - **Domain Name Match**: Check if URL contains `"api-inference.modelscope.cn"`, `"api.openai.com"` , and so on, to identify cloud service providers.

   - **Port Match**: Check if URL contains `:11434` (Ollama), `:8000` Standard port of local services (VLM) to identify local deployment options.

3. **Auxiliary judgement: analyze the format of the API key** In some cases, if neither of these approaches is possible, the framework will attempt to analyse common environmental variables. `LLM_API_KEY` Format. For example, some service providers have fixed prefixes or unique coding formats for API keys. However, because this approach may be ambiguous (e.g., multiple service providers have similar key formats), it has a lower priority and is used only as a support tool.

Some of the key codes are as follows:

```python
def _auto_detect_provider(self, api_key: Optional[str], base_url: Optional[str]) -> str:
    """
    AutodetectLLMProvider
    """
    # 1. Examination of environmental variables for specific providers (highest priority)
    if os.getenv("MODELSCOPE_API_KEY"): return "modelscope"
    if os.getenv("OPENAI_API_KEY"): return "openai"
    if os.getenv("ZHIPU_API_KEY"): return "zhipu"
    # ... environmental variables check by other service providers

    # Access to common environmental variables
    actual_api_key = api_key or os.getenv("LLM_API_KEY")
    actual_base_url = base_url or os.getenv("LLM_BASE_URL")

    # 2. Based on base_url
    if actual_base_url:
        base_url_lower = actual_base_url.lower()
        if "api-inference.modelscope.cn" in base_url_lower: return "modelscope"
        if "open.bigmodel.cn" in base_url_lower: return "zhipu"
        if "localhost" in base_url_lower or "127.0.0.1" in base_url_lower:
            if ":11434" in base_url_lower: return "ollama"
            if ":8000" in base_url_lower: return "vllm"
            return "local" # Other local ports

    # 3. Assisted judgement based on API key format
    if actual_api_key:
        if actual_api_key.startswith("ms-"): return "modelscope"
        # ...other key format judgement

    # Default returns 'auto ', using generic configuration
    return "auto"
```

♪ Once ♪ `provider` It is determined (whether it is specified by the user or automatically tested),`_resolve_credentials` The method will take over the differential configuration of the service provider. It will be based on `provider` , to proactively search for the corresponding environment variables and set the default for them `base_url`The key elements of this are as follows:

```python
def _resolve_credentials(self, api_key: Optional[str], base_url: Optional[str]) -> tuple[str, str]:
    """Parsing API Keys and Base_url"""
    if self.provider == "openai":
        resolved_api_key = api_key or os.getenv("OPENAI_API_KEY") or os.getenv("LLM_API_KEY")
        resolved_base_url = base_url or os.getenv("LLM_BASE_URL") or "https://api.openai.com/v1"
        return resolved_api_key, resolved_base_url

    elif self.provider == "modelscope":
        resolved_api_key = api_key or os.getenv("MODELSCOPE_API_KEY") or os.getenv("LLM_API_KEY")
        resolved_base_url = base_url or os.getenv("LLM_BASE_URL") or "https://api-inference.modelscope.cn/v1/"
        return resolved_api_key, resolved_base_url

    # ...the logic of other service providers.
```

Let's see the ease of automatic testing through a simple example. If a user wants to use a local Ollama service, he just needs to-- `.env` The document is configured as follows:

```bash
LLM_BASE_URL="http://localhost:11434/v1"
LLM_MODEL_ID="llama3"
```

He doesn't need any configuration. `LLM_API_KEY` or specify in code `provider`. Then, in the Python code, he just needs to be simply exemplified `HelloAgentsLLM` That will be enough:

```python
from dotenv import load_dotenv
from hello_agents import HelloAgentsLLM

load_dotenv()

# There is no need to enter provider, the frame is automatically detected
llm = HelloAgentsLLM()
# The frame internal log will show that the program is detected as 'ollama '

# Follow-up calls are completely unchanged.
messages = [{"role": "user", "content": "Hello!"}]
for chunk in llm.think(messages):
    print(chunk, end="")

```

In this process,`_auto_detect_provider` It's the way it's done. `LLM_BASE_URL` Medium `"localhost"` and `:11434`♪ And it's gonna work ♪ `provider` Insumption `"ollama"`And then,`_resolve_credentials` The method sets the correct default parameters for Ollama.

In comparison to the basis of section 4.1.3, the present HelloAgentsLLM has the following significant advantages:

<div align="center">
  <p>Table 7.1 HelloAgentLLM comparison of different versions</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/7-figures/table-01.png" alt="" width="90%"/>
</div>

As shown in table 7.1 above, this evolution reflects important principles of framework design:**Starting with simple, gradually perfecting.**. While keeping the interface simple, we have enhanced the integrity of the function.



## 7.3 Framework interface achieved

In the last section, we built it. `HelloAgentsLLM` This core component addresses key issues of communication with large language models. It requires, however, a range of interfaces and components to handle data flows, manage configurations, respond to anomalies and provide a clear and unified structure for the construction of upper-level applications. This section will address the following three core documents:

- `message.py`: Defined a common message format within the framework and ensured standardization of information transmission between agents and models.
- `config.py`: Provide a centralised configuration management programme to make framework behaviour easier to adapt and expand.
- `agent.py`: The abstract base class of all agents is defined (`Agent`) provides a uniform interface and regulation for the subsequent realization of different types of intelligence.

### 7.3.1 Message class

The history of dialogue is a key context in the interaction of intelligence with large language models. To manage this information in a normative manner, we designed a simple one. `Message` Category. This will be expanded in the subsequent context engineering section.

```python
"""Message System"""
from typing import Optional, Dict, Any, Literal
from datetime import datetime
from pydantic import BaseModel

# Defines the type of message role and limits its value
MessageRole = Literal["user", "assistant", "system", "tool"]

class Message(BaseModel):
    """Message Class"""

    content: str
    role: MessageRole
    timestamp: datetime = None
    metadata: Optional[Dict[str, Any]] = None

    def __init__(self, content: str, role: MessageRole, **kwargs):
        super().__init__(
            content=content,
            role=role,
            timestamp=kwargs.get('timestamp', datetime.now()),
            metadata=kwargs.get('metadata', {})
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert to Dictionary Format (OpenAI API format)"""
        return {
            "role": self.role,
            "content": self.content
        }

    def __str__(self) -> str:
        return f"[{self.role}] {self.content}"
```

There are several key points in the design of this category. First, we're going through `typing.Literal` Will `role` The value of the field is strictly limited to `"user"`, `"assistant"`, `"system"`, `"tool"` Four, which directly corresponds to OpenAI API norms, ensures a type of security except for the one. `content` and `role` We've added these two core fields. `timestamp` and `metadata`. And finally, you know, you've got space for log logs and future functional extensions.`to_dict()` It's one of its core functions and is responsible for internal use. `Message` The object is converted to a dictionary format compatible with OpenAI API, which reflects the design principles of "in-house and externally compatible " .

### 7.3.2 Config Class

`Config` The function of the class is to centralize the hard-coding configuration parameters in the code and to support reading from environmental variables.

```python
"""Configuration Management"""
import os
from typing import Optional, Dict, Any
from pydantic import BaseModel

class Config(BaseModel):
    """HelloAgents Configuration Category"""

    # LLM Configuration
    default_model: str = "gpt-3.5-turbo"
    default_provider: str = "openai"
    temperature: float = 0.7
    max_tokens: Optional[int] = None

    # System Configuration
    debug: bool = False
    log_level: str = "INFO"

    # Other configurations
    max_history_length: int = 100

    @classmethod
    def from_env(cls) -> "Config":
        """Create Configuration From Environmental Variables"""
        return cls(
            debug=os.getenv("DEBUG", "false").lower() == "true",
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            temperature=float(os.getenv("TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else None,
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert to Dictionary"""
        return self.dict()
```

First of all, we'll divide the configuration into a logical one. `LLMConfigure`, `System Configuration` Wait, make the structure clear. Second, each configuration has a reasonable default that ensures that the frame works under zero configuration. `from_env()` Class approach, which allows users to overwhelm the default configuration by setting environmental variables without the need to change the code, is particularly useful when deployed to different environments.

### 7.3.3 Agent Abstract Base Category

`Agent` Classes are the top-level abstraction of the entire frame. It defines the common behaviors and attributes that an agent should have, but does not care about the specific ways in which it is achieved. We use the Python `abc` (Abstract Base Classes) Module to achieve it, which forces all specific intelligence to achieve (e.g. in subsequent chapters) `SimpleAgent`, `ReActAgent` ) All must follow the same "interface".

```python
"""Agent base category"""
from abc import ABC, abstractmethod
from typing import Optional, Any
from .message import Message
from .llm import HelloAgentsLLM
from .config import Config

class Agent(ABC):
    """Agent base category"""

    def __init__(
        self,
        name: str,
        llm: HelloAgentsLLM,
        system_prompt: Optional[str] = None,
        config: Optional[Config] = None
    ):
        self.name = name
        self.llm = llm
        self.system_prompt = system_prompt
        self.config = config or Config()
        self._history: list[Message] = []

    @abstractmethod
    def run(self, input_text: str, **kwargs) -> str:
        """Run Agent"""
        pass

    def add_message(self, message: Message):
        """Add Message to History"""
        self._history.append(message)

    def clear_history(self):
        """Clear History"""
        self._history.clear()

    def get_history(self) -> list[Message]:
        """Access to historical records"""
        return self._history.copy()

    def __str__(self) -> str:
        return f"Agent(name={self.name}, provider={self.llm.provider})"
```

The design of this category reflects the abstract principle of object-orientedness. First, it is based on succession. `ABC` is defined as an abstract class that cannot be directly exemplified. Its construction function `__init__` The core dependency of Agent is clearly defined: name, LLM example, system hint and configuration. The most important part is to use `@abstractmethod` Decorative. `run` The methodology, which obliges all subcategories to achieve it, ensures that all agents have a single implementation portal. In addition, the base class provides common historical records management methods, which are linked to the following: `Message` The type of teamwork reflects the link between components.

That's it. We've done it. `HelloAgents` Design and realization of the core basic components of the framework.

## 7.4 Frameworkization of the Agent paradigm

This section will build on the three classic Agent paradigms (React, Plan-and-Solve, Reflection) constructed in chapter IV, and will add SimpleAgent as the basic dialogue paradigm. We will bring these independent Agents to life and transform them into framework components based on a unified architecture. This recasting will focus on three core objectives:

1. **System upgrade of the prompting project**: Depth optimization of the hints in chapter IV, moving from task-specific orientation to universal design, with enhanced format constraints and role definitions.
2. **Harmonization of interfaces and formats**: Establishment of a unified Agent base category and standardized operational interface, with all Agent following the same initialization parameters, method signature and historical management mechanisms.
3. **Highly configurable Customised Capability**: Supports user-defined warning templates, configuration parameters and implementation policy.

### 7.4.1 SimpleAgent

SimpleAgent is the foundational Agent that shows how to build a full-fledged dialogue intelligence based on a framework. We're going to do what's in the inheritance framework.`SimpleAgent`Category and rewrite its core method to achieve an expanded version. First, create a new version in your project directory`my_simple_agent.py`Documents:

```python
# my_simple_agent.py
from typing import Optional, Iterator
from hello_agents import SimpleAgent, HelloAgentsLLM, Config, Message,ToolRegistry

class MySimpleAgent(SimpleAgent):
    """
    Rewrite Simple DialogueAgent
    Show how to build custom based on frame baseAgent
    """

    def __init__(
        self,
        name: str,
        llm: HelloAgentsLLM,
        system_prompt: Optional[str] = None,
        config: Optional[Config] = None,
        tool_registry: Optional['ToolRegistry'] = None,
        enable_tool_calling: bool = True
    ):
        super().__init__(name, llm, system_prompt, config)
        self.tool_registry = tool_registry
        self.enable_tool_calling = enable_tool_calling and tool_registry is not None
        print(f"✅ {name} Initialization complete, tool call: {'Enable' if self.enable_tool_calling else 'Disable'}")
```

Next thing you know, we need to rewrite.`run`Method. SimpleAgent supports the optional tool call-up function and facilitates the expansion of subsequent chapters:

```python
# Continue adding my_simple_agent.py
import re

class MySimpleAgent(SimpleAgent):
    # The one in front. __init__ Methodology

    def run(self, input_text: str, max_tool_iterations: int = 3, **kwargs) -> str:
        """
        Redo run method - Accomplish a simple conversation logic to support the optional tool call
        """
        print(f"🤖 {self.name} Processing: {input_text}")

        # Build Message List
        messages = []

        # Add System Message (possibly containing tool information)
        enhanced_system_prompt = self._get_enhanced_system_prompt()
        messages.append({"role": "system", "content": enhanced_system_prompt})

        # Add History Message
        for msg in self._history:
            messages.append({"role": msg.role, "content": msg.content})

        # Add Current User Message
        messages.append({"role": "user", "content": input_text})

        # Use simple conversation logic if no tool is enabled to call
        if not self.enable_tool_calling:
            response = self.llm.invoke(messages, **kwargs)
            self.add_message(Message(input_text, "user"))
            self.add_message(Message(response, "assistant"))
            print(f"✅ {self.name} Response complete.")
            return response

        # Logic supporting multi-wheeling tools
        return self._run_with_tools(messages, input_text, max_tool_iterations, **kwargs)

    def _get_enhanced_system_prompt(self) -> str:
        """Build enhanced system hints with tool information"""
        base_prompt = self.system_prompt or "You're a useful assistant."

        if not self.enable_tool_calling or not self.tool_registry:
            return base_prompt

        # Get Tool Description
        tools_description = self.tool_registry.get_tools_description()
        if not tools_description or tools_description == "No tools available at this time":
            return base_prompt

        tools_section = "\n\n# Available Tools\n"
        tools_section += "You can use the following tools to help answer questions:\n"
        tools_section += tools_description + "\n"

        tools_section += "\n# Tool call format\n"
        tools_section += "When tools are needed, use the following format:\n"
        tools_section += "`[TOOL_CALL:{tool_name}:{parameters}]`\n"
        tools_section += "For example:`[TOOL_CALL:search:PythonProgramming]` or `[TOOL_CALL:memory:recall=User Information]`\n\n"
        tools_section += "The tool calls the result automatically inserts it into the dialogue, and then you can continue to answer on the basis of the result.\n"

        return base_prompt + tools_section
```

And now we're getting to the core logic of the tool call:

```python
# Continue adding my_simple_agent.py
class MySimpleAgent(SimpleAgent):
    # The way forward.

    def _run_with_tools(self, messages: list, input_text: str, max_tool_iterations: int, **kwargs) -> str:
        """Run logic to support tool calls"""
        current_iteration = 0
        final_response = ""

        while current_iteration < max_tool_iterations:
            # Call LLM
            response = self.llm.invoke(messages, **kwargs)

            # Check for tools to call
            tool_calls = self._parse_tool_calls(response)

            if tool_calls:
                print(f"Zip, I've got a visual. {len(tool_calls)} Tool Call")
                # Execute all tools to call and collect results
                tool_results = []
                clean_response = response

                for call in tool_calls:
                    result = self._execute_tool_call(call['tool_name'], call['parameters'])
                    tool_results.append(result)
                    # Remove tool call marks from response
                    clean_response = clean_response.replace(call['original'], "")

                # Build messages containing tool results
                messages.append({"role": "assistant", "content": clean_response})

                # Add Tool Results
                tool_results_text = "\n\n".join(tool_results)
                messages.append({"role": "user", "content": f"Outcome of the implementation of tools:\n{tool_results_text}\n\nPlease provide a complete response based on these results."})

                current_iteration += 1
                continue

            # No tools to call. This is the final answer.
            final_response = response
            break

        # Get the last answer if it exceeds the maximum number of overlaps
        if current_iteration >= max_tool_iterations and not final_response:
            final_response = self.llm.invoke(messages, **kwargs)

        # Save to History
        self.add_message(Message(input_text, "user"))
        self.add_message(Message(final_response, "assistant"))
        print(f"✅ {self.name} Response complete.")

        return final_response

    def _parse_tool_calls(self, text: str) -> list:
        """Parsing tool calls in text"""
        pattern = r'\[TOOL_CALL:([^:]+):([^\]]+)\]'
        matches = re.findall(pattern, text)

        tool_calls = []
        for tool_name, parameters in matches:
            tool_calls.append({
                'tool_name': tool_name.strip(),
                'parameters': parameters.strip(),
                'original': f'[TOOL_CALL:{tool_name}:{parameters}]'
            })

        return tool_calls

    def _execute_tool_call(self, tool_name: str, parameters: str) -> str:
        """Execute Tool Call"""
        if not self.tool_registry:
            return f"⁇  Error: No tool registration form configured"

        try:
            # Smart Parameter Resolution
            if tool_name == 'calculator':
                # Calculator tool goes directly into expression
                result = self.tool_registry.execute_tool(tool_name, parameters)
            else:
                # Other tools use smart parameter resolution
                param_dict = self._parse_tool_parameters(tool_name, parameters)
                tool = self.tool_registry.get_tool(tool_name)
                if not tool:
                    return f"⁇  Error: No tool found{tool_name}'"
                result = tool.run(param_dict)

            return f"Tools {tool_name} Implementation results:\n{result}"

        except Exception as e:
            return f"⁇  Tool call failed:{str(e)}"

    def _parse_tool_parameters(self, tool_name: str, parameters: str) -> dict:
        """Smart Parser Tool Parameters"""
        param_dict = {}

        if '=' in parameters:
            # Format: Key=value or action=search, query=Python
            if ',' in parameters:
                # Multiple parameters: action=search, query=Python, limit=3
                pairs = parameters.split(',')
                for pair in pairs:
                    if '=' in pair:
                        key, value = pair.split('=', 1)
                        param_dict[key.strip()] = value.strip()
            else:
                # Single parameter: key=value
                key, value = parameters.split('=', 1)
                param_dict[key.strip()] = value.strip()
        else:
            # Direct entry parameters, extrapolated by tool type intelligence
            if tool_name == 'search':
                param_dict = {'query': parameters}
            elif tool_name == 'memory':
                param_dict = {'action': 'search', 'query': parameters}
            else:
                param_dict = {'input': parameters}

        return param_dict
```

We can also add fluid response functions and facilitating methods to the self-defined Agent:

```python
# Continue adding my_simple_agent.py
class MySimpleAgent(SimpleAgent):
    # The way forward.

    def stream_run(self, input_text: str, **kwargs) -> Iterator[str]:
        """
        Custom Fluid Run Methods
        """
        print(f"🌊 {self.name} _Other Organiser {input_text}")

        messages = []

        if self.system_prompt:
            messages.append({"role": "system", "content": self.system_prompt})

        for msg in self._history:
            messages.append({"role": msg.role, "content": msg.content})

        messages.append({"role": "user", "content": input_text})

        # Fluid CallLM
        full_response = ""
        print("• Real time response: ", end="")
        for chunk in self.llm.stream_invoke(messages, **kwargs):
            full_response += chunk
            print(chunk, end="", flush=True)
            yield chunk

        print()  # Line Break

        # Save full conversation to history
        self.add_message(Message(input_text, "user"))
        self.add_message(Message(full_response, "assistant"))
        print(f"✅ {self.name} Fluent response complete.")

    def add_tool(self, tool) -> None:
        """Add tool to Agent (Facilitation Method)"""
        if not self.tool_registry:
            from hello_agents import ToolRegistry
            self.tool_registry = ToolRegistry()
            self.enable_tool_calling = True

        self.tool_registry.register_tool(tool)
        print(f"⁇  Tools '{tool.name}\" Added")

    def has_tools(self) -> bool:
        """Check if there are tools available"""
        return self.enable_tool_calling and self.tool_registry is not None

    def remove_tool(self, tool_name: str) -> bool:
        """Remove Tool (Facilitative Method)"""
        if self.tool_registry:
            self.tool_registry.unregister(tool_name)
            return True
        return False

    def list_tools(self) -> list:
        """List all available tools"""
        if self.tool_registry:
            return self.tool_registry.list_tools()
        return []
```

Create a test file`test_simple_agent.py`:

```python
# test_simple_agent.py
from dotenv import load_dotenv
from hello_agents import HelloAgentsLLM, ToolRegistry
from hello_agents.tools import CalculatorTool
from my_simple_agent import MySimpleAgent

# Loading Environment Variables
load_dotenv()

# Create LLM instance
llm = HelloAgentsLLM()

# Test 1: Basic DialogueAgent (no tool available)
print("= = Test 1: Basic dialogue = = =")
basic_agent = MySimpleAgent(
    name="Basic Assistant",
    llm=llm,
    system_prompt="You're a friendly AI assistant. Please answer the questions in a simple and clear manner."
)

response1 = basic_agent.run("Hello. Please introduce yourself.")
print(f"Basic dialogue response: {response1}\n")

# Test 2: Agent with tools
print("= = Test 2: Tools to enhance dialogue = = =")
tool_registry = ToolRegistry()
calculator = CalculatorTool()
tool_registry.register_tool(calculator)

enhanced_agent = MySimpleAgent(
    name="Enhanced Assistant",
    llm=llm,
    system_prompt="You're a smart assistant who can use tools to help users.",
    tool_registry=tool_registry,
    enable_tool_calling=True
)

response2 = enhanced_agent.run("Please help me calculate 15 * 8 + 32")
print(f"Tools to enhance response: {response2}\n")

# Test 3: Fluid Response
print("= = Test 3: Fluid Response = = = =")
print("Fluid response: ", end="")
for chunk in basic_agent.stream_run("Please explain what artificial intelligence is."):
    pass  # The content has been printed in real time in sstream_run

# Test 4: Dynamic Add Tool
print("\n= = Test 4: Dynamic tool management = = =")
print(f"Before adding tools: {basic_agent.has_tools()}")
basic_agent.add_tool(calculator)
print(f"After adding the tool: {basic_agent.has_tools()}")
print(f"Available tools: {basic_agent.list_tools()}")

# View Dialog History
print(f"\nHistory of Dialogue: {len(basic_agent.get_history())} Message")
```

In this section, by succession, `Agent` Base class, which successfully constructed a functionally based dialogue intelligence that follows the framework specifications `MySimpleAgent`It not only supports the basic dialogue, but also has an optional tool for mobilizing capacity, a fluid response and a convenient tool management approach.

### 7.4.2 ReActAgent

The frameworked RectAgent, while maintaining its core logic, has enhanced the organization and maintenanceability of the code, mainly through the optimization of the hint and integration with the framework tool system.

(1) Improvement of the reminder template

The original format requirements were maintained and emphasised"There's only one step at a time."Avoid confusion and clarify the use of both action scenarios.

```python
MY_REACT_PROMPT = """You're a man of reasoning and action.AIAssistant. You can think about the problem and then use the right tools to get the information, and you can finally give the right answer.

## Available tools
{tools}

## Workflow
Please respond in strict accordance with the following format and only one step at a time:

Thought: Analyse current problems and think about what information or action is needed.
Action: Select an action, the format must be one of the following::
- `{{tool_name}}[{{tool_input}}]` - Call specified tool
- `Finish[Final answer.]` - When you have enough information to give the final answer,

## Important reminder
1. Each response must containThoughtandActionTwo parts.
2. The format of the tool to be called must be strictly followed:Toolname[Parameters]
3. Only if you're sure there's enough information to answer a question.Finish
4. Continue to use different parameters of other or the same tools if the tools return insufficient information

## Current task
**Question:** {question}

## Implementation history
{history}

Let's begin with your reasoning and your actions.:
"""
```

(2) Rewrite the complete accomplishment of RectAgent

Create`my_react_agent.py`Document to rewrite ActAgent:

```python
# my_react_agent.py
import re
from typing import Optional, List, Tuple
from hello_agents import ReActAgent, HelloAgentsLLM, Config, Message, ToolRegistry

class MyReActAgent(ReActAgent):
    """
    RewriteReAct Agent - The agent of reasoning and action
    """

    def __init__(
        self,
        name: str,
        llm: HelloAgentsLLM,
        tool_registry: ToolRegistry,
        system_prompt: Optional[str] = None,
        config: Optional[Config] = None,
        max_steps: int = 5,
        custom_prompt: Optional[str] = None
    ):
        super().__init__(name, llm, system_prompt, config)
        self.tool_registry = tool_registry
        self.max_steps = max_steps
        self.current_history: List[str] = []
        self.prompt_template = custom_prompt if custom_prompt else MY_REACT_PROMPT
        print(f"✅ {name} Initialization complete, maximum steps: {max_steps}")
```

Its initialization parameters are intended to:

- `name`:Agent's name
- `llm`: `HelloAgentsLLM`Examples of such cases, with responsibility for communicating with large language models.
- `tool_registry`: `ToolRegistry`Examples of tools available to manage and implement Agent.
- `system_prompt`: A system reminder to set the role and code of conduct of Agent.
- `config`: Configure objects to pass the frame level settings.
- `max_steps`: Maximum number of implementation steps of rect cycle to prevent unlimited cycle.
- `custom_prompt`: Customized alarm template to replace the default rect tip.

The frameworked ActAgent breaks down the implementation process into clear steps:

```python
def run(self, input_text: str, **kwargs) -> str:
    """Run Act Act"""
    self.current_history = []
    current_step = 0

    print(f"\n🤖 {self.name} Start addressing issues: {input_text}")

    while current_step < self.max_steps:
        current_step += 1
        print(f"\n-- — paragraph {current_step} Step--")

        # 1. Build the hints
        tools_desc = self.tool_registry.get_tools_description()
        history_str = "\n".join(self.current_history)
        prompt = self.prompt_template.format(
            tools=tools_desc,
            question=input_text,
            history=history_str
        )

        # 2. Call LLM
        messages = [{"role": "user", "content": prompt}]
        response_text = self.llm.invoke(messages, **kwargs)

        # 3. Parsing output
        thought, action = self._parse_output(response_text)

        # 4. Conditions for completion of inspections
        if action and action.startswith("Finish"):
            final_answer = self._parse_action_input(action)
            self.add_message(Message(input_text, "user"))
            self.add_message(Message(final_answer, "assistant"))
            return final_answer

        # 5. Implementation tool calls
        if action:
            tool_name, tool_input = self._parse_action(action)
            observation = self.tool_registry.execute_tool(tool_name, tool_input)
            self.current_history.append(f"Action: {action}")
            self.current_history.append(f"Observation: {observation}")

    # Maximum number of steps reached
    final_answer = "I'm sorry, I can't do this within the limit."
    self.add_message(Message(input_text, "user"))
    self.add_message(Message(final_answer, "assistant"))
    return final_answer
```

With the above remodeling, we have successfully integrated the Rectangular paradigm into the framework. The core improvement is the use of harmonization. `ToolRegistry` Interfaces, and a more structured and formatable reminder template, enhances the stability of the agent's implementation of the thought-action cycle. For the React test case, the test code is provided at the end of the text because of the need to call the tool.

### 7.4.3 ReflectionAgent

As these types of Agent have achieved core logic in Chapter IV, only Prompt is given. Unlike Chapter IV, which is dedicated to code generation, the frameworkized version uses a universal design that applies to a variety of scenarios such as text generation, analysis, creation, etc., and adopts`custom_prompts`Parameters support depth customization.

```python
DEFAULT_PROMPTS = {
    "initial": """
Please complete your mission in accordance with the following requirements::

Tasks: {task}

Please provide a complete and accurate answer.
""",
    "reflect": """
Please carefully review the answers below and identify possible questions or improvements in space:

# Original task:
{task}

# Current answer:
{content}

Please analyse the quality of this response, identify shortcomings and make concrete recommendations for improvement.
If the answer is good, please answer."No improvement required.".
""",
    "refine": """
Please improve your response based on feedback.:

# Original task:
{task}

# Last round:
{last_attempt}

# Feedback:
{feedback}

Please provide an improved response.
"""
}
```

You can try to build your own MyReflectionAgent based on the code of Chapter IV, and on what is happening in Rect above. Here's a test code to validate the idea.

```python
# test_reflection_agent.py
from dotenv import load_dotenv
from hello_agents import HelloAgentsLLM
from my_reflection_agent import MyReflectionAgent

load_dotenv()
llm = HelloAgentsLLM()

# Use the default generic hint
general_agent = MyReflectionAgent(name="My reflection assistant.", llm=llm)

# Generate hints using custom codes (similar to chapter IV)
code_prompts = {
    "initial": "You're a Python expert, please write a function:{task}",
    "reflect": "Please review the algorithm efficiency of the code:\nMission:{task}\nCode:{content}",
    "refine": "Please optimize the code based on feedback:\nMission:{task}\nFeedback:{feedback}"
}
code_agent = MyReflectionAgent(
    name="My code generator assistant.",
    llm=llm,
    custom_prompts=code_prompts
)

# Test Usage
result = general_agent.run("Write a short article on the development of artificial intelligence.")
print(f"Final result: {result}")
```

### 7.4.4 PlanAndSolveAgent

Unlike the planned output of the free text in chapter IV, the framework version compels Planner to export the plan in the Python list format, and provides a complete mechanism for the processing of anomalies, ensuring that the next steps can be implemented steadily.

````bash
# Default Planner Tip Template
DEFAULT_PLANNER_PROMPT = """
You're a top man.AIPlanning specialists. Your task is to break up the complex issues raised by users into a plan of action consisting of a number of simple steps.
Please ensure that each step in the plan is an independent, implementable sub-mission, and that it follows a logical sequence.
Your output must be one.Pythonlist, each element is a string describing the subtask.

Problem: {question}

Please output your plan strictly according to the following format::
```python
["Step 1", "Step 2", "Step 3", ...]
```
"""

# Default Executor Phrasing Template
DEFAULT_EXECUTOR_PROMPT = """
You're the best.AIExecutive expert. Your task is to solve the problem in a step-by-step manner, in strict compliance with the given plan.
You will have before you the original questions, the complete plan, and the steps and results that have been achieved so far.
Please focus on the solution."Current steps",And only the final answer to that step, not any additional explanation or dialogue.

# Original question:
{question}

# Complete plan:
{plan}

# Historical steps and outcomes:
{history}

# Current steps:
{current_step}

Please output only for"Current steps"Answer:
"""
````

This section still gives a comprehensive test file.`test_plan_solve_agent.py`, can be self-designable.

```python
# test_plan_solve_agent.py
from dotenv import load_dotenv
from hello_agents.core.llm import HelloAgentsLLM
from my_plan_solve_agent import MyPlanAndSolveAgent

# Loading Environment Variables
load_dotenv()

# Create LLM instance
llm = HelloAgentsLLM()

# Create custom PlanAndSolveAgent
agent = MyPlanAndSolveAgent(
    name="My planning assistant.",
    llm=llm
)

# Testing complex issues
question = "A fruit store sells 15 apples on Monday. The number of apples sold on Tuesday is twice as high as on Monday. The number sold on Wednesday is five less than on Tuesday. How many apples have been sold on these three days?"

result = agent.run(question)
print(f"\nFinal result: {result}")

# View Dialog History
print(f"History of Dialogue: {len(agent.get_history())} Message")
```

At the end of the day, you can add a new hint, and you can try to achieve it.`custom_prompt`Loads a custom hint.

```python
# Create custom hints for mathematical issues
math_prompts = {
    "planner": """
You're an expert in math planning. Please decompose math into computational steps.:

Problem: {question}

Output Format:
python
["Calculating Step 1", "Calculating step 2", "Sum"]

""",
    "executor": """
You're a mathematical calculator. Please calculate the current step.:

Problem: {question}
Planned: {plan}
History: {history}
Current steps: {current_step}

Please output only the numerical results:
"""
}

# Creates a mathematically specific Agent using custom hints
math_agent = MyPlanAndSolveAgent(
    name="Mathematical Calculator Assistant",
    llm=llm,
    custom_prompts=math_prompts
)

# Testing math problems
math_result = math_agent.run(question)
print(f"Agent results for mathematics: {math_result}")
```

As shown in table 7.2, through this frameworkization, we have not only maintained the core functions of the various Agent paradigms in chapter IV, but have also significantly improved the organization, maintenance and expansion of codes. All Agent now shares a unified infrastructure while maintaining their own features and advantages.

<div align="center">
  <p>Table 7.2 Comparison of different sections of Agent</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/7-figures/table-02.png" alt="" width="90%"/>
</div>

### 7.4.5 FunctionCallAgent

The FunctionCallAgent is the Agent introduced by the hello-agents after 0.2.8. It is based on the Agent of the OpenAI Call Mechanism, which shows how to construct Agent using the OpenAI Call mechanism.
It supports the following functions:

- _build_tool_schemas: building OpenAI's functification callin schema through tool-based description
- _extract_message_content: extracting text from OpenAI's response
- _parse_force_call_arguments: JSON string parameters returned by the parse model
- _convert_parameter_types: Conversion Parameters Type

These functions allow them to have the capability of the original OpenAI Fund Calling, which is much more robust than the way they are bound by prompt.
```python
def _invoke_with_tools(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]], tool_choice: Union[str, dict], **kwargs):
        """Call bottom OpenAI client to execute a function call"""
        client = getattr(self.llm, "_client", None)
        if client is None:
            raise RuntimeError("HelloAgentsLLM does not properly initialize the client and cannot perform a function call.")

        client_kwargs = dict(kwargs)
        client_kwargs.setdefault("temperature", self.llm.temperature)
        if self.llm.max_tokens is not None:
            client_kwargs.setdefault("max_tokens", self.llm.max_tokens)

        return client.chat.completions.create(
            model=self.llm.model,
            messages=messages,
            tools=tools,
            tool_choice=tool_choice,
            **client_kwargs,
        )

#Internal logic is re-encapsulating the original Openai Function Call.
#Example of OpenAI original application Call
from openai import OpenAI
client = OpenAI()

tools = [
  {
    "type": "function",
    "function": {
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA",
          },
          "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
        },
        "required": ["location"],
      },
    }
  }
]
messages = [{"role": "user", "content": "What's the weather like in Boston today?"}]
completion = client.chat.completions.create(
  model="gpt-5",
  messages=messages,
  tools=tools,
  tool_choice="auto"
)

print(completion)
```

## 7.5 Tool systems

This section will explore the design and realization of the tool systems in the framework of the earlier Agent Foundation. We will move from infrastructure to self-defined development design. The learning objectives of this section are structured around the following three core areas:

1. **Uniform tool abstraction and management**• Establishment of standardized Tool-based and ToolRegistry registration mechanisms to provide a unified infrastructure for the development, registration, detection and implementation of tools.

2. **Field-driven tool development**: Using mathematical computing tools as a case in point, showcasing how to design and implement the self-defined tool, giving readers the complete process of developing the tool.

3. **Advanced integration and optimization strategy**• Through the design of a multi-source search tool that demonstrates how to integrate multiple external services, achieves smart back-end selection, merges results and tolerance errors, and reflects the design thinking of the tool system in a complex scenario.

### 7.5.1 Tool base and registration mechanism design

When building scalable tool systems, we need to first establish a standardized infrastructure. This infrastructure includes the Tool base category, the ToolRegistry registration form, and tools management mechanisms.

(1) Abstract design of the Tool base category

The Tool base class is the core abstraction of the entire tool system, which defines the interface norms that all tools must follow:

````python
class Tool(ABC):
    """Tool Base Category"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def run(self, parameters: Dict[str, Any]) -> str:
        """Implementation tool"""
        pass

    @abstractmethod
    def get_parameters(self) -> List[ToolParameter]:
        """Get Tool Parameters Definition"""
        pass
````
This design embodies the core idea of object-oriented design: through unity.`run`Methodological interfaces, where all tools can be implemented in a consistent manner, accept dictionary parameters and return string results, ensuring framework consistency.`get_parameters`The methodology provides a clear picture of what parameters are needed by the caller. This in-house mechanism provides the basis for automated document generation and parameter validation. The design of metadata such as name and description gives tool systems good detectability and comprehensibility.

(2) ToolParameter Parameter Definition System

To support complex parameter validation and document generation, we designed the ToolParameter class:

````python
class ToolParameter(BaseModel):
    """Tool Parameter Definition"""
    name: str
    type: str
    description: str
    required: bool = True
    default: Any = None
````
This design enables the tool to describe its own parameter requirements accurately, supporting type checks, default settings and automatic document generation.

(3) Realization of the Tool Registry Registration Form

ToolRegistry is the management hub of the tool system, which provides core functions such as the registration, discovery, implementation of the tool, and in this section we use the following functions:

````python
class ToolRegistry:
    """HelloAgents Tool Registration Form"""

    def __init__(self):
        self._tools: dict[str, Tool] = {}
        self._functions: dict[str, dict[str, Any]] = {}

    def register_tool(self, tool: Tool):
        """Register Tool Object"""
        if tool.name in self._tools:
            print(f"⁇  Warning: Tools '{tool.name}There already exists, will be covered.")
        self._tools[tool.name] = tool
        print(f"⁇  Tools '{tool.name}' Registered.")

    def register_function(self, name: str, description: str, func: Callable[[str], str]):
        """
        Direct registration function as a tool (simple)

        Args:
            name: Tool Name
            description: Tool Description
            func: Tool Functions, Accept String Parameters, Return String Results
        """
        if name in self._functions:
            print(f"⁇  Warning: Tools '{name}There already exists, will be covered.")

        self._functions[name] = {
            "description": description,
            "func": func
        }
        print(f"⁇  Tools '{name}' Registered.")
````
ToolRegistry supports two types of registration:

1. **Tool Object Registration**: Fit to complex tools to support complete parameter definition and validation
2. **Function Direct Registration**: Fit to simple tools, quickly integrate existing functions

(4) Tool detection and management mechanisms

The registration form provides a rich tool management function:

````python
def get_tools_description(self) -> str:
    """Get all available tools to format the description string"""
    descriptions = []

    # Tool Object Description
    for tool in self._tools.values():
        descriptions.append(f"- {tool.name}: {tool.description}")

    # Function Tool Description
    for name, info in self._functions.items():
        descriptions.append(f"- {name}: {info['description']}")

    return "\n".join(descriptions) if descriptions else "No tools available at this time"
````
This method generates a description string that can be used directly to construct the hint for Agent, which will inform him of the tools available.

````python
def to_openai_schema(self) -> Dict[str, Any]:
        """Convert to OpenAI function calling schema Format

        For FunctionCallAgent,♪ To make the tools get ♪ OpenAI Native function calling Use

        Returns:
            Match OpenAI function calling Standard schema
        """
        parameters = self.get_parameters()

        # Build properties
        properties = {}
        required = []

        for param in parameters:
            # Definition of Basic Properties
            prop = {
                "type": param.type,
                "description": param.description
            }

            # Add to description if default value exists (OpenAI schema does not support default fields)
            if param.default is not None:
                prop["description"] = f"{param.description} (default: {param.default})"

            # Add items definition if array type
            if param.type == "array":
                prop["items"] = {"type": "string"}  # Default string array

            properties[param.name] = prop

            # Collection of required parameters
            if param.required:
                required.append(param.name)

        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": required
                }
            }
        }
````
This method produces a schema that can be used directly for the original OpenAI SDK call.

### 7.5.2 Custom tool development

When infrastructure is in place, we look at how to develop a full-fledged self-defined tool. The mathematical computing tool is a good example, because it is simple intuitive, and the most direct way is to use the ToolRegistry function registration.

Let's create a custom mathematical computing tool. First, create it in your project directory.`my_calculator_tool.py`:

```python
# my_calculator_tool.py
import ast
import operator
import math
from hello_agents import ToolRegistry

def my_calculate(expression: str) -> str:
    """Simple Mathematical Calculator Functions"""
    if not expression.strip():
        return "Calculating expression cannot be empty"

    # Supported basic operations
    operators = {
        ast.Add: operator.add,      # +
        ast.Sub: operator.sub,      # -
        ast.Mult: operator.mul,     # *
        ast.Div: operator.truediv,  # /
    }

    # Supported basic functions
    functions = {
        'sqrt': math.sqrt,
        'pi': math.pi,
    }

    try:
        node = ast.parse(expression, mode='eval')
        result = _eval_node(node.body, operators, functions)
        return str(result)
    except:
        return "Calculating failed, please check the expression format"

def _eval_node(node, operators, functions):
    """Simplified expression for value"""
    if isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.BinOp):
        left = _eval_node(node.left, operators, functions)
        right = _eval_node(node.right, operators, functions)
        op = operators.get(type(node.op))
        return op(left, right)
    elif isinstance(node, ast.Call):
        func_name = node.func.id
        if func_name in functions:
            args = [_eval_node(arg, operators, functions) for arg in node.args]
            return functions[func_name](%2Aargs)
    elif isinstance(node, ast.Name):
        if node.id in functions:
            return functions[node.id]

def create_calculator_registry():
    """Create a tool registration form containing calculators"""
    registry = ToolRegistry()

    # Register Calculator Functions
    registry.register_function(
        name="my_calculator",
        description="Simple mathematical computing tool to support basic operations (+,-,*,/) and sqrt functions",
        func=my_calculate
    )

    return registry
```

The tool supports not only the four basic operations, but also the usual mathematical functions and constants, which meet most of the computational scenes. You can also expand the file and create a more complete computational function. We provide a test file.`test_my_calculator.py`Helps you verify that the function:

```python
# test_my_calculator.py
from dotenv import load_dotenv
from my_calculator_tool import create_calculator_registry

# Loading Environment Variables
load_dotenv()

def test_calculator_tool():
    """Test Custom Calculator Tool"""

    # Creates a register containing calculators
    registry = create_calculator_registry()

    print("Test Custom Calculator Tool\n")

    # Simple test example
    test_cases = [
        "2 + 3",           # Basic addition
        "10 - 4",          # Basic subtraction
        "5 * 6",           # Basic Multiplication
        "15 / 3",          # Basic division
        "sqrt(16)",        # Square root
    ]

    for i, expression in enumerate(test_cases, 1):
        print(f"Test {i}: {expression}")
        result = registry.execute_tool("my_calculator", expression)
        print(f"Results: {result}\n")

def test_with_simple_agent():
    """Test integration with Simpson"""
    from hello_agents import HelloAgentsLLM

    # Create LLM client
    llm = HelloAgentsLLM()

    # Creates a register containing calculators
    registry = create_calculator_registry()

    print("⁇  Integration test with SimpleAgent:")

    # Simulation of the SimpleAgent tool scene
    user_question = "Please help me calculate sqrt(16) + 2 *3"

    print(f"User questions: {user_question}")

    # Calculate using tools
    calc_result = registry.execute_tool("my_calculator", "sqrt(16) + 2 * 3")
    print(f"Calculated: {calc_result}")

    # Build final answer
    final_messages = [
        {"role": "user", "content": f"And the result is... {calc_result}, please answer the user's question in the natural language:{user_question}"}
    ]

    print("\n@SimpleAgent's response:")
    response = llm.think(final_messages)
    for chunk in response:
        print(chunk, end="", flush=True)
    print("\n")

if __name__ == "__main__":
    test_calculator_tool()
    test_with_simple_agent()
```

Through this case of a simplified mathematical computing tool, we learned how to develop a self-defined tool quickly: to create a simple computing function that is registered through Tool Registry and then integrated with Simpson. For more intuitive observations, figure 7.1 is provided here, which clearly understands the logic of the operation of codes.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/7-figures/01.png" alt="" width="90%"/>
  <p>Figure 7.1 SimpleAgent Workstream based on Helloagents</p>
</div>

### 7.5.3 Multi-source search tool

In practical applications, we often need to integrate multiple external services to provide more powerful functions. A search tool is a typical example of how multiple search engines can provide more complete and accurate information. In chapter I, we use a Tavily search API, and in chapter IV, we use a SerpApi search API. So this time we use these two APIs to create a multi-source search function. If the python does not have the corresponding python, it can run the following script:

```bash
pip install "hello-agents[search]==0.1.1"
```

(1) Unified interface design for search tools

The SearichTool set up within the framework of HelloAgents shows how to design an advanced multi-source search tool:

````python
class SearchTool(Tool):
    """
    Smart Mixed Search Tool

    Support multiple search engine backends, smartly select the best search source:
    1. Mixed Mode (hybrid) - Smart selectionTAVILYorSERPAPI
    2. Tavily API (tavily) - ProfessionalAISearch
    3. SerpApi (serpapi) - TraditionalGoogleSearch
    """

    def __init__(self, backend: str = "hybrid", tavily_key: Optional[str] = None, serpapi_key: Optional[str] = None):
        super().__init__(
            name="search",
            description="A smart web search engine. Supports hybrid search patterns, and automatically selects the best search source."
        )
        self.backend = backend
        self.tavily_key = tavily_key or os.getenv("TAVILY_API_KEY")
        self.serpapi_key = serpapi_key or os.getenv("SERPAPI_API_KEY")
        self.available_backends = []
        self._setup_backends()
````
The core idea of this design is to automatically select the best search backend based on the available API keys and dependencies.

(2) Integration policy for TAVILY and SERPAPI search sources

The frame achieves the smart back-end selection logic:

````python
def _search_hybrid(self, query: str) -> str:
    """Mixed Search - Smartly Select Best Search Source"""
    # Priority is given to Tavily (AI-optimised search)
    if "tavily" in self.available_backends:
        try:
            return self._search_tavily(query)
        except Exception as e:
            print(f"⁇  Tavily search failed: {e}")
            # If Tavily fails, try SerpApi.
            if "serpapi" in self.available_backends:
                print("Switch to SerpApi for search")
                return self._search_serpapi(query)

    # Use SerpApi if Tavily is not available
    elif "serpapi" in self.available_backends:
        try:
            return self._search_serpapi(query)
        except Exception as e:
            print(f"⁇  SerpApi search failed: {e}")

    # If not available, hint users to configure API
    return "⁇  There is no available search source, please configure TAVILY_API_KEY or SERPAPI_API_KEY environment variable"
````
This design embodies the core idea of a high-availability system: through a downgrading mechanism, the system can gradually downgrade from the best search sources to the available options. When all search sources are not available, the user is given a clear indication of the correct API key configuration.

(3) Harmonization of the format of search results

The results of the different search engines are in different formats, and the framework is handled through a uniform format:

````python
def _search_tavily(self, query: str) -> str:
    """Search with Tavily"""
    response = self.tavily_client.search(
        query=query,
        search_depth="basic",
        include_answer=True,
        max_results=3
    )

    result = f"⁇ Tavily AI search results:{response.get('answer', 'No direct answer found')}\n\n"

    for i, item in enumerate(response.get('results', [])[:3], 1):
        result += f"[{i}] {item.get('title', '')}\n"
        result += f"    {item.get('content', '')[:200]}...\n"
        result += f"    Source: {item.get('url', '')}\n\n"

    return result
````

Based on the framework's design, we can create our own advanced search tools. This time we can use a type of approach to show different ways of doing things.`my_advanced_search.py`:

```python
# my_advanced_search.py
import os
from typing import Optional, List, Dict, Any
from hello_agents import ToolRegistry

class MyAdvancedSearchTool:
    """
    Customise Advanced Search Tool Category
    Design mode showing multi-source integration and smart selection
    """

    def __init__(self):
        self.name = "my_advanced_search"
        self.description = "Smart search tool to support multiple search sources and automatically select the best result"
        self.search_sources = []
        self._setup_search_sources()

    def _setup_search_sources(self):
        """Set available search sources"""
        # Check for Tavily usability
        if os.getenv("TAVILY_API_KEY"):
            try:
                from tavily import TavilyClient
                self.tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
                self.search_sources.append("tavily")
                print("Tavily search source enabled")
            except ImportError:
                print("⁇  Tavily library not installed")

        # Check the availability of SerpApi
        if os.getenv("SERPAPI_API_KEY"):
            try:
                import serpapi
                self.search_sources.append("serpapi")
                print("⁇ SerpApi search source enabled")
            except ImportError:
                print("⁇  SerpApi library not installed")

        if self.search_sources:
            print(f"⁇  Available search source: {', '.join(self.search_sources)}")
        else:
            print("⁇  There is no available search source, configure API keys")

    def search(self, query: str) -> str:
        """Do Smart Search"""
        if not query.strip():
            return "⁇  Error: search query cannot be empty"

        # Check for available search sources
        if not self.search_sources:
            return """❌ No search source available, please configure belowAPIOne of the keys:

1. Tavily API: Set Environmental Variables TAVILY_API_KEY
   Fetch Address: https://tavily.com/

2. SerpAPI: Set Environmental Variables SERPAPI_API_KEY
   Fetch Address: https://serpapi.com/

Configure and rerun the program."""

        print(f"♪ Start the smart search: ♪ {query}")

        # Try multiple search sources and return the best result
        for source in self.search_sources:
            try:
                if source == "tavily":
                    result = self._search_with_tavily(query)
                    if result and "Not found" not in result:
                        return f"⁇ Tavily AI search results:\n\n{result}"

                elif source == "serpapi":
                    result = self._search_with_serpapi(query)
                    if result and "Not found" not in result:
                        return f"⁇ SerpApi Google search results:\n\n{result}"

            except Exception as e:
                print(f"⚠️ {source} Could not close temporary folder: %s {e}")
                continue

        return "All search sources failed. Check the network connection and API key configuration."

    def _search_with_tavily(self, query: str) -> str:
        """Search with Tavily"""
        response = self.tavily_client.search(query=query, max_results=3)

        if response.get('answer'):
            result = f"*Audience:{response['answer']}\n\n"
        else:
            result = ""

        result += "• Results:\n"
        for i, item in enumerate(response.get('results', [])[:3], 1):
            result += f"[{i}] {item.get('title', '')}\n"
            result += f"    {item.get('content', '')[:150]}...\n\n"

        return result

    def _search_with_serpapi(self, query: str) -> str:
        """Search with SerpApi"""
        import serpapi

        search = serpapi.GoogleSearch({
            "q": query,
            "api_key": os.getenv("SERPAPI_API_KEY"),
            "num": 3
        })

        results = search.get_dict()

        result = "⁇  Google search results:\n"
        if "organic_results" in results:
            for i, res in enumerate(results["organic_results"][:3], 1):
                result += f"[{i}] {res.get('title', '')}\n"
                result += f"    {res.get('snippet', '')}\n\n"

        return result

def create_advanced_search_registry():
    """Create a registration form with advanced search tools"""
    registry = ToolRegistry()

    # Create example of a search tool
    search_tool = MyAdvancedSearchTool()

    # Register the search tool method as function
    registry.register_function(
        name="advanced_search",
        description="Advanced search tool to integrate multiple sources of Tavily and SerpaPI and provide more comprehensive search results",
        func=search_tool.search
    )

    return registry
```

And then we can test the tools we've developed and create them.`test_advanced_search.py`:

```python
# test_advanced_search.py
from dotenv import load_dotenv
from my_advanced_search import create_advanced_search_registry, MyAdvancedSearchTool

# Loading Environment Variables
load_dotenv()

def test_advanced_search():
    """Test Advanced Search Tool"""

    # Create a registration form with advanced search tools
    registry = create_advanced_search_registry()

    print("⁇  Test advanced search tool\n")

    # Test Query
    test_queries = [
        "History of Python programming language",
        "Recent developments in artificial intelligence",
        "Trends in science and technology in 2024"
    ]

    for i, query in enumerate(test_queries, 1):
        print(f"Test {i}: {query}")
        result = registry.execute_tool("advanced_search", query)
        print(f"Results: {result}\n")
        print("-" * 60 + "\n")

def test_api_configuration():
    """Test API configuration check"""
    print("Test API configuration check:")

    # Create instance of a search tool directly
    search_tool = MyAdvancedSearchTool()

    # If no API is configured, a configuration hint is shown
    result = search_tool.search("Machine learning algorithms")
    print(f"Search results: {result}")

def test_with_agent():
    """Test integration with Agent"""
    print("\n⁇  Integration test with Agent:")
    print("Advanced search tool is ready for integration with Agent")

    # Show Tool Description
    registry = create_advanced_search_registry()
    tools_desc = registry.get_tools_description()
    print(f"Tool description:\n{tools_desc}")

if __name__ == "__main__":
    test_advanced_search()
    test_api_configuration()
    test_with_agent()
```

Through the design practice of this advanced search tool, we have learned how to use a class approach to construct complex tool systems. The class approach is more appropriate than a function approach to tools that require maintenance status (e.g., API client, configuration information).

### 7.5.4 Advanced features of tool systems

After mastering the foundation of tool development and multi-source integration, we explore the advanced features of the tool system. These features allow the tool system to operate steadily in complex production environments and provide Agent with a stronger capability.

(1) Tool chain call mechanism

In practical applications, Agent often needs to combine multiple tools to perform complex tasks. We can design a tool chain manager to support this scenario, drawing on the concept of the figure mentioned in chapter VI:

```python
# tool_chain_manager.py
from typing import List, Dict, Any, Optional
from hello_agents import ToolRegistry

class ToolChain:
    """Tool Chain - Support sequence of multiple tools"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.steps: List[Dict[str, Any]] = []

    def add_step(self, tool_name: str, input_template: str, output_key: str = None):
        """
        Add Tool Execution Step

        Args:
            tool_name: Tool Name
            input_template: Enter a template to support the replacement of variables
            output_key: Keyname for output result, for subsequent step reference
        """
        self.steps.append({
            "tool_name": tool_name,
            "input_template": input_template,
            "output_key": output_key or f"step_{len(self.steps)}_result"
        })

    def execute(self, registry: ToolRegistry, initial_input: str, context: Dict[str, Any] = None) -> str:
        """Implementation tool chain"""
        context = context or {}
        context["input"] = initial_input

        print(f"♪ Start the tool chain: {self.name}")

        for i, step in enumerate(self.steps, 1):
            tool_name = step["tool_name"]
            input_template = step["input_template"]
            output_key = step["output_key"]

            # Replace Variables in Template
            try:
                tool_input = input_template.format(**context)
            except KeyError as e:
                return f"⁇  Tool chain execution failed: template variable {e} Not found"

            print(f"  Steps {i}: Use {tool_name} Handle '{tool_input[:50]}...'")

            # Implementation tool
            result = registry.execute_tool(tool_name, tool_input)
            context[output_key] = result

            print(f"  Steps {i} Completed, result length: {len(result)} Character")

        # Return to the result of the last step
        final_result = context[self.steps[-1]["output_key"]]
        print(f"⁇  Tool Chain '{self.name}Implementation complete")
        return final_result

class ToolChainManager:
    """Tool Chain Manager"""

    def __init__(self, registry: ToolRegistry):
        self.registry = registry
        self.chains: Dict[str, ToolChain] = {}

    def register_chain(self, chain: ToolChain):
        """Register Tool Chain"""
        self.chains[chain.name] = chain
        print(f"⁇  Tool Chain '{chain.name}\" Registered")

    def execute_chain(self, chain_name: str, input_data: str, context: Dict[str, Any] = None) -> str:
        """Execute specified tool chain"""
        if chain_name not in self.chains:
            return f"⁇  Tool Chain '{chain_name}'Not exists."

        chain = self.chains[chain_name]
        return chain.execute(self.registry, input_data, context)

    def list_chains(self) -> List[str]:
        """List all tool chains"""
        return list(self.chains.keys())

# Use Example
def create_research_chain() -> ToolChain:
    """Create a research tool chain: Search - > Calculator - > Summary"""
    chain = ToolChain(
        name="research_and_calculate",
        description="Search for information and calculate it"
    )

    # Step 1: Search for information
    chain.add_step(
        tool_name="search",
        input_template="{input}",
        output_key="search_result"
    )

    # Step 2: Calculation based on search results (if required)
    chain.add_step(
        tool_name="my_calculator",
        input_template="Calculate the values based on the following information:{search_result}",
        output_key="calculation_result"
    )

    return chain
```

(2) Implementation support for the stagger tool

For time-consuming tool operations, we can provide step-by-step implementation support:

```python
# async_tool_executor.py
import asyncio
import concurrent.futures
from typing import Dict, Any, List, Callable
from hello_agents import ToolRegistry

class AsyncToolExecutor:
    """Step Tool Executor"""

    def __init__(self, registry: ToolRegistry, max_workers: int = 4):
        self.registry = registry
        self.executor = concurrent.futures.ThreadPoolExecutor(max_workers=max_workers)

    async def execute_tool_async(self, tool_name: str, input_data: str) -> str:
        """Stepping to execute a single tool"""
        loop = asyncio.get_event_loop()

        def _execute():
            return self.registry.execute_tool(tool_name, input_data)

        result = await loop.run_in_executor(self.executor, _execute)
        return result

    async def execute_tools_parallel(self, tasks: List[Dict[str, str]]) -> List[str]:
        """Multiple tools implemented in parallel"""
        print(f"♪ Let's start in parallel ♪ {len(tasks)} Tool Tasks")

        # Create a different task
        async_tasks = []
        for task in tasks:
            tool_name = task["tool_name"]
            input_data = task["input_data"]
            async_task = self.execute_tool_async(tool_name, input_data)
            async_tasks.append(async_task)

        # Waiting for all tasks to be completed
        results = await asyncio.gather(*async_tasks)

        print(f"All tool assignments completed")
        return results

    def __del__(self):
        """Cleaning up resources"""
        if hasattr(self, 'executor'):
            self.executor.shutdown(wait=True)

# Use Example
async def test_parallel_execution():
    """Test parallel tool execution"""
    from hello_agents import ToolRegistry

    registry = ToolRegistry()
    # Assuming that search and computation tools have been registered

    executor = AsyncToolExecutor(registry)

    # Defining parallel tasks
    tasks = [
        {"tool_name": "search", "input_data": "Python Programming"},
        {"tool_name": "search", "input_data": "Machine Learning"},
        {"tool_name": "my_calculator", "input_data": "2 + 2"},
        {"tool_name": "my_calculator", "input_data": "sqrt(16)"},
    ]

    # Parallel implementation
    results = await executor.execute_tools_parallel(tasks)

    for i, result in enumerate(results):
        print(f"Tasks {i+1} Results: {result[:100]}...")
```

Based on the above design and experience, we can draw up the core concept of tool system development: at the design level, each tool should follow the principle of single responsibility, focus on specific functions while maintaining interface uniformity, and use as a basic requirement good abnormality processing and security priority input validation. In performance optimization, we use step-by-step execution to improve and process capacity, while rationally managing external connectivity and system resources.



## 7.6 Summary of this chapter

Before proceeding to a formal summary, we would like to share with you the good news that all the methods and functions of this chapter have been fully tested in the GitHub warehouse.[This link.](https://github.com/datawhalechina/hello-agents/tree/main/code/chapter7)View and run these test codes. The directory contains four Agent models of demonstration, tool system integration tests, examples of advanced functionality use, and interactive Agent experience. These test cases are valuable references if you want to verify whether you are doing it correctly or to gain insight into how the framework is actually being used.

Looking back at this chapter, we have accomplished a challenging task: to build a foundational framework of agents — HelloAgents. The process has always been guided by the core principles of "segregation, single responsibility, one interface."

In practical terms, we have achieved four classic Agent paradigms once again. From the SimpleAgent basic dialogue model, to a combination of reactAgent's reasoning and action; from self-reflection and iterative optimization of reflectionAgent, to the plan and gradual implementation of PlanAndSolveAgent.

More importantly, the construction of Chapter VII is not the end point, but rather provides the necessary technical basis for further learning. At the outset of our design, we took full account of the extension of the follow-up content, leaving the necessary interfaces and extension points for the achievement of high-level functions. Together, the unified LLM interface, the standardized message system, and the tool registration mechanism, constitute a complete technical base. This allows us to learn more readily from the next chapter: the memory of Chapter VIII and the RAG system will be based on this extension of Agent's capacity; the context of Chapter IX will go into the information-processing mechanism that we have already established; and the agent agreement of Chapter X will need to be expanded with new tools.

Next, we'll explore how to add RAG and Memory mechanisms to the framework. Please look forward to chapter VIII!


## Exercises

1. This chapter is built. `HelloAgents` Framework and description"Why do you need to build your own Agent framework?". Please analyze:

   - The four main limitations of the current mainstream framework are mentioned in section 7.1.1.Chapter VI (referenced in the source course)Practical experience with a framework used in the project, or in the actual project, illustrates how these issues affect development efficiency.
   - `HelloAgents` Presented"Everything is a tool."♪ The concept of design, will ♪ `Memory`, `RAG`, `MCP` The modules are abstract tools. What are the advantages of such a design? Are there limitations?
   - What specific improvements have been made by frameworkization compared to chapter IV, which is achieved from zero smart code and the framework of this chapter? What are the design principles that you would give priority to if you were to design a framework?

2. In Section 7.2, we expanded. `HelloAgentsLLM` To support multi-model suppliers and local model calls.

   > <strong>Hint</strong>: It's a practical issue that suggests practicality

   - Refer to the example of section 7.2.1 and try to `HelloAgentsLLM` Add support from a new model provider (e.g.,`Gemini`, `Anthropic`, `Kim`) requires that it be achieved by inheritance and that it be able to automatically detect the provider's environmental variables.
   - The three priority levels of the automatic detection mechanism are described in section 7.2.3. `OPENAI_API_KEY` and `LLM_BASE_URL="http://localhost:11434/v1"`, which provider will the framework eventually choose? Is such a priority design reasonable?
   - Except for what this chapter says. `VLLM` and `Ollama`And... `SGLang` Other local model deployment options. Search and understand first `SGLang` Basic information and characteristics, then comparison `VLLM`, `SGLang` and `Ollama` The three are superior in terms of ease of use, resource consumption, speed of reasoning, precision of reasoning, etc.

3. In Section 7.3, we made it. `Message` Category,`Config` Category and `Agent` Base Category. Please analyse:

   - `Message` Category used `Pydantic` It's... `BaseModel` Data validation. What are the advantages of such a design in practical application?
   - `Agent` We've defined the base category. `run` and `_execute` Two ways, of which `run` It's an open interface.`_execute` It's an abstract approach. What's this design model called? What's the good?
   - Yes. `Config` In the category, we use a single case model. Please explain what is a single case, why a single case is required for configuration management. If not, what is the problem?

4. In Section 7.4, we did four. `Agent` Paradigmization of the paradigm.

   > <strong>Hint</strong>: It's a practical issue that suggests practicality

   - Comparison of chapter IV from zero `ReActAgent` and the framework of this chapter `ReActAgent`Three specific improvements were identified, and how they enhanced the maintenance and scalability of codes.
   - `ReflectionAgent` It's done."Implementation -- reflection -- optimization"Loop. Please expand this realization and add one"Quality rating"Mechanisms: After each reflection, `LLM` The output of the current version will be rated only if the score is below the threshold, otherwise it will be terminated earlier.
   - Please design and realize a new one. `Agent` Parameter `Tree-of-Thought Agent`I'm asking for a succession. `Agent` The base category, which can generate multiple possible paths of thought at each step, and then choose the optimal path to continue.

5. In section 7.5, we have a tool system.

   - `BaseTool` Class defined. `execute` In abstract terms, all tools must achieve this approach. Please explain why all tools need to be integrated. If a tool needs to return multiple values (e.g., search tools return titles, summaries, links), how should it be designed?
   - The tool chain was achieved in section 7.5.3 (see table).`ToolChain`. Please design a practical application scenario, which requires a string of at least three tools and a flowchart of the implementation of the tool chain.
   - Step Tool Executor (Performance)`AsyncToolExecutor`Linepools are used for parallel implementation tools. Please analyse: Under what circumstances can parallel implementation tools lead to enhanced performance?

6. The scalability of the framework is one of the key considerations in the design. You're now expanding it. `HelloAgents` The framework, for which some interesting new functions and features are to be achieved.

   - First of all, `HelloAgents` Add one"Fluid Output"function, make `Agent` Real-time return of intermediate results when generating response (similar) `ChatGPT` The typing effect of the user interface. Please design a scheme for the realization of this function, indicating which categories and methods need to be modified.
   - Add to Frame"Multi-cycle dialogue management"How do you design the functions that will automatically manage the history of dialogue, support the branch of dialogue and backtracking? What new categories are needed? How do you manage existing ones? `Message` System integration?
   - And finally, please... `HelloAgents` Design one."Plugin System"allows third-party developers to expand the framework function by plugins (e.g., by adding new ones) `Agent` Type, new tool type, etc.) without changing the frame core code.
