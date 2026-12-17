<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/05_%E6%99%BA%E8%83%BD%E4%BD%93%E5%B7%A5%E7%A8%8B%E8%8C%83%E5%BC%8F%E7%9A%84%E6%BC%94%E8%BF%9B.md -->

# Prompts, context and the agent runtime

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/05_%E6%99%BA%E8%83%BD%E4%BD%93%E5%B7%A5%E7%A8%8B%E8%8C%83%E5%BC%8F%E7%9A%84%E6%BC%94%E8%BF%9B.md)

The prompt says what to do. The context supplies facts for this task. The runtime decides which tools are available and which actions need approval.

**Discuss**  Where would you put a rule that blocks a payment until the user approves it?

---

### (i) Prompt Engineering Age (2023-2024)

When we first met ChatGPT and Claude, everyone was asking the same question:**"How do you say to AI?"**(How to talk to AI)

The central assumption of this era is that if you can find the perfect hint, AI can do whatever you want.

Representative technologies include:

| Technology                    | Use                 | Times. |
| ----------------------- | -------------------- | ---- |
| CoT(Chain of Thought) | Let AI show the reasoning process   | 2023 |
| Few-shot Learning       | Give a few examples to allow AI to learn | 2023 |
| System Prompt Design      | Set roles at the beginning of the dialogue | 2024 |

**Core pain point:** The hint.**Non-reusable**The perfect hint you found in a conversation, changing the scene, changing the model, or even changing the subject, would be a very bad effect.

### (ii) Context Engineering Age (2025)

In 2025, the industry began to realize that the problem was not "how", but "what to look at".**Context Engineering**(Content Project) should be carried out.

The core issue of this era has become:**"What information does AI see at a critical moment?"**(What information to show AI)

Representative technologies include:

| Technology                | Use                     | Times. |
| ------------------- | ------------------------ | ---- |
| RAG (Research Enhancement Generation) | Retrieval of relevant information from the knowledge base     | 2025 |
| Context Windows Optimization | Manage a limited context window     | 2025 |
| AGENTS.md           | Provide project maps for AI Agent | 2025 |

