<!-- derived-from: 02_%E5%8D%8F%E8%AE%AE%E7%AF%87/03_AgentSkills%E8%A1%A5%E5%85%85.md -->

# Build and test a skill

[English course](../README.md) · [Chinese lesson](../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/03_AgentSkills%E8%A1%A5%E5%85%85.md)

A skill description helps the agent decide when to use it. The instructions explain the steps. Scripts can handle tasks that need the same result every time.

**Discuss**  Try a request that should use the skill and one that should skip it.

---

Agent Skills is a modular capability to expand Claude. Each Skill contains commands, metadata and optional resources (scripts, templates), which Claude automatically uses when relevant.

## Why Skills

Skills is a reusable, document-based system resource that provides Claude with expertise in specific areas: workflow, context and best practices, transforming a generic intelligence into an expert. Unlike the tipword (dialogue level directive for one-time assignments), Skills loads on demand without having to provide the same guidance repeatedly in multiple dialogues.

**Main strengths**:

- **Claude.**: Customization of mission-specific capabilities
- **Reduce duplication**: One creation, auto-use
- **Portfolio capacity**: Build complex workflows combining multiple Skills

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

## Use Skills

Anthropic provides prebuilded Agent Skills for common document tasks (PowerPoint, Excel, Word, PDF), and you can create your own custom Skills. Both work in the same way. Claude uses them automatically when relevant to your request.

