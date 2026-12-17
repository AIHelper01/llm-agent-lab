<!-- derived-from: 02_%E5%8D%8F%E8%AE%AE%E7%AF%87/02_AgentSkills%E8%A7%A3%E8%AF%BB.md -->

# Agent Skills and MCP

[English course](../README.md) · [Chinese lesson](../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/02_AgentSkills%E8%A7%A3%E8%AF%BB.md)

A skill can describe how to prepare a trip report. An MCP tool can supply a weather reading for that report. The agent can use both in one task.

**Discuss**  Which part would you change to use a different weather service?

---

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
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image1.png" alt="Gradual disclosure of the three-tiered structure" width="90%"/>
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
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image2.png" alt="MCPandAgent SkillsDesign philosophy comparison" width="90%"/>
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
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image3.png" alt="MCPEmergency loading. vs SkillsInert Loading" width="90%"/>
  <p>Figure 3 MCP Urgently load vs Skills Inert Comparison</p>
</div>


### Complementarity rather than competition: mixed architecture of Skills + MCP

When we understand the difference, we will find:<strong>Skills and MCP are not competitive, but complementary.</strong>Best practice is to combine the two into a hierarchical structure:

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image4.png" alt="Skills + MCP Mixed architecture" width="90%"/>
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

## Technology realization: how to create and use Skills

### SKILL.md Standard Detailed

Let's get to the bottom of this. `SKILL.md` Standard structure of documents:

```markdown
---
# = = Required Fields = = =
name: skill-name
  # The only identifier for skills, named after them using kebab-case

description: >
  A simple but precise description, describing:
  1. What's this skill for?
  2. When should we use it?
  3. What is its core value?
  # Note: Decription is the only basis for smart people to choose their skills. It has to be clear!

# = optional field = = =
version: 1.0.0
  # Semantic Version Number

allowed_tools: [tool1, tool2]
  # List of tools to which this skill can be called (white list)

required_context: [context_item1]
  # Context information required for this skill

license: MIT
  # Licence Agreement

author: Your Name <email@example.com>
  # Author Information

tags: [database, analysis, sql]
  # Labels for classification and search
---

# Skills Title

## General
(Detailed presentation of skills, including use of scenes, technical background, etc.)

## Precondition
((e) Environmental configurations, dependencies, etc. required to use this skill)

## Workflow
(Detailed steps to tell the agent how to carry out its mission)

## Best practices
((e) Lessons learned, attention, common traps, etc.)

## Example
(Specific cases of use to help smart people understand)

## Fault check
((a) Common problems and solutions)
```

### Preparation of principles for high quality Skills

According to the Anthropic official documentation and community best practices, the development of effective Skills requires the following principles:

#### 1. Precision

`description` It's the key to smart decision-making. It should:

- <strong>Precise definition of scope of application</strong>: avoid vague descriptions like"Help with data processing"
- <strong>Include trigger keywords</strong>: to enable agents to match user intentions
- <strong>Description of unique value</strong>: Distinguished from other skills

❌ <strong>Bad description</strong>:
```yaml
description: Process database queries
```

✅ <strong>Okay, sort of.</strong>:
```yaml
description: >
  For Chinese Operational Issues to SQL Query and Analyse MySQL employees Example database.
  This applies to employee information queries, payroll statistics, departmental analysis, and the history of job changes.
  Users use this skill when asking for data on employees, salaries, departments.
```

#### 2. Modularization and single responsibility

A Skill should focus on a clear field or type of task. If a Skill tries to do too much, it leads to:

- Discription is too broad, matching accuracy down
- It's too long. It's a waste.
- Difficult to maintain and update

<strong>Recommendations</strong>: instead of creating one"Common data analysis"Skills, rather than creating several specialized skills:
- `mysql-employees-analysis`Employees Database
- `sales-data-analysis`: Specialized analysis of sales data
- `user-behavior-analysis`Specialized analysis of user behaviour data

#### 3. The principle of certainty

For complex, precise tasks, priority is given to scripts rather than LLM generation. For example, in the data export scene, instead of allowing LLM to generate Excel binary content (which is easy to make mistakes), it is better to write a special foot that would have dealt with the task. The SKILL.md only needs to guide the agent when to use this script.

#### 4. Progressive disclosure strategy

Rational use of the three-tiered structure, tiered information by materiality and frequency of use:

