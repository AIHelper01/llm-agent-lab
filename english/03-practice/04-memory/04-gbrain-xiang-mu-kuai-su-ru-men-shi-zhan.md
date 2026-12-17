<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/04_GBrain%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md -->

# Try GBrain

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/04_GBrain%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md)

Save a short note with a clear source. Search for the same idea using different words. Inspect the note that the search returns before using it in an answer.

**Discuss**  How do you know the note is still current?

---

Agent Memory Systems Open Course (Preliminary) Part 4 Documentation Representation Project

## § 4a Gbrain: Markdown documents are the source of the truth.

§1d when you put the three pies in a table, the design philosophy of the document party is "markdown documents are the source of the truth, Agent and fuck."

This section opens up the entire project of the group, Gbrain -- first, what it is, and what it is.

Who's using it? Where's it coming from? It's inside."Page-level operation +dream cycle"Mechanisms; final use of §1d 's weekend

The example of the project goes through the mechanism. Deployment details and real production pits run through the hello world and do not go on the conceptual level.

It's a trap.

### Gbrain: A three-view snapshot: process, example, advantage, disadvantage.

Perspective 1: In human terms, what is Gbrain doing?

Gbrain and Mem0 / Letta core difference - Mem0 puts memories in a library that LLM can't see, Letta gives LLM one

Working notebooks; Gbrain let Agent write real markdown files -- you can open them directly with Obsidian and VSCode

Look.

Imagine the same scene -- Alice and AI, the assistant teacher."I want to be a blogger."What Gbrain did behind his back is:

1. AI assistant created the markdown file directly on your computer - like ~/notes/people/alice.md writing alice bias

Good, ~/notes/projects/blog-2026-w19.md to write project information

2. When Alice changes Flask, AI automatically records this change with the str_replace file - git

Flask)

3. Alice comes back on Sunday to ask questions - AI directly read markdown files (exactly read) or cross notebook hybrid search (unknown)

When is the document?

4. Run regularly every night - AI organizes itself brain (joint duplicate notes, fix invalid references, extract physical relationships)

Here's the next one."markdown file +get + index +"Draw it -- left is Alice's conversation, middle is...

markdown file directory (you can open it directly), to the right is the backstage PGLite index (for speeding up retrieval):

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-48.png)

Word-to-mouth engineering terminology:

- Page 2--

| Words. | What's inside? |
| --- | --- |
| AI Write markdown File | put_page(slug, content) |
| AI Modify a paragraph of the document | str_replace(slug, old, new) |
| Read an exact file | get_page(slug) |
| I don't know when to cross notes. | query(q, no_expand=True) trigger hybrid retrieval |
| Autorecord every change | Now, let's see, let's see, let's see, let's see, let's see. |
| Automatically clean up every night | Phase four. |

Essentially different from Mem0 / Letta: Gbrain's memory is the markdown file on your computer -- user readable.

GIT Diff, Mem0 / Letta's memories are locked in the database and not visible.

Perspective 2: Change the set of actual data. What's the process?

Continue the Alice weekend project scenario - blog on Saturday, change Saturday afternoon, Flask, and come back Sunday. The next chart shows the timeline of the project, Gbrain.

What file did you actually create on your computer, what did he look like, what he returns when he retrieves:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-49.png)

Focus of the reading:

| Time | What did Gbrain do? | Physical results |
| --- | --- | --- |
| Saturday.<br>09:00 | put_page("people/alice") +<br>put_page("projects/blog-2026-w19") | ~/notes/ Create 2<br>markdown file, Git committee<br>#1 |
| Saturday.<br>15:00 | Stra_replace Replace FastAPI with Flask | #2, Git diff complete<br>Reservations Evolution |
| Sunday<br>10:00 | Nice question"What was the last frame?"_Agent Direct<br>get_page("projects/blog-2026-w19") | Returns the current markdown full text,<br>Agent, see Flask, accuracy.<br>100% |

- Page 3--

| Time | What did Gbrain do? | Physical results |
| --- | --- | --- |
| A week later. | Want to see decision evolution - git log-p projects/blog-<br>2026-w19.md<br>2026-w19.md | I see FastAPI, Flask,<br>SQLite complete history |

The three parties are in contrast to the situation:

| Dimensions | Mem0 | Letta | GBrain |
| --- | --- | --- | --- |
| The user can see it directly.<br>Memories? | ⁇  (Version Bank)<br>Black Box) | ⁇  (ADE page readable, textable)<br>I can't see it. | @save_save_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa_sa<br>Obsidian directly on) |
| The one who tried to undo Agent.<br>Write a certain time | I can't. | Change PostgreSQL Line | Oh, no, no, no, no. |
| I want to see the evolution of decision-making. | I can't see it. | I can't see it. | gint log + diff fully preserved |

Perspective 3: What's good for Gbrain, what's easy to roll over?

These scenes are very good for gbrain -- it solves your core problems.

Personal Knowledge Management / long duration repo - deposition of conversation into readable markdown, with Obsidian / Logseq

It's the same. Gbrain is the most complete open source engineering of this route.

Requires every memory to be retroactive (financial/legal/compliance audit) - guit log to see who changes, when and what changes each change

Mem0 / Letta doesn't have that ability.

Markdown Notes (Obsidian / Logseq / Notion / Roam) want access to Agent - Gbrain

migrate skill access one key, with notes already available as Agent's memory library

No data available locally (not using a third party server) - PGLite all over the place, not even docker

If you want to access Claude Code / Cursor and so on, it's an essential CLI - MCP server.

Unified Memory Backend

These scenes are easy to flip over with Gbrain -- they should be different.

The preferred memory of the client's service, Agent, of the isolation of each user - Gbrain is single brain, multi-user isolation is

Mem0 Strengths. This scenario Mem0

Long task stateful runtime (agent automatically page in/ out/ working status automatically) - no

Stateful runtime. This is the scenario Letta

Trying to quickly reconnect existing SaaS Chatbot long-term memory - Gbrain needs to create markdown directory engagements + skill matching

This is the Mem0 scenario.

Macro scale (5-10.000 markdown files above) - Officially recommended 1000 .md timecut Supabase remote

Postgres, hyperscale performance is not validated in open tests

Run query with default configuration - this is not a rollover, it's a rollover: query exit default meeting card 30 seconds +,

Interactive scenes must be no_expand=True (§4b Watch-out details)

The following figure combines the two sets of scenes and emissions as a quick look at the selection:

- Page 4--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-50.png)

The strong point of Gbrain is:"Readable + Auditable + Personal/Teambrain"Weakness is..."SaaS multi-user/

Stateful runtime / Want to be lazy or not to build a structure". The three parties can live together, by scene -- no."With the strongest.

It's..."Yes."Use the right one.".

Let's move on to the facts mentioned in these three schematics - definition of a sentence, project context, information matrix, mechanism flow lines, production pits.

— One by one.

### Definition of a sentence

Gbrain is a long-term memory of the markdown file directory as Agent, with Postgres index to make Agent both

hybrid, search, and you can keep this while you sleep."Brain."Open source project.

The sentence is a little long, and it'll be clearer to take four verbs:

Think of it as memory -- memory is not in the database's black box, it's a bunch of .md files, it's on your own file system, readable.

Inspect the changes with `git diff`.

Indexed - create a PGLite database (embedded Postgres + pgvector) in addition to the file to assume vector search

+ Full Text Search + Knowledge Mapping

hybrid Retrieval - Runs the key word simultaneously with the same query (BM25, classic full-text search scorer) and retraces by vector

RRF (Reciprocal Rank Fusion, standard method of weighted integration of multiple-road search results) combined, compared to any one running on a single basis

We're on our way.

Proactive maintenance - Agent, not only read it, but also wrote: Run every night."dream cycle"Phase 4 (entity Swep)

Extract/ Alignment Entity  ⁇ fix broken references  ⁇ consolidate memory merge redundant entries  ⁇

sync ClancSync, plus daily cron tasks (lint / embed /extra/ backlinks / report, etc.) to leave

The more smart you are.

If you've seen Claude Code's CLUDE.md or Cursor Rules, Gbrain's design is consistent,

– Let LLM write its own notes, and write them to the operator in the file system. The difference is: Gbrain is not for a one-time session.

It's..."Context rule"It is a cumulative, self-sustaining knowledge base of cross-conferences.

- Page 5--

### Project background

Gbrain by Garry Tan (Y Combinator currently President & CEO, 2024 to date)

It's a product of a company that YC invests, but Garry sorts out OpenClaw / Hermes Agen personal setup that he uses daily

The project that opens up to the community after using a reusable code. The author defines it as an X tweet."My own cognition armor.

Armor --open source open programs to keep you from being locked under API"This location determines the gbrain product.

Orientation: Self-hosting for individual Agent users, not business-oriented SaaS services.

Development trajectory (as at 2026-05):

| Time | Milestone |
| --- | --- |
| Mid-2025 | Karpathy published the LLM Wiki paradigm in Gest - Gbrain Head of Thought: an analogy of LLM writing memory<br>Done."Compile" |
| 2026-04-05 | Gbrain first session pushed to gthub.com/garrytan/gbrain |
| 2026-04-10 | Garry Tan publicly declared open source in X, 24 hours 5,400+stars |
| Medium 2026-04 | v0.10.0 Release"24 complete fat skills + complete e2e/evals/ unit tests"The author expressly entered.<br>Time of stabilization available to humans |
| 2026-05 Up<br>Pen | Current stars 15,500+, steady version v. 0.33.1.1 (Locked version of this course) |

The blood of thought is a unique source of this kind -- Gbrain -- not as supported by a paper as Mem0/Letta, but it takes Karpathy.

Submitted in 2025"LLM Wiki"Thinking completely. Karpathy gives a core analogy:

"Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase." —— Karpathy

LLM Wiki gist

I don't know."markdown is source code, PGLite index is compiler, dread cycle is build system" It's...

Gbrain is distinguished from the design of Mem0 (black box extraction) and Letta (OS analogy).

Business / Community Landing (April-May 2026 open cases):

Individual Agent User: Garry Tan Personally uses brain with 17,888 markdown page, 4,383 personal files

Case, 723 company files, 21 autocron missions -- this is the most authoritative project"Production of environmental samples"

Integration: access through MCP to mainstream Claude Code / OpenClaw / Hermes Age

As a unified memory backend