**Prebuild** For all users on claude.ai and users using Claude API. See below[Available Skills](#available-skills) Partly gets the full list.

**Custom Skills** Allows you to pack the field of expertise and organizational knowledge. They can be used in Claude 's products: created in Claude Code, uploaded through API, or added to the Claude.ai settings.

## Agent Skills Resources

Getting Skills by:

| Resource justification                                        | Link                                                         |
| :---------------------------------------------- | :----------------------------------------------------------- |
| Skill Convergence Entry                                  | https://skills.sh/                                           |
| Skills Market (Chinese Interface)                         | https://skillsmp.com/zh                                      |
| Skills Market.                            | https://skillhub.tencent.com/                                |
| Agent Skills Official Standard Site                       | [https://agentskills.io](https://agentskills.io/)            |
| Anthropic Official Engineering article (Agent Skills) | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills |
| VS Code Copilot Agent Skills Documents               | https://code.visualstudio.com/docs/copilot/customization/agent-skills |
| Anthropic Official Skills GitHub Warehouse               | https://github.com/anthropics/skills                         |
| Claude Skills Selection List (Awesome Series)             | https://github.com/ComposioHQ/awesome-claude-skills          |
| Software development automated workflows Skills                | https://github.com/obra/superpowers                          |
| Automatically generate Skill (official example)             | https://github.com/anthropics/skills/tree/main/skills/skill-creator |

Skills:

| Skill                            | Core role                   | Install command                                                     |
| :------------------------------- | :------------------------- | :----------------------------------------------------------- |
| find-skills (vercel-labs)        | Skills Search and Reference Centre         | `npx skills add vercel-labs/skills`                          |
| vercel-react-best-practices      | React / Next Performance Optimization Standard  | `npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices` |
| frontend-design (anthropics)     | High-quality UI design capabilities         | `npx skills add anthropics/skills --skill frontend-design`   |
| web-design-guidelines            | Web accessibility and UX norms     | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| remotion-best-practices          | React Best Practices for Video Production     | `npx skills add remotion-dev/skills --skill remotion-best-practices` |
| brainstorming (superpowers)      | Capacity for structured thinking and planning       | `npx skills add obra/superpowers --skill brainstorming`      |
| agent-browser                    | Browser Automated Control           | `npx skills add vercel-labs/agent-browser`                   |
| browser-use                      | High Performance Browser Interactive           | `npx skills add browser-use/browser-use`                     |
| supabase-postgres-best-practices | Supabese / PostgreSQL Optimization | `npx skills add supabase/agent-skills --skill supabase-postgres-best-practices` |
| azure-cost-optimization          | Azure Cloud Cost Optimization           | `npx skills add microsoft/github-copilot-for-azure --skill azure-cost-optimization` |
| cloudflare/skills                | Workers and Edge Calculator Practice     | `npx skills add cloudflare/skills`                           |
| redis/agent-skills               | Redis advanced mode and counter mode     | `npx skills add redis/agent-skills`                          |
| vercel-composition-patterns      | React group mode norms         | `npx skills add vercel-labs/agent-skills --skill vercel-composition-patterns` |
| vercel-react-native-skills       | React Nature Official Best Practices  | `npx skills add vercel-labs/agent-skills --skill vercel-react-native-skills` |
| sleek-design-mobile-apps         | Modern Move App Design Guide      | `npx skills add sleekdotdesign/agent-skills --skill sleek-design-mobile-apps` |
| ui-skills                        | Designer level UI and interactive practice     | `npx skills add ibelick/ui-skills`                           |
| pdf (anthropics)                 | PDF generation and resolution capability         | `npx skills add anthropics/skills --skill pdf`               |
| seo-audit                        | SEO Audit and Optimization             | `npx skills add coreyhaines31/marketingskills --skill seo-audit` |
| skill-creator                    | Custom Skill Build Capacity      | `npx skills add anthropics/skills --skill skill-creator`     |
| code-review-expert               | Professional-level code review capability         | `npx skills add sanyuan0704/code-review-expert`              |





# Best practices in skill creation

Learn how to develop effective skills to enable Claude to discover and use successfully.

---

This guide provides practical creative decision-making to help you develop skills that Claude can effectively identify and use.

## Core principles

### Simplicity is the key.

[Context Window](/docs/zh-CN/build-with-claude/context-windows)It is a public resource. Your skills share context windows with all other elements that Claude needs to understand, including:

- System Hints
- History of dialogue
- Metadata for other skills
- Your actual request

Each token of skills has no direct cost. At the startup, only all skills metadata (names and descriptions) are preloaded. Claude only reads SKILL.md and other documents as needed when the skills become relevant. But keeping it simple in SKILL.md is still important: once Claude loads it, each token competes with the history of dialogue and other contexts.

**Default Assumptions**Claude is already very smart.

Add only the context that Claude does not have. Challenge every message:

- "Claude, do you really need that explanation?"
- "I can assume that Claude knows about this?"
- "Is this paragraph worth its token cost?"

**Good example: simplicity**(approximately 50 tokens):

````markdown
## Extract PDF text

Use pdfplumber Conducting text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

**Bad example: too long**(approximately 150 tokens):

```markdown
## Extract PDF text

PDF(Portable Document Format) file is a common file format that includes
Text, image and other contents. PDF , you need
Use a library. There are many libraries available. PDF Deal with it, but we...
Recommended pdfplumber,It is easy to use and can address most situations.
First, you need to use pip Install it. Then you can use the code below....
```

The simple version assumes Claude knows what a PDF is and how the library works.

### Set the appropriate level of freedom

Matching the level of specificity with the vulnerability and variability of the mandate.

**High Freedom**(Note based on text):

Use scene:

- A lot of methods work.
- Decision-making depends on context
- Inspired approach guidance approach

Example:

```markdown
## Code review process

1. Analysis of code structure and organization
2. Checking potential errors or borders
3. Suggested improvements to readability and maintenance
4. Validation of compliance with project agreement
```

**Moderate freedom**(perjury code or script with parameters):

Use scene:

- Preferred mode exists
- Some changes are acceptable.
- Configure Impact Behaviour

Example:

````markdown
## Generate reports

Use this template to customise as needed:

```python
def generate_report(data, format="markdown", include_charts=True):
    # Processing data
    # Generate the output in the specified format
    # Optionally contains visualization
```
````

**Low Freedom**(Specific script, few or no parameters):

Use scene:

- Operation is fragile and prone to error
- Coherence is essential.
- You have to follow a specific sequence.

Example:

````markdown
## Database migration

Run exactly the same script:

```bash
python scripts/migrate.py --verify --backup
```

Do not modify the command or add another sign.
````

**Similarity**: Consider Claude as the robot that explores the path:

- **There's a narrow bridge on both sides of the cliff.**: There is only one safe way forward. Provide specific columns and precise instructions (low freedom). Example: Databases must be moved in precise order.
- **There's no dangerous open fields.**: Many paths can succeed. Give a general direction and believe Claude will find the best route (high freedom). Example: Context determines the code review of the best method.

### Test with all the models you plan to use

Skills are additional functions to the model, and therefore the validity depends on the bottom model.

**Model test considerations**:

- **Claude Haiku**(Quick, economical): Do skills provide sufficient guidance?
- **Claude Sonnet**(Equal): Is the skills clear and efficient?
- **Claude Opus**(strong reasoning): Do skills avoid overinterpretation?

If you plan to use your skills in multiple models, please describe how all models work well.

## Skills structure

<Note>
**YAML prefix**: SKILL.md prefix requires two fields:

`name`:

- Maximum 64 characters
- Only lowercase letters, numbers and hyphens can be included
- Could not contain XML tabs
- Can not get folder: %s: %s"anthropic", "claude"

`description`:

- It has to be empty.
- Up to 1024 characters
- Could not contain XML tabs
- Functions and timing of use of skills should be described

</Note>

### Naming Protocol

Use a consistent naming model to make skills easier to quote and discuss.**Form of verbs**(verb +-ing) because it clearly describes the activities or capabilities offered by skills.

Remember,`name` Fields must use only lowercase letters, numbers and hyphens.

**Good naming example (verb form)**:

- `processing-pdfs`
- `analyzing-spreadsheets`
- `managing-databases`
- `testing-code`
- `writing-documentation`

**Acceptable alternatives**:

- Noun phrase:`pdf-processing`, `spreadsheet-analysis`
- Action-oriented:`process-pdfs`, `analyze-spreadsheets`

**Avoid**:

- Fuzzy name:`helper`, `utils`, `tools`
- Too universal:`documents`, `data`, `files`
- Retain:`anthropic-helper`, `claude-tools`
- Inconsistencies in skill sets

Consistent naming makes it easier to:

- Quoting skills in documents and conversations
- I've got a clear understanding of skills.
- Organization and search for multiple skills
- Maintenance of a professional, unified skills base

### Preparation of a valid description

`description` Field-enabled skills discovery should include the functionality and timing of use of skills.

<Warning>
**It's always written in a third name.**. The description is injected into the system alert, and inconsistent perspectives may lead to problems.

- **Okay.**:"Process Excel files and generate reports"
- **Avoid**:"I can help you with Excel files."
- **Avoid**:"You can use this to process Excel files"
  </Warning>

**Specific and include key terms**. Includes the functionality of the skill and the specific trigger/texture in which it is used.

Each skill has a description field. Description is essential for skills selection: Claude uses it to select the right skill from the 100+ available skills. Your description must provide sufficient detail so that Claude knows when to choose the skill, while the rest of SKILL.md provides details of realization.

Valid examples:

**PDF Processing skills**:

```yaml
description: From PDF to extract text and tables, fill out forms, merge documents. PDF File or user reference PDF, Use the form or document for extraction.
```

**Excel Analytical Skills**:

```yaml
description: Analysis Excel Spreadsheets, create data perceiving tables, generate charts. Excel Documentation, spreadsheets, table data or .xlsx Use the file.
```

**Git Submission Assistant Skills**:

```yaml
description: Through analysis git Discrepancies generate descriptive submissions. Use them when the user requests help in the preparation of the submission or review the pending changes.
```

Avoid vague descriptions such as:

```yaml
description: Help process documents
```

```yaml
description: Processing data
```

```yaml
description: Do a variety of operations on files
```

### Progressive disclosure model

SKILL.md, as a summary, points to Claude's detailed view as needed, just like the directory in the entry guide.

**Practical guidance**:

- Keep SKILL.md text below 500 rows for optimal performance
- Split content into separate files when approaching this limit
- Use the following model to organize instructions, codes and resources effectively

#### Visual overview: from simplicity to complexity

Basic skills include only one SKILL.md file containing metadata and descriptions:

![agent-skills-simple-file](E:%5Cai-showcase%5C3.4%E5%A4%A7%E6%A8%A1%E5%9E%8B-Agent%5Cassets%5Cagent-skills-simple-file.png)

As your skills grow, you can bind Claude only other contents loaded as needed:

![agent-skills-bundling-content](E:%5Cai-showcase%5C3.4%E5%A4%A7%E6%A8%A1%E5%9E%8B-Agent%5Cassets%5Cagent-skills-bundling-content2.png)

The complete skill catalogue structure may be as follows:

```
pdf/
├── SKILL.md              # Main description (load at trigger)
├── FORMS.md              # Filling guidelines for forms (load as required)
├── reference.md          # API Reference (loading as required)
├── examples.md           # Use example (load as required)
└── scripts/
    ├── analyze_form.py   # Practical scripts (execution, unloaded)
    ├── fill_form.py      # Form Filling Script
    └── validate.py       # Authentication script
```

#### Model 1: Advanced Guidance and Reference

````markdown
---
name: pdf-processing
description: From PDF to extract text and tables, fill out forms, merge documents. PDF File or user reference PDF, Use the form or document for extraction.
---

# PDF Processing

## Quick start

Use pdfplumber Extracting text:
```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

## Advanced functionality

**Form Filling**:Reference [FORMS.md](FORMS.md) Get a complete guide
**API References**:Reference [REFERENCE.md](REFERENCE.md) Get All Methods
**Example:**:Reference [EXAMPLES.md](EXAMPLES.md) Get Common Modes
````

Claude only loads FORMS.md, REFERENCE.md or EXAMLES.md as needed.

#### Model 2: Organization in a particular field

For skills with multiple fields, organize by field to avoid loading unrelated contexts. When users ask about sales indicators, Claude only needs to read sales-related structures, not financial or marketing data. This keeps the tokens low and context-based.

```
bigquery-skill/
├── SKILL.md (Overview and navigation)
└── reference/
    ├── finance.md (Income, costed indicators)
    ├── sales.md (Opportunities, pipelines)
    ├── product.md (API Use, function)
    └── marketing.md (Activities, attributions)
```

````markdown SKILL.md
# BigQuery Data Analysis

## Available data sets

**Finance**:Income,ARR, Fees → Reference [reference/finance.md](reference/finance.md)
**Sales**:Opportunities, pipelines, accounts → Reference [reference/sales.md](reference/sales.md)
**Products**:API Use, function, use → Reference [reference/product.md](reference/product.md)
**Marketing**:Activity, attribution, e-mail → Reference [reference/marketing.md](reference/marketing.md)

## Quick search

Use grep Find specific indicators:

```bash
grep -i "revenue" reference/finance.md
grep -i "pipeline" reference/sales.md
grep -i "api usage" reference/product.md
```
````

#### Mode 3: Details of Conditions

Displays basic content, links to advanced content:

```markdown
# DOCX processing

## Create Document

Use docx-js Creates a new document. See [DOCX-JS.md](DOCX-JS.md).

## Edit Document

For simple editing, change directly XML.

**For tracking changes**:Reference [REDLINING.md](REDLINING.md)
**Yeah. OOXML Details**:Reference [OOXML.md](OOXML.md)
```

Claude only reads REDLINING.md or OOXML.md when the user needs these functions.

### Avoid deep-seated references

Claude may partially read files when referring to files from other references. Claude may use embedded references `head -100` waits for the command to preview the content, rather than read the entire document, resulting in incomplete information.

**Keep Quote Distance SKILL.md Level 1**. All reference files should be linked directly from SKILL.md to ensure that Claude reads the full file as necessary.

**Bad example: too deep**:

```markdown
# SKILL.md
Reference [advanced.md](advanced.md)...

# advanced.md
Reference [details.md](details.md)...

# details.md
This is the actual information....
```

**Good example: one deep**:

```markdown
# SKILL.md

**Basic use**:[SKILL.md Note in]
**Advanced Functions**:Reference [advanced.md](advanced.md)
**API References**:Reference [reference.md](reference.md)
**Example:**:Reference [examples.md](examples.md)
```

### Use of a more structured reference document for the directory

This ensures that Claude can see the full range of available information even when it is partially read.

**Example:**:

```markdown
# API Reference

## Content
- Authentication and Settings
- Core methods (creation, reading, updating, deletion)
- Advanced functionality (volume operation,webhooks)
- Error Handling Mode
- Example code

## Authentication and Settings
...

## Core approach
...
```

Claude can read the full file or jump to a specific part as needed.

See below for more details on how this document-based architecture allows for progressive disclosure"Advanced"in part[Runtime Environment](#runtime-environment)Partly.

## Workflow and feedback loops

### Workstreams for complex missions

Splits complex operations into clear sequence steps. For particularly complex workflows, a list is provided that Claude can copy them in response and check them while they are being performed.

**Example 1: Research integrated workflow**(Application for skills without codes):

````markdown
## Research on integrated workflows

Copy this list and track your progress:

```
Progress in research:
- [ ] Steps 1:Read all source documents
- [ ] Steps 2:Identification of key themes
- [ ] Steps 3:Cross-reference statement
- [ ] Steps 4:Create structured summary
- [ ] Steps 5:Authentication Reference
```

**Steps 1:Read all source documents**

View `sources/` Each document in the directory. Write down the main arguments and support the evidence.

**Steps 2:Identification of key themes**

Search for cross-source models. Which themes are repeated? Where are the sources consistent or inconsistent?

**Steps 3:Cross-reference statement**

For each major statement, verify that it appears in the source material. Note which source supports each point.

**Steps 4:Create structured summary**

Discovery by theme. These include:
- Main statements
- Supporting evidence from sources
- Contradictory views (if any)

**Steps 5:Authentication Reference**

Checks whether each statement refers to the correct source document. If the reference is incomplete, return step 3.
````

This example shows how the workflow is applied to analytical tasks that do not require code. The list model applies to any complex multi-step process.

**Example 2: PDF Form Filling Workstream**(Applies to coded skills):

````markdown
## PDF forms fill the workflow

Copy this list and check on completion of the project:

```
Progress of tasks:
- [ ] Steps 1:Analyse Form (Running) analyze_form.py)
- [ ] Steps 2:Create field map (editing) fields.json)
- [ ] Steps 3:Validate map (run) validate_fields.py)
- [ ] Steps 4:Fill Form (Running) fill_form.py)
- [ ] Steps 5:Verify Output (Run) verify_output.py)
```

**Steps 1:Analysis Form**

Run:`python scripts/analyze_form.py input.pdf`

This extracts the table field and its location, saves it to `fields.json`.

**Steps 2:Create field map**

Edit `fields.json` Adds value to each field.

**Steps 3:Verify Map**

Run:`python scripts/validate_fields.py fields.json`

Fix any validation errors before continuing.

**Steps 4:Fill Form**

Run:`python scripts/fill_form.py input.pdf fields.json output.pdf`

**Steps 5:Verify Output**

Run:`python scripts/verify_output.py output.pdf`

If authentication fails, return step 2.
````

Clear steps to prevent Claude from skipping key authentications. The list helps Claude and you track progress of multiple steps.

### Fulfill feedback loops

**Common Mode**: Run the certifier  ⁇  fixes the error  ⁇  repeats

This model greatly improves the quality of the output.

**Example 1: Style Guide Compliance**(Application for skills without codes):

```markdown
## Content review process

