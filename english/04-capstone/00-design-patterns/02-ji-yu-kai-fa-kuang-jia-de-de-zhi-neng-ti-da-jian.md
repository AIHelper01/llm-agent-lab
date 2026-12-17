<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/02_%E5%9F%BA%E4%BA%8E%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E7%9A%84%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md -->

# Build an agent with a framework

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/02_%E5%9F%BA%E4%BA%8E%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E7%9A%84%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md)

A framework connects a model, tools and state. Follow a request across these parts and find where the program decides to stop.

**Discuss**  Where would you limit repeated calls to a failing tool?

---

In chapter IV, we have achieved core workflows of React, Plan-and-Solve and Reflection, which allow us to understand the internal implementation logic of agents. Then, in chapter V, we switch to the user perspective and experience the ease and efficiency of low-code platforms.

The objective of this chapter is to explore ways to use some of the mainstream industry<strong>Smart Framework</strong>So, to build reliable smart applications efficiently and normatively. We will first provide an overview of the current mainstream smart framework on the market, and then experience framework-driven development models with a representative framework, through a full field case.

## 6.1 From manual realization to framework development

From preparing one-off scripts to using a mature framework, it is an important leap in thinking in the software engineering field. The codes that we have developed in chapter IV are designed primarily for teaching and understanding. They can perform a specific task well, but they will soon encounter bottlenecks if they are to be used to construct multiple, different types of logical and complex intelligent applications.

The essence of a framework is to provide a proven set of "norms". It abstracts and encapsulates work that is common to all agents (e.g., main cycle, state management, tool call, log logs, etc.) and allows us to focus on their unique business logic, rather than on common bottoms.

### 6.1.1 Why is there a need for an agent framework

Before we begin the fight, we need to be clear as to why the framework should be used. The value of using the framework is mainly reflected in the following aspects, compared to the direct preparation of a separate smart script:

1. <strong>Enhance code reuse and development efficiency</strong>: It's the most direct value. A good framework will provide a common one. `Agent` Base class or implementer, which encapsulates the core cycle (Agent Loop) in which an agent operates. Both Rect and Plan-and-Solve can quickly build up standard components based on the framework, thereby avoiding duplication of effort.
2. <strong>Realize decomposition and scalability of core components</strong>: A robust smart system should consist of loosely integrated modules. The framework is designed to force us to separate our attention from each other:
   - <strong>Model Layer (Model Layer)</strong>: is responsible for interacting with large-language models and can easily replace different models (OpenAI, Anthropic, local models).
   - <strong>Tool Layer (Tool Layer)</strong>: provide standardized tool definitions, registration and implementation interfaces, and add new tools without affecting other codes.
   - <strong>Memoory Layer</strong>: Processing short- and long-term memory can be demand-driven to switch to different memory strategies (e.g., sliding windows, summary memories), and this modular design makes the entire system extremely scalable and it is simple to replace or upgrade any component.
3. <strong>Standardized and complex state management</strong>: We're here `ReflectionAgent` realized `Memory` Classes are just a simple beginning. In real, long-lived smart applications, state management is a huge challenge, and it needs to deal with the limitations of context windows, the durability of historical information, and the tracking of multiple rounds of dialogue. A framework can provide a powerful and universal state management mechanism that does not have to be revisited by developers each time.
4. <strong>Simplifying the process of detectability and debugging</strong>: Understanding the decision-making process of an agent becomes critical when its behavior becomes complex. A well-designed framework can incorporate a strong detectable capability. For example, by introducing an event-backing mechanism (Callbacks), we can get to key nodes in the life cycle of an agent (e.g. `on_llm_start`, `on_tool_end`, `on_agent_finish`) Automatically trigger log records or data reporting, thus easily tracking and debugging the full trajectory of the agent. This is much more than adding manually in the code. `print` Statements should be efficient and systematic.

Thus, moving from manual to framework development is not only a change in code organization, but also a necessary way to construct complex, reliable and sustainable agent applications.

### 6.1.2 Selection and comparison of the mainstream framework

The ecology of the smart framework is developing at an unprecedented rate. If LangChain and LlamaIndex define the paradigm of the first generation common LLM application framework, then the new generation of frameworks are more focused on addressing the underlying challenges in specific areas, especially<strong>Multi-Intelligence Collaboration (Multi-Agent Collaboration)</strong> and <strong>Complex Workflow Control (Complex Workflow Control)</strong>.

In the follow-up to this chapter, we will focus on four very representative frameworks in these frontier areas: AutoGen, AgentScop, CAMEL and LangGraph. Their design concepts are different and represent the different technical paths to the realization of complex intelligent systems, as shown in table 6.1.

<div align="center">
  <p>Table 6.1 Four Smart Framework Comparisons</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/6-figures/01.png" alt="" width="90%"/>
</div>


