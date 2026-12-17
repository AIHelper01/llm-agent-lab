<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/03_Letta%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md -->

# Try Letta

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/03_Letta%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md)

Compare what the agent can see in its current context with what it can look up in storage. Change a stored fact and check the next answer.

**Discuss**  Does the reply still mention the old fact?

---

Agent Public Course on Memory Systems (Preliminary) Part 3 OS Representation Project

## §3a Letta: LLM is CPU, memory RAM/Disk, page
in/out

§1d When you put the three pies in a table, the OS party should design the philosophy of the LLM as CPU, context window

RAM, external storage asdisk, allowing LLM to decide when to use content page in / page out. Writing by 'Agent' initiative

Play (core_memory_replace, arcchival_memory_insert)+Memory Pressure trigger

This section expands these two lines of representation to Letta in their entirety - first, what it is, who it is, how it is defined in the paper; then what it is.

Its internal layered memory + Memoory Pressure mechanism; lastly, it goes through it with the example of § 1d of the previous section, "The Weekend Project".

### Letta, three-view quick look: process, example, advantage, disadvantage.

Perspective 1: In human terms, what is Letta doing?

Letta and Mem0 are the core differences. Mem0 is the one."AI, sneaking notes behind your back, flipping them out next time you need them.";Letta Yes"Here.

AI, a fixed little book, which is always in front of AI, and AI reads it himself.".

Imagine the same scene -- Alice and AI, the assistant teacher."I want to blog. I know Python."Letta's behind this:

1. AI, the assistant teacher in his own."Workbook"Write on the Alice message -- this notebook is LLM right in front of each question.

It's in there.

2. Alice, say..."Change Flusk"When AI crossed FastAPI directly from the notebook to Flask instead of adding a new note,

is the coverage (this is the key difference with Mem0)

3. What if the book is full? AI, make your own judgment."What's not used?"I'll take them to the side."Archives cabinet"(external data)

- If you use it again, then you can go through the file cabinet and get it back.

Here's the next one."Book + Archive"The mechanism is drawn -- the left is Alice's conversation, and in the middle is a pen that LLM can see from every reasoning.

Storybook (with system / working context / latest message in three paragraphs) to the right is the filing cabinet that is moved out when it cannot be loaded:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-40.png)

Word-to-mouth engineering terminology:

- Page 2--

| Words. | What's inside? |
| --- | --- |
| AI, every note before the reasoning.<br>Ben. | Main Context (including three paragraphs of System/WorkContext/FIFO Queue) |
| AI Write your notebook. | core_memory_append / core_memory_replace |
| It's full of notebooks. | Memory Pressure trigger archival_memory_insert |
| We need to turn back. | Agent, arcchival_memory_search recall |
| Book / Archive | working context block / Archival Storage(PostgreSQL +<br>pgvector) |

Essential difference between Mem0: Mem0 notes are not visible to LLM (to go forward search); Letta's workbook

It's LLM, which can read and write every round of reasoning.

Perspective 2: Change the set of actual data. What's the process?

On Saturday, 09:00, Alice said to do a blog, 15:00 Saturday, and Flask and come back Sunday morning to ask questions.

The chart shows, by timeline, what is actually in Alice's notebooks and filing cabinets, and how Agent reads and writes:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-41.png)

Focus of the reading:

| Time | What did Agent do? | What did you see in the notebook? |
| --- | --- | --- |
| Saturday.<br>09:00 | Agent writes in human block"Alice will Python + simple deployment"; in<br>Project block writing"Blog Project + FastAPI" | Notebook 2 working<br>2 contact<br>block |
| Saturday.<br>15:00 | Agent overwrite FastAPI from project block directly to Flask | There's only one in the notebook.<br>Flusk, FastAPI disappears<br>Yeah. |
| Sunday<br>10:00 | Alice starts with a new session; Letta reloads the notebook from the database; Alice<br>Ask"With what frame?";Agent doesn't need to search -- the notebook is in the eye.<br>Go ahead, answer Flask. | Correct. We're close.<br>100% |

- Page 3--