24 Hour 5,400 Stars phenomenon: one of the fastest growing open-source projects in 2026 in the Agent Memory Framework, reflecting"From

Host + Readable"It's the real needs of the developers now.

Community Depth Interpretation: Tad MacPherson in Medium and Gamgee Blog, among others, has been known as Gbrain.

"the Memex we were promised"

### Project information source matrix

The special feature of Gbrain is that there is no independent network of officials -- it's an open source personal project, and all official resources are focused on GitHub + author push

Man + Head of Thought gist. The following 3 core portals are full sources of information about Gbrain, and participants are advised to open these tabs first.

With.

GitHub Repository (github.com/garrytan/gbrain) - Source code, README, Release Notes, issue,

INSTALL_FOR_AGENTS.md and docs/ directory are here. Current Stars 15.5k+, V0.33.1.

Watch-out, change of version and details are checked here.

- Page 6--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-51.png)

AGENTS.md protocol document (raw.githubusercontent.com/garrytan/gbrain/main/AGENTS.md) -

The access protocol (non-Claude Code's generic anent also accesss by this document).

llms.txt can see the complete doc Map used by Gbrain for LLM. This is the key design of Gbrain that distinguishes it from the normal notes software.

— Protocol layer rather than application layer.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-52.png)

Karpathy LLM Wiki Gest - published by Karpathy in mid-2025"LLM Wiki"The pattern, the gist, the LLM

Writing memory analogies is the compilation process (PDFs/notes is source code, wiki is binary). Gbrain is the end of this pattern

The whole open source works. Read this gist is the same thing as read Gbrain's design philosophy.

- Page 7--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-53.png)

The author tweets Gary Tan @X (2026-04-10) as the official expression of the Gbrain design philosophy."cognitive armor / open

source open prompts / above the API line") contains an evolutionary record of the release of the v.0.0.0 / v. 0.10.0 etc., but X

The Platform does not support direct screenshots - read direct access links.

### Status of projects

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-54.png)

| Item | Contents |
| --- | --- |
| Author | Garry Tan, Y Combinator, current President & CEO |
| Warehouse | github.com/garrytan/gbrain |
| Agreements | MIT |

- Page 8--

| Item | Contents |
| --- | --- |
| Initial submission | 2026-04-05 |
| Public announcement<br>Open Source | 2026-04-10 (Garry Tan on X/ Twitter) |
| 24 hours<br>stars | 5,400+ |
| Currentstars | 15,500+ (As of early 2026-05, this course was confirmed one week before the course was recorded) |
| Current stability<br>Version | 0.33.1.1 (Locked version of this course) |
| Technology. | TypeScript + Bun runtime (a JS run-time faster than Node.js) + PGLite<br>Enter Postgress) + pgvector |
| Official documents | INSTALL_FOR_AGENTS.md+docs/ Directory |

Garry Tan is the author of Gbrain, not just an investor. He wrote in his 2026-04-10 push announcement:

"If you want your OpenClaw or Hermes Agent to be able to have perfect total recall of all

10,000+ markdown files, GBrain is here to help. It's exactly my OpenClaw/Hermes Agent

setup. MIT-licensed open source. Hope it helps you build your mini-AGI."

Noun Abbreviation: Hermes Agent is another article that appeared at the beginning of 2026 at the beginning of the year

Code's kind of a hit."Write back your work experience after it's over."The self-learning cycle of Gary Tan

The daily setup hangs OpenClaw and Hermes on the Gbrain to the back of the memory, so both names are listed here.

Now.

Readme also writes in plain writing."Garry's Opinionated OpenClaw/Hermes Agent Brain"– Gbrain is itself.

A source version of Garry personal Agent setup, containing 17,888 markdown page, 4,383

Personal files, 723 corporate files, 21 auto-run cron missions. This takes it and"Demo projects of research interest"Ming.

I'm sure it's different.

### Why did you show up in 2026?

Put!"markdown file as memory"Karpathy wrote about it in the first of 2025. The project in Gbrain

The value is to make this idea real + to fill out the details of the production.

- Page 9--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-55.png)

The core analogy given by Karpathy is the translation of the LLM writing memory analogy:

| Karpathy analogy | Corresponds to Gbrain |
| --- | --- |
| Source code (raw sources: PDFs, notes, texts)<br>Chapter I) | You wrote the markdown directory. |
| Binary (compiled binary:wiki) | PGLite Index maintained by Gbrain<br>references |
| Build Configuration (schema: Compiler Rules) | gbrain. yml store / key / skill configuration |
| IDE | Obsidian / VSCode / Cursor et al. markdown editor |
| Programmer. | LLM (specifically to Gramlin for Anthropic Claude) |

One of Karpathy's original words:"Obsidian is the IDE; the LLM is the programmer; the wiki is the

codebase."

Gbrain has concretized this metaphor into three things:

1. brain repo (editing face): User keeps markdown file directories with any editor, push gist

2. PGLite Index (run facet): Gbrain compile markdown into local Postgres, build vector + full text + links +

Timeline Index

3. Life cycle (maintain face): Run at regular intervals every night "dream cycle" Phase 4 (Entity extract  ⁇  Invalid reference fixation  ⁇  Redundancy merger)

⁇ Sync for landing discs) to match daily cron tasks (lint / embed /extra/ backlinks / effect, etc.), to allow

I've become more neat.

Why didn't you do it before? The engineering threshold for this idea was not low until mid-2025: local embedded Postgres.

(PGLite) mature, small embedding model (text-embeding-3-small), Claude

Code/OpenClaw and so on -- three things came into place in the second half of 2025 until early 2026, and this was the case with Gbrain.

Engineering chemicals in a time window.

- Page 10--

### It's a bloodline of thought.

The file pie is not a Gbrain idea. Several tools used by the participants each day are based on the same bloodline:

| Tools | Document pie | Relationship to Gbrain |
| --- | --- | --- |
| Karpathy LLM<br>Wiki | Personal ideaa file + Obsidian +<br>Claude MCP maintenance | The source of the idea, Karpathy, wrote it.<br>Pattern, Gbrain is one of the projects.<br>Realization |
| Claude Code<br>CLAUDE.md | Single / Multilevel (Global / Project /<br>Directory / Personal) | Light Same Source - CLAUDE.md Solve"Single<br>Session"Context, Gbrain"Cross-session<br>Cumulative" |
| OpenClaw Early<br>memory.md | Single markdown file + BM25/View mixing<br>+Memory-wiki plugin | Domestic groping - earlier than Gbrain<br>Out"memory.md"Form, but engineering<br>Depth below Gbrain |
| Cursor Rules +<br>Memories | .cursor/rules/*.md configuration + cross-session<br>Voice and memory extraction | IDE Embedded Edition - Put"Recording of rule files<br>Memory"The idea is tied to a specific editor. |
| Anthropic<br>Memory Tool | Official API file type memory (view)<br>/ Create /str_replace etc. 6 moves<br>I'll be right back. | First-party -- 6 files assigned<br>Operation verbs into SDK |

These five projects share the same simple principle: let LLM directly handle the file and allow operators to see the memory. Gbrain in his

The location in the center is..."Personal/team level, self-cussed, complete tool chain"is the fullest open source available.

### Gbrain, how do you do it? From motive to complete process.

Before talking about the mechanism, there's a key premise -- it's not SDK, it's a local brain repo + group to get Agent here.

A tool to operate on a brain. Agent does not tune add (memory) this abstract API, but does.

put_page("people/alice", content) this operation for real markdown files."The document is the source of the truth."It's...

The design brings three Gbrain features that differ from the others: (1) markdown is user-visible; (2) all operations are synchronized

reverse; (3) give history automatically to keep Agent every step of memory change.

Take the example of §1d's weekend project -- Alice blog on Saturdays, switch to Flask, come back on Sundays and ask questions -- and take down the core mechanism.

Six steps to get a clear view.

Link 1: Gbrain Workspace - File + Index Double

Gbrain is also maintaining two data sets."The document is the source of the truth."♪ Work delivered: ♪

```text
┌─ Source of truth:~/notes/(User's own markdown (Record of Notes)──────────┐
│                                                            │
│  people/         ← Personal file.                                │
│  └─ alice-wang.md, zhang.md, ...                          │
│  projects/       ← Project notes                                │
│  └─ blog-2026-w19.md, todo-2026-w20.md, ...               │
│  tech/           ← Technical deposition                                │
│  └─ rag-chunking.md, fastapi-vs-flask.md, ...             │
│                                                            │
│  Characteristics: May be Obsidian / VSCode / Cursor Open directly            │
│        Every file git commit, git diff, git revert         │
```

- Page 11--

```text
└────────────────────────────────────────────────────────────┘
↓
sync_brain AutoSync
↓
┌─ Index:~/.gbrain/brain.pglite/(PGLite Embedded Postgres)──┐
│                                                            │
│  pages Table             ← Full text + Metadata                      │
│  content_chunks Table    ← Vector after split (%2)≈ 400 token / Snippets)│
│  links Table             ← typed link(mentions / authored_by)│
│  timeline_entries Table  ← Structured Timelines                       │
│  ...                  ← v0.33.1.1 It's got dozens of watches.              │
│                                                            │
│  Characteristic: Pure client(s)WebAssembly Postgres,No, I don't. server)     │
│        You can't lose it. markdown Reconstruction (Reconstruction)gbrain init + import)    │
└────────────────────────────────────────────────────────────┘
```

Why is the file + index double? This is the essence difference between Gbrain and Letta / Mem0:

Mem0: Data only in vector bank (user is invisible, unalterable)

Letta: Data in PostgreSQL line (user is not visible)

Gbrain: Truth in markdown file, PGLite just speeds up the search index -- lost index can be found in markdown

Rebuild, lost markdown. Index is a no-show clip.

Why not search the whole text? The file system grep only matches the text string and cannot be semantic similarity.

The PGLite index allows Agent to read both the original file (get_page) and the hybrid search (query) across files - two

A path exists.

Link 2: Writing Path - Alice Talk  ⁇ Agent Operation markdown file

```text
# ─ Saturday 09:00: Alice spoke for the first time ─
# alice → "I'd like to be a blog, familiar with Python, like a simple deployment."
#
# Agent reasoning:
#   "This section contains the alice preferences (Python + simple deployment) and project status (Blog + FastAPI).
#    Write to markdown file by business dimension...
#    Personal files in people/, project files in projects/."
#
agent.tool.call("put_page",
slug="people/alice",
content="""# Alice
- Language preference:Python
- Deployment preferences: simple deployment priorities
""")
agent.tool.call("put_page",
slug="projects/blog-2026-w19",
content="""# Personal Blog Project
- Frame:FastAPI
- Deployment:Docker
""")
# Physical effects (not a single action, a streaming line):
#   1) Two .md files written ~/notes/
#   2) glit commission automatically triggered (if brain is grat repo)
```

- Page 12--

```text
#   3) sync_brain syncs content to the PGLite index:
#      - Pages Table +2 Line
#      -Content_chunks table pulls the vector.
#      -Links Table extracts entity references ("FastAPI" ♪ Tech/ fastapi etc. typed link)
# ─ Saturday: 15:00: Alice changed his mind ─
# alice → "FastAPI deployments are too complicated, Flask"
#
# Agent reasoning:
#   "Project status changed. The file pie is a direct change of the markdown file --
#    st_replace replaces FastAPI with Flask, Git diff for natural evolution.
#    No such database terminology as `UPDATE / DELETE' is required."
#
agent.tool.call("str_replace",
slug="projects/blog-2026-w19",
old="Frame: FastAPI",
new="Framework: Plask (FastAPI deployment considerations)")
# Physical effects:
#   1) markdown file changes + second git committee
#   2) guit diff display full FastAPI  ⁇  Plask evolution
#   3) Synchronize PGLite index update (old chunk invalid, new chunk library)
```

Threshold 3: Reading Paths - Alice comes back to ask questions, two search methods

Gbrain for Agent, two reading paths, press"Do you know where the page is?"Diversion:

Path A: Get_page — Agent Knows Page Location

```text
# alice → "What was the frame we finally used last time?"
#
# Agent knows the slug of the project notes, read:
content = agent.tool.call("get_page",
slug="projects/blog-2026-w19")
# Return full markdown content:
#   # Personal blog project
#   - Frame: Plask (FastAPI deployment considerations)
#   - Deployment: Docker
#
# Agent, based on this section markdown, answers directly:"You finally decided to use Flash."
# 100% accuracy - the document is the truth.
```

Path B: Fuzzy Retrieval (query, trigger hybrid search) - Agent does not know the location of the page

```text
# alice → "Which web frameworks have I studied before?"(no project name specified)
#
# Agent query asks grain to cross the notes:
results = agent.tool.call("query",
q="Which web frameworks have I studied before?",
limit=5,
no_expand=True)
#
# Gbrain's internal flow line (a query actually made four steps):
#   1) Vector recall: Query embed followed by consult_chunks table, top-kx2 by cosine similarity
```

- Page 13--

```text
#   2) BM25 recall: check the full text index of the pages table for keyword matching, top-kx2
#   3) RRF Integration: The two-way result is weighted by Reciprocal Rank Fusion
#   4) returns top-k: associated clips with projects/blog-2026-w19.md + other relevant notes
# Returns structure (chunks is a slice of the markdown file, not the entire page):
results
# [
#   {"slug": "projects/blog-2026-w19", "chunk": "# Personal blog project\n- Frame: Flask...",
"score": 0.89},
#   {"slug": "tech/fastapi-vs-flask",  "chunk": "FastAPI vs Flask Selection...",
"score": 0.81},
#   {"slug": "people/alice",           "chunk": "- Deployment preferences: simple deployment priorities",
"score": 0.42},
#   ...of the N strips
# ]
```

How to get the recall results into LLM program - Like Mem0, Gbrain doesn't take over the prompt structure, and the business side spell itself:

```text
# Spellback System Prompt
context = "\n\n".join(
f"# From {r['slug']}\n{r['chunk']}"
for r in results[:5]
)
system = f"""You're a human being. AI Assistant, access to users. brain Note.
Here are some of the notes relating to the current problem:
{context}
Please answer the questions on the basis of these notes and indicate when referring slug."""
# LLM
resp = client.chat.completions.create(
model="anthropic/claude-opus-4-6",
messages=[
{"role": "system", "content": system},
{"role": "user", "content": "Which web frameworks have I studied before?"},
],
)
```

How many strips into the program? Three core adjustable parameters:

| Parameters | Default value | Adjusting motivations |
| --- | --- | --- |
| limit | 10 | Want more / less chunk into prompt. Gbrain 's chunk average<br>400 token,limit=5 ≈ 2k token,limit=20 ≈ 8k token |
| no_expand | False<br>expansion) | Interactive scene fill True -- False will start with LLM to query<br>As 3-5 synonym queries, run the hybrid flow lines for each rewriting<br>Reassembly, call back more fully, but more than 10 times more late. |
| filters | None | Press slug prefix / typed link / timeline date range - Example<br>♪ If the flyters ♪{"slug_prefix": "projects/"} Check project pens only<br>Remember |

- Page 14--

Expansion Big Pocket: Default no_expand=False, first run must be visible no_expand=True - otherwise the cadets will

Thinks the system is dead (30 seconds + no response). This is the default preference for Gbrain"Recall rate first."Resulted — offline batch tasks

(cron class) is worth 30 more seconds for a more complete recall; cross-checking is mandatory. § 4b Watch-out elaborates on this trade-off.

Production side-to-side experience:

Interactive dialogue scene: limit=5, no_expand=True — delay 1-2 seconds, prompt occupied approximately 2k token, large enough

Most question and answer scenes

Report generation / Depth study: limit=20, no_expand=False - Offline can wait 30 seconds to call back full + LLM

More context is required for writing reports

Cross-tool integration (e. g. Claude Code MCP): limit=10, no_expand=True - Balance delay and overwhelm

For token estimation comparison: Gbrain recalls markdown chunk (about 400 tokens per piece, compared to Mem0 fact)

30-50 tokens is a large scale. This is the characteristic of the document pie -- keeping the original context vs extract short fact, before

You have a lot of information, and you have a lot of information."Fine"Use Mem0 to go"Up and down.

Text + Original Reference"With Gbrain.

Channel 4: Git Evolution Track - All actions diff can resturt

This is the design of the Gbrain and the other two, which really pulls the gap -- Agent's every step of writing memory automatically drops the guit:

```text
# I want to see it on Sunday morning."FastAPI → Flask"How did this decision evolve?
cd ~/notes
git log --oneline projects/blog-2026-w19.md
# a1b2c3d Saturday 15:00 - st_replace: FastAPI  ⁇  Flask
# e4f5g6h - put_page: Createblog-2026-w19
git diff e4f5g6h a1b2c3d projects/blog-2026-w19.md
# - Frame: FastAPI
# + Framework: Plask (FastAPI deployment considerations)
# You want to undo Agent's writing one time?
git revert a1b2c3d
gbrain sync_brain    # Sync Index to Status After Revert
```

Compare with Mem0 / Letta:

Mem0 m.add() is a black box function -- you don't know how many facts were drawn on this call LLM, why these are the ones, can you?

Withdrawal

Letta core_memory_replace changed to PostgreSQL line -- you can see the current value on the ADE web page, but you can't.

Present."When and why did this change happen?"

Gbrain: Agent Rememory = modified markdown file = guit part. The whole guit tool chain is directly available--

blame, log, diff, revert, bisect. This is a document pie."Operator visible."Promised work is done.

Session 5: dread cycle - auto-recognize every night

Gbrain has another design that is not available in two other factions - the dream cycle cycle, which allows brain to follow

_Other Organiser

```text
┌─ Every night. cron Trigger dream cycle(4 One. stage)────────────┐
│                                                     │
│  Stage 1: entity sweep                              │
│    Scan all new additions markdown,Excerpt entity (persons) / Item /      │
```

- Page 15--

```text
│    Technology / The company, update. links Table                     │
│                                                     │
│  Stage 2: fix broken citations                      │
│    Test markdown Lee. [link](slug) Whether it is invalid,       │
│    Autofix or mark dead-link                         │
│                                                     │
│  Stage 3: consolidate memory                        │
│    Use it. LLM Find semantic duplicate pages, hint merge                 │
│                                                     │
│  Stage 4: sync                                      │
│    Put all the changes on the board. + Reconstruction PGLite Index                 │
└─────────────────────────────────────────────────────┘
```

This mechanism responds to §1c limited to the forgotten issue of 4 - Gbrain does not allow the brain to become more messy, but to organize it on a regular basis.

Run in the morning, run in the brain better than on the first day. Letta 0.16+ later added sleep-time anent is similar

The idea of an OS pie is realized, but Gbrain was able to organize this cron-driving into open source engineering.

Component 6: Full list of tools

Summarize the five-point tool that Agent must have built-in tool lists (from skills/brain-

ops/SKILL.md ):

| Tools | Role | What part of the operation? |
| --- | --- | --- |
| put_page(slug, content) | Create or update a page (auto-extract)<br>Entity Link) | markdown file + Zo<br>Reference |
| str_replace(slug, old, new) | Replace old string in specified pages<br>Change to New | markdown file + Zo<br>Reference |
| get_page(slug) | Press slug to read the entire page accurately | markdown file |
| query(q, --no-expand) | hybrid retrieve ( vector + BM25)<br>+ RRF) | PGLite Index |
| search(q) | Keyword Retrieving Existing Pages | PGLite Index (only)<br>BM25) |
| get_backlinks(slug) | Find out who quoted this page. | Link tables |
| add_link(from, to, type) | manually create crosspage typed link | Link tables |
| add_timeline_entry(slug, date,<br>event) | Append date-bearing timeline entries | Timeline tables<br>_ |
| sync_brain() | Sync the markdown changes<br>PGLite Index | Index Reconstruction |

The same party - Anthropic Memoory Tool: Anthropic Official SDK exposed six document-grade verbs (view /)

Create / st_replace / insert / delete / name) as a first-party file pie - but only

Yeah."Operation File"Nothing."Maintain Index / typed link / dream cycle"High-level ability. Gbrain is engineering the same-minded approach.

Complete realization.

- Page 16--

§ 1d against the watch one by three parties.

Translating the six links back to §1d three dimensions of the table:

| §1d<br>Dimensions | Gbrain Correlation |
| --- | --- |
| Writing<br>Modalities | Link 2 visible call put_page / st_replace operation markdown file, reversible at every step |
| Storage<br>Carrier | Thread 1 Document (Truth) + PGLite Index (Accelerating) Double-written - Document is the source of truth |
| Implementation<br>Location | Full client: PGLite is WebAssemblyly Postgres, no server, docker, no local data available<br>(embedding except for calling). Change to line when team sharing is required<br>Supabese Host Postgres |

All the core mechanisms of Gbrain here have been made clear. Here's what it's not good at -- there's boundaries to the documentation.

### Border: Gbrain is not good at what?

An honest presentation of §1d of the scene that Gbrain is not good at right now."The three can live together."Conclusions

| scene | Gbrain<br>It's not suitable. | Reason |
| --- | --- | --- |
| Agent's preference for isolation for every user.<br>Memory | It's not appropriate. | Gbrain is single brain, many.<br>User isolation is the strong feature of Mem0 |
| Long Task Intersession Auto-Managing<br>(AGENT PAGE IN/out) | It's not appropriate. | Gbrain, not stateful runtime, Letta.<br>Yes. |
| Individual/team markdown knowledge base + cross<br>Note Retrieval + Visualization | That's right. | The core scene of the document pie |
| Obsidian / Logseq / Notion<br>Data needs access by Agent | That's right. | Gbrain Inline Migrate Skill One Access<br>Obsidian / Logseq / Notion / Roam |
| I don't want to expose any data to third parties. | That's right. | PGLite All Local |
| Markdown files at levels 5-100,000 and above | Critical | Consider cutting the .md when officially recommending 1000 .mds<br>Supabese Farend Postgres |

§1d has already said that the three factions are not a substitute, but a division of labour - a slightly complex Agent system that can be run by the Gbrain simultaneously.

Team Knowledge, Mem0 management user preferences, Letta Long Runtime. This section explains the boundaries of Gbrain in order to

When you let the class choose a model"Use the right places."Not..."With the strongest.".

### Summary

At the heart of Gbrain is the word: the Markdown document is the source of the truth.

The engineering consequences of this sentence are:

Writing mode = page-level inflection (Gbrain 8 brain-ops/ Memory Tool 6 verbs), synchronized, enabled

Read, reversible.

<! - Page 17 >

Storage carrier = file + PGLite index double-written, file lost from index not returned

Execute Location = Pure Client, PGLite compile Postgres into WebAssetbly

= Karpathy LLM Wiki / Claude Code CLAUDE.md / OpenClaw Early Memory.md

Default preference = recall rate priority (at the cost of 30 seconds delay) and interactive scenes must --no-expand

§4b puts this design on the ground - once after §4b §4b §3 §4b §3 §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §4b §2 §4b §4b

You'll have a 225 / 713 chunk / 76 MB / completely offline local brain. § 4c shows the students again.

The actual effects of the hybrid search + admin UI knowledge map visualization.

## § 4b exercise: load + gbrain init + import 225 markdown
Notes

Gbrain's installed path is significantly different from Mem0 and Letta - it's not Python pip install or Docker

Docker compose up, instead of bun (JavaScript/ TypeScript Runtime)+git cline.

Put!"cline repository poaching poaching initial local plain import 225 real notes generating embedding"Five steps forward.

Finally see a local knowledge base that can be retrieved by hybrid in ~/.gbrain/brain.pglite.

This section uses the version of Gbrain v. 0.33.1.1 (Phaase 2). All the Gbrain presentations in this class are used as this version.

Yes; Gbrain weekly hierarchies, the latest edition may differ slightly from the output, but the installed path of this section (git line + bun)

link) is the only currently recommended method.

### Step 0: Pre-environmental inspection

Gbrain is operating on three items: Bun runtime ( ⁇  1.3), Git, a pair of LLM/Embeding API Key. Participants start

Please verify this one by one.

bun runtime

bun is a JavaScript/TypeScript runtime from oven-sh/bun, located in Node.js"Accelerated Alternatives".

The core reason for Gbrain choosing a bun instead of npm/pnpm is faster reliance on resolution (Gbrain's bun install 280)

A package can be completed within 400 ms. The first contact with a participant is not nervous -- this section uses only package + two commands from a soft chain.

It's the same thing as the npm.

If you haven't played a bun, one line of orders is done:

```text
curl -fsSL https://bun.sh/install | bash
export PATH="$HOME/.bun/bin:$PATH"
```

The command needs access to bun.sh. If the site is unavailable, check your network settings before continuing.

You can walk npm install-g bun (provided there is node.js).

Node.js (optional but recommended)

Bun can run independently of Node.js, but part of the Gbrain tool chain (e. gbrain service build)

It falls back to Node.js. It's recommended Node.js  ⁇ 20.

- Page 18---

git

Gbrain can only be installed by guit code -- then explain why. Git-version of any gill 2.30 is sufficient.

OPENAI_API_KEY

Gbrain default embeding program is OpenAI's text-embeding-3-large (3072 D), lighter than this class

The text-embedding-3-small (1536-D, aligned with Mem0/Letta). Either one of these needs to be valid.

OpenAI API Key - The real call will be made during the execution of gbrain embed-stale.

Caution

The OPENAI_API_KEY of the shell environment variable may not be compatible with .creditinals.yaml. If followed gbrain

Incorp API Key prepared, cross-referenced:

```text
echo "End of env{OPENAI_API_KEY: -4}"
python3 -c "import yaml; print('File End 4:',
yaml.safe_load(open('~/...credentials.yaml'))['api_keys']['openai']['key']
[-4:])"
```

The key in the end 4 bits does not match is an old version and needs to be re-exported.

When four are ready, the following commands are verified once in operation:

```text
bun --version
node --version
git --version
echo "OPENAI_API_KEY=${OPENAI_API_KEY:0:7}...[Set]"
```

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-56.png)

Four-line output corresponds to bun 1.3.11, Node v24, Git 2.50, OpenAI Key set (precedented to dissensitisation seven).

The small difference in the version number is normal — without prejudice to subsequent steps.

### Step 1: Cloning source + Load dependence

Gbrain Repository Address: Github.com/garrytan/gbrain. Garry Tan is the current CEO of Y Combinator, and Gbrain is

His personal engineering version of Agent setup - this identity background is discussed in the § 4a concept class, and here we start with how to fit it.

Why can't we use the bun install-g?

The REDME of Gbrain gave a strong warning in the loading section:

Do NOT use bun install -g github:garrytan/gbrain . Bun blocks the top-level postinstall

hook on global installs, so schema migrations never run and the CLI aborts with Aborted()

when it opens PGLite.

- Page 19---

Translator: Bun will skip postinstall hooks in global installation mode, resulting in the Gbrain database schema moving scripts without

Law runs, and CLI opens the PGLite database for the first time and crashes directly. The Gbrain team's tracking issue is #218.

The correct load path is the line before the bun link:

```text
# Step 1.1 - clone source to ~/gbrain
git clone https://github.com/garrytan/gbrain.git ~/gbrain
cd ~/gbrain
# Step 1.2 - Lock v. 0.33.1.1 version (all presentations in this class are based on this version)
git checkout 182a144   # This group corresponds to the package.json version field "0.33.1.1"
# Step 1.3 — Bun Load Dependence + Global Soft Chain
bun install
bun link
# Step 1.4 — Validation Installer
gbrain --version
```

Note: Git checkout 182a144 in position "version": "0.33.1.1" Specific

Committee SHA. It should be noted that no GitHub release tag(releases) pages are published in the current warehouse of Gbrain

Currently empty), 0.33.1.1 is only recorded as npm version number in package.json. Gbrain mainline development rhythm

Quick, the new version will be pushed at any time. All presentations in this class are based on the code and command form of this group, which is recommended by participants when they reset.

Checkout comes here and starts again. You can use it and follow the main line.

The end-out after the four steps is done is roughly as follows:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-57.png)

I saw it. I saw it. "no changes" It's because local caches are already in place -- the first run will see a download log of 280 packages.

bun link to bring the ~/gbrain repository's executive portal (src/ cli.ts) to

~.bun/ bin/gbrain, so that gbrain commands can be called directly in any directory. Finally gbrain-version output

0.33.1.1 Demonstrating success of the chain.

### Step 2: Configure API Key

Gbrain reads LLM/ Embeding vouchers from environmental variables. This section sets at least one - OPENAI_API_KEY:

`export OPENAI_API_KEY="sk-proj-..."`

If the participant has an ANTHROPIC_API_KEY, he can also set up the --Gbrain default chat/expansion model

Anthropic Claude (claude-sonnet-4-6/ claude-haiku-4-5-20251001), with an Anthropic key

Query quality better. No, Anthropic key doesn't affect the rigging, but follow-up query expansion -- this section won't work.

Here.

⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇  20  ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇

For DeepSeek: Gbrain 0.33.1.1 with full DeepSeek recide

(src/core/ai/recipes/deepseek.ts) can cut the chat/expansion to deepseek:deepseek-

Chat. But DeepSeek does not have embedding models, so --embeding-Model still needs to go OpenAI or

Qwen DashScope. Full DeepSeek + Qwen NPC is given in §4d speedsheet and this section is most used

The direct OpenAI path completes the installation.

Write the report into ~/.zshrc or ~/.bashrc and remember the source and avoid the next triminal having to move manually

export.

### Step 3: gbrain init create local brain

Two things to do with Gbrain's init command - create a local PGLite database (inline Postgres, no server)+Application

schema migration (with 54 schema versions and initial init completion of 50 migrations).

Full command line:

```text
gbrain init \
--embedding-model openai:text-embedding-3-small \
--embedding-dimensions 1536
```

The roles of two flag:

--embedding-model openai: text-embeding-3-small --specify the small size of OpenAI

Embedding model. If you do not specify, you will follow the default text-embeding-3-large (3072 D, double the occupancy of the vector).

--embedding-dimensions 1536 — Locking vector dimensions. This first init cannot be changed after: in the PGLite table

Center_chunks.embeding column is vector (1536) and subsequent dimensions must be re-init(v0.28.5) large

The sound is wrong, not silently cut, but a pedal made from a pedal that has been stepped on).

Output length approximately 100 rows, in two segments: Skill installation proposal (first init will recommend 9 skills to let angent take over brain maintenance, detailed

See §4d) + schema migration log (50 migration article by article ok) + final brain status:

- Page 21--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-58.png)

Watch the four lines:

| Output | Meaning |
| --- | --- |
| Embedding: openai:text-embedding-3-small<br>(1536d) | Embedding Model and Dimensions Locked |
| 50 migration(s) applied | Schema v1  ⁇  v54 One-time migration complete |
| Brain ready at<br>/Users/hsail/.gbrain/brain.pglite | Database landing position -- this is Gbrain<br>It's..."The source of the truth." |
| Skills: 42 loaded | V0.33.1.1 Loaded skill numbers (quick check table § 4d)<br>I'll talk more about it. |

Init will also print a list (book-mirror, article-environment, stonegic-) of Recommended Skills

Reading and waiting for 9 flagship skills) and hinting at gbrain skillpack installation --all. This section is installed

Demonstration, without any skill-keeping clean enough to follow up the process of importing notes.

Watch-out: There's a line at the top of the output [ai.gateway] recipe "google" declares an embedding

Touchpoint without max_batch_tokens Warning -- This is within the Google Gemini embedding formula

The Department of Public Prosecutions, which has nothing to do with OpenAI's path, can be ignored. This type of internal warning sometimes comes up when the Gbrain chords.

See not to be treated as a blunder.

- Page 22--

### Step 4: Import 225 markdown notes

Here, local brain is ready but empty. Next, the 225 markdown notes are ready to be fed directly.

Go--Gbrain's design philosophy is..."It's the truth.", so the process of iport is essentially to markdown text on disk

Read in the PGLite database + cut chunk + backstage step to generate embedding.

The course has already been prepared 225 markdown notes covering three junior Python programs for the client service Agent

The real work scene of the staff (Alice/Bob/Carol): technical notes 110, workbook 60, reading notes 30, people

15 files, 10 project records. Participants do not need to generate their own -- experiments/data-

gen/output/gbrain/ Direct.

This course is completed from the warehouse line, copying this directory to the machine (approximately 850 KB). The following hypothetical notes are already ~/notes/:

```text
# Step 4.1 – Confirm 225 documents in position
ls -d ~/notes/*/                  # 5 subdirectories
find ~/notes -name "*.md" | wc -l # 225
# Step 4.2 - Import (without generating embedding, in two steps, more visible)
gbrain import ~/notes/ --no-embed
```

--no-embed logo tells gbrain to do only"Read files + library + cut chunk", skip EMbeding call. This step is not required

API key, no consumption token, done in 2 seconds:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-59.png)

Gbrain's Import process is in two stages:

| Phase | Meaning | Output |
| --- | --- | --- |
| import.collect_files | Recursive Scan Directory, filter by markdown policy | files=225 |
| import.files | File-by-document parsing file<br>YAML metadata that are initially wrapped in three --<br>Head, often used to write phrases for title/tags/ type) + cut<br>chunk + enter PGLite | 225 pages<br>imported, 713<br>chunks created |

225 markdown files are cut to 713 chunk-Gbrain by default semantic split by paragraph + title, so single files are flat

~3 chunk, roughly the length of the notes.

- Page 23--

Step 4.3 - Generate embedding

Generates a vector index next. --stale sign allows gbrain to process only"Not yet embedding chunk"- I can run again.

`gbrain embed --stale`

This step will actually call OpenAI Embeding API (each chunk watch request, which can be sent in bulk). Page 225/

713 chunk is done in about 10 seconds. Then run a gbrain stats to see the drop-down state:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-60.png)

Read the key figures of this screenshot:

| Indicators | Value | Annotations |
| --- | --- | --- |
| Pages | 225 | Number of entries in the library, consistent with the number of disk files |
| Chunks | 713 | Retrievable segments after split |
| Embedded | 713 | chunk of generated vectors (equal to<br>Chunks, indicate 100% complete) |
| Tags | 20 | Aggregated from frontmatmatter tags: fields<br>Number of Tabs |
| By type | tech 100 / work 60 / reading 21 /<br>concept 19 / people 15 / projects 10 | Press markdown frontmatter type:<br>Field Classification |
| brain.pglite<br>Volume | 76 MB | Original + chunk + 1536D<br>Local Postgres files for embedding |

- Page 24--

About the difference between By type and disk directory: gbrain read type: fields in front matter first when importing, instead of

Catalogue name. So the tech/ directory contains 110 files, of which 10 frontmatter wrote type: consept, eventually

List of directories is the source of the truth, type field is

Gbrain's secondary classification - in case of inconsistency, type.

To this local brain load + data import complete. ~/.gbrain/brain.pglite This 76M file is all of Gbrain

Memory -- completely local, zero servicer. Students turn off the triminal and turn on the next day.

The plate.

### Step 5: Validation and Summary

At this point, the gbrain is already a local knowledge base that can be retrieved by hybrid. The simplest line of validation:

`gbrain query "Alice Yeah. RAG chunking What have you tried?" --no-expand`

Why do you have to add --no-expand? Gbrain default Query access -- the LLM is called first (default Anthropic)

Claude Haiku has rewritten the query into several semantic symmetrical inquiries to retrace it with a higher recall rate but a delay of up to 30 seconds from 1-2 seconds.

All Gbrain query presentations in this class are mandatory --no-expand, otherwise the participants think the system is stuck. Expansion trade-offs are in the

§ 4c details.

Caution

If Query Return "No results found" But you confirmed that data was imported: 80% of the embedded service silence failed.

(OPENAI_API_KEY failed/ balance insufficient/ network stopped). Gbrain 's current version (0.33.1.1) is embedding

Endpoints retreat silently when they are not available - queries do not miss, but all vector recall returns empty, with the final result being empty.

Step:

```text
# 1) Directly hit OpenAI embeding endpoint validation
curl https://api.openai.com/v1/embeddings \
-H "Authorization: Bearer $OPENAI_API_KEY" \
-H "Content-Type: application/json" \
-d '{"model":"text-embedding-3-small","input":"test"}'
# 2) See if Gbrain's .env points to expired Key
grep OPENAI_API_KEY .env
# 3) Key must be repaired with an iport data (old embedding did not generate pglite)
bun gbrain import courses/agent-memory-public-class/experiments/data-
gen/output/gbrain/
```

If you fix it, run the gbrain query. This silent failure is common on the Gramrain 0.33.x, and the community is already being followed.

Once the order is actually executed, it will be taken from 225 notes across the file -- Alice's profile, sales knowledge, Agent.

. The chunking experiment log, long document RAG project notes return in mixed order by hybrid score (BM25+ vector similarity).

This section only accepts and accepts"Load + import chain running from top to tail"— Commands are not misreported, and a list of non-empty results is valid. Retrieving results is true

§ 4c"Keyword Search vs hybrid"Compare screenshot (07-search-vs-query) and multiple queries

The directory recalls the centralized presentation in the screenshot (09-multi-query) and this section is no longer separately attached.

Summary of this section

The difference between the Gbrain installed path and Mem0 and Letta is clear:

- Page 25--

| Item | Load command | Data Dropboard Location | Volume |
| --- | --- | --- | --- |
| Mem0 | pip install mem0ai | in-memoory (default) or Qdrant | Depends on configuration |
| Letta | docker compose up<br>(with pgvector) | docker volume<br>letta_letta_db_data | Depends on docker.<br>pull |
| GBrain | git clone + bun link<br>+ gbrain init<br>+ gbrain init | ~/.gbrain/brain.pglite<br>Documentation | 76 MB / 225<br>Remember / 713 chunk |

Gbrain embeds all memory with a single file, Postgres -- this is it."The document is the source of the truth."The extension of philosophy:

Brain itself is a copyable, back-upable, versionable document. The next section § 4c drags 225 notes into a specific scene.

hybrid retrieves the actual effects of + admin UI.

### Watch-out: real production pits that must be known after running through

§ 4a mentioned in the last paragraph"The details of the deployment and the actual production pit are placed in § 4b, running through hello world, and then we'll talk about it."- Now it's time to talk about them.

The next big pit with a couple of quick checks is what § 4b has to be read before pushing the environment to production.

Large pit: query exit default meeting card over 30 seconds

The hybrid search for Gbrain = vector recall + BM25 recall + RRF integration + optional Query export. Query

That's how it works.

```text
You enter:"Alice, what's the attempt on RAG chunking?"
↓
GBrain Tranquility LLM Change the query to a number of semantic symmetric queries:
→ "Alice's RAG Chunking Experiment"
→ "Alice's discussion about the chunking strategy"
→ "Alice mentioned the document split method"
↓
Run every rewritten query. hybrid Search
↓
Eventually. RRF Combining all results
```

The effect is to recall the whole thing. The cost is to delay from 1 to 2 seconds to more than 30 seconds -- because it's extra.

Querying LLM to make Query Rewriting.

At 225 notes scale:

| Mode | Command | Actual delay |
| --- | --- | --- |
| Default (open access) | gbrain query "..." | More than 30 seconds |
| Close Expansion | gbrain query "..." --no-expand | 1-2 seconds |

Teaching: Query expansion is typical"Recall rate x Delay"Project trade-offs - off-line batch tasks (cron class) values

It takes 30 seconds for a more complete recall; interactive queries must be turned off. This is not bug, it's the default preference of Gbrain ("Quality

Priority"This course runs --no-expand, which is a different choice than Mem0 / Letta.

§ 4c Trainees can see the results in 1-2 seconds directly when they're searching for the truth - without this watch-out, the trainees think the system is stuck.

- Page 26---

Install and run speed check (processed by phenomenon cause)

| phenomena | Reason | Processing |
| --- | --- | --- |
| bun install report Aborted() or<br>Schema migration abnormal | Use the bun install-g<br>Gythub:... global installation | Delete the reset. Let's go.<br>+bun link local path<br>git clone |
| Incorporation.<br>API key provided | Shell Environment Variables<br>OPENAI_API_KEY is the old version. | Last 4 bits to the document, heavy<br>New Export Overwrite |
| API key provided |  |  |
| Want to change embedding dimensions (e.g. 1536)<br>→ 3072) | PGLite vector column lock to death dimension | Delete ~/.gbrain/ Restart<br>Init, cannot switch online |
| After Import, embedded < chunks | Embedding Call Failed<br>(Network / quata) | - gbrain embed--<br>Wait and see, stale. |
| Google embedding warning on load<br>max_batch_tokens | Internal recide warning, with<br>OpenAI path not relevant | Ignored, without prejudice |

## § 4c case: cross 225 notes hybrid search + admin UI monitoring

§ 4b Locally installed brain is just an empty shell with 225 pages markdown + 713 chunk -- a participant can verify it only by searching.

It's..."It really worked."This section really uses this brain in three stages:

1. White Box Validation: Original Disk vs Gbrain Reads, Proves"markdown is memory"It's not propaganda.

2. Effect comparison: gbrain search) vs hybrid search (gbrain query --no-expand) is equal

Gaps in sample issues

3. Integrated portal: gbrain service-http start MCP (Model Context Protocol, Anthropic)

Angent UI to harmonize access to external tools/data sources)server + admin UI to expose this brain to Claude Code/

Cursor / OpenClaw

Last time, use a watch to put gbrain in"Three treatments of the same sentence"Positions in the control - mats for § 5a on the receiving line.

### Presentation scene

225 notes."Master."It's a junior Python engineer at Alice-Arithony Laboratory."Marketing Knowledge"Item

Aim. These notes come from her real work for most of the year:

| Subdirectories | Content Form | Number |
| --- | --- | --- |
| tech/ | RAG chunking experiment, reranker selection, long document processing | 110 |
| work/ | Proceedings of the review, needs assessment, decision-making records | 60 |
| reading/ | Paper reading notes, blog digests | 30 |
| people/ | Co-worker ' s files: Round, Dalau, Li, Huang, Zhang, etc. | 15 |
| projects/ | Project Implementation Log | 10 |

After the students introduced the note to Gbrain, it was the same way that Agent took over Alice."Work memory.". Here's what we're going to verify:

Agent can be found, read and used as a notebook.

- Page 27--

### Stage 1: White Box Validation - Markdown Original vs Gbrain

Gbrain design claims"The markdown file is the truth."This means the notes on the class cat disk, and gbrain.

get the page from the database should be almost identical. The following section is directly authenticating:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-61.png)

Watching three things on this screenshot:

| Dimensions | Disk cat | GBrain gbrain get | Variance |
| --- | --- | --- | --- |
| frontmatter | # Title in type<br>Before | type, first in line.<br>created | Field sequenced, missing<br>Field Auto-Add |
| Markdown Text | Fully reserved | Fully reserved | No variance |
| Chinese / Emoticon Symbols / Generations<br>Blocks | As is. | As is. | No variance |

It's the nature of the document pie and the auto butler pie: Mem0 will make"My name is Alice Wang, and it's Ali Baba Python Project.

Division"Draw into English "User's name is Alice Wang and she is a Python engineer at

Alibaba" - What you see is LLM's refined secondary product. Gbrain doesn't do this, you write what it holds. The price is...

When you search, you have to face the words, abbreviations, errors in the original text; the gain is that you can open it at any time.md to see the whole of the context.

Real memory.

- Page 28---

### Stage 2: Effect Comparison - Keyword Search vs hybrid Retrieving

There are two ways to search for the same question:

Keyword Search "Words" - Only PostgreSQL tsvector matches

Noodles

Hybrid Retrieval gbrain query "Question." --no-expand - Vector recall + BM25 (classic text search score)

Algorithm) Recall + RRF Sorting

The question is in different forms -- the keyword search requires you to know which word is in the target; the hybrid search allows you to describe only intent.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-62.png)

Key points:

| Item | Keyword Search | Hybrid Retrieval |
| --- | --- | --- |
| You can ask.<br>Problem | "LangGraph's too heavy." — We have to know the words. | "I'm least satisfied with what framework." - But...<br>To say only intent. |
| Call back.<br>top1 | Work/037-agent mail-writing review (accidentally)<br>Come on."LangGraph"_Other Organiser | People/007 -- round rag evaluation test (real)<br>International"The most annoying one is LangGraph."That part. |
| It's a hit.<br>Organisation | The 4-- the one that didn't find the real tumble. | Zilong, straight to the hit."The worst part is LangGraph, that...<br>Layer Agent Memory" |
| Delay | < 1 sec | About 1.5 seconds (inclusive of OpenAI embedding API)<br>Call) |

This is RAG. Retriev-Augmented General, Retrieval.

LLM trade-offs for retrieving)/memory -- keyword search fast but retrieving weak, semantic search slow but retrieving valid. The hybrid model for Gbrain

It runs two ways at a time, and it merges with RRF, and it folds the two.

Why hybrid retrieve 1.5 seconds is reasonable: embeding API calls about 300 ms + PGLite vector calculation of about 400 ms

+ BM25 Call back about 200 ms + RRF sort about 100 ms + network/ sequenced about 500 ms. Compare the Mem0 default configuration

v95 Delayed 17 seconds (from the paper arXiv 250419413), 1.5 seconds is already the highest of this scale.

The same team, Brian, can be recalled from a variety of angles.

In order to convince the students it wasn't."I picked a sample.", the following two completely different queries about the same brain:

- Page 29--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-63.png)

Two observations:

Returns across directories - people/, tech/, reading/, work/ multiple directories are ranked to top 10, prove

hybrid search does not limit recall to a certain category. Alice's notes"Knowledge mapping"It's hidden in the contents.

The same person has multiple angles, like Cha."Tool Chain Selection"When the main power of the model of Liuqwen-vl appears twice (the same)

The different chunk, the corresponding"Pragmatic style"and"qwen-vl deployment details"Two angles.

That's §1d. Three parties against the table, Gbrain. "Storage carrier = markdown file + vector index"Realization at the level of use -

You can use keywords, words, names of people, project names, and look at them from any angle, as long as they appear in the original.

### Stage 3: Integrated Entry - gbrain service - http exposed brain to MCP
server

The last piece of Gbrain is MCP servicer + admin UI, which recalls the agreement made by MCP-Anthropic at the end of 2024, which was signed by the government of Zambia.

Allows Claude Code / Cursor / OpenClaw such as an agentic CLI (a command line tool with the ability of ant)

Call external capabilities in a uniform way. Gbrain gbrain service --http-port 3131 after startup, equals this local

Brain packed into a MCP server -- any MCP compatible Agent could be connected to your 225 notes as a workbook.

Memory.

Step 3.1 Start server

`gbrain serve --http --port 3131`

Post-start terminal printing a banner with three key URLs and a one-time dmin token:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-64.png)

- Page 30---

| Fields | Use |
| --- | --- |
| Admin:<br>http://localhost:3131/admin | Manage interfaces, behind this section, for screenshots |
| MCP: http://localhost:3131/mcp | MCP endpoint for Claude Code/Cursor access, required<br>OAuth 2.1 (Open Authorization Agreement, Version 2.1, for third party Agent<br>Secure access token) or API key |
| Health:<br>http://localhost:3131/health | Health check-ups, anonymous access |
| http://localhost:3131/health |  |
| Admin Token (64 characters hex) | One-time bootstrap token to generate magic-link login<br>admin UI |

Important: admin token is regenerated every time a gbrain service is restarted, only valid for this process.

Token is dissensitized -- participants are only looking in their own machines when they're actually working, do not send to chat groups or paste to any online workers

Set. This is the security design introduced by Gbrain v0.26+ to avoid long-term token leaks being misused.

Step 3.2 Login admin UI

Open Browser Access http://localhost:3131/admin _ will see the login entrance. Paste the admin in the banner

Token, click on login, cookies will drop to the local browser, jump to dashboard:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-65.png)

Dashboard Navigator: Dashboard / Agents / Request Log - This is the complete of v0.331.1 admin UI

Menu. This is not a knowledge spectroscopy browser, not a note editor -- it's a traffic monitor view for brain as a MCP service provider, along with

Set of external Agent accesses such as Claude Code.

The old file sometimes describes Gbrain admin UI as"Visualization of knowledge maps"It's an early version.

This is not available in v. 0.33.1.1. To visualize the knowledge map, the current path is CLI.

(gbrain graph <slug> --depth 2) or write your own script reading PGLite's list of klinks.

Intermediate area:

- Page 31---

Three data cards in the first half: Connected Ages (number of parties connected online with Oouth)/ Requests

Today / Active Tokens

Second half of LIVE ACTIVITY: real time SSE (Server-Sent Events, service one-way HTTP long connection)

. Aggent call stream

Top-right Token Health Panel: Expiring Soon (token numbers due to expire) and Error Rate ( most recent request error)

This is the health of the brain service. The screenshot shows that Error Rate is 66.7%, which was deliberately misdirected in this section's presentation.

MCP method name--Error Rate < 5% under the upline scenario is normal.

Step 3.3 Ages page: managing the plain access point

The trainee's gonna have an external agent, and he's gonna have to give it to him on the Ages page.

Send an API Key or register an OAuth Clinic:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-66.png)

The video shows four common accessers:

| Name | Type | Scopes | Status | Requests | Last<br>used |
| --- | --- | --- | --- | --- | --- |
| openclaw-mcp | API<br>Key | read / write /<br>admin | active | 1/1 | just now |
| cursor-mcp-demo | API<br>Key | read / write /<br>admin | active | 4/4 | just now |
| claude-code-mcp | API<br>Key | read / write /<br>admin | active | 4/4 | just now |
| claude-code-<br>demo | API<br>Key | read / write /<br>admin | active | 0/0 | Never |
| demo |  |  |  |  |  |

- Page 32--

Click on the top right corner + API Key bullet window inputName + TTL (life cycle seconds) to generate one

gbrain_xxx... form token, write it to the MCP profile for Agent (e. g. Claude Code)

~ .claude.json) can access it. + Oouth Clinic is for Agent, which uses the OAuth 2.1 standard process --

More than API Key refreshs token, limits direct URI, size of fine particles. These capabilities are not configured in either way.

Within the scope of this section, § 4d fast-track tables are given to the pointer.

Step 3.4 Request Log: Every Agent Call"Video playback."

Click to open the Request Log page -- this is the admin UI most pedagogical piece:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-67.png)

Each line shows:

TEME - How many seconds ago?

AGENT - Which registered angent initiated (click to jump to the relevant Agents page details)

OPERATION - MCP method names, e. g. ols/list, query, get_page

PARAMS - Summary of Number of Parameters

LATENCY - Service-end processing time (ms)

STATUS — access / error, error can light up the details of the message

6 lines in front of the screenshot are query operations + error -- this is the mark of the MCP signature that was wrong at the time of the demonstration and left to the participants.

Positive material: admin UI to make any call error visible at first sight and to locate exactly which angent is trying to find out which second it's going to be.

Is that what you need to see when the production environment is online?

Teaching meaning: Many Agent developers have suffered a loss."My RAG/Memory system doesn't seem to work, but it's the Agent end.

Is there a problem with the wrong transfer or with the back-end search itself?"– Gbrain's admin UI uses every call to make contact (method name,

Parameters, delay, result) are all played on an interface, which is equivalent to the APM (Application) that you have with your memory in the chain of call.

Application Monitoring - a service-end commonly used category of observational tools).

- Page 33--

### "Three treatments of the same sentence"_Other Organiser

§1d has given a preliminary indication of how the three factions will deal with the same sentence."My name is Alice Wang, and I'm Ali Baba Python Engineer."Here.

Gbrain has a physical pattern, and a complete comparison of the three groups is presented at the § 5a close.

| Item | Gbrain Processing |
| --- | --- |
| carrier form | ~/notes/people/alice-self-intro.md A markdown file |
| frontmatter | type: people + title: Alice Wang + created: 2026-05-XX |
| Text | The original sentence remains complete:"My name is Alice Wang, and I'm Ali Baba Python Engineer." |
| Extra processing | Cut to 1 chunk + 1 1536-dimensional vector + index to center_chunks table |
| Back on query | Word by word, context (no dehydration, no translation, no summary) |

Compare Mem0 (Central English fact) and Letta (writing human working context block by anent), Gbrain

♪ And the way I'm dealing with it ♪"Original"- The difference between what's written by the user.

Portability: Export is ~/notes/ This directory, which can be gleaned, tortured to colleagues, and can be used directly in the replacement of tools

⁇  Readability: Any editor can see without SDK

⁇  Debugable: When the bug is retrieved, it is not possible to find the bug."Is that the right memory?"Just open the file.

Retrieval costs: Transcript errors in the original text, words, abbreviations are not automatically purged, hybrid search capabilities are required

Storage cost: Original + vector index"Double"2-3 times the size of a pure fact library (225 notes  ⁇  76 MB)

pglite)

There's no optimal solution, only the best match below the track-off. Gbrain's trade-off is - priority white box, priority portable,

Bury."Original requires hybrid search rescue"§ 5a combines the three-party track-off tables so that participants can

It's based on your own scene."Who should I pick?"The judgment.

### Summary and next section

After this section is over, the gbrain on the hands of the participants is no longer an empty shell at the loading stage. Full power closed loop:

```text
1. Write Notes (Any) markdown Editor)
↓
2. gbrain import → gbrain embed --stale(225 → 713 chunk → 1536 Vector)
↓
3a. CLI Query:gbrain query "..." --no-expand(For the students themselves)
3b. MCP Integration:gbrain serve --http → Claude Code / Cursor / OpenClaw Remote access
↓
4. Follow-up maintenance:gbrain sync --watch(Listening ~/notes Directory changes incrementally synchronized)
or gbrain cron Autorun lint / consolidate / embed / orphans / purge
```

§4d More functionality (34 skill complete list / 14 embedding provider matching configuration / MCP access to Claude Code

Specific JSON / Configuration Scanning) to make a quick check. § 5a places the Mem0 / Letta / Gbrain three pies that were learned today on the same page"The same

Three treatments in one sentence."Full binding in comparison.

- Page 34---

## §4d Gbrain Quick Check: skills, AI program, MCP access, configuration
Item

§4a–§4c ends three things at the heart of Gbrain.

Not carried out but the contents of the participants' daily and regular sessions were collated into a quick-check list - by"I'm looking for X now."From a point of view.

The fast-track table covers the facts measured in v. 0.33.1.1. Gbrain has a high frequency of main line development (committee rhythm) about 1 per week

Minor version) command signing and configuration fields may be fine-tuned. Any inconsistency is exported as gbrain-help + repository

INSTALL_FOR_AGENTS.md is the standard.

### 35 built-in Skill (gbrain skillpack list)

- Gbrain, built in. - Skill, yes."How does Agent use this brain"Workstream script - Markdown exists

~/gbrain/skills/<skill-name>/SKILL.md, Agent puts RESOLVER.md (Gbrain under ~/.claude/

The generated entry index file, which lists all skill names + uses) will automatically select the corresponding skill run after reading the context.

Not every one of them is needed, just one to three by business scene.

cd ~/gbrain & gbrain skillpack list 35 skills by purpose

| Category | Skills | Use of a sentence |
| --- | --- | --- |
| Ingest class (number)<br>Photo by Flickr user @brain | archive-crawler , ingest , idea-<br>ingest , media-ingest , meeting-<br>ingestion , voice-note-ingest , <br>webhook-transforms | External material (mails, emails)<br>Dropbox, podcasts, minutes of meetings<br>♪ Sound, voice memos ♪<br>brain |
| Enrich class (filled)<br>actual entry) | enrich , article-enrichment , <br>citation-fixer , cross-modal-review | Number of binary entries for the brain already available<br>According to, modified references, cross-model verification |
| Search Class (Check)<br>Question | query , perplexity-research , signal-<br>detector , data-research | hybrid Retrieval, supplement web<br>Research, signal detection. |
| Reading Class<br>(Deep reading) | Book-mirror (flagship skill), slategic-<br>reading , concept-synthesis | Recapitulation of the whole book, single-copy focus<br>Reading, conceptual convergence |
| Organisation<br>(Communication) | brain-ops , maintain , skillpack-<br>check , testing | Health check-ups, clean-up, skill-out<br>Inspection |
| Reporting Classes<br>(outputs) | reports , briefing , daily-task-prep , <br>daily-task-manager , functional-area-<br>resolver | Daily newspapers, bulletins, by functional area<br>By |
| Identity Category<br>(personalized) | soul-audit | Calibration of angent personality and brain<br>Consistency of master values |
| Agent / Cron /<br>Tools | minion-orchestrator , cron-<br>scheduler , repo-architecture , skill-<br>creator , skillify | Multi-minion Organization, Timing<br>Job, New Skill Create |
| Academics and awards | academic-verify , brain-pdf | Thesis goes back to Raw Data,<br>Bright Page Rendering High Quality<br>PDF |

- Page 35---

On the number: 45 subdirectories (including 6 markdown rules/conventions) under warehouse skills/ catalogues,

gbrain skillpack list output 35 actually installed skill packages, printed on CLI startup "Skills: 42

loaded"– Three figures from"Number of directories vs skill packages vs run-time registrations", there's no right/mistake.

This section is based on 35 of the gbrain skillpack list (this is the object of the actual operation of the skillpack installation command).

Install

gbrain init defaults not to install any skills, keeping the brain clean. Trainees install as required:

```text
gbrain skillpack install --all                # First-click installation of 35 all
gbrain skillpack install book-mirror          # Install individual
gbrain skillpack list                         # Look at the list (included/unequipped)
gbrain skillpack check                        # Verify whether the installed skill dependency is complete
```

Skill installed to ~/.claude/skills/<skill-name>/ Directory, Claude Code automatically loads on startup. Other

CLI (Cursor, OpenClaw) skill paths are different - docs for checking matching tools.

### 14 AI Profider Recipe (Gbrain v0.33.1.1)

With Gbrain."recipe"Conceptually abstract LLM manufacturer configuration - each recipe defines endpoint URL, auth approach, supported

Touchpoint (embeding / chat / expansion). v0.33.1.1 Embedded 14 recipes, classified by Touchpoint:

| Provider | Recipe ID | Embedding | Chat | Default base URL | Auth env |
| --- | --- | --- | --- | --- | --- |
| OpenAI | openai | ✅ text-<br>embedding-3-<br>large/small/ada-<br>002 | ✅ gpt-4o /<br>o1 series | api.openai.com/v1 | OPENAI_API_KEY |
| Anthropic | anthropic | — | ✅ Claude<br>Sonnet 4.6<br>/ Haiku 4.5<br>/ Opus | api.anthropic.com | ANTHROPIC_API_KEY |
| Azure<br>OpenAI | azure-openai | ✅ | — | Custom | AZURE_OPENAI_API_KEY |
| DeepSeek | deepseek | — | ✅<br>deepseek-<br>chat /<br>deepseek-<br>reasoner<br>(Note 1) | api.deepseek.com/v1 | DEEPSEEK_API_KEY |
| Google | google | ✅ | ✅ Gemini | generativelanguage.googleapis.com | GOOGLE_API_KEY |
| Groq | groq | — | ✅ Llama-3<br>/ Mixtral | api.groq.com/openai/v1 | GROQ_API_KEY |
| MiniMax | minimax | ✅ | — | Custom | MINIMAX_API_KEY |
| Together | together | — | ✅ | api.together.xyz/v1 | TOGETHER_API_KEY |
| Voyage | voyage | voyage-3<br>Columns | — | api.voyageai.com/v1 | VOYAGE_API_KEY |
| Zhipu | zhipu | ✅ embedding-3 | — | Custom | ZHIPU_API_KEY |
| Alibaba<br>DashScope | dashscope | ✅ text-embedding-v3 / v2 | — | dashscope-intl.aliyuncs.com/compatible-mode/v1 | DASHSCOPE_API_KEY |
| Ollama<br>(local) | ollama | ✅ | — | localhost:11434 | — |
| llama-server (local) | llama-server | ✅ | — | Custom | — |
| LiteLLM<br>Proxy | litellm-<br>proxy | ✅ | — | Custom | View Backend |

- Page 36--

Statistics: 10 supporting embedding (embeding processer total = 10, Writing Plan"14

embedding providers"Actually..."14 AI projecter with embedding capabilities 10"— Based on this table

); 6 support chat; 2 support both (openai, google).

Note 1: DeepSeek Official Gazette Deepseek-chat / Deepseek-reasner 2 old model id will be 2026-

07-24 Retired, 2026-05 to July, currently corresponds to deepseek-v4-flash's non-thinking/thinking mode.

The new model ID is deepseek-v4-pro / deepseek-v4-flash, proposes a direct migration of long-term items; this course package is recorded

Gbrain 0.33.1.1 still uses old ID as default.

Switch two paths for Provider

A. Init stage explicit designation (recommended)

```text
# Voyage for embeding + DeepSeek for chat + Anthropic for query expansion
gbrain init \
--embedding-model voyage:voyage-3-large \
--embedding-dimensions 1024 \
--chat-model deepseek:deepseek-chat \
--expansion-model anthropic:claude-haiku-4-5
```

B. Edit configuration files after initialization

```text
# Look at the configuration
cat ~/.gbrain/config.json
# Change Chat / Expansion (without embedding dimensions, avoiding PGLite column conflicts)
gbrain config set chat_model deepseek:deepseek-chat
gbrain config set expansion_model anthropic:claude-haiku-4-5
```

Cut embedding dimensions = rm-ref ~/.gbrain & gbrain init... because of PGLite

Center_chunks.embeding lock dimensions at first init (v0.28.5 will be reported loud and not silently)

Break.

Nationally produced whole house configuration (no OpenAI / Anthropic dependent)

The following is a list of available national production alternatives to Gbrain 0.33.1.1 when the participants ' units are not allowed to use API abroad:

```text
export DEEPSEEK_API_KEY="sk-..."          # chat
export DASHSCOPE_API_KEY="sk-..."         # embedding
gbrain init \
--embedding-model dashscope:text-embedding-v3 \
--embedding-dimensions 1024 \
--chat-model deepseek:deepseek-chat \
--expansion-model deepseek:deepseek-chat   # No, Anthropic, use DeepSeek to cover.
```

DashScope default base URL is an international station (dashscope-intl.aliyuncs.com) required by national participants

~.gbrain/config.json+ "base_urls": {"dashscope":

"https://dashscope.aliyuncs.com/compatible-mode/v1"} Covered the China district.

- Page 37--

### Access MCP configuration for Claude Code / Cursor / OpenClaw

Gbrain gbrain service --http-port 3131 Exposure to MCP endpoints after startup is

http://localhost:3131/mcp , the three mainstream mainstream CLIs are accessed as follows.

Angent sends an API Key (see § 4c).

Claude Code

Edit ~/.claude.json (or run claude mcp add):

```text
{
"mcpServers": {
"gbrain": {
"type": "http",
"url": "http://localhost:3131/mcp",
"headers": {
"Authorization": "Bearer gbrain_xx... your new API Key..."
}
}
}
}
```

Restart Claude Code to see gbrain connected under / mcp command. The list of tools contains query / get_page /

Put_page/search, etc.

Cursor

~.cursor/mcp.json has the same structure:

```text
{
"mcpServers": {
"gbrain": {
"url": "http://localhost:3131/mcp",
"headers": {
"Authorization": "Bearer gbrain_xxxx..."
}
}
}
}
```

OpenClaw

OpenClaw v2026.4.15+ Configure by an openclaw mcp add command:

```text
openclaw mcp add gbrain \
--type http \
--url http://localhost:3131/mcp \
--header "Authorization: Bearer gbrain_xxxx..."
```

Or write the same structure by hand in mcpServers at ~/.openlaw/openclaw.json.

<! - Page 38 >

Authenticate Connections

First thing after access -- go back to the Gbrain admin UI Request Log page (§ 4c § 3.4) and refresh it to see if it's there.

Tols/list calls. = Access successful; no = check if token is sticky and the port is blocked by firewalls.

### Configure Project Scatter (~/.gbrain/config.json)

gbrain init will generate ~/.gbrain/config.json with the following structure (high to low frequency of occurrence):

| Fields | Type | Default | Annotations |
| --- | --- | --- | --- |
| engine | "pglite" \|<br>"supabase" \|<br>"postgres" | pglite | Database engine |
| database_path | string | ~/.gbrain/brain.pglite | PGLite File Path |
| database_url | string | — | Supabase /<br>Postgres connection string<br>(engine !=<br>pglite) |
| embedding_model | `"<provider>:<model>"` | `openai:text-embedding-3-large` | Embedding Model |
| embedding_dimensions | number | 3072 / recipe default | Vector dimension (init %2)<br>I can't change it. |
| chat_model | `"<provider>:<model>"` | `anthropic:claude-sonnet-4-6` | Chat / subagent default model |
| expansion_model | `"<provider>:<model>"` | `anthropic:claude-haiku-4-5-20251001` | query expansion model |
| base_urls | {[recipe_id]:<br>string} | — | Each recipe base<br>URL Overwrite<br>(DashScope)<br>National, etc.) |
| openai_api_key | string | — | Do not recommend writing, use<br>env var |
| remote_mcp | object | — | Tin-client mode-specific<br>Use it. |

Safety: config.json is clear. The production environment is not written in API Key -- let GAPIN read OPENAI_API_KEY

e. g. write an environment variable into shell profile ( ~/.zshrc, Linux ~/.bahrc) or

Systemd unit = Environment.

### Command speed check (high to low frequency of use)

| Command | HF usage |
| --- | --- |
| gbrain query "Question" --no-<br>expand | Interactive query, 1-2 seconds returns the hybrid search result |

- Page 39--

| Command | HF usage |
| --- | --- |
| gbrain get <slug> | Read a single page (slug = directory + file name to .md) |
| gbrain put <slug> < file.md | Write single page (overrided) |
| gbrain stats | brain Medical examination: pages / chunks / embedded / links |
| gbrain list --type tech -n<br>20 | Press page list filtered by type |
| gbrain import <dir> --no-<br>embed | Batch Import Directory |
| gbrain embed --stale | Here."Not yet, chunk."Filling in. |
| gbrain sync --watch --<br>interval 30 | Listen to ~/notes directory changes, 30 seconds of incremental sync |
| gbrain search "Words" | Full Text Search of Keywords (no LLM call) |
| gbrain backlinks <slug> | List reverse links that refer to a page |
| gbrain graph <slug> --depth<br>2 | Walk N Layer along typed link (dependent on first runrs) |
| gbrain serve --http --port<br>3131 | Start MCP server + admin UI |
| gbrain doctor --json | Health check (schema / Index / RLS Line Permissions / Embedding V<br>of the United Nations) |
| gbrain skillpack install --<br>all | First key 35 skills |
| gbrain export --dir ./out/ | Invert PGLite back to markdown directory |

### Official documents and communities

| Resources | Address |
| --- | --- |
| Repository Home Page | github.com/garrytan/gbrain |
| Agent Installation Guide | INSTALL FOR AGENTS.md<br>_ _ |
| Overall design philosophy | docs/GBRAIN V0.md<br>_ |
| Skillpack Detailed Document | docs/GBRAIN SKILLPACK.md<br>_ |
| Recommended Directory Structure (schema) | docs/GBRAIN RECOMMENDED SCHEMA.md<br>_ _ |
| Issue tracking (including known pits) | github.com/garrytan/gbrain/issues |
| Author Garry Tan Personal | github.com/garrytan / x.com/garrytan |
| Accompany evals repository | github.com/garrytan/gbrain-evals |

- Page 40--

| Resources | Address |
| --- | --- |
| Karpathy LLM Wiki source of ideas | gist.github.com/karpathy |

### Other congenerial items (select horizontal comparisons)

The file pie isn't just Gbrain. Press."carrier form"A further breakdown is given of the options that participants may encounter:

| Item | Carrier | The difference with Gbrain<br>Different. | When do you think of choosing it? |
| --- | --- | --- | --- |
| Anthropic Memory<br>Tool | File Memory for API | First-party collection<br>Done, closed, bound.<br>Claude Model | Already.<br>Anthropic API<br>Production, wanting officers.<br>Square SDK support |
| Anthropic Skills | Procedural memory loaded on demand | Use SDK while running<br>Injection on demand"How?<br>Something."It's...<br>procedural<br>memory | I want to give it to Agent.<br>Add"Behaviour Templates"And...<br>Not"Knowledge base" |
| Claude Code<br>CLAUDE.md | single/multilevel markdown | It only works on"Single meetings<br>Word"Context, no.<br>Multi-session Cumulative | Short-term project memory /<br>Do not want to introduce extra groups<br>Annex |
| Cursor Rules +<br>Memories | .cursor/rules/*.md +<br>Multisession memory extract | With Cursor Editor<br>Depth binding | Already in Cursor.<br>Lee, don't want to jump out.<br>IDE |
| OpenClaw Early<br>memory.md | singledown+BM25/<br>Vector | Single file, form comparison<br>Light, paper pie."Kong<br>Show your head."Form | Academic reference - observations<br>Checking for early documents.<br>In. |
| lucasastorian/llmwiki | Obsidian + Claude MCP<br>(self-realized) | Karpathy Gest.<br>Another community achieves | Heavy used<br>Obsidian, think.<br>He's in control of all generations.<br>Code |

Selective one-word principle: is the Markdown file the source of the truth you're willing to defend for a long time?"Yes." • Document submission candidate;

Answer"No, it's not."You just want the system to help you go back to §1d and watch the housekeeper or the OS pie.

### We've been checking the known pits.

| Pit. | Performance | Solve |
| --- | --- | --- |
| bun install -g<br>github:garrytan/gbrain | CLI appears after loading `Aborted()` Crash | Use `git clone + bun install + bun link`(issue #218) |
| gbrain query default 30 seconds<br>Back | Query exit<br>LLM rewrite queries too slowly | Plus --no-expand flag<br>Add |

- Page 41--

| Pit. | Performance | Solve |
| --- | --- | --- |
| I'm sorry, gbrain embed.<br>Incorrect API key<br>provided | Shell Environment Variables<br>PANAI_API_KEY<br>Old value | End 4-bit matching voucher file, report<br>Overwrite |
| Change embedding dimensions | PGLite vector | `rm -rf ~/.gbrain && gbrain init <new flags>` |
| Mac System Agent Interception<br>Localhost: 3131 traffic | Curl, report 502. | Add --noproxy '* or export<br>NO_PROXY=localhost,127.0.0.1 |
| Admin UI Request Log Long-term<br>Empty | No angent real access<br>Or all of them run.<br>Zero errors. | It's normal - admin UI, the main value is"Out<br>Problem positioning."Normal time is good. |
| gbrain / gbrain returns empty | It's not running. `gbrain extract links --source db` | Run again, type-link backfill |
| 4 admin UI data panel all<br>Yes, zero. | The service has just started yet.<br>MCP Call | This is a blank state, normal -- access to Agent.<br>It will be filled automatically after |
| Run during gbrain service<br>The gbrain query report<br>lock | PGLite single file lock,<br>Service Process Monarchy | Stop serv / Cut to Supabase Multi Process Engine |

The commands, configuration fields, recipe lists in this section are based on v. 0.33.1.1. Version upgraded field names/ command signatures can

Can fine-tune in gbrain-help <cmd> + Warehouse changelog.md is the standard.