1. According to STYLE_GUIDE.md . . . . . . . . . . .
2. Review, on the basis of inventories:
   - Check for consistency in terminology
   - The validation example follows the standard format
   - Confirm that all necessary elements exist.
3. If a problem is found:
   - Document each problem with a specific reference
   - Modify content
   - Re-examination of the List
4. Continue only when all requirements are met
5. Finish and Save Document
```

This shows the validation cycle mode using reference documents instead of scripts."Authenticator"It's STYLE_GUIDE.md, Claude performs the check by reading and comparing.

**Example 2: Document editing process**(Applies to coded skills):

```markdown
## Document editing process

1. Yeah. `word/document.xml` Edit
2. **Authenticate Now**:`python ooxml/scripts/validate.py unpacked_dir/`
3. If authentication fails:
   - Check the wrong message carefully
   - Rehabilitation XML Problems in the process
   - Run validation again
4. **Continue only when authentication passes**
5. Rebuilding:`python ooxml/scripts/pack.py unpacked_dir/ output.docx`
6. Test Output Document
```

The authentication cycle allows for early capture of errors.

## Content guide

### Avoid Time Sensitive Information

Do not contain outdated information:

**Bad example: time sensitivity**(will turn into a mistake):

```markdown
If you're here, 2025 Year 8 Do this before the month, please use old API.
2025 Year 8 After the month, use new API.
```

**Good example.**(Use"Old Mode"Partially:

```markdown
## The current method