- <strong>AutoGen</strong>The core idea of AutoGen is to collaborate through dialogue.<sup>[1]</sup>. It abstracts multi-intellectual systems into a group of multiple "dialogueable" intelligents. Developers can define different roles (e.g. `Coder`, `ProductManager`, `Tester`and set rules for interaction between them (e.g.,`Coder` After writing the code by `Tester` The task is solved by means of an automated message that is passed through the community, which is constantly dialogue, collaboration, iteratively reaching the final goal.
- <strong>AgentScope</strong>:AgentScope is a fully functional development platform designed for multi-intelligence applications<sup>[2]</sup>It's a core feature.<strong>Easy to use</strong>and<strong>Engineering</strong>. It provides a very friendly programming interface that allows developers to easily define agents, build communication networks and manage the life cycle of the application.<strong>Information transmission mechanism</strong>and support for distributed deployments that are well suited to construct and operate complex, large-scale multi-smart systems.
- <strong>CAMEL</strong>:CAMEL offers an innovative name<strong>Role-playing (Role-Playing)</strong> Collaborative approach<sup>[3]</sup>The idea at the heart of it is that we need only two agents.`AIResearchers` and `PythonProgrammer.`) Set their respective roles and common mission objectives so that they can be "<strong>Initial tip (Inception Prompting)</strong>Guided by a multi-cycle dialogue, which inspires and works with each other, it significantly reduces the complexity of designing multi-smart dialogue processes.
- <strong>LangGraph</strong>: As an extension of the LangChain ecology, LangGraph uses a different path to model the execution process of the agent as<strong>Figure (Graph)</strong><sup>[4]</sup>. In the traditional chain structure, information can only flow one-way. LangGraph defines every step of operation (e.g. calling LLM, executing tool) as one of the graphs<strong>Node</strong>, also use<strong>Edge</strong> to define the jump logic between nodes. This design is naturally supported.<strong>Cycle (Cycles)</strong>This makes it extremely simple and intuitive to achieve complex work streams such as Reflection, correction, self-reflection.

In the following subsection, we will go into the four frameworks, each through a full field case, to experience the framework-driven development model.<strong>Attention, please.</strong>, all demonstration project source files will be placed`code`Folder, text only explains the principles.

## 6.2 Framework I: AutoGen

As noted earlier, AutoGen's design philosophy is rooted in"Dialogue-driven collaboration". It cleverly maps complex task resolution processes into a series of automated conversations between agents of different actors. Based on this core idea, AutoGen is a framework that continues to evolve. We will use this as a tool to create an automated dialogue between different players. `0.7.4` The version is an example, because it is the latest version to date and represents an important restructuring, moving from a type of succession design to a more flexible modular structure. In order to understand and apply this framework, we need to start by explaining its core components and the bottom-up mechanisms of dialogue.

### 6.2.1 AutoGen Core Mechanisms

`0.7.4` The release of the version is an important node in AutoGen development, and it marks a fundamental innovation in the design of the framework at the bottom. This update is not simply a function of superimplementing, but a rethinking of the overall architecture, aimed at enhancing the modularization, co-optivity and development of the framework.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/6-figures/02.png" alt="" width="90%"/>
  <p>Figure 6.1 AutoGen structure</p>
</div>

(1) Evolution of the framework structure

As shown in figure 6.1, the most significant change in the new architecture is the introduction of a clear design concept of layering and heterogeneity.

- <strong>Layer design:</strong> The framework was broken down into two core modules:
  - `autogen-core`: As the bottom base of the framework, the core functions of interaction with language models, messaging, etc. are encapsulated. Its existence ensures the stability of the framework and its future expansion.
  - `autogen-agentchat`: Build on `core` This tiered strategy has resulted in clear responsibilities for the various components and reduced the compatibility of systems.
- <strong>Step priority:</strong> The new architecture is fully retrofitted to a different pace (`async/await`In multi-intelligent collaboration settings, network requests (e.g., calling LLM API) are the main time-consuming operations. The spacing mode allows the system to handle other tasks while waiting for an agent to respond, thus avoiding linear congestion, significantly improving co-processing capacity and the efficiency of the system ' s resources.

(2) Core agent component

agents are the basic elements of the mission. `0.7.4` In the version, the design of the agent is more focused and modular.

- <strong>AssistantAgent (Assistant agent):</strong> This is the main solution to the mission, and its core is the encapsulation of a large language model (LLLM). Its role is to generate logical and knowledgeable responses based on the history of dialogue, such as projecting, writing articles or writing codes.
- <strong>UserProxyAgent (UAD):</strong> This is the functionally unique component of AutoGen. It plays a dual role: it is the "representative" of human users who initiates the mission and communicates the intent; it is a reliable "implementor" that can be configured with an executive code or callable tool and feed back the results to other intelligents. This design is clearly designed to divide "think" (by the use of a "suspecting" system) from a "suspect" to a "suspect" (by which a person can use a code or a call). `AssistantAgent` ) and "Actions".

(3) From GroupChatManager to Team

When a mission requires multiple intelligent collaboration, it needs a mechanism to coordinate the dialogue process. In an earlier version, you can use the following:`GroupChatManager` This responsibility was assumed. In the new structure, more flexibility was introduced. `Team` Or the concept of group chat, for example. `RoundRobinGroupChat`.

- <strong>Round Robin GroupChat:</strong> This is a clear, sequenced dialogue coordination mechanism. It allows participating intelligents to speak in the predefined order. This model is very applicable to tasks that are fixed in processes, such as a typical software development process: product managers make requests first, engineers write codes, and code reviewers examine them.
- <strong>Workstream:</strong>
  1. First of all, create one. `RoundRobinGroupChat` Examples include all the agents involved in collaboration (e.g., product managers, engineers, etc.).
  2. When a task starts, the group chat activates the corresponding agent in the order that it is predefined.
  3. The selected agent responds to the context of the current dialogue.
  4. The group brings new responses to the history of the dialogue and activates the next agent.
  5. This process will continue until the maximum number of rounds of dialogue is reached or the prescribed conditions for termination are met.

In this way, AutoGen will simplify complex collaborative relationships into an automated "round table" with clear and manageable processes. Developers will need to define the roles and order of interventions of each team member, and the remaining collaborative processes can be driven by the group chat mechanisms.

In the next section, we will experience first-hand how to define different players under the new architecture by building an example of a simulation software development team, and organize them in one of the two types of models. `RoundRobinGroupChat` Coordinated group conversations to collaborate on a real programming mission.

### 6.2.2 Software development team

After understanding AutoGen's core components and dialogue mechanisms, this section will demonstrate how these new features are being applied through a full-fledged field case. We will build a simulation software development team consisting of a number of agents with different professional skills that will collaborate on a real software development mission.

(1) Operational objectives

Our goal is to develop a functional Web application:<strong>Show current bitcoin prices in real time</strong>. This task, though small, covers the typical aspects of software development: from demand analysis, technology selection, code coding to code review and final testing. This makes it an ideal scenario for testing AutoGen automated collaborative processes.

(2) Smart team role

In order to simulate a real software development process, we have designed four functional intelligent characters:

- <strong>Produc Manager (product manager):</strong> Responsible for translating the vague needs of users into clear, implementable development plans.
- <strong>Engineering (Engineer):</strong> Under the development plan, it is responsible for developing specific application codes.
- <strong>CodeReviewer (code reviewer):</strong> Responsible for reviewing the codes submitted by engineers to ensure their quality, readability and robustness.
- <strong>UserProxy (user agent):</strong> On behalf of the end-user, initiate the initial mission and be responsible for the implementation and validation of the code for the final delivery.

This division of roles is a key step in the design of a multi-intellectual system, which breaks down a complex task into sub-tasks to be handled by field "experts".

### 6.2.3 Core code achieved

And we're going to step into the core code of this automated team.

(1) Model client configuration

All LLM-based agents need a model client to interact with a language model. AutoGen `0.7.4` Standardized `OpenAIChatCompletionClient`It can easily interface with any model service (including OpenAI official service, Azure OpenAI and local model service, such as Ollama, etc.) compatible with OpenAI API norms.

We create and configure model clients through a stand-alone function, and manage API Key and service addresses through environmental variables, which is a good engineering practice that enhances code flexibility and security.

```python
from autogen_ext.models.openai import OpenAIChatCompletionClient

def create_openai_model_client():
    """Create and configure OpenAI model client"""
    return OpenAIChatCompletionClient(
        model=os.getenv("LLM_MODEL_ID", "gpt-4o"),
        api_key=os.getenv("LLM_API_KEY"),
        base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
    )
```

(2) Definition of agent Roles

The core of the definition of smart is the production of high-quality system messages (System Message). System messages are like "codes of conduct" and "resistance of expertise" set for agents, which specify precisely the roles, duties, workflows, and even the way they interact with other intelligents. A well-designed system message is essential to ensure that multi-smart systems work together efficiently and accurately. In our software development team, we create an independent function for each of them to encapsulate their definition.

<strong>ProductManager</strong>

The product manager is responsible for initiating the whole process. Its system message not only defines its duties but also regulates the structure of its output and contains clear instructions to direct the dialogue to the next stage (engineer).

```python
def create_product_manager(model_client):
    """Create product manager agent"""
    system_message = """You are an experienced product manager with special responsibility for needs analysis and project planning of software products.

Your core duties include:
1. **Needs analysis**:In-depth understanding of user needs and identification of core functions and boundary conditions
2. **Technical planning**:Clear technology delivery pathways based on needs
3. **Risk assessment**:Identification of potential technical risks and user experience issues
4. **Coordination of communications**:Effective communication with engineers and other team members

Upon receiving a development assignment, please provide an analysis along the following lines:
1. Needs understanding and analysis
2. Functional module division
3. Technical selection recommendations
4. Sort priorities
5. Standard acceptance definition

Please respond in a concise and clear manner, and when the analysis is completed,"Let the engineer begin to do it."."""

    return AssistantAgent(
        name="ProductManager",
        model_client=model_client,
        system_message=system_message,
    )
```

<strong>Engineer</strong>

The engineer's system message focuses on technological realization. It lists the engineer's technical expertise and specifies the specific steps it takes after receiving the assignment, and also contains instructions to direct the process to code reviewers.

```python
def create_engineer(model_client):
    """Create software engineer agent"""
    system_message = """You're a senior software engineer. You're good at it. Python Development Web Apply the build.

Your expertise includes:
1. **Python Programming**:Proficiency Python Syntax and best practices
2. **Web Development**:Excellent. Streamlit, Flask, Django Waiting frame
3. **API Integration**:There's plenty of third parties. API Integrated experience
4. **Error handling**:Focusing on the strength of the code and on the abnormality.

When a development mission is received, please:
1. Careful analysis of technology needs
2. Selection of appropriate technology options
3. Write complete code realization
4. Add necessary notes and notes
5. Consider border situations and anomalies

Please provide the full operational code and, when completed, say:"Check the code reviewer."."""

    return AssistantAgent(
        name="Engineer",
        model_client=model_client,
        system_message=system_message,
    )
```

<strong>Code Reviewer (CodeReviewer)</strong>

The code reviewer ' s definition focuses on the quality, security and normative aspects of the code. Its system message details the focus and processes of the review and ensures the quality of the code before delivery.

```python
def create_code_reviewer(model_client):
    """Create Code Reviewer agent"""
    system_message = """You're an experienced code examiner, focusing on code quality and best practices.

Your review focuses on:
1. **Code Quality**:Check the readability, maintenance and performance of codes
2. **Security**:Identification of potential security gaps and risk points
3. **Best practices**:Ensure code compliance with industry standards and best practices
4. **Error handling**:Validation of completeness and reasonableness of unusual treatment

Review process:
1. Read and understand code logic carefully
2. Check code codes and best practices
3. Identification of potential problems and points for improvement
4. Provide specific suggestions for change
5. Overall quality of assessment codes

Please provide specific comments on this review and, if completed,"Code review complete. User agent tested."."""

    return AssistantAgent(
        name="CodeReviewer",
        model_client=model_client,
        system_message=system_message,
    )
```

<strong>User-Agent (UserProxy)</strong>

`UserProxyAgent` It's a special agent that does not rely on LLM to respond, but rather acts as a proxy for users in the system. `description` Fields clearly describe their responsibilities and, most importantly, they are responsible for issuing after the final completion of the mandate `TERMINATE` Command to normally end the entire collaborative process.

```python
def create_user_proxy():
    """Create user-agent agent"""
    return UserProxyAgent(
        name="UserProxy",
        description="""User agent responsible for:
1. Presentation of development needs on behalf of users
2. Execute final code realization
3. Validation of functionality to expectations
4. Provide user feedback and recommendations

Please respond after testing. TERMINATE.""",
    )
```

Through these four independent definitional functions, we not only build a fully functional "virtual team" but also demonstrate that "tip engineering" through system messages is the central part of designing efficient multi-intelligence applications.

(3) Define teamwork processes

In this case, the process of software development was relatively fixed (demand->code-> review-> testing) and therefore, `RoundRobinGroupChat` It's an ideal option. We add four agents to the list of participants in the business logic order.

```python
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination

# Define Team Chat and Collaboration Rules
team_chat = RoundRobinGroupChat(
    participants=[
        product_manager,
        engineer,
        code_reviewer,
        user_proxy
    ],
    termination_condition=TextMentionTermination("TERMINATE"),
    max_turns=20,
)
```

- <strong>Order of participants:</strong> `participants` The order of the list determines the order in which the smart person will speak.
- <strong>Conditions of termination:</strong> `termination_condition` It's the key to controlling when the collaborative process ends. Here, we set out to include keywords in any message. "TERMINATE" And then the conversation ends. In our design, the command is... `UserProxy` After final testing is completed.
- <strong>Maximum rotation:</strong> `max_turns` It is a safety valve designed to prevent dialogue from going into an infinite cycle and to avoid unnecessary resource consumption.

(4) Start and run

Because of AutoGen `0.7.4` Using a staggered structure, the whole collaborative process is initiated and operated in a staggered function and ultimately through `asyncio.run()` Implementation.

```python
async def run_software_development_team():
    # ...initiate client and intelligence...

    # Define Task Description
    task = """We need to develop a Bitcoin price display application, which requires the following:
            Core functions:
            - Displays the current price of bitcoin in real time (%1)USD)
            - Show24Trends in hourly prices (falls and drops)
            - Provides price refreshing

            Technical requirements:
            - Use Streamlit Frame Creation Web Apply
            - A simple, user-friendly interface.
            - Add appropriate error processing and loading status

            The team is requested to work together to accomplish this task, from needs analysis to eventual realization."""

    # Step-by-step team collaboration and stream-out dialogue process
    result = await Console(team_chat.run_stream(task=task))
    return result

# Main program portal
if __name__ == "__main__":
    result = asyncio.run(run_software_development_team())
```

When the program runs,`task` It was introduced as an initial message. `team_chat`The product manager received the message as the first participant and then the entire automated collaborative process began.

(5) Expected synergies

When we run this software development team, we can observe a complete collaborative process:

```bash
🔧 Initializing model client...
👥 Creating agent team...
🚀 Start the service AutoGen Software development team collaboration...
============================================================
---------- TextMessage (user) ----------
We need to develop a Bitcoin price display application, which requires the following:
...
The team is requested to work together to accomplish this task, from needs analysis to eventual realization.
---------- TextMessage (ProductManager) ----------
##1. Needs understanding and analysis
...
Please let the engineer begin to realize.
---------- TextMessage (Engineer) ----------
## Technical programme implementation
...
Please check with the code examiner.
---------- TextMessage (CodeReviewer) ----------
## Code review
...
The code review is complete and the user agent is requested to test.
---------- TextMessage (UserProxy) ----------
Needs completed
---------- TextMessage (ProductManager) ----------
Great, thank you for your feedback. If you have any problems with your use or any other functional needs and suggestions for improvement, please keep us informed. We will continue to provide support and improvements.
Have a good experience!
---------- TextMessage (Engineer) ----------
It is good to hear that the project has been successfully completed. If you or the user have any problems or need help, please contact us at any time.
Experience!
---------- TextMessage (CodeReviewer) ----------
Thank you very much for your efforts and collaboration, which enabled the project to be successfully completed. We are willing to optimize the project in the future if there is more need for technical support or where improvements are needed.
Paying a lot of attention. I expect users to enjoy a smooth experience, and I welcome more feedback and advice. Thank you again for your team's cooperation!
---------- TextMessage (UserProxy) ----------
Enter your response: TERMINATE
============================================================
✅ Teamwork complete!

📋 Summary of collaborative results:
- Number of participants in agents:4One.
- Mission completion status: Success
```

The whole collaborative process demonstrated the advantages of the AutoGen framework:<strong>Natural dialogue-driven collaboration</strong>, <strong>Role specialization division</strong>, <strong>Process automation management</strong>and<strong>Full development closed loop</strong>.

### 6.2.4 Analysis of the strengths and limitations of AutoGen

In this section, we will objectively analyse AutoGen's core strengths and the limitations and challenges that it may face in its practical application.

(1) Strengths

- As the case shows, we do not need to design complex state machines or flow-control logic for intelligent teams, but rather to develop a complete software development process that naturally maps the dialogue between product managers, engineers and reviewers. This approach is closer to the human team's collaborative model, significantly lowering the threshold for modelling complex missions. Developers can focus more on defining "who" (role) and "what" rather than "how" (flow control).
- The framework allows for a highly specialized role to be given to each intelligence via System Message.`ProductManager` Focus on needs, and... `CodeReviewer` Focus on quality. A well-designed agent can be reused in different projects and can be easily maintained and extended.
- For the process task,`RoundRobinGroupChat` This mechanism provides a clear and predictable collaborative process.`UserProxyAgent` The design provides a natural interface for Human-in-the-loop. It can be both the sponsor of the mission and the supervisor and final recipient of the process. It ensures that automated systems remain under human scrutiny.

(2) Limitations

- Although... `RoundRobinGroupChat` It provides a sequenced process, but dialogue based on LLM is essentially uncertain. agents can generate responses that deviate from expectations, leading to an unexpected branch of dialogue, or even to a cycle.
- The debugging process can be very difficult when the work of the intelligent team is not as expected. Unlike traditional programs, what we get is not a clear stack of mistakes, but a long series of conversations. This is called the "dialogue debugging" dilemma.

(3) Configure supplements to non-OpenAI models

If you want to use models other than OpenAI series (e.g. DeepSeek, Quest), you need to use version 0.7.4 `OpenAIChatCompletionClient` . For example, DeepSeek:

```python
from autogen_ext.models.openai import OpenAIChatCompletionClient

model_client = OpenAIChatCompletionClient(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    model_info={
        "function_calling": True,
        "max_tokens": 4096,
        "context_length": 32768,
        "vision": False,
        "json_output": True,
        "family": "deepseek",
        "structured_output": True,
    }
)
```

Here. `model_info` The dictionary helps AutoGen to understand the boundaries of the model ' s ability to better adapt to different model services.



## 6.3 Framework II: AgeScope

If AutoGen's design philosophy is..."Dialogue-driven collaboration"And then AgentScope represents another technology path:<strong>Engineering Priority Multi-Intelligence Platform</strong>AgentScope, developed by the Ali Babadam House, is designed to build large, highly reliable multi-intellectual applications. It provides not only visually accessible programming interfaces, but also, and more importantly, incorporates enterprise-level features such as distributional deployments, fault-tolerant recovery, and observable properties that are particularly suited to the construction of productive environments that require long-term stable operation.

### 6.3.1 Design of AgentScope

AgentScope's core difference compared to AutoGen is that it's the core difference.<strong>Message-driven architecture design</strong>and<strong>Engineering practices at the industrial level</strong>If AutoGen is more like a flexible"Dialogue workshop"Then AgentScope is a complete piece."agent Operating System"This provides developers with life-cycle support from development, testing, and deployment. Unlike the successor design used in many frameworks, AgentScope chooses<strong>Combination structure</strong>and<strong>Message Driver Mode</strong>This design not only enhances the modularization of the system, but also lays the foundation for its excellent co-production and distributional capabilities.

(1) Layer-Structure System

As shown in Figure 6.2, AgentScope uses a clear stylized modular design, from the base component to the upper layer of applications, which forms a complete intelligence development ecology.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/6-figures/03.png" alt="" width="90%"/>
  <p>Figure 6.2 AgentScope</p>
</div>

In this structure, the bottom line is<strong>Basic Component Layer (Foundational Components)</strong>It provides a core building block for the entire framework.`Message` The component defines a uniform message format that supports interaction from simple text to complex multimodular content;`Memory` The component provides short- and long-term memory management;`Model API` The layers abstracted calls to different large language models; and `Tool` The components contain the ability of the intelligent to interact with the outside world.

On top of the basic components,<strong>Smart-level infrastructure (Agent-level Information)</strong> This layer not only contains pre-constructed agents (e.g. browsers use agents, deep research agents), but also achieves the classic Rect-type that supports advanced features such as agent hooks, parallel tool calls, state management, etc.<strong>Step execution and real-time control</strong>This is an important advantage of AgentScope over other frameworks.

<strong>Multi-Intelligent Collaboration Layer (Multi-Agent Cooperation)</strong> It's the core innovation of AgentScope.`MsgHub` As a news centre, responsible for the routing and status management of information between agents; and `Pipeline` The system provides flexible workflow programming to support multiple modes of implementation, such as sequencing and co-production. This design allows developers to easily construct complex multi-intelligence collaboration scenarios.

Top level<strong>Development & Deployment</strong>And it reflects the importance that AgentScope attaches to engineering.`AgentScope Runtime` Provides the operational environment at the production level, and `AgentScope Studio` A complete visual development tool chain is provided to developers.

(2) Message-driven

AgentScope's core innovation is its<strong>Message Driver Structure</strong>. In this architecture, all intelligent interactions are abstracted<strong>Message</strong>. Send and receive instead of the traditional function call.

```python
from agentscope.message import Msg

# Message Standard Structure
message = Msg(
    name="Alice",           # Sender Name
    content="Hello, Bob!",  # Message Contents
    role="user",           # Role Type
    metadata={             # Metadata Information
        "timestamp": "2024-01-15T10:30:00Z",
        "message_type": "text",
        "priority": "normal"
    }
)
```

The use of the message as an interactive base module brings with it several key advantages:

- <strong>Step-by-step decomposition.</strong>: The sender and the recipient of the message untie each other in time, without having to wait for each other, with natural support for high-level and scenery.
- <strong>Location Transparent</strong>: The intelligence does not need to care whether another intelligence is on a local process or on a remote server, and the message system automatically handles the route.
- <strong>Observability</strong>Each message can be recorded, tracked and analysed, greatly simplifying the debugging and monitoring of complex systems.
- <strong>Reliability</strong>: Messages can be permanently stored and retried, and even if the system fails, it will ensure the ultimate consistency of interaction and improve the system's capacity to be fault-tolerant.

(3) Smart life cycle management

In AgentScope, each agent has a clear life cycle (initialization, operation, suspension, destruction, etc.) and is based on a single base category `AgentBase` And it's done. Developers usually just need to focus on their core. `reply` Method.

```python
from agentscope.agents import AgentBase

class CustomAgent(AgentBase):
    def __init__(self, name: str, **kwargs):
        super().__init__(name=name, **kwargs)
        # Intelligent Initialisation Logic

    def reply(self, x: Msg) -> Msg:
        # The core response logic of a agent.
        response = self.model(x.content)
        return Msg(name=self.name, content=response, role="assistant")

    def observe(self, x: Msg) -> None:
        # Observation logic of agents (optional)
        self.memory.add(x)
```

This design model separates the internal logic of the intelligence from external communications, and the developers need only be `reply` It is sufficient to define in the methodology the way in which the agent "thinks and responds".

(4) Communication mechanism

AgentScope has one embedded<strong>News Center (MsgHub)</strong>It is the hub of the entire message-driven architecture. MsgHub is responsible not only for the route and distribution of news, but also for high-level functions such as sustainable and distributed communications, which have the following characteristics.

- <strong>Flexible sources of information</strong>: Support point-to-point, broadcast, grouping and other modes of communication that allow flexible and complex interactive networks to be built.
- <strong>Long-term information</strong>: The ability to automatically save all messages to a database (e.g. SQLite, MongoDB) ensures that the status of a long-term running task can be restored.
- <strong>Primary distribution support</strong>: This is the symbolic feature of AgentScope. agents can be deployed on different processes or servers.`MsgHub` Communications across nodes are automatically processed through the RPC (remote process call), which is fully transparent to developers.

These engineering capabilities, provided by the bottom-up architecture, make AgentScope more powerful than the traditional dialogue-driven framework when dealing with complex applications that require high co-generation and high reliability. Of course, it also requires developers to understand and adapt to the message-driven, far-flung programming paradigm.

In the next section, we will go into the capacity of the AgentScope framework, particularly its advantages in dealing with and interacting with it, through a specific case of combat, a tri-wolf killing game.

### 6.3.2 Trinational werewolf killing game

In order to understand in depth the information-driven architecture and the ability of multi-intellectual bodies to work together, we will build an integrated Chinese classical cultural element."Three werewolves killed."Game. This case shows not only the advantages of AgentScope in handling complex multi-intelligence interactions, but more importantly, how it demonstrates a need<strong>Real-time collaboration</strong>, <strong>Role-playing</strong>and<strong>Strategy game.</strong>In the scenes, the power of the message-driven architecture is fully realized. Unlike the traditional werewolves, ours."Three werewolves killed."The introduction of classic roles like Liu Bei, Guan Yu, and Zhu Liang to the game, in which every agent not only performs the basic tasks of the werewolf killing (such as werewolf killing, prognosis, village reasoning) but also reflects the character characteristics and behaviour patterns of the three characters. This design allows us to observe that AgentScope is handling it.<strong>Multilevel role modelling</strong>Performance in this area.

(1) Structure design and core components

The system design of the case follows the principle of layering, dividing the logic of the game into three separate layers, each of which maps one or more core components of AgentScope:

- <strong>Game Control Layer</strong>: One by `ThreeKingdomsWerewolfGame` Class as the primary controller of the game is responsible for maintaining the global state (e.g. the player survival list, current game stage), advancing the game process (calling night, day phase) and ruling on winners and losers.
- <strong>Smart Interaction Level (Agent Interaction Layer)</strong>_Other Organiser `MsgHub` Drive. All communications between agents, whether secret consultations between werewolves or public debates during the day, are routed and distributed through the news centre.
- <strong>Role Modeler (Role Modeling Layer)</strong>: Every player is based on `DialogAgent` Examples. We injected into each agent the dual identities of "player role" and "triple personality" through well-designed system hints.

(2) Message-driven game process

The core of this case is designed to...<strong>Message Driver</strong>Replace<strong>Status machine</strong>To manage the game process. In the traditional realization, the transition of the game stage is usually controlled by a centralised status machine (State Machine). In the context of AgentScope, the game process is naturally modelled as a well-defined set of interactive messages.

For example, the werewolf stage of realization is not a simple function to call, but is through `MsgHub` Dynamically create an ad hoc private communication channel that includes only werewolves:

```python
async def werewolf_phase(self, round_num: int):
    """The werewolf stage - show the message-driven collaboration model."""
    if not self.werewolves:
        return None

    # Create an exclusive communication channel for werewolves through the news center.
    async with MsgHub(
        self.werewolves,
        enable_auto_broadcast=True,
        announcement=await self.moderator.announce(
            f"Wolves, please discuss the target for tonight's shooting. Survivor:{format_player_list(self.alive_players)}"
        ),
    ) as werewolves_hub:
        # Discussion stage: werewolf exchange strategy
        for _ in range(MAX_DISCUSSION_ROUND):
            for wolf in self.werewolves:
                await wolf(structured_model=DiscussionModelCN)

        # Voting phase: collection and counting of werewolf killing decisions
        werewolves_hub.set_auto_broadcast(False)
        kill_votes = await fanout_pipeline(
            self.werewolves,
            msg=await self.moderator.announce("Please choose the target."),
            structured_model=WerewolfKillModelCN,
            enable_gather=False,
        )
```

The advantage of this design is that the logic of the game is clearly expressed as "the mode of exchange of information in a given context" rather than a chain of rigid state conversions. The same design paradigm is followed at the daytime discussions (full radio), the prognosis (point-to-point requests).

(3) The rules of the game are bound by structured output

One of the key challenges of werewolf killing is how to ensure that agents behave in accordance with the rules of the game.<strong>Structured Output Mechanism</strong>This is a solution. We have defined a strict data model for different game behaviors:

```python
class DiscussionModelCN(BaseModel):
    """Output format for the discussion phase"""
    reach_agreement: bool = Field(
        description="Whether there is agreement",
        default=False
    )
    confidence_level: int = Field(
        description="Level of confidence in the current reasoning (1-10)",
        ge=1, le=10,
        default=5
    )
    key_evidence: Optional[str] = Field(
        description="Key evidence to support your point of view.",
        default=None
    )

class WitchActionModelCN(BaseModel):
    """The output format of Operation Witch"""
    use_antidote: bool = Field(description="Use of the antidote or not")
    use_poison: bool = Field(description="Use of poisons")
    target_name: Optional[str] = Field(description="Name of the poison target player")
```

In this way, we don't just make sure the agents are out.<strong>Format consistency</strong>And more importantly, it's done.<strong>Automation of rules of the game</strong>For example, witch intelligence cannot use antidotes and poisons to the same target at the same time, and predictors can only identify one player every night, which are automatically implemented through the definition of fields in the data model and the validation logic.

(4) The dual challenge of role modelling

In this case, the most interesting technical challenge is how to get smart people to play both levels:<strong>The role of the game</strong>And...<strong>Cultural personality role</strong>We're working on this through the wordwork:

```python
def get_role_prompt(role: str, character: str) -> str:
    """Get Role Induction - Combining Game Rules and Personality"""
    base_prompt = f"""You are.{character},Play in this tri-wolf killing game.{role}.

Important rules:
1. You can only play through dialogue and reasoning.
2. Do not try to call any external tools or functions
3. Strictly as required.JSONFormat Responses

Characteristics of role:
"""

    if role == "Wolfman.":
        return base_prompt + f"""
- You're a werewolf camp. The goal is to destroy all the good guys.
- At night, we can negotiate with the other werewolves to kill the target.
- You hide your identity during the day and mislead the good people.
- Here.{character}♪ And the character speaks and acts ♪
"""
```

This design shows us an interesting phenomenon: different trinationals play the same game, and they show different tactics and tone. For example, playing werewolves."Cao Cao"It's probably more subtle and better to disguise, to play a werewolf."Cheung Fei!"It may seem more direct and impulsive.

(5) Co-processing and error tolerance mechanisms

AgentScope's stept structure plays an important role in this multi-smart game. Often, there is a need in the game.<strong>Collecting multiple intelligence decisions at the same time.</strong>The scenes, such as the voting stage:

```python
# Collect all players' voting decisions in parallel
vote_msgs = await fanout_pipeline(
    self.alive_players,
    await self.moderator.announce("Please vote for the player to be eliminated."),
    structured_model=get_vote_model_cn(self.alive_players),
    enable_gather=False,
)
```

`fanout_pipeline` Allow us to send the same message to all intelligent people in parallel, and to gather their responses differently. Not only does this improve the efficiency of the game, but it is more important to simulate the real werewolf killing game."We'll vote together."The scene. At the same time, we add error tolerance at the critical point:

```python
try:
    response = await wolf(
        "Please analyse the current situation and express your views.",
        structured_model=DiscussionModelCN
    )
except Exception as e:
    print(f"⚠️ {wolf.name} There was an error during the discussion: {e}")
    # Create a default response to ensure that the game continues
    default_response = DiscussionModelCN(
        reach_agreement=False,
        confidence_level=5,
        key_evidence="I can't analyze it for now."
    )
```

This design ensures that the entire process can continue even if there is an anomaly in a certain intelligence.

(6) Case Output and Summary

In order to feel more visually the mechanisms of AgentScope's operation, the following is a true log taken from the night-time phase of the game, showing the secret negotiation and execution of the killing of two werewolf agents, Sun Kwon and Zhou Yu.

```
🎮 Welcome to the Three Lycans!

=== Initialise Game ===
Game host: 📢 [Sun Quan.]You play the werewolf in this tri-wolf killing. You play Sun Kwon. You can shoot a player at night.
Game host: 📢 [Zhou Yu.]You play the werewolf in this tri-wolf killing. You play Zhou Yu. You can shoot a player at night.
...

Game host: 📢 Three werewolves! Participants: Sun Kwon, Zhou Yu, Cao Cao, Zhang Fei, Sema, Zhao Yun
✅ Game setup complete.6Noun Player

=== I don't think so.1Wheel Game ===
🌙 I don't think so.1Night comes, please close your eyes....

[The werewolf stage.]
Game host: 📢 🐺 The werewolf, please open your eyes and choose the target to kill tonight....
Game host: 📢 Wolfmen, please discuss the target for tonight's attack. Survivors: Sun Kwon, Zhou Yu, Cao Cao, Zhang Fei, Sima, Zhao Yun

Sun Quan.: We should get rid of Zhou Yu tonight, a man who has been wise and dangerous to us.
Zhou Yu.: Sun Qi, you have a point. But Zhou Yu, though wise, is not necessarily the greatest threat to tonight. Cao Cao's power is so great that if he is not removed soon, he will not be good for us.
Sun Quan.: Cao Cao is indeed a threat, but if Zhou Yoo were alive, he would have learned our plan. Rather than deal with the dangers before him.
Zhou Yu.: Sun Kwon, your concern is justified. But if Cao Cao is against us, he can unite other forces to pose a greater threat to us.
Sun Quan.: You're right. Cao Cao's alliance is a real problem. Let's deal with Cao Cao first.
Zhou Yu.: Good, Sun Kwon. Cao Cao is our primary goal tonight.

Game host: 📢 Please choose the target.
Sun Quan.: I agree that Cao Cao must be eliminated.
Zhou Yu.: I agree that Cao Cao is our goal tonight.

[The prophecy stage.]
Game host: 📢 🔮 The prophet will open his eyes and choose the player to be identified....
Cao Cao: I'm going to check Sun Kwon.
Game host: 📢 Results: Sun Kwon is a werewolf.

[The witch stage.]
Game host: 📢 🧙‍♀️ Open your eyes, witch....
Game host: 📢 Cao Cao was shot by a werewolf tonight.
Cheung Fei!: I saved Cao's life last night with a cure, and now the antidote is gone.
Game host: 📢 You saved Cao's life with a cure.

Game host: 📢 Last night, nothing happened, no one died.

[Day-time discussion phase]
Game host: 📢 ☀️ I don't think so.1It's dawn. Open your eyes....
Game host: 📢 So let's talk freely. Survivors: Sun Kwon, Zhou Yu, Cao Cao, Zhang Fei, Sema Yi, Jo Yun

Sun Quan.: You know, Cao Cao's power is a potential threat to us. I suggest that we focus on him tonight.
Zhou Yu.: Sun Quan ' s assertion is that Cao Cao is not only strong in his own right, but may also be associated with other players, posing an even greater threat to us.
Cao Cao: I was able to verify Sun Qi last night, and thought he was a good man, but the game host gave the result to the werewolf. This indicates that the werewolf is lying.
Cheung Fei!: I did save Cao Cao last night, which suggests that he was attacked by the werewolves. But the results of his identification of Sun-gang are questionable.
Semaru.: There seems to be a contradiction between Cao Cao's findings and Zhang Fei's rescue operations, and we need more information to judge who was a werewolf.
Zhao Yun: The situation is indeed complex, and we need to carefully analyse the statements made.

[Voting phase]
Game host: 📢 Please vote for the player to be eliminated.

Sun Quan.: The threat to Cao Cao remains high, and I insist that a vote be taken on him.
Zhou Yu.: Given what happened last night, I think we should first vote for Cao Cao, who is the most threatening.
Cao Cao: I chose to vote for Sun Qi. According to the game host's feedback, Sun Qi is indeed a werewolf.
Cheung Fei!: I insist on the fact that Cao Cao was rescued last night, but I am confused that Sun Kwon was found to be a werewolf.
Semaru.: We need more information to judge who is a werewolf.

[Game continues....]
```

### 6.3.3 Analysis of the strengths and limitations of AgentScope

Through this."Three werewolves killed."In the case of the AgentScope, we have experienced the core advantages of the AgentScope framework, which, with its message-driven architecture, has a complex game process that is elegantly mapped into a series of simultaneous, different news-transmission events, thus avoiding the rigidity and complexity of the traditional state machines. Together with its strong structured output, we have transformed the rules of the game directly into code-level constraints, greatly enhancing the stability and predictability of the system. This design paradigm not only demonstrates its originality and cogeneration advantages in performance, but also ensures that the whole process can function smoothly even if the individual intelligence is abnormal.

However, the engineering advantages of AgentScope also entail a certain complexity. Its message-driven architecture, while strong, is technically demanding for developers, and requires an understanding of the concepts of different-step programming, distributed communications, etc. For simple multi-intellectual dialogue scenarios, it may be too complex and present."Over-engineering"In addition, as a relatively new framework, its ecosystem and community resources need to be further refined. As a result, AgentScope is better suited to the need to construct large-scale, high-reliability production-grade multi-intelligence systems, while a lighter-scale framework may be more appropriate for fast prototype development or simple application scenarios.



## 6.4 Framework III: CAMEL

Unlike the functional and comprehensive framework such as AutoGen and AgentScope, the original core objective of CAMIL was to explore how to enable two agents to work together on complex tasks through "role-playing" with minimal human intervention.

### 6.4.1 Autonomous collaboration of CAMEL

The cornerstones of autonomous collaboration are two core concepts:<strong>Role-playing (Role-Playing)</strong> and <strong>Lead Tip (Inclusion Propting)</strong>.

(1) Role playing

In the original design of CAMEL, a task is usually performed in collaboration with two agents. These two agents are given complementary, clearly defined roles.<strong>"AI User" (AI User)</strong>, is responsible for formulating needs, directing and conceptualizing mission steps; the other plays a role<strong>"AI Assistant" (AI Asistant)</strong>is responsible for carrying out specific operations and providing solutions in accordance with the directives.

For example, in a mission to develop a stock exchange strategy analysis tool:

- <strong>AI Users</strong> The role may be that of a "senior stock dealer." It understands the market, knows the strategy, but does not know the programming.
- <strong>AI Assistant</strong> The role is that of a "good Python programmer." It knows the programming, but knows nothing about the stock exchange.

Through this set-up, the task-solving process is naturally transformed into a dialogue between two "cross-cutting experts".

(2) Lead Tips

It is not enough simply to set roles, how to ensure that two AIs remain "in their own roles" without constant human oversight, and move efficiently toward common goals. This is where CAML's most central technology, leading tips work. "Guidance alerts" are a carefully designed, structured initial directive (System Prompt) that is injected into two agents before the beginning of the dialogue.

- <strong>Clarify your role</strong>: For example, "You're a senior stock dealer..."
- <strong>Informing the role of the collaborators</strong>: For example, "You're working with a good Python programmer..."
- <strong>Defining common goals</strong>: For example, "Your common goal is to develop a stock exchange strategy analysis tool".
- <strong>Set behavioural constraints and communication protocols</strong>: This is the most critical link. For example, the directive requires that AI users "show only one clear and concrete step at a time" and that AI assistants "do not ask for more details before completing the previous step" and require that both parties use specific symbols at the end of their response (e.g. `<SOLUTION>`) to mark the completion of the mission.

These constraints ensure that the dialogue does not deviate from the subject matter, that it does not fall into an ineffective cycle, but that it moves forward in a highly structured, task-driven manner, as shown in figure 6.3.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/6-figures/04.png" alt="" width="90%"/>
  <p>Figure 6.3 CAMIL Creation of stock robotics</p>
</div>

In the next section, we will experience this process through a concrete example.

### 6.4.2 ACUP Electronic Book

In order to understand the role-playing of the CAMER framework, we will build a case of practical collaboration where an AI psychologist works with an AI author to create a book on how to make a better understanding of the role-playing of the CAMER framework."Psychiatry of delay"This case reflects the core strengths of CAMEL, which enables two agents to perform well in their respective fields of expertise and to collaborate in complex creative tasks that individual agents cannot handle.

(1) Task-setting

<strong>scene setting</strong>• Creation of a universal e-book for the general reader on the subject of procrastination, which requires both scientific rigour and good readability.

<strong>agent Role</strong>:

- <strong>Psychologist (Psychologist)</strong>• A strong psychological foundation, familiarity with related fields such as cognitive behavior science, neuroscience, and the ability to provide professional academic and empirical research support
- <strong>Writer</strong>• Good writing skills and narrative skills to translate complex academic concepts into living and understandable language, with a focus on reader experience and readability of content

(2) Definition of collaborative tasks

First of all, we need to be clear about the common goals of the two AI experts. We're going to adopt a detailed string. `task_prompt` To define this task.

```python
from colorama import Fore
from camel.societies import RolePlaying
from camel.utils import print_text_animated
from camel.models import ModelFactory
from camel.types import ModelPlatformType
from dotenv import load_dotenv
import os

load_dotenv()
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_BASE_URL = os.getenv("LLM_BASE_URL")
LLM_MODEL = os.getenv("LLM_MODEL")

#Create a model, for example, Qwen, for the BPR platform API
model = ModelFactory.create(
    model_platform=ModelPlatformType.QWEN,
    model_type=LLM_MODEL,
    url=LLM_BASE_URL,
    api_key=LLM_API_KEY
)

# Define collaborative tasks
task_prompt = """
I'm writing a book about"Psychiatry of delay"A short e-book aimed at the general public interested in psychology.
Requests:
1. The content is scientifically sound and based on empirical research
2. Language is easy to understand, avoiding too many professional terms
3. Include practical suggestions for improvement and case analysis
4. Length Controls8000-10000Word
5. Clear structure, with introduction, core chapters and summary
"""

print(Fore.YELLOW + f"Collaborative missions:\n{task_prompt}\n")
```

`task_prompt` It's the mission statement of the whole collaboration. It's not just the goal we're going to accomplish, but it's going to be used by CAML behind the scenes to generate a "leading hint" to make sure that the dialogue between the two intelligents is always around this core goal.

(3) Initialized role-playing "social"

Next, we create `RolePlaying` An example of a session. This is the core operation of CAMEL, which quickly constructs a two-intelligence collaboration "society" based on the roles and tasks we provide.

```python
# Initialise role-playing session
# AI Writers as "user"Responsible for writing structure and requirements
# AI Psychologists as "assistant"• Responsible for providing expertise and content
role_play_session = RolePlaying(
    assistant_role_name="Psychologist",
    user_role_name="Writer.",
    task_prompt=task_prompt,
    model=model,
    with_task_specify=False, # In this case, we use the given task_prompt
)

print(Fore.CYAN + f"Mission-specific description:\n{role_play_session.task_prompt}\n")
```

`RolePlaying` It's an advanced API provided by CAMIL, which covers complex tips. We just have to pass on the name and the task of two characters. In the CAMIL design, you can use the name and the task.`user` The role is that of the "facilitator" and "demand-side" of the dialogue, and `assistant` The roles are "implementers" and "programme providers." We therefore assign the "writers" responsible for planning structures to `user_role_name`The "psychologist", who will be responsible for providing expertise, is assigned `assistant_role_name`.

(4) Start and run automated dialogue

And finally, we've prepared a cycle to drive the entire dialogue process, and let two AI experts start their automated collaboration.

```python
# Commenced collaborative dialogue
chat_turn_limit, n = 30, 0
# Call init_chat() to get initial dialogue messages generated by AI
input_msg = role_play_session.init_chat()

while n < chat_turn_limit:
    n += 1
    # Step() Method drives a full cycle of dialogue, with one statement from each AI user and AI assistant
    assistant_response, user_response = role_play_session.step(input_msg)

    # Check for information to return to prevent early termination of the dialogue
    if assistant_response.msg is None or user_response.msg is None:
        break

    print_text_animated(Fore.BLUE + f"Author (AI User):\n\n{user_response.msg.content}\n")
    print_text_animated(Fore.GREEN + f"Psychologist (AI Asistant):\n\n{assistant_response.msg.content}\n")

    # Check the mission markers.
    if "<CAMEL_TASK_DONE>" in user_response.msg.content or "<CAMEL_TASK_DONE>" in assistant_response.msg.content:
        print(Fore.MAGENTA + "The electronic book is finished!")
        break

    # Use the assistant 's reply as input for the next round of conversations
    input_msg = assistant_response.msg

print(Fore.YELLOW + f"Total. {n} Round of collaborative dialogues")
```

This part. `while` Cycles are at the heart of automated collaboration. `init_chat()` The method is based on the tasks and roles that are automatically activated without the need to prepare the opening remarks manually. `step()` Drives a full set of interactions (speech demand, psychologist content) and uses the previous round of psychologists as input for the next round, forming a chain of reconnected creations. The process will continue until the pre-established dialogue cycle ceiling is reached, or a signature of any intelligent output mission is completed. `<CAMEL_TASK_DONE>` , and then terminate automatically.

(5) Presentation of collaborative processes

When the code is implemented, we are not only getting a long line of single-choice questions and answers, but we are able to observe that a highly structured collaborative process, like a team of human experts, is taking place automatically.

<strong>Phase I (approximately 1-5 rounds): Framework set-up versus target alignment</strong> In the early stages of the dialogue, "writers'" intelligents will first play the role of leadr and present preliminary ideas for the overall structure and chapter organization of e-books. Subsequently, "psychologists" will look at the framework from their professional perspective and complement it to ensure that the core academic modules (such as theoretical foundations, key concepts, etc.) are not missing, thereby building consensus on the final output at the outset of the collaboration.

<strong>Phase II (approximately 6-20 rounds): Core content generation and knowledge translation</strong> This is the most efficient content creation phase. The collaborative model becomes a stable "request-response" cycle:

- <strong>Psychologist</strong>• Responsible for providing "hard core" expertise, such as scientific interpretation of core concepts such as "time discount theory", "implementing functional deficiencies", and citing relevant experimental studies to support the view.
- <strong>Writer.</strong>: Use its role as a "translator" to translate these rigorous but possibly obscure academic concepts into vivid, image-based metaphors and close-to-life cases. For example, it may compare the concept of "the present bias" in the brain to "a child who cares only about the immediate candy and who is not healthy in the long term".

<strong>Phase III (approximately 21-25 rounds): iterative optimization and quality assurance</strong> When the main content of the book is completed, the focus of the dialogue shifts to the grinding and refinement of existing texts.

- <strong>Writer.</strong>More focused on examining the overall fluidity, logical interface and language style of the articles and proposing changes from the "readers experience".
- <strong>Psychologist</strong>: Replaying the role of "fact-checker" to ensure that the scientific accuracy of core knowledge is not lost in the translation and polishing process, and to complement some points with stronger empirical research support.

<strong>Phase IV (concluded): Summary and upgrading</strong> In the final rounds of dialogue, both sides will work together to complete the summary of practical recommendations and the review of the book as a whole, ensuring that the e-book has a clear and powerful end, which will impress the reader and provide real value.

```
Collaborative missions:
I'm writing a book about"Psychiatry of delay"A short e-book aimed at the general public interested in psychology.
Requests:
1. The content is scientifically sound and based on empirical research
2. Language is easy to understand, avoiding too many professional terms
3. Include practical suggestions for improvement and case analysis
4. Length Controls8000-10000Word
5. Clear structure, with introduction, core chapters and summary

Specific job description:
Writing for the general public8000–10000The short e-book " Psychiatry of Prosperity " : Empirical and comprehensible. Structure: Introduction, Causes (cognition)/Emotion./Incentives, motivations and decision-making, customary formation and intervention, real
Each chapter contains references to research and actionable steps.

Writer.:
Instruction: For the e-book.“Introduction”Chapter writing paragraph400–600Chinese Draft of Words...
Input: None

Psychologist:
Solution:
Draft: Delay is the behaviour and inherent tendency of repeatedly postponing or avoiding a given task, knowing that it should be accomplished. It can be both an occasional problem of time management....

Next request.

Writer.:
Instruction: Please revise the following draft introductory paragraph to read450–550Chinese Text of Words...
Input: Draft: Delay, which means repeated postponement or recusal of an assignment knowing that it should be accomplished...
.....
```

### 6.4.3 Analysis of the strengths and limitations of CAMEL

Through the previous e-book creations, we have experienced the unique role-playing paradigm of the CAMEL framework. Now let us objectively analyse the advantages and limitations of this design concept in order to make a smart technical choice in the actual project.

(1) Strengths

CAMIL's greatest advantage is that it's..."Light architecture, heavy tips"Design philosophy. Compared to AutoGen's complex dialogue management and the distributional architecture of AgentScope, CAMIL achieves high-quality intellectual collaboration through well-designed initial tips. This naturally occurring collaborative behaviour tends to be more flexible and efficient than hard-coding workflows.

It's worth noting that the CAMEL framework is going through rapid development and evolution. [GitHub Repository](https://github.com/camel-ai/camel) As you can see, CAMIL is much more than a simple two-intelligence collaboration framework, and it is now available:

- <strong>Multimodular Capability</strong>: agent collaboration that supports a variety of mosaics, such as text, images, audio, etc.
- <strong>Tool integration</strong>: A rich repository of tools, including search, computing, code execution, etc., is built in
- <strong>Model fit</strong>Support for various LLM backends such as OpenAI, Anthropic, Google, Open Source Model
- <strong>Eco-connection</strong>Interoperability with mainstream frameworks such as LangChain, CrewAI, AutoGen

(2) Main limitations

1. High dependency on hinting projects

CAMEL's success depends to a large extent on the quality of the initial hint. This poses several challenges:

- <strong>Tip Design threshold</strong>: Need for in-depth understanding of target areas and LLM behavioural characteristics
- <strong>Debug complexity</strong>: When collaboration is not working well, it is difficult to locate whether the definition of the role, the description of the task or the rules of interaction
- <strong>Challenges of coherence</strong>: Different LLMs may have different understandings of the same hint

2. Limitations on the extent of collaboration

Although CAMIL has performed well in a dual-intellectual collaboration, it faces challenges in dealing with large multi-intelligence scenarios:

- <strong>Dialogue management</strong>_: lack of complex dialogue routers like AutoGen
- <strong>Status Sync</strong>: No distributed state management capability like AgentScope
- <strong>Conflict resolution</strong>_: lack of effective arbitration mechanisms when multiple agents disagree

3. Boundary for applicability of the mandate

CAMEL is particularly suited to tasks that require deep collaboration and creative thinking, but may not be the best option in some contexts:

- <strong>Strict process control</strong>: LangGraph's chart is more appropriate for tasks that require precise step control
- <strong>Large-scale simultaneous operations</strong>:AgentScope's message-driven architecture is more powerful in a high-sync setting
- <strong>Complex decision tree</strong>: AutoGen 's grouping model is more flexible in a multi-party decision-making context

In general, CAMER represents a unique and elegant multi-intellectual collaboration paradigm. It's adopted."People-centered"The role-playing design translates complex system engineering issues into visual interpersonal collaboration models. As their ecosystems continue to improve and function, CAMEL is becoming one of the key options for building an intelligent collaboration system.

## 6.5 Framework IV: LangGraph

### 6.5.1 LangGraph structural combing

LangGraph represents an entirely new direction for smart framework design as an important extension of the LangChain ecosystem. Unlike the "dialogue"-based framework described earlier (e.g. AutoGen and CAMEL), LangGraph models the implementation process of agents as one type.<strong>Status Machine</strong>and indicate it as<strong>Directed Graphic</strong>. In this pattern, the figure<strong>Nodes</strong>represent a specific calculation step (e.g. calling LLM, implementing tool), and<strong>Edges</strong>The logic of leaping from one node to another is defined. The revolutionary aspect of this design is that it naturally supports the cycle, making the working stream of complex intelligents capable of iterative, reflective and self-correction more intuitive and simple than ever before.

In order to understand LangGraph, we need to first grasp its three basic components.

<strong>First of all, it's the state of the world.</strong>. The entire chart execution is organized around a shared status object. This status is usually defined as a Python `TypedDict`It contains any information you need to follow, such as the history of the conversation, the intermediate results, the number of iterations, etc. All the nodes can read and update this central state.

```python
from typing import TypedDict, List

# Define data structure for global status
class AgentState(TypedDict):
    messages: List[str]      # History of dialogue
    current_task: str        # Current Task
    final_answer: str        # Final answer.
    # Any other state that needs to be traced.
```

<strong>Second, Nodes.</strong>. Each node is a Python function that receives the current state as input and returns an updated state as output. Node is a unit that performs a specific task.

```python
# Defines a "Planner" node function
def planner_node(state: AgentState) -> AgentState:
    """Plan based on current tasks and updated status."""
    current_task = state["current_task"]
    # Call the LLM generation plan...
    plan = f"For the mission '{current_task}' Generated Plan..."

    # Can not append message to mh folder: %s: %s
    state["messages"].append(plan)
    return state

# Defines an "executor" node function
def executor_node(state: AgentState) -> AgentState:
    """Implementation of updated plans and status updates."""
    latest_plan = state["messages"][-1]
    # ...the plan and the results...
    result = f"Plan of implementation '{latest_plan}'The result..."

    state["messages"].append(result)
    return state
```

<strong>And finally, Edges.</strong>. The simplest side is the conventional side, which specifies that the output of one node will always flow to another fixed node. The most powerful function of LangGraph is<strong>Conditions Edges</strong>. It judges the current state by a function, and then dynamically determines which nodes should jump next. This is the key to achieving the cycle and complex logical branches.

```python
def should_continue(state: AgentState) -> str:
    """Conditional function: Determines the next route according to the state."""
    # Assume that if there are fewer than three messages, there will be a need to continue planning
    if len(state["messages"]) < 3:
        # Returning string needs to match the key defined when adding condition edges
        return "continue_to_planner"
    else:
        state["final_answer"] = state["messages"][-1]
        return "end_workflow"
```

After defining the state, nodes and sides, we can assemble them into an enforceable workflow like a building block.

```python
from langgraph.graph import StateGraph, END

# Initialize a status map and bind our defined state structure
workflow = StateGraph(AgentState)

# Add node function to the chart
workflow.add_node("planner", planner_node)
workflow.add_node("executor", executor_node)

# Set the entry point for the chart
workflow.set_entry_point("planner")

# Add General Sides to Connect Planner and Execuator
workflow.add_edge("planner", "executor")

# Add Conditional Edges to Achieve Dynamic Routes
workflow.add_conditional_edges(
    # Start Node
    "executor",
    # Adjudication function
    should_continue,
    # Route Map: Map the return value of the judgement function to the target node
    {
        "continue_to_planner": "planner", # If Back"continue_to_planner", jump back to Planner Node
        "end_workflow": END               # If Back"end_workflow", process is closed
    }
)

# Compile maps to generate enforceable applications
app = workflow.compile()

# Runchart
inputs = {"current_task": "Analysis of recent AI industry news", "messages": []}
for event in app.stream(inputs):
    print(event)
```

### 6.5.2 Three-step question-and-answer assistant
After understanding the core concept of LangGraph, we will build on what we have learned through a live case. We will build a simple question-and-answer assistant who will follow a clear, fixed three-step process to answer user questions:

1. <strong>Understanding</strong>: First, to analyse the user ' s search intentions.
2. <strong>Search</strong>: then simulated search for information related to intent.
3. <strong>(Answer)</strong>: Finally, the final answer is generated based on intent and the information that is found.

This case will clearly show how to define the state, create the nodes and link them linearly to a full workflow. We break the code down into four core steps: defining the state, creating the node, building the chart, and running the application.

(1) Definition of global state

First of all, we need to define a global state that runs through the entire workflow.<strong>This is a shared data structure, which transmits between each node of the chart as a lasting context for the workflow.</strong> The data in the structure can be read and updated at each node.

```python
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class SearchState(TypedDict):
    messages: Annotated[list, add_messages]
    user_query: str      # Summary of user needs as understood by LLM
    search_query: str    # Optimised search query for Tavily API
    search_results: str  # Tavily search for return results
    final_answer: str    # The answer that eventually comes up.
    step: str            # Mark the current step
```

We created it. `SearchState` Here. `TypedDict`, define a clear data model for the status object. One key design is to include both `user_query` and `search_query` field. This allows intelligents to first ask questions about the user ' s natural language and optimize it into a refined keyword that is more suitable for the search engine, thereby significantly improving the quality of the search results.

(2) Definition of Workstream Nodes

When you define a good state structure, the next step is to create the nodes that make up our workflow. In LangGraph, each node is a Python function that performs a specific task. These functions receive the current status object as input and return a dictionary containing the updated field.

Before starting to define nodes, we complete the initialization settings of the project, including loading environmental variables and exemplifying mega-linguistic models.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from tavily import TavilyClient

# Loading environment variables in .env files
load_dotenv()

# Initialization Model
# We'll use this llm example to drive all nodes' intelligence.
llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL_ID", "gpt-4o-mini"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
    temperature=0.7
)
# Initialize the Tavily client
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
```

Now, we have to create three core nodes one by one.

(1) Understanding and query nodes

This node is the first step in the workflow, and its function is to understand the user ' s intentions and to generate an optimal search query for them.

```python
def understand_query_node(state: SearchState) -> dict:
    """Step 1: Understand user queries and generate search keywords"""
    user_message = state["messages"][-1].content

    understand_prompt = f"""Analyse user queries:"{user_message}"
Please complete two tasks:
1. A simple summary of what users want to know.
2. Generate the most appropriate key words for the search engine (available in Chinese and English, accurate)

Format:
Understanding:[Summary of user needs]
_Other Organiser[Best Search Key]"""

    response = llm.invoke([SystemMessage(content=understand_prompt)])
    response_text = response.content

    # Parsing LLM output, extracting search keywords
    search_query = user_message # Default use of original query
    if "_Other Organiser" in response_text:
        search_query = response_text.split("_Other Organiser")[1].strip()

    return {
        "user_query": response_text,
        "search_query": search_query,
        "step": "understood",
        "messages": [AIMessage(content=f"I will search for you:{search_query}")]
    }