**Core findings:** [Vercel](https://zhida.zhihu.com/search?content_id=271817298&content_type=Article&match_order=1&q=Vercel&zd_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ6aGlkYV9zZXJ2ZXIiLCJleHAiOjE3NzUzMDU4NjEsInEiOiJWZXJjZWwiLCJ6aGlkYV9zb3VyY2UiOiJlbnRpdHkiLCJjb250ZW50X2lkIjoyNzE4MTcyOTgsImNvbnRlbnRfdHlwZSI6IkFydGljbGUiLCJtYXRjaF9vcmRlciI6MSwiemRfdG9rZW4iOm51bGx9.HIfMpQUfyhZ-r9eioCO7w-UA_rD10OapFW7R4YkUEwc&zhida_source=entity) This is the first time that the government has been able to do so.**Passive Context**"Get the information ready for AI to read it."**Active Retrieval**(AI Active Query) Better.

### (iii) The Harness Engineering Age (2026-to date)

At the beginning of 2026, Mitchell Hashimoto created the term "Harness Engineering." It marks a fundamental shift in the paradigm:

> **Move from "optimizing input" to "optimizing system environment"**

At the heart of this era are the following questions:**"How to build a reliable AI system"**(How to build reliable systems)

**Core metaphors:** AI Agent is a "powerful but unmanageable horse" and Harness is a "ponyware system" that makes horses reliable and manageable.

Why is it "Harness"?

- Horses are strong, but they can't be used by humans without their tools.
- Horses have limited their range, but they also allow their power to be directed.
- A good horse's kit makes a team, not a confrontation.

### Summary of Evolution Paths

```text
Prompt Engineering      →  Context Engineering  →  Harness Engineering
(2023-2024)                (2025)                    (2026-(To date)
     ↓                           ↓                            ↓
 "What do you say to AI?"              "Show AI some information."            "How to build a reliable AI system"
 Optimize input command Manage context information aroundAgentBuild the Engineering Environment
```

If Prompt Engineering is concerned with "unilateral instructions", Context Engineering is concerned with "the context necessary for each decision to be taken," then Harness Engineering is concerned with:

**How to build a complete control system for Agent that is sustainable, stable and of high quality.**

The three can be understood as three layers of progressive relationships:

| Phase                | Watch it.         | Issues addressed                                |
| ------------------- | -------------- | ----------------------------------------- |
| Prompt Engineering  | Command Design       | How to make the model answer a better question.              |
| Context Engineering | Context Build     | How to get models to have the right information in their decisions          |
| Harness Engineering | Runtime Control System | How to get Agent to do his job for a long, stable, manageable time. |

A very graphic metaphor:

- Prompt Engineering is like teaching people how to write a good email.
- Contact Engineering seems to have all the attachments ready before sending e-mails.
- Harness Engineering is like building an entire office: processes, competencies, feedback mechanisms, norms, modalities of collaboration, governance structures, all in place.



# Six parts of an agent runtime



On its own, a model has no lasting memory, no way to run code, no live source of facts and no workspace. A runtime can provide these through files, tools and rules for using them.

A summary: Models provide intelligence, Harness makes intelligence work. If you're not the model itself, you're part of Harness.

At the end of 2025, an entrepreneur made a move on social media, quickly detonating the technical community discussion -

> "I took three months, Prompt, and the quality of the model's answer improved by 20 percent. And then I spent two weeks with Harness, and the overall mission completion rate was up from 35 percent to 82 percent."



Under this dynamic, the most impressive comment is only four words: it is in the wrong direction.

Over the past two years, almost the whole industry has been chasing larger models, more reasoning, longer context windows. From GPT-4 to Claude 3.5, from Gemini Ultra to DeepSeek-V3, the parameters have skyrocketed, and the benchmark test scores have been updated. Every new model is released, and a wave of social media has surfaced."AGI, it's coming."The party.

However, it is an embarrassing fact that in the vast majority of the real business scenes, users do not feel an increase in their ability to match the benchmark scores.

Why? Because everyone's staring at the wrong place.

Models are like a powerful engine, but the engine itself is not a car. A standalone engine is on the ground, it can't be manned, it can't be turned, it can't brake, it can't even start itself. You need chassis, speedboxes, steering wheel, dashboards, oil circuits."It's working."Something, in the world of AI Agent, there's an increasingly important name -- Harness.

Agent = Model + Harness. Models provide intelligence, Harness makes it work.

It's not a new concept, but it's becoming the core consensus in the AI engineering field in 2026. This paper will be based on the following:"Four limitations from the standalone model."Dismantling Harness's six main components - documentation systems, Bash + sandboxes, memory (AGENTS.md), Web Seach + MCP, context engineering, layout + Hooks - shows you the real barriers to competition for AI Agent, not on the model level, but on the Harness level.

After reading this article, you will understand one thing: every line you write, System Prompt, every tool chain you build, every set of structure logic you design, is building Harness. If you are not the model itself, you are part of Harness.



## 01 The model and its runtime



Before officially dismantling Harness, we need to clarify the most basic cognitive framework.

### What's Agent?

"Agent"This word was used in 2024. Every chat robot who can call API calls himself Agent, every RG-question and answer system claims to be Agent. But if we return to the simplest definition --

Agent is an agent capable of autonomous understanding of the environment, making decisions, implementing actions and learning from results.

Note the four verbs here: perception, decision-making, implementation, learning. What can a standalone model do? It can only do, strictly speaking."Decision-making"This step — given input, output output. It cannot proactively sense the outside world (without eyes and ears), implement actions (without hands and feet) and learn in a sustained manner (without long-term memory).

So, a real Agent must be this structure:

Agent = Model + Harness

Model, brain, responsible."Yes."Harness is everything else in the brain -- sensory systems, motion systems, memory systems, energy systems -- that's responsible for making..."Yes."♪ Turn into ♪"Do it.".



### What is it, Harness?



The English meaning of the word Harness is:"Hustlers."It's the kind of equipment that's put on the horse, which turns the horse's power into a puller. The analogy is very accurate: the model is the horse, Harness is the gear, Agent is the whole system of the horse and the gear and car.



More technically, Harness is all the engineering infrastructure beyond the model. It includes, but is not limited to:

- Model how to receive input (context construction)
- How the output of the model is parsed and executed (tool calls, code execution)
- How the model obtains external information (search, API)
- How the model remembers what happened before.
- How the model collaborates with other models or subsystems (formulation)
- And all the security, format, quality constraints that cut across the chain (Hooks)



Harness is not a single component, it's a system. That's why it's so hard to build a really good Agent -- you're not tuning a parameter, you're designing a whole set of engineering structures.



This chart below shows the relationship between Model and Harness and the overall layout of the six main components of Harness:



![Pictures](https://mmbiz.qpic.cn/mmbiz_png/ZRhjO8xAWr57tW42CvLpibjQZEfhewbicTHRVIvnIFy7icoGl5Fw5stAAWvqyHdFshd42wMHVLCicSoHGI1nvH8vSibzeYgcq92pIruztYGKzgLY/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0)



This map conveys three key messages: first, Model is at the centre, but it is surrounded and supported by Harness; secondly, six main components are functional but synergetic; and thirdly, System Prompt cuts through all components, which is Harness."Neurological system".







## 02 Four limits of a model running on its own



To understand the value of Harness, we must first face up to a cruel reality: the standalone model Raw Model has four fatal limitations.



So-called"standalone model"It's a purely linguistic model that has no external tools, no document systems, no search capability, no lasting memory. You can imagine it as a genius locked in a closed room — a very high IQ, but you can't see the outside world, you can't remember yesterday's conversation, you can't say anything, you can't do it.



### Hard one: I can't keep my sessions running.



It's the easiest thing to feel. You talk to a standalone model for two hours, you talk about a complex system architecture, you draw a flow chart, you set a technical plan. And then you close the window and you come back the next day -- it doesn't remember anything.



It's not."Poor memory."The problem is that there is no memory mechanism at all. Every conversation in a standalone model is a whole new beginning, and all the context of the previous round is gone in the instant of the end of the session.



It doesn't matter about a simple question-and-answer scene. But it's fatal for any work that needs to be continued – writing a book, developing a project, managing a process. You have to start from the top, re-construct each time, and manually fill up the previous conclusions. It's not using AI, it's training an intern who loses his memory every day.



### limitation 2: Unable to execute code



standalone models can do it."Write"Code, but it can't."Run!"code. It can generate a Python script, but it can't verify whether it works correctly. It can tell you how complicated the algorithm is, but it can't run over the real data set to prove its analysis.



What does that mean? It means that the code output of the standalone model does not have the ability to verify itself. It may write a code that is grammatically correct but logically wrong, may ignore boundary conditions, and may make a false assumption about the version of the library. And all of this is wrong, and it will only be exposed when humans manually duplicate paste it to the local environment.



The deeper question is: Without code enforcement, the model is lost."Write about running, and see how it works."The self-certification cycle. And this cycle is exactly the core of the work of a good programmer. An AI programming assistant who can't run his own code, like an architect who can only draw drawings on paper but never go to the site -- theoretically impeccable, in practice.



### Hard injury three: inability to acquire real-time knowledge



There's one thing about large language models."Deadline"Everything that happens after the deadline -- the newly released API files, the latest security loophole, the last updated version of the framework, today's news -- it doesn't even know.



This problem is particularly acute in the technical field. A large version of the front end frame is available every six months, cloud service providers update the product line every quarter, and Breaking Change of the Open Source Bank is inexcusable. You ask standalone models."React 19's use() Hook"And it might give you a response based on React 18, even a fiction of a non-existent API.



That's what it's called."I'm hallucinating."(Hallucination) An important source: not models."On purpose."Nonsense, but there was no correct answer in its knowledge base, and it was based on outdated information or pattern matching."The reasoning."There's an answer that seems reasonable but actually wrong.



### Hard injury four: inability to build a working environment



The standalone model does not have a file system, workspace, project catalogue. It cannot create files, organize code structures, manage dependency, or run construction tools.



It means it can't do anything."Engineering level". Write a separate function? Yes. Build a complete project scaffold, configure the CI/CD flow line, manage the dependency between multiple micro-services?



The project is not a code, the project is a code written in the right place and ensures that it works correctly with other codes. There is no work environment."Engineering"There's no talking about it.



**The essence of four limitations.**



If you look closely at these four limitations, you will find that they correspond to the four basic capabilities required for a complete intelligence:

| **limitation.**           | **Missing capabilities** | **Corresponding component for Harness**       |
| :----------------- | :------------- | :--------------------------- |
| Could not maintain cross-session status | Long-term memory       | Filesystem + Memory (AGENTS.md) |
| Could not execute code       | Operational capacity       | Bash + Sandbox                  |
| Unable to acquire real-time knowledge   | Sensibility.       | Web Search + MCP             |
| Cannot build a working environment   | Environmental manipulation       | Filesystem + Context Project + Schedule |



Every one."I can't."And it's all part of Harness. Harness isn't a flower, it's a systemic remedy for the fatal defects of standalone models. Without Harness, Model, it's like a brain without a body -- it can think, but it can't exist in this world.







## 03 Files give the agent a workspace



The file system is first in the six components of Harness, not because it's the coolest, but the opposite -- it's the simplest, the most basic. It's based on the fact that many people don't realize that it's one."Component".



But it's the simplest component, and it's the upper limit of Agent's ability.



### Why is the file system?"The most basic language"?



Think about how human programmers work. Open the computer, what's the first thing? Open the IDE, load the project directory. All the code files, configuration files, documents, test examples, build scripts are in a structured catalogue tree.



The file system is the foundation for all engineering activities. No file system:

- Code is not stored anywhere.
- The intermediate results cannot be sustained
- Multistep tasks cannot be linked
- Unable to collaborate between multiple Agents



For AI Agent, document systems are even more important than humans. Because humans have brain memories, they can."Remember."Some intermediate states. But the context window for Agent is limited - even the context of 200K token is not enough for a real project. The file system is for Agent"External brain"is the only way it can break the context window limit.



### Three core competencies of the documentation system



First, workspace and intermediate results storage.



In the course of complex missions, Agent produces a large number of intermediate products — drafts of analyses, semi-finished code, intermediate results of data processing, and user-identified decision-making records.



Without a file system, Agent must place all intermediates in context windows -- both wasteful token and easy to exceed context length limits. With file systems, Agent can write intermediates into files, read them when needed, and achieve them."Load on demand".



Second, the foundation of Agent collaboration.



When a task is so complicated that it requires multiple Agents to work together, the file system becomes one of them."Share Whiteboard". AgentA writes the results of the analysis into the document, and AgentB reads the document and continues to work on it. This document-based mode of collaboration is simple, reliable, traceable.



Third, version tracking and error rolls back.



This is often ignored, but it may be one of the most valuable capabilities of the file system. When the file system is integrated with Git, every step of Agent's operation can be recorded, traced, rolled back.



Why is this important? Because Agent makes mistakes. It may introduce Bug in re-constructing the code, and it may damage the system when modifying the configuration. Without a version of the tracking, the error rolls like a snowball until the system completely collapses. With Git, Agent can go back to the old one at any time."Security status"And even a branch can be used for experiments — if it fails, if it loses, if it does, if it merges.



Below is a description of the role of the file system in the Agent workflow:



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr4AgTu0o27nLnOojTcLKbibEzNRR0IE9gskGu19IZ3ZjXpUFeNiajFwyfJsfnLFd8iaR6Y0GSLA4vXHTxAht59vmoe9AHkxUs3ibfE/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=1)



Here's a key insight: filesystem + Git gave Agent "Wrong try"Without that ability, Agent can only walk one step at a time, not risk. With this ability, Agent can try -- and can roll back at any moment. This greatly unleashes the creativity of models.



### Principles for the design of the file system



In practical engineering, the design of file systems for Agent requires attention to several principles:



Agent is not very good at dealing with confusing document organization. Using a standardized directory structure (e. g. src/components, src/utils for front-end projects) can significantly reduce the cognitive burden of Agent.



The file size should be moderate. Too big a file (thousands of lines code) will exceed the processing capacity of Agent; too small a file (one file per function) will increase the complexity of file management. Generally, a file corresponds to one file"Module"or"Job module"It's a better particle size.



The metadata are rich. To be meaningful, the file name is README, and the key decision-making is ADR (Architecure Regulation Reviews). These metadata are understood by Agent"Why is it organized like this?"The clue.







## 04 Run commands in a sandbox



If the file system gave Agent one..."Workstation"So the Bash + sandbox gave it a pair."Hands.".



### From"Generate Code"Present."Execute Code"Quality Change



standalone models can only generate code text. But text is not a program - the program is an executed text."Generate"and"Implementation"There is a huge gap between them.



A terminal (Bash) environment means Agent can:

- Run the code it wrote itself.
- Install dependency packs
- Execute build command
- Run a test package
- View runtime error and debug



This fundamentally changed the working pattern of Agent. No Bash, Agent is a"Recommendations"The consultant; there's Bash, Agent is a"Do it."Engineer.



### Self-validation cycle: Write run and read again.



This is the core capacity that Bash has given Agent -- self-validation cycles.



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr7jcVWibzqLm3jMqvOm5zEyd7NRFw8tKAu1XowdFtWHRod4ibDdz0FaQv2CI4kvJbAG6XWkCx2iaJicQfCzQYl8jcRwUnnguq58o90/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=2)