- <strong>SKILL.md Subject</strong>: Place core workflows, common mode
- <strong>Attach Document</strong>(if `advanced.md`: Placing advanced usage, edges
- <strong>Data Files</strong>: large reference data are placed, search by script as required

### Practical case: MySQL Staff Analysis Skill Detailed

Let's learn about the specific application of Agent Skills through a real case in the Anthropic community. This skill is used to analyze MySQL official `employees` Example database.

#### Skills document structure

```
skills/mysql-employees-analysis/
├── SKILL.md          # Main skills document (with metadata and detailed instructions)
└── db_schema.sql     # Database structure reference (optional, load as required)
```

#### SKILL.md Core Content Example

Frontmatter (metadata level) of this technique:

```markdown
---
name: mysql-employees-analysis
description: >
  For Chinese Operational Issues to SQL Query and Analyse MySQL employees Example database.
  Applicable to employee information query (e.g.,"Work No. 12345."),
  Salary statistics (e.g.,"The highest-average pay sectors"),
  Sectoral analysis (e.g.,"Distribution of persons by sector"),
  History of change of position (e.g."The career path of an employee")Wait for the scene.
version: 1.0.0
allowed_tools: [execute_sql]
tags: [database, mysql, sql, employees, analysis]
---

# MySQL Staff Database Analysis Skills

## General

It's an analytical skill. MySQL Officially provided `employees` Example database.
The database contains the approximate 300,000 Records of a virtual employee, covering 1985-2000 Data for the year.

**Core competencies**:
- Operational issues in understanding Chinese natural languages
- Convert to Efficient SQL Query
- Execute queries and interpret results
- Provision of business insight and data interpretation

## Database structure

## Core table structure

| Table name           | Annotations         | Key fields                                                     |
| -------------- | ------------ | ------------------------------------------------------------ |
| `employees`    | Basic information about employees | emp_no, birth_date, first_name, last_name, gender, hire_date |
| `salaries`     | Salary history     | emp_no, salary, from_date, to_date                           |
| `titles`       | Post history     | emp_no, title, from_date, to_date                            |
| `dept_emp`     | Staff-sector relations | emp_no, dept_no, from_date, to_date                          |
| `dept_manager` | Sector Manager     | emp_no, dept_no, from_date, to_date                          |
| `departments`  | Sectoral information     | dept_no, dept_name                                           |

## Key engagements

⚠️ **Important**:`to_date = '9999-01-01'` Organisation"Current valid"Records.
Query"Current"This filter condition must be added to the status (e.g., current staff, current pay).

The complete structure of the table is as follows:`db_schema.sql`

## Workflow

## Step 1: Understanding needs

Read the user's description in Chinese carefully, identifying:
- **Query Target**:What data are you looking for? (employees, salaries, departments)...)
- **Filter Conditions**:What are the limits (specific sectors, time frames, pay bands)?...)
- **Aggregation dimensions**:Need statistics? (average, total, ranking)...)
- **Time frame**:Is it historical data or current status?

#Step 2: Build SQL

Select the appropriate search mode according to needs (see below)"Common Query Mode").

**Preparation principles**:
1. Use a clear list alias (e.g., `e` for employees)
2. JOIN Use primary keys first/external keys
3. Watch out for date filters (particularly) `to_date`)
4. Rational use of index fields
5. The big results are added. LIMIT

## Step 3: Execute queries

Call `execute_sql` Tools implemented and built SQL.

```python
# Example call (intellectual body automatically converts to a tool call)
result = execute_sql(query="SELECT ...")


## Step four: interpret the results

Converts the query result into a natural language answer:
- Tables to present structured data
- Highlighting key data points
- Provide business insight (e.g. trends, anomalies)
- If the result is empty, explain the possible reason

## Common Query Mode

## Mode 1: Basic information query


-- Query basic information about a particular employee
SELECT emp_no, CONCAT(first_name, ' ', last_name) AS full_name,
       gender, birth_date, hire_date
FROM employees
WHERE emp_no = <Employees>;


#Mode 2: Current status query


-- Query the highest paid employees at present (%1)TOP 10)
SELECT e.emp_no,
       CONCAT(e.first_name, ' ', e.last_name) AS name,
       s.salary
FROM employees e
JOIN salaries s ON e.emp_no = s.emp_no
WHERE s.to_date = '9999-01-01'  -- Current pay
ORDER BY s.salary DESC
LIMIT 10;


#Mode 3: Analysis of historical trends


-- Checking the pay history of an employee
SELECT emp_no, salary, from_date, to_date,
       salary - LAG(salary) OVER (ORDER BY from_date) AS increase
FROM salaries
WHERE emp_no = <Employees>
ORDER BY from_date;