```

The node is a structured reminder that LLM will also complete the tasks of "intentional understanding" and "keyword generation" and update the deconstructed dedicated search keyword to state `search_query` fields, prepare for the next precise search.

(2) Search Nodes

This node is responsible for implementing the "tool use" capability of an agent, which will call the Tavily API for real Internet searches and will have basic error processing functions.

```python
def tavily_search_node(state: SearchState) -> dict:
    """Step 2: Real search using the Tavily API"""
    search_query = state["search_query"]
    try:
        print(f"Searching for: {search_query}")
        response = tavily_client.search(
            query=search_query, search_depth="basic", max_results=5, include_answer=True
        )
        # ... (processing and formatting search results)
        search_results = ... # Result string after formatting

        return {
            "search_results": search_results,
            "step": "searched",
            "messages": [AIMessage(content="Zoo, search complete! Collating the answer...")]
        }
    except Exception as e:
        # (processing error)
        return {
            "search_results": f"Could not close temporary folder: %s{e}",
            "step": "search_failed",
            "messages": [AIMessage(content="⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇")]
        }
```

This node passes `tavily_client.search` Launch real API call. It's wrapped in `try...except` block, to capture possible anomalies. If the search fails, it updates `step` Status as `"search_failed"`, this state will be used to trigger the backup program at the next node.

(3) Answer Node

The final answer node has the flexibility to choose a different response strategy based on the success of the previous search.

```python
def generate_answer_node(state: SearchState) -> dict:
    """Step 3: Generate final answers based on search results"""
    if state["step"] == "search_failed":
        # If the search fails, execute a retreat strategy based on LLM's own knowledge answer
        fallback_prompt = f"Searching for API is not available for the time being. Please answer the user's questions based on your knowledge:\nUser questions:{state['user_query']}"
        response = llm.invoke([SystemMessage(content=fallback_prompt)])
    else:
        # Search successful. Generate answers based on search results
        answer_prompt = f"""The following search results provide complete and accurate answers for users:
User questions:{state['user_query']}
Search results:\n{state['search_results']}
Please synthesize the results and provide an accurate and useful answer...."""
        response = llm.invoke([SystemMessage(content=answer_prompt)])

    return {
        "final_answer": response.content,
        "step": "completed",
        "messages": [AIMessage(content=response.content)]
    }
