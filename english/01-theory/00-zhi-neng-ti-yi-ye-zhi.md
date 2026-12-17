<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/00_%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8.md -->

# An agent at a glance

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/00_%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8.md)

An agent takes a goal, chooses a step and checks what happened. A travel agent might check the weather before it suggests a walk.

**Discuss**  If the weather service fails, what should the agent tell the user?

---

Imagine you ask for a day trip. The agent needs a goal, a way to check local conditions and a way to report what it finds. Follow the arrows in the figure.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-0.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.1 An agent observes its environment, acts and checks the result.</p>
</div>


## How does an agent work?

Think about a delivery robot. Its **environment** includes the road, people and traffic lights. Its **sensors** report what is nearby. Its **actuators**, such as motors, let it move or stop. **Autonomy** means it can choose a next step within its rules.

A software agent follows a similar loop. It reads a request, calls an allowed tool and checks the result. If a route is blocked, it can look for another route. When it reaches the goal or needs help, it stops.


## Traditional agents

Current<strong>Large Language Model (Large Language Model, LLM)</strong>Before the hot tide, the artificial intelligence pioneers had explored and constructed the concept of "smart" for decades. These are the paradigms that we now call "traditional intelligence," not a single static concept, but rather a clear evolution from simple to complex, from reactive to active learning.

The starting point for this evolution is the simplest structure.<strong>Reflecting agent (Simple ReflexAgent)</strong>. Their decision-making core consists of the "condition-action" rule, clearly designed by the engineer, as shown in Figure 1.2. This is the case with the classic thermostat: if the sensor senses a room temperature above the given value, the cooling system is activated.

This intelligence is entirely dependent on current sensory input, without memory or prediction. It is like a digital instinct, reliable and efficient, but therefore unable to cope with complex tasks that require understanding the context. Its limitations raise a key question: What do intelligence do if the state of the environment is not sufficient to provide the full basis for decision-making?

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-1.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.2 Logical chart of decision-making by simple reflector intelligence</p>
</div>


To answer that question, researchers introduced the concept of "state" and developed it.<strong>Model-based reflector intelligence (Model-Based ReflexAgent)</strong>. This kind of intelligence has an internal one.<strong>World Model</strong>For example, an auto-driving car that runs in a tunnel, even if the camera is temporarily undetected in front of the vehicle, will maintain its internal model for judging its existence, speed, and estimated location. This internal model gives the intelligent a primary "memory" that allows them to make their decisions no longer based on instant perception, but on a more coherent and complete world.

However, it is not enough to understand the world, and agents need to have clear goals. This contributes to this.<strong>Target-based agents (Goal-BasedAgent)</strong>Unlike the first two, its behavior is no longer passive reaction to the environment, but proactive and predictable choice of actions that can lead to a particular future. The question that such intelligents need to answer is, "What do I have to do to achieve this?" The classic example is the GPS navigation system: your goal is to reach the company, where agents plan for the best path by searching algorithms (such as A* algorithms). The core capabilities of such intelligents are reflected in the consideration and planning of the future.

To go further, the real world's goals are often not the same. We want not only to get to the company, but also the shortest time, the least fuel-efficient journey, and to avoid congestion.<strong>Utility-Based Intelligence</strong>And then it comes up. It gives every possible state of the world a useful value, a value that represents satisfaction. The core goal of intelligence is no longer simply to achieve a particular state, but to maximize the desired effect. It needs to answer a more complex question: "What behaviour brings me the most satisfactory result? " This architecture enables intelligents to learn to balance conflicting goals and to bring their decisions closer to human rational choices.

So, the core decision-making logic of the intelligent that we are discussing, whether rules, models, or utility functions, is still dependent on the a priori knowledge of human designers. What if the intelligent are able to learn independently, not by default, by interacting with the environment?

Here it is.<strong>Learning Intelligence (Learning Agent)</strong>♪ The core idea, and ♪<strong>Enhanced Learning (Reinforcement Learning, RL)</strong>A learning intelligence contains a performance component (i.e., the types of intelligence that we discussed earlier) and a learning component. Learning elements constantly modify the decision-making strategy for performance components by observing the results of their actions in the environment.

Imagine an AI that learns to play chess. It may start with a random fall, and when it finally wins the next game, the system will give it a positive reward. Through a lot of self-playing, learning elements will gradually discover which chess paths are more likely to lead to final victory. AlphaGo Zero is a landmark achievement of this idea.

From simple thermostats, to cars with internal models, to navigation that can chart the course, to decision makers who can weigh the benefits and the disadvantages, to learners who can evolve by experience. This evolutionary path shows the development of traditional artificial intelligence on the path to building machine intelligence. They provide a solid and necessary basis for our understanding today of a more cutting-edge paradigm of intelligence.

## How language models changed agents

Here.<strong>GPT(Generative Pre-trained Transformer)</strong>The emergence of large language models is significantly changing the construction methods and abilities of agents. LLM intelligents driven by large language models, whose core decision-making mechanisms differ in nature from traditional ones, thus giving them a whole new set of characteristics.

This shift can be seen clearly in the comparison of the core engines, sources of knowledge, interactions, and so forth, as shown in table 1.1. In short, the ability of traditional agents is derived from the evident programming and knowledge-building of engineers, whose behaviour patterns are defined and border-bound, while LLM agents, through pre-training in big data, have acquired hidden world models and powerful emerging capacities that enable them to respond to complex tasks in a more flexible and common way.

<div align="center">
  <p>Table 1.1 Core comparison of traditional intelligence with LLM driven intelligence</p>
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-2.png" alt="Course illustration" width="90%"/>
</div>


This difference allows LLM agents to deal directly with high-level, vague, context-filled natural language commands. Let's use the example of a "smart travel assistant."

Prior to the appearance of LLM intelligence, planning travel usually means that users need to switch manually between a variety of specialized applications (e.g. weather, maps, booking websites) and that users themselves play the role of information integration and decision-making. A LLM agent can integrate the process. When receiving vague instructions such as "Planning a trip to the door", it works in ways that reflect the following:

- <strong>Planning and reasoning</strong>: The intelligent first breaks this high-level goal into a series of logical sub-tasks, such as:`[Confirming a travel preference.] -> [Query destination information] -> [Development of a draft schedule] -> [Reservation of ticketing accommodation]`. This is an inherent model-driven planning process.
- <strong>Use of tools</strong>In carrying out the planning, the intelligent identifies the information gaps and proactively calls for external tools to fill them. For example, it calls the weather query interface for real-time weather and, based on the information "forecasting rain", tends to recommend indoor activities in subsequent planning.
- <strong>Dynamic Amendments</strong>: During the interactive process, the agents perceive user feedback (e.g. "the hotel exceeds budget") as a new constraint and adjust subsequent actions accordingly, research and recommend options that meet the new requirements.<strong>Check out the weather, schedule, hotel booking.</strong>The process demonstrates its ability to modify its own behaviour according to context dynamics.

In short, we are moving from developing specialized automation tools to building autonomous problem-solving systems. The core is no longer code-writing, it is directing a common "brain" to planning, action and learning.







### The evolution combo of the Big Model driven Agent

Agent's capabilities do not arise once. The model acquires external call capabilities before these requirements are organized, long-term and long-term online.