| Time | What did Agent do? | What did you see in the notebook? |
| --- | --- | --- |
| Monday.<br>Item | The old project files were moved to the filing cabinet; Agent volunteered<br>archival_memory_search("blog project"Turn it back. | Recall the results as information<br>FIFO Queue,<br>Agent, next round. |

And Mem0 compares the scene with the scene:

| Dimensions | Mem0 | Letta |
| --- | --- | --- |
| Sunday questions"With what?<br>Frame" | Contradiction fact (FastAPI+Flask), master LLM<br>Guess in Prompt | There's only Flusk in the notebook. Straight.<br>Correct. |
| Accuracy Rate | 60-75% (LLM probability of correct) | ~ 95%. |
| Complex business code<br>degrees | Side-to-PurposeSearch + Spell | Working context automatically<br>Prompt |

Perspective 3: What's good for Letta, what's easy to roll over?

These scenes are perfect for Letta -- they'll solve your core problem.

Stateful anent runtime (Agent needs to work on cross-session, detectable, manual) - Letta

It's designed for this scene. Server form lasts all angent states, restarts without loss.

Long missions running (programming assistant, research assistant, passenger-service back-end list) - Agent can't forget the context.

Letta's working constext is always in the program, Agent won't"Today, I remember tomorrow."

Multi-agent collaboration +sleep-time anent _Letta built-in send_message_to_agent multiple anent communications

+ Sleep-time anent (auto-moory while in the backstage anent is idle)

Observability is hard demand - Letta ADE webend has real-time visible working context (Mem0 is black box,

Gbrain to open markdown file to see)

Require Agent state cross process / cross-restoration to recover - Letta server Last all angent states to PostgreSQL

These scenes use Letta to roll over easily -- they should choose another pie.

Wants to quickly reconnect chatbot with long memory / light SaaS - Letta deployment costs high (docker copose +)

PostgreSQL + pgvector, this scenario Mem0 (ip install + two APIs running)

Multi-User SaaS Platform - Letta server service multiple users can run, but Mem0's user_id isolation + Mem0 Cloud

More mature. This scenario is Mem0.

Personal Knowledge Management / Markdown Note Deposition - Letta's working relation block is a database line or not a file,

Users can't change the content of their notes. This is the scene, gbrain.

Unsatisfied PostgreSQL - Letta relies heavily on PostgreSQL + pgvector, personal / small team scenes more than PGLite

Much more.

Directly follow the default letta-free model -- this is not a rollover scene, it's a rollover: the default model has 401 lapses.

Visible Assign Model(§3a Watch-out details)

The following figure combines the two sets of scenes and emissions as a quick look at the selection:

- Page 4--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-42.png)

And one thing: Letta's strength is"Stateful ant runtime + Observable + multiple ang"Weakness is..."Light scenes

/ Personal notes / Uninvited". The three parties can live together, by scene -- no."With the strongest."Yes."Use it right.

It's...".

The facts mentioned in these three snapshots — project background, home page matrix, mechanism flow lines, production pits — are then developed in depth.

### Project background

Letta was created in 2024 by Charles Packer and Sarah Wooders from UC Berkeley Sky Building Lab, which is a very important part of the story.

This is the same team, MemGPT, 2023. Two founders are Berkeley PhD students, mentor Joseph.

González and Ion Stoica (co-founder of Databricks) also conceived the companies Anyscale and SiFive.

Letta, from the MemGPT paper."LLMs as Operating Systems"The idea works into a really productive one.

Stateful agent servicer - angent protracted, cross-session recovery, multi-agent synergetics are all the power of a server form

Strength.

Development trajectory (as at 2026-05):

| Time | Milestone |
| --- | --- |
| 2023-10 | MemGPT paper (arXiv 2310.08560) published in Berkeley Sky Building Lab for the first time<br>OS virtual memory thought map to LLM |
| 2024-09 | Letta officially came out of the stable and announced $10M sawd wheel (incl. Jeff Dean, Clem)<br>Delangue, Felicis) from cpacker/MemGPT to letta-ai/letta |
| 2025-04 | Agent File(.af) Open Standard Release -Stem program,<br>Memory blocks, tool configuration, LLM setting whole package into a single file to support checkpoint and crossbox<br>Move the shelf |
| 2025-08 | Letta Desktop Open Public Survey, where ADE (Agent Development Environment) is added to<br>Embedded server packaged as desktop app, covering Mac, Windows, Linux |
| 2026-<br>03-31 | Server upgrade to 0.16.7, default contact window from 32k to 128k, consult window<br>Reset bug fixes, rewriting whole |

- Page 5--

The paper is the root of this group - the EmGPT paper, the embedded KV experiment gives a compelling set of data. The mission is in ~8k.

140 UUIDs embedded in tokens (Universal Unite Identifier, 128-bit global identifier) pair, request model

Following the citation chain, we've been looking for Level 4:30.

| Model | Level 0 | Level 2 | Level 4 |
| --- | --- | --- | --- |
| GPT-4 (prompt only) | ~90% | ~10% | 0% |
| GPT-4 Turbo (prompt only) | ~95% | ~5% | 0% |
| MemGPT + GPT-4 | ~95% | ~95% | ~85%¹ |

All baselines fall to 0% in Level 3, while MemGPT + GPT-4 maintains approximately 85% accuracy in Level 4. This is "OS

Similarity + Active Page + Funtion Challenge" The core evidence of the route -- simply stacks of subject -- does not solve the problem of the long citation chain.

1 Paper arXiv 2310.08560 Qualitatively expressed in text"unaffected with the number of nesting levels", specifically

The figures are taken from the Figuere 7 column chart (observed estimates, exact values not listed in the table). This data is used only as quantitative references, and again

Please check Figure 7.

Landing of enterprises (public cases 2025-2026):

Letta Cloud multi-tenant runtime: Pro / Enterprise supports unlimited numbers of parties, covering OpenAI,

Anthropic Claude, Google Gemini, auto-scaling, 24/7 availability, scalable passenger service and multi-user scene

AWS Marketplace + Aurora PostgreSQL:Letta Publishs AWS AMI Mirror and Aurora Integration Program,

Pgvector backend hosting for Archival Storage

Sleep-time anent Real Deployment: Letta Official Blog revealed a support ant learned from Discord