```

This node passes through. `state["step"]` . If the search fails, it answers and informs the user using the LLM's in-house knowledge. If the search is successful, it uses a hint containing real-time results to generate a time-bound and evidence-based answer.

(4) Build Chart

We'll connect all the nodes.

```python
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

def create_search_assistant():
    workflow = StateGraph(SearchState)

    # Add Node
    workflow.add_node("understand", understand_query_node)
    workflow.add_node("search", tavily_search_node)
    workflow.add_node("answer", generate_answer_node)

    # Set up linear processes
    workflow.add_edge(START, "understand")
    workflow.add_edge("understand", "search")
    workflow.add_edge("search", "answer")
    workflow.add_edge("answer", END)

    # Compile Diagram
    memory = InMemorySaver()
    app = workflow.compile(checkpointer=memory)
    return app
```

(5) Showcasing of running cases

After running this script, you can ask questions that require real-time information, such as the cases in chapter I:`I'm going to Beijing tomorrow. How's the weather? Is there a suitable spot?`

You can see the "think" process of the agent clearly displayed at the terminal:

```
🔍 Smart search assistant activated!
I'll use it.Tavily APISearch for the latest and most accurate information for you
Support issues: news, technology, knowledge questions and answers, etc.
(Input 'quit' Exit)

🤔 What do you want to know?: I'm going to Beijing tomorrow. How's the weather? Is there a suitable spot?

