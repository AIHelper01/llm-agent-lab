<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E7%90%86%E8%AE%BA.md -->

# How a coding agent works

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E7%90%86%E8%AE%BA.md)

A coding agent reads project context, proposes a change and uses tools to check the result. A test failure can guide the next edit.

**Discuss**  Which part of the test output helps explain the failure?

---



Codex was launched by OpenAI **AI Programming agent (AI Section)**, for real software development tasks.

It not only generates codes, but also autonomously understands code libraries, changes project files, running commands, debugging problems, performs testing, reviews codes and handles longer software engineering tasks.

The official description of Cordex is:

> **One agent for everywhere you code**

Codex can be understood as:

> **An AI Agent who can participate in and complete software engineering tasks.**

After 10 July 2026, Codex and ChatGPT were further integrated, and Codex capability continued to be a key development capability in ChatGPT.

![image-20260921164807711](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260921164807711.png)

![image-20260921164817804](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260921164817804.png)


---

# The difference between Codex and the traditional ChatGPT/ AI programming tool

The biggest difference between it and a regular chat robot is:**It's not just about answers, it's about real implementation.**.

For example:

- Read local items
- Modify Code
- Browse the Web
- Run terminal command
- Operation Browser
- Call Git
- Use Plugin
- Automation of assignments

It is no longer, in essence, a chat AI in the traditional sense of the word, but rather a desktop working operating system with AI at its core.

The official definition of OpenAI is:**A company center for delegates**.

It supports:

- MultiAgent Parallel Work
- Worktree Segregation Project
- Long assignments
- Automated workflows
- Skills Skills System
- Browser & Computer Control
- Clouds and local synergies

And that's why many people open it for the first time, Codex. There's one: it's not like chat tools, it's more like **IDE + AI + Automated Platform + Browser + Assistant System**♪ The feeling of a composite ♪

The following highlights the differences in working patterns.

| Relative dimensions | Codex                         | Traditional dialogue AI                        |
| :------- | :---------------------------- | :----------------------------------- |
| Working mode | Agent Loop, ongoing          | Questions and answers are the main theme.                           |
| File Operations | Readable, Created, Modifiable Project Files    | It's usually about content advice.                   |
| Command Execute | Shell commands can be executed in controlled settings | Normal chat scenes usually do not run the project directly, Shell |
| Project understanding | I can work on the whole warehouse.        | Mainly rely on the currently available context             |
| Mission execution | We can do multi-step missions around targets.      | Usually, a user-step-by-step interaction is required.               |
| Test Validation | You can modify and run the test directly        | Often, manual replication is required.                 |
| Tool Call | Actively call development tools          | Dialogue capacity, primarily                       |

The greatest difference can therefore be summarized as follows:

```text
Traditional ChatGPT:
You ask. → AI Answer

Codex:
You give the target. → AI Implementation
```



# Codex Four Years of Emergence: From Founder to Abandoned Sons to AI Program Agent

## **The 01 epoch begins: the miracle of being born from a code stack.**