Month, recommend angent Built Renewals go-live --sleep-time anent is an extension of the OS Pieto angent structure (master)

Anent shares memory block with sleep-time anent, which moves backstage to sort memory)

### Project home page matrix

The first thing to do when OS is to make sure that the information is reliable -- the four official pages below are from Letta."Full entrance.", recommended to the trainees

Open these four tabs first.

(letta.com) - Product positioning, Letta Cloud portal, Pricing, Blog (sleep-time entry, Agent)

File, the design philosophy blog is here.

- Page 6--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-43.png)

GitHub (github.com/letta-ai/letta) - OSS Source Code, Release Notes, issue and community discussion.

Watch-out can recheck specific changes from 32k to 128k here - e. g. 0.16.7 default contact window

The details of the fixes are in rebase tag.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-44.png)

Official documents (docs.letta.com) - Quickstart, Core Concepts (stateful documents, memory blocks,

The official definition of Memoory Pressure, the Sleep-time Actors Guide, the ADE Operations Manual, Letta Cloud Overview.

All concepts follow here.

- Page 7--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-45.png)

Academic thesis (arXiv 2310.08560) —"MemGPT: Towards LLMs as Operating Systems"Packer, wait.

2023-10 Launch, presentation of MainContext, extranal context double-layer architecture and funct changing + Memoory

Pressure mechanism. The term of the paper is directly quoted in the discussion of the mechanism later in this section.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-46.png)

### Status of projects

Compress the key facts behind the 4 above home pages to a table as a follow-up control:

| Item | Value |
| --- | --- |
| Project name | Letta(github.com/letta-ai/letta) |
| Current Version | Server 0.16.7 (2026-03-31 published, default context 32k  ⁇ 128k) |

- Page 8--

| Item | Value |
| --- | --- |
| GitHub<br>Stars | 22.7k (as of 2026-05 Public Course Recording Week) |
| Allow | Apache-2.0 |
| Team | Letta Inc. |
| Academic origin | MemGPT paper, arXiv 2310.08560 (Packer et al., 2023-10 initiated) |
| Financing | (Publication, valuation, 70M, investment in Jeff Dean, Clem Delange,<br>Felicis) |
| Deployment pattern | Docker compose (PostgreSQL + pgvector)/Letta Desktop (embedded)<br>server)/ Letta Cloud SaaS / AWS Marketplace AMI |
| Client | Python SDK (letta-client)/ TypeScript SDK/REST API/ ADE web page and desktop<br>(Agent Development Environment, visualize anent editor provided by Letta) |
| Default Stack | PostgreSQL + pgvector + HNSW<br>World, Mainstream Approximate Neighbourhood Index)/RecallStorage Relationship Message DB |
| Open Standards | Agent File(.af) - Setup System Program, Memoory Blocks, Towers, LLM<br>Pack in single files to support cross-frame migration |
| Mainstream integration | LangChain, LlamaIndex, CrewAI, AWS Aurora PostgreSQL |

Note: The first name of the Letta project was MemGPT (github.com/cpacker/MemGPT), 2024-09.

Renamed Letta and started commercialization, the warehouse moved to letta-ai/letta. Technically continuous, same team, paper.

It is still quoted in the name of MemGPT.

### Letta, how do you work? From motive to complete process.

There's a key premise before talking about mechanisms: LLM itself is non-state — it's just..."See Prompt, Output

response"function that cannot monitor its token occupancy, or automatically organize memory between calls. So Letta is

LLM, there's a floor outside."External housekeeper"Two things:

1. Determines what to plug in every prompt -- let LLM always see key messages (without losing user identity/ current task)

2. Monitor prompt capacity, force LLM to organize - move out-of-date content to external storage to avoid bursting

Here's the weekend project example for §1d -- Alice, Saturday blog, flask, Sunday questions -- and take two things up.

Split into six specific links.

Threshold 1: Letta to LLM workspace, three pieces of prompt

LLM does not see a continuous text in each of the reasoning, but Letta's three pieces in a set.

Context):

```text
┌─ Main Context(Every time I'm deduced LLM I'm actually seeing it. prompt Total)─────────┐
│                                                              │
│  ① System Instructions(Read-only)                               │
│     - Start the service agent It's settled. system prompt                      │
│     - Ham 8 Internal tool , and then click the + Letta Control flow tips          │
│                                                              │
```

- Page 9--

```text
│  ② Working Context(Agent Read and write by yourself, fixed capacity)                │
│     - A few fixed block,Every one. block It's a piece. markdown             │
│     - Example:human block: "Familiar with Python..."             │
│          project block: "Personal blog; FastAPI"             │
│     ↑ Every reason, yes. Agent Real."Work notes"             │
│                                                              │
│  ③ FIFO Queue(Recent Dialogue, Automatic Scrolling)                          │
│     - User Message + Agent Reply + System Message (e. g.) memory warning)  │
│     - It's full of old news and deported.                                     │
└──────────────────────────────────────────────────────────────┘
↓ Working Context I can't.page out Present. ↓
┌─ External Context(It's coming down. LLM External storage outside view)─────────────┐
│                                                              │
│  ④ Archival Storage(Vector Database)                            │
│     - PostgreSQL + pgvector + HNSW                          │
│     - Saves any length text: facts, notes, document clips                    │
│     - Agent Proactive transfers archival_memory_search Call back.               │
│                                                              │
│  ⑤ Recall Storage(Relationship dialogue history DB)                       │
│     - A full time-indexed conversation record                                │
│     - Agent Proactive transfers conversation_search It's history.                │
└──────────────────────────────────────────────────────────────┘
```