##4 mode: cross-table association query


-- Queries on average payroll for departments (current)
SELECT d.dept_name,
       COUNT(DISTINCT de.emp_no) AS emp_count,
       ROUND(AVG(s.salary), 2) AS avg_salary
FROM departments d
JOIN dept_emp de ON d.dept_no = de.dept_no
JOIN salaries s ON de.emp_no = s.emp_no
WHERE de.to_date = '9999-01-01'  -- Current incumbency
  AND s.to_date = '9999-01-01'   -- Current pay
GROUP BY d.dept_name
ORDER BY avg_salary DESC;


#Mode 5: Complex business analysis


-- Analysis"Word rights":Integrated management level, pay, length of service
WITH manager_hierarchy AS (
    -- Statistics of the number of subordinates administered by each manager
    SELECT dm.emp_no, COUNT(de.emp_no) AS subordinate_count
    FROM dept_manager dm
    JOIN dept_emp de ON dm.dept_no = de.dept_no
    WHERE dm.to_date = '9999-01-01'
      AND de.to_date = '9999-01-01'
      AND de.emp_no != dm.emp_no
    GROUP BY dm.emp_no
),
current_salary AS (
    -- Current pay
    SELECT emp_no, salary
    FROM salaries
    WHERE to_date = '9999-01-01'
),
tenure AS (
    -- Length of service (years)
    SELECT emp_no,
           TIMESTAMPDIFF(YEAR, hire_date, CURDATE()) AS years_employed
    FROM employees
)
SELECT e.emp_no,
       CONCAT(e.first_name, ' ', e.last_name) AS name,
       COALESCE(mh.subordinate_count, 0) AS team_size,
       cs.salary,
       t.years_employed,
       -- Language weights in simple words (weights may be adjusted for business purposes)
       (COALESCE(mh.subordinate_count, 0) * 10 +
        cs.salary / 1000 +
        t.years_employed * 5) AS influence_score
FROM employees e
JOIN current_salary cs ON e.emp_no = cs.emp_no
JOIN tenure t ON e.emp_no = t.emp_no
LEFT JOIN manager_hierarchy mh ON e.emp_no = mh.emp_no
WHERE cs.salary > 60000  -- Filter low-paid employees
ORDER BY influence_score DESC
LIMIT 20;


## Mind your business

## The correct handling of time fields #

- <strong>Current Status</strong>:Must use `to_date = '9999-01-01'` Filter
- <strong>Historical Query</strong>:Attention. `from_date` and `to_date` Scope
- <strong>Time Count</strong>:Use `TIMESTAMPDIFF`, `DATEDIFF` Equal Functions

## gill, performance optimized

- <strong>Big Table JOIN</strong>:Prefer Index Fieldsemp_no, dept_no)
- <strong>Aggregation queries</strong>:Reasonable use GROUP BY and HAVING
- <strong>Result limits</strong>:For display class queries, add LIMIT Limits
- <strong>SubQuery Optimization</strong>:Use complex queries WITH (CTE) Improving readability and performance

##  ⁇  Data quality

- <strong>NULL Value Processing</strong>:Use COALESCE or IFNULL Handle empty values
- <strong>Duplicate</strong>:Keep an eye on the possibility of multiple staff reassignments.
- <strong>Data range</strong>:Database only 1985-2000 Year data, check the time boundary when searching

## Fault check

<strong>Problem 1:Query result is empty</strong>
- Check if it's used correctly. `to_date = '9999-01-01'`
- Check if the employee or department number exists.
- Check whether the date range is reasonable

<strong>Problem 2:Query slow</strong>
- Check if index fields are missing WHERE Conditions
- Consider breaking up complex queries into multiple steps
- Use EXPLAIN Analysis of Query Plans