Use v2 API End:`api.example.com/v2/messages`

## Old mode

<details>
<summary>Old version v1 API(Disabled 2025-08)</summary>

v1 API Use:`api.example.com/v1/messages`

This peer is no longer supported.
</details>
```

The old model provides a historical context in part and does not confuse the main elements.

### Use of consistent terminology

Select a term and use it throughout the skills:

**Okay.**:

- Always."API Endpoint"
- Always."Fields"
- Always."Ripping"

**It's not good.**:

- Mixed"API Endpoint", "URL", "API Route", "Path"
- Mixed"Fields", "Box", "Elements", "Controls"
- Mixed"Ripping", "Pull", "Access", "Search"

Consistency helps Claude understand and follow instructions.

## Common Mode

### Template Mode

Provides templates for the output format. Matches the degree of rigour with your needs.

**For strict requirements**(e. g. API response or data format):

````markdown
## Structure of the report

Always use this precise template structure:

```markdown
# [Analytical Title]

## Executive summary
[Summary of key findings]

## Key findings
- Discoveries with supporting data 1
- Discoveries with supporting data 2
- Discoveries with supporting data 3

## Recommendations
1. Specific and feasible recommendations
2. Specific and feasible recommendations
```
````

**For flexible guidance**(when adaptation is useful):

````markdown
## Structure of the report

This is a reasonable default format, but using your best judgement based on analysis:

```markdown
# [Analytical Title]