Simplified OS analogue to help memory: 1 like kernels/ 2 like RAM (Agent reads and writes notes here)/ 3 like

The information portal (recent scroll)/45 is like Disk (large but active load).

Key Design = WorkingContext(2) is always in the program - this is Letta and"prompt only"Largest difference.

OpenAI Chat decisions want LLM "Remember."What, either stym prompt, or history.

Letta gave LLM a fixed area of notes that Agent could read and write for herself - LLM can read every reason.

It's, uh, it's not going to get swept away by the news.

Link 2: Writing Path - Alice Talk  ⁇ Agent WriteWorkContext

```text
# ─ Saturday 09:00:alice first message ─
# alice → "I'd like to be a blog, familiar with Python, like a simple deployment."
#
# Agent's reading loop judgment:
#   "This information has a long-term value - the alice preference + the project status.
#    You need to write to the working context, so you don't forget the next session."
#
agent.tool.call("core_memory_append", label="human",
value="Familiar with Python; prefers simple deployment")
agent.tool.call("core_memory_append", label="project",
value="Personal blog; framework: FastAPI")
#
# Every time since, LLM can see these two blocks in 2 Working Context.
```

- Page 10--

```text
# ─ Saturday: 15:00: Alice changed his mind ─
# alice → "FastAPI deployments are too complicated, Flask"
#
# Agent reasoning:
#   "Project status changed. Replace instead of append...
#    Otherwise there are two conflicting messages, FastAPI and Flask."
#
agent.tool.call("core_memory_replace", label="project",
old="framework: FastAPI", new="framework: Flask")
#
# After Working Context "framework: Flask"
# This is the difference between Letta and Mem0 ADD-only - OS sent Agent to manage the conflict
```

Agent's four core tools for voluntary memory writing: core_memory_append (add a new value)/

core_memory_replace (overriding old values) /archival_memory_insert (writing vector)/

Archival_Memory_search (recall from vector bank) -- this is the default internal tool of Letta anent, not required

To register the operator.

Threshold 3: Read Path - Alice comes back to ask questions  ⁇ LLMM sees directly in the programt

```text
# ─ Sunday: 10:00 at Alice's new session."What was the frame we used last time?" ──
#
# Letta, before calling LLM, put the whole MainContext together:
#
# Main Context - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - — - — - — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — —  — — — —  — — — —  —
# │ ① System Instructions: ...                          │
# │ ② Working Context:                                  │
# │     human block: "Familiar with Python; prefers..." │
# │     project block: "Personal blog; framework: Flask"♪ LLM ♪ ♪ Right through ♪
# │ ③ FIFO Queue:                                       │
# │     [Current Message] "What was the frame we used last time?"                  │
# └──────────────────────────────────────────────────────┘
#
# LLM saw the project block "framework: Flask"# Answer directly #
# → "You finally decided to use Flash."
```

Key difference with Mem0 - Mem0 is active for every query m.search() pull relevant fact, master LLM passive acceptance of callback

Go. Letta's Working Context is always in prompt, LLM in every round of reasoning"I can see it."It's a design level.

It's..."Agent Job Notes".

Process 4: Space Pressure Mechanism - page out / page in full loop

Working Context Each block has a field (default thousands token) and FIFO Queue also gathers in-coming messages

Contact window ceiling. LLM cannot see by itself"What's left of the prompt?"So Letta's got a Queue outside.

Manager, triggers two actions in volume per cent:

- Page 11--

| threshold | Default value (%)<br>context<br>window) | What happens when it triggers? |
| --- | --- | --- |
| warning_token_count | ≈ 70% | Insert a system at the end of the FIFO Queue<br>message:"memory usage 70%, please<br>consolidate". Remind LLM to organize - to make obsolete words<br>Section from working context to moving facts from conversation<br>archival |
| flush_token_count | ≈ 100% | Forced updating of queues - eviction of about 50% of old news, against expulsion<br>The content of the recursive summarization is plugged back into FIFO.<br>Queue Frontend |

Use OS analogy to understand this full cycle - page out (disk when full capacity is available) + page in

Load back RAM from dissk. It's from Letta"disk"Archival Storage (PostgreSQL + pgvector).

Walk through the whole cycle.

Step 1: Page out - Write to Archival when it comes close

