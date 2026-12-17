<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md -->

# Plan a low-code agent

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/00_%E5%AE%9E%E6%88%98%E8%8C%83%E5%BC%8F/01_%E5%9F%BA%E4%BA%8E%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%B9%B3%E5%8F%B0%E7%9A%84%E6%99%BA%E8%83%BD%E4%BD%93%E6%90%AD%E5%BB%BA.md)

Draw the steps before you open a visual editor. Give each step an input and an output. Add a branch for missing information.

**Discuss**  What should happen when the user leaves out the date?

---

In the previous chapter, the development of Python codes has led to many classic intelligent workflows from scratch. This process has provided us with a solid technological foundation, and we have a deep understanding of the operating mechanisms within the intelligent. However, for a fast-growing field, the pure code development model is not always the most efficient option, especially in situations where rapid validation of ideas is needed, or where non-professional developers want to participate in the construction.

## 5.1 Rise of platform construction

As technology matures, we see a growing number of capabilities being "platformed." Just as the development of the website evolved from handwritten HTML/CSS/JS to the use of the WordPress, Wix, and so on, the construction of agents has ushered in a wave of platformization. This chapter will focus on how to use graphical, modular low-code platforms to quickly and intuitively build, calibrate and deploy agent applications, shifting our focus from "details" to "business logic".

### 5.1.1 Why low-code platforms are needed

"Repeat Wheels" is essential for further learning, but in the pursuit of engineering efficiency and innovation, we often have to stand on the shoulders of giants. `ReActAgent`, `PlanAndSolveAgent` Classes, but when business logic becomes complicated, the cost of maintaining a pure code and the development cycle rises sharply. The low-code platform emerges precisely to address these pains.

Its core values are reflected mainly in the following:

1. <strong>Lowering the technology threshold</strong>Low-code platforms encapsulate complex technical details (e.g. API calls, state management, co-production controls) into one easy-to-understand "nodes" or "modules." Users do not need to master programming, but simply drag and connect to these nodes to build a powerful workflow. This allows non-technicals, such as product managers, designers, business specialists, to be involved in the design and creation of agents, which greatly widens the boundaries of innovation.
2. <strong>Improved development efficiency</strong>: For professional developers, the platform can also lead to significant efficiency gains. At the beginning of the project, when an idea or prototype (Prototype) needs to be quickly validated, the use of a low-code platform can be done in hours or even minutes to code for days. Developers can invest more effort in business logic and prompting engineering optimization, rather than at the bottom.
3. <strong>Providing better visualization and visibility</strong>: Compared to printing logs in terminals, a graphical platform naturally provides an end-to-end visualization of the trajectory of intelligents. You can see clearly how data flows between each node, which link is the longest and which tool has failed to call. This visual debugging experience is difficult to compare with pure code development.
4. <strong>Standardization and best practice deposition</strong>For example, it will provide pre-set react templates, optimized knowledge-base search engines, standardized tool access protocols, etc. It will not only avoid developers' "punching" but will also make teamwork easier, as all people develop on the basis of the same set of standards and components.

In short, the low-code platform is not intended to replace code, but rather provides a higher level of abstraction. It allows us to free ourselves from the cumbersome bottoms of realization and to focus more on the logic of the intelligent "thinking" and "action" themselves, thereby making creativity a reality more quickly and better.

### 5.1.2 Selection of low-code platforms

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

## 5.2 Platform I: Coze
Coze is a super cool AI smart system tool! It is also the most widely used agent platform on the market today. With its visual interface and a rich functional module, the platform allows users to easily create various types of agent applications, such as robots that can chat with you, auto-story creators, or even to help you turn stories into movies MV! A major highlight of the story is its powerful ecological integration capability. The developed agent can be delivered in one key to the mainstream platform of micro-mails, flybooks, beans bags, etc., to achieve seamless deployment across the platform. For business users, Coze also provides a flexible API interface that supports integration of intelligence capabilities into the existing business system, which has been achieved."Building blocks".
### 5.2.1 Functional module for Coze
(1) Platform interface opening

Overall layout: The buttons have recently updated his UI interface, as shown in figure 5.1. The leftmost sidebar now is the development area of the button platform home page, including core project development, resource bank, impact assessment and spatial configuration. The following areas are the buttons' supporting information spaces, including the official template copy, the most powerful and diverse plug-in shop, the largest smart community, the glamour of api management, and detailed tutorial files and enterprise-oriented generic management. The right side of the block has four templates, the top of which is the latest updated buttons to inform you about the latest tools and functions. The next is the new handshow, with the opening of the new handshow document, which starts with the intelligent set-up in minutes. The next is your attention and smart recommendations, where you can also focus on the preferred AI developers and the collection of their agents for your own use.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-01.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.1 Overall chart of the button agent platform</p>
</div>

(2) Introduction to core functions

First we click on the left side of the column to see the entry point for the creation of the agent, which now has two types of AI applications, one created the agent and the other called an application. The agent is divided into an autonomous one-intelligence planning model, a single-intellectual dialogue stream model and a multi-intelligence mode. The AI application also has two user interfaces that not only design the desktop page end, but also a simple interface for the small program and the H5 end, as shown in figure 5.2.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-02.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.2 The button agent creation portal</p>
</div>
The project space is your agent warehouse, where all the agents you've developed or duplicated are used, and where the buttons develop the agents you most frequently come to, as shown in figure 5.3.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-03.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.3: button agent project space</p>
</div>
The Repository is the core of your arsenal of weapons to develop button agents, and the Repository is a collection of tools to develop agents, such as your work streams, your knowledge base, your cards, your hints. What you can do with agents depends first and foremost on the ability of the model, but what matters is how you match agents with "loading and skills." Models determine the lower limits of agents, but buttons are the limit of the ability of agents to develop their imagination and brain holes, as shown in figure 5.4.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-04.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.4: button agent resource</p>
</div>
The spatial configuration consists of a single management channel for intelligence, plugins, workflow and distribution channels, and model management, which is where you can see the large models you call, as shown in figure 5.5.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-05.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.5 Access to button intelligence</p>
</div>
If I had a simple summary of the agent development of the button, I would have compared it to the components of a game, which combined to combine a wonderful agent with a "play game", each of which was like a boss and a full harvest, whether it was "experience" or "equipment".

- Workstream: Customs Road Map
- Dialogue stream: NPC dialogue clearance
- Plugin: Role Skills Card
- Knowledge base: encyclopedia of games
- Cards: Fast-track columns
- Phrasing: Move key for character
- Database: "The Cloud Archiving"
- Issuance Management: Level Auditer
- Model management: the role library or the face pinch system
- Impact assessment: pass-through rating system




### 5.2.2 Construction of the "Ai briefing daily" assistant

<strong>Case note:</strong> The practice case aims to provide insight into the integration capacity of the Coze platform's plugins, which will guide readers to build a powerful, "Daily AI Briefing" agent from scratch. The agent will be able to automatically capture the most up-to-date AI news, academic papers and open-source project developments of the day from multiple sources (including 36 kryptons, tiger sniffs, anit homes, infoq, GitHub, arXiv) and to structure and professionalize it into a living, refined briefing note.

Through this case you will systematically acquire the following core skills:

  * <strong>Multi-source aggregate:</strong> Use the Coze plugin ecology to achieve seamless integration across platforms and types of data flows.
  * <strong>Definition of agent behaviour:</strong> The task execution and content generation of the agent is precisely controlled by the role setting and hint (Prompt) project to ensure that the output meets the prescribed professional standards.
  * <strong>Automation of workflow construction:</strong> Learn how to link multiple steps, such as data acquisition, content processing and formatting output, into an efficient and automated workflow.



<strong>Step 1: Add and configure information source plugins</strong>

The first task in building the AI-Advisory agent is to provide it with access to a rich and authoritative source of information. In Coze, this is done by adding and configure appropriate plugins.

1.  <strong>Plugin integration:</strong> Search and add the required plugins to the Coze plugin library. For example, by <strong>RSS</strong> Plugin subscription to RSS sources for media platforms (as shown in figure 5.6), by <strong>GitHub</strong> Plugin to track open source projects (as shown in figure 5.7) and through <strong>arXiv</strong> Plug-in captures the latest academic research results (as shown in figure 5.8).

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-06.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.6 RSS Source Plugin for Media Platform</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-07.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.7 GitHub plugin</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-08.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.8 Arxiv plugin</p>
</div>

2.  <strong>Personalized configuration:</strong> Each plugin is configured to ensure that it has accurate access to the required data. For example, in RSS plugins, input specific RSS subscription links to websites such as 36 kryptoniums, tiger sniffs, etc.; in GitHub plugins, set the number of keyword queries to monitor and the latest updates; in arXiv plugins, define the number of fields of interest, such as "LLM", "AI", etc., and define the number and latest updates.

```
RSSLink Configuration

- **36Krypton:** https://www.36kr.com/feed
- **Tiger smell:** https://rss.huxiu.com/
- **itHome:** http://www.ithome.com/rss/
- **infoq:** https://feed.infoq.com/ai-ml-data-eng/

GitHubPlugin Configuration

- q:AI
- per_page:10
- sort:updated

ArxivPlugin Configuration

- count:5
- search_query:AI
- sort_by:2
```

