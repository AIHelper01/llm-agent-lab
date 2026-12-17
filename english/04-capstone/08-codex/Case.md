<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Case.md -->





# Practice tasks for Codex

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Case.md)

Pick a small change with a result you can check. Read the proposed changes and run the relevant test before accepting the work.

**Discuss**  Which test would catch a change outside the requested scope?

---

Official examples at https://learn.chatgpt.com/use-cases

![image-20260922133755788](E:%5Cllm-agent-lab%5C04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%5C08_Codex%5Cassets%5Cccc1.png)

Two keywords are mentioned in every usecase: Skills & Plugins and Starter Prompt

The following are examples:

![image-20260922135224858](E:%5Cllm-agent-lab%5C04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%5C08_Codex%5Cassets%5Cccc2.png)

# Skills & Plugins

## Plugins

Extension of ChatGPT and Codex to reusable skills and connections to external services.

![image-20260922135321445](E:%5Cllm-agent-lab%5C04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%5C08_Codex%5Cassets%5Cccc3.png)

# Plugin Structure

Understand how plugins combine skills, MCP servers and optional interfaces.

Plugin is the software packages that people discover, install, share and publish. ChatGPT and Codex. One plugin can contain:

- **These skills.**Provide duplicated instructions and resources for models Workstreams.
- **An MCP server**, can expose tools and connect to external systems.
- **Skills and MCP Servers**Server-supported features when the model requires workflow guidance.
- Life cycle**The hook is here.**The assigned node in Codex executes the command while running, including ChatGPTwork and Codex.