```text
# ─ Late Sunday night: Alice accumulated dozens of rounds, FIO Queue approaching 70% –
# Queue Manager automatically adds a system message at the end of FFO Queue:
# {"role": "system", "content": "memory warning: usage 70%, please consolidate"}
#
# LLM sees this warning in the next round of reasoning and decides what is worth filing:
agent.tool.call("archival_memory_insert",
content="Project 2026-W19: blog (Flask, SQLite, Docker, deploy on Vercel)")
agent.tool.call("archival_memory_insert",
content="alice debug FastAPI deployment, gave up due to complexity")
#
# Physical effects:
#   - These entries fell into Archival Storage (PostgreSQL + pgvector)
#   - Every archival carries its own embedding vector, which allows for subsequent semantic search.
#   - Working context project block can also be compressed by core_memoory_replace to a shorter version
#   - Old information from FFO Queue can be deported.
```

Go here working constext releases the capacity. But it's only half -- it's about how the back page in comes back.

Step 2: Page in - Active recall from Archival when relevant follow-up questions come

```text
# ─ A week later: Alice asked questions. ─
# alice → "What database did we use last time? Should we replace it with SQLite?"
#
# Letta, put Main Context together and feed it to LLM:
#
# ┌─ Main Context ───────────────────────────────────────┐
# │ ① System Instructions: ...                          │
# │ ② Working Context:                                  │
# │     human block: "Familiar with Python..."          │
# │     project block: "Personal blog (compressed)"     ♪ Bang, bang, bang, bang, bang, bang, bang ♪
# │ ③ FIFO Queue:                                       │
# │     [Current Message] "What kind of database did we use last time?"        │
# └──────────────────────────────────────────────────────┘
#
```

- Page 12--

```text
# LLM reasoning:
#   "Working context only contains compressed project files and no specific decision-making on the database.
#    Need to go to Archival to look at the historical archives."
#
# Age in:
results = agent.tool.call("archival_memory_search",
query="blog project database choice")
# Returns the relevant entry in the arcchival (sorted by a vector similarity):
#   ["Project 2026-W19: blog (Flask, SQLite, Docker, deploy on Vercel)"]
#
# The results of this recall will be injected at the end of the FIFO Queue as part of the return return.
# LLM is in the program at the next round of reasoning."Yeah."It's -- it's page in done.
#
# LLM next round answer:
# → "You finally decided to deploy SQLite + Docker to Vercel. Yes, last time you switched to SQLite."
```

Key details: the return value of archival_memory_search is not a direct entry to working context, but rather as

The result of the funcing call is attached to the FIFO Queue - the LLM sees this new message in the next round of reasoning and decides whether or not to

To sink content into working context (if it's a significant long-term fact). This is Letta with"Automatic RAG Injection" Variance

- Recall and deposition are two steps under Agent's control.

Full Page Out / Page in Cycle

```text
Working Context (RAM, Limited capacity)
↑
│ ④a page out: archival_memory_insert
│   (Active archiving when capacity closes)
↓
Archival Storage (Disk, pgvector,Infinite capacity)
│
│ ④b page in: archival_memory_search
│   (on follow-up issues)
↓
Recall and return. FIFO Queue
↓
LLM Next round of reasoning. → Whether or not to sink further. working context
```

So this is the complete closed loop of the Memolly Pressure -- the memory pressure monitoring principle from the OS kernel. And OS is really virtual.

Key differences in memory: OS missing page interruption is automatically triggered by hardware, Letta page in LLM judgement in Reasoning"I'm...

More context is needed"And call — it's Agent's behavior that's not interrupted.

Letta 0.16.7 Increases the default contact window from 32k to 128k and the start point from  ⁇ 22k to  ⁇

90k - This is a key change in the 0.16 series, which means that Agent does not need to sort it out before the capacity of 100k, page out

There has been a significant decline in frequency.

Process 5: Crosssession Endurance - Restoring from PostgreSQL after Letta server

```text
# ─ Monday 09:00: Alice Starts a new conversation or Letta Server Restart ─
# Letta reloads the agent from PostgreSQL:
#   - Working Context (human / persona / project three block content)
#   - Archival Storage (all archival entries in pgvector)
#   - Recall Storage.
#
# Agent, there's a human block in there. "Familiar with Python; prefers simple deployment"
```

- Page 13--

```text
# Project block may be reset to empty after Sunday page out
#
# alice → "Start a new project, do a new project."
# Agent's on the move:
agent.tool.call("archival_memory_search", query="previous blog project")
# Call back. "Project 2026-W19: blog (Flask, SQLite, Docker)"
# Agent Consolidated Human Preferences + History Project Files for Alice's new proposal
```

This one."server reboot status unlost."Yes Letta with"Memory bitbot"Key Difference - Letta is stateful anent server

(Not SDK), all angent states are permanently in PostgreSQL, which can be restored by crossing the process and restarting.

6:ix tool, two documents, one space - full list of tools

Combining all the actions above into the Agent, you must have built-in tol:

| Tools | Role | What part of the operation? |
| --- | --- | --- |
| core_memory_append(label, value) | Add a new value to block | ② Working<br>Context |
| core_memory_replace(label, old,<br>new) | Replace old value in block with new value | ② Working<br>Context |
| archival_memory_insert(content) | Write any text to the vector library | ④ Archival<br>Storage |
| archival_memory_search(query) | Recall the entry in the vector library | ④ Archival<br>Storage |
| conversation_search(query) | Turning the full history of dialogue | ⑤ Recall<br>Storage |
| send_message(content) | Reply to user (this is the Letta distinction)"Think."<br>vs "Talk to me."Key Designs - Agent<br>You have to call the user to respond.) | Output |