## Executive summary
[Overview]

## Key findings
[Adjustments based on what you found]

## Recommendations
[Customise according to specific context]
```

Adjust the section to the needs according to the specific type of analysis.
````

### Example Mode

For output quality, depending on the skills to see the example, provide input/output pairs, as in the general hint:

````markdown
## Submission of messages

Generate the submission message according to these examples:

**Example: 1:**
Input: Use JWT Could not close temporary folder: %s
Output:
```
feat(auth): Achievement based on JWT Organisation

Add login end and token authentication middle
```

**Example: 2:**
Enter: The fixes date shows incorrect errors in the report
Output:
```
fix(reports): The date format in the time zone conversion is amended

Consistent use in report generation UTC Timetamp
```

**Example: 3:**
Input: Update dependency and reset error processing
Output:
```
chore: Update Dependencies and Reset Error Processing

- Will lodash Upgrade to 4.17.21
- Standardized Error Response Formats across Endpoints
```

Follow this style:type(scope): A brief description followed by a detailed description.
````

Example helps Claude to understand more clearly the style and detail required than is the case for a separate description.

### Conditional workflow mode

Claude:

```markdown
## Document modifys workflow

1. Determines the type of change:

   **Create new content?** → Follow the one below."Create Workstream"
   **Edit existing content?** → Follow the one below."Edit Workflow"

2. Create workstream:
   - Use docx-js Library
   - Build documents from scratch
   - Export As .docx Format

3. Edit workflow:
   - Unpack existing documents
   - Direct Changes XML
   - Validate after each change
   - Repackaging on completion
```

<Tip>
If the workflow becomes large or complex, there are many steps to consider moving them to a separate document and to tell Claude to read the appropriate document according to his mission.
</Tip>

## Assessment and iterative

### Build assessment first

**Creates an assessment before a large number of documents are prepared.** This ensures that your skills solve real problems rather than recording imaginary problems.

**Assessment-driven development**:

1. **Identification of gaps**: run representative tasks without skills, Claude. Document specific failures or missing context
2. **Create Assessment**: construct three scenes to test these gaps
3. **Establishment of a baseline**: measure the performance of Claude without skills
4. **Preparation of minimum notes**: Create enough content to address gaps and adopt assessments
5. **Organisation**: implementation assessment, comparison with baseline and improvement

This approach ensures that you address the practical issues, rather than the requirements that may never be anticipated.

**Evaluation structure**:

```json
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully read PDF files using the appropriate PDF processing library or command line tool",
    "Extracting text from all pages of the document without missing any page",
    "Saves the extracted text to a file called output.txt in a clear and readable format"
  ]
}
```

<Note>
This example shows data-driven assessments with simple test criteria. We do not currently provide the built-in way to run these assessments. Users can create their own assessment systems. Assessment is the real source of measuring skills effectiveness.
</Note>

### Develop skills in an iterative manner with Claude

The most effective skill development process involves Claude itself. With an instance of Claude ("Claude A") co-founded by other examples ()"Claude B"Claude A helps you to design and improve the instructions, and Claude B tests them in the real task. This works because the Claude model understands both how to prepare a valid representation statement and what the agent needs.

**Create new skills**:

1. **Mission accomplished without skills**: Use a regular hint with Claude A to solve the problem. You will naturally provide context, explain preference and share program knowledge while you work. Note the information you repeat.

2. **Recognize reusable mode**: On completion of your mission, identify the context you have provided that is useful for similar future tasks.

   **Example:**: If you have completed the BigQuery analysis, you may provide a table name, field definition, filtering rules (e. g."Always Exclude Test Account") and common query mode.

3. **Claude A Create Skills**:"Creates a skill to capture the BigQuery analysis model that we have just used. It includes table structure, naming protocols and rules for filtering test accounts."

   <Tip>
   The Claude model itself understands skill formats and structures. You do not need a special system hint or"Writing skills"Skills to enable Claude to help create skills. Just ask Claude to create skills, it generates the right structured SKILL.md with proper pre-fix and text content.
   </Tip>

4. **Review of simplicity**: Check if Claude A has not added an unnecessary explanation. Ask:"Delete the explanation of the winner-point meaning - Claude already knows this."

5. **Improving the information architecture**Claude A is required to organize content more effectively."Organize this so that the table structure can be included in a separate reference document. We may add more tables later."

6. **Test on similar tasks**: Use skills to use Claude B (a new example of which skills are loaded). Watch if Claude B finds the right information, applies the rules correctly and handles the task successfully.

7. **Based on the observational trajectories,**: return Claude A if Claude B encounters difficulties or omits something, and provide specific information:"When Claude uses this technique, it forgets to filter the date for Q4. Should we add a section on the date filter mode?"

**Overture of existing skills**:

When improving your skills, the same hierarchy continues.

- **Work with Claude A**(Expert to help improve skills)
- **Test with Claude B**(Agents who use skills to perform real work)
- **Watch Claude B's behavior**And bring back Claude A.

1. **Use of skills in real work streams**: Give Claude B the actual task, not the test scene

2. **Watch Claude B's behavior**: Note where it has difficulty, success or unexpected choice

   **Example observation**:"When I asked Claude B to generate a regional sales report, it prepared a query but forgot to filter the test account, even though the skills mentioned the rule."

3. **Return Claude A for improvement**: Share the current SKILL.md and describe what you have observed. Question:"I noticed that Claude B forgot to filter the test account when he asked for a regional report. The skills mentioned filtering, but perhaps not enough?"

4. **Review of Claude A ' s recommendations**:Claude A might suggest restructuring to make the rules more prominent and to use stronger language such as:"Must Filter"Not..."Always Filter", or reconstruct the work stream segment.

5. **Apply and test changes**: use Claude A's improved and updated skills, and then retest with Claude B on similar requests

6. **Repetition based on usage**: When you encounter a new scene, you continue to observe-improvement-test the cycle. Each iterative period is based on real proxy behaviour rather than hypothetically improving your skills.

**Collect team feedback**:

1. Sharing skills with teammates and observing their use
2. Question:"Skills activate when expected? Is it clear? What is missing?"
3. Combining feedback to solve your own blind spots in the mode

**Why does this work?**Claude A understands proxy needs, you provide field expertise, Claude B discovers gaps through real use, and it improves skills based on observed behaviour rather than hypothetically.

### Watch how Claude navigates.

And when you're doing it, look at how Claude actually uses them in practice.

- **Unexpected exploration path**:Claude reads files in the order you do not expect? This may indicate that your structure is not as intuitive as you think it is.
- **Missing Connections**:Claude failed to follow references to important documents? Your links may need to be clearer or more prominent
- **Overdependence on certain parts**: If Claude read the same document repeatedly, consider whether it should be in the main SKILL.md
- **Ignored contents**: if Claude never access bound files, it may be unnecessary or poorly signaled in the master note

This is based on observations, not assumptions."name"and"description"Claude uses these when deciding whether to respond to current mission trigger skills. Ensure that they clearly describe the functionality and timing of the use of skills.

## Inverse mode to avoid

### Avoid Windows style paths

Always use a positive slash in the file path, even on Windows:

- ✓ **Okay.**:`scripts/helper.py`, `reference/guide.md`
- ✗ **Avoid**:`scripts\helper.py`, `reference\guide.md`

The Unix-style path works on all platforms, while the Windows-style path leads to errors on the Unix system.

### Avoid offering too many options

Do not present a variety of approaches unless necessary:

````markdown
**Bad example: too many choices**(It's confusing:
"You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, or..."

**Good example: provide default values**(With escape hatch:
"Use pdfplumber Conducting text extraction:
```python
import pdfplumber
```

For needs OCR Scans PDF,Change pdf2image and pytesseract."
````

## Advanced: skills with enforceable codes

The following section focuses on skills that contain enforceable scripts.[List of effective skills](#checklist-for-effective-skills).

### Deal with it. Don't push it.

When preparing the skills script, correct the wrong conditions instead of pushing them to Claude.

**Good example: clear handling of errors**:

```python
def process_file(path):
    """Process the file and create it if it does not exist."""
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        # Create file with default content instead of failure
        print(f"Documentation {path} Unfinished, create default")
        with open(path, 'w') as f:
            f.write('')
        return ''
    except PermissionError:
        # Providing alternatives rather than failures
        print(f"Unable to access {path}, with default value")
        return ''