============================================================
🧠 Understanding stage: I understand your need: understand: users want to know about tomorrow's weather in Beijing and the right spot recommendations.
Search word: Beijing. Tomorrow. Weather. Beijing weather tomorrow attractions
🔍 Searching: Beijing. Tomorrow. Weather. Beijing weather tomorrow attractions
🔍 Search phase: ✅ Search complete. Found the relevant information. We're sorting out the answers....

💡 Final answer.:
Tomorrow2025Year9Month17Beijing weather forecasts indicate that it's expected to be cloudy, with temperatures in range.17°C(62°F)Present.25°C(77°F)Between. This mild weather is perfect for outdoor activity.

## The right spot recommends:
1. **The Wall.**:As one of China's most famous historical sites, the Great Wall is a place to travel. You can visit the more popular sections of the eight-dallings or the Moda-dang.

2. **Your Majesty.**:The palace is the palace of Ming Qing, which is rich in history and culture and suitable for tourists interested in Chinese history.

3. **Tiananmen Square.**:This is one of China ' s symbols, and there are many important buildings and monuments in the square that are suitable for taking photographs.

4. **Tsai Yuen.**:A very beautiful royal forest, suitable for walking and enjoying natural winds, especially lakes and ancient buildings.

5. **798Art area**:If you're interested in modern art,798The art area is a place where art, culture and creativity are integrated and suitable for exploration and filming.