This 6 tool + 2 storage + 1 working relation area constitutes the entire base capacity of Letta anent. §3d in the back

The check lists the ability to progress (sleep-time entry, multi-agent registration, tool registration, etc.).

OS-like boundary (do not overset)

OS analogies are the most intuitive bridge for Letta, but not all OS concepts can be moved to LLM. Three common over-relations are avoided:

1. "Virtual Memory"Not a literally virtual memory - the OS virtual memory splits by 4KB page, from Letta"page

in/out"It's LLM, in natural language, which part to move, there is no fixed page size

2. Nothing."Missing Page Interrupt"- OS page missing is automatically activated by hardware signal, by Letta"page in"It's LLM. It's your decision."I need more.

Context"And actively tune the arcchival_memory_search, the essence of Agent's behavior is not an interruption

3. Nothing."kernel / user state"_Letta all funcing call by LLM, no privileges rating, no syscall

OS analogy to"Layer Memory + Active Page in/out + Capacity Pressure Management"That's three points enough. We'll lead the students further."OS

Classes", deviates from the objectives of this section.

- Page 14--

### Structure Icon

I want to see LLM, Main Context, Extrant, Memoory Pressure on a map:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-47.png)

Three paragraphs of the figure: Main Context (System / Working / FIFO)"page in / page out"Path

—LLM output may write Working Text (page in) after extracting information from FFO Queue, or

Could be used to compress outdated contents in Working Context into Archival Status (page out).

### Core concepts addressed in this section

| Concept | Definition of a sentence |
| --- | --- |
| OS pie | Treat LLM as CPU, context window as RAM, external storage as dissk<br>Agent Memory Design Parameter |
| Letta | OS sent representative project, former MemGPT team (Berkeley Sky Company)<br>Lab) Commercialization 2024 |
| Main Context | The whole of the LLM deductions actually seen by the System Interventions +<br>Working Context + FFO Queue |
| Working Context<br>block | MainContext is a fixed-capacity area that Agent can read and write in a Function Visible<br>(typically human / persona block) |
| Archival Storage | Readable & Writeable Vector (pgvector + HNSW) in ExpressContext, with any saving<br>Length Text Object |
| Memory Pressure | Double Threshold (warning 70% / flush 100%) triggers the face of LLM active page out<br>Volume pressure mechanism |
| core_memory_replace | Lettta delegate default internal tol, working context block accurately<br>"Old values disappear, no contradiction" |
| ADE | Agent Development Environment, Visualize anggen editor provided by Letta<br>Device (web + desktop double form) |

- Page 15--

### Watch-out: Three things to know when actually deployed

The abstract mechanism is complete, and three real production pits must be known before they are released:

1. Default letta/letta-free model is invalid

Letta 0.16.x Default Model is the letta/ letta-free, using the service key(sk-) number of the Letta team

Svcac... ). This key is currently not available at 401 -- teams no longer maintain free trial channels.

LLM policyer, for example:

```text
from letta_client import Letta
client = Letta(base_url="http://localhost:8283")
agent_state = client.agents.create(
model="openai/gpt-4o-mini",
embedding="openai/text-embedding-3-small",
memory_blocks=[
{"label": "human",   "value": "Name: Alice. Job: Python engineer."},
{"label": "persona", "value": "I am a helpful assistant."},
],
)
```

Take the official quickstart and change it, model, and the first time you send a message, it'll hit 401.

LLM instead of default.

2. Auto-Key Dependence PostgreSQL + pgvector

Docker company up pulls up PostgreSQL packagings (with pgvector extensions) and cannot be replaced with SQLite -- this is

Archival Storage's Bottom Dependence. It's not a problem for personal developers, but it's part of the cost in light scenario or resource-constrained environments.

Budget. Letta Cloud and Letta Desktop take this part of the hosting at the cost of data coming out of the local (Claud form) or

Embedded servicer performance is limited to its own (Desktop form) - selected trade-offs.

3. Working Context's block_list is a hard-on.

Each working context block (e. g. human block) has a defined field, defaulting thousands of tokens. Writing after exceeding is a failure

- OS pie."Page Break"The idea is that the size of the work set is rigid, and angent has to learn to get rid of the outdated fact.

and"Infinite to Prompt"The simple approach is fundamentally different. It is a philosophy of the Letta design, not a bug. It can be created by block.

Time-sensitive large-scale limit (e. g.) {"label": "human", "value": "...", "limit": 8000} ) but OS-Penny Ben

The idea is to force angent to manage the initiative with capacity constraints, and brain-magnifying limit would lose the core value of the group.

The abstract mechanism and pedal is here. § 3d below is the capability quick check for Letta (with sleep-time intent and multi-agent)

State preview) allows for reading the functional boundaries of Letta compared to the location of the three parties.

## §3d Letta Quickcheck: More functionality + Sleep-time anent + multi-
agent

This section is Letta's capability quick check page."Memory Block + working context automatically page

in/out"In addition, Letta has four types of matching capabilities, which are sequenced by frequency of use and project heat, to facilitate team selection phase positioning"My scene.