```

**Bad example: push to Claude**:

```python
def process_file(path):
    # Just failed and made Claude clear.
    return open(path).read()
```

The configuration parameters should also be proven and recorded to avoid"Voodoo constant"(Ousterhout law). If you don't know the right value, how does Claude determine it?

**Good example: self-documentation**:

```python
# HTTP requests are normally completed in 30 seconds
# Longer overtime takes slow-links into account.
REQUEST_TIMEOUT = 30

# Three retests to balance reliability with speed
# Most of the intermittent breakdowns are resolved at the second try.
MAX_RETRIES = 3
```

**Bad example: magic numbers**:

```python
TIMEOUT = 47  # Why 47?
RETRIES = 5   # Why five?
```

### Provision of practical scripts

Even if Claude can write scripts, they offer advantages:

**Advantages of practical scripts**:

- It's more reliable than the code.
- Save token (no code required in context)
- Time savings (no code generation required)
- Ensuring consistency across uses

![agent-skills-executable-scripts](E:%5Cai-showcase%5C3.4%E5%A4%A7%E6%A8%A1%E5%9E%8B-Agent%5Cassets%5Cagent-skills-executable-scripts.png)

The chart above shows how an enforceable script works with a description document. The description document (forms.md) refers to a script that Claude can execute without loading its contents into the context.

**Important differences**: make it clear in your note whether Claude should:

- **Execute scripts**(most commonly):"Run `analyze_form.py` To extract fields"
- **Read as Reference**(for complex logic):"Reference `analyze_form.py` Know field extraction algorithms"

For most practical scripts, implementation is preferred because it is more reliable and efficient.[Runtime Environment](#runtime-environment)Partly.

**Example:**:

````markdown
## Practical scripts

**analyze_form.py**:From PDF to extract all table fields

```bash
python scripts/analyze_form.py input.pdf > fields.json
```

Output format:
```json
{
  "field_name": {"type": "text", "x": 100, "y": 200},
  "signature": {"type": "sig", "x": 150, "y": 500}
}
```

**validate_boxes.py**:Check overlapping borders

```bash
python scripts/validate_boxes.py fields.json
# Return:"OK"Or list conflicts
```

**fill_form.py**:Apply field values to PDF

```bash
python scripts/fill_form.py input.pdf fields.json output.pdf
```
````

### Use visual analysis

When input can be presented as images, let Claude analyze them:

````markdown
## Form layout analysis

1. Will PDF Convert to image:
   ```bash
   python scripts/pdf_to_images.py form.pdf
   ```

2. Analyze each page image to identify the table field
3. Claude You can see the location and type of field on visual
````

<Note>
In this example, you need to prepare `pdf_to_images.py` Script.
</Note>

Claude's visual ability helps to understand layout and structure.

### Create a verifiable intermediate output

When Claude's on a complex open mission, it can make mistakes."Plan - Validation - Implementation"The mode allows Claude to create the plan first in a structured format and then validate the plan with scripts before execution to capture the error early.

**Example:**: Imagine asking Claude to update 50 table fields of PDF based on spreadsheets. Without authentication, Claude may refer to non-existent fields, create conflicting values, omit necessary fields or apply updates wrongly.

**Solutions**: Use the workflow mode shown above (PDF forms filled), but add an intermediate `changes.json` File, authenticate before application changes. Workflow becomes: Analyze **Create schedule file** → **Validation plan** ⁇  Execute  ⁇  validation.

**Why is this pattern working?**:

- **Early capture error**: Verify that problems are detected before the change application is applied
- **Machine Validation**: Scripts provide objective validation
- **Reversible plan**_Other Organiser
- **Clear debugging**: Error message points to a specific issue

**When to use**: Batch operations, destructive changes, complex certification rules, high-risk operations.

**Fulfill Hint**: use detailed verification scripts and specific error messages, e.g."Field 'signature_date 'not found. Available fields: custom_name, order_toral, signature_date_signed"To help Claude fix the problem.

### Pack up the dependencies

Skills operate in a code-executing environment with platform-specific limitations:

- **claude.ai**: From npm and PyPI installer packages and from GitHub storage library
- **Anthropic API**: No network access, no running-time package installation

List the required packages in your SKILL.md and verify them[Code Execution Tool Document](/docs/zh-CN/agents-and-tools/tool-use/code-execution-tool)to be available.

### Runtime Environment

Skills are operated in a code-executing environment with filesystem access, bash commands and code enforcement capabilities. See the conceptual explanation of this structure in the overview[Skills architecture](/docs/zh-CN/agents-and-tools/agent-skills/overview#the-skills-architecture).

**How does this affect your creation?**:

**Claude, how do you access skills?**:

1. **Metadata preloading**: At startup, the name and description of all skills YAML prefixes are loaded into the system prompt
2. **Read files on demand**Claude uses a bash reading tool to access SKILL.md and other files from the file system when needed
3. **Efficient execution of scripts**: A practical script can be executed through a bash without loading its entire contents into the context. Only the output of the script consumes the token
4. **Big paper without context.**Reference file, data or document does not consume context tokens before actually reading

- **File Paths are important**: Claude navigates your skills directory like a filesystem. Use a positive slash (`reference/guide.md`) instead of the back slash
- **Descriptive Naming File**: Name with the content of the instruction:`form_validation_rules.md`, not `doc2.md`
- **To Discover Division**: Directory of organizations by domain or function
  - Okay:`reference/finance.md`, `reference/sales.md`
  - Bad:`docs/file1.md`, `docs/file2.md`
- **Bolding of integrated resources**: Includes complete API documents, extensive examples, large data sets; no context penalties before access
- **Prefer scripts for certainty operations**_: Prepared `validate_form.py` Instead of asking Claude to generate authentication codes
- **Clarity of intention to execute**:
  - "Run `analyze_form.py` To extract fields"(Implementation)
  - "Reference `analyze_form.py` Knows the extraction algorithm"(read as reference)
- **Test file access mode**claude can navigate your directory structure by using a genuine request test

**Example:**:

```
bigquery-skill/
├── SKILL.md (Overview, pointing to reference documents)
└── reference/
    ├── finance.md (Income indicators)
    ├── sales.md (Pipe Data)
    └── product.md (Use Analysis)