ChatGPT shares a common plugin directory with Codex. When you release an open plugin, you can find the same list on the support surface, regardless of the product. Individual capabilities may still be specific to the surface; for example, hook scripts must be available in the execution environment. Installing plugins on the web page does not deploy these scripts.[Tie the hooks.](https://developers.openai.com/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks)in which the set-up and trust requirement.

The MCP server returns structured data and model-readable text without a custom interface. When the task benefits from visual interaction, the server can also return an UI resource.

```
Plugin
├── Skills
└── MCP server (optional)
    ├── Tools and structured results
    └── UI resources (optional)
```



Start with the smallest shape that supports you using the scene. You can add an MCP server or UI to it without changing the plugin's use.

## Skills

Skills are a folder containing documents and support documents, references, templates or resources, if needed. Skills describe when to use workflows, steps to follow and what successful results should look like.`SKILL.md`

When the instructions and models are available, the tools are sufficient to accomplish the task. The plugins can package a skill or team-related skills and integrate them into an installed experience.

For example, a follow-up plugin to the Conference may contain the following independent skills to draft summaries, determine operational matters and prepare client mail.

When writing skills, follow them.[The instructions follow the instructions.](https://developers.openai.com/plugins/build/skills#review-instruction-following).

## MCP Server

When your plugin has to connect to a service, build an MCP server, expose a controlled set of tools, authenticate users, or run behaviors on infrastructure. The server defines:

- Models can be used as tools.
- The input and output modes of these tools.
- Certification and authorization requirements.
- Structured results and model-readable content.
- Optional user interface resource.

The MCP server allows you to control what you're exposed to. It also allows you to independently update server behavior and observe requests received for your infrastructure.

## Optional User Interface

MCP servers do not need to customize UIs. Use model responses or structure the results when they transmit the results.

When people need to check, compare, edit, confirm or navigate, add user interface structured information. For example, product comparison, editable calendars, or maps can benefit from components, whereas background status queries usually do not.

ChatGPT for open[MCP application interface standard](https://developers.openai.com/plugins/build/chatgpt-ui#start-with-mcp-apps). Standard version starting with shared version, with optional ChatGPT extensions only if required by UI. Maintain tools that are useful and do not have components, models can complete headless workflows and decide when to add UIs. Values.

## Select Plugin Shape

| Shape                  | Choose it.                                              |
| --------------------- | --------------------------------------------------- |
| Skills only              | The instructions and existing tools are sufficient to complete the entire workflow.              |
| MCP Servers Only         | MCP tools are needed for the plugin, but no additional workflow description is required.       |
| Skills and MCP Servers       | Skills should guide models through work processes using MCP tools.           |
| MCP server with user interface | Visual interaction has significantly improved some of the elements in the MCP-supported workflow. |

After selecting the form,[Skills development](https://developers.openai.com/plugins/build/skills)or[MCP Server](https://developers.openai.com/plugins/build/mcp-server). Only when using the scene[MCP](https://developers.openai.com/plugins/build/chatgpt-ui)The server adds UI. Need it, then[Pack Plugin](https://developers.openai.com/plugins/build/plugins).

# Skills

Understanding how skills can lead to duplication of work processes for MCP tools.

The skills are folders containing instructions and resources to teach ChatGPT and Codex how to complete a repertoireable workflow. In the MCP-supported plugin, skills complement the server's identifiable user goals by teaching them how to combine their tools.

Each skill has a document that includes:`SKILL.md`

- A name.
- The description tells the model when to consider that skill.
- Description of the completion process.
- Optional references, scripts, templates and other resources.

## How skills complement the MCP server

The MCP server provides real-time information and controlled operations. A skill provides a workflow around these tools: when, in what order, they are called, how to call, how to handle incomplete results, and what the final output should contain.

For example, a skill can be defined as:

- Retrieving account activities and translating them into client briefs.
- Review project data, identify risks and draft status updates.
- Integration of search and retrieval tools into sourced research processes.
- Application of organizational writing or comment criteria to MCP results.

Clear borders:[MCP Server](https://developers.openai.com/plugins/concepts/mcp-server)The skills can also work without MCP servers when the workflow is packed.

## Skills activation mode

The model first sees skill metadata, including names and descriptions. It loads complete commands when users request matching skills and users call it directly.

Writes a description of the workflow around the user's objective and the conditions to be triggered. Detailed steps and output requirements are recorded in the command.

## Skills in Plugins

Skills are the workflow layer of the plugin. They can:

- Tool-direction model for exposure via plugin MCP server.
- Packs organizational-specific processes with reusable templates, references.
- They work on their own when real-time data or controlled operations are not required.

Skills and MCP tools should have clear and complementary roles. A skill explains how to complete the work process; the MCP server provides real-time information to enforce controlled actions.

Continue.["Building skills](https://developers.openai.com/plugins/build/skills)To create, test and pack skills.

# MCP Server

Understand how the MCP server provides tools and access to external systems for plugins.

[Model context protocol](https://modelcontextprotocol.io/)(MCP) is an open code for connecting AI clients to external tools and data. A plugin can include a MCP server or integrate with other services when it is necessary to read real-time information and perform operations.

The MCP server is optional. One provides only commands and resources that can only be included[Skills](https://developers.openai.com/plugins/concepts/skills).

## Services provided by the MCP server

The MCP server is exposed to:

- **Tools:**The model can be called through structured input.
- **Resources:**The client can read the data or content.
- **Hint:**A reminder template that can be used again.
- **Note:**Guidance on server-wide usage.

Plugin uses tools. Each tool has a name, description, input mode, and optional output mode. These fields help the model to decide when to call the tool and how to use the results.

## The working principles of the tool call

When a user requests a tool-matched item:

1. Clients found tools exposed to the MCP server.
2. Model selection tool and parameters that match the mode of your input.
3. The server validates the request, executes the operation and returns the result.
4. The model uses the results to continue the dialogue.

The tool result should not require a custom UI to be used properly. Return a simple text or structure to provide a model sufficient to answer user questions. An MCP server can also support [MCP Application](https://developers.openai.com/plugins/build/chatgpt-ui#start-with-mcp-apps)The client returns the optional UI resource.

## Transport and authorization

Deployment of a production MCP server at a stable HTTPS endpoint using streamable media HTTP transmissions. If a tool accesss private data or performs operations for the user, the MTP defines the authorization process specification.

For more information about the protocol, please see[MCP Code](https://modelcontextprotocol.io/specification).[Python](https://github.com/modelcontextprotocol/python-sdk) and [TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) Develop packages to provide server realization and support tools.





# Focus on Agent Skills.

**Agent Skills** A Skill usually contains instructions and metadata describing its use and use, and can be accompanied by resources such as scripts, templates, etc. Claude will identify and load the corresponding Skills according to mission needs. Subsequently, the Codex, OpenClaw, and others Agent products support similar mechanisms so that the knowledge, operational steps and workflows of a given mission can be encapsulated and reused.

**References:**[Anthropic: Agent Skills for the Real World](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

## Why Skills

Skills is a reusable, document-based system resource that provides Claude with expertise in specific areas: workflow, context and best practices, transforming a generic intelligence into an expert. Unlike the tipword (dialogue level directive for one-time assignments), Skills loads on demand without having to provide the same guidance repeatedly in multiple dialogues.

**Main strengths**:

- **Claude.**: Customization of mission-specific capabilities
- **Reduce duplication**: Create once, use automatically
- **Portfolio capacity**: group Skills to build complex workflows

## Skills and Prompt

The biggest difference between Skills and the traditional Prompt is that it loads up on demand plus progressive disclosure (sicking a thick SOP into the context only when needed, with great savings token).

| Contrast           | Normal Prompt              | Skills Mechanism                          |
| :--------------- | :----------------------- | :----------------------------------- |
| Every time you re-state it. | Yes.                       | No (described only once)                     |
| Context Length Occupancy   | Every full load.             | Gradual load (read full content only when triggered) |
| Coherence           | Reliance on each prompt mass     | High (fixed SOP + template)                |
| Reuseability           | Manual Copy Paste             | Automatic Match / slash command / item sharing     |
| Maintenance Mode         | Change Prompt to re-issue | Modify SKILL.md file, global/item effective    |

For example, we usually write articles and repeat them every time before Skills:

```
Help me wrap this up. → Translation → Change to public style → Add Title → Output Markdown
```

There's Skills after:

All you need is one sentence:

```
Use"Technical article to Public"Skill
```

AI will automatically follow the steps you set.

Imagine AI as one.**A smart but inexperienced intern.**:

- **NormalPrompt** ♪ You have to teach him how to do it from the beginning ♪
- **Rule / Memory** ♪ You put one on him ♪"Corporate codes of conduct"In the workplace (attendance, but only attitude and format)
- **MCP / Tools** = You've got a bunch of software and API on his computer.
- **Skills** ♪ You just give him one set ♪**"Post training gift packs"**(PDF+Flowchart+SOP+Text Template + Usual Scripts) Tell him:"When the boss asks you to do something like this, do it the way it's in this folder."

## Skills and MCP

The biggest difference between Skills and the traditional Prompt is that it loads up on demand plus progressive disclosure (sicking a thick SOP into the context only when needed, with great savings token).

**The difference between Skills and MCP:** Skills for**Reuse knowledge**,MCP for**Capacity development**.

### Skills

Reuse knowledge

- Knowledge sharing: experiences, best practices, workflow
- Based on a simple Markdown file, anyone can create
- Gradual loading, Token is efficient
- No server or backend settings required
- For Web / Disktop / CLI

### MCP

Capacity development

- Functional Extension: Connecting API, Database, External Tools
- Requires coding capacity and server-end configuration
- Load all tool definitions on startup
- Increased capacity to integrate external systems
- Higher Token Consumption & Complexity

## The essence of Skills.

Skills is essentially teaching AI to do things in a fixed process, and once it's finished, it can be called again and again as a function.

We can look at Skills as one. **How do you know how to do things like that?** This case is sealed into a reusable, automatic triggerable capability module.

Skills exists as a Markdown file, does not perform functions, but rather achieves efficient and reusable experience by loading it on a needs-based, incremental basis.

![img](https://www.runoob.com/wp-content/uploads/2026/01/skills-agent-runoob.svg)

## Skill Structure

The core of Skills is:**One folder + one SKILL.md file**.

A Skyll is essentially a Markdown file (fixed to SKILL.md)

```
my-skill/
└── SKILL.md   (Only necessary)
```

![img](https://www.runoob.com/wp-content/uploads/2026/01/b3eb7f1a-4905-49a6-bda7-976b1415e213.png)

**Every Skill needs a pre-YAML. `SKILL.md` The SKILL.md file contains:**

- Metadata (at least name and description)
- Tell AI how to accomplish a particular task

```yaml
---
name: your-skill-name
description: Brief description of what this Skill does and when to use it
---

# Your Skill Name

## Instructions
[Clear, step-by-step guidance for Claude to follow]

## Examples
[Concrete examples of using this Skill]
```

**Required Fields**:`name` and `description`

**Field Requests**:

`name`:

- Maximum 64 characters
- Only lowercase letters, numbers and hyphens can be included
- Could not contain XML tabs
- Retention cannot be included:"anthropic", "claude"

`description`:

- It can't be empty.
- Up to 1024 characters
- Could not contain XML tabs

`description` Should contain Skill's functionality and when Claude should use it.

Minimum required examples:

```
---
name: skill-name
description: It's a sign. Skill The function of the project and its application
---
```

Example with optional fields:

```
---
name: pdf-processing
description: From PDF in which you can extract text and tables, fill out forms and merge documents
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

| Fields          | Required | Annotations                                                         |
| :------------ | :--- | :----------------------------------------------------------- |
| name          | Yes.   | Skill name, maximum 64 characters, only lowercase letters, numbers and `-`, and can't be `-` Start or end |
| description   | Yes.   | Function and Use scene description, maximum 1024 characters, not empty                 |
| license       | Yes   | License name or a license document accompanying Skill                    |
| compatibility | Yes   | Environment and dependency description (products, system packages, network privileges, etc.), maximum 500 characters    |
| metadata      | Yes   | Custom key pairs for expanding metadata (e.g. author, version number)               |
| allowed-tools | Yes   | List of tools allowed (space-separated, experimental)                   |

If you need some references, examples, scripts, more copying of the Skill directory structure can be used:

```
my-skill/
├── SKILL.md      # Required: command + metadata
├── scripts/      # Optional: Executable Code
├── references/   # Optional: Documentation information
└── assets/       # Optional: Templates, Resources
```



Each Skill is a folder, the name of which is the skills identifier (recommended kebab-case lowercase + hyphen).

### The simplest structure

```
~/.claude/skills/
  └── code-comment-expert/          # Skill Folder Name
      └── SKILL.md                  # The only required file (must be fully capitalised +.md lowercase)
```

SKILL.md full format:

```
---                                 #  YamL frontmatter Start (top)
name: code-comment-expert           # Required: Skills (also/slash command)
description: >-                     # It's the most important line. Claude's gonna use it to decide if it's loaded or not.
  Add a professional, clear, Chinese-British bilingual note to the code.
  Codes suitable for missing documents, poor readability, and need to share review.
  Common trigger scenario: comments, notes, documents,explain this, improve readability

trigger_keywords:                   # Strongly recommended (a substantial increase in automatic trigger rate)
  - Comment
  - Comment
  - Add Document
  - explain code
  - document
  - comment this
  - readability

version: 1.0                        # Optional
author: yourname                    # Optional
---                                 # ⁇ YAML End

# This starts with the actual command of Markdown - Claude when it's actually implemented

You are now."Professional code annotated expert".

## Core principles
- Add only where comments are missing or readability is clearly inadequate
- Precedence in English JSDoc / TSDoc Style
- Complex logic / Add an additional line to the explanation in Chinese in case of manifest intent
- Comment refined, not exceeding each line 80 Character
- Never change the original logic.

## Output format (in strict compliance)
1. First output of fully modified code blocks (use ```Language Package)
2. Again. diff Format presentation of those parts of the note that change only
3. Which notes, justifications were added to the final note?

Now start processing the user-provided code and don't talk.
```

### Progressive document structure (recommended when skills become complex)

When skills exceed 500-800 rows or require templates/scripts/references, the following organizational modalities are recommended:

```
~/.claude/skills/react-component-review/
  ├── SKILL.md                  # Core command + metadata (recommended to be contained in 400 rows)
  │
  ├── templates/                # Common templates (Claude read on demand)
  │   ├── functional.tsx.md
  │   └── class-component.md
  │
  ├── examples/                 # Excellent/reverse (seeing criteria for Claude)
  │   ├── good.md
  │   └── anti-pattern.md
  │
  ├── references/               # Norms, Rules, Disable Glossary
  │   ├── hooks-rules.md
  │   └── naming-convention.md
  │
  └── scripts/                  # Executable Script (code exception to open)
      ├── validate-props.py
      └── check-cycle-deps.sh
```

Example of how to quote in SKILL.md:

```
MarkdownReference when you need to give a standard function component templates/functional.tsx.md structure.

If it's violated, Hooks Rules, contrast. references/hooks-rules.md I don't think so. 3–5 Article description.

If you need to verify propTypes,Executable scripts/validate-props.py "{Snippets}".
```

Claude sees the path references, loads the corresponding file as needed, instead of all the one-time insertions into the context, saving token significantly.



## Skills works.

Skills uses Claude's virtual environment to provide an ability that cannot be achieved by a mere hint. Claude runs in a virtual machine with access to the file system, allowing Skills to exist in the form of a directory containing commands, enforceable codes and reference materials, organized in a manner similar to the entry guide you created for new team members.

This document-system-based architecture was achieved**Progressive disclosure**Claude loads information in stages as required, rather than pre-empting the context.

Skills uses a gradual load to manage the context efficiently:

- **Found:**On start-up, AI loads only the name and description of each skill and keeps only the minimum identifying information.
- **Activate:**Only when the task matches a skill description does AI read the full SKILL.md command into the context.
- **Implementation:**AI executes the instructions by loading reference files or running codes as required.

This design allows AI to keep pace while obtaining more information, as needed.

### Three types of Skill content, three load levels

Skills can contain three types of content, each loaded at different times:

### Level 1: Metadata (always loaded)

**Type of content: Directive**. Skill's YamL prefix provides information on the discovery:

```yaml
---
name: pdf-processing
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---
```

Claude loads this metadata at startup and includes it in the system hint. This lightweight method means you can install many Skills without causing context loss; Claude only knows the existence of each Skill and when to use it.

### Second stage: Directive (loading on trigger)

**Type of content: Directive**. The main body of SKILL.md contains procedural knowledge: workflow, best practices and guidance:

````markdown
# PDF Processing

## Quick start

Use pdfplumber to extract text from PDFs:

```python
import pdfplumber

with pdfplumber.open("document.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

For advanced form filling, see [FORMS.md](FORMS.md).
````

When your request matches the description of Skill, Claude reads SKILL.md from the file system through the rash. Only then will these contents enter the context window.

### Level III: Resources and codes (as required)

**Type of content: Directives, codes and resources**Skills can bind additional materials:

```text
pdf-skill/
├── SKILL.md (main instructions)
├── FORMS.md (form-filling guide)
├── REFERENCE.md (detailed API reference)
└── scripts/
    └── fill_form.py (utility script)
```

**Command**: additional markdown documents containing professional guidance and workflows (FORMS.md, REFERENCE.md)

**Code**:Claude is running an enforceable script (fil_form.py, Validate.py) through bash; scripts provide certainty without consuming context

**Resources**: reference material such as database mode, API document, template or example

Claude only visits these documents when they are quoted. The file system model means that each content type has different advantages: instructions are used for flexible guidance, codes are used for reliability, and resources are used for fact-finding.

| Level               | Load Time       | Token Cost                 | Contents                                             |
| ------------------ | -------------- | -------------------------- | ------------------------------------------------ |
| **Level 1: Metadata** | Always (on start-up) | Each Skill approximately 100 tokens | From the prefix of YAML `name` and `description`        |
| **Second level: Directive**   | When Triggering Skill  | No more than 5k token            | SKILL.md body containing instructions and guidance                   |
| **Level III+: Resources**  | As required           | There's no limit to it, actually.               | Blank files executed through bash, not loaded to context |

![Anthropic: Skyll progressive disclosure](https://www-cdn.anthropic.com/images/4zrzovbb/website/a3bca2763d7892982a59c28aa4df7993aaae55ae-2292x673.jpg)

Progressive disclosure ensures that only the relevant Skill content takes up the context window at any given time.



### Skills Structure

Skills operates in a code execution environment where Claude has filesystem access, bash commands and code execution capabilities. It is understood that Skills exists on a virtual machine in directory form and Claude uses the same bash commands as your computer navigation files.

![skill01](E:%5Cai-showcase%5C3.4%E5%A4%A7%E6%A8%A1%E5%9E%8B-Agent%5Cassets%5Cskill01.png)

**Claude how to access Skill content:**

When Skill is triggered, Claude uses a bash to read SKILL.md from the file system and bring its commands to the context window. If these instructions refer to other files (e. g. FORMS.md or database mode), Claude also uses an additional bash command to read them. When the commands refer to enforceable scripts, Claude runs them through bash and only receives outputs (script code itself never enters the context).

**What has been achieved by such a structure:**

**Access on demand**Claude can read only the documents required for each specific task. One Skyll can contain dozens of reference files, but if your task requires only a sales mode, Claude can load only that file. The rest is kept on the file system and consumes zero token.

**Efficient script execution**: When Claude runs `validate_form.py` , the script code will never be loaded into the context window. Only the script output (e. g."Validation pass". This makes scripts much more efficient than making Claude produce the equivalent code immediately.

**Blank content without practical limitations**: As the file does not consume the context before being visited, Skills can contain a full API document, large data sets, a large number of examples or any reference material you need. Unused bundles do not cause context loss.

This file-system-based model allows for progressive disclosure. Claude navigates your Skyll like you do with a specific part of the entry guide, precisely accessing the content required for each task.

### Example: Load PDF processing Skill

The following is how Claude loads and uses PDF to process Skill:

1. **Start the service**: System tip contains:`PDF Processing - Extract text and tables from PDF files, fill forms, merge documents`
2. **User Request**:"Extract text from this PDF and summarize"
3. **Claude Call**:`bash: read pdf-skill/SKILL.md` ~ Commands loaded to context
4. **Claude's judgment**: Form not required to be filled in, hence not read FORMS.md
5. **Claude Execute**: Use commands in SKILL.md to perform tasks

![skill02](E:%5Cai-showcase%5C3.4%E5%A4%A7%E6%A8%A1%E5%9E%8B-Agent%5Cassets%5Cskill02.png)

Figure displays:

1. Default status for preloading system hints and Skill metadata
2. Claude read SKILL.md by bash trigger Skill
3. Claude is able to read additional bundled documents as needed, e.g. FORMS.md
4. Claude, keep on with your mission.

This dynamic load ensures that only the relevant Skill content takes up the context window.

## How to create Skill: Take the example of Anthropic skill-creator

The Skill document structure and loading principles are described earlier. You can write directly when actually created. `SKILL.md`by Anthropic **skill-creator**Ask Agent to assist in the needs combing, preparation, testing, and iterative. It itself is also a Skill: Guide the creation of a new Skill by creating a Skill workflow.

**References:**[Skill-creator page](https://www.skills.sh/anthropics/skills/skill-creator) · [Anthropic Official Skills Warehouse](https://github.com/anthropics/skills)

### 1. Installation and presentation of requirements

Skill-creator page provides the following installation orders (needs Node.js/npx and Agent environment supporting Skills):

```
npx skills add https://github.com/anthropics/skills --skill skill-creator
```

Once installed, the target can be described directly, for example:

> Creates a "PPT Textbook Standard Check" Skill using skill-creator. Enter is a teaching PPT; check the title level, consistency of terms, chart readability and content integrity, and output page-by-page questions, basis and suggestions. Do not change the original document directly.

Different Agent may be installed and called differently; the order here is the type of installation given on the above page, which is based on the description of the product in which it is actually used.

### 2. Clear use of borders, and preparation of first drafts

Let's get this straight. **When to use, what inputs are needed, what steps are implemented and what results are produced**. Skill-creator will draft the Skill file accordingly. The minimum available structure is still a directory plus one `SKILL.md`:

```
training-material-reviewer-ppt/
└── SKILL.md
```

`SKILL.md` . The description should be accompanied by a description of the function and the trigger scene; for example, "Check the structure, terminology, readability and content integrity of the PPT; use when the user requests to review or evaluate the course. `references/`, `assets/` or `scripts/`, and indicate when to read or run in the body.

### 3. Use of real task tests

Preparation of several representative test requests covering both explicit calls and natural expressions, such as "use the Skill to review the training PPT" and "see me what the normative problems of the package are." Requests that should not be triggered should also be added, such as "translation of the PPT into English" to check whether Skill is misused.

Follow the Skill-creator process and allow Agent to use the draft Skill for the test assignment to see the actual output. Focus on whether to trigger at the appropriate request, implement the steps, locate the problem specific, and output format to be easily modified by the teacher. If the environment allows, you can also compare the results of the use with the non-use of Skill and record the pass rate, time-consuming and token; these indicators are used to aid judgement and are not a substitute for manual examination of content quality.

### Repeated improvements based on results

If Skill is not selected, change first `description`, write the application and non-applicability scene; if the deviation is triggered, modify the steps, examples and acceptance criteria in the text. Skill-creator provides the test results to view and describe the supporting processes such as optimization, which can be used to test the accuracy of the description with different triggers and non-trigger requests. The same test is then run again after the modification, adding more real cases.

**The complete path can be summarized as: Clear target preparation of Skill  ⁇  design test request  ⁇  View results  ⁇  modify and recheck.** A available Skill is not only "can be loaded" but is selected at the time of its use and the output is stabilized to meet expected results.