Shouldn't it be Letta, or should it be an advance?".

- Page 16--

### Quick-check summary tables

The following table covers the core competencies of Letta v0.16.x beyond the third level of Memoory Block."Organisation"Columns point directly to official documents

anchor, with an example of SDK can be found on the corresponding page.

| Capacity | Solve what? | Organisation |
| --- | --- | --- |
| Sleep-<br>time<br>agent | Backstage step checkup on user offline<br>Memory, long conversations/document/notes<br>Solid precision doesn't block user responses | docs.letta.com/guides/agents/architectures/sleeptime |
| Multi-<br>agent<br>Communications | Inter-Agent Messages<br>Do it. Support simultaneous jamming, step.<br>Send, press the tag mode | docs.letta.com/guides/agents/multi-agent |
| Agent<br>Groups | Align a number of angents as<br>Fixed, Supervisor-Worker etc.<br>Collaboration model | docs.letta.com/guides/agents/groups |
| MCP Workers<br>Accessible | Enable angent to reuse Model<br>Context Protocol extraterrestrials of ecology<br>Department tools (e. g. web search, text)<br>Operation, third party SaaS | docs.letta.com/guides/mcp/overview |
| Agent<br>File<br>(.af) | Complete angent<br>(system prompt +<br>+Tool<br>Pack + LLM Settings) as a single<br>File, available for example migration, version<br>Control, Team Sharing | docs.letta.com/guides/agents/agent-file |
| Letta<br>Cloud | Do not want to deploy docker / No<br>Maintenance<br>PostgreSQL+pgvector<br>_Other Organiser | docs.letta.com/guides/cloud/overview |

Note: Table above"As of 2026-05 Public course recording week"For reference status. Letta is still in a fast iterative fashion. Press before writing your own project.

The official document reviews the SDK field name.

### Sleep-time agent

What is it?

Sleep-time anent is the backstage agent with the main agent sharing memory block. The owner angen spoke with the user, sleep-

Time angent to run in the backstage by walk - one trigger per N step (default N=5), enter"Lord angent's latest news history"Lose!

Out"Rethinking and refining the original context", and share the conclusions back with memory block.

It's a typical scenario.

| scene | Sleep-time what? |
| --- | --- |
| Good-bye.<br>Word | Compress user preferences, goal evolution, milestones in 50 turn into several rows of structured summaries |

<! - Page 17 >

| scene | Sleep-time what? |
| --- | --- |
| Document<br>Upload | User uploads a long document as a data source, sleep-time agent reads it all backstage and writes key findings to the master<br>Ant's memory, avoid the main agent retrieving the full text every time you answer. |
| Notes<br>Cumulative | Sleep-time anticipate regularly compiles scattered notes accumulated over time (e.g., mission records, technical research)<br>Question Block |

Call Model

Sleep-time anent itself is anent, which consumes the LLM call every trigger. The total token cost of the system is single anent

It's going up -- it's going to work."User Reply Delay"Switch"Context Quality"The engineering trade-offs.

Note: Letta calls this line "Sleep-time Compute" -"Memory maintenance"Strip from online reasoning path, idle

You can do it from time to time.

### Multi-agent Communications

Inline three types of tools

Multi-agent communication does not form a single message queue, but makes three internal tol-to-agent

When you hang the corresponding tool, it can decide when to switch in the reasoning process.

| Toolname | Use of terms | Typical use |
| --- | --- | --- |
| send_message_to_agent_async | Step on it, hair<br>Wait outside.<br>Reply | Notifier collaboration. A push the incident to...<br>B. Continue his mission afterward. |
| send_message_to_agent_and_wait_for_reply | Synchronize, block<br>Squeeze it till it's right.<br>Party response | Question and answer type collaboration, A and B, and give a conclusion<br>It's only going to continue. |
| send_message_to_agents_matching_all_tags | Push the tag wide<br>It's for a group.<br>agent | Photo courtesy of Supervisor-Worker.<br>Lord agent, he hit everyone.<br>worker: * tag ent<br>Pie. |

Mount in ADE

The three categories of tool can be checked directly on the Agent Development Environment (ADE) configuration page. The SDK side

client.agents.create(..., tools=["send_message_to_agent_async", ...]) Visible declaration.

Agent Groups (archives)

Multi-agent communication tool is a lower-level original, on which Letta offers Agent Groups abstract, presets common collaboration models

(Supervisor / Rund-robin, etc.). In Supervisor mode, subvisor anent forwards the same prompt to the office

There's worker, collect the responses and aggregate the output.

Note: Agent Groups organized details are not available in this course - for normal Agent engineers, three built-in tol are available

Covers 80% of the angent scenes.

- Page 18---

### MCP Tool Access

Difference to the original tool of Letta

Letta supports three types of tool, and they're different from"Where are the tools code executed?":

| Type | Tool code execution position | Typical example |
| --- | --- | --- |
| Server<br>tool | Letta service sandbox | The built-in core_memory_replace /<br>archival_memory_search |
| Client<br>tool | Caller app process | The Python function you wrote yourself is registered as a tool |
| MCP tool | Remote MCP server in<br>Within range | Community MCP server, e. g. web search / file operation / GitHub /<br>Slack |