<strong>Problem 3:Inaccuracy of statistics</strong>
- Be careful with the distinction."History"and"Current"Status
- Inspection JOIN Whether or not the conditions are missing
- Verify whether the polymer function is used correctly
```

This SKILL.md document shows a complete skill structure:
- Clear metadata (intelligent for detection and matching)
- Complete description of database structure
- Detailed workflow guidance
- A rich sample of query mode (SQL templates that can be used directly)
- Practical attention and troubleshooting

#### Effects of the use of skills

When the user asks a question about the agent that supports Agent Skills (e.g. Claude Desktop, Claude Code):

**User problems**:
> "Who has the highest voice within the company? Need to consider management levels, pay levels and length of service in a comprehensive manner."

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image5.png" alt="Agent SkillsWorkflow" width="90%"/>
  <p>Figure 5 Agent Skills complete workflows</p>
</div>


**Example of output**:

| Rank | Employees | Name                 | Group size | Salaries    | Years of service | Impact rating |
| ---- | ------ | -------------------- | -------- | ------- | -------- | ---------- |
| 1    | 110022 | Margareta Markovitch | 45       | 152,710 | 18       | 692.71     |
| 2    | 110039 | Vishwani Minakawa    | 38       | 138,273 | 16       | 598.27     |
| 3    | 110085 | Ebru Alpin           | 32       | 124,054 | 15       | 519.05     |

**Critical Insight**:
1. The most vocal employees usually manage large teams (30+ people), 1% (>120,000) and over 15 years of service
2. Sector managers are far more influential than ordinary employees, and management size is a key factor.
3. Long-serving, highly paid staff with strong voice even if they do not hold managerial positions

Throughout the process, skills provide:
- **Knowledge in the field**: How to measure"Word rights"(Management size + pay + length of service)
- **Technical guidance**: how to prepare efficient SQLs (using CTE, window functions, multiple tables, JOIN)
- **Business understanding**: how to interpret the data and generate insight



### Sharing and reuse of Skills

Another important feature of Agent Skills is that**Communityization**Anthropic has set up an official Skills warehouse:

**Official skills pool**:https://github.com/anthropics/skills

By 2025, hundreds of community-based skills had been contributed, covering:

- **Develop tools**Front-end design, API testing, code review, Git workflow
- **Data analysis**: SQL queries, data visualization, statistical analysis
- **Document Processing**PDF parsing, Markdown generation, technical document writing
- **Business processes**Project management, client support, compliance review

The use of community skills is simple:

```bash
# Cloning official skill pool
git clone https://github.com/anthropics/skills.git

# The skills you need to copy to your project
cp -r skills/frontend-design ./my-project/skills/

# agents automatically detect and load
```

You can share your skills:

```bash
# Publishe to GitHub
cd my-custom-skill
git init
git add SKILL.md
git commit -m "Add custom SQL analysis skill"
git remote add origin https://github.com/yourname/my-skill.git
git push -u origin main

# Other developers can use it directly.
# git clone https://github.com/yourname/my-skill.git
```

## Industry dynamics and ecological evolution

### Standardization process and vendor support

Agent Skills, though proposed by Anthropic, is designing ideas that are affecting the whole industry.

**Anthropic Claude**:
- Claude Desktop and Claude Code Native Support Skills
- Provide official SDK and develop tools
- Maintenance of the official skill pool

**OpenAI Response**:
Although OpenAI has not yet been officially adopted "Skills" This term, however, was updated in March 2025, when ChatGPT introduced a similar concept:

- **Custodial Industries Enhancements**: Support for more complex multi-step instructions
- **Memoory and Context Products**: allow users to preserve and reuse knowledge in specific areas
- **GPS."Knowledge base"Functions**: to attach documents and scripts, load as required

These functions are essentially different forms of realization of the Skills concept.

**Google Vertex AI**:
Google introduced in the Gemini model **"Grounding with Functions"**, allow developers to define"Function Package"(Function Packages), each package contains:

- Function definition (tols similar to MCP)
- Guide to use (skills-like references)
- Example (examples)

This design is highly similar to the hybrid structure of Skills + MCP.



### Inevitability of a hierarchical structure

Together, we believe that:**Skills and MCP represent two necessarily separate layers of intelligent architecture.**. As the complexity of the intelligent system increases, this layer is inevitable:

```
Application Layer (Performance)Application Layer)
  ↓ Agent Skills
  ↓ Knowledge, workflow, best practices in the field

Transfer LayerTransport Layer)
  ↓ MCP
  ↓ Standardized interfaces, tool calls, resource access

Infrastructure layer (infrastructure)Infrastructure Layer)
  ↓ Databases,API, Documentation system, external services
```

This is exactly the same as the evolutionary path of the traditional software architecture (from mono-to-species to micro-services), but it's only re-engineered in the AI field.





### Trends in standardization

With industry emphasis on smart technology, we anticipate the following trends:

**1. Convergence**

There may be a unified agent capability description protocol in the future, combining MCP connectivity and Skills knowledge expression:

```yaml
# Example of future uniform agreement (scenario)
apiVersion: agent.io/v1
kind: Capability
metadata:
  name: enterprise-data-analysis
spec:
  transport:
    protocol: mcp
    server: database-mcp-server
    tools: [query, schema]
  knowledge:
    type: skill
    workflow: data-analysis-workflow.md
    examples: examples/