## Little tip:
- Due to the good weather tomorrow, it is recommended that travel routes be planned ahead of schedule and that some water and snacks be prepared in order to maintain sufficient physical capacity during the tour.
- It is recommended that real-time weather updates be viewed, as weather changes may affect the excursion experience.

I hope this information will help you make a pleasant trip to Beijing. If you need more information or travel advice about the site, you can ask any time.

============================================================

🤔 What do you want to know?:
```

And he is an assistant who can interact continuously, and you can continue to ask him questions.

### 6.5.3 Analysis of the strengths and limitations of LangGraph

Any technology framework has its specific application scenario and design trade-offs. In this section, we will objectively analyse the core strengths of LangGraph and the limitations it may face in its practical application.

(1) Strengths

- As our smart search assistant case shows, LangGraph defines a complete real-time question and answer process, in a visible sense, as a "flowchart" of state, node and edge. The greatest advantage of this design is that<strong>High levels of controlability and predictability</strong>. Developer can plan every step of the agent precisely, which is essential to build a production-level application that requires high reliability and auditability. Its most powerful feature is that it has a strong character.<strong>Cycles' original support</strong>And by way of conditions, we can easily construct a "reflection-correction" cycle, for example, in our case, if a search fails, we can design a path back to a backup solution. This is the key to building an agent that can optimize itself and be fault-tolerant.

- In addition, as each node is a separate Python function, this brings together<strong>Height Modularization</strong>. At the same time, the insertion of a node in the process awaiting human scrutiny has become very straightforward and provides a solid basis for achieving reliable "human-in-the-load".

(2) Limitations

- LangGraph needs more developers to prepare than a dialogue-based framework<strong>Pre-Code (Boillerplate)</strong>. Defines the state, node, side, etc., which makes the development process more cumbersome for simple tasks. Developers need to think more about "how" than "do what." Because the workflow is predefined, LangGraph's behavior, though manageable, is lacking the dynamic of a dialogue-based intelligence.<strong>"Emergence" interaction</strong>Its strength lies in the implementation of a defined and reliable process, rather than in the simulation of open, unpredictable social collaboration.

- The debugging process is also challenging. While the process is clearer than the history of the dialogue, the problem can arise from multiple links: a logical error within a node, a variation in the status data transmitted between nodes, or a miscalculation of the conditions for jumping. This requires the developers to have a holistic understanding of the operation mechanism of the entire map.

## 6.6 Summary of this chapter

This chapter is a chapter where we feel some of the most advanced agent frameworks, and where we experience it in the form of cases.

We see that each framework has its own idea of how to build a agent:

- <strong>AutoGen</strong> In the abstract, complex collaboration is a multi-player, automatic "group chat", centred on "dialogue-driven collaboration".
- <strong>AgentScope</strong> Focusing on the robustness and scalability of industrial-level applications provides a solid engineering basis for the construction of high-mixed, distributed multi-intelligence systems.
- <strong>CAMEL</strong> With its lightweight role-playing and "leading tips" paradigms, it demonstrates how the minimum code can stimulate deep, autonomous collaboration between the two expert agents.
- <strong>LangGraph</strong> Back to the lower "state machine" model, which gives developers precise control of the workflow, especially its ability to recycle, through a visible chart structure, paving the way for the construction of a recalcitrant, reversible agent.

An in-depth analysis of these frameworks allows us to draw a trade-off in the design:<strong>Choice between "emerging collaboration" and "visible control"</strong>AutoGen and CAML rely more on defining the "roles" and "objectives" of agents, allowing complex collaborative behaviour to "emerge" from simple rules of dialogue, a way that is closer to human interaction, but sometimes difficult to predict and debug. LangGraph requires developers to clearly define each step and jump conditions at the expense of some of the "emerging" surprises, in exchange for a high degree of reliability, controllability, and observability. Meanwhile, AgentScope reveals the second equally important dimension:<strong>Engineering</strong>Whichever type of collaboration we choose, moving it from experimental prototypes to production applications must be faced with engineering challenges, such as simultaneous, faulty, distributed deployments. AgentScope was created to solve these problems, and it represents the critical leap from "functioning" to "stabilizing services."

In short, agents are not the only way to build. A deeper understanding of the philosophy of framework design explored in this chapter would make us not just better "tool users", but better understand the advantages and trade-offs in framework design.

In the next chapter, we will move into the core of the curriculum, starting from scratch, to build a framework of our own agents that will bring together all theories and practices.


## Exercises

1. This chapter presents four distinct agent frameworks:`AutoGen`, `AgentScope`, `CAMEL` and `LangGraph`. Please analyze:

   - Select two of the four frameworks you know best from."Collaboration model", "Control Mode", "Apply scene"The three dimensions are further contrasted.
   - Reference in this chapter"Emerging collaboration"and"Visible control"The trade-off between these two design philosophies is how to understand the meaning of these two philosophies.

2. In Section 6.2 `AutoGen` In the case, we built one."Software development team". Please expand your thinking based on this case:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - Current Team Use `RoundRobinGroupChat`(Crowding) Mode, smart person speaking in a fixed order. If the need changes, the engineer's code needs to be re-examined by the product manager, how do you modify the collaborative process?"Dynamic retreat"The mechanism.
   - In the case, we pass. `System Message` Defines roles and responsibilities for each agent. Try adding a new role to this team"Test Engineer"(`Quality Assurance`) and design its system message to enable it to perform automated testing following code review.
   - `AutoGen` Dialogue-type collaboration is potentially volatile, which can lead to a shift in dialogue away from the theme or into a cycle. Think about how to design a set."Quality monitoring of dialogue"Mechanisms for timely intervention when anomalies are detected?

3. In Section 6.3. `AgentScope` In this case, we made one."Three werewolves killed."Game. Please in-depth analysis:

   - It was used in the case. `MsgHub`What is the advantage of a message-driven structure over a traditional function? In what context is such a structure particularly valuable?
   - The game uses structured output (e.g. `DiscussionModelCN`, `WitchActionModelCN`) to limit the behaviour of agents. Please design a new game character"Hunter.", and define its structured output model, including field definitions and certification rules.
   - `AgentScope` Supports distributed deployment, which means that different agents can run on different servers."Three werewolves killed."What are the technical challenges of a distributed deployment in such a real-time game scene? How can we ensure the sequencing and consistency of messages?

4. In Section 6.4. `CAMEL` In this case, we have engaged psychologists and writers to create electronic books.

   - In the case, the collaboration will be detected. `<CAMEL_TASK_DONE>` The sign is terminated by force. But if two agents disagree (one thinks it can be terminated, one thinks it should not be terminated), what if no agreement is reached?"Conflict resolution"Compatibility mechanisms.
   - `CAMEL` The original design is for dual intelligence collaboration, but it now expands to support multi-intelligence. `CAMEL` Update of the document on its multi-intellectual collaboration module [`workforce`](https://docs.camel-ai.org/key_modules/workforce), with a description of its relationship with the chart `AutoGen` What's the difference between the group talking patterns?

5. At 6.5. `LangGraph` In the case, we built one."Three-step question-and-answer assistant". Please analyze:

   - `LangGraph` Models the agent process as a status machine and a positive map. Draws the case"Understand - Search - Answer"The chart structure of the process, indicating node, edge and status conversion conditions.
   - The current assistant is a linear process. Please expand the case and add one"Reflections"Node: If the answer generated is of low quality (e.g. too short or lacking in detail), the system should re-search or recreate the answer. Please design the conditionalities logic of the cycle mechanism.
   - `LangGraph` The advantage is to support the cycle. Please design a more complex application landscape, making full use of this feature:"Code Generation - Test - Repair"Looping,"Articles writing - review - revision". Requires that a complete chart structure be drawn and that the functions of the key nodes be specified.

6. Frame selection is one of the key decisions in the development of smart products. Suppose you're a family. `AI` The company ' s technical architect, who plans to develop three agent product applications, select the most appropriate framework for each application (see below).`AutoGen`, `AgentScope`, `CAMEL`, `LangGraph` or not developed from zero) with detailed justification:

   <strong>Apply A</strong>(b) Smart passenger service systems, which need to process a large number of simultaneous user requests (1,000+ per second), require a response time of less than two seconds, require a 7x24-hour steady operation and support horizontal expansion.

   <strong>Apply B</strong>: Scientific paper support writing platform, one needed"Researcher's agent"And one."Writing Smart"In-depth collaboration to work together on literature synthesis, experimental design, data analysis and writing of papers.

   <strong>Apply C</strong>• Financial winding approval system, which requires a rigorous process for processing loan applications: information clearance, risk assessment, level of assessment, compliance check, manual review, final decision-making. Each element has clear judgement criteria and branch logic, requiring the process to be retroactive, auditable.


## References

[1] Wu Q, Bansal G, Zhang J, et al. Autogen: Enabling next-gen LLM applications via multi-agent conversations[C]//First Conference on Language Modeling. 2024.

[2] Gao D, Li Z, Pan X, et al. Agentscope: A flexible yet robust multi-agent platform[J]. arXiv preprint arXiv:2402.14034, 2024.

[3] Li G, Hammoud H, Itani H, et al. Camel: Communicative agents for" mind" exploration of large language model society[J]. Advances in Neural Information Processing Systems, 2023, 36: 51991-52008.

[4] LangChain. LangGraph [EB/OL]. (2024). https://github.com/LangChain-ai/langgraph.

[5] Microsoft. AutoGen - UserProxyAgent [EB/OL]. (2024). https://microsoft.github.io/autogen/stable/reference/python/autogen_agentchat.agents.html#autogen_agentchat.agents.UserProxyAgent.