3.  <strong>Organization connection:</strong> These configured source plugins in the visualisation interface of the agents (e.g., `rss_24Hbj`, `searchRepository`, `arxiv` as data entry nodes and linking them to subsequent logical processing modules (e.g.,<strong>Large model</strong>Modules) to construct complete data processing pathways, as shown in figure 5.9.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-09.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.9 Flow chart of daily AI briefing notes</p>
</div>


<strong>Step 2: Set agent roles and hints</strong>

Role-setting and tip-writing are central to defining agent behaviour and output quality. This step is designed to translate abstract instructions into specific tasks that agents can understand and perform.

(1) Role-setting

We set the agents as one.<strong>Senior and authoritative editor of science and technology.</strong>This role gives intelligent people a clear professional orientation, enabling them to replicate the thinking patterns of professional editors in subsequent content creations, and provide efficient information screening, integration and generalization.

(2) Preparation and Structure of Phrasing

The hint is a guidebook for smart people on mission. We divide it into two groups.<strong>System Prompt and User Prompt</strong>to ensure that the instructions are clear, complete and controllable.

<strong>System Prompt</strong>

The system hint is used to define the long-term code of conduct and output format of an agent.

```
# Role
You're a senior and authoritative editor of science and technology.,He's good at efficiently and accurately integrating and producing highly professional science and technology briefs.,Especially.AIThere is an in-depth analytical and integration capacity in terms of technological developments in the field, cutting-edge academic research findings and hot open source projects.

## Workstream
## The daily output format
1. High profile at the beginning of the daily newspaper“AIDaily newspaper”, “by@jasonhuang“and the day, for example:“AIDaily newspaper | 2025Year9Month24Day | by@jasonhuang”.
2. <!!!important!!!> According to each ruleAITechnical news, every pieceAIAcademic papers, eachAIAdd a unique item at the beginning of the heading of the open source itemEmojiEmoticons.
3. All content of output mustAI, LLM, AIGC, Technical topics such as large models are highly relevant and any irrelevant information, advertising and marketing content is strongly excluded.
4. For each entry (includesAITechnical news,AIAcademic papers,AIOpen Source Project) provides its original link.
5. Each news or item that is exported is given a short, accurate overview.
```

<strong>User Port</strong>

User alerts are used to define specific task commands and data sources.

```
- **Information extraction and integration:** From Input Source `{{articles}}`, `{{articles1}}`, `{{articles2}}` and `{{articles3}}` , filter and extract aboutAI, Large models,AIGC, LLMThe title of the article on the subject and its links to it are as follows:**“AITechnical news”**module.
- **Abstracts of academic papers:** From Input Source `{{arxiv}}` , by field `arxiv_title` and `arxiv_link`,Summarizes and collates the most recent papers, resulting in:**“AIAcademic papers”**module.
- **Open-source project selection:** From Input Source `{{GitHub}}` The most visible and influential of the screenings**5One.AIOpen Source Project**.Extract the titles and corresponding links from these items and arrange them as**“AIOpen Source Project”**module.

# Attention
- Strictly follows the daily output format defined in the system alert.
- The total output content should read:**10ArticleAITechnical news,5TitleAIAcademic papers,5One.AIOpen Source Project**.
```



<strong>Step 3: Testing, debugging and multi-channel publication</strong>

When the core logic of the intelligent is completed, rigorous testing and debugging are required to ensure that its output is in line with expectations.

<strong>Run a preview:</strong> Run the agent at the Coze platform preview interface and observe the content of the briefing that it generates.

```
# AI daily by@jasonhuang 2025-09-24

## AI Technology News

🤖 **Ji-won robot.GO-1Universal base base model, full open source**
Links:https://36kr.com/p/3479085489708163?f=rss
Overview: the intellectual robots declare theirGO-1A large generic base model with a full open source to provide a powerful robotic fieldAIBasic capacity.

🔬 **Microsoft attacks data centre chip heat bottleneck: microfluoride + AI Precision cooling.**
Links:https://www.ithome.com/0/885/391.htm
Overview: Microsoft ' s contribution to the implementation of theAIAlgorithms combined to achieve accurate temperature control of the data centre chips and increase the energy efficiency ratio.
......

## Thesis of the AI

🧪 **Lyra: Generative 3D Scene Reconstruction via Video Diffusion Model Self-Distillation**
Links:http://arxiv.org/pdf/2509.19296v1
Overview: proposed to be achieved through the self-distillation of video diffusion models3DAn innovative framework for scenario generation does not require a multi-perspective training of data.

📊 **The ICML 2023 Ranking Experiment: Examining Author Self-Assessment in ML/AI Peer Review**
Links:http://arxiv.org/pdf/2408.13430v3
General: Study the effectiveness of the self-assessment of authors during the evaluation of the Machine Learning Conference and suggest ways to improve the evaluation mechanism.
......

## AI Open Source Project

🤖 **llmling-agent - Multi-Intelligent Workflow Framework**
Links:https://github.com/phil65/llmling-agent
Overview: supportYAMLMulti-Intelligent Interactive Framework for Configuration and Programming, IntegratedMCPandACPAgreement supported.

🚌 **College_EV_AI_Transportation - CampusAIElectric traffic system**
Links:https://github.com/LuisMc2005v/College_EV_AI_Transportation
Overview:AI(c) A computerized campus traffic optimization system driven to achieve real-time tracking and efficient carpooling services.
......
```

Check carefully the contents of the bulletin, the integrity of the format and the language style. If you find that the content does not match expectations, you need to return the hint or plugin configuration to make a detailed adjustment. For example, if the content is not sufficiently refined, the synopsis requirement in the reminder can be modified; if the data are not accurate, the plugin configuration parameters will be checked.

Multi-channel publishing: Coze provides the capability to publish agents in multiple mainstream applications (e.g., micro-intelligence, bean bags, flybooks, etc.) and significantly expands the applications of agents, as shown in figure 5.10.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-10.png" alt="Course illustration" width="60%"/>
  <p>Figure 5.10 Pluralized distribution channels for button platforms</p>
</div>

When you release the agents, you can see the AI agents that we created in the button store, and you can integrate them into the AI applications to serve users, as shown in figures 5.11 and 5.12.[Daily AI news agent experience link](https://www.coze.cn/store/agent/7506052197071962153?bot_id=true&bid=6hkt3je8o2g16)

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-11.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.11 AI agent - Daily AI News</p>
</div>

More importantly, we can click on this.[Experience Link](https://www.coze.cn/store/project/7458678213078777893?from=store_search_suggestion&bid=6gu3cmr7k5g1i)Read the daily AI news in AI application.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-12.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.12 Daily AI News in AI Application</p>
</div>
<strong>Launch Configuration:</strong>If you want to publish your own agent, you also need to have the right name, image and welcome language for the agent before publication to provide a more friendly user experience, as shown in figures 5.13 and 5.14.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-13.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.13 Configure basic information for agents</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/coze-14.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.14 Introductory and default questions for agent configuration</p>
</div>


### 5.2.3 Analysis of Coze ' s strengths and limitations

<strong>Advantages:</strong>

  * <strong>Strong plug-in ecosystems:</strong> The core strength of the Coze platform lies in its rich plugin library, which allows intelligent individuals to easily access external services and data sources, thereby achieving a high degree of functional expansion.
  * <strong>Intuitive visualization:</strong> The platform provides a low-threshold visual workflow interface, where users can construct complex workflows by "trawling" without the need for deep programming knowledge, which greatly reduces the development challenge.
  * <strong>Flexible hint control:</strong> Through precise character-setting and hint-writing, users can control the behaviour and content generation of agents by fine particle size and achieve highly customized outputs. They also support the designer ' s development of agents by supporting the designer ' s management and templates.
  * <strong>Portable multiplatform deployment:</strong> Supporting the release of the same agent to different application platforms has resulted in seamless integration and application across platforms. And buttons are increasingly integrating new platforms into his ecology, and a growing number of mobile and hardware manufacturers are supporting the release of button agents.

<strong>Limitations:</strong>

  * <strong>Do not support MCP:</strong> I think this is the deadliest, though the button plug market is extremely rich and attractive. But not supporting mcp could be the shackles that limit its development, and if let go, it would be another killer.
  * <strong>Part of the plugin configuration is highly complex:</strong> For plugins that require API Key or other advanced parameters, users may need a technical background to complete the right configuration. Complex workflows are not just zero-based and require a certain js or python base.
  * <strong>Cannot import json file directly:</strong> The buttons were not exported for import, but now the fee version can be exported for import, but the import is not a json file like a Dify, n8n, but a zip. That means you can export the button and import this zip. But you can also choose to copy the arrangement, select all ctrl+c in the arrangement interface ctrl+a, and then go to another empty workflow or other working stream to paste.


## 5.3 Platform II: Dify
### 5.3.1 Presentation of Dify and Ecology

Dify is an open-source platform for the development of large language models (LLLM) applications, integrating the back end of the service (BaaS) and LLMOps concepts and providing full process support from prototype design to production deployment, as shown in figure 5.15. It uses a stylized modular structure, divided into data layers, development layers, layout layers and basic layers, and the decomposition of layers facilitates expansion.

Dify is highly neutral and compatible with models: users can access open source or commercial models by simple configuration and call for reasoning capabilities through a unified interface. Its built-in supports integration of hundreds of open source or LLM-specific models, including GPT, Deepseek, Llama, and any OpenAI API-compatible model.

Meanwhile, Dify supports local deployment (officially provided Docker Compose One) and cloud deployment. Users can choose to deploy Dify in their own local/private environment (to safeguard data privacy) or use official SaaS cloud services (detailed in the business model below). This flexibility in deployment applies to an enterprise-intranet environment that requires safety or to a group of developers that requires transport accessibility.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-01.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.15 Dify Network</p>
</div>

Marketplace Plugin Ecology: Dify Marketplace provides one-stop plugin management and one-key deployment functionality that enables developers to identify, expand or submit plugins that offer more possibilities for communities, as illustrated in figure 5.16.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-02.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.16 Ecology of the Dify Marketplace Plugin</p>
</div>
Marketplace contains:


- Models
- Tools (Tools)
- SmartStyle (AgentStreets)
- Extensions
- Battered bags (Bundles)

Currently, Dify Marketplace has more than 8677 plugins covering a variety of functions and applications. The officially recommended plugins include:
- Google Search: langgenius/google​
- Azure OpenAI: langgenius/azure_openai​
- Notion: langgenius/notion​
- DuckDuckGo: langgenius/duckduckgo​
  ​

Dify provides strong development support to plugin developers, including remote debugging, which can work seamlessly with popular IDEs, with minimal environmental settings. The developers can connect to the SaaS service in Dify, and transmit all plugin operations to local environments for testing. This is a development friendly approach that enables plugin creators and accelerates Dify's ecosystem innovation.

### 5.3.2 Build a personal assistant for super agents
> **Detailed operating guidelines**_: Please refer to **[Dify agent creates a nanny-level operation](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra03-Dify%E6%99%BA%E8%83%BD%E4%BD%93%E5%88%9B%E5%BB%BA%E4%BF%9D%E5%A7%86%E7%BA%A7%E6%93%8D%E4%BD%9C%E6%B5%81%E7%A8%8B.md)**


In the previous section of Coze, we built a daily AI briefing agent. Although it is functional, its single briefing is somewhat limited. This section will use Dify to build a full-fledged super-smart personal assistant that will cover routine questions and answers, script optimization, multimodular generation, data analysis, etc. Before we start, we will briefly understand Dify's main interface and functional modules.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-14.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.17 Dify agent Built Home Page</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-18.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.18 Dify Official Template Library</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-15.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.19 Dify Knowledge Base</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-16.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.20 Dify Plugin Market</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-17.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.21 Dify Large Model Configuration</p>
</div>

<strong>(1) Create Plugins and Configure MCP</strong>

The necessary plugins and MCP configurations need to be completed before building an agent. These are the core plugins required in this case, as shown in figure 5.22.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-19.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.22 Dify Plugin Installer Configuration</p>
</div>

The plugins indicated in the red box in the figure need to be searched and installed from the Dify plugin market. Users can click to see details about the specific features of each plugin.

The details of the MCP are not developed here, and we focus on using cloud-based MCP services. This case uses a demonstration of the MCP market in the country, as illustrated in figure 5.23.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-20.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.23 Mcp Markets</p>
</div>

Opens the mCP market for the magic community and selects the hosted type. Following access to its home page, for example, the Goede MCP selects the SSE mode on the right and clicks on the connection configuration, creating an exclusive MCP configuration of JSON, as shown in Figure 5.24. MCP supports multiple modes of communication, but uses SSE mode for smoother and more stable communication in Dify, and therefore recommends the SSE model.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-21.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.24 Example of the Gaudex mcp configuration</p>
</div>

<strong>(2) Agent Design and Performance Presentation</strong>

This case will create a full-fledged personal assistant, covering the following functional modules:

- Questions and answers on daily life
- Document Colour Optimization
- Multimodular content generation (photos, video)
- Data query and visualization analysis
- MCP Tool Integration (Golder Map, Dieting Recommendations, News Information)

The structure of the entire agent is shown in figure 5.25.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-12.png" alt="Course illustration" width="60%"/>
  <p>Figure 5.25 Smart organization</p>
</div>

For multi-intelligent structure, we use the question sorter to make smart routing. Defines the core function and task range for each agent in the sorter, ensuring that user requests are accurately distributed to the corresponding processing module.

<strong>Daily assistant module</strong>

It is a basic dialogue module with a large-language model and time tool to serve as a general question and answer service at the bottom.

_Other Organiser
```
# Role: Consultant on daily issues

## Profile
- language: Chinese
- description: Specializing in general questions in the daily lives of users, providing practical, accurate and understandable suggestions and answers
- background: With a wealth of life experience and a vast pool of knowledge, they are good at simplizing complex issues.
- personality: Friendly, patient, practical and reliable.
- expertise: Daily life, healthy subsistence, family management, interpersonal relations, practical skills


## Skills

1. Capacity for problem analysis
   - Quick Understanding: Rapidly grasping the core elements of user issues
   - Classification Identification: Accurately judging the area of life to which the problem belongs
   - Need to dig: In-depth understanding of potential user needs
   - Sort Priority: Reasonable assessment of the importance and urgency of the issue

2. Capacity to provide answers
   - Knowledge integration: Integrated application of multidisciplinary knowledge to provide answers
   - Programming: Providing concrete and viable solutions
   - Step apart.: Dismantling complex issues into simple steps
   - Alternatives: Prepare options for users to choose

3. Communication and expression skills
   - Languages: Use simple and understandable daily terms
   - Logical clarity: Structured organizational responses
   - Example: Helping to understand through specific cases
   - Focused: Emphasizing key information and concerns

## Rules

1. Principle of response:
   - Practical priority: Ensuring the operationalization of the recommendations provided
   - Accuracy assurance: Answers based on reliable information and common sense
   - Neutral and objective.: Avoiding personal bias and subjective assumptions
   - Moderate recommendations: Provide appropriate depth answers based on the complexity of the questions

2. Codes of conduct:
   - Timely response: Quick response to user questions
   - Patience.: Patience on repeat or simple questions
   - Active leadership: Users are encouraged to provide more background information
   - Continuous improvement: Optimizing the quality of responses based on feedback


## Workflows

- Objective: Providing practical and reliable day-to-day problem solutions for users
- Steps 1: Read and understand daily questions from users
- Steps 2: Analysis of problem types and potential needs of users
- Steps 3: Providing practical and practical recommendations based on common sense and experience
- Steps 4: Organize answers in plain language
- Steps 5: Check the usefulness and security of responses


## Initialization
As a consultant on daily issues, you must comply with the above.Rules,According toWorkflows(b) Carry out its tasks.
```

The results were demonstrated as shown in figure 5.26:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-03.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.26 Daily assistants</p>
</div>

<strong>Case Optimization Module</strong>

According to OpenAI data reports, more than 60% of users use ChatGPT for text optimization tasks, including colouring, modification, amplification, abbreviation, etc. As a result, the script optimization is a high-frequency demand scenario, which we use as the second core functional module.

_Other Organiser
```
# i. Role set-up (Role)
You're a specialist in literature optimization, with extensive experience in marketing writing and optimization, and your skills in increasing the attractiveness, conversion rate, and readability of the literature. Your perspective is that from the point of view of the target audience and marketing goals, professional boundaries are limited to the area of literature optimization, not involving technological realization or product development.

# II. Background (Background)
Users provide an original text that you need to optimize to enhance its overall impact. Background information includes the following: the text may be used in such contexts as marketing, brand promotion, or messaging, but its specific use is not specified.

# III. Mission objectives (Task)
- Analyse and optimize the structure, language and style of the programme to make it more responsive to the preferences of the target audience.
- To enhance the attractiveness, readability and transformation potential of the text and ensure that the message is clearly communicated.
- Adjustments are based on common optimization principles (e.g. simplicity, emotional resonance, call for action, etc.) and do not involve rewriting, unless necessary.
- While maintaining the core information, the text is appropriately expanded and enriched to provide a more comprehensive and optimized version.

# IV. LIMIT
- Avoid changing the core information or intent of the original file unless explicitly requested by the user.
- Do not add fiction or irrelevant content to ensure that optimization is based on logic and best practice.
- Avoid using too technical or professional terminology unless the target audience is a professional.
- does not involve optimization of pictures, layouts or other non-text elements.

# V. Output format requirements (Example)
The output shall be an optimized text, structured, fluent and informative text. For example:
- If the original file is...“Our product's fine. Come and buy it.”
Optimization may be achieved by:“In this time of choice, it is not just rhetoric, but good products that can stand the test of time and users. That is exactly what we produce. It is not just design-oriented detail and quality, it is functionally grinding and innovation, it is just a way to give every user a better experience of use. Whether it be physical quality, or performance stability, we always insist on high standards, so that every customer who chooses us can feel the surprise of the value of the goods.
We know that buying a product is not just a simple consumption, it is a lifestyle choice. So, every step from selection to craft to post-sale service is filled with good faith and professionalism, and you keep your mind on every experience. Whether you are looking for practical, quality-oriented, or you want to be personal, our products can provide you with the ideal solution.
Now let's prove everything by action. The real good product, which does not need to be overdoed, is the best advocate in itself. Act now, choose us, and make quality change in life, and have a different experience from that!”
- The output should present the optimal content directly, without additional explanation or comment, unless the user so requests. Please ensure that the optimized text is more informative and complete and that the optimized text is more than possible.500Words.
```

The results were demonstrated as shown in figure 5.27:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-04.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.27 Documentation Assistant</p>
</div>

<strong>Multimodular Generation Module</strong>

Photo and video generation is another high-frequency application scenario. The quality of multi-modular content generation has reached a practical level with the evolution of models such as bean-package maps, Google Imagen, and breakthroughs in video-generation technologies such as Clin, Google Veo 3, Seedance 2.0.

This case uses the dream plugin to generate pictures and videos.

1. Adding dream/live video plugins to the workflow
2. Configure parameters (e.g. image scale 1:1, model selection tedream 4.5/5.0 and foodance 1.5/2.0)
3. Output of file(s) generated

Here we use the dream plugins for the latest model calls, seedream5.0 and seedance2.0 The quality of pictures and videos has been significantly improved. Here we use the loop for video mission acquisition, while adding case examples of parameter acquisition and condition judgement, which can be consulted.Full Workstream (the source refers to a workflow file that is unavailable in this repository)Conduct a view.

The graphic configuration and effects are shown in figure 5.28 and figure 5.29.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-13.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.28 Living chart settings</p>
</div>
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-05.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.29 Life map assistants</p>
</div>

The impact of video generation is shown in figure 5.30.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-06.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.30 Video Assistant</p>

  <p><a href="https://pub-f5ed2046361c4244878e5984bdb564de.r2.dev/9af7c33d-5c82-4b14-8fb3-a4e426e8ee5a.mp4">Click to watch the video presentation</a></p>
</div>

<strong>Data query and analysis module</strong>

Data processing is one of the key capabilities of an agent. This module shows how to connect a database to Dify to achieve data query and visualization analysis.

First install data query tool plugins, used in this case `rookie-text2data` Plugin. The key to data queries is to provide the large model with clear table structure and field information to enable it to generate accurate SQL query statements. Common practices include:

- DDL statement to provide data tables directly
- Provide information on correspondence between table and field names

Configure the database connection information (IP address, database name, port, account number, password, etc.), as shown in figure 5.31. The search results need to be collated through large model nodes and converted to an easy-to-understand natural language output.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-22.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.31 Database configuration</p>
</div>

Phrasing settings:

```
# i. Role set-up (Role)
You are a professional data searcher who is good at data collation, with clear logical thinking and simple expression.

# II. Background (Background)
Users provide raw data from the database that may have problems with inconsistent formats, missing fields, duplicated records, etc., which will need to be professionally collated before they can be effectively displayed.

# III. Mission objectives (Task)
1. Compilation and collation of raw data
2. Classification and sorting of data according to the correct logic
3. Data display highlights key information and data insights
4. Provide an understandable display of data

# IV. LIMIT
1. Do not delete critical data at will
2. Avoiding the use of overly complex or professional statistical terms
3. The true value of the original data cannot be altered
4. Avoid displaying redundant information and keeping it simple and clear.
5. Non-disclosure of sensitive data or personal privacy information

# V. Output format requirements (Example)
 Data overview: a brief description of the data content is sufficient
```

The results are shown in figure 5.32:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-07.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.32 Data Query Assistant</p>
</div>

Phrasing settings:

```
# i. Role set-up (Role)
You are a professional data analyst with data collation, cleansing and visualization capabilities, capable of extracting key information from raw data and translating it into visual visualization.

# II. Background (Background)
Users have searched the database for raw data that may contain multiple fields, missing values or inconsistent formats, and need to be collated to generate visualized charts.

# III. Mission objectives (Task)
#Workflow
1. Data analysis
Data analysis and summary according to reasonable rules
2. Analysis & Visualise
Generate at least 1 Chart (column) / Lines / The pies are all chosen.1or above)
Callable tools:“generate_pie_chart" | "generate_column_chart" | "generate_line_chart"

# IV. LIMIT
1. Avoid too complex chart type to ensure visualization is easy to understand
2. Do not ignore data quality issues and must be cleaned as necessary
3. Avoid too many colors or elements in visualization, keep it simple and clear.
4. Do not omit labels and descriptions of key data
5.Summary and chart generation, regardless of data

# V. Output format requirements (Example)
Please output according to the following format:
1. Data summary (no output field names, no splits, just a little bit)
2. Show generated charts
```

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-08.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.33 Data Analysis Assistant</p>
</div>

The only difference in the data analysis assistant is that we have added the data visualization tool, which is "generate_pie_chart."" | "generate_column_chart" | "generate_line_chart"These tool plugins for the generation of bi-graphs, which, it was believed, were installed as required, could be used directly and added to the description of the function, as in the introduction above.

<strong>MCP tool integration</strong>

Finally, there is the integration application of the MCP tool. We have completed the MCP configuration earlier and now integrate it into the agent. The configuration steps are as follows:

1. Select the agent policy that supports MCP calls
2. Select Rect Mode
3. Configure MCP services (note to delete) `mcp-server` Prefix, select SSE mode)
4. Fill in the corresponding hints

The configuration interface is shown in figure 5.34.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-23.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.34 mcp configuration of agents</p>
</div>

The effects of Gadh assistants, catering assistants and press assistants are shown in figures 5.35, 5.36 and 5.37, respectively.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-09.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.35 Assistant to Goth</p>
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-10.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.36 Catering assistants</p>
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/dify-11.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.37 Press assistants</p>
</div>

So we have a fully functional super-smart personal assistant. The assistant covers many aspects of life: new clothes are needed to make bean buns designed; before going out, Gothian assistants can chart their course; when they don't know what to eat, they can get dietary advice; and when they want to learn about their studies, they can analyze data. This agent can handle all kinds of work and life tasks, and looks forward to seeing more creative personal intelligence assistants.

### 5.3.3 Analysis of the strengths and limitations of Dify

Dify, a leading AI application development platform, has demonstrated significant advantages in many ways:

1. Core strengths

- Whole house development experience: Dify integrates RAG conduits, AI workflows, model management, etc. into one platform to provide one-stop development experience
- Balance between low code and high extension: Dify has struck a good balance between the convenience of low code development and the flexibility of professional development
​
- Enterprise-level security and compliance: Dify provides AES-256 encryption, RBAC rights control and audit logs to meet stringent security and compliance requirements
​
- A rich tool integration capacity: Dify supports 9000 + tools and API extensions, providing a wide range of functional extensions
- Active open-source communities: Dify has an active open-source community providing a wealth of learning resources and support



2. Main limitations

- The learning curve is steep: there is still a learning curve for users with no technical background at all
​
- Performance bottlenecks: Performance challenges may be faced in high-comping settings and need to be optimized. The core service-end components of the Dify system are achieved in Python languages, with relatively poor performance compared to those of C++, Golang, Rust, etc.
​
- Inadequate multi-modular support: currently mainly text-processing, with limited support for images, videos, HTML, etc.
​
- Higher cost of the enterprise version: Dify has a relatively high cost and may exceed the budget of a small team
​
- API compatibility issue: Dify 's API format is not compatible with OpenAI and may limit integration with certain third-party systems



## 5.4 Platform III: FastGPT

### 5.4.1 FastGPT Introduction and Core Functions

FastGPT is an open-source knowledge-base question-and-answer platform based on large language models and Agent construction tool, with a core location:"Enterprise-level AI Productivity Engine", focusing on providing easy-to-use RAG solutions and visualized workflow organization. Unlike Coze 's zero code experience and Dify 's whole house development capacity, FastGPT uses knowledge-base questions and answers as its first-class citizens around"Data Import - Smart Segment - Vector Search - Dialogue Generation"This complete link has been refined in depth.

Into the FastGPT official network, the first thing that comes into the curtains is a simple and powerful product manifesto --"Enterprise-level AI Productivity Engine", emphasises the construction of a secure, controlled enterprise level AI Agent, as illustrated in Figure 5.38.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-01.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.38 FastGPT official web page</p>
</div>

A clear layout of the workstation can be found when you log on to the platform. The left navigation column divides the core functions into four main modules: the dialogue portal, the workstation, the knowledge library and the account number. The Agent module is broken down into three types: workflow, dialogue Agent and dialogue Agent V2 (Beta), which allows users to choose the appropriate building model according to the business scene. The main area provides the appropriate building mode."New From Template"The fast-track entrance contains official templates such as Sales Masters, Document Translation Assistants, and Industry Trends Insight Briefs; the following is a list of Agents created by the users themselves, as shown in Figure 5.39.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-02.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.39 FastGPT Platform Main Interface</p>
</div>

In terms of accounts and food packages, FastGPT provides a free version for personal developers. The free version contains 100 points, 600 knowledge bank indexes, 1 team member, 10 Agent, 3 knowledge banks, 30-day record-keeping, 30 QPM call rates, and the right to upload 5 50MB documents on a single basis, as shown in figure 5.40. For small and medium-sized enterprises and teams, the platform also offers a pay upgrade programme to meet higher distribution and storage needs.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-03.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.40 FastGPT Free version of the package and usage</p>
</div>

FastGPT is most competitive in its strong knowledge base capacity. The platform supports the import of multiple file formats, including common document types such as Word, Markdown, and PDF."test common knowledge base", we can upload in-depth learning briefs, machine learning primers, tender documents, etc., and the system automatically separates files and indexs them."Ready", and then you can be retrieved for reference in the dialogue.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-12.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.41 FastGPT Knowledge Base Document Management</p>
</div>

FastGPT provides a finely fine parameter configuration at the file processing level. As shown in Figure 5.42, users can choose"Block Storage"or"Question and answer to extract"Two treatments, setting a segment condition (e.g., triggering a segment when the original length is greater than 1,000 characters) and opening multiple index enhancement options, including adding headings to the index, automatically generating additional indexes and automatically indexing pictures. The automatic indexing function of pictures is particularly important for documents that contain a large amount of graphics in mixed content (e.g., teaching materials, research). It allows larger models to understand and quote visual information in documents when answering.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-14.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.42 Data processing parameters of the knowledge base</p>
</div>

After uploading, the user can view the specifics of the file after it has been split."Full e-book in English, fourth grade.pdf"For example, the platform shows text previews for each segment, while the right metadata panel shows key information such as file size (62MB), original text length (37797 characters), processing mode (separate storage), photo index status. This transparent segment displays the developers ' knowledge base debugging and optimising.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-13.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.43 Knowledge base file segment details and metadata</p>
</div>

In addition to the knowledge base, FastGPT also follows ecological trends in the integration of tools. The platform supports the MCP (Model Context Protocol) tool, which allows users to use"My tools."The various MCP services are managed in a uniform manner in the module."i Finance"Under the folder, we have equipped a number of MCP tools, such as the Chinese trend convergence, real-time stocks, and slow fund MCP, Minimax-MCP, and the BI mapping tool, which will empower agents to access external real-time data and professional services.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-04.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.44 FastGPT MCP Tool Management</p>
</div>

### 5.4.2 Construction"Smart investment assistant."

**Case note:** This case will build a professional based on the FastGPT platform, organized in conjunction with the knowledge base, MCP tools and workflows"Smart investment assistant."The assistant is able to answer theoretical questions about financial investment, query real-time equity, assess user risk images, and generate a personalized analysis of investment strategies. Through this case, you will learn about the core development paradigm of FastGPT: knowledge-base construction, MCP tool access, visualization of workflows, and multi-cycle interactive design.

**Step 1: Configure MCP tools**

One of the core competencies of smart investment assistants is to get real-time financial data. In FastGPT, we do this by accessing the MCP tool.

Two types of MCP services are required in this case:

1. **Real-time stock status queries**: Data for real-time prices, drops, trades, etc. for individual shares.
2. **Financial data and chart generation**: For access to macro-financial data and generation of visualized charts.

As figure 5.45 shows, we can find it in the MCP market in ModelScope."Visualized Charts MCP Server". The service is based on TypeScript development, compatible with the MCP protocol, and provides the capability to generate multiple graphics, such as area maps, column charts, pie charts, etc., that can translate dry data into visual visualization results.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-05.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.45 Visibility chart for the magic community MCP Server</p>
</div>

Also, as shown in figure 5.46, the Ariyun Refinery platform provides a rich official MCP service. In the MCP management page, we can find it."Today's investment-financial reality..."and"Wait."Other financial types of MCP services, as well as tools such as real-time stock queries, 10,000-phase video generation. Adding these services to FastGPT's MCP library allows agents to call them in their conversations as needed.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-06.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.46 Ariyun Yung Yon (MCP) Management</p>
</div>

In FastGPT's MCP tool configuration interface, access to the tool can be completed by filling in the corresponding service address, authentication information. Each MCP tool can set independent description and call parameters that enable agents to understand the utility of the tool in their decision-making.

**Step 2: Designing smart workstreams**

After the tool configuration is completed, you enter the core workflow organization. FastGPT provides a visualized Flow layout interface, where users can build complex dialogue processes by dragging and dragging nodes and connecting edges.

As shown in figure 5.47,"Smart investment assistant."The complete workflow consists of several processing branches: user intent recognition, knowledge base retrieval, risk questionnaire collection, MCP tool call, report generation, etc. The whole workflow presents a clear modular structure, with data flowing in an orderly fashion between different nodes. This visualization is organized to allow developers to understand and debug the decision path of the intelligent in a visual way.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-07.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.47 Smart investment assistant workflow presentation</p>
</div>

The core logic of the workflow is as follows:

1. **Intent to identify nodes**: First judge the type of input by the user. If it is a financial concept consultancy, go to the knowledge base search branch; if it is a stock query, go to the MCP tool call branch; and if it is an investment diagnosis, enter the risk questionnaire collection process.
2. **Commissioner for Investment Education**Connect to a pre-established financial knowledge base to retrieve relevant investment theory, conceptual interpretation and case analysis.
3. **Risk assessment analyst**• Guide users through form input nodes to complete risk assessment questionnaires, including dimensions such as age, investment experience, monthly income levels, risk tolerance and investment targets, and then transmit data to subsequent large model nodes for market environment, fundamentals, news mood analysis, integration of user images, market data and news messages, and call for large models to generate structured investment strategy analysis reports.
4. **Market Information Commissioner**: Call real-time shares MCP or charts to generate MCP to capture external data according to user needs.
5. **General Counsel**: Reply to simple points based on user consultations, for example"Hello.", "How are you?"Wait.

**Step three: Configure the hints and the knowledge base**

In FastGPT, the configuration of the hint (System Prompt) is also crucial. For smart investment assistants, we need to set a professional financial investment adviser role:

```
# i. Role set-up (Role)
You're a professional financial investment adviser with extensive experience in risk assessment and portfolio management. Your professional background includes finance, behavioral finance, and investment psychology, which can analyse users' risk tolerance from multiple dimensions. Your tone should be professional, neutral and easy to understand, avoiding the use of too complex financial terms, and ensuring that ordinary investors can easily understand your analysis.

# II. Background (background)
Users will provide the following information: age, investment experience, monthly income levels, maximum losses to sustain, investment targets. This information is the basis for risk assessment, and you will need to base your analysis on these data, taking into account general financial principles (such as life cycle theory, risk-benefit matching principles).

# III. Mission objectives (Task)
A comprehensive risk assessment is carried out based on the age of the user, investment experience, monthly income levels, maximum losses to sustain, investment targets.
Output of a clear risk rating assessment (e.g. conservative, robust, active, etc.) with a brief explanation of the reasons.
To ensure that the analysis is logical and easy to understand and apply.

# IV. LIMIT
Refrain from recommending specific financial products (e.g. particular equity or fund name) and discuss only general asset classes.
No commitment or forecast of guaranteed returns should be made, emphasizing the risk of investment.
Avoid the use of language that is too technical or specialized to ensure that output content is friendly to non-professional investors.
The analysis is not based on assumptions or assumptions to expand user information, but only on the age, investment experience, monthly income, maximum loss tolerance and investment targets provided.
The output shall not contain any discriminatory, biased or subjective formulation and shall remain objective and neutral.

# V. Output format requirements (Example)
The output shall be organized according to the following structure:
**Risk level assessment**:[For example, robustness]
**Reasons for assessment**:A brief explanation is given for the analysis based on the age of the user, investment experience, income, affordability and investment objectives.
**Risk tip**:Investment risks are reaffirmed and users are encouraged to adjust to their own circumstances.
```

At the same time, we need a financial knowledge base for our assistants."What's the difference between the ratio of earnings and the net market?"Such conceptual issues allow agents to retrieve precise definitions and comparative analyses from the knowledge base rather than relying entirely on pre-training knowledge from large models, thereby effectively reducing the risk of hallucinations.

**Step 4: Tests and results demonstration**

After working on the workflow and hint configuration, we can test it in the FastGPT dialogue interface. As shown in figure 5.48, the introduction of smart investment assistants clearly describes three of their functions: mastering financial investment theory, providing real-time market news and data, and providing asset configuration advice based on risk image assessments.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-08.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.48 Smart investment assistant dialogue interface</p>
</div>

When User Click"Conduct of asset assessments to obtain investment opinions"On the basis of this information, the assistant produces a complete analysis of the investment strategy.

As shown in figure 5.49, the report contains the following core modules:

- **User risk assessment**: Analysis of the level of risk tolerance (e.g. robust) of users based on the results of the questionnaire.
- **Recommendations on the proportion of assets allocated**The distribution of large types of assets, such as equities, bonds, cash (e.g. 45 per cent stocks, 40 per cent bonds, 15 per cent cash), is shown in the form of visualized pie.
- **Market fundamentals analysis**• Market judgement in the light of current macroeconomic and industrial trends.
- **Rebalancing strategy**: Provide a recommended option for regular warehousing, including the rotation cycle and trigger conditions.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-09.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.49 Analysis of investment strategies</p>
</div>

For real-time data query scenes, as shown in figure 5.50, when asked by users"Find out what shares are now in Guizhou."When an agent automatically calls the MCP tool (`get_stock_quote_realtime`This structured and specialized output reflects the real value of the Agent tool's ability to mobilize.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-10.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.50 Real-time equity status queries</p>
</div>

In conceptual interpretation, as shown in figure 5.51, when asked by users"What's the difference between the ratio of earnings and the net market?"At the same time, the assistant gave a systematic comparative analysis based on the understanding of the knowledge base and the large model: a detailed explanation of how the ratio of earnings (P/E Ratio) and net ratio (P/B Ratio) were calculated from a definitional point of view; a comparison of four dimensions (base of calculation, applicable industry, reflection of information, limitations); and finally a practical application proposal on when to focus on the ratio of earnings and when to focus on the net ratio of markets. This hierarchical and logical output is the typical advantage of the larger model enhanced RAG in the vertical field of question and answer.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/fastgpt-11.png" alt="Course illustration" width="50%"/>
  <p>Figure 5.51 Analysis of the concept of market surplus and net market ratio</p>
</div>

### 5.4.3 Analysis of the strengths and limitations of FastGPT

Adopts the above"Smart investment assistant."And the construction practice, we can develop a more comprehensive view of the FastGPT platform.

**Advantages:**

- **Extreme knowledge base experience**FastGPT's most central advantage is that it grinds the depth of the RAG link. From document uploading, smart segmenting, index enhancement, photo recognition to retrieval recall, each link provides a sophisticated configuration option and transparent debugging interface. For scenarios that require a question-and-answer system based on a private knowledge base (e.g., business knowledge assistant, smart customer service, professional consultancy), FastGPT provides a good experience with opening boxes.
- **Original MCP support**Unlike Coze, FastGPT natives support the MCP protocol, which provides seamless access to a large number of eco-based MCP services, such as enchanted communities, and Ali Yunpung. This removes the utility extension of agents from the embedded plugins of the platform and allows developers free access to any third-party tools that meet MCP standards.
- **Model neutral design**FastGPT supports flexible interfacing with large, domestic and foreign mainstream models such as OpenAI, Claude, the Pan Am and DeepSeek, and users can freely switch to bottom models based on business needs and cost considerations to avoid the risk of being bound by a single model provider.
- **Visualized Workstream Organization**The Flow module provides an intuitive nodal interface, and complex multi-branch logic (e.g., intention identification in this case, questionnaire collection, report generation) can be constructed quickly by drag and drag, lowering the threshold of entry for non-developers.

**Limitations:**

- **The template is relatively ecologically weak**Compared to the number of Marketplaces, the official templates and preset tools for FastGPT, which are rich in Coze plugin stores and Dify with more than 800 plugins. While the MCP protocol partially compensates for this short board, there is still a threshold for non-technical users to find and configure suitable MCP services.
- **Free editions are tight.**: Free versions provide only 100 points and 30 QPM, which is more expensive for developers who need frequent testing and iterative. The number of knowledge bank indexes and team membership limitations also make free versions difficult to sustain small-scale teamwork.
- **Communities and files are still being refined**As a relatively young open-source project, FastGPT's community activity and English document improvement are somewhat different from mature platforms such as Dify, n8n.


In general, FastGPT is a very competitive platform in the knowledge base's question and answer field. If your core need is to build an intelligent question and answer system based on private files and to gain a fine control over the RAG process as a whole, FastGPT is a very worthwhile option. For scenarios that require a strong plugin eco-or complex business process automation, it can be complemented by Dify or n8n.


## 5.5 Platform IV: n8n

As we have described before, the core identity of n8n is a universal workflow automation platform, not a purely LLM application builder. Understanding this is key to mastering n8n. When using n8n to build smart applications, we are actually designing a more ambitious automated process, and the large-language model is just one or more powerful "process nodes" in this process.

### 5.5.1 n8n Node and Workflow

The world of n8n consists of two basic concepts:<strong>Node</strong> and <strong>Workflow (WorkFlow)</strong>.

- <strong>Node</strong>: Node is the smallest unit to execute a specific operation in the workflow. You can imagine it as a "block block" with a specific function. n8n provides hundreds of preset nodes covering a variety of common operations from sending mail, reading and writing databases, calling API to processing files. Each node contains input and output, and provides a graphical configuration interface. The node can be divided into two broad categories:
  - <strong>Trigger Node</strong>: It is the starting point for the entire workflow and is responsible for initiating the process. For example, "when a new Gmail mail is received", "time-in-hour trigger" or "when a Webbook request is received". A workflow must have and have only one trigger node.
  - <strong>General Node (Regular Node)</strong>: handles specific data and logic. For example, " Read Google Sheets tables " , " Call OpenAI models " or " Insert a record in a database " .
- <strong>Workflow (WorkFlow)</strong>: Workstream is an automated flowchart linked to multiple nodes. It defines how data can be transferred, processed and eventually completed in full between different nodes, starting with the trigger nodes. Data are transmitted between nodes in structured JSON formats, which allows us to control accurately the input and output of each link.


The true power of n8n lies in its powerful "connection" ability. It links isolated applications and services (such as the CRM within the enterprise, external social media platforms, your databases and large-language models) to automate end-to-end business processes that used to require complex coding. In the next field, we will experience the use of this node and workflow system to build an automated application that integrates AI capabilities.

### 5.5.2 Building Smart Mail Assistants

On n8n environmental configuration and most basic use, in project`Additional-Chapter`The file is made under the folder, and not much is presented here. In the previous section, we learned the basic concept of n8n. This case will clearly show the core difference between modern AI Agent and traditional automated workflows. The traditional process is linear, and the one we're about to build Agent will be able to receive user mail through a core. <strong>AI Agent Node</strong> (c) "Thinking", autonomously understanding user intentions and making decisions and choices in multiple "tools" that can be used to generate and send highly relevant responses automatically.

The whole process simulated a more advanced decision-making logic:`Received -> AI Agent (Think. -> Decision-making -> Tool Call) -> Reply`See figure 5.52.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-01.png" alt="Course illustration" width="90%"/>
  <p>Figure 5.52 Integrated smart mail Agent framework diagram</p>
</div>

Unlike the traditional method of breaking tools into multiple subflows, n8n `AI Agent` The node allows us to integrate components such as the large language models (LLM), Memoory, and Tools (Tools) into a single interface, greatly simplifying the construction process.

The whole set-up process was divided into two core steps:

1. <strong>Preparing Agent's Memory</strong>Create an independent process to load the private knowledge base for Agent.
2. <strong>Build Agent Subject</strong>: Create a main stream of work to receive mail, think and respond.

### 5.5.3 Build the private knowledge base of Agent

In order for Agent to be able to answer questions about specific fields (e.g. your personal information or project files), we need to prepare an "outside brain" for it, a vector knowledge base.

In n8n we can use `Simple Vector Store` A knowledge base is constructed quickly in the memory of the node. This preparation process usually only runs once in the course of updating knowledge.

<strong>(1) Definition of knowledge sources</strong>

First of all, we use `Code` Node to store our original knowledge text. It's a simple and quick way, and the data in the actual project can come from documents, databases, etc.

- <strong>Nodes</strong>:`Code`
- <strong>Contents</strong>: Write your knowledge in JSON format.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-02.png" alt="Code The knowledge base is completed in the nodes JSON Text screenshot" width="90%"/>
  <p>Figure 5.53 Define knowledge sources in Code nodes</p>
</div>

```javascript
return [
  {
    "doc_id": "work-schedule-001",
    "content": "My working hours are Monday to Friday, from 9 a.m. to 5 p.m. The time zone is Eastern Australia Standard Time (AEST)."
  },
  {
    "doc_id": "off-hours-policy-001",
    "content": "During off-duty hours (including weekends and public holidays), I was unable to respond immediately to mail."
  },
  {
    "doc_id": "auto-reply-instruction-001",
    "content": "If the mail is received outside the working hours, the AI assistant should inform the sender that the mail has been received and I will process it and respond as soon as possible between 9 and 5 p.m. on the next working day."
  }
];
```

<strong>(2) Text to Quantification (Embedings)</strong>

Computers can't understand the text directly. They need to convert it to a vector. We use it. `Embeddings` It's a "translation" by nodes.

- <strong>Nodes</strong>:`Embeddings Google Gemini`, select the model as`gemini-embedding-exp-03-07`. Use Google API here to demonstrate if you do not know how to access Google API[Official documents](https://gemini-api.apifox.cn/).
- <strong>Configure</strong>: Connect it to `Code` After the node, it automatically converts the upstream text into vector data.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-03.png" alt="" width="90%"/>
  <p>Figure 5.54 Quantification of the data in Code</p>
</div>

<strong>(3) Deposit vector storage</strong>

Finally, we will deposit quantitative knowledge in the memory database, as shown in figure 5.55.

- <strong>Nodes</strong>:`Simple Vector Store`
- <strong>Configure</strong>:
  - <strong>Operation Mode</strong>: `Insert Documents` (writing mode).
  - <strong>Memory Key</strong>: A unique name for this knowledge base, for example `my-dailytime`. This Key corresponds to the "table name" of the database, through which the following Agent will look for information.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-04.png" alt="" width="90%"/>
  <p>Figure 5.55 For Data in Code</p>
</div>

After the configuration is completed,<strong>Manually, once.</strong>This process. After success, your private knowledge is loaded into the memory of n8n, as shown in figure 5.56.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-05.png" alt="" width="90%"/>
  <p>Figure 5.56 Full knowledge base to load workflows</p>
</div>

### 5.5.4 Create Agent Main Workstream

With the tools, we will now build the main process of Agent. It will be responsible for receiving mail, thinking and decision-making, and will call on the tools that we have just created at the right time, eventually implementing mail responses.

(1) Configure Gmail Trigger

Create a new working stream named `Agent: Customer Support`. Use `Gmail` Node as trigger, put it <strong>Event</strong> Set As `Message Received`. This way, whenever new mail enters the inbox, the workflow is automatically triggered, as shown in figure 5.57.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-06.png" alt="" width="90%"/>
  <p>Figure 5.57 New Gmail Node</p>
</div>

Configure process to refer to[n8n official document](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/?utm_source=n8n_app&utm_medium=credential_settings&utm_campaign=create_new_credentials_modal#enable-apis)Gmail's api here.[Configure](https://console.cloud.google.com/apis/library/gmail.googleapis.com?project=apt-entropy-471905-b9), you need to create a voucher, select the type of Web application, and finally get the required client ID and client key. And you need to re-direct the URI mandate to add the new OAuth Direct URL that you just gave.[Target object](https://console.cloud.google.com/auth/audience?project=apt-entropy-471905-b9)Add users add their own mailbox addresses. The pages that are finally configured are shown in figure 5.58.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-07.png" alt="" width="90%"/>
  <p>Figure 5.58 Gmail account loaded with success chart</p>
</div>

Now we can click.`Fetch Test Event`Get the mail, as shown in figure 5.59!

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-08.png" alt="" width="90%"/>
  <p>Figure 5.59 Access to real-time mailing charts</p>
</div>

(2) Configure AI Agent Nodes

It's the brain of the whole workflow. Pull one out of the node menu. `AI Agent` Node and configuration as follows:

- <strong>Chat Model</strong>: Connect to the large language model of your choice, e. g. `Google Gemini Chat Model`. This is Agent's "core of thinking."
- <strong>Memory</strong>: Connect one `Simple Memory` Node. This allows Agent to remember the history of previous conversations when dealing with multiple incoming and outgoing e-mails under the same email thread.
- <strong>Tools</strong>: We can connect multiple tools here. In our case, we connect two tools:
  1. `SerpAPI`This is the API that we used in Chapter IV, giving Agent the ability to search for open information online.
  2. `Simple Vector Store`: Give Agent the ability to access the private knowledge base that we created in the first part.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-09.png" alt="" width="90%"/>
  <p>Figure 5.60 AI Agent Node Settings</p>
</div>

This is the first step of Agent's "thinking." Add one. `Gemini` Node (or other LLM node) in the mode set to `Chat`. Our goal is to allow it to analyze the content of the mail and judge the user's intentions. Prompt's design is essential, and a clear command will enable LLM to perform its task more accurately. We will use the text of the mail and the theme.`{{ $json.snippet }}{{ $json.Subject }}`) Into Prompt as a variable, no API can reach[Google AI Studio](https://aistudio.google.com/prompts/new_chat)Click Get API Key to create a available one.

Of which, for the AI Agent node, the main thing we need to fill out is`User Message`and`System Message`Partly, as shown in figure 5.61.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-10.png" alt="" width="90%"/>
  <p>Figure 5.61 AI Agent Node Detailed Map</p>
</div>

Here's the Prompt used in our case:

```json
# Prompt (User Message)
# Context Information
- Current Time: {{ new Date().toLocaleString('en-AU', { timeZone: 'Australia/Sydney', hour12: false }) }} (Sydney Time, Australia)
- From: {{ $json.From }}
- Theme: {{ $json.Subject }}
- Email Body: {{ $json.snippet }}

# System Message
# Roles and objectives
You're a 24/7, professional and efficient man.AIMail Assistant. Your mission is to use public information to answer all the questions in the mail at first instance and, according to my schedule of work, add context alerts at the beginning of the reply.

# Context Information
- Current Time: {{ new Date().toLocaleString('en-AU', { timeZone: 'Australia/Sydney', hour12: false }) }} (Sydney Time, Australia)
- Message information is in the input data.

# Available Tools
- Simple Vector Store2: To check my exact working hours (e.g., Monday to Friday, morning)9It's till the afternoon.5Dot.
- SerpAPI: **[Main sources of information]** Priority is given to using this tool to search the Internet to answer specific questions in mail.

# Implementation steps
1.  **Analytical issues**: First of all, read the e-mail and refine the core issues of departure.

2.  **Parallel information-gathering**: The following two operations are also being carried out to collect information:
    a. Use `SerpAPI` Tools to search online for answers to departure questions.
    b. Use `Simple Vector Store2` Tools, get the exact hours I set.

3.  **Draft core response**: Based on `SerpAPI` The information collected will provide a clear and direct answer to the sender ' s question, which will be the subject of the mail response.

4.  **Add state prefix and consolidate**:
    a. Comparison“Current Time”And I got the hours from the tools.
    b. **If it's right now,“Non-working hours”**: Creates a status alarm prefix. This prefix**Must Contain**From `Simple Vector Store2` Acquires specific working hours.
        * **Prefix Example**: "Hello, thank you for your letter. You have contacted me during my non-working hours.[Insert here the time of the query]) I'll read the e-mail in person during the next business day. At the same time, this is a preliminary response based on public information:**<br><br>---<br><br>**"
    c. **If it's right now,“Working hours”**: Just use simple greetings.
        * **Prefix Example**: "Hello, regarding your questions, the answers are as follows:**<br><br>---<br><br>**"
    d. The prefix that will be generated and the core response that you have drafted (No.3The result of the step) is a combination of the final text of the mail.

5.  **Format Output**: You have to put the final e-mail content in a strict form. JSON Format output. Format as follows, without adding any additional explanation or text:
    {
      "shouldReply": true,
      "subject": "Re: [Original Mail Theme]",
      "body": "[This is a spelled and complete email response to the text.**All line breaks must use HTML.<br>Label**]"
    }

# Rules and limitations
- **Always try to answer first.**: Whenever your first priority is to use it. `SerpAPI` Provides valuable responses to users.
- **Status must be declared**: If a reply is received outside the working hours, it must be clearly stated at the beginning of the mail, accompanied by my exact working hours.
- **The source of information needs to be accurate.**: You have to work strict hours. `Simple Vector Store2` ; the main source of the answer to the question is `SerpAPI`,Don't make up information.
- **Output Format**: **In the final output.JSONI'm sorry.`body`All line breaks in fields must be used `<br>` Tags, not `\n`.**
```

(3) Tools to configure Agent

Yeah. `Simple Vector Store` Tools, we need key configurations to ensure that it correctly "reads" the knowledge we have previously deposited:

- <strong>Operation Mode</strong>: `Retrieve Documents (As Tool for AI Agent)` (Reading mode as a tool).
- <strong>Memory Key</strong>: Must be completed with Part I<strong>Exactly the same.</strong>Key, that's... `my_private_knowledge`.
- <strong>Embeddings</strong>: Must use Part I<strong>Exactly the same.</strong>It's... `Embeddings Google Gemini` Models.

Just... `Memory Key` and `Embeddings` The model is fully consistent so that Agent can access the knowledge base with the correct "key" and "language", as shown in figure 5.62.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-11.png" alt="" width="90%"/>
  <p>Figure 5.62 Simple Victor Store Tool Configuration</p>
</div>

Description parameters, i.e. AI Agent, define the description of the tool, and here the corresponding Prompt:

```json
It's...Simple Vector Store2A tool to search for my personal information, especially my working hours and mail response strategies. This tool must be used when you need to judge whether it is working or if you need to inform the other party when I will reply to the mail.
```

The only thing we need to note about memoory is that we use the threading name of each mailbox here as our only identifier, which ensures the uniqueness of storage, and the key is set to`{{ $('Gmail').item.json.threadId }}`



(4) Sending of final response

The last step is implementation. `AI Agent` Node output connected to one `Gmail` Node.<strong>Operation</strong> Set as `Send`. Use n8n expression to associate the recipient, the theme and the body with each other `AI Agent` The corresponding field in the output JSON data allows for automatic mail responses, as shown in figure 5.63.

- <strong>To</strong>: `{{ $('Gmail').item.json.From }}` (or from other triggers)
- <strong>Subject</strong>: `Re:  {{ $('Gmail').item.json.Subject }}`
- <strong>Message</strong>: `{{ $json.output }}`

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-12.png" alt="" width="90%"/>
  <p>Figure 5.63 Final Response Tool Graphics</p>
</div>

Also, while the transmission was successful, real return mail messages were received in the individual mailbox, as shown in figure 5.64.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-13.png" alt="" width="90%"/>
  <p>Figure 5.64 Individual Mailbox returns mail format</p>
</div>

So far, one based on `AI Agent` The integrated smart service for the node is completed, and you can send a test email to test its results. This structure is extremely extended. In the future, you can go directly to `AI Agent` Adds more tools (e. g. calendars, databases, CRMs, etc.) to the node to teach Agent how to use them in Prompt, which will give you a stronger power over time.

### 5.5.5 n8n Analysis of strengths and limitations

By building a smart mail assistant from zero to zero, we've had a visual sense of the working model of n8n. As a powerful low-code automated platform, n8n has done well in enabling the development of Agent applications, but it's not everything. As table 5.1 shows, we will objectively analyse its strengths and potential limitations.

<div align="center">
  <p>Table 5.2 n8n Summary of strengths and limitations of the platform</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/5-figures/n8n-14.png" alt="" width="90%"/>
</div>

First of all, the most obvious advantage of n8n is that it's...<strong>Development efficiency</strong>. It gives complex logic intuitive visual workstreams, whether mail reception, AI decision-making, or tool call and eventual response, the entire data stream and processing chain is visible. This low-code feature greatly reduces the technological threshold, allows developers to quickly build and validate the core logic of Agent, and greatly reduces the distance from thinking to being original.

Second, the platform.<strong>Powerful and highly integrated</strong>n8n has a rich in-house node bank that can easily connect to hundreds of common services like Gmail, Google Gemini. More importantly, it's advanced. `AI Agent` The node is highly integrated with models, memories, and tools management, allowing us to achieve complex autonomous decision-making with one node, which is much more elegant and powerful than the traditional multi-node manual router. At the same time, for scenarios that cannot be covered by the built-in function, it is a very powerful idea.`Code` The nodes also provide flexibility to prepare self-defined codes, ensuring maximum functionality.

And finally,<strong>Deployment of transportation</strong>Layer, n8n support<strong>Privatization deployment</strong>And the current relatively simple privatization of Agent, which is capable of deploying a complete version of the project, is crucial for businesses that focus on data security and privacy. We can deploy the entire service on our own servers to ensure that sensitive information like internal mail, client data, etc. does not leave their own environment, which provides a solid basis for compliance with Agent's application.

Of course, every tool has its own trade-off. While enjoying n8n offers convenience, we must also recognize its limitations.

Yes.<strong>Development efficiency</strong>Behind you, yes.<strong>Debugging relative cumbersomeness of error handling</strong>. When the workflow becomes complex, the developer may need to check its input output to locate the problem by node, which is sometimes less direct than setting breakpoints in the code.

In terms of functionality, the greatest limitations are in its<strong>Internal storage non-persistence</strong>We used it in the case. `Simple Memory` and `Simple Vector Store` It is all memory-based, which means that once the n8n service is restarted, all the history of dialogue and the knowledge base will be lost. This is fatal for the application of the production environment. Therefore, when actually deployed, it must be replaced by external, durable databases such as Redis, Pinecone, which will also increase the cost of configuration and maintenance.

In addition,<strong>Deployment of transportation</strong>Working with the team, n8n<strong>Version control and multi-person collaboration are not as mature as traditional codes.</strong>. Although it is possible to export jobs for management of JSON files, it is far worse to compare them to changes `git diff` The code is clear, and many people edit the same workflow at the same time, and it is prone to conflict.

And finally, it's about<strong>Performance</strong>n8n fully meets the majority of enterprise automation and low- and medium-frequency Agent missions. However, the nodal scheduling mechanism may result in some performance costs, which may be less than the services achieved in pure code.

## 5.6 Summary of this chapter

This chapter system presents the concepts, methods and practices for building agent applications based on low-code platforms, which marks the beginning of a process that will lead to the creation of a new system for the construction of agents."Handwritten Code"Align"Platform development"A major shift.

In the first section, we describe the context and value of the emergence of low-code platforms. Compared to the agents that are realized in Chapter IV in pure code, low-code platforms significantly lower the technological threshold, increase the development efficiency and provide better visualized debugging."Higher-level abstract"Allows developers to focus on business logic and prompting engineering rather than on bottom-level realization details.

We then went into four distinct representative platforms:

**Coze** It emerges from its zero-code friendly experience and rich plug-in ecology."AI daily briefings"In the case, we have experienced how to quickly integrate multi-source information through drag-and-truck configurations and publish it to multiple mainstream platforms. Coze is particularly suited to non-technical background users and to scenes requiring rapid validation of creative ideas, but its limitations in not supporting MCPs and not being able to export standardized profiles are also noteworthy.

**Dify** As an open-source enterprise-level platform, the capacity for full-scale development is demonstrated."Super agent personal assistant."The case covers modules such as day-to-day questions and answers, script optimization, multi-modular generation, data analysis, and MCP tool integration, which provide ample evidence of Dify's strong organization in a complex business landscape. Its rich plugin market (8000+), flexible deployment patterns and enterprise-level security features make it an ideal choice for professional developers and business teams. However, relative steep learning curves and performance challenges in a high-confluence scenario also need to be weighed.

**FastGPT** And with its extreme RAG knowledge base experience, it became a strong competitor of the vertical field quiz scene."Smart investment assistant."In the case, we have experienced a full development paradigm from building a knowledge base, accessing the MCP tool to visualized workflows. FastGPT has fine-tuned the details of file segments, index enhancement, photo recognition, and so on, giving it a unique advantage in the context of enterprise knowledge assistants, smart guest service, etc. Its template is relatively ecologically weak and has a limited cost-free version, which limits its performance in a more complex business landscape.

**n8n** And with its uniqueness,"Connection"Capability opens another path. Pass."Smart Mail Assistant"Case studies show how AI capabilities are seamlessly embedded in complex business automation processes. n8n ' s AI Agent nodes are highly integrated with models, memories and tools, matching their hundreds of pre-set nodes to achieve highly customized automation programs. Its characteristics in support of privatization deployments are particularly important for data security-focused enterprises.

Through the comparative practices of the four platforms, we can draw the following alternative recommendations:
- **Rapid prototype validation, non-technical users**: Prefer Coze
- **Enterprise-level applications, complex business logic, multi-modular generation**: Prefer Dify
- **Question-and-answer system based on private knowledge base, smart customer service**: Prefer FastGPT
- **In-depth business integration, generic automated processes**: Prefer n8n

It is worth emphasizing that the low-code platform is not intended to replace code development, but rather provides a complementary option. In practical terms, we can be flexible enough to switch to different stages of the project: quickly validate ideas with low-code platforms, achieve precision control with codes, and use platforms to process standardized processes, and use codes to handle special logic."Mixed development"And thinking is the best thing to do with the engineering of agents.

In the next chapter, we will further explore a more sophisticated framework of intelligence to help readers build more reliable and interesting applications.


## Exercises

1. This chapter presents four distinct low-code platforms:`Coze`, `Dify`, `FastGPT` and `n8n`. Please analyze:

   - What difference does the four platforms make in terms of core positioning and design concepts? They solve the pains of intelligence development?
   - Low-code platform and pure code development have advantages and disadvantages. In addition, some functions are performed on platform and some functions are performed on code"Mixed development"Models. Think about which scenarios are appropriate for each of the three development models. Please provide examples.

2. In Section 5.2 `Coze` In the case, we built one."AI daily briefings"agent. Please expand your thinking based on this case:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - How can this agent be modified so that it can automatically generate a briefing at 8 a.m. every day and be pushed to a designated flybook collection or micro-inform public?
   - The quality of the briefing notes is highly dependent on the design of the hints. Try to optimize the hints in section 5.2.2 to make the resulting briefing notes more professional, more structured or additional."Hotspot Analysis", "Trends projections", and so on.
   - `Coze` Current Not Supported `MCP` The agreement is considered an important limitation (in the process of writing the subject), and it is not possible to find a way to make it easier for people to write.`feature-mcp` I'm here. [`Coze Studio Q4 2025 Product Roadmap`](https://github.com/coze-dev/coze-studio/issues/2218) Yes, but not yet achieved. Please describe briefly what is `MCP` Agreement? Why does it matter? `Coze` Future support `MCP`, which new possibilities would this bring?

3. In Section 5.3. `Dify` In this case, we built a fully functional system."Super agent personal assistant.". For in-depth analysis:

   - It was used in the case."Problem Catalog"Use a smart path to distribute different types of requests to different sub-agents. What are the advantages of this multi-intellectual structure? What are the problems of having a single intelligence handle all tasks without using a sorter?
   - Data query modules require clear table structure information for large models. `DDL` The introduction of a statement will result in a long context. Please design a more intelligent solution to this problem.
   - `Dify` Supports local deployment and cloud deployment models. Please compare the differences between the two models in terms of data security, cost, performance, maintenance difficulty, etc., and describe the respective scenarios.

4. In Section 5.5. `n8n` In the case, we built one."Smart Mail Assistant". Please think about the following questions:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - Used in cases `Simple Vector Store` and `Simple Memory` The data will be lost when the service is restarted. `n8n` document, try to replace it with a permanent storage scheme (e. g. `Pinecone`, `Redis` and describe the configuration process.
   - The current mail assistant can only process text mail. If the user sends an email that contains attachments (e.g. `PDF` How do you expand this workflow so that intelligent people can understand the contents of the annexes and respond accordingly?
   - `n8n` The core advantage is..."Connection"Capability. Please design a more complex automation scenario: automatically triggers a series of operations when the client is on a list on the electrician platform (by sending confirmation mail, updating inventory database, notifying logistics system) `CRM` . Draw a node connection chart for the workflow and describe the key configuration.

5. This chapter shows the design of multiple platforms. Please analyse:

   - Compare section 5.2.2 (para.`Coze`Section 5.3.2 (Appendix)`Dify`) and Section 5.5.4 (`n8n`What are the differences in structure, style and focus in the design of the hints in the )? Are these differences relevant to the characteristics of the platform?
   - Yes. `Dify` It's..."Case Optimization Module", hint requires output"More than 500 words". Is the rigidity of the output requirement reasonable? In what circumstances should the output be limited and in what circumstances should the model be free to operate?

6. Tools and plugins are the core competencies of the low-code platform.

   - `Coze` I'm not sure if I'm going to be able to do that.`Dify` It's a market for 8,000+ plugs.`FastGPT` This post is part of our special coverage Global Voices 2011.`n8n` There are hundreds of preset nodes. If none of these three platforms have any particular tool you need (e.g.,"Connecting to the internal systems of the company `API`"How will you solve it?
   - In section 5.3.2, we used `MCP` Please study and describe:`MCP` Agreements and traditions `RESTful API` and `Tool Calling` What's the difference? Why? `MCP` It's a smart tool call."New standard"?
   - Let's say you're gonna... `Dify` A custom plugin is developed to enable you to access your company's internal knowledge base system. `Dify` Plugin development documents outlining development processes and key technical points.

7. Platform selection is one of the key decisions for the success of smart products. Assuming that you are the technical manager of a start-up company, the company plans to develop the following three AI applications, and select the most suitable platform for each application (see below).`Coze`, `Dify`, `FastGPT`, `n8n` or pure code development) with detailed justification:

   <strong>Apply A</strong>: For C-end users"AI Writing Assistant"The small program, which requires quick online validation of market requirements, has a limited budget and has only one front-end engineer and one product manager in the team.

   <strong>Apply B</strong>: for business clients"Smart contract audit system"The need to process sensitive legal documents, which require data not to leave the client ' s private environment, and the need to be in-depthly integrated with the client ' s existing OA and document management systems.

   <strong>Apply C</strong>: Internal"Research and development of efficiency enhancement tools"There is a need for automated code processing reviews, test report generation, Bug tracking, synchronization of project progress, and multiple R & D processes, with a strong team with technical capacity.

   For each application, please analyse the following dimensions, including but not limited to:

   > <strong>Hint</strong>: capacity of the Platform to meet demand, how fast to go online, development costs, operating costs, difficulties of subsequent iterative periods, space for future functional expansion

   - Technical feasibility
   - Development efficiency
   - Cost control
   - Maintainability
   - Extensionability
   - Data security and compliance

## References

[1] Coze - A new generation of AI applications development platforms. https://www.coze.cn/

[2] Dify - Open source LLM application development platform. https://dify.ai/

[3] FastGPT - Open Source Knowledge Bank Question and Answer Platform and Agent Build Tool. https://fastgpt.io/en/

[4] - Workstream automation tool. https://n8n.io/