- **10 08/08/ 2021**

  **OpenAI officially publishes Codex. Codex is a descendant of GPT-3 and is further trained in large-scale open source, linking for the first time strong natural language understanding to programming languages such as Python, JavaScript, TypeScript, Go.**

  Codex paper revealed that its Python data set was originally from around **54 million GitHub public software warehouses**, which is then filtered and redacted to form mass training data.

  **Official link:**
  [OpenAI Codex(2021)](https://openai.com/index/openai-codex/?utm_source=chatgpt.com)

- **29 June 2021**

  GitHub **GitHub Copilot Technical Preview**. Copilot developed by GitHub in collaboration with OpenAI, bottom by **OpenAI Codex** drive that automatically generates a code line, function or even complete method based on the current code and comment.

  **Official link:**
  [GitHub:Introducing GitHub Copilot](https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/?utm_source=chatgpt.com)

- **21 June 2022**

  **GitHub Copilot Official GA (Generally Avalable)**From a technology preview to a large commercial application, AI programming assistants actually enter the day-to-day IDE workflow of developers.

  **Official link:**
  [GitHub Copilot is generally available](https://github.blog/news-insights/product-news/github-copilot-is-generally-available-to-all-developers/?utm_source=chatgpt.com)

Before Codex emerged, programmers interacted with computers mainly in programming languages. Codex demonstrated a new way of interacting: developers could directly use natural language to describe intent and model to generate corresponding codes.

It's also entering IDE through the original GitHub Copilot, making AI from the experimental Code Generation Model (CMP) a more routine development. **AI Pair Programmer**.

This phase can be summarized as follows:

**Code Model → Coding Assistant**

Codex also became an important starting point for the generation of AI programming waves.

## **02 Brutal turnback: the dedicated code model exits**

However, Codex's first brilliant part did not last long.

At the end of 2022, when ChatGPT appeared, GPT-3.5, GPT-4 and other large generic models quickly demonstrated a strong capacity for code generation, code interpretation, debugging and reasoning.

This means:

**The code capability will no longer necessarily require an independent Codex dedicated model, but can be a foundational capability for a generic large model.**

- **March 2023**

  **OpenAI discards the first generation of Codex Models.**

  Including `code-davinci`, `code-cushman` Wait for the Cordex series model to drop out and OpenAI will begin to direct the developers to the GPT series model.

  OpenAI's current Cordex official history page also clearly states:

  **“OpenAI Codex models were deprecated in March 2023.”**

  **Official link:**
  [OpenAI Codex History Page](https://openai.com/index/openai-codex/?utm_source=chatgpt.com)

The exit of Codex does not mean that the AI programming route failed.

On the contrary, it represents a code capability that is beginning to be absorbed into a larger generic model with greater power:

**Codex → GPT-3.5 / GPT-4**

AI programming is also mainly completed:

**Code Completion / Code General**

Gradual expansion to:

**Code understanding, interpretation, Debug, re-engineering and complex logic.**

This phase can be summarized as follows:

**Code Model → General-purpose LLM Capability**

The first generation of Codex, while out of the historical arena, Coding has become an indispensable core of the generic big model.

## **03 Rekindle: 2025 Coding Agent**

After almost two years of silence, the name "Codex" re-emerged in 2025.

But at this point, the entire AI programming area has changed fundamentally.

The manufacturers are no longer satisfied with:

**"Help programmers to generate the next code."**

The new objectives will be:

**"Let AI understand the project, modify the file, execute the command, run the test and complete the entire software engineering task."**

AI programming starts with **Coding Assistant** Enter **Coding Agent** Times.

- **24 02/02 2025**

  **Anthropic launched Claude Code Research Preview.**

  Claude Code brings Claude into the terminal environment, so that models can understand the code library, edit files, run commands and assist in complex software engineering tasks.

  This represents the official entry of Anthropic into the CDAgent track.

  **Official link:**
  [Anthropic:Claude 3.7 Sonnet and Claude Code](https://www.anthropic.com/news?utm_source=chatgpt.com)

- **16 April 2025**

  **OpenAI presents Codex CLI.**

  Two years in silence. **Codex** The brand is officially back.

  But this time, Codex is no longer just a model of a natural language generation code, but can run in the developer's terminal. **Coding Agent**.

  It can work around the real code warehouse, read and edit files, run Shell commands, and perform tasks on an ongoing basis based on the results of the execution.

  **Official link:**
  [OpenAI Codex CLI GitHub](https://github.com/openai/codex?utm_source=chatgpt.com)

- **16 May 2025**

  **OpenAI publishes a new edition of Codex Cloud.**

  OpenAI's position on the new version of Codex has been completely changed from Code Model to:

  **Cloud-based Software Engineering Agent**

  Codex can load code warehouses in a separate cloud sandbox environment and execute:

  - Writing Functions
  - Fix Bug
  - Answer the code library question.
  - Modify File
  - Execute Command
  - Run Test
  - Process multiple software engineering tasks in parallel

  New version of Codex Cloud by **codex-1** Driver, while codex-1 is optimized for software engineering tasks **OpenAI o3** Version.

  **Official link:**
  [OpenAI:Introducing Codex](https://openai.com/index/introducing-codex/?utm_source=chatgpt.com)

- **20 May 2025**

  **Google announced Jules into Public Beta during Google I/O.**

  Jules, it's Google. **Organisation**.

  It connects GitHub Repivory, automatically reads codes in an independent cloud environment, develops plans, fixes Bugs, prepares tests and, upon completion of the mission, submits the results to the developers for review.

  The biggest difference with traditional Copilot is:

  **Jules does not just give code advice in real time, but takes the task and does a software project on its own.**

  **Official link:**
  [Google:Jules, asynchronous coding agent](https://blog.google/innovation-and-ai/models-and-research/google-labs/jules/?utm_source=chatgpt.com)

- **25 June 2025**

  **Google publishes Gemini CLI.**

  Gemini CLI is the Open Source Terminal AI Agent launched by Google, bringing Gemini's Agent capabilities directly into the command line environment.

  Like Claude Code, Codex CLI, it starts entering further from the IDE plugin:

  **Terminal + Tools + Agent Loop**

  New phase.

  **Official link:**
  [Google:Introducing Gemini CLI](https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/?utm_source=chatgpt.com)

At this stage, the core of competition is no longer just:

**"Who generates better codes?"**

And it began to be:

**"Who can do more software engineering on their own?"**

The technical paradigm of AI Coding has changed as well:

**Code Completion
↓
Coding Assistant
↓
Coding Agent**

## **04 Status and summary: looking back on the future**

In 2026, AI programming was no longer a simple "code completion tool" competition.

OpenAI, Anthropic, Google, etc. are promoting AI programming from **Assistant** Align **Agent** Evolution, and the focus of competition has gradually shifted to:

- Understand the full code library
- Autonomous planning of tasks
- Call Shell and develop tool
- Modify multiple files
- Autorun Test
- Continue iterative according to the results of the operation
- It's a long, autonomous execution.
- Multi-task parallel processing
- MultiAgent collaboration

The latest developments in the product are as follows:

| Vendor          | Main products/ platforms                       | Current updated model / technology route                       | Main features                                                     |
| ------------- | ------------------------------------- | --------------------------------------------- | ------------------------------------------------------------ |
| **OpenAI**    | **Codex**                             | **GPT-6 Astra / GPT-5.6 Sol + Codex Harness** | OpenAI's current help document displays,**GPT-6 Astra is already available for Codex**; while GPT-5.6 Sol remains an important model for Codex, OpenAI also requests that the remaining users of the GPT-5.5 migrate to `gpt-5.6-sol`Codex continues to move along the CLI, Desktop, Cloud, Agent Harness. [OpenAI Help Center](https://help.openai.com/en/articles/20001354-gpt-5-6?utm_source=chatgpt.com) |
| **Anthropic** | **Claude Code**                       | **Claude Fable 5.1 / Mythos 5.1**             | Published on 1 September 2026. Anthropic defines Fable 5.1 as currently oriented **And coding knowledge work** The most powerful generic model available; Mythos 5.1 is more capable, but available only through a controlled access program. Claude Code continues as terminal Coding Agent. [Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-1?frmapp=yes&utm_source=chatgpt.com) |
| **Google**    | **Antigravity 2.0 / Antigravity CLI** | **Gemini 3.8 Flash + Antigravity Harness**    | Google has relocated the Gemini CLI route to a personal developer. **Antigravity CLI**And share the same Agent Harness with Antigravity 2.0. Gemini 3.8 Flash was published on 2 September 2026, and Google calls it the strongest current research/coding Flash model. [Google Developer Blog](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/?utm_source=chatgpt.com) |

From 2021, when the Codex "Create Codes Based on Natural Languages" returned as Software Engineering Agent in 2025, the changes that Codex experienced were in fact a microcosm of changes in the technical paradigm across the AI programming field:

**Code Model
↓
Coding Assistant
↓
General-purpose Coding Capability
↓
Coding Agent**

Codex is not simply "re-publication after disappearance".

What really happened was:

> **Codex in 2021 is a model that helps people write codes; Codex, which returned in 2025, has begun to be a person who can perform software engineering tasks on its own.**

This is also AI programming from **"Associate Programmer"** Direction **"Initiative execution of software engineering tasks"** The key turn.



---

# Codex's working principles

The key features of Codex are:

> **Instead of producing only one answer, it continues to circulate throughout the implementation of the mandate.**

The typical of this is the following:

```text
Understand the mission.
   ↓
Analytical items
   ↓
Select Next Operation
   ↓
Read / Modify File
   ↓
Execute Command
   ↓
Observations
   ↓
Continue with the reasoning.
   ↓
Let's go again.
   ↓
Until the mission is completed.
```

For cloud missions, each task usually runs independently. **Cloud Sandbox Environment** Medium.

Typical process:

```text
Enter Task
   ↓
Create a Cloud Environment
   ↓
Load repository
   ↓
Analysis Code
   ↓
Modify Code
   ↓
Run Test
   ↓
Generate Results / PR
   ↓
Pending manual review
```

Two key advantages:

- **Parallel implementation**: multiple tasks can run simultaneously without blocking each other
- **Safe isolation.**: tasks performed in sandbox environments to reduce impact on local systems and other tasks

![Codex workflow](https://www.runoob.com/wp-content/uploads/2026/03/runoob-codex-intro-1.png)

All operations can be traced, for example:

- Shell Execute Log
- Test Output
- File Changes
- Git Diff
- Agent execution process

---

## Codex System Architecture

Codex's capabilities do not come from models alone.

A full-fledged Coding Agent usually consists of:

```text
             Model
               │
               ▼
         Agent Harness
               │
    ┌──────────┼──────────┐
    │          │          │
 Context     Tools      State
    │          │          │
 Files       Shell      Memory
    │          │
 Git / Test / Build
               │
               ▼
            Runtime
```

![Codex System Architecture](https://www.runoob.com/wp-content/uploads/2026/03/codex-architecture.svg)

It can be simply understood that:

> **Codex = Model + Context + Tools + Runtime + Agent Loop**

---

# Codex Usage

Codex provides multiple uses to cover desktops, IDEs, terminals and clouds.

| Use scene               | Description                                                         |
| ---------------------- | ------------------------------------------------------------ |
| **Codex in ChatGPT** | **Visualized workspace for full development tasks.** The demand can be described directly, and Codex can read the items, change the code, run the tests and review the results. |
| **Codex IDE Extension**     | **Integrates the daily IDE development process.** Codex can complete code generation, modification, interpretation, recombining and debugging in the context of the current code and the project. |
| **Codex CLI**          | **Working streams for terminals and developers.** Directly operating the local code library in natural languages, suitable for coding, command execution, automation and script integration. |

![image-20260921164336822](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260921164336822.png)

---

# Codex App

Codex App can be understood as a development-oriented mission. **AI Agent Workstation**.

It not only allows for dialogue, but also for practical implementation around projects, such as:

- Read local files
- Modify Item
- Browse the Web
- Run Command
- Call external tools
- Automatically perform tasks
- Collaboration with browsers and other development tools

Definition of a sentence:

> **Codex App is an AI Agent working platform for software engineering tasks.**

Codex App uses a typical three-column layout:

- Left: _Other Organiser
- Intermediate: dialogue and mandate implementation areas
- Right: supporting areas such as files, changes, tools, etc.

![Codex App Three-column Layout](https://www.runoob.com/wp-content/uploads/2026/03/19ccbb58-9b7b-40bf-b691-3b9400e4b8ff.png)



---

# Real feedback from developers

![image-20260921164625513](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260921164625513.png)



# Codex official case: from code development to full workflow

OpenAI Official **Use Cases** It's a lot of pages. **ChatGPT and Codex's Real Workflow Cases**This covers software engineering, application development, testing and security, data analysis, knowledge work, cross-tool collaboration and automation.

The official network supports the following: **Category, Team, Task Type** The same dimensions filter cases to help users quickly understand how Codex can participate in real software development and business workflows.

**Official address: Learn.chatgpt.com/use-cases**

For the purpose of understanding the capacity boundaries of Codex, representative cases can be summarized as **6 Major categories:**

| Category                     | Use Case Name                               |
| ------------------------ | ------------------------------------------- |
| **1 Code Understanding and Development**     | **Understand large codebases**              |
|                          | **Refactor your codebase**                  |
|                          | **Run code migrations**                     |
|                          | **Upgrade your API integration**            |
|                          | **Create a CLI Codex can use**              |
|                          | **Keep documentation up-to-date**           |
| **2. Applications and product construction**     | **Get from idea to proof of concept**       |
|                          | **Build responsive front-end designs**      |
|                          | **Turn Figma designs into code**            |
|                          | **Deploy an app or website**                |
|                          | **Create browser-based games**              |
|                          | **Build for iOS**                           |
|                          | **Build for macOS**                         |
|                          | **Build React Native apps with Expo**       |
|                          | **Build and deploy internal apps**          |
| **3. Testing, safety and quality**   | **Run your first security scan**            |
|                          | **Run a deep security scan**                |
|                          | **Fix a finding from your security scan**   |
|                          | **Scan code changes for security**          |
|                          | **Remediate a vulnerability backlog**       |
|                          | **Audit dependency incidents**              |
|                          | **QA your app with Computer Use**           |
|                          | **Add evals to your AI application**        |
| **4. Data analysis and knowledge work** | **Clean and prepare messy data**            |
|                          | **Analyze datasets and ship reports**       |
|                          | **Forecast cash flow**                      |
|                          | **Model a DCF valuation**                   |
|                          | **Review budget vs. actuals**               |
|                          | **Learn a new concept**                     |
|                          | **Synthesize research evidence**            |
|                          | **Consolidate spreadsheets**                |
| **5 Collaborative and cross-tool workflow** | **Review GitHub pull requests**             |
|                          | **Kick off coding tasks from Slack**        |
|                          | **Turn meetings into follow-ups**           |
|                          | **Prepare meeting briefs**                  |
|                          | **Draft PRDs from internal context**        |
|                          | **Prioritize Slack action items**           |
|                          | **Complete tasks from messages**            |
| **6. Automation and long-term** | **Follow a goal**                           |
|                          | **Automate bug triage**                     |
|                          | **Build a dashboard that stays up to date** |
|                          | **Set up a project teammate**               |
|                          | **Run verified operations**                 |
|                          | **Audit a workflow**                        |



# Related resources

- Official Cordex:\
  https://openai.com/zh-Hans-CN/codex/

- Codex Document:\
  https://developers.openai.com/codex

- GitHub Open Source Warehouse:\
  https://github.com/openai/codex