MCP specialty: angent does not hold any documents, authentication and execution is done by MCP server, Letta is only responsible for

Tool_call forwards the results and forwards them back.

Access Process

```text
# Register MCP server (one-time)
weather_server = client.mcp_servers.create(
server_name="weather-server",
config={
"mcp_server_type": "streamable_http",
"server_url": "https://weather-mcp.example.com/mcp",
},
)
# List the tool provided by the server
tools = client.mcp_servers.tools.list(weather_server.id)
# Hang Tol to ant
client.agents.tools.attach(agent_id=..., tool_id=tools[0].id)
```

Supported MCP Transfer Type

| Type | Application |
| --- | --- |
| streamable_http | Remote HTTP Service (Production Recommended) |
| sse | Server-Sent Events, part of the old MCP server |
| stdio | Local processes, development pilot |

Note: MCP is an open-door agreement proposed by Anthropic in 2024, and all top-flowing tools such as Claude Code / OpenClaw are in use.

- The same MCP servicer can provide a tool for both Letta anent and Claude Code, which embeds Letta

Teams have a minimum cost path for the tool chain.

- Page 19---

### Agent File(.af)

Design purpose

.af is a Letta-led open file format, with the goal of making stateful anent as a docker mirror portable: put an anent

Pack full-state into a file, checkout to guit, send to colleagues, move from hosting instance to Letta

Cloud.

Packing content

system prompt

memory blocks (human / persona / customised full content of block)

tool configuration (code + scheme)

LLM settings (model/ embedding/ temperature, etc.)

angent metadata (create time, tag, description)

Import Export Method

| Modalities | Operation |
| --- | --- |
| ADE (Pigrammatic interface) | Top Right"Export Agent"Button / Drag .af File Imports on Home Page |
| Python SDK | client.agents.import_file(file=open('agent.af', 'rb')) |
| REST API | POST /v1/agents/import |

Security alert.

When exporting .af, all secret fields are automatically set to nuld-API Key, etc. sensitive documents will not be sent outside the file. The recipient needs to

Reconfigure the LLM certificate before running.

Note: The compatibility of .af in the cross-volume version (e.g. 0.15  ⁇ 0.16) is based on the official CHANGELOG - the zonal iterative project

Schema occasionally evolves, and when the team distributes, it is recommended that the Letta server version be recorded at the same time.

### Letta Cloud and self-hosted trade-offs

| Dimensions | Docker copose | Letta Cloud |
| --- | --- | --- |
| Deployment | Run yourself PostgreSQL + pgvector +<br>letta server<br>_ | Zero-dimensional |
| Data Location | Your own machine / VPC | Letta Host |
| LLM<br>provider | Optional, with API Key<br>Local Ollama) | Platform provides OpenAI / Anthropic /<br>Gemini Straight Company |
| Fees | Infrastructure costs + you paid for it yourself.<br>Token Fees | We need to contact the official. |
| Application | Data compliance requirements / use of national production models / long-term hosting | Rapid POC (Proof of Concept, concept)<br>Could not close temporary folder: %s |

⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇  20  ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇

Note: Anent on Letta Cloud can download a self-deposit instance at any time through the ...af file and vice versa - this is Letta.

and"Tied to a platform."is the largest difference between the hosting type Agent services.

### Access and Documentation

| Resources | Location |
| --- | --- |
| General entrance to official documents | docs.letta.com |
| Project warehouse | github.com/letta-ai/letta |
| Python SDK | letta-client |
| TypeScript SDK | @letta-ai/letta-client |
| Agent File repository and specifications | github.com/letta-ai/agent-file |
| MemGPT Thesis | arXiv 2310.08560 |
| Self-administered Complete Guide | docs.letta.com/guides/selfhosting |

### Image of scene to power

Finally, a countercheck is given to facilitate comparison at the selection stage.

| Business scene | Capacity to recommend supersing |
| --- | --- |
| Single agent long personalization | It's only three floors of base, Memoory Block. This speed line is not open. |
| Long dialogue + extensive background information | + Sleep-time anent, let backstage anent digest information while idle<br>memory |
| Client service system multiple agent collaboration (first line)<br>Reception + backend list) | +Multi-agent Communications<br>(send_message_to_agent_and_wait_for_reply ) |
| Researcher multiple agent (a search)<br>(a) Reports, reports, reviews) | +AgentGroups (Supervisor mode) |
| External capability for angent (search)<br>♪ So, Ide, Ide ♪ | + MCP Tool Access |
| Angent configuration needs to enter a guit into the version tube<br>Rin. | +Agent File (.afcheckout to warehouse) |
| I don't want to deploy myself, fast, POC. | Letta Cloud |
| Data is not available. VPC, it's national.<br>LLM | Self-Key + Compatibility of OpenAI Consistency National Endpoint |

Note: The above capabilities are largely non-confrontational and can be used overlayed. The presentation path for this course is only used on three levels: Memoory Block and Key.

Working context evolution - this is the smallest set of the entry for Letta. Progressive capabilities are introduced gradually according to real business needs.