```

When the user asks for income, Claude reads SKILL.md, sees right `reference/finance.md` . This file system-based model is the reason for allowing gradual disclosure. Claude can navigate and selectively load the required content for each task.

For complete details on the technical architecture, please refer to the skills profile[How skills work.](/docs/zh-CN/agents-and-tools/agent-skills/overview#how-skills-work).

### MCP Tool Reference

If your skills use MCP tools, always use fully qualified tool names to avoid"No tool found"Error.

**Format**:`ServerName:tool_name`

**Example:**:

```markdown
Use BigQuery:bigquery_schema Tool search sheet architecture.
Use GitHub:create_issue Tool creation problem.
```

Of which:

- `BigQuery` and `GitHub` is the MCP server name
- `bigquery_schema` and `create_issue` It's the name of the tools in these servers.

Without server prefixes, Claude may not be able to locate tools, especially when multiple MCP servers are available.

### Avoid hypothetical tool installed

Do not assume that the package is available:

````markdown
**Bad example: hypothetical installation**:
"Use the pdf library to process files."

**Good example: clarity on dependencies**:
"Packages required for installation:`pip install pypdf`

Then use it:
```python
from pypdf import PdfReader
reader = PdfReader("file.pdf")
```"
````

## Technical Note

### YAML pre-qualification requirements

SKILL.md prefix required `name` and `description` fields, with specific certification rules:

- `name`: maximum 64 characters, lowercase letters/numbers/hyphens only, no XML labels, no word reserved
- `description`: maximum 1024 characters, not empty, no XML tag

For full structure details, please refer to[Skills Overview](/docs/zh-CN/agents-and-tools/agent-skills/overview#skill-structure).

### token budget

Keep SKILL.md text below 500 rows to obtain the best performance. If your content exceeds this limit, break it down into separate files using the gradual disclosure mode described above. See the structure details.[Skills Overview](/docs/zh-CN/agents-and-tools/agent-skills/overview#how-skills-work).

## List of effective skills

Before sharing skills, verify:

### Core Quality

- [ ] Description of specific and key terms
- [ ] Description of function and timing of use, including skills
- [ ] SKILL.md Text is below line 500
- [ ] Other details in separate documents (if required)
- [ ] No time-sensitive information (or"Old Mode"(in part)
- [ ] It's consistent across skills.
- [ ] Example is specific, not abstract
- [ ] File Quote Level Deep
- [ ] Appropriate use of progressive disclosure
- [ ] There's a clear step in the workflow.

### Code and Script

- [ ] Script solves the problem, not pushes it to Claude.
- [ ] The error management is clear and helpful.
- [ ] Nothing."Voodoo constant""All values are justified"
- [ ] The required packages are listed in the description and validated as available
- [ ] Scripts have clear documents
- [ ] No Windows-style paths (all positive slashes)
- [ ] Validation/certification steps for critical operations
- [ ] A feedback cycle with quality key tasks

### Test

- [ ] At least three assessments were created.
- [ ] Testing with Haiku, Sonnet and Opus
- [ ] Tested using real-use scenes
- [ ] Consolidated team feedback (if applicable)



# Start using Agent Skills in API

---

This tutorial shows you how to create PowerPoint presentations using Agent Skills. You will learn how to enable Skills, make simple requests and access the resulting files.

## Preconditions

- [Anthropic API Key](/settings/keys)
- Python 3.7+ or curl installed
- Basically familiar with API requests sent

## What's wrong with Agent Skills?

Pre-built Agent Skills expands Claude 's functionality by professional ability to create documents, analyzes data, and processes files. Anthropic provides the following Agent Skills in API:

- **PowerPoint (pptx)**: Create and edit presentations
- **Excel (xlsx)**: Create and analyse spreadsheets
- **Word (docx)**: Create and edit documents
- **PDF (pdf)**: Generate PDF documents

<Note>
**Do you want to create custom Skills?** See [Agent Skills Cookbook](https://platform.claude.com/cookbook/skills-notebooks-01-skills-introduction), learn how to construct a custom Skills example with field-specific expertise.
</Note>

## Step 1: List available Skills

First, let's see what Skills can do. We'll use Skills API to list all the Skills managed by Anthropic:

```python
import anthropic