This cycle looks simple, but its meaning is revolutionary. Without it, the output quality of Agent depends entirely on the model."One-time generation"Capability - The model is right, the error is wrong. With this cycle, Agent has the ability to correct itself, and it can learn from its mistakes (at least in a single session).



Actual test data: Performance ratio of Agent missions with self-validation cycle in programming tasks"One-time generation"The way is 40%-60% higher. This gap is not from better models, but from the capacity of the Harness floor in Bash.



### Why must it be?"Sandbox"?



With Bash, is that enough? No, it needs to be safely isolated.



The code that Agent is executing is not necessarily safe. It may have been accidentally executed. **rm -rf /**, may have downloaded a malicious package and may have initiated unauthorized network requests.



Sandbox provides an isolated environment for implementation:



Resource limitations: CPU, memory, disk space have ceilings to prevent death cycle or memory leakage tow systems.



Network isolation: By default, access to external networks is prohibited, or only addresses on white lists are allowed, to prevent data leaking or malicious attacks.



File System Segregation: Agent can only access its work catalogue and not the sensitive files of the host.



Timeout mechanism: Automatic termination of execution beyond the threshold to prevent the use of resources for long periods.



The sandbox is not an optional one."Security enhancements"This is a prerequisite for the Bash capability. Without sandboxes, you won't let Agent do the code; if you don't let Agent do the code, Agent loses the self-certification capability; if he loses the self-certification capability, the quality of Agent's output will be compromised.



### Choice of sandbox technology



In engineering practice, the usual sandbox programmes include:



Docker packagings: Most mainstream programs, quarantine, eco-maturity, and mirror management. Most Agent frames (e.g. Devin, OpenHands) use Docker as sandboxes.



gVisor / Firecracker: Lighter virtualization, start speed (ms) suitable for scenes requiring frequent creation/destruction of sandboxes.



WebAssembly (WASM): There is potential in the browser-end or edge computation scenario, but the current support for system calls is not perfect.



Nix / Pure Function Environment: Ensures full consistency in the environment for each execution through a declarative definition of the environment, and eliminates"I can run on my machine."Question.



The choice of which option depends on your specific needs, but there is only one core principle: to give Agent as much freedom as possible, subject to security guarantees.







## 05 Keep project instructions in AGENTS.md



This is one of the most easily underestimated, but possibly the most long-term value, of the Harness Six.



### Model"Amnesia"



As we discussed earlier, standalone models cannot maintain cross-session status. Every time the conversation ends, all the context disappears. But in the real work scene, Agent needs to"Remember."A wealth of information:

- Project technology warehouse and architecture decision-making
- User preferences and work habits
- The mistakes and lessons we've made.
- Team code code and design model
- Expertise in operational areas



The traditional way to write this information is to write it into System Prompt -- but the length of System Prompt is limited, so too much information can dilute the weight of important commands and even lead to models."Disciple.".



AGENTS.md offers an elegant solution: to write knowledge into a document and automatically inject it into the context when needed.



### AGENTS.md 's working mechanism



AGENTS.md's design idea can be summarized in one sentence: to write knowledge at work, to save documents, to automatically inject it next time.



Specifically:



Writing phase: When Agent produces valuable knowledge in the course of his work (e.g. finding that an API has an undocumented restriction or identifying the merits of a structured program), it will write it in a structured way into AGENTS.md files.



Storage phase: AGENTS.md files are stored in the file system of the project, usually under a root directory or subdirectories. It is essentially a Markdown file that humans can read and edit directly.



Injection phase: Next time Agent starts or switches to a new working context, Harness automatically reads the relevant AGENTS.md file and injects its contents into the Agent context.



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr6GdXvt9sAmymOq00Uk9B6WVlke0g4v6xVdjL2oTia670OOxjtjUtTUhRR7m3ViaChoE2DK8vrXgO4NgAjTZl7ehbMb6lzvdSjMQ/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=3)



### "Context Injecting = no change in weight to model plus knowledge"



This equation is AGENTS.md's deepest insight.



Traditionally, it's for models."Increased knowledge"And you need to fine-tune -- modify the weight parameters of the model. It's a process that is costly, long-term, and risks catastrophic oblivion.



AGENTS.md provides a shortcut: without touching the model weight, only by injecting knowledge into the context. The model is still the original model, but it's not the same as the model."Yeah."The information has changed, so it has changed its behavior.



It's like a kind of..."Plug in."The knowledge-expanding mechanism -- you found a new best practice today, written in AGENTS.md, and tomorrow, Agent will automatically have that knowledge. There is no need to retrain, no need to wait for models to be updated, no need for any machine-learning expertise.



And that explains why AGENTS.md is called"Memory"Component - It gives Agent a long-term memory of a cross-conference, which is transparent (human reading and editing), manageable (capable of adding or deleting at any time), and auditable (with Git being able to trace every knowledge change).



###  AGENTS.md's Best Practices



In practical projects, AGENTS.md is usually organized in accordance with the following principles:



AGENTS.md of the root directory stores global knowledge (project overview, core structure decision-making, team specifications); AGENTS.md of the subdirectories contains local knowledge (special engagements of the module, known problems, interface specifications). Agent loads both global and local knowledge when entering a directory.



Structured writing. AGENTS.md is not a random note, but a well-structured knowledge base. Common categories include project architecture, technical constraints, code codes, known traps (Gotchas), decision-making records (ADRs).



Obsolete knowledge is more dangerous than lack of knowledge. As projects evolve, some early constraints may no longer apply, and some technical decisions may have been overturned. Periodic review and clean-up of AGENTS.md is key to maintaining their effectiveness.



Two-way editable. AGENTS.md is not only a memo written by Agent to itself, but also between humans and Agent"Knowledge compacts". Humans can directly edit AGENTS.md to convey preferences to Agent"I don't like the three-dollar expression."), binding ()"All APIs must use RET style"I'm not sure what I'm talking about, I'm not sure what I'm doing."Focus on error handling during code review.").







## 06 Find current information with search and MCP



The third limitation of the standalone model is..."Unable to acquire real-time knowledge"WebSearch+MCP is the antidote to this limitation.



### AGENTS.md's Best Practices



Every large-language model has a knowledge cut-off date. The world after that date is a blank for models.



This may not hurt much in everyday chats, but it is a serious constraint in professional work. Imagine these scenes:

- You asked Agent to debug you a bug, and this bug repair program was released after modeling.
- You got Agent to write an integrated plan, and the target, API, made Breaking Change last month.
- You got Agent to analyze the dynamics of the competition, which just released a new product yesterday.



In these scenes, standalone models not only don't help you, but may also give the wrong answer confidently with outdated information -- that's the difference."I don't know."More dangerous.



### WebSearch: Open the door to information

WebSearch gives Agent the ability to search the Internet so that it can access new information after training data. It's a fundamental solution."Obsolete knowledge"Question.

But Web Search is not just..."Take a search API"So simple. A good WebSearch component needs to address the following questions:

Query Build: The natural language expression of the model is not necessarily a good search query. Harness needs to help the model to convert vague intentions into precise search keywords.

Outcome screening: The results of the search engine return are mixed. Harness needs to help the model filter low-quality sources, giving priority to authoritative documents (such as official documents, RFCs, well-known technology blogs).

Content extraction: Web content usually contains a large amount of irrelevant information (advertising, navigational columns, sidebars). Harness needs to extract the core content and present it in a model-friendly format.

Information Integration: When Agent needs to integrate information from multiple sources, Harness needs to help it handle information conflicts, rearrange and sort.



### MCP: From"Search"Present."Connection"



If web Search let agent"Look."The Internet, so MCP allows Agent to..."Touch."Internet.

MCP is an open protocol launched by Anthropic at the end of 2024, which defines the standardized interaction between the AI model and external tools, data sources. You can interpret this as"USB interface for AI world"— As long as the tool follows MCP norms, it is possible to insert land to access any Agent supporting MCP.

MCP means: It's the one that put Agent"Perception Range"The database, Wiki, project management tools (Jira, Linear), code repository (GitHub), and monitoring systems (Datadog, Grafana) are extended from the open Internet to any programmable data sources and services.



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr7OMIFLxfJ9or9cdretgU5ibWBsA5icFoBGajByrgQgzOZKD1M2icek9Gcg6PK8E9DnJvicBSicDSWx0QDsa0FY542lM0MnN6l7r3y0/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=4)



### WebSearch+MCP synergies

Web Seach and MCP are both valuable individually, but their combination is really powerful.

For example: Agent needs to repair Bug in a production environment.

1. MCP connection monitoring system  ⁇  Retrieving error logs and stacking information
2. MCP connects to the code repository, check the code and recent history of change
3. WebSearch search for error information Finds if there are solutions to similar problems in the community
4. MCP Link Project Management Tool Check for any known problems
5. Agent consolidates all information  ⁇  Generates restoration programs and submits them to PR



Throughout the process, Agent is like an experienced SRE, travels across multiple sources, locates quickly and solves problems. This is not from a stronger model, but from the Harness layer of WebSearch + MCP.





## 07 Choose what goes into the context



If the first four components are for Agent to have limbs and senses, the context works to manage how its brain works efficiently.



This is the most important of Harness."Soft"A component - it does not involve specific tools or protocols, but rather input context on how to build and maintain models. But that's exactly it."Soft"Component, which has the greatest impact on Agent performance in practice.



### Context Rot: Context"Rotten."

In the long-run Agent session, a general but rarely discussed issue was Context Rot.

As the dialogue unfolds, a growing amount of information — early instructions, intermediate discussions, input outputs for tools to be used, false information and repair processes — is accumulated in context windows which, like sediments, leads to several serious problems:

- The true importance of the information is overwhelmed by redundancies. The model is distracted and the quality of the implementation of key instructions is reduced.
- There is a cumulative amount of contradictory information. Early decisions may have been overturned, but old information remains in context. Models may be between old and new information."♪ Swinging unsuspecting ♪"Outcomes of inconsistent outputs.
- Token was wasted. A lot of useless historical information occupied valuable context window space, leaving space for truly useful information to be compressed.
- Research shows that when there is a lot of irrelevant information in the context, even if the information is in the context, the ability of the model to extract and deduce is significantly reduced — what is called"A needle in a haystack"Practical version of the question (Needle in a Haystack).



Context Rot is not a theoretical problem, it is a real challenge for every Agent that runs for a long time. If you use Agent for complex tasks, you must have had the experience that at first Agent did a good job, but as the conversation grew, it started."Get stupid."– Forget the pre-arrangement, repeat the mistakes made before, and even give a contradictory answer to the same question. That's what Context Rot is working.



### Context Project Core Policy



The technical means to counter Context Rot are called"Context Project"(Context Engineering) It contains the following key strategies:

- Compression. Briefly compress the following in history. Replace lengthy tools with records with concise results summaries, and detailed discussion with final conclusions. This is like doing context-based things."Garbage collection".
- Tool Output Offload (Tool Output Offloading). Tool-calling outputs (especially large-band codes, logs, search results) are the main source of context expansion. Context Project stores these outputs into the file system, and retains only summary and file references in the context. Agent can reread the file at any time when detailed information is needed.
- Skills gradually loads. Different knowledge and capabilities are required at different stages of the mission. Context engineering will dynamically load and unload the associated Skill definition for the current mission phase. For example, in"Needs analysis"Phase of loading of product-related knowledge,"Encoding"Phase loads the relevant knowledge of the technology stack to avoid a one-time load of all information into the context.
- Layered context structure. Split the context into"Core level"(System Prompt, key constraints, always retained),"Work Layer"(Continues on current tasks, updated as required)"Historical Layer"(Summary of completed tasks, gradually compressed). Different layers of information have different life cycles and updated strategies.



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr7WtbJStiamUBQfdo5Nsh4Rm8Mwd9OrREhFHfRlvLodLic9hpYjGuuIRyDVkkN5vF8QyobtN9ROOkWL4ADZgH8897g85ltKMbOms/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=5)



### The context project is Harness."meta-capacity"



The context project has a special status - it is not a stand-alone functional module for Harness, but it affects all other components."meta-capacity".

The reading and writing operation of the filesystem requires context engineering to determine"Read what?"and"When do you read it?". The injection of memory requires context work to determine"How much?"and"What's in there?". WebSearch results will need context work to determine"What do you want to keep?"and"Throw what away?". The arranged sub-Agent communication also relies on context engineering to construct an efficient message delivery format.

Harness is essentially a delivery mechanism for good context work. Each component of Harness is ultimately addressing the same question: how to get the right information to the model in the right time, in the right way.

That's why."Context Project"This concept began to be replaced at the end of 2025."Prompt Project"Prompt projects are concerned about the impact of the project on the core of AI engineering."How do you write the instructions?"The context works are concerned"How to build all the information that the model sees."— The latter is much broader in scope and far-reaching in scope.



## 08 Coordinate work with hooks



The last component is Orchestration + Hooks. If the first five components are enhancing the capability of individual Agents, then the component is organizing multiple Agents into a system of coordinated combat.



### Why do you have to organize it?



When the complexity of the task exceeds the processing capacity of a single Agent, you need to split the task into multiple sub-tasks and assign it to different tasks."Child"Process, then summarize the results. That's how it's organized.

The core issues that were structured to be addressed included:

- Sub-Agent Schedule. Which sub-task should be assigned to which Agent? What is the dependency between them? What can be parallel and what must be symmetrical?
- Mission distribution. How can a big, vague task be broken down into a clear, small task? How can it be ensured that each sub-unit, Agent, has enough context to carry out its sub-mission?
- Model route. Not all sub-tasks require the strongest (and most expensive) model. Simple format conversions can be small models, and complex architecture designs require large models. The organiser needs to select the appropriate model according to the complexity of the task, balancing cost and quality.
- Results aggregate. How do you check consistency, resolve conflicts and merge into final output when multiple sub-Agent returns?



![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/ZRhjO8xAWr6PQJ5V8dGWkdeKXbiaKGfxW1xDeBlxqsESBiaictZfjib1Uu3ARfNqRbYolbsxvLe7jwGiag8EZFb9qNlEgr0h9mpBGoozRr0fewHY/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=6)



### Hooks: Injecting certainty

It's done."Who's doing what?"And Hooks solved the problem."Did you do the right thing?"Question.

In the software project, Hook is an automatic trigger mechanism when a given event occurs. In Age Harness, Hooks functions similar to that - insert a certainty check at the key node of Agent behaviour to ensure that the output meets expectations.

The typical applications of Hooks include:

- Lint check. After Agent generates the code, automatically run a loger check that the syntax and style are in line with the project. If not, Agent is required to fix it.
- Relay (Continuation). When Agent's single output is stopped because of token restrictions, Hook automatically detects the cut-off and triggers a renewal request to ensure the integrity of the output.
- Format binding. Ensure that Agent's output meets specific format requirements - JSON Schema validation, Markdown structural check, API response format verification, etc.
- Secure Filter. Before Agent performs sensitive operations (e. g. file deletion, database writing, external API call), Hook performs a rights check and security audit.
- Control of costs. Monitor token consumption and API call frequency, issue warning or limit when approaching the budget ceiling.



The core value of Hooks is that they bind probabilistic model outputs with certainty rules. Model outputs are essentially probabilistic -- they can generate the right code, they can make mistakes. Hooks in model outputs"Exports"A level has been set to intercept the disqualified output using certainty rules (e.g. lint rules, format verification) and to require a regeneration.

This one."Probability generation + certainty validation"The combination model is one of the most effective quality assurance strategies in the current Agent project. It makes full use of the creativity and flexibility of the model, while also blocking the quality floor through engineering.



### Evolution of the layout

Agent's presentation has evolved rapidly over the past two years:

- Linear Pipeline. The simplest way to organize is that AgentA 's output is directly transmitted as AgentB 's input. It applies to tasks with clear steps and a clear relationship.
- DAG Organization (Directed Acyclic Graph) supports parallel, non-dependent tasks with a dependency relationship between tasks defined to the GEO. More flexible and efficient than linear conduits.
- Dynamic Organization. Without predefined a full task map, it is the organizer Agent who decides what to do next based on the dynamic of the results of the previous step. It is the most flexible, but it is also the most difficult to control quality and cost.
- The hierarchy (Hierarchical Organization) can also be embedded in the set-up itself - a high-level setter manages several mid-level organisers, and each mid-level organises several executives. It applies to complex missions of super-large scale.

The choice of the configuration model depends on the complexity of the task, the degree of certainty and the real-time requirements. But whatever model is chosen, Hooks is an indispensable quality assurance mechanism.



## 09 Guide the agent with a system prompt



Following the discussion of the six main components, one cross-cutting element deserves separate discussion - Systems Prompt.

System Prompt is not Harness."Component 7"But it cuts through all six components."Neurological system"It plays four key roles in the Harness architecture:

### Define role boundaries



System Prompt tells the model"Who are you?"and"You're not."This is not a simple role-playing, but rather a definition of the capacity boundaries and behavioural constraints of Agent.



For example:"You're a front-end developmenter for Agent, focusing on the React ecosystem. When users have a demand for a back-end, they are advised to use a specific back-end Agent."Such a definition helps Agent focus on its areas of expertise and avoids producing low-quality results in areas that are not.



### Injection of knowledge in the field



Yes, Systems Prompt."Zero cost"The first entry point for knowledge injection. The project context, technical stacking, core business logic - this information is written directly in System Prompt - ensures that Agent has the necessary field knowledge from the start of the first round of dialogue.



Of course, as discussed above, the capacity of Systems Prompt is limited. AGENTS.md takes over the function when the amount of knowledge in the field is beyond the reach of System Prompt. The two are complementary: Systems Prompt"I have to know.",Agents.md"Better to know.".



### Rules governing security



Systems Prompt is an Agent security policy."First line of defense.". which operations are permitted and prohibited; which data are readable and which are sensitive; and what to do with situations of uncertainty — these safety rules go directly through System Prompt"engraving"Enter Agent's mode of behaviour.



### Crosses all components



The impact of System Prompt is not limited to the model itself, but indirectly affects the working methods of all Harness components by defining the behaviour patterns of Agent:

- Impact on file systems: organizational norms and naming protocols for defining documents
- Impact Bash Enforcement: Limit the range of enforceable orders
- Impact memory writing: define the format and standards of knowledge records
- Impacting search behaviour: setting priority sources and credibility criteria for searches
- Impacting context management: defining priority and compression strategies for information
- Impact structure logic: particle size and collaborative norms for mission decomposition



In that sense, writing System Prompt is the design of Harness's behavior. A good System Prompt is like a good company charter -- it doesn't do anything directly, but it decides how everything is done.



## 10 Review the work as a user



Let's go back to the formula at the beginning of the article:

Agent = Model + Harness

If you're an AI engineer, product manager, tech manager -- if you're not the model itself -- then you're part of Harness.

You wrote System Prompt as a nervous system for Harness. You built the tool chain that's Harness's limbs. You designed the memory mechanism for Harness's long-term memory. Your optimal context strategy is Harness's attention management. The Hook rule you wrote is the bottom line for Harness's quality.

Over the past two years, industry spotlights have been on models – parameter size, benchmark scores, reasoning capabilities. But what really creates value in the production environment is not the strongest model, but the best Harness.

Models continue to progress, but progress is slowing down. At the same time, Harnesse's engineering space is hardly fully explored. How does the document system design maximize the efficiency of Agent?"Lifelong learning"?

The answers to these questions are not in the model's paper, but in Harness's engineering practice.

The model determines the minimum capacity of Agent, and Harness determines the maximum capacity of Agent.

Next time you debug the Agent, don't rush to change a stronger model. Let's see your Harness: Is the file system perfected? Is the sandbox safe? Is the memory mechanism working? Is the context corrupted? Is it reasonable?





# Eleven engineering ideas from Claude Code



## Global architecture: layered movement, not multiAgent peer-to-peer collaboration

Before you go deep into the modules, take a quick inventory of the overall design logic of Claude Code through a global chart.

![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_jpg/viasnlibZqap6tichiaPbOSlpTmwYfhiapnUxS1zCcmuUlHj3r8Lsb3Mhr6TMkqACqTe60M2p7ic2wOYlnXtL3JYlUZrqgBGPw3sTZYf7d1aoy8Tg/640?wx_fmt=jpeg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=1)

Claude Code's source code contains the concepts of Coordinator, Walker, and Fork, which at first glance look like a multiAgent Swarm system. But when you actually read the code, it's structured in layers, in other words, there's a primary loop at the top, and when you need it, it's a baby, and the kid's doing his job and handing it back. The whole is a top-down relationship, not multiple Agents.

From the chart, several key points can be seen:

1, **All models share the same engine.**

Whether it's a single Agent mode, or Coordinator's layout, or Worker, it's the same QueryEngine's Think  ⁇ Act  ⁇  Observe  ⁇  Repaat cycle. In other words, Claude Code does not write a separate run-off for more Agent, the difference between Coordinator and a regular Agent is simply a change of System Prompt.

2, **Coordinator is basically "A normal Agent with a Prompt"**

The same example of QueryEngine, which injects System Prompt into Coordinator, starts directing people to work; the usual Prompt, it works on its own. Mode-to-mode costs are very low.

**Three, Walker is a subprocess, not a peer.**

Each Worker is also an example of QueryEngine, running its own one-way cycle. Cordinator sends down a mission and goes through it after it's finished. <task-notification> XML returns the results. It's a parent-child relationship, not a multi-Agent texting Swarm.

**4. Memory systems run independently of the main cycle**

The three memory mechanisms, Context Company (short term), ExtraMomories (medium term), AutoDream (long term), operate separately next to the main cycle, and are then carried out on a case by case basis.

The following is broken down by module.

## Agentic Loop: One-way cycle completes most tasks

Claude Code is based on a one-way loop, in which most tasks can be accomplished, without having to start multiple Agents. Coordinator-Worker is the optional extension that can be achieved by mode switching on this basis, not the default architecture.

### QueryEngine: Core running engine

QueryEngine.ts is the core document of Claude Code, which manages the entire Agent life cycle: the status of the session, the call of tools, the access check, the Token tracking, all of which is in this document.

The basic structure of the cycle is as follows:

![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_jpg/viasnlibZqap7Vz4RfrCahXL6hfQar2CAyH4lfEgxbmzicj5ZGhtibJI7unmmUwYnqJwYLD3WPBicm1TCdLU3JX3GZbVapYDVAatWJTkMkDm2XCQ/640?wx_fmt=jpeg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=2)

There are a few notable features of this revolving project.

First of all,**The whole tool system is completely hand-stamped.**, without using LangChain, LangGraph, or any third party Agent. The registration, description, parameter validation, and call distribution of about 40 Tools are managed by QueryEngine. The benefits are entirely manageable, and the downside is a small workload, but for teams like Anthropic, controlability is clearly more important than development efficiency.

And second of all,**Tool calls are synchronized and reconnected**Claude API returns a tool call request, and QueryEngine goes to implement it, adds the output to the conversation history, and then transfers Claude API. The whole process is serial, without a line of different messages. The advantages of this design are simple, manageable, easy to debug, and a problem arises in looking directly at the call house.

Thirdly,**Every cycle has a visible consumption track on Token.**. QueryEngine will record how much token has been used in real time, judging how much space there is left in the context window. Once it approaches the upper limit, it triggers Context Company (detailed later in chapter III). This mechanism ensures that the task that runs for a long time does not collapse because the context spills over.

The following core circuloskeletal skeletal is streamlined from query.ts (1730):

```
// query.ts — queryLoop Core structure (simplified version, omitted error processing and fallback)async function* queryLoop(params: QueryParams) {  let state = { messages: params.messages, turnCount: 1, /* ... */ }
  while (true) {    let messagesForQuery = getMessagesAfterCompactBoundary(state.messages)
    // 1. Context compression (approximate) Token (Auto-activated on upper limit)    const { compactionResult } = await autocompact(messagesForQuery, /* ... */)    if (compactionResult) messagesForQuery = buildPostCompactMessages(compactionResult)
    // 2. Call Claude API,Fluid Reception Response    for await (const msg of callModel({ messages: messagesForQuery, tools, systemPrompt })) {      if (msg.type === 'assistant') assistantMessages.push(msg)    }
    // 3. No tool to call → End the cycle, return the results.    if (toolUseBlocks.length === 0) return { reason: 'end_turn' }
    // 4. Implementation tool → Collect results → Append to Dialogue History → Next round.    const toolResults = await runTools(toolUseBlocks, canUseTool, toolUseContext)    state = { messages: [...messagesForQuery, ...assistantMessages, ...toolResults], turnCount: state.turnCount + 1 }  } // while (true)}
```

The structure is very straightforward: compressed context, tuning API, running without a means, ending without ending the conversation. The entire 1730 line of query.ts essentially restores a layer of faulty bread outside this skeleton, fallback model switching, flow output, Token budget management, etc.

### Dynamic Prompt assembly: six-storey assembly

Claude Code's system tip is not a long dead string. Context.ts is responsible for real-time assembly Prompt, and the full context is spelled out from six different sources every time Claude API is called:

| Level    | Source                         | Contents                               | Update frequency            |
| ------- | ---------------------------- | ---------------------------------- | ------------------- |
| System  | Hard Encoded                       | Basic role definition, security rules             | Updates per version          |
| Mode    | coordinatorMode / workerMode | Coordinator/Worker/Normal Code of Conduct | Every mode switch        |
| Tools   | 40+ Tool Registration + MCP Dynamic Loading  | Tool Description and Usability Regulation                 | MCP when connected          |
| Project | CLAUDE.md                    | Project-level lasting memory                     | User/Agent Active Update |
| Git     | contact.ts read in real time          | Warehouse state snapshot (branch, change files)     | Each round of dialogue            |
| History | Dialogue History + Command Summary   | Context of Session                         | Each round of dialogue            |

The benefits of this layering are that each layer can be independently updated and not interfered with. For example, users access a new tool through the MCP, and simply update the Tools layer, without affecting the contents of the System and Project layers. For example, Agent switch from normal mode to Coordinator mode, simply replace the Mode layer Prompt, and the other five levels remain unchanged.

And that explains what we said earlier, "Coordinator is basically a normal Agent of Prompt," and the mode is only six layers.

### One Agent or more Agent.

A lot of technological communities in the country and abroad have been promoting the Agent architecture for more than a year, and there are many kinds of multi-agent frameworks. But from Claude Code's source level, it has returned to a very simple choice, by default.**Single Agent + Rich Tool Set**, the Coordinator-Worker is only enabled by mode switching when the task is really complex enough to require parallel processing.

This is in line with the logic I saw when I broke Manus: "Less case, more intelligence." For most of the actual tasks, the single Agent plus tool set options are much more stable than multiple Agents communicate with each other.

It's easy to think about it.**More Agent, the communication itself will introduce additional failure points.**For example, the message is lost, the state is inconsistent, and the loop is dead. The context of the single Agent is continuous and does not need to synchronize information between multiple Agents. As for expansion, Claude Code supports the dynamic loading of external tools through the MCP protocol, and the number of tools that Agent can use is not rigid in itself.

So what Claude Code does is not do more Agent, but most of the time it doesn't. What does it do when it really needs more Agent?


## Coordinator-Worker: MultiAgent configuration when needed

Claude Code's Coordinator-Worker is not another system independent of Agent Loop, but a program that can be activated by Prompt on the same QueryEngine, which opens when needed, and closes when it is not needed. The core job of Claudenator is not to separate tasks from others, but to understand what others do and decide what to do next.

### System hint for Cordinator

The getCoordinator SystemPrompt() function in CordonatorMode.ts returns a system Prompt that exceeds 370 lines. This Prompt is itself a multiAgent project specifications document, and several of the most critical designs are taken out below.

The four-phase workflows are defined in the Prompt of Coordinator as a clear division of labour (coordonator Mode.ts line 204-209):

| Phase                   | Executor           | Duties                                 |
| ---------------------- | ---------------- | ------------------------------------ |
| Research       | Worker (parallel) | Survey code library, location files, understanding questions       |
| Syrnthesis (Composite)      | Cordinator himself. | Reading findings, understanding problems, preparing implementation programmes |
| Implementation | Worker           | Targeted changes by programme, submission code         |
| Verification   | Worker           | Verify if the change is correct                     |

The most important thing here is that the Syndhis phase -- Prompt -- has a very strong tone, which clearly requires that this step be done by Cordinator himself (line 255-259):

> Always synthesize — your most important job. When workers report research findings, you must understand them before directing follow-up work. Read the findings. Identify the approach. Then write a prompt that proves you understood by including specific file paths, line numbers, and exactly what to change.

> You have to understand the results after Worker reports the results, before you can guide the follow-up. Read the results, analyze the ideas, and write a Prompt that proves that you understand -- it contains specific document paths, line numbers, and changes.

Next, Prompt gave a negative textbook (line 262-268):

```
// Anti-Text——Leathering accreditationAnti-pattern — lazy delegation)AgentTool({ prompt: "Based on your findings, fix the auth bug", ... })
// Positive examples——Accurate consolidated commandsAgentTool({ prompt: "Fix the null pointer in src/auth/validate.ts:42.   The user field on Session is undefined when sessions expire but the   token remains cached. Add a null check before user.id access —   if null, return 401 with 'Session expired'. Commit and report the hash.", ... })
```

The negative material points to a problem that is very common in practical projects, "**based on your findings, fix the bug**This is the way to put understanding into Worker, and Coordinator himself has not made any comprehensive judgment. The correct thing is that when Cordinator has read the results, he digests, understands, and gives Worker a precise instruction to do something with specific document paths, line numbers, and modifications.

Parallel is the core advantage. Prompt's Concurrence section (line 213) directly says:

> Parallelism is your superpower. Workers are async. Launch independent workers concurrently whenever possible — don't serialize work that can run simultaneously.

> Parallel is your superpower, and Walker is a step away. As long as the task is independent of each other, it should start at the same time, not intermingling the parallel work.



And it's also red-lined that read-only jobs (researches) can go in parallel, and only one Worker can change at the same time as a set of files.

### AgentTool:Fork and FreshAgent Choice

AgentTool/prompt.ts defines two models for subAgent. Fork mode inherits the full context of father Agent and shares Prompt Cache with father Agent, so call costs are low. Fresh Agent mode begins from zero and is appropriate for need"Independent perspective"And the scenes, like code review -- the reviewers don't want to see code with the presets of the implementers.

The source code provides a selection decision sheet (AgentTool/prompt.ts row 284-291), listing recommended practices for several typical scenarios:

| scene                           | Recommended Method                    | Reason                                   |
| ------------------------------ | --------------------------- | -------------------------------------- |
| The results of the study cover the documents to be modified. | Continue (continues the same worker) | Worker already has the context of the relevant file            |
| It's a wide-ranging study, but it's very narrow.     | Spawn fresh (New Worker)  | Avoid bringing research noise into the context of implementation           |
| Correcting failures or expanding recent work       | Continue                    | Worker, there's a wrong context. You know what I just tried.  |
| Verify another Worker just wrote the code   | Spawn fresh                 | A certifier needs a fully independent perspective and avoids predominance. |

Prompt also defines two interesting norms:

**1 Don't Peek**

 After the Fork returns, Coordinator does not read Fork's intermediate process files. Source Original (line 91): "Reading the transition mid-flight pulls the fork's tool noise into your context, which means the point of forking." - The peeking at Fork's work process introduces the tool call noise into Coordinator's context, which contradicts Fork's original intent.

**Two, Don't race.**

Fork is still running, Coordinator cannot predict or fabricate the results. Source Original (line 93): "Never fabricate or prepare fork results in any form — not as proste, sumrry, or structured output. " , do not fabricate the results of Fork in any form. If the user asks for progress before the Fork is finished, Coordinator should say that he is still running, giving up the state, and not speculating.


### Ultraplan: Remote Agent Organization

Commands/ultraplan.tsx also exposes a function marked ant-only (used internally by Anthropic). While not available to ordinary users, the structure model behind it is worth understanding.

![Pictures](https://mmbiz.qpic.cn/sz_mmbiz_png/viasnlibZqap7LEtF6DtMLH1IBc4Z4TELxWoxkhKXFrticicPUaxwbYSBu89ibqibGWwGiaAS8RxBld3priaFGMYlcOsTwDmfQCkbGhuRkj0Fcy6a9Q/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=3)

Ultraplan's process is one **Plan → Approve → Execute** The first step is to adopt the context of the local dialogue."teleport"The mechanism is sequenced and transmitted to a remote CCR (Claude Code) environment, producing a plan with a stronger model (Opus level, 30 minutes out of time). Step two, the programme is generated with a human approval to support the rotational mechanism. Step three, the approval is approved and implemented locally.

I think there are two features in this section that are worth noting: the Teleport mechanism addresses the problem of local resources not having enough for complex planning, but does not want to upload the whole set of codes up to the cloud. It is simply transmitting the context of the conversation, without the code. The two are the separation of models for planning and implementation, planning with strong models (high cost, low frequency) and implementing fast models (low cost, high frequency).

This is the pre-sale offer I introduced earlier.**The drafts are generated, the boss reviews, downloads the quotations.**The three phases are actually the same model.



## Three layer memory system: short-term compression, medium-term extraction, long-term integration

Claude Code has three independent memory management mechanisms that address short-, medium- and long-term memory issues. This part of the story is a subject of much discussion outside the world before the leak, and it is one of the most technically expensive parts of the leak I think.

### Context Company: 9-Structure Summary

Servicees/compact/prompt.ts (375 lines) define the full logic of the context compression. When the context of the dialogue is close to the Token ceiling, Claude Code not simply intercepts historical news, but uses a dedicated LLM call to compress the history of the dialogue into a structured summary.

This summary has strict 9 paragraph format requirements:

```
1, Primary Request and Intent(Main needs and intentions)
2, Key Technical Concepts((Key technical concepts)
3, Files and Code Sections(Documents and code clips involved, including actual codes)
4, Errors and fixes((a) Mistakes encountered and repair programmes)
5, Problem Solving(the problem resolution process)
6, All user messages(All user messages, keep article by article, not missing)
7, Pending Tasks(To-dos)
8, Current Work(Current working state)
9, Optional Next Step(Optional next step, including direct quotations from the original dialogue, to prevent the task from drifting)
```

Here are two details of the project that deserve to be carried out:

The first one is... **ScratchPad Mechanism**

When the summary is generated, the model first <analysis> The tab contains an analytical draft that is used to combo ideas and improve the quality of the summary. When the production is completed, the forumcompactSummary() function automatically strips the draft out of the context and does not allow it to enter the formal context. That is, extra token consumption is exchanged for higher quality summary outputs, but these extra Tokens do not occupy context windows for long periods.

The second one is... **Partial Compaction**

Claude Code does not compress the entire history of the dialogue into a summary, but only the old elements that are in front of it, retaining the original rounds of dialogue in recent rounds (controlled by the parameters of recentMessesPresserved). This way, the recent context is not reduced to a loss of detail, and the forward context becomes a high-density structured summary.



### ExtratMemories: Backstage AutoMemories

Servicees/extraamoryMemories/prompts.ts defines a backstage run sub-agent Agent, which operates independently as a fork in the main dialogue, and automatically extracts information from the dialogue that is worth long-term preservation.

This mechanism has one.**Prejudge**: If the master Agent has written memory files (tested by HasMemooryWritesSince) during the dialogue, the extractMemories will skip and not repeat them. Only if the master Agent does not write memory will it intervene automatically.

There's a strict constraint at the enforcement level, namely, turn button. ExtracMemories require that all memory files that may need to be updated be paralleled by Read and Write is not allowed alternately. This constraint ensures the atomicity of memory updates and avoids the problem of reading to semi-update status. Memory itself distinguishes between personal memory and team memory, and writes into different file paths.

And this is what I mentioned in the article I wrote about the Project on the Industrial Knowledge Bank.**Forced feedback, data accumulation, continuous optimization**"Close is the same idea, the difference is that Claude Code fully automates the ring, and users do not need to do any feedback on their own initiative, so the system can extract valuable information from the conversation itself.



### AutoDream: Memory integration

Servicees/autoDream/consolidationPrompt.ts defines a function called Dream. Simply put, Claude Code automatically collates and merges existing memory files when Agent is free.

This process is implemented in four phases. **Orient (location)**,ls Memory Catalogue, read the Memory.md index file, and find out what's in the current memory. **Another request signal (collecting new signals)**, the newly generated information from the recent session transfer. **Consolidate**, merge new signals with old memories, remove conflicting old memories, and convert the relative date "last week" into an absolute date, avoiding semantic distortions after a long time. **Prene and index (cut and index)**, ensure that the Memory.md index file does not exceed 200 rows or 25KB.

This design seems to draw on the study of sleep and memory integration in cognitive science, where the brain is able to sort out short-term day memory during sleep, turning useful into long-term memory, and eliminating useless. Claude Code uses a similar walk, doing the same thing when Agent is not busy, and has to say it's a good idea.

### Three layers of synergy.

For ease of understanding, I have organized the synergy of the three layers of memory system as follows:

| Memory Layer | Mechanisms               | Life cycle | Trigger Condition                  | Data carrier         |
| ------ | ------------------ | -------- | ------------------------- | ---------------- |
| Short-term   | Context Compaction | Single Session | Automatically triggers when approaching Token ceiling | Summary during the dialogue       |
| Medium term   | ExtractMemories    | Multisession   | Run backstage after each round of dialogue    | CLAUDE.md file   |
| Long-term   | AutoDream          | Cross-project   | Agent is free to walk by step      | MEMORY.md+ Index |

Compare the current market-based Agent frameworks, such as the Chuckpointer in LangGraph, the Memoory in CrewAI, Claude Code, with a much higher degree of automation and structure. Most of the framework's memory functions are still in the storage phase of the conversation history, while Claude Code is a complete closed loop that has been automatically extracted, automatically integrated, and automatically trim.

## Project details: a few low-profile but practical designs

Apart from the architecture, there are a lot of details in the source code, which I'm going to tell you in private. Each one is not big, but it shows how many pits the claude code team has stepped on in the production environment, and I think it's most useful to pick out some of the ones below.

### Agent list changed from Inline to Attachment: 10.2% Cache Token

AgentTool/prompt.ts has a function called shouldInjectAgentListInMessages() that deals with the injection method of the Agent list.

The original approach was to write the currently available AgentTool 's tool description (tool description). But the problem is that the Agent list changes when MCP client connections, plugins are loaded, privileges are changed. The change in the list changes the description of the tool, the change in the description of the tool, and the loss of the entire tils-block 's Prompt Cache.

Specific quantitative data are recorded in the source note (AgentTool/prompt.ts 53+atachments.ts 1482):

> "The dynamic agent list was ~10.2% of fleet cache_creation tokens: MCP async connect, plugin load, permission changes all mutate the list..."



> The solution is to take the Agent list out of the tool description and feed it into the conversation with this information. This tool description becomes static, and Cache will not expire because of changes in the Agent list.

This idea of optimization is really common, and any scenario used for Prompt Cache should move the content of frequent changes from within the Cache border to outside the border.

### Jitter Design for Cron Schedule: Avoid the whole point

ScheduleCronTool/prompt.ts has a very small but smart design. When users say, "Call me at 9 a.m. every morning", ClaudeCode does not set the cron expression to 0.9***, but it moves away for a few minutes, for example, 578*** or 3.9**.

The reason is straightforward, and all users around the world say that the "9 Point" will be mapd at 00, and if there is no deviation, the API request will explode at the whole point, creating pressure peaks at the service end. Prompt writes in the original:

> "Pick a minute that is NOT 0 or 30... the user will not notice, and the fleet will."



Users do not notice whether the alarm is issued at 8:57 or 9:03, but the service-end load curve is much smoother. The user's unsure but system-benefiting design is very useful in high-symmetry enterprise-level applications.

### NO_TOOLS_PROAMBLE: Prevent models from adjusting tools when they should not.

Services/compact/prompt.ts 12-26 lines have a very representative detail of the project.

Context Company is implemented through the Fork Main Dialogue. Fork will inherit the complete tool set of parent dialogues, which is designed to hit Prompt Cache. But the summary task itself does not need to call any tool, but only a model output text.

The problem is that the Sonnet 4.6+ generation model sometimes advocates to call the tool, even though the Prompt end has already written not to call the tool. Once the call is rejected (because maxTurns: 1 limits only one round of opportunity), the whole round compression fails, and it can only be downgraded to the flow-based Fallback.

The exact failure rate is recorded in the source note (compact/prompt.ts line 16):

> "2.79% on 4.6 vs 0.01% on 4.5"

That means that on Sonet 4.6, almost every 36 times, a compression fails because the model calls the tool without permission. The solution is to add a strong NO_TOOLS_PROAMBLE at the top (not at the end):

```
CRITICAL: Respond with TEXT ONLY. Do NOT call any tools.- Do NOT use Read, Bash, Grep, Glob, Edit, Write, or ANY other tool.- Tool calls will be REJECTED and will waste your only turn — you will fail the task.
```

**Place constraints at the beginning of Prompt instead of at the end**It's because the model is the most focused on the beginning of Prompt. I've often been able to prove that the key constraints are written in the front and are much more effective than in the back.

### Eliminates the compilation of Feature Flegs

Claude Code controls functional switches by a function provided by bum:bundle, such as feature ('VOICE_MODE'), feature (`KAIROS'), feature (`COORDINATOR_MODE'), etc.

This mechanism and the normal running time is different from the normal running time feature flag. It is a compilation-based Dead Code Elimination, which means that if a feature flag is closed, the code is completely removed at the compilation stage, and this part of the construction product does not appear at all. It does not take up memory, does not judge the cost of branching, and the development team can develop multiple unpublished features in parallel with the same code repository, without interference.

The leaked features, namely ProACTIVE, KAIROS, DAEMON, Voece_MODE (Voice Interactivity), MONITOR_TOOL (Monitoring Tool), etc., have been coded, but control non-public exposure through feauty flag.

## Engineering perspective: from Prompt Engineering to Harness Engineering

After looking at Claude Code's source code as a whole, what I felt most was not how convenient a particular technique was, but rather how well the source code reflected a trend that was taking place in the industry.

### Three Stages of Evolution

Personally, the focus of large model application development has undergone three phases of migration over the past three years:

In 24 years, the most talked about on the market was Prompt Engineering, which is how to write a good structured hint to get the model out more accurately. The central assumption of this phase is that the model can give the good one if it's good enough.

In 25 years, the debate on the subject began with a lot of context-based work, focusing on how to manage, compress, preserve, and communicate context information so that models do not forget to operate over a long period of time. Claude Code's three layers of memory are also typical of this phase.

In 26 years, a larger concept began to be discussed, which is whether it's been in the middle of nowhere or in the middle of nowhere. **Harness Engineering**The core idea of this concept is that the model itself is evolving rapidly, but the differences in model capabilities are narrowing, and it really determines whether an Agent system can operate in a stable environment, not the model itself, but the whole control system built around the model. The system includes tools organization, memory management, error restoration, downgrading, authority control, observational, etc., which the industry calls Harness.

And the final sentence is:**Agents aren't hard; the harness is hard.**♪ Do Agent not hard, hard is do Harness. ♪

### Claude Code's coverage of three phases

Looking back at Claude Code's source code, it's complete coverage of these three phases.

**Prompt Engineering Level**, it has a carefully designed multilayer Prompt assembly (System / Mode / Tools / Project / Git / History Six Dynamic Collapse), a Coordonator's 370-line system hint, and a detailed Fork specification in AgentTool.

**Context Engineering Level**, it has a complete three-layer memory system (Commation for short-term compression, ExtraMomories for medium-term extraction, AutoDream for long-term integration), some of the retention mechanisms for Partial Company, and some of the mechanisms used to keep it in place. <analysis> Scratchpad quality optimization.

**Harness Engineering Level**And it's got no_TOOLS_PROAMBLE this."**Prompt constraints  ⁇  code verification  ⁇  down to bottom**"three layers of protection, with the Jetter design of the Cron schedule, with the custom flag compiled and eliminated, with the maxTurns rigid rotor limit, and with the Prompt Cache precision management.

These three dimensions are not an incremental relationship, but they are all related to different levels. Prompt's handler is talking to models, Context's handle is what models remember, Harness is about models that go wrong.

### Three modes of moving to the business scene.

And finally, I think three generic models can be derived from this source code, which is of direct reference value for large enterprise-level model applications.

The first is three layers of protection:**Prompt constraints  ⁇  code verification  ⁇  down to bottom**Claude Code can see this pattern at every possible error. For example, NO_TOOLS_PREAMBLE uses the Prompt binding model without calling the tool, maxTurns:1 Limiting only a round of opportunities by code, and downgrade to Fallback if it fails. This is a three-tier SKU verification (Prompt Forced Code Checking Auto-Replacement Round) designed in the Agent project that I introduced earlier. Prompt cannot be expected to be 100% restraining model behavior, and any key logic must have code-level bottoms.

The second one is...**Separation of reasoning and enforcement**Claude Code's structure cuts across one principle: LLM is responsible only for reasoning and decision-making, format processing, computing, file manipulation, and the certainty is assigned to the code. The Company's formatcompactSummary() format cleansing, Coordinator makes a comprehensive judgement and Walker does the exact execution, and the LLM understands in the Cron schedule"9 a.m. daily"The code is for the Jitter offset. This is what I insisted on in the quote Agent."Template + JSON Fill"The principles are fully consistent, and in a serious production-type scenario, LLM is responsible for content generation, templates for formatting constraints and codes for logical validation.

The third one is...**Unsensitized data flyer**In many of the previous projects, feedback to optimize closed loops required active user involvement, such as mandatory feedback from quotes Agent to download, and a bit of praise/stepping from the manual knowledge base. Claude Code's ExtractMemories fully automated the closed loop without any extra operation by the user, and the system itself extracts valuable memories from the conversation and sustains it. The best way to collect data is to allow users to contribute data naturally in the course of their work.