**2022, ChatGPT, when the product was on fire.**The model is based primarily on knowledge available to answer questions and cannot proactively call external tools or perform operations on its own.[Prompt Engineering](https://javaguide.cn/ai/agent/prompt-engineering.html) It was the most important way to use it: to make the constraints and context clear, the output would be more stable.

**In mid-2023, when the Fund Calling appeared, things began to change.**

function calling allows LLM to access external API; RAG connects the external knowledge base into the response process. Early attempts like AutoGPT come along, but they are often repeated in multi-step missions, or even trapped in an infinite cycle.

**At the end of 2023, attention was paid to the organization.**

React is beginning to be widely used: the model selects the action according to the current state, reads the tool back and continues to judge. Many Agent's division of labour also moves into practice at this stage, for example, by handing over planning, implementation and inspection to different players.

The platforms Coze, Dify and others have been using DAG (with a no-ring map) to limit the implementation path by adding to the early programmes of full autonomy an observed and controlled flow boundary.

**At the end of the year, standardization and polymorphism began to become important.**

[MCP protocol](https://javaguide.cn/ai/agent/mcp.html)Starting with tool access fragmentation, Computer Use expands the scope of implementation to a graphical interface. Programming tools such as Cursor, Claude Code and Codex are also gradually linking the coding library to the same task chain, where the "Vibe Coding" is discussed more widely.

**In 2025, Agent began moving in the direction of long mission execution.**

At this stage, Agent begins to take on a long task beyond a dialogue: receiving tasks, running processes, leaving results. Single Prompt cannot stabilize coverage of such tasks. Fixed processes, context, templates, scripts, and validation rules are sealed as Skills, so that similar tasks can be loaded on demand.

**By 2026, Agent had begun to be closer to a long-term online digital work module.**

OpenClaw projects like this push Skills and Heartbeat into a more visible position.

Skills is responsible for sealing capacity, Heartbeat cyclically awakening Agent to check news, handle tasks or update. It is a time-awakening, not a continuum of consciousness; local data sovereignty does not represent absolute security. Agent, who can install Skill, access documents and execute scripts, must face the risks of access, sandboxes and supply chain.

It's driving Harness Engineering. It can be seen as `Agent = Model + Harness`: Models are responsible for reasoning and generation, and Harness provides an implementable, observable, recoverable and verifiable operating environment. The focus thus extends from model parameters, context lengths and Prompt techniques to engineering environments outside the model.

The ability to build memory, predict capabilities, and extend from the digital world to physical robots is still advancing. The year is just an understandable slice: real products tend to have multiple phases at the same time. The more obvious watershed remains in 2023, when models gradually acquire the capability to perform external operations from the generation of text.

### Agent core structure disassembly

After receiving a request for a "slowening of services", an Agent may read the surveillance, then send the findings to the person in charge, based on the alarm log. Each step depends on the evidence that is available in the first place. Frameworks such as LangChain contain such processes, and the bottom is usually a cycle of constant reading, selection of actions, and writing back results.

AI Agent is a software system that senses the environment, makes decisions and executes actions. LLM processes intent and decision-making, tools perform external operations, and memory preserves current tasks and historical information. Compares to chat robots that generate only responses, it keeps observing and adjusting during the mission until the end conditions are met.

The usual split methods are:**Agent = LLM + Planning + Memory + Tools**.

![AI Agent Core Architecture](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-core-arch.png)

- **Planning**The LLM dismantles the target according to the current task; the Chain-of-Thought (CoT) suggests that the technology should break down the reasoning process into steps and reduce the direct giving of unexplored conclusions.
- **Memoory.**Short-term memory is usually kept in context history and is used to maintain continuity of dialogue; long-term memory is often carried out by external knowledge bases such as vector databases or knowledge maps, which are used to retrieve information accumulated in the past.
- **Tools**The results must be added to the context and become the next round of Observation; otherwise, the model does not see feedback from outside operations and no subsequent action can be judged

### How does the agent loop work?

Agent Loop runs this feedback chain consecutively. Each round starts with LLM to select the action according to the context, then executes the tool and writes back the result; exits when the task is completed or the condition of the stop is struck.

![Agent Loop workflow](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-loop-flow.png)

Loop initially loads System Prompt, a list of tools and user requests. The model is then selected between " Direct Response " and " Call Tool " ; the results of the tool are written back in context until the model no longer requests the tool.

The maximum iterative rotation is usually in 10 to 20 rounds, which can also be terminated by Token consumption. This boundary is used to prevent miscalculation from bringing the mission into an infinite cycle.

The context is more likely to run away as the results of each round grow longer and the key information is diluted. Context Engineering deals with the screening and organization of this information. LangChain, LlamaIndex, Spring AI offers different packagings that do not bypass this Loop.



# Chapter II. Planning Section

A modern agent, whose core ability is to connect the reasoning of large language models to the outside world. It can understand user intentions, dismantle complex missions, and ultimately achieve its goals by using a range of "tools" such as code interpretors, search engines, and API.

In order to better organize the process of "thinking" and "action" of agents, industry has developed a number of classic architecture paradigms. In this chapter, we will focus on the three most representative of them, and move from zero to zero:

- **ReAct (Reasoning and Acting):** A paradigm that closely combines "thinking" and "action" to allow agents to think and do as they please, to adjust dynamically.
- **Plan-and-Solve:** A paradigm of "rethinking back" is one in which agents generate a complete plan of action and are then strictly enforced.
- **Reflection:** A paradigm that empowers intelligent individuals to "reflect" and optimizes results through self-criticalness and revision.

Before you know it, look at the big model Cot technology.



## Planning Mechanism Technical Basis: The Thinking Chain (Chain-of-Thought, COT)

### Core definitions and origins

The term COT (Chain-of-Thought, Thinking Chain) is mainly derived from Google Research's 2022 paper:

> **"Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"**
>  Jason Wei, Xuezhi Wang, etc.
>  Published in **NeurIPS 2022**

Address of paper:[NeuIPS official paper page](https://proceedings.neurips.cc/paper/2022/hash/9d5609613524ecf4f15af0f7b31abca4-Abstract-Conference.html?utm_source=chatgpt.com) ｜ [arXiv](https://arxiv.org/abs/2201.11903?utm_source=chatgpt.com)

The core ideas in the paper are:

> Let the big model take a series of intermediate steps of reasoning before giving the final answer.

Normal tip:

```
Problem → Answer
```

COT tip:

```
Problem → Intermediate reasoning steps → Answer
```

**Thinking chain.**(`Chain-of-Thought`, `CoT`It's a way to lead.**Large Language Model**Generate intermediate reasoning steps to enhance the indicative approach to complex mission performance. The core idea is that**Less sample learning**(`few-shot learning`) by displaying input to output**Full reason path**Instead of providing only the final answer, the logical reasoning of the model is activated. Small sample learning is a learning way in which the model can quickly adapt to new tasks and learn effectively, in a situation where training data are limited, in which the model understands and generates a process of reasoning, thus improving its performance in complex missions.

**Critical breakthrough.**:

- **Emergence**: Only when the number of model parameters reaches the tens of billion level,`CoT`It's not gonna be effective until, for example, you know,`PaLM-540B`In the mathematical reasoning mission.`GSM8K`Accuracy on top of**17%**Raise To**58%**;
- **Explanatory**: Intermediate reasoning steps to make model decision-making transparent and to facilitate debugging errors.

### Core principles and strengths

`CoT`By simulating the human step-by-step process of thinking, complex tasks are broken down into sub-steps. For example, when addressing secondary equations, the model will gradually implement the following (example):

```
1. Identification of equation type:x² - 5x + 6 = 0(Standard secondary equation formax²+bx+c=0)
2. Intersection: Looking for satisfactionm×n=6andm+n=-5Number (%)-2and-3)
3. Build equation:(x-2)(x-3)=0
4. Applying zero-multiplier theorem:x=2orx=3
5. Validation of correctness of solver: confirmation of result by proxy equation
```

![COT](https://www.ibm.com/content/dam/connectedassets-adobe-cms/worldwide-content/creative-assets/s-migr/ul/g/32/6a/chain-of-thoughts-image3.jpg)

**Comparison with traditional tips**

| **Methodology**   | **Output Form**  | **Apply scene** | **Performance**     |
| :--------- | :------------ | :----------- | :--------------- |
| `Standard Hint` | Direct output answer  | Simple task     | Low (dependent on intuition)   |
| `CoTHint`  | Answer + step-by-step reasoning | Complex reasoning. | High (dependent on logical chain) |

It's not like we're talking about a lot of people.`CoT`For tasks that require multistep reasoning (e.g., mathematical issues GSM8K), the accuracy rate is higher than the standard hint**2-3**More than twice, or even more than traditional methods of monitoring learning.

**The difference between a hint chain and a thought chain.**

**A hint chain.**(`prompt chaining`It's more basic. `CoT` Twisting form, where `AI` You are advised to generate a response based on the given context or question.`CoT` Not only does a reminder generate a coherent and relevant response, but it also requires `AI` From the beginning, complete logical reasoning is constructed, including premises and conclusions. `CoT` The hint is designed to create a comprehensive and logical argument that will break the boundaries of AI's ability to solve problems.

Imagine if AI was asked, "What color is the sky?"`AI` And you can generate a simple, direct answer, like, "The sky is blue." `CoT` Tip Request `AI` Explain why the sky is blue.`AI` First, you define what "blue" means (a original color), then you extrapolate that the sky is blue because the atmosphere absorbs other colors. This answer reflects AI's ability to build logic.

![prompt chaining](https://www.ibm.com/content/dam/connectedassets-adobe-cms/worldwide-content/creative-assets/s-migr/ul/g/26/b0/prompt-chaining-example.png)

**A hint chain versus a thought chain**:

| **Characteristics** | **A hint chain.**       | **CoT**  |
| :------- | :--------------- | :----------------- |
| Objective     | Optimizing the quality of individual responses | Build full logic   |
| Logical depth | Step-by-step reasoning         | Multistep symbolic reasoning     |
| Explanatory | Low               | High (presentation of intermediate steps) |

##  How ReAct combines action and feedback

### Theory

REAC is Reassoning + Acting, the classic agent paradigm, presented by Shunyu Yao and others in 2022, and presented by["ReAct: Synergizing Reasoning and Acting in Language Models"](https://react-lm.github.io/).

> Yao S, Zhao J, Yu D, et al. React: Synergizing reasoning and acting in language models[C]//International Conference on Learning Representations (ICLR). 2023.

The core idea is to mimic the human way of solving problems.<strong>(Reasoning)</strong> and<strong>Action</strong> A visible combination forms a "think-action-observation" cycle.

Many of the Agent modules in frameworks such as LangChain, LlamaIndex and AgentScope can see the shadow of this paradigm.

It is intuitive: the model starts with one step in reasoning, gets feedback from the external environment, then goes with the next step, and alternately.

LLM itself is prone to a lack of real-time information and to hallucinations. React makes it a "step-by-step" step, and continues to judge each step according to the return of the tool.

![ReAct-LLM](https://oss.javaguide.cn/github/javaguide/ai/agent/ReAct-LLM.png)

### Example:

The mission, for example, is to help me sort out the reasons why the user-service interface slowed down this morning and send the results to the person in charge.

Rect runs around like this.

It first looked at the surveillance of user-service in the morning and found that 9pm to 9:30 CPU ran to 98% while there were a lot of slow SQL alerts.

And then we went through the log along this line, and we pulled out the slow SQL, and we found it as a full, unindexed scan.

Then we'll check the head of the service. We'll find Wang Jianjiang in the address book. [wangjianguo@company.com](mailto:wangjianguo@company.com).

Finally, we'll check the report and send an e-mail.

This process is not written in the first place. If the surveillance shows memory OOM, the second step should be to check Head Dump instead of continuing to slow down SQL.

Rect's value is right here: it can constantly modify the direction based on evidence.

React usually needs these components to be matched when you land:

1. Historical context: preserving reasoning steps, execution actions, feedback observations
2. Real-time environment input, such as system alarms, user feedback, etc. external variables
3. LLM Logic Module: Responsible for logical analysis and next planning
4. Toolkit and skills pool, including atomic tools and Skills
5. Feedback observation mechanism, capture tool response and add context

![Rect Mode Process](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-react-flow.png)

Each step of Rect is driven by external observations, making it easier to trace the decision-making base than a one-time generation, and thus to reduce the judgement of departure from the environment. Correspondingly, multiple rotations increase response delays, depending on the reliability of the tools and Skills.

For example, surveillance, logs, analysis bottlenecks can be sealed as `diagnose_service_performance` Skill, returns a structured diagnostic summary to LLM. This does not require a recombining of atom steps at each time of the barrier.

###  Rect Workflow

Prior to the birth of React, the mainstream approach can be divided into two categories: one based on the "pure thinking" type, such as:<strong>Thinking Chain (Chain-of-Thought)</strong>It leads the model to complex logic, but it cannot interact with the outside world and is prone to factual illusions; the other is the "pure action" model, which directly outputs the actions to be implemented, but lacks planning and error correction capacity.

The trick of Rect is that it realizes that<strong>Thinking and acting are mutually reinforcing.</strong>. Think about guiding the actions, and the results of the actions are revised. To that end, the Rectangular model guides the model through a special prompting project, so that each step of its output follows a fixed trajectory:

- <strong>Thought (thinking):</strong> This is the "inner monologue" of a agent. It analyses the current situation, breaks down tasks, sets up plans for the next step, or reflects on the results of the previous step.
- <strong>Action:</strong> It's a specific action that the agents decide to take, usually calling an external tool, for example. `Search['Wigand's latest cell phone.']`.
- <strong>Observation (observation):</strong> This is execution.`Action`, e.g. a summary of the search results or the return value of the API.

The intelligent will repeat this. <strong>Thought -> Action -> Observation</strong> The cycle of adding new observations to the historical record, forming a growing context until it`Thought`It says that the final answer is found and the results are exported. The process creates a powerful synergy:<strong>The reasoning makes the action more purposeful, while the action provides a factual basis for the reasoning.</strong>

We can put this process in a formal way, as shown in figure 4.1. Specifically, at each time, the agent strategy (i.e., the big-language model $ \pi) will follow the initial question of $ q and the "action-watch" historical trajectory of all previous steps. $ (a_1, o_1), \\dots, (a_){t-1},o_{t-1}$, to generate current thinking $th_t$ and action $a_t$:

$$\left(th_t,a_t\right)=\pi\left(q,(a_1,o_1),\ldots,(a_{t-1},o_{t-1})\right)$$

Then the tool in the environment $T$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ will execute action and return a new observation.$o_t$$$:

$$o_t = T(a_t)$$

This cycle continues, adding a new $ (a_t, o_t) pair to history until the model judges the task in its thinking of $th_t.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-1.png" alt="ReActin the pattern“Think.-Action-Observation”Cyclical" width="90%"/>
  <p>Figure 4.1 "Thinking-action-observation" synergy cycle in the ReAct paradigm</p>
</div>


This mechanism applies in particular to the following scenarios:

- <strong>Tasks requiring external knowledge</strong>: e.g., searching for real-time information (weather, news, stock prices), knowledge in the search profession, etc.
- <strong>Tasks that need to be accurately calculated</strong>: Hand over the math problem to the calculator tool to avoid LLM computational errors.
- <strong>Tasks need to interact with API</strong>: e.g., operating a database, calling an API for a service to perform a specific function.

### React features, limitations and debugging techniques

By making a rect agent happen, we not only have a working process, but also have a deeper understanding of its inner mechanisms. Any technology paradigm has its flashpoints and points for improvement, and this section will summarize rect.

(1) Main features of Rect

1. <strong>High interpretability</strong>One of the greatest advantages of rect is transparency. `Thought` Chains, we can see clearly the "heart-to-heart journey" of an agent at every step – why it chooses this tool and what it intends to do next. This is essential to understanding, trust, and debug the behaviour of a agent.
2. <strong>Dynamic planning and correction capacity</strong>: Unlike the one-time formula for generating a complete plan, rect is "step, step." It is based on every step taken from the outside world `Observation` I'm here to make a dynamic adjustment. `Thought` and `Action`. If the results of the previous search are not ideal, it can amend the search word and try again in the next step.
3. <strong>Tool synergy capacity</strong>The React paradigm naturally combines the reasoning of large language models with the implementation capacity of external tools. LLM is responsible for organizing (planning and reasoning), and the tools for solving specific problems (search, calculation), working together, breaking down the inherent limitations of a single LLM in terms of timeliness of knowledge, accuracy of calculation, etc.

(2) The inherent limitations of React

1. <strong>Strong reliance on the LLM's own capabilities</strong>: The success of the Rect process is highly dependent on the bottom LLM combined capacity. If the LLM 's logical reasoning capability, command compliance capacity or formatting output capacity is insufficient, it is easy to be present `Thought` The link creates a false plan, or it's in... `Action` The chain generation does not comply with the instructions in the format, resulting in a disruption of the entire process.
2. <strong>Efficiency of implementation</strong>Each call is accompanied by network delay and costing. For complex tasks that require many steps, this chain of "think-action" can lead to higher total time and cost.
3. <strong>Vulnerability of hints</strong>: The stable operation of the entire mechanism is based on a well-designed template for hints. Any minor change in the template, or even word differences, may affect the behaviour of LLM. Moreover, not all models follow predefined formats on a continuous and stable basis, which increases uncertainty in their practical application.
4. <strong>Could be the best part of it.</strong>: Step-by-step decision-making models mean that the agent lacks a global, long-term planning. It can be driven by the immediate nature of the problem. `Observation` The choice of a seemingly correct but not optimal path in the long run, even in some cases caught in a "turn-in-the-field" cycle.

(3) Debugging techniques

When you build a rect agent that does not act as intended, you can debug it from the following:

- <strong>Check for complete hints</strong>: Prints the complete hint that is finally formatted and contains all historical records before every call to LLM. This is the most direct way to trace the LLM decision source.
- <strong>Analyse original output</strong>: When output resolution failed (e.g. regular expression does not match) `Action`) It is important to print the original, unprocessed text to which LLM returns. This helps you to judge whether LLM does not follow the format or whether your resolution logic is incorrect.
- <strong>Input and Output of Validation Tool</strong>: Checking out intelligence-generated `tool_input` Whether it is the desired format for the tool function, while ensuring that the tool returns `observation` Formats are understandable and processed by agents.
- <strong>Adjust the example in the hint (Few-shot Prompting)</strong>: If the model has been error-prone, one or two complete "Thought-Action-Observation" success stories can be added to the hint, and examples can guide the model to better follow your instructions.
- <strong>Try different models or parameters</strong>: replacement of a more capable model or adjustment `temperature` Parameters (usually set to zero to ensure certainty of output) sometimes provide a direct solution.

## Plan-and-Solve

Now, after we've mastered React, this reactionary, step-by-step agent paradigm, we're going to explore a very different but equally powerful approach.<strong>Plan-and-Solve</strong>. By definition, this paradigm clearly divides the mandate into two phases:<strong>Planning (Plan) before implementation (Solve)</strong>.

If Recact, like an experienced detective, adjusts its investigative direction at any time, based on a step-by-step reasoning of the site; then Plan-and-Solve, more like an architect, must draw a complete blueprint (Plan) before starting work, and then work strictly on it (Solve). In fact, the Agent model, which we now use in many of the big model tools, is integrated into this design model.

### Plan-and-Solve works

Plan-and-Solve Production by Lei Wang in 2023<sup>[2]</sup>Its core motivation is to address the problem of the ease of "de-orbiting" of the chain of thought in dealing with complex and multi-step issues.

> Wang L, Xu W, Lan Y, et al. Plan-and-solve prompting: Improving zero-shot chain-of-thought reasoning by large language models[J]. arXiv preprint arXiv:2305.04091, 2023.

Unlike React, which integrates thinking and action at every step, Plan-and-Solve decomposes the entire process into two core phases, as shown in figure 4.2:

1. <strong>Planning phase (Planning Phase)</strong>: First of all, the smart person receives the complete problem of the user. Its first task is not to solve the problem directly or to call on the tool, but rather to find out.<strong>Decompose the problem and develop a clear, step-by-step plan of action</strong>And it's actually a call product of a large language models.
2. <strong>Implementation Phase (Solving Case)</strong>: When a complete plan is obtained, the intelligence enters the implementation phase. It will<strong>Implementation on a case-by-case basis, in strict compliance with planned steps</strong>. Each step of implementation may be a separate LLM call or processing of the previous result until all the steps planned are completed and the answer is finally available.

This "first-in-first-in-first-in-first-out" strategy allows intelligence to maintain greater unity of purpose in dealing with complex tasks that require long-term planning and avoid losing direction in intermediate steps.

We can put this two-stage process in formal form. First, the planning model is $\pi_.\text{plan}$$P = (p_1, p_2, \dots, p_n):

$$
P = \pi_{\text{plan}}(q)
$$

Then, at the implementation stage, implement the model $\pi_ ⁇\text{solve}The planned steps will be completed on a case-by-case basis. For step $i, the solution $s_i will depend on the original problem $q, $P$ and the results of all previous steps (s_1, \dots, s_){i-1})$:

$$
s_i = \pi_{\text{solve}}(q, P, (s_1, \dots, s_{i-1}))
$$

The final answer is the outcome of the last step.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-2.png" alt="Plan-and-SolveA two-stage workflow of the paradigm" width="90%"/>
  <p>Figure 4.2 Two-stage workflows in Plan-and-Solve paradigm</p>
</div>


Plan-and-Solve applies particularly to complex tasks that are structurally strong and can be clearly decomposed, such as:

- <strong>Multistep Math Application</strong>: The calculation steps need to be listed and then solved one by one.
- <strong>Report writing that integrates multiple sources of information</strong>: The structure of the report (Introduction, data source A, data source B, summary) needs to be planned and then filled in one by one.
- <strong>Code Generation Task</strong>: The structure of functions, classes and modules needs to be designed and implemented on a case-by-case basis.

### Planning phase

In order to highlight the advantages of the Plan-and-Solve paradigm in structured reasoning tasks, we will not use the tool approach, but will do so through the design of hints.

Such tasks are characterized by the fact that the answers cannot be derived from a single query or calculation, and that questions must be broken down into a series of logical sub-steps, followed by a sequential solution. This happens to fulfil Plan-and-Solve's core ability to "plan first, then implement".

<strong>Our objective is to:</strong>"A fruit shop sells 15 apples on Monday. The number of apples sold on Tuesday is twice the number on Monday. The number sold on Wednesday is five fewer than on Tuesday. How many apples have been sold on these three days?"

This is not a particularly difficult question for a large-language model, but it contains a clear logical chain for reference. In some practical and logical difficulties, if the large model does not have a high quality of reasoning to be precise, it can be used to design its own Agent mission. Smart institutions need:

1. <strong>Planning phase</strong>: First, the problem is broken down into three separate calculation steps (the calculation of Tuesday sales, the calculation of Wednesday sales, and the calculation of total sales).
2. <strong>Implementation phase</strong>: The calculation is then carried out on a step-by-step basis, strictly as planned, and the results of each step are used as the next input to arrive at the sum.

The goal of the planning phase is to get the large-language model to receive the original problem and to output a clear, step-by-step plan of action. The plan must be structured so that our code can be easily deciphered and executed one by one. So the hints that we design need to be clear about the role and tasks of the model and give an example of the output format.

````python
PLANNER_PROMPT_TEMPLATE = """
You're a top man.AIPlanning specialists. Your task is to break up the complex issues raised by users into a plan of action consisting of a number of simple steps.
Please ensure that each step in the plan is an independent, implementable sub-mission, and that it follows a logical sequence.
Your output must be one.Pythonlist, each element is a string describing the subtask.

Problem: {question}

Please output your plan strictly according to the following format:,```pythonand```It's necessary as a prefix.:
```python
["Step 1", "Step 2", "Step 3", ...]
```
"""
````

This hint ensures the quality and stability of the output by:

- <strong>Role Settings</strong>: "top-level AI planning specialists", which stimulates the professional competence of the model.
- <strong>Synchronising folder</strong>: The objectives of "decomposed issues" are clearly defined.
- <strong>Format constraints</strong>: Forced to output a string in a Python list format, which greatly simplifys the resolution of the subsequent code, making it more stable and reliable than the interpretation of the natural language.

Next, we'll put this hint in a logical seal. `Planner` Classes, this class is also our planners.

```python
# Assuming that the HelloAgentsLLM class in llm_client.py is defined
# from llm_client import HelloAgentsLLM

class Planner:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def plan(self, question: str) -> list[str]:
        """
        A plan of action based on user questions.
        """
        prompt = PLANNER_PROMPT_TEMPLATE.format(question=question)

        # To generate the plan, we build a simple list of messages.
        messages = [{"role": "user", "content": prompt}]

        print("--- Generating plans ---")
        # Use current output to get the complete plan
        response_text = self.llm_client.think(messages=messages) or ""

        print(f"• Plan generated:\n{response_text}")

        # List string for parsing LLM output
        try:
            # Found it.```pythonand```Content between
            plan_str = response_text.split("```python")[1].split("```")[0].strip()
            # Run a string safely using ast.literal_eval and convert it to the Python list
            plan = ast.literal_eval(plan_str)
            return plan if isinstance(plan, list) else []
        except (ValueError, SyntaxError, IndexError) as e:
            print(f"⁇  Error while parsing plan: {e}")
            print(f"Original response: {response_text}")
            return []
        except Exception as e:
            print(f"An unknown error occurred while parsed the plan: {e}")
            return []
```

### Executor and Status Management

In Planner (`Planner`Once we have a clear blueprint for action, we need an implementer.`Executor`The implementer is responsible not only for using a large-language model to solve each sub-issue, but also for a key role:<strong>Status Management</strong>. It must document the results of each step of implementation and provide them as a context for subsequent steps to ensure a smooth flow of information throughout the mission chain

The implementer's hint is different from the planner. It's not about decomposition, it's about<strong>Focus on addressing this current step on the basis of the context where it already exists</strong>. Therefore, the message needs to contain the following key information:

- <strong>The original question.</strong>: Ensure that the model remains aware of the ultimate objective.
- <strong>Full plan</strong>: The model is informed of the location of the current step throughout the mission.
- <strong>Historical steps and results</strong>: Provide the work done so far as a direct input into the current steps.
- <strong>Current steps</strong>: Clarify which specific tasks the model needs to address now.

```python
EXECUTOR_PROMPT_TEMPLATE = """
You're the best.AIExecutive expert. Your task is to solve the problem in a step-by-step manner, in strict compliance with the given plan.
You will have before you the original questions, the complete plan, and the steps and results that have been achieved so far.
Please focus on the solution.“Current steps”,And only the final answer to that step, not any additional explanation or dialogue.

# Original question:
{question}

# Complete plan:
{plan}

# Historical steps and outcomes:
{history}

# Current steps:
{current_step}

Please output only for“Current steps”Answer:
"""
```

We'll execute the logical seal to `Executor` category. This category will circulate the calendar, call LLM and maintain a historical record (state).

```python
class Executor:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def execute(self, question: str, plan: list[str]) -> str:
        """
        The plan is to implement and resolve the problem gradually.
        """
        history = "" # String used to store historical steps and results

        print("\n- In the process of implementation -")

        for i, step in enumerate(plan):
            print(f"\n- >According to steps. {i+1}/{len(plan)}: {step}")

            prompt = EXECUTOR_PROMPT_TEMPLATE.format(
                question=question,
                plan=plan,
                history=history if history else "None", # If it's the first step, history is empty.
                current_step=step
            )

            messages = [{"role": "user", "content": prompt}]

            response_text = self.llm_client.think(messages=messages) or ""

            # Update history to prepare for next steps
            history += f"Steps {i+1}: {step}\nResults: {response_text}\n\n"

            print(f"Steps {i+1} Completed, result: {response_text}")

        # When the cycle ends, the last response is the final answer.
        final_answer = response_text
        return final_answer
```

Now we have separate plans. `Planner` and responsible for "implementation" `Executor`. The last step is to integrate the two components into a single agent `PlanAndSolveAgent` . We will create a major category `PlanAndSolveAgent`Its duties are very clear: to receive an LLM client, to initialize an internal planner and implementer, and to provide a simple `run` The way to start the whole process.

```python
class PlanAndSolveAgent:
    def __init__(self, llm_client):
        """
        Initialises the agent, while creating the example of the planner and implementer.
        """
        self.llm_client = llm_client
        self.planner = Planner(self.llm_client)
        self.executor = Executor(self.llm_client)

    def run(self, question: str):
        """
        Run the full process of the agent:Planning, then implementation.
        """
        print(f"\n- Start dealing with the problem -\nQuestion: {question}")

        # 1. Call planner generation plan
        plan = self.planner.plan(question)

        # Check if the plan was successfully generated
        if not plan:
            print("\n- Terminating of the mission - - \nNo effective action plan could be generated.")
            return

        # 2. Call the implementer implementation plan
        final_answer = self.executor.execute(question, plan)

        print(f"\n- Mission accomplished - -\nFinal answer: {final_answer}")
```

Here. `PlanAndSolveAgent` The category is designed to reflect the principle of "assembly better than inheritance". It does not contain complex logic in itself, but rather as a coordinator (Orchestra) that clearly calls on its internal components to perform its tasks.

### Run instance and analysis

The complete code also refers to the code repository attached to the book. `code` folder, here only the final results are shown.

````bash
--- Let's start with the problem. ---
Problem: A fruit shop sells on Monday.15An apple. The number of apples sold on Tuesday is twice that of Monday. The number sold on Wednesday is less than Tuesday.5One. How many apples have been sold these three days?
--- Generating plan ---
🧠 Calling xxxx Model...
✅ Large language model response successful.:
```python
["Calculate number of apples sold Monday: 15", "Calculate the number of apples sold on Tuesday: the number of Mondays x 2 = 15 = 2 = 30", "Calculate the number of apples sold on Wednesday: Tuesday - 5 = 30 - 5 = 25", "Calculated total sales for three days: Monday + Tuesday + Wednesday = 15 + 30 + 25 = 70"]
```
✅ Plan generated:
```python
["Calculate number of apples sold Monday: 15", "Calculate the number of apples sold on Tuesday: the number of Mondays x 2 = 15 = 2 = 30", "Calculate the number of apples sold on Wednesday: Tuesday - 5 = 30 - 5 = 25", "Calculated total sales for three days: Monday + Tuesday + Wednesday = 15 + 30 + 25 = 70"]
```

--- Under implementation ---

-> Steps under way 1/4: Counting the number of apples sold Monday.: 15One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
15
✅ Steps 1 Completed, results: 15

-> Steps under way 2/4: Count the apples sold on Tuesday.: Number of Mondays × 2 = 15 × 2 = 30One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
30
✅ Steps 2 Completed, results: 30

-> Steps under way 3/4: Count the apples sold on Wednesday.: Number of Tuesdays - 5 = 30 - 5 = 25One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
25
✅ Steps 3 Completed, results: 25

-> Steps under way 4/4: Calculating the total sales for three days: Monday. + Tuesday. + Wednesday. = 15 + 30 + 25 = 70One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
70
✅ Steps 4 Completed, results: 70

--- Mission accomplished. ---
Final answer.: 70
````

From the output log above, we can see clearly the work flow of the Plan-and-Solve paradigm:

1.  <strong>Planning phase</strong>: agent calls first `Planner`This structured plan provides the basis for subsequent implementation.
2.  <strong>Implementation phase</strong>: `Executor` It follows the resulting plan step by step. In each step, it takes historical results as its context, ensuring the correct transmission of information (e.g. step 2 correctly uses step 1 results "15", step 3 correctly uses step 2 results "30").
3.  <strong>Result</strong>: The whole process is logical, the steps are clear, and ultimately the agents have precisely arrived at the correct answer "70".

## Reflection

In the model that we have achieved, the work flow of agents ends once they have completed their mission. However, the initial answers that they generate, both in terms of the trajectory of their actions and the end result, may be fallacious or need to be improved. The core idea of the Reflection mechanism is precisely to introduce an idea for a agent.<strong>Post-hoc self-correction cycle</strong>It enables it to look at its work, to detect shortcomings and to optimize it in an iterative manner, like human beings.

### The core idea of the Reflection Mechanism

The inspiration for the Reflection mechanism comes from the learning process of humans: we do a proofreading of the first draft, and we do a math test. This idea is reflected in many studies, such as Shinn, Noah, the Reflexion Framework, which was developed in 2023.<sup>[3]</sup>.

> Shinn N, Cassano F, Gopinath A, et al. Reflexion: Language agents with verbal reinforcement learning[J]. Advances in Neural Information Processing Systems, 2023, 36: 8634-8652.

Its core workflow can be summarized as a simple three-step cycle:<strong>Implementation - > Reflection - > Optimization</strong>.

1. <strong>Execute</strong>First of all, agents try to accomplish their mission using methods we know about (e.g., Rect or Plan-and-Solve) and generate a preliminary solution or track of action. This can be considered a "preliminary".
2. <strong>Reflection</strong>Then the intelligent enters into a reflection phase. It calls for an example of a large-language model that is independent or with a special hint to play the role of a "judgor." This "judgor" looks at the "preliminary draft" that comes out of the first step and evaluates it from a variety of dimensions, such as:
   - <strong>Factual error</strong>: Is there something contrary to common sense or known facts?
   - <strong>Logical loopholes</strong>: Are there inconsistencies or contradictions in the reasoning process?
   - <strong>Efficiency issues</strong>: Is there a more direct and concise path to accomplish the task?
   - <strong>Can not open message</strong>: has some key constraints or aspects of the problem been ignored? According to the assessment, it will generate a structured section<strong>Feedback (feedback)</strong>, identifies specific problems and suggestions for improvement.
3. <strong>Refinement</strong>: Finally, the agents, using the first draft and the feedback as new contexts, have again called on the large language models, requiring it to amend the first draft based on the feedback content and to produce a better "revision".

As shown in figure 4.3, this cycle can be repeated several times until the reflection phase does not reveal new problems or reaches the pre-set limit of the number of iteratives. We can put this process of iterative optimization in a formal way. Assuming that $O_i is the output from the $i-$O_0 is the initial output, reflect on the model $o ⁇ pi ⁇\text{reflect}You'll generate feedback for $O_i. $F_i:
$$
F_i = \pi_{\text{reflect}}(\text{Task}, O_i)
$$
Next, optimise the model $\pi_ ⁇\text{refine}The new version of the output will be generated with the original task, the previous output and feedback{i+1}$:
$$
O_{i+1} = \pi_{\text{refine}}(\text{Task}, O_i, F_i)
$$



<div align="center">
<img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-3.png" alt="Reflectionof the mechanism(s)“Implementation-Reflections-Optimization”Italic loops" width="70%"/>
<p>Figure 4.3 Implementation - Reflection - Optimization of the iterative cycle in the Reflection Mechanism</p>
</div>




Compared to the first two models, the value of Reflection is:

- It provides an internal error loop for agents that no longer rely exclusively on feedback from external tools (React Organization) to correct higher-level logical and tactical errors.
- It transforms one-time mandate implementation into a continuous optimization process, significantly improving the ultimate success rate and the quality of answers to complex missions.
- It built a temporary for intelligence.<strong>"Short-term memory"</strong>The whole trajectories of "execution-reflect-optimization" have created a valuable track of experience, not only in terms of knowing the final answer, but also in terms of how you can evolve from the flawed first draft to the final version. And, to go further, this memory system can be, too.<strong>It's a model.</strong>Allowing agents to reflect on and amend outputs other than text (e.g. codes, images, etc.) lays the foundation for building stronger multimodular intelligence.

### Case setting and memory module design

In order to reflect the Reflection mechanism in the field, we will introduce memory management mechanisms, because reflection usually corresponds to the storage and extraction of information, and if the context is long enough, it is often a lot of redundancies that are brought in by "appraisers" to get all the information directly and then to reflect.<strong>Code Generation & Overtime</strong>.

The goal of this step is to: "Preparate a Python function to find all prime numbers (prime numbers) between 1 and n."

The mission is to test the excellent scenario of the Reflection mechanism:

1. <strong>There is a clear optimised path</strong>: The code initially generated by the large language models is likely to be a simple but inefficient regression.
2. <strong>Think clearly.</strong>: The question of "over time" or "over time" can be found through reflection.
3. <strong>Optimization of clear direction</strong>: Based on feedback, it can be optimized as an iterative version more efficiently or as a version of the MOU model.

The core of Reflection lies in an iterative system, which presupposes that it will remember previous attempts and feedback. Thus, a short-term memory module is essential for achieving the paradigm. This memory module will store the full trajectory of each implementation-reflection cycle.

```python
from typing import List, Dict, Any, Optional

class Memory:
    """
    A simple short-term memory module to store the action and reflection trajectory of agents.
    """

    def __init__(self):
        """
        Initializes an empty list to store all records.
        """
        self.records: List[Dict[str, Any]] = []

    def add_record(self, record_type: str, content: str):
        """
        Adds a new record to your memory.

        Parameters:
        - record_type (str): Type of record ('execution' or 'reflection').
        - content (str): Specific contents of the record (For example, generated code or reflection feedback).
        """
        record = {"type": record_type, "content": content}
        self.records.append(record)
        print(f"⁇  Memory updated, add a new '{record_type}' Record.")

    def get_trajectory(self) -> str:
        """
        Formats all memory records into a coherent string text for the construction of a hint.
        """
        trajectory_parts = []
        for record in self.records:
            if record['type'] == 'execution':
                trajectory_parts.append(f"--- Last round of attempts (codes)---\n{record['content']}")
            elif record['type'] == 'reflection':
                trajectory_parts.append(f"--- Reviewer feedback ---\n{record['content']}")

        return "\n\n".join(trajectory_parts)

    def get_last_execution(self) -> Optional[str]:
        """
        Obtained the latest implementation results (For example, the latest generation code).
        If not available, return None.
        """
        for record in reversed(self.records):
            if record['type'] == 'execution':
                return record['content']
        return None
```

Here. `Memory` The design of the class is relatively simple, and the main subject is:

- Use a list `records` To store every action and reflection in sequence.
- `add_record` The method is to add new entries to the memory.
- `get_trajectory` This approach is at the core, and it "sequenced" the memory trajectory into a text that can be inserted directly into subsequent hints, providing the complete context for reflection and optimization of the model.
- `get_last_execution` It will facilitate our access to the latest "preliminary draft" for reflection.



### Encoding of Reflecting agents

Got it. `Memory` Modules are the basis on which we can build now `ReflectionAgent` The core logic. The work flow of the entire agent will revolve around the implementation-reflect-optimization cycle that we discussed earlier, and will lead to different roles for the mega-linguistic model through well-designed hints.

(1) Phrasing design

Unlike the previous paradigm, the Reflection mechanism requires multiple roles of hints to work together.

1. <strong>Initial Execute Phrasing (Execution Prompt)</strong> : This is the introduction to the first attempt by an agent to solve the problem, the content is relatively direct and only requires the model to perform the assigned task.

```bash
INITIAL_PROMPT_TEMPLATE = """
You're a senior.PythonProgrammer. Please prepare a copy of the following request:Pythonfunction.
Your code must contain a full functional signature, document string and followPEP 8Code Code.

Request: {task}

Please directly output the code, without any additional explanation.
"""
```

2. <strong>Rethinking Tips</strong> : This hint is the soul of the Reflection mechanism. It shows that models act as "code reviewers", critically analyze the code generated in the previous round and provide specific, actionable feedback.

````bash
REFLECT_PROMPT_TEMPLATE = """
You're an extremely strict code reviewer and a senior algorithm engineer, with a great deal of demands on code performance.
Your mission is to review the following:PythonCode and focus on finding it.<strong>Algorithmic Efficiency</strong>Main bottlenecks.

# Original task:
{task}

# Code to be reviewed:
```python
{code}
```

Please analyse the time complexity of the code and think about whether there is one.<strong>It's better in algorithms.</strong>The solution is to significantly improve performance.
If so, please indicate clearly the deficiencies of the current algorithm and make concrete and feasible suggestions for improvements (e.g., use of sift instead of trial separation).
If the code is at the top of the algorithm, you can answer it.“No improvement required.”.

Please just output your feedback, and do not include any additional explanation.
"""
````

3. <strong>Optimizing hints (Refinement Prompt)</strong> : Upon receipt of feedback, the hint will guide the model to modify and optimize the original code based on the feedback content.

````bash
REFINE_PROMPT_TEMPLATE = """
You're a senior.PythonProgramr. You're optimizing your code based on feedback from a code review specialist.

# Original task:
{task}

# The code you tried last round:
{last_code_attempt}
Feedback from reviewers:
{feedback}

Please generate an optimized new version of the code based on feedback from the reviewers.
Your code must contain a full functional signature, document string and followPEP 8Code Code.
Please directly output the optimized code, without any additional explanation.
"""
````

(2) agent Encapsulation and Achievement

Now, we're going to have this verb logic and... `Memory` Module Integration to `ReflectionAgent` Category.

```python
# Assume llm_client.py and memory.py are defined
# from llm_client import HelloAgentsLLM
# from memory import Memory

class ReflectionAgent:
    def __init__(self, llm_client, max_iterations=3):
        self.llm_client = llm_client
        self.memory = Memory()
        self.max_iterations = max_iterations

    def run(self, task: str):
        print(f"\n- Start processing tasks - -\nMission: {task}")

        # - 1. Initial implementation -- -
        print("\n- Initial attempts are under way - -")
        initial_prompt = INITIAL_PROMPT_TEMPLATE.format(task=task)
        initial_code = self._get_llm_response(initial_prompt)
        self.memory.add_record("execution", initial_code)

        # -- 2. The iterative cycle: reflection and optimization ---
        for i in range(self.max_iterations):
            print(f"\n-- — paragraph {i+1}/{self.max_iterations} Rotation--")

            # Reflections
            print("\n- ♪ Rethinking... ♪")
            last_code = self.memory.get_last_execution()
            reflect_prompt = REFLECT_PROMPT_TEMPLATE.format(task=task, code=last_code)
            feedback = self._get_llm_response(reflect_prompt)
            self.memory.add_record("reflection", feedback)

            # b. Checking for cessation
            if "No improvement required." in feedback:
                print("\nRethinking that the code is no longer in need of improvement, the task is accomplished.")
                break

            # c. Optimization
            print("\n- ♪ It's perfecting... ♪")
            refine_prompt = REFINE_PROMPT_TEMPLATE.format(
                task=task,
                last_code_attempt=last_code,
                feedback=feedback
            )
            refined_code = self._get_llm_response(refine_prompt)
            self.memory.add_record("execution", refined_code)

        final_code = self.memory.get_last_execution()
        print(f"\n- Mission accomplished - -\nFinally generated code:\n```python\n{final_code}\n```")
        return final_code

    def _get_llm_response(self, prompt: str) -> str:
        """A support method to call LLM and get a full flow response."""
        messages = [{"role": "user", "content": prompt}]
        response_text = self.llm_client.think(messages=messages) or ""
        return response_text

```

### Run instance and analysis

Here is an example of an output.

````python
--- Start the task. ---
Mission: Preparation of onePythonfunction, find1Present.nAll the prime numbers between (prime numbers).

--- Initial attempt under way ---
🧠 Calling xxxxxx Model...
✅ Large language model response success:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'execution' Records.

--- I don't think so. 1/2 Rotation ---

-> Rethinking ongoing...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
Current code time complexity isO(n * sqrt(n)).Though for smaller ones,nValue, this realization is acceptable, but whennAt very large times, performance decreases significantly. The main bottleneck is that each number needs to be tested for decomposition, which leads to higher time costs.

It is recommended that Elatostani screening be used.Sieve of Eratosthenes),The time complexity of the algorithm isO(n log(log n)),The efficiency of the search for prime numbers can be significantly improved.

The improved code is as follows:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'reflection' Records.

-> Optimization under way...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'execution' Records.

--- I don't think so. 2/2 Rotation ---

-> Rethinking ongoing...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
Current code is used.EratosthenesSieve, time complex.O(n log log n),Space complexity isO(n).This algorithm is searching for1Present.nAll the prime numbers between them are already very efficient and normally do not need further optimization. However, in certain specific scenarios, the following improvements may be considered:

1. <strong>Sub-screeningSegmented Sieve)</strong>:Applicable tonVery large but limited memory.
2. <strong>Odd-number screening (in thousands of US dollars)Odd Number Sieve)</strong>:Except...2All prime numbers are odd. They can be initialized.`is_prime`The arrays are marked only with odd numbers, which can reduce space complexity by half, while reducing some unnecessary calculations.

However, these improvements are not necessary for most applications, as standardEratosthenesThe sifting is efficient enough. So, in general,<strong>No improvement required.</strong>.
📝 Memory updated. Add a new one 'reflection' Records.

✅ Rethinking that the code was no longer in need of improvement, the task was accomplished.

--- Mission accomplished. ---
Finally generated code:
```python
def find_primes(n):
    """
    Finds all prime numbers between 1 and n using the Sieve of Eratosthenes algorithm.

    :param n: The upper limit of the range to find prime numbers.
    :return: A list of all prime numbers between 1 and n.
    """
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1

    primes = [num for num in range(2, n + 1) if is_prime[num]]
    return primes
```
````

This is an example of how the Reflection mechanism drives agents to optimise depth:

1. <strong>Effective "critical" is a prerequisite for optimization.</strong>: In the first round of reflection, because of the use of the phrase "extremely strict" and "focusing on algorithm efficiency", the agents did not satisfy the functionally correct first-end code, but rather pointed out it precisely. `O(n * sqrt(n))` The time-complicated bottlenecks and recommendations for improvement at the algorithm level — the Elatostani sift — were presented.
2. <strong>Imbracing improvements</strong>: Intelligences successfully achieve more efficient screening at the optimization stage after receiving clear feedback to reduce the complexity of algorithms `O(n log log n)`The first meaningful self-oversight was completed.
3. <strong>Detachment and termination</strong>In the second round of reflection, intellectual decency has shown a deeper understanding of the efficient screening. It not only confirms the efficiency of current algorithms, but even refers to higher-level optimizations, such as sub-screening, but it has led to the correct judgement that "no improvement is required in general." This judgment triggers the conditions for termination, which reduces the process of optimization.

This case is a good example of a well-designed Reflection mechanism whose value lies not only in repairing errors, but also in making mistakes.<strong>Driver solution to upgrade the ladder in quality and efficiency</strong>This makes it one of the key technologies for building complex, high-quality intelligence.

### Cost-benefit analysis of the Reflection Mechanism

While the Reflection mechanism has done well in enhancing the quality of mission resolution, the acquisition of this capacity is not without cost. In practical application, we need to weigh the benefits and the corresponding costs.

(1) Main costs

1. <strong>Increased costs of modeling</strong>This is the most direct cost. For each round of iterative, at least two additional large-language models (one for reflection and one for optimization) are required. If there are multiple rounds of iterative, API calls costs and calculates resource consumption will multiply.

2. <strong>Significant increase in delays in mandate</strong>Reflecting is a serial process, and each round of optimization has to wait for the last round of reflection to be completed. This makes the total time-consuming task significantly longer and inappropriate for a scenario that demands a high degree of real time.

3. <strong>Intense project complexity to increase</strong>As our case shows, the success of Reflection depends to a large extent on high-quality, targeted hints. Designing and debugging effective hints at different stages, such as "implementation", "reflection", and "optimization", requires more development.

(2) Core proceeds

1. <strong>The leap in the quality of the solution</strong>The greatest gain is that it optimizes an initial "eligible" approach into a "excellent" final one. This is crucial in many key tasks, from functional correctness to performance efficiency, and from logic to logic.

2. <strong>Goodness and reliability.</strong>: Through internal self-correcting loops, intelligence can identify and repair possible logical loopholes, factual errors or inadequate handling of border situations in the initial programme, thus greatly improving the reliability of the final outcome.

In conclusion, the Reflection mechanism is a typical "cost for quality" strategy. It fits perfectly with those.<strong>The quality, accuracy and reliability of the end result are extremely high and the real-time performance of the mission is relatively relaxed</strong>The scene. For example:

- Generate key business codes or technical reports.
- Complex logic in scientific research.
- Decision support systems that require in-depth analysis and planning are needed.

Conversely, if the application scenario requires a quick response, or if a "generally correct" answer is sufficient, the use of a lighter react or Plan-and-Solve paradigm may be a more cost-effective option.

## Selective Guide

<strong>Review of the core knowledge points:</strong>

1. REACT: We have built a react intelligence that interacts with the outside world. Through the dynamic cycle of "thinking-action-observation," it successfully answers real-time questions that its own knowledge base cannot cover.<strong>Environmental adaptation</strong>and<strong>Dynamic error correction capability</strong>, making it the first option to handle exploratory tasks that require input from external tools.
2. Plan-and-Solve: We have achieved a Plan-and-Solve agent that is planned and implemented, and uses it to solve mathematical applications that require multi-step reasoning. It breaks complex tasks into clear steps and then executes them one by one.<strong>Structure</strong>and<strong>Stability</strong>, is particularly appropriate for dealing with the tasks of establishing logical paths and intensive internal reasoning.
3. Reflection (self-reflection and integrator): We have built a Reflection agent that is capable of self-optimizing. By introducing an iterative cycle of implementation-reflect-optimization, it has succeeded in optimizing a less efficient initial code solution to a higher-performance version of algorithms. Its core value is its ability to perform.<strong>Significant improvement in the quality of solutions</strong>, applicable to situations where the accuracy and reliability of the results are very high.

The three paradigms explored in this chapter represent three different strategies for intelligent solutions, as shown in table 4.1. In practical application, the choice of one depends on the core needs of the mission:

<div align="center">
<p>Table 4.1 Different policy for Agent Loop</p>
<img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-4.png" alt="" width="70%"/>
</div>


So we have the core technology to build a single intelligence. To transition knowledge and apply it more deeply, the next section will explore how different low-code platforms are used and how light-codes are built.



# Chapter three: Memory.

Once a long mission runs, a few hard constraints will be hit very quickly: the context window has an upper limit, Token bills will rise all the way, and the previous track will disappear with the process if the session does not go down. Even if the model completes its current reasoning, it lacks the location to save and reuse the historical records.

The memory layer needs to preserve the key facts of the current conversation and allow the new Ssession to retrieve user preferences, background and historical decisions. The article then discusses the representation and functional classification of memory, the reading and writing life cycle, short- and long-term realization, the optimization of mainstream products and retrieval, and Markdown memory.

## The inspiration of the human memory system

Before building the smart memory system, let us understand how humans handle and store information from the point of view of cognitive science. Human memory is a multi-level cognitive system that not only stores information, but also categorizes and collates it according to its importance, time and context. Cognitive psychology provides a classic theoretical framework for understanding the structure and processes of memory.<sup>[1]</sup>As shown in figure 8.1.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/8-1.png" alt="Structure of the human memory system" width="85%"/>
  <p>Figure 8.1 Level structure of the human memory system</p>
</div>


According to the study of cognitive psychology, human memory can be divided into the following levels:

1. <strong>Sensory Memoory</strong>: very short duration (0.5-3 seconds) and very large capacity to temporarily preserve all information received by senses
2. <strong>Working Memory</strong>Short duration (15-30 seconds), limited capacity (7 ±2 projects) responsible for information processing for current tasks
3. <strong>Long-term memory (Long-term Memoory)</strong>: Long duration (and life expectancy) with almost unlimited capacity, further divided into:
   - <strong>Procedural memory</strong>: skills and habits (e.g. cycling)
   - <strong>Presentational memory</strong>_: Knowledge that can be expressed in language, divided into:
     - <strong>Semantic Memory</strong>: general knowledge and concepts (e.g."Paris is the capital of France.")
     - <strong>Scenario memory</strong>: personal experience and events (e.g."Yesterday's meeting.")

## agents need memories.

Drawing on the design of human memory systems, we can understand why agents need similar memory capabilities. An important feature of human intelligence is the ability to remember past experiences, learn from them, and apply them to new situations. Similarly, a truly intelligent intelligence needs memory capabilities.<strong>The Forgotten Status of Dialogue</strong>and<strong>Limits of built-in knowledge</strong>.

(1) Limitation I: The absence of a state of affairs leads to a forgotten dialogue

The current large-language model, though powerful, is designed to be<strong>No Status</strong>This means that each user request (or API call) is an independent, unrelated calculation. The model does not automatically "remember" the content of the last conversation. This raises several questions:

1. <strong>Context Missing</strong>: In long conversations, important early information may be lost due to context window limitations
2. <strong>Personalization Missing</strong>: Agent cannot remember user preferences, habits or specific needs
3. <strong>Limited learning capacity</strong>: unable to learn from past successes or failures
4. <strong>Coherence issues</strong>: Possible inconsistencies in responses during multiple rounds of dialogue

To solve this problem, our framework needs to introduce memory systems.

(2) Limitation II: Limitations of knowledge built into models

Apart from forgetting the history of dialogue, another central limitation of LLM is that its knowledge is that it's not the only one that's the only one that's got a history of dialogue.<strong>Static, limited.</strong>This knowledge is entirely derived from its training data and therefore raises a number of questions:

1. <strong>Timeliness of knowledge</strong>: Large model training data have deadlines and cannot be updated
2. <strong>Knowledge in the professional field</strong>: the depth of knowledge of generic models in a given area may be insufficient
3. <strong>Factual accuracy</strong>: Reduce the problem of illusions in models by searching for validation
4. <strong>Explanatory</strong>_: provide a source of information to enhance the credibility of responses

## How did Agent's memory system be designed?

![Agent Memory Classification Panorama](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-memory-taxonomy.svg)

The memory system usually has two layers: short-term memory and long-term memory. Short-term memory is a session level that serves current tasks; long-term memory is a cross-session, which settles user preferences, historical decisions, and past experience. Both should be physically and logically separated, not conflated.

![AI Agent Memory System Architecture](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-arch.png)

### What are the forms of memory storage?

In addition to being broken down by time dimension, memory can be divided into three categories by storage location and representation.

| Storage Forms     | Annotations                                     | Typically achieved                          |
| ------------ | ---------------------------------------- | --------------------------------- |
| Token Level Memory | Storage in natural languages or in discrete symbols in external databases | Text block, structured in vector library     |
| Parametric Memory   | Encoding information in model parameters                   | Pre-training, LoRA adapter, SFT fine-tuning |
| Potential memory     | Carrying in a hidden form within the model           | KV Cache, Activated Value, Hidden States   |

These three forms are not completely fragmented. MemOS's "memory cube" framework supports the dynamic flow of memory from pure text, to the activation of KV Cache, to the parameter memory. In short, it puts the often used heat memory closer, and stabilizes the stable, long-term cold memory in a heavier way.

> **MemOS: A Memory OS for AI System**
>  Zhiyu Li, Shichao Song et al., 2025
>  [arXiv paper](https://arxiv.org/abs/2507.03724?utm_source=chatgpt.com)｜[Official GitHub project](https://github.com/MemTensor/MemOS?utm_source=chatgpt.com)

### How does memory function?

In terms of functional purposes, Agent memory can be divided into three categories.

| Function Type | Core issues           | Storage content                     | Typical scene.               |
| -------- | ------------------ | ---------------------------- | ---------------------- |
| Factual memory | What do intelligence know?     | User preferences, state of the environment, visible facts | Remember the technology preferences of the user.   |
| Experience memory | How do you improve your intelligence?     | Past trajectory, successes and failures, strategic knowledge | Learn from failed code reviews |
| Work memory. | What's the intelligence thinking? | Context of the current reasoning, progress of the mandate     | Middle state in multistep reasoning   |

The breakdown by nature of the content can also be continued:

- Episodic Memoory: Recording specific events at a given time, scene and answering "What happened?" For example, "The user feedback order timeout question last Wednesday".
- Semantic Memory: Common knowledge, facts or patterns drawn from multiple scenarios, answering "What does it mean?" for example: "The user is more sensitive to performance issues than functional needs".
- Program Memory (Procedural Memoory): Storage skills, rules and behaviours that enable Agent to automatically execute a certain type of task sequence, rather than to re-engineer each time. For example: "In processing the user's code review, priority is given to checking OOM risks".

### What's the life cycle of memory operation?

![The life cycle of memory operations](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-lifestyle.png)

A memory can be removed from the system to the end. The names in the different papers vary, but the semantics are generally correct.



```text
Encoding(Encode) → Storage(Storage) → Ripping(Retrieval) → Consolidation(Consolidation) → Reflections(Reflection) → Forgotten.(Forgetting)
```

| Operation | Annotations                               | Project realization                      |
| ---- | ---------------------------------- | ----------------------------- |
| Encoding | Convert raw interactive into storeable structured information | LLM extract fact triform, generate summary  |
| Storage | Endow encoded information               | Writing vector bank / chart database / parameters  |
| Ripping | Retrieve the relevant memory according to context             | Vector Retrieval +BM25 + Map Through      |
| Consolidation | Translating short-term memory into long-term memory           | Step-by-step tasks: summary of the dialogue   |
| Reflections | Take the initiative to review the content of the assessment memory and optimize decision-making     | After mission extraction Meta-Knowledge |
| Forgotten. | Elimination of low-value or obsolete memories               | Weight decay + conflict marker abandoned       |

Each round of dialogue is extracted, and cold, ad hoc speculation and repeated descriptions enter the library. The use of intensive learning to decide when to read and write can reduce such writings, but the cost of training, playback and reasons for retention is not low.

A lot of systems go first. `importance` The rules need to fit the business, but each time they are written and cleaned, they leave a searchable result.

### What is short-term memory (Short-Term Memoory / Working Memoory)?

The short-term memory is the temporary information that Agent holds in the current single session, including user questions, model responses per round, intermediate results of tool calls (Observations). These content enters the current round Prompt, the main carrier for the current task.`state` JSON, if it exists, should also be in line with this narrative.

Short-term memory depends on the LLM's own context window. The upper limit of the different models is very different, and the same product line changes. For example,[Grok 4](https://x.ai/news/grok-4) The official context window is 256K Token, 2M Token [Grok 4 Fast](https://x.ai/news/grok-4-fast). The model should be selected by checking the official model card or API document that corresponds to the product family name and recording the reconciliation date; this paper does not maintain a list of window lengths that are easily expired.

The size of the window does not mean that it can overwhelm the context. The cost of reasoning increases linearly with Token. The Lost in the Middle study also shows that in multi-document search jobs, models are more easily able to use information at the end of the context, and the use of information in the middle is significantly lower. The longer the window, the more the difference in position is, the more the following projects are actively controlling the distribution of input information.

![40% of context utilization threshold phenomenon](https://oss.javaguide.cn/github/javaguide/ai/harness/context-utilization-40-percent-threshold-phenomenon.svg)

To control short-term memory expansion, three approaches are common in the frame layer and fall into the same category as Token downgrade and JIT offload in context projects.

The first is context reduction. When the dialogue history reaches the predefined Token threshold, the frame automatically discards the earliest N-wheel message, the slide window; or it uses a lightweight model to compress the historical conversation into a summary and converts the loss of information into context space.

The second is to unload the context (Context Offloading). A tool or Skyll call may return large amounts of data, such as the full HTML, CSV file content. This allows the heavy result to be placed in an external temporary storage, and Prompt keeps only one short reference, such as UUID, or file path. The model needs to dig into the details and then read them through the mandatory connection Calling in-house tool. Read interfaces need to define the time and size limit; return the cutout or clear down information when the limit is exceeded, and avoid a tool to drag down the next step.

The third is context segregation. The main Agent only delivers the submissions and the necessary clips to the sub-mission. Full dialogue history is broadcast on mission, repeats token, and brings information unrelated to the sub-mission to the judgement process.

### What is Long-Term Memory?

The long-term memory is outside the session. After the conversation, preference, fact and decision-making are written into storage; the new session only retrieves the entries in question, instead of moving the whole chat record back to the same place.

Long-term memory can be understood as the two links of record & retrieve.

Record usually occurs after the conversation. The frame triggers a backstage walk-in, calls LLM to symmetrically cleanse the short-term memory of the round: filters redundant conversations, extracts high-value structured facts, such as the "User's technology stack preference is Python + FastAPI" "User's reporting to CFO, which requires a non-technical expression style" and then writes into a permanent storage.

This writing link is best designed for best efforts (Best-Effert). LLM extracts may miss key facts, and may miswritten hypothetical statements as preferences. Writing itself involves Key, such as a kale, to avoid repeating memories. Under LLM extraction scenes, Key, such as a key, is better suited to extract batch ID based on source ID+, rather than extracting text, because temperature sampling or Prompt finely may lead to the same synonym but different text, and the string Hashi is not reliable. When multiple ends and conversations are spoken, the physical bank merge and cover also introduces optimistic locks or version controls (MVCC).

Retrieve usually occurs at the start of a new session. The system uses user Query to quantify, re-port to semantic similarity of entries in the long-term memory library, prepend to the highest number of hits into System Prompt or place them in parallel slot. A vector search on the first package path is common, but Victor Store 's P99 eats directly into TTFT. The common mode of mitigation is to make a pre-hot hotline with Redis, or to preload shallow preferences, static images, and deep memories, or generate water lines that overlap and crush people.

### What's the difference between long-term memory and RAG?

Long-term memory and RAG technology are similar, and they are searchable in vectors and semantics. They serve different audiences.

RAG regularly mounts shared sources of knowledge such as company regulations, product files and real-time database queries, but it is not natural to be "non-personalized". Retrieving links can filter data by tenant, user, role or session, or can reset results with user preferences. RAG places greater emphasis on the retrieval of evidence from external sources of knowledge than long-term memory; whether knowledge sources are shared and individualized depends on indexing and access design.

The long-term memory management is the individualized experience of the dynamic sedimentation of Agent in interaction with specific users, such as user preferences, habits, historical decisions, exclusive backgrounds. It is highly personalized, and varies from person to person.

The search allows for the recall of external evidence, such as company regulations, product files, and personal memory, such as user preferences, historical decisions, and then for the reordering. The entity in the long-term memory also expands RAG query, and the user preference can be involved in the reordering of results.

![Distinction between long-term memory and RAG (retribution enhanced generation)](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-rag-vs-memory.svg)



## What are the dominant technological structures for memory?

Quantitative storage, semantic retrieval and memory management are often removed separately: master Agent is responsible for movement control, and memory components are responsible for writing, searching and maintenance.

### What levels do bottom storage structures usually contain?

Common functions at the bottom can be divided into three levels.

VéctorStore is responsible for vector storage. It transfers extracted memory text to Embeddings, re-storing vector databases. With single node Qdrant 1.x version, local SSD, HNSW index ef = 128, Recall@10  ⁇  0.95, the P99 delay can be controlled at tens of milliseconds under low-coup scenes (e.g. QPS less than 50). The P99 difference under the same QPS may be 5-10 times higher, for example, Pinecone Serverles, self-built Qdrant, Milvus. [ann-benchmarks.com](https://ann-benchmarks.com/) The usual programs are Pinecone, Weaviate, Croma, Qdrant, etc.

GraphStore is responsible for the storage of the maps. In the next stage, you can model the memory into a knowledge map in the form of "entity-relationship", for example, Neo4j. It is better suited to complex queries that require multi-jumping reasoning, such as "What is the connection between the user's mentioned colleague A and item B?"

Reranker reorders. Vector search is only a preliminary recall, and semantic relevancy is not always precise and orderly. Reranker usually orders the candidate's results in a secondary order based on cross-codifier (Cross-Encoder), ranking more relevant memories ahead and reducing irrelevant content into context.

Vector library selection checks index, filter, quarantine, consistency and cost simultaneously:

| Dimensions         | Key considerations                          | Annotations                                         |
| ------------ | --------------------------------- | -------------------------------------------- |
| Index Type     | HNSW / IVF / DiskANN              | Trackoff affecting recall rates and delays                  |
| Metadata Filter   | pre-filter vs post-filter         | Pre-filter vulnerable to image connectivity in high-filter scenario |
| Multi-tenant segregation   | Namespace / Colletion / Physical Separator | Impact on recall rates and data security                         |
| Enduring coherence | Convergence vs Final Convergence                | Impact writing reliability                               |
| Cost model     | Serverless Self-Construction Clusters at Volume vs.       | Impact on operating costs                                 |

The model extracts "I may" that cannot be directly sedated into a stable preference. `importance` The entry should also preserve the source dialogue and extract the results to facilitate tracing of sources.

### Mainstream memory, how does the product compare?

The following table shows the focus of several open projects or products.

| Products                                   | Core thinking                            | Technical highlights                                                     | Apply scene         |
| -------------------------------------- | ----------------------------------- | ------------------------------------------------------------ | ---------------- |
| [Mem0](https://github.com/mem0ai/mem0) | Single ADD-only extract + multiple signal integration search | Single LLM call complete entity extraction and cross-memory link; semantic + BM25 + Entering Linking; enable memory (Mem0g) through optional GramStore backend | Universal Dialogue Memory     |
| ETTA (formerly MemGPT)                     | Virtual RAM page of the operating system                | MainContext  ⁇ ExternalContext dynamic exchange;regressive summary compression       | Context management for long conversations |
| ZEP                                    | Time perception knowledge mapping                    | Self-study of the Graphiti engine; scenario/semiman/community three-layer map; border failure mechanism       | Enterprise-level multi-tenant scene |
| A-MEM                                  | Zettelkasten Knowledge Management               | card notes; automatically creating semantic connection between memory                           | Knowledge-intensive tasks   |
| MemOS                                  | Three memory type dynamical conversions                | Pure text  ⁇  Activate KV Cache  ⁇  Parameter Memory (LoRA)              | Full Memory Management     |
| MIRIX                                  | Six module division of labour collaboration                      | Memore manager router; different memory components have different storage structures               | Complex decision support     |

### Letta, ZEP, Memos. What's the difference?

LetTA takes the context as the page in the operating system. Main Context sets the system command and the current workstation, FIFO holds up the latest information; if you can't help it, replace the old paragraph with an external digest. This idea is understandable, but it is a damaging path. After multiple rounds of the summary, precise key text, misdirection, and several more details can easily be washed off. It looks like "rememberance," which is a side effect of compression.

ZEP adds three layers to the map: a scenario that bites the original payload, a semantic drawing entity, and a community map that brings together strong connections into a large summary. This idea is similar to the Graphragm community layer. ZEP is more worth drawing on: when new facts overlap with old margins, tags the old edges fail and ticks. This enables both new facts and auditing old judgements.

MemOS draws the gradient "Text KV Cache (activation)  ⁇  LoRA (parameters)" in its papers and publicity. Hot entries pre-fill the cache to reduce the cold start delay; if you want to fix memory into weight, you have to walk off the line SFT, which will become a separate training bill.

There is a very realistic limit: LoRA is hard to delete when it's written in. The vector library deletes a line, but the parameter removes a fact, which is essentially a deep-water zone that Machine Unlearning is not fully prepared. So the parameter memory is only suitable for a very slow change of preference. In the multi-tenant scenario, it also depends on the run time of the vLLM / TGI, which supports dynamic mounts, unloadings an adapter.

```text
Pure Text Memory ──(HF usage)──→ Activate Memory(KV Cache) ──(Long-term solidification)──→ Parameter Memory(LoRA)
     ↑                                                          │
     └──────────────(Obsolete knowledge/Unmount)─────────────────────────────┘
```

## Main pattern: Markdown store Agent memory

When the vector chain is too heavy, there's another dirty but good way to do it: to write what Agent needs to remember into Marktown in the warehouse. It doesn't matter if there's no embedding, as long as the amount of information is controlled and readability is more important than semantic search.

### Why can Markdown be an Agent memory?

Markdown can see the long-term memory of adults written together. Without mandatory upward vector search, it depends on the directory organization, as well as on Claude Code. `@` / `rules` Mechanisms can also run.

It saves visibility and transport costs:

- Transparency is auditable: A file can be opened at any time and Agent can remember what, what is written, and there is no black box.
- Endurance: The file is on disk and does not depend on the process life cycle. The process is readable after collapse or restart; Git, synchronized disk, or shared storage is needed to change the machine.
- Version control: Memory can be submitted to Git, roll back, branch, Code Review is natural.
- Zero relocation costs: standard format, no supplier lock. Copying the document is sufficient when the model is changed and the frame is changed.
- Low cost: Host vector database and full RAG Pipeline cost, complexity of transport, little additional cost for Markdown local files.

Manus uses file systems as structured external memory; Claude Code uses `CLAUDE.md` They do not use the same mechanism, but they leave a portion of the information that is available in the document. For a limited number of items, such as project engagements, operational preferences, the file system, Markdown, can already cover the demand; in the face of a large number of free texts, the search layer is still needed.

### Claude Code. `CLAUDE.md` What is the mechanism?

Claude Code's memory system is two-track: manual `CLAUDE.md`And auto-accumulated.

#### `CLAUDE.md` What should he write, what should he write?

Officially recommended each `CLAUDE.md` Controls within 200 rows. Beyond this limit reduces Claude's command compliance rate. Pass. `@` The reference to split files improves maintenance, but does not reduce context consumption, as the referenced file is fully loaded at startup. If the command is long, preference is given to using `.claude/rules/` The path-scoped rules of a directory only load the corresponding rules when you edit a matching path.

`CLAUDE.md` The effect is that an agreement cannot be inferred from general knowledge in a project. When documents are swollen, important rules are diluted and the availability of instructions is reduced.

The technology stack and version should be clearly written; for example, the Spring Boot version is not indicated, and Agent may apply the more common writing in the training data. Tests, Lint, start-up commands are placed in a code block, which reduces the rewriting of commands.

The structure rules need to be reasoned. For example, the SQL audit system relies on Wrapper to record the operational log after using QueryWrapper, and Agent can judge what is to be followed for similar queries. The submission of information formats, branch naming and environmental variable dependency agreements should also be recorded.

The code style that the formatting tool enforces does not have to be repeated; the default in a language or frame is likewise not a context. A large paragraph reference is sufficient to keep a link.

Review `CLAUDE.md` At that point, it is possible to check article by article: after the line has been deleted, will the problems that have arisen recently recur? There are no rules against errors that can normally be removed.

#### How do you write to make Claude truly comply?

The rule is acceptable. " Note the readability of the code " does not check, and " Use the verb at the beginning of a function and no more than 40 lines for a single function" is used to determine whether or not the requirement is met.

When field injection is disabled, the rules should also specify clearly existing realizations where the builder is injected and can be referenced:

```markdown
# Reliance on injection

- Do Not Use @Autowired Field Injection
- Use the tectonics to inject. Lombok It's... @RequiredArgsConstructor
- Example:UserController.java in
```

The tags can be used, but do not abuse them. If a rule Claude repeatedly violates, plus `IMPORTANT:` or `YOU MUST:` It's a little more focused. But the whole document is "important", and finally it's not focused.

When the same rule is repeatedly ignored, it is checked whether it has been pushed back by a large amount of irrelevant material or whether it conflicts with other rules. It is usually more effective to add an exclamation mark to the sentence to solve the problem of loading scope and priority; to delete the invalid rule and move the partial agreement to the corresponding rule papers.

Titles follow common names such as Commands, Structure, Conventions, Testing. They are consistent with README's usual structure, and the use of the rules is more easily identified.

#### `CLAUDE.md` What is the hierarchical structure of the document?

| Level   | Location                                      | Scope of action     | Apply scene                                                     |
| ------ | ----------------------------------------- | ------------ | ------------------------------------------------------------ |
| Organizational level | Catalogue of systems, e.g. `/etc/claude-code/CLAUDE.md` | All Users     | Corporate code code, security strategy. No settings are excluded.                   |
| User Level | `~/.claude/CLAUDE.md`                     | Personally owned items | Code style preference, personal tool habits                                   |
| Project level | `./CLAUDE.md` or `./.claude/CLAUDE.md`    | Team Sharing     | Project structure, coding standards, workflow, submitted to Git                       |
| Local level | `./CLAUDE.local.md`                       | Personal Current Project | Sandbox URL, test data preferences, manual addition `.gitignore`♪ Run ♪ `/init` Automatically Add |

Loading files follows the directory tree-up search rule: one step up from the current working directory. In the same directory, you can find a list of items in the directory.`CLAUDE.local.md` ♪ will add on ♪ `CLAUDE.md` Thereafter, the more the rules come close to the work catalogue, the higher the priority.

`CLAUDE.md` It is not appropriate to keep large logs and complete conversations, nor should it contain sensitive keys, Token, account information.

When the project is bigger, it needs to be managed in layers. `CLAUDE.md` Usually enough; team projects have to be opened.



```markdown
# `CLAUDE.md`(Box of project)

## Project

Spring Boot 3.2 + MyBatis-Plus + MySQL 8.0 Order management services.

## Commands

- Build:`mvn clean package`
- Test:`mvn test`

## Rules

- API Have agreed:@docs/api-conventions.md
- Database norms:@docs/database-rules.md
```

Yes, I can. `@path/to/file` The blog posts a list of the names of the people who are involved in this project.`@` Quote a maximum of 5 layers of regression depth. Claude Code will pop up the approval dialogue when using external references for the first time on a project. If the reference is rejected by error, the reference will be permanently disabled and needs to be reset manually.`@` The reference will embed the entire file content into the context and the quoted file will be fully loaded at startup, so there will be no reduction in context consumption.

If you need more finer particle control, you can use it. `.claude/rules/` Catalogue organization path-scoped rules. It and `@` The difference in the reference is critical: rules is loaded only when matching the specified path and is loaded on demand;`@` Quote full load at startup. The rules are only for specific files or directories, such as backend API specifications, test configurations, and prioritize the rule rather than continue `CLAUDE.md` The contents of the pile.



```yaml
---
paths:
  - "src/main/java/**/controller/**/*.java"
---
# Controller Code
- Unique use Result<T> Pack Back Value
- All interfaces must be added Swagger Notes
```

This only loads the Controller rules while editing the Controller rules, and only contains the Service rules when editing Service.

#### What is the relationship between AGENTS.md and CLUDE.md?

Claude Code, the auto-read is... `CLAUDE.md`No, it's not. `AGENTS.md`. Multiple Encodings Agent common engagements can be placed `AGENTS.md`And then... `CLAUDE.md` Import; Claude Code continues to have the exclusive rule in the latter, and the underlying agreement needs only one.

```markdown
@AGENTS.md

## Claude Code Specific Command

- Use plan mode Processing `src/billing/` Change under
```

#### What's Auto Memoory?

Auto Memoory writes about debugging, code habits and workstream preferences in conversations. It's located in the `~/.claude/projects/<project>/memory/`;`MEMORY.md` It's the entrance, the details are in the sub-file.

`MEMORY.md` Only the first 200 rows or 25KBs, which are not part of the context, are removed to the Topic file. After 20-30 sessions, notes may accumulate conflicting or outdated entries; communities dream-skill are integrated by Orient, Gather Signal, Consolidate, Prone, but not official functions.

Disable Auto Memoory `/memory`, `autoMemoryEnabled` Configure, or set up environment variables `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. The CI/CD operation usually does not require a temporary deposition note, which can be closed in this environment.

Auto Memoory needs Claude Code v2.1.59+, default on.

### Markdown, how do you design the layers of memory?

A complete Markdown memory system usually has several levels:

- User-level memory: personal preferences and long-term habits, `~/.claude/CLAUDE.md`2-space indents, write tests before writing codes, don't like emojis.
- Project-level memory: project specifications, technology stacks, catalogue structure, stored in the warehouse root directory `CLAUDE.md`, team members share, sync through Git.
- Subdirectorate Level Memory: Exclusive rules for the storage of local modules, in subdirectories `CLAUDE.md`Like what? `backend/` API Design Code,`docs/` The writing style requirements.
- Team shared memory: mutual agreement to submit to warehouse, usually at project level `CLAUDE.md` and `.claude/rules/` A rule document that can be adapted under a directory.
- Private memory: personal work streams that should not be submitted, for example `CLAUDE.local.md`, Add `.gitignore` After that, just stay here.

### Markdown, where are the boundaries of memory and traditional memory?

![Markdown, the applicable boundaries of memory and traditional long-term memory](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-markdown-memory-boundary.svg)

Marktown and vector banks have the applicable borders and do not recommend one size fits all.

| Dimensions       | Markdown Memory                        | Vector Memory           | RAG Knowledge Base           | Database Framework (Mem0 et al.) |
| ---------- | ------------------------------------ | -------------------- | -------------------- | ----------------------- |
| Retrieving precision   | Full infusion, no search mechanism, all loaded on startup | High, semantic similarity       | High, semantic search         | High, mix policy.            |
| Context Cost | It's related to the linear size of the file, and the big file will take over space. | Retrieval on demand, context efficient | Retrieval on demand, context efficient | Retrieval on demand, context efficient    |
| Debug experience   | Excellent. Read and write files.                   | Medium, Vector Query Tool | Medium, search log     | Complex, need to understand framework logic    |
| Deployment costs   | Very low, just file to read and write                   | High, vector service required   | High, need RAG Pipeline  | High, time frame to run        |
| Version Control   | Native Isolation Git                         | Additional synchronization mechanism required       | Additional synchronization mechanism required       | Additional synchronization mechanism required          |
| Costs of relocation   | Zero. Copy the file.                     | High, lock in proprietary format.     | High, lock pipeline    | Very high. Tie the frame.          |
| Apply scene   | Preference, agreement, pit-step record.                 | Diversifying Memory Retrieving       | Shared knowledge queries         | Complex multi-source memory management        |

With the increase in the number and content of documents, it is difficult to locate the catalogue and the artificial naming of the relevant clips each time. To retrieve the content by semantics from a large number of unstructured records, it should be given to vector search; continuing to stack such data into Markdown will only slow the full load and maintenance.

In turn, if memory needs are clear, structured information such as "recognizing the code code of the project" "remembering the user's reporting preferences", the simplicity and maintenance of Markdown is usually more appropriate than complex systems.

### How should Markdown's memory be preserved?

Here. `CLAUDE.md` For example, the old rules also need to be re-examined as the project evolves.

Only if a specific error has occurred and the new rule prevents the recurrence of the same error, is it added to the document. First, the clues of each correction are recorded and confirmed as the same type of problem before it is reduced to a concise rule; and the rule that remains unchanged after deletion does not need to be retained for the sake of "completeness".

The rule already states that Claude still apologizes for violating it, stating that the formulation, location or scope of the rule needs to be checked. The same rule is repeatedly invalid and is common in cases where documents are too long and focus is diluted.

Maintenance can be reviewed in a dialogue format: every few weeks, pick a few `CLAUDE.md` The rule in it asks Claude, "Will you change your behaviour if I delete it?" If it says no, it may be deleted.

However, this approach can only be a source of inspiration and cannot fully trust Claude's self-assessment. Claude is unable to predict accurately whether he will change his behaviour in the absence of a rule. A more reliable approach is to back up the rules, actually delete them, and to see if there has been any change in behaviour on several real missions.

`/init` It can also be used, but not directly. Automatically generated `CLAUDE.md` This is a good starting point, but it may contain inaccurate project descriptions.

Finally, the memory updates shared by the team are best left. Every important memory update is commit, problems can roll back, and Code Review can change the reason. Team shares changes to content and recommends a PR process.



# Chapter IV. Tools



## Tool Overview

Agent wants to call the outside tools with precision, and can't go around two things: OpenAI Schema and MCP.

OpenAI Schema addresses data formats, MCP addresses communication access.



Timeline:

**1. Function Calling**

> **On June 13, 2023, OpenAI officially launched the Function Calling function in Chat Rules API. Developers can describe external functions to models via JSON Schema, modeling to determine whether or not to call functions, and generating structured function names and call parameters.**

Source:[OpenAI:Function calling and other API updates](https://openai.com/index/function-calling-and-other-api-updates)



**2. MCP**

> **On 25 November 2024, Anthropic officially released MCP (Model Context Protocol, Model Context Protocol). MCP is an open agreement for standardizing the connection between AI applications and external tools, data sources and workflows.**

Source:[Anthropic:Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol)

**3. Skills**


> **On October 16, 2025, Anthropic officially launched Agent Skills. Skill is a folder containing instructions, scripts and resources that agents can load on demand according to current tasks, thereby obtaining reusable expertise and standardized workflows.**

Source:[Anthropic:Introducing Agent Skills](https://www.anthropic.com/news/skills)



### Data format: Function Calling Schema

External tools can be complex, but LLM reasoning only uses structured descriptions.

The mainstream data formats are now largely aligned to OpenAI Funding Calling Schema. Anthropic, Google, these manufacturers support similar forms.

It uses JSON Schema to describe the name of the tool, its use, the type of parameter, the mandatory field. The model uses this description to determine whether the tool should be called and how the parameters should be filled.

A tool common to big data engineers: Query slow SQL logs.

```json
{
  "type": "function",
  "function": {
    "name": "query_slow_sql",
    "description": "Checks the slow SQL log that specifies the time period for microservices. The service responds slowly, the database is overtime, and the CPU is up. If the user asks about the network or memory, do not adjust this.",
    "parameters": {
      "type": "object",
      "properties": {
        "service_name": {
          "type": "string",
          "description": "Service name, such as user-service, order-service"
        },
        "time_range": {
          "type": "string",
          "description": "Time frame, format HH:MM-HH:MM, e.g. 09:00-09:30"
        },
        "threshold_ms": {
          "type": "integer",
          "description": "Slow SQL determination threshold (ms), default 1000"
        }
      },
      "required": ["service_name", "time_range"]
    }
  }
}
```

The tool description is well written and directly influences Agent 's judgment.

whether the model calls the tool, how to fill in the parameters, based primarily on `description`. The description should include both applicable and non-applicable conditions. For example, the slow SQL query tool explicitly excludes network and memory problems, so that the model does not call it if it does not match the direction.

###  Communication access: MCP protocol

Function Calling Schema describes the name, parameters and uses of the tool, while MCP specifies how the tool will access the host program; the problem is different.

Anthropic launched MCP in November 2024. It addresses pain points that are straightforward: former developers had to manually maintain maps in code, for example:

Tool Name  ⁇  Actual Execute Function + JSON Schema Description

Take a new tool and write a bunch of glue codes. The more tools, the harder it is to maintain them.

MCP provides a set of uniform communication protocols based on JSON-RPC 2.0, often called the "USB-C interface" in the AI field. The external system exposes through the MCP Server, and the host program connects to Server and automatically discovers and registers the tool.

![MCP Figure](https://oss.javaguide.cn/github/javaguide/ai/skills/mcp-simple-diagram.png)

So the AI application and the bottom external code are decorated.

MCP defines three standard originals:

| Original Language Type  | Role                     | Examples                           |
| --------- | ------------------------ | ------------------------------ |
| Tools     | LLM Active Call Functions       | Query database, send mail, execute code |
| Resources | Agent read-only data on demand | Local files, database records, log streams   |
| Prompts   | Reuseable Phrasing Template       | Code review template, malfunction report template     |

The easy thing here is that when MCP Server external exposure tool is used, the internal specifications are used to describe parameters with JSON Schema.

JSON Schema is the data format, MCP is the communication protocol layer.



### Progress Envelope: Skills

A slow check often requires reading logs, running analytical scripts, and organizing them by team. If Agent is planned on an ad hoc basis each time, it is difficult to stabilize the steps and output.

Skill keeps the order, condition, and catalog of the chain of execution with the command file to be loaded.

There are two common types of sealing:

**Traditional Toolkits (Black Box)**The code combines multiple atomic tools into high-level tools, leaving JSON Schema, LLM, unable to see internal paths. It suits the logical fixation, the need to reduce the reasoning steps and the Token consumption.

Needs to view the execution path **Agent Skills (White Box)** Usually by `SKILL.md` As an entry point, the mission command is expressed in a natural language. A Skill is usually a stand-alone folder:



```text
.claude/skills/code-reviewer/
├── SKILL.md          ← YAML front-matter + Detailed Commands
├── scripts/xxx.py    ← Optional: supporting scripts
└── reference.md      ← Optional: References
```

`SKILL.md` The lightweight metadata above are used to discover, describe the use and trigger conditions of Skill; the text records processes, constraints and examples. The host reads metadata first, and the model judgement requires that the full text be loaded. This delayed loading is a key difference between Agent Skills and the traditional Toolkits.

Tools like Claude Code and Cursor will scan the project `.claude/skills/` Directory, which is a model to determine whether a Skill is activated. Toolkits are used when the path is fixed; Agent Skills is more appropriate when you need to sink team experience and keep task flow elastic.





## Function Calling

### FC functionality profile

Despite the vast amount of knowledge available in large language models and the very strong emerging capacity, the limitations of model capabilities are still evident in many cases when we actually use large language models, such as the fact that models do not have access to the latest information, that models give only word advice but do not help us directly to solve certain problems (e.g., automatic mail responses, automatic searching for subscription tickets, etc.).

In April 2023, the AutoGPT project was born into the world and offered a very promising solution to these problems — a further empowering the large language models to mobilize the external tool API, thereby significantly expanding the capacity of large language models.

In this basic context, and after months of research and development and optimization, OpenAI has added functionality to the Chat type model in its update of 2023.0613,

> > **On June 13, 2023, OpenAI officially launched the Function Calling function in Chat Rules API. Developers can describe external functions to models via JSON Schema, modeling to determine whether or not to call functions, and generating structured function names and call parameters.**
>
> Source:[OpenAI:Function calling and other API updates](https://openai.com/index/function-calling-and-other-api-updates/?utm_source=chatgpt.com)

The essence of the Function Calling function is the ability of a large-language model to call external functions, i.e. the Chat model can no longer answer only on the basis of its own database knowledge, but can mount an additional library of functions, then search the function library on the basis of user questions, call external functions according to actual needs and take the results of function operations, and answer on the basis of the result of a function running.

There is no doubt that the birth of FUNCING is significant, and that technology is now the basic technical paradigm for large models to leverage external tools, even today, where MCP prevails, the bottom level is still the FUNCING implementation process.

The basic process is as follows:

<img src="E:%5Cllm-agent-lab%5C01_%E7%90%86%E8%AE%BA%E7%AF%87%5Cimages%5CFC01.png" alt="FC01" style="width:50%;" />

For example, a typical example of Function Calling, where we would like to make it possible for large models to call some weather API queries on instant weather, we would need to create an external function to search for weather, to call weather APIs to look for weather, and to pass the description of external functions to large models to enable them to initiate calls to external functions if necessary, in accordance with the user ' s intent.

<img src="E:%5Cllm-agent-lab%5C01_%E7%90%86%E8%AE%BA%E7%AF%87%5Cimages%5CFC04.png" alt="FC04" style="width:50%;" />

### How the model is capable of FC

The answer is model training. For the DeepSeek-V3 model, a large number of tools such as the following were brought into the training phase (the command fine-tuning phase) to use dialogue data for training, enabling identification of external tools and initiating requests for external tools. Similarly, the R1 model training process does not have tools to access data, and thus does not have the capability to finance Calling.

<img src="E:%5Cllm-agent-lab%5C01_%E7%90%86%E8%AE%BA%E7%AF%87%5Cimages%5CFC03.png" alt="FC03" style="width:80%;" />

### Function Calling Process Summary

<img src="E:%5Cllm-agent-lab%5C01_%E7%90%86%E8%AE%BA%E7%AF%87%5Cimages%5CFC08.png" alt="FC05" style="width:80%;" />





## MCP

MCP (Model Context Protocol, Model Context Protocol) is an open source standard for connecting AI applications to external systems.

Using MCP, an AI application such as Claude or ChatGPT can be connected to data sources (e.g. local files, databases), tools (e.g. search engines, calculators) and workflows (e.g., dedicated alerts) - enabling them to access critical information and perform their tasks.

The USB-C port that imagines MCP as an AI application. As USB-C provides a standardized approach to connecting electronic devices, MCP provides a standardized approach to connecting AI applications to external systems.

![img](E:%5Cllm-agent-lab%5C01_%E7%90%86%E8%AE%BA%E7%AF%87%5Cimages%5CMCP01.png)

## What can MCP achieve?

* agents can access your Google calendar and Notion as a more personal AI assistant.
* Claude Code can use Figma to design the entire Web application.
* Business chat robots can be connected to multiple databases within the organization, enabling users to analyse data through chat.
* The AI model can create a 3D design on Blender and print it out using a 3D printer.

## Why is MCP important?

Based on your position in the ecosystem, MCP can bring a range of benefits.

* **Developer**MCP reduces the time and complexity of development when constructing or integrating with AI applications or agents.
* **AI application or agent**MCP provides access to the ecosystem of data sources, tools and applications, which will enhance capacity and improve end-user experience.
* **End-user**MCP brings in more capable AI applications or agents that can access your data and act on your behalf if necessary.

### MCP's communication links consist of Host, Client and Server.

![MCP Four Layer Structure](https://oss.javaguide.cn/github/javaguide/ai/skills/mcp-four-layer-architecture.png)

Host is an AI application used by a user, such as Claude Desktop, Cursor, an AI plugin in VS Code, or a self-built Agent platform.

Client is located inside Host and is responsible for creating sessions and exchanging protocol messages with MCP Server. One Host can connect to Server more than one, usually each Server corresponds to a Client session.

The developers mainly write Server. The ability to read files, SQL queries, GitHub Issue queries and internal worksheet queries can be exposed to Host.

The actual data source is behind Server: local files, databases, internal platforms, GitHub or third party API. They are not part of the MCP protocol. Host only calls Server through Clint; Quies, requests for API, etc., to remain in Server's internal processing.

## One MCP call. What do you think it's gonna be?

The example of "analysing the latest submission of this warehouse" is also given.

![MCP Call Sequence Chart](https://oss.javaguide.cn/github/javaguide/ai/skills/mcp-call-seq.png)

The model finds itself lacking Git logs, and Mr. has a tool to call. Host hands over to MCP Clit, Clit requests Server through JSON-RPC; Server query Git, then returns the results along the same path, and the model organizes the response accordingly.

Name of tool,`description`, parameter description and disable the scene will directly affect the selection of the model. Server must also be considered to be untrustworthy input: file reading to limit directories, SQL to parameterize, high-risk operations to approve and return data to dissensitize.

One more step is easily ignored: Clarent and Server will finish initializing handshakes before formally calling the tool. Clarent sends `initialize` Request, bring the list of protocols and capabilities you support; Server returns the version, capabilities and basic information you support. After confirmation, Clarent reissues `initialized` Notification is given that the parties are only in a state of service.

The point of this step is that by doing so, Client can know what power Silver supports (only Tools? or Resources and Prompts?), and Server can also know the limits of Client. Many of the questions about "Server's set up but the tools didn't come up" should be checked first to see if the initialization phase has failed.



## Skills

## Introduction: What more do we need after MCP?

MCP, you're going to have two fundamental questions:

<strong>The first problem is the context explosion.</strong>. In order to give intelligents the flexibility to search databases, MCP servers typically expose dozens or even hundreds of tools (different tables, different query methods). The completeness of these tools, JSON Schema, is loaded into system hints, possibly occupying tens of thousands of tokens. According to community developers, loading a Playwright MCP server alone takes 8% of the 200k context window, which is rapidly accumulating in multiple rounds, leading to soaring costs and reduced reasoning.

<strong>The second problem is the power gap.</strong>MCP solved it."Can Connect"The problem is not resolved."Know how to use it."Question. Having a database connection capability does not mean that an intelligent person knows how to prepare an efficient and secure SQL; access to a file system does not mean that it understands the code structure and development specifications of a particular project. It is like opening access to all systems to a new master, but does not provide an operating manual and best practices.

That's what I'm talking about. <strong>Agent Skills</strong> At the beginning of 2025, after launching the MCP, Anthropic further developed the concept of Agent Skills, which has generated widespread interest in the industry. The developers commented:"Skills and MCP are two things, and Skills is a field of knowledge that tells the model how to do it, which is essentially a high-level Prompt; and MCP docks external tools and data." The view was also expressed that:"From Function Call to Tool Call to MCP to Skills, the core is the optimal evolution of engineering practice and expression."

So, what is it that Agent Skills is? What is the difference between it and MCP? Is the relationship between competition and complementarity? This chapter will explore these issues in depth.



## What's wrong with Agent Skills?

### Core design concepts

<strong>Agent Skills is a standardized procedural intellectual encapsulation format</strong>. If MCP provides intelligence"Hands."To operate the tools, and Skills will provide them."Operational Manual"or"SOP (Standard Operating Procedures)"And teach smart people how to use these tools correctly.

The idea of design stems from a simple but profound insight:<strong>Connectivity and Capability should be separated</strong>MCP focuses on the former, and Skills focuses on the latter. This segregation of duties brings with it clear structural advantages:

- <strong>MCP functions</strong>: provide standardized access interfaces to enable agents"That's enough."Data and tools for the outside world
- <strong>Skills' duties</strong>: provide field expertise and tell smart people in specific settings"How to group these tools"

It is understood by an analogy: MCP, like USB interface or driver, defines how the device is connected; and Skills, like a software application, defines how the device connected is used to perform specific tasks. You can have a fully functional printer drive (MCP), but you cannot do the printing task efficiently without telling you how to set page margins and double-sided printing (Skill) in Word.

### Progressive disclosure: breaking the context

Agent Skills, the core innovation is<strong>Progressive Disclosure</strong>. This mechanism divides skills information into three levels, with agents progressively loading as needed, ensuring that details are not omitted where necessary and avoiding overloading in context windows at one time.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/image1.png" alt="Gradual disclosure of the three-tiered structure" width="90%"/>
  <p>Figure 1 Agent Skills progressive disclosure of the three-tier architecture</p>
</div>






#### First tier: Metadata

In the design of Skills, each skill is stored in a separate folder with a core named `SKILL.md` . This file must start with the Frontmatter in YAML format, defining basic information about skills.

It scans all installed skill folders when the agents start.<strong>Read Only Every `SKILL.md` FrontMatter Part</strong>, load these metadata into the system hint. According to the measured data, each skill's metadata only consumes about <strong>100 tokens</strong>. Even if you have 50 skills, the initial context consumption is only about 5,000 tokens.

This contrasts sharply with the MCP way of working. In typical MCP realization, when the client connects to a server, it usually passes. `tools/list` Request for complete access to all available tools JSON Schema may consume tens of thousands of tokens immediately.

#### Second level: Skills

When an agent analyses a user request to determine that a particular skill is highly relevant to the current task, it enters the second layer of loading. At this point, the intelligent learns the integrity of the skill. `SKILL.md` Document contents, with detailed instructions, notes, examples, etc. being loaded into the context.

At this point, the intelligent acquires all the context necessary to complete the task: database structure, query mode, attention, etc. The token consumption of this component depends on the complexity of the command, usually between 1,000 and 5,000 tokens.

#### Third level: Additional resources (Scripts & Resources)

For more sophisticated skills,`SKILL.md` You can refer to other files under the same folder: scripts, configuration files, reference documents, etc.<strong>These resources are loaded only when required</strong>.

For example, a document structure of PDF processing skills may be:

```
skills/pdf-processing/
├── SKILL.md              # Main Skills Document
├── parse_pdf.py          # PDF Parsing Script
├── forms.md              # Form completion guide (only loaded when filling in a form task)
└── templates/            # PDF Template File
    ├── invoice.pdf
    └── report.pdf
```

Yes. `SKILL.md` , which can be used to cite additional resources:

- Smartly run when a PDF resolution is required `parse_pdf.py` scripts
- Load only when a form is filled in `forms.md` Get to know the details.
- Template files are only accessible when generating a specific format document

This design has two key advantages:

1. <strong>Unlimited knowledge capacity</strong>: Skills are available through scripts and external documents"Carry"Knowledge that goes well beyond context constraints. For example, a data analysis technique can be accompanied by a 1GB data file and a query script, and an agent would otherwise access the data by executing a foot without loading the entire data set into the context.

2. <strong>Identified execution</strong>: Complex calculations, data conversions, format resolution, etc. are assigned to code execution, avoiding uncertainty and hallucinations in LLM generation.

### Effect of progressive disclosure: from 16k to 500 Token

The case studies shared by community developers provide ample evidence of the power of progressive disclosure. In a real scene:

- <strong>Traditional MCP approach</strong>: direct connection to a MCP server with a large number of tools defined, initial load consumption <strong>16,000 tokens</strong>
- <strong>Skills after packing</strong>: Create a simple Skill as"Gateway", only describe the function in Frontmatter, initial consumption is only <strong>500 tokens</strong>

This structure not only significantly lowers initial costs, but also makes context management more accurate and efficient in the dialogue process.

## Agent Skills vs. MCP: Essential differences and collaborative relationships

Now, we can systematically compare the nature of the two technologies.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/image2.png" alt="MCPandAgent SkillsDesign philosophy comparison" width="90%"/>
  <p>Figure 2 MCP and Age Skills Design Philosophy</p>
</div>


### Understanding differences from an engineering perspective

Let's understand this difference by a specific example. Suppose you build an agent to help teams with code reviews:

<strong>MCP functions</strong>:

```python
# MCP Provide standardized access to GitHub
github_mcp = MCPTool(server_command=["npx", "-y", "@modelcontextprotocol/server-github"])

# MCP Exposure Tool (simplified example):
# - list_pull_requests(repo, state)
# - get_pull_request_details(pr_number)
# - list_pr_comments(pr_number)
# - create_pr_comment(pr_number, body)
# - get_file_content(repo, path, ref)
# - list_pr_files(pr_number)
```

MCP Make Smart"Yes."Access to GitHub, able to call these APIs. It does not know"I think so."Do what.

<strong>Skills' duties</strong>:

```markdown
---
name: code-review-workflow
description: Implementation of standard code review processes, including code style checks, security issues, test coverage, etc.
---

# Code review stream

## Review list

When performing the code review, the following steps are taken:

1. **Access PR Information**:Call `get_pull_request_details` Understanding the context of the change
2. **Analysis of change documents**:Call `list_pr_files` Get File List
3. **Document-by-document review**:
   - Yeah. `.py` Document: Check for conformity PEP 8,Is there a clear performance problem?
   - Yeah. `.js/.ts` Document: Check for unprocessed items Promise,Did you use abandoned ones? API
   - For test files: verify whether the new code path is overwritten
4. **Security checks**:
   - Whether sensitive information (keys, passwords) is coded hard
   - Do you have one? SQL Injecting or XSS Risk
5. **Providing feedback**:
   - Serious problem: use `create_pr_comment` Direct comments
   - Suggested improvements: presented in summary

## Company-specific norms

- All database queries must use parameterized queries
- API End must have permission to authenticate decorator
- The new functionality must be accompanied by a modular test (coverage) > 80%)

## Example Comment Template

**Serious issues**:

⚠️ Security risk: No. 45 Lines Direct Collapse SQL string, there is an injection risk.
It is suggested that we change to a parameterized query:`cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))`

```

Skills tell agents"I think so."What to do, how to organize the review process, and which company-specific norms need attention. It is a container of knowledge and best practices in the field.



### Essential differences in context management strategies

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/image3.png" alt="MCPEmergency loading. vs SkillsInert Loading" width="90%"/>
  <p>Figure 3 MCP Urgently load vs Skills Inert Comparison</p>
</div>



### Complementarity rather than competition: mixed architecture of Skills + MCP

When we understand the difference, we will find:<strong>Skills and MCP are not competitive, but complementary.</strong>Best practice is to combine the two into a hierarchical structure:

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/image4.png" alt="Skills + MCP Mixed architecture" width="90%"/>
  <p>Figure 4 Skills + MCP Mixed Architecture Design</p>
</div>

<strong>Typical Workstream</strong>:

1. _Other Organiser"Analysis of who's got the highest voice in the company."
2. <strong>Skills Layer</strong>Identification is a data analysis mission. Load it. `mysql-employees-analysis` Skills
3. <strong>Skills Layer</strong>Disaggregation of tasks into sub-steps according to skill directives: query management relationships, pay comparisons, length of service, etc.
4. <strong>MCP Layer</strong>Execute specific SQL queries, return results
5. <strong>Skills Layer</strong>Data interpretation and integrated analysis based on field knowledge in skills
6. Returns structured answers to users

The advantages of such a structure are:

- <strong>Focus on separation.</strong>MCP Focus"Capacity"Skills, focus."Wisdom"
- <strong>Cost optimization</strong>: incremental loading token consumption reduced significantly
- <strong>Maintainability</strong>: Business logic (Skills) decoupling with infrastructure (MCP)
- <strong>Reuseability</strong>: The same MCP server can be used by multiple Skills



# Chapter V: Practice paradigm for intelligent engineering

## Prompt Engineering

https://javaguide.cn/ai/agent/prompt-engineering.html

Prompt is an input instruction for the large language models (LLM) that can contain tasks, background, constraints and output formats.

The LLM generates follow-up Token based on the current context. When the project boundary, the information and the form of the result required are not specified, the model can only complete these conditions on its own, making it easier for the output to deviate from or fabricate them. Prompt's role is to clarify this part of the condition.

Prompt writes well, not for length, to see if it's clear about the mission.

A qualified Prompt usually has four things to say: Role, Task, Context, Format.

![Prompt Four Element Framework](https://oss.javaguide.cn/github/javaguide/ai/context-engineering/prompt-four-element-framework.svg)

| Elements              | Role                             | Common expression                                        |
| ----------------- | -------------------------------- | ----------------------------------------------- |
| Rolle.      | Tell the model where to use knowledge and tone. | "You're a 10-year-old Java Architect."              |
| Task      | It's a sign of what to do.               | "Please evaluate the performance of the following codes"                      |
| Context. | Supplementary and mandate-related background             | "QPS 2000 on current line, response time exceeding 500 ms"           |
| Format    | What does it look like?                 | "Output JSON, with bottleneck, solution" |

## Context Engineering

https://javaguide.cn/ai/agent/context-engineering.html

One CI malfunction found that when the third round was not condensed, it was easy to pile the original logs, test outputs, change records and conflicting judgements. They were inserted in the context, and the project rules were prone to flooding, and the excluded options could run again.

![Context Engineering and Prompt Engineering](https://oss.javaguide.cn/github/javaguide/ai/context-engineering/context-engineering-vs-context-engineering-dimension-comparison.png)

They should be placed before each rotation. `AGENTS.md`, `CLAUDE.md` , and the code code, etc., then select the current failure to load the relevant file, test output, Issue description or design document. TraceId, error code, log path, etc., retain the original value; the validated process is concluded and written to the external state.

The window closes to the upper limit, it needs to trade off between compression of history, cleaning of old tool results and landing schedule. The next round can be directly supported by evidence, avoiding rereading items, guessing rules or repeating the same error.

## harness-engineering

https://javaguide.cn/ai/agent/harness-engineering.html

Yes. [Harness Engineering](https://javaguide.cn/ai/agent/harness-engineering.html) , Agent can be broken into Model + Harness. Models are responsible for reasoning and generation, Harness provides the environment, tools, feedback, sandboxes, permissions, observation and restoration.

![The relationship between Harness and Prompt/Context Engineering](https://oss.javaguide.cn/github/javaguide/ai/harness/harness-engineering-layers-arch.png)

Harness can be seen as the operating environment of a single-wheeled mission. The decision on which logs, whether to modify the file, and which test commands to run is made by the CI TRiage; Loop then decides when the environment will be activated once, where the results will be stored, or whether another Agent will be inspected. Only the target will not have file permissions, authentication orders, and failure processing, and the task will remain unattended.



## Loop Engineering

https://javaguide.cn/ai/agent/loop-engineering.html

The Origin of Loop Engineering

Loop Engineering appears with a clear time node: June 2026.

Detonation point: two sentences, millions of forwards

Early June, 2026, Anthropic Claude Code **Boris Cherny** In a public address, he said:

> "I don't prompt Claude anymore. I have loops running. They're the ones prompting Claude and figuring out what to do. My job is to write loops."
> (I don't want to direct Claude any more. I have a Loop set running, and they're going to alert Claude and decide what to do next. My job is to write Loop.

A few days later, June 7th, 2026, developer **Peter Steinberger**— the creator of OpenClaw, OpenAgent Project (GitHub's fastest-growing new warehouse in history) — sent a 12-word tweet:

> "You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents."
> (You shouldn't be suggesting AI programming assistant manually anymore. You should design to have Agent point yourself at Loop.)

- **Prompt Engineering** It's "Teaching AI how."
- **Loop Engineering** It's "Design a system that allows AI to do it on its own."

![img](https://www.runoob.com/wp-content/uploads/2026/06/ccc7e3d5-e947-44f2-978f-9052bb3ff299.webp)

These two sentences have generated considerable discussion in the AI developers community, as they accurately describe a trend that many people have already felt but not yet named:**The warning is good, it's not a bottleneck; the bottleneck is your entire operating system for Agent.**.

Later, Addy Osmani published a long post in Substack, formally naming and systematizing the practice as **Loop Engineering**It becomes an independent engineering discipline.



# Chapter VI: Smart construction practices

## Build an agent on a low-code platform

In the previous chapter, the development of Python codes has led to many classic intelligent workflows from scratch. This process has provided us with a solid technological foundation, and we have a deep understanding of the operating mechanisms within the intelligent. However, for a fast-growing field, the pure code development model is not always the most efficient option, especially in situations where rapid validation of ideas is needed, or where non-professional developers want to participate in the construction.

### The rise of platform construction

As technology matures, we see a growing number of capabilities being "platformed." Just as the development of the website evolved from handwritten HTML/CSS/JS to the use of the WordPress, Wix, and so on, the construction of agents has ushered in a wave of platformization. This chapter will focus on how to use graphical, modular low-code platforms to quickly and intuitively build, calibrate and deploy agent applications, shifting our focus from "details" to "business logic".

#### Why do you need a low-code platform?

"Repeat Wheels" is essential for further learning, but in the pursuit of engineering efficiency and innovation, we often have to stand on the shoulders of giants. `ReActAgent`, `PlanAndSolveAgent` Classes, but when business logic becomes complicated, the cost of maintaining a pure code and the development cycle rises sharply. The low-code platform emerges precisely to address these pains.

Its core values are reflected mainly in the following:

1. <strong>Lowering the technology threshold</strong>Low-code platforms encapsulate complex technical details (e.g. API calls, state management, co-production controls) into one easy-to-understand "nodes" or "modules." Users do not need to master programming, but simply drag and connect to these nodes to build a powerful workflow. This allows non-technicals, such as product managers, designers, business specialists, to be involved in the design and creation of agents, which greatly widens the boundaries of innovation.
2. <strong>Improved development efficiency</strong>: For professional developers, the platform can also lead to significant efficiency gains. At the beginning of the project, when an idea or prototype (Prototype) needs to be quickly validated, the use of a low-code platform can be done in hours or even minutes to code for days. Developers can invest more effort in business logic and prompting engineering optimization, rather than at the bottom.
3. <strong>Providing better visualization and visibility</strong>: Compared to printing logs in terminals, a graphical platform naturally provides an end-to-end visualization of the trajectory of intelligents. You can see clearly how data flows between each node, which link is the longest and which tool has failed to call. This visual debugging experience is difficult to compare with pure code development.
4. <strong>Standardization and best practice deposition</strong>For example, it will provide pre-set react templates, optimized knowledge-base search engines, standardized tool access protocols, etc. It will not only avoid developers' "punching" but will also make teamwork easier, as all people develop on the basis of the same set of standards and components.

In short, the low-code platform is not intended to replace code, but rather provides a higher level of abstraction. It allows us to free ourselves from the cumbersome bottoms of realization and to focus more on the logic of the intelligent "thinking" and "action" themselves, thereby making creativity a reality more quickly and better.

#### Selection of low-code platforms

Today, the market for low-code platforms for agents and LLM applications is very diverse, with each platform having its unique positioning and advantages. Selecting which platform will often depend on your core needs, technical background, and the ultimate project goal. In the follow-up to this chapter, we will highlight and practice several representative platforms: Coze, Dify, FastGPT, and n8n. Before doing so, we will give them an overview.

<strong>Coze</strong>

- <strong>Core positioning</strong>Coze from Bytes<sup>[1]</sup>, the primary zero/low code Agent build experience allows users who do not have a programming background to create it easily.
- <strong>Characteristic analysis</strong>Coze has an extremely friendly visual interface, where users can create agents by dragging plugs, configuring knowledge banks and setting workflows, like build-up Lego blocks. It has an extremely rich plugin library, and supports multiple mainstream platforms such as tremors, flybooks, micro-mails, etc., which greatly simplify distribution processes.
- <strong>Applicable to population</strong>The user, product manager, operator and individual creator of AI applications who want to quickly turn creative into interactive products.

<strong>Dify</strong>

- <strong>Core positioning</strong>: Dify is an open-source, fully functional LLM application development and operation platform<sup>[2]</sup>, designed to provide developers with a one-stop solution from prototype construction to production deployment.
- <strong>Characteristic analysis</strong>It integrates the concept of back-end service and model operation, supporting the Agent workflow, RAG Pipeline, data labelling, and fine-tuning. Dify provides a solid foundation for pursuing professional, stable, scalable enterprise-level applications.
- <strong>Applicable to population</strong>Developer with a certain technical background, needs to build an extended enterprise-level AI application team.

<strong>FastGPT</strong>

- <strong>Core positioning</strong>FastGPT is an open-source, LLM-based knowledge-base question-and-answer platform and Agent construction tool<sup>[3]</sup>, focuses on providing easy-to-use RAG solutions and visualized workflow organization.
- <strong>Characteristic analysis</strong>FastGPT has the central advantage of optimizing its knowledge base question and answer scenes. It provides a complete RAG link from data import, automatic text segment, storage to quantitative to intelligent retrieval, and supports the organization of complex dialogue processes and Agent workflows through visual interfaces (Flow modules). The platform is designed to be model-neutral and allows for flexible access to a wide range of mainstream models, both domestic and foreign, such as OpenAI, Claude, and Tunji, while providing a well-developed API interface and plugin market that allows rapid integration with existing systems, such as micro-intelligence, nailing and flying books.
- <strong>Applicable to population</strong>• Hope that the private knowledge base will quickly build up smart guest suits, knowledge assistants within the enterprise, document-question-and-answer robot developers and small- and medium-sized enterprise teams, as well as technology lovers interested in RAG technologies who wish to lower the threshold for achieving them.

<strong>n8n</strong>

- <strong>Core positioning</strong>:n8n is essentially an open-source workflow automation tool<sup>[4]</sup>, not a purely LLM platform. In recent years, it has been active in building AI capabilities.

- <strong>Characteristic analysis</strong>The strength of n8n is "connect." It has hundreds of pre-set nodes that easily connect a variety of SaaS services, databases, APIs to complex automated business processes. You can embed the LLM nodes into this process, making them part of the entire automated link. Although the LLM function is less unique than the previous one, its generic automation capability is unique. But its learning curve is also relatively steep.

- <strong>Applicable to population</strong>: Need to integrate AI capacity depth into existing business processes, developers and enterprises that are highly customized and automated.

In the following subsections, we will experience these platforms one by one, and we will feel their respective charms more intuitively through practical exercises.

## Framework development practices

In chapter IV, we have achieved core workflows of React, Plan-and-Solve and Reflection, which allow us to understand the internal implementation logic of agents. Then, in chapter V, we switch to the user perspective and experience the ease and efficiency of low-code platforms.

The objective of this chapter is to explore ways to use some of the mainstream industry<strong>Smart Framework</strong>So, to build reliable smart applications efficiently and normatively. We will first provide an overview of the current mainstream smart framework on the market, and then experience framework-driven development models with a representative framework, through a full field case.

### From manual realization to frame development

From preparing one-off scripts to using a mature framework, it is an important leap in thinking in the software engineering field. The codes that we have developed in chapter IV are designed primarily for teaching and understanding. They can perform a specific task well, but they will soon encounter bottlenecks if they are to be used to construct multiple, different types of logical and complex intelligent applications.

The essence of a framework is to provide a proven set of "norms". It abstracts and encapsulates work that is common to all agents (e.g., main cycle, state management, tool call, log logs, etc.) and allows us to focus on their unique business logic, rather than on common bottoms.

#### Why do you need a smart framework?

Before we begin the fight, we need to be clear as to why the framework should be used. The value of using the framework is mainly reflected in the following aspects, compared to the direct preparation of a separate smart script:

1. <strong>Enhance code reuse and development efficiency</strong>: It's the most direct value. A good framework will provide a common one. `Agent` Base class or implementer, which encapsulates the core cycle (Agent Loop) in which an agent operates. Both Rect and Plan-and-Solve can quickly build up standard components based on the framework, thereby avoiding duplication of effort.
2. <strong>Realize decomposition and scalability of core components</strong>: A robust smart system should consist of loosely integrated modules. The framework is designed to force us to separate our attention from each other:
   - <strong>Model Layer (Model Layer)</strong>: is responsible for interacting with large-language models and can easily replace different models (OpenAI, Anthropic, local models).
   - <strong>Tool Layer (Tool Layer)</strong>: provide standardized tool definitions, registration and implementation interfaces, and add new tools without affecting other codes.
   - <strong>Memoory Layer</strong>: Processing short- and long-term memory can be demand-driven to switch to different memory strategies (e.g., sliding windows, summary memories), and this modular design makes the entire system extremely scalable and it is simple to replace or upgrade any component.
3. <strong>Standardized and complex state management</strong>: We're here `ReflectionAgent` realized `Memory` Classes are just a simple beginning. In real, long-lived smart applications, state management is a huge challenge, and it needs to deal with the limitations of context windows, the durability of historical information, and the tracking of multiple rounds of dialogue. A framework can provide a powerful and universal state management mechanism that does not have to be revisited by developers each time.
4. <strong>Simplifying the process of detectability and debugging</strong>: Understanding the decision-making process of an agent becomes critical when its behavior becomes complex. A well-designed framework can incorporate a strong detectable capability. For example, by introducing an event-backing mechanism (Callbacks), we can get to key nodes in the life cycle of an agent (e.g. `on_llm_start`, `on_tool_end`, `on_agent_finish`) Automatically trigger log records or data reporting, thus easily tracking and debugging the full trajectory of the agent. This is much more than adding manually in the code. `print` Statements should be efficient and systematic.

Thus, moving from manual to framework development is not only a change in code organization, but also a necessary way to construct complex, reliable and sustainable agent applications.

#### Selection and comparison of the mainstream framework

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