client = anthropic.Anthropic()

# List Anthropic-managed Skills
skills = client.beta.skills.list(
    source="anthropic",
    betas=["skills-2025-10-02"]
)

for skill in skills.data:
    print(f"{skill.id}: {skill.display_title}")
```

See the following Skills:`pptx`, `xlsx`, `docx` and `pdf`.

This API returns the metadata for each Skill: name and description. Claude loads these metadata at startup to understand what is available for Skills. This is**Progressive disclosure**First floor, Claude found Skills without carrying complete instructions.

## Step 2: Create a presentation

Now we're going to use PowerPoint Skill to create a presentation on renewable energy. `container` Parameters specify Skills:

```python Python
import anthropic

client = anthropic.Anthropic()

# Create a message with the PowerPoint Skill
response = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
                "type": "anthropic",
                "skill_id": "pptx",
                "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": "Create a presentation about renewable energy with 5 slides"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)

print(response.content)
```

Let's decompose the role of each component:

- **`container.skills`**: Specify which Skills Claude can use
- **`type: "anthropic"`**: means it's an Anthropic managed Skill
- **`skill_id: "pptx"`**PowerPoint Skill identifier
- **`version: "latest"`**: Skill version set to the latest release
- **`tools`**: Enable code execution (skills required)
- **Beta Head**:`code-execution-2025-08-25` and `skills-2025-10-02`

When you make this request, Claude automatically matches your tasks to the relevant Skill. Because you ask to create a presentation, Claude judges PowerPoint Skill to be relevant and loads its complete command: this is the second layer of progressive disclosure. Then Claude executes the Skill code to create your presentation.

## Step 3: Download created files

The presentation was created and saved as a file in the code-executing container. The response contained a file reference with file ID. Extracting the file ID and downloading it using File API:

```python Python
# Extract file ID from response
file_id = None
for block in response.content:
    if block.type == 'tool_use' and block.name == 'code_execution':
        # File ID is in the tool result
        for result_block in block.content:
            if hasattr(result_block, 'file_id'):
                file_id = result_block.file_id
                break

if file_id:
    # Download the file
    file_content = client.beta.files.download(
        file_id=file_id,
        betas=["files-api-2025-04-14"]
    )

    # Save to disk
    with open("renewable_energy.pptx", "wb") as f:
        file_content.write_to_file(f.name)

    print(f"Presentation saved to renewable_energy.pptx")
```

## Try more examples

Now you have created the first document using Skills, try the following variants:

### Create Spreadsheet

```python Python
response = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
                "type": "anthropic",
                "skill_id": "xlsx",
                "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": "Create a quarterly sales tracking spreadsheet with sample data"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)
```

### Create Word Document

```python Python
response = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
                "type": "anthropic",
                "skill_id": "docx",
                "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": "Write a 2-page report on the benefits of renewable energy"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)
```

### Generate PDF

```python Python
response = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {
                "type": "anthropic",
                "skill_id": "pdf",
                "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": "Generate a PDF invoice template"
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)
```