```

**Marketization and ecosystems**

Similar to NPM, PyPI, a package management system may emerge in the future with agent capabilities:

```bash
# Supposed future commands
agent-cli install @anthropic/frontend-design-skill
agent-cli install @google/data-analysis-suite
agent-cli install @openai/code-review-assistant
```

Developers can publish, share, sell and sell their Skills and MCP servers to form a prosperous ecosystem.

**3. Automation capability discovery**

Smarts may develop mechanisms for automatic detection and learning of new capabilities:

```python
# The future intelligent may have the ability to learn on their own.
agent = SelfEvolvingAgent()

# Smart people find themselves lacking in some kind of ability to do their job.
response = agent.run("Generate 3D modelling files")

# Intelligence autosearch and install related Skill
# [Internal log] Unknown task type detected: 3D modelling
# [Internal log] Searching skills bank... found "blender-3d-modeling" skill
# [Internal log] Requesting user authorization to install... authorized
# [Internal log] Skills installed and re-commissioned
```

### Challenges and risks

At the same time, we need to be alert to potential risks:

<strong>Security challenges</strong>:
- Skills contains enforceable scripts with code injection risk
- MCP Servers Possible Exposure to Sensitive Data Interfaces
- The credibility of third-party skills is difficult to verify

<strong>Context pollution</strong>:
- Even metadata can take a lot of context as Skills increases.
- Need for more intelligent skills indexing and retrieval mechanisms

<strong>Risk of fragmentation</strong>:
- Although MCP is being standardized, the Skills format is not yet harmonized
- Different manufacturers may introduce incompatible Skills norms



## Summary

Agent Skills and MCP represent two key abstract layers of smart technology:

- <strong>MCP(Model Context Protocol)</strong>: Solve"Connectivity"The problem is the standardized interface between the intelligent and the outside world, which is equivalent to"Neurological system"or"Hands."
- <strong>Agent Skills</strong>: Solve"Capacity"The problem is that it's a cover of the flow of knowledge and work, which is equivalent to"Brain cortex"or"Operational Manual"

The two are not competitive, but complementary:

<div align="center">
  <img src="../../02_%E5%8D%8F%E8%AE%AE%E7%AF%87/images/image6.png" alt="MCPandAgent SkillsSummary comparison" width="90%"/>
  <p>Figure 6 MCP Comprehensive comparison with Age Skills</p>
</div>


<strong>Critical Insight</strong>:

1. <strong>The hierarchical structure is the inevitable trend.</strong>: As the complexity of the intelligent system increases,"Connect Layer"and"Knowledge level"The separation is inevitable.

2. <strong>Context efficiency is the core contradiction.</strong>: Skills' progressive disclosure mechanism reduces token consumption by more than 90%, which is its greatest technical advantage

3. <strong>Democratization of knowledge in the field</strong>:Skills allows non-developers to contribute intelligence capabilities, which greatly expands the boundaries of AI applications

4. <strong>Mixed architecture is best practice</strong>: in enterprise-level applications, MCP provides infrastructure connectivity, and Skills provides business logic, so that they combine to build efficient and sustainable intelligent systems

<strong>Practical recommendations</strong>:

- Yeah.<strong>External service connections</strong>(Databank, API, Cloud Services), priority for MCP
- Yeah.<strong>Complex workflows</strong>(Multi-step tasks, area of expertise) Priority use of Skills
- Yes.<strong>Context is restricted</strong>Skills for progressive management
- Build<strong>Enterprise agent</strong>, using the MCP + Skills layer structure

Through this chapter, you should be able to:
- Understanding the nature of the difference and collaboration between Agent Skills and MCP
- Skills ' progressive disclosure mechanism and its advantages
- Preparation of high-quality SKILL.md documents
- Rational choice and combination of technologies in actual projects
- Build a layered, efficient and sustainable agent system

Smart technology is still evolving rapidly. MCP has become the actual standard of connectivity, and the idea of Skills is affecting the whole industry. The mastering of both technologies will help you build stronger, more practical intelligent applications in the AI wave.

---

## References

1. Anthropic Agent Skills Official Document:https://docs.anthropic.com/en/docs/agent-skills
2. Anthropic Skills GitHub warehouse:https://github.com/anthropics/skills
3. Model Context Protocol:https://modelcontextprotocol.io/
4. Anthropic blog: Improvising Frontend Design Through Skills:https://www.claude.com/blog/improving-frontend-design-through-skills
5. Chapter X: agent communication protocols (hello-agents)
