<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/02_Mem0%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md -->

# Try Mem0

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/02_Mem0%E9%A1%B9%E7%9B%AE%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8%E5%AE%9E%E6%88%98.md)

Give the agent a simple preference. Inspect what Mem0 saves, then ask a related question in a new conversation with the same user ID.

**Discuss**  Can a different user retrieve that preference?

---

Agent, Public Course on Memory Systems (Preliminary) Part 2 Automatic Housekeeper Representation Project

## § 2a Mem0: LLM auto-recognizing memory as a backstage housekeeper

§1d when you put three pies in a table, the design philosophy of the auto-housekeeper party is "LLM extracts facts from the backstage to do CRUD" and writes:

Enter by "Assisting + LLM Automatic ADD/UPDATE/DELETE/NOOP". This section places these two lines on the project Mem0

Complete development - first, what it is, who it is, how it is defined in the paper; then two-stage water flow mechanisms within it; and finally, one.

§ 1d takes the example of the weekend project. Deployment details and real production pits are placed in § 2b running through hello world before

In other words, it is necessary to avoid being tempted to retreat at the conceptual stage.

### Mem0 3-Specific: Process . Example . Advantage .

Before we go into the project background and details of the mechanism, use three graphs and three text lines to put Mem0 in, what's it like running, what's good and what's bad?

. After reading this paragraph, read the item background/ home page matrix/ mechanism details will be easier.

Perspective 1: In humans, Mem0 is doing something.

Imagine you're doing an AI learning assistant, SaaS. User Alice said to AI for the first time:"I'd like to be a blog. I'm familiar with Python.

Deployment"What Mem0 does behind his back is:

1. AI, the assistant teacher, turned Alice's words into a few."Notes"I'm going to put it in my memory library, for example."Nice meeting Python", "Alice likes Jane.

Single deployment", "Alice's doing a blog project.". This step is done by an LLM call and AI determines which information is worth remembering

2. These notes are all taken with Alice's name -- followed by Bob, Carol, and the same AI assistant won't mix with Alice.

It's in my notes.

3. The next day Alice came back and asked"What did I want to do?"— AI Assistant automatically flips out of Alice's notes"I want to be a blogger."That one.

The notes, the background, the prompt, the master.

The following figure completes the data stream -- to the left is the writing path (user chat, notes, libraries), and to the middle is the notes library (default).

Use Qdrant vector database + tags for each note) and right is the read path (new user question  ⁇  auto-turn notes  ⁇  spell back)

Prompt  ⁇  master AI reply:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-22.png)

A comparison of the vs project terms (to be used when looking at technical details after the chart):

- Page 2--

| Words. | What's inside? | Tool Call |
| --- | --- | --- |
| AI, turn it into notes. | Extration Phase<br>(Access phase) | 1st LLM Call |
| It's decided that this note is new.<br>It's still old. | Update Chase (decision-making)<br>Phases) | LLM Call 2nd, Output<br>ADD/UPDATE/DELETE/NOOP |
| Booking in library | Writing vector database | m.add(messages, user_id="alice") |
| I'm gonna flip the notes and look for something. | Vector Retrieval + Tab Filter | m.search(query, filters) |
| Put your notes in the program. | You spell your own business code. | It's not Mem0. |

The difference between the nature of Lemota -- Mem0 turns notes that don't automatically fit into the prompt, and the business code decides where to put them.

; Letta's working notes area is directly visible in the prompt LLM (§ 3a already said). This is two different design philosophy.

Perspective 2: Change the set of actual data. What's the process?

§1d weekend project alice goes through the real conversation -- Saturday 0900 alice says,"I'd like to be a blog. I'm familiar with Python.

Deployment"Saturday, 15:00."What did I do before, RAG?". The following chart shows the conversation in time.

Mem0 processed the actual content of the actual output, the score values, the number of calls, the delay:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-23.png)

The focus of the reading diagram (the figures will be countercopied in § 2b / § 2c:

| Indicators | Actual value | Meaning |
| --- | --- | --- |
| Single add timed | 4-6 seconds | Including 2 LLM call + 1 embedding |
| Draws the number of cases | 1-4 articles | LLM Decision, Uncertainty (V3 prompt) |
| fact text format | English short-form | The Chinese input is also translated into English |
| One-time search consumption<br>Time | 1.4s (dissertations p. 95) | Far below full-content 17.1s |
| Returns the number of cases | ⁇ Limit (default 10) | Businessmen ' s / sethold |

- Page 3--

| Indicators | Actual value | Meaning |
| --- | --- | --- |
| Prompt occupation | ≈ 200 tokens<br>(limit=5 ) | Compare industry standard 25k full history plug prompt<br>99% |

Perspective 3: What's fit for Mem0? What's easy to roll over?

No, no, no, no, no, no, no, no, no.

These scenes are perfect for Mem0 -- it solves your core problem.

The customer service Saas wanted to personalize the user - Alice's second consultation with AI"I know her."Remember her preference. She asked before.

Question. Mem0 put"Multisession Remember Users"This becomes two API calls

Multi-User Chatbot platform (Character.AI / Replika / Polar Time answer assistant) - Single Agent instance service

Thousands of users, individual memory. Mem0's user_id isolation + vector bank is designed for this scenario

Personal AI Assistant / Long-Term Accompaniment Agent - Maintains long-term user preferences (eat/ work style / interest) across weeks and months.

ADD-only style for Mem0"Just keep it in mind."It's a situation of advantage.

MultiAgent Collaboration System - CrewAI / AutoGen is built into Mem0 integration. Several Agents share preferences of the same user

Layers, and respective working conditions are isolated with anent_id

Trying to quickly reconnect the existing chatbot with long-term memory -- pip install mem0ai + m.add / m.search two API just

Run, all factions have the least engineering retrofit.

These scenes use Mem0 to roll over easily -- they're supposed to pick another pie.

Strong Consistency / Auditable scene (financial transactions, compliance audits, legal advice) - Mem0 Default ADD-only"alice

The company before and after the jump."All stay in Curly, Lord LLM, guess between conflicting facts, wrong answer is an accident. This is the scenario of Letta.

Whether to send it or gbrain.

Requires every memory to be traceable (when, why, who) - Mem0 m.add() is black box: LLM

You can't see the process, you can't give the blame, you can't roll back. This is the way it works.

But, revert...

Personal Knowledge Management / Markdown Note Deposition - Users want to read and write their notes directly, Mem0 locks them in the vector library

It's invisible and unalterable. This kind of scene, the Gbrain-markdown file, is the source of the truth.

VSCode Directly Open

Long task stateful runtime (agent cross session auto-maintenance, page in/out) - Mem0

The notes require the active business code to pull back m.search; the working context of Letta is directly in the program.

Scene Selection Letta

Production directly uses default configurations -- this is not a rollover scene, it's a rollover: 97.8% junk real pit (issue #4573)

Bite. Mem0 production must write its own governance script, otherwise 32 days later

Memory, 98%. It's garbage.

The following figure combines the two sets of scenes and emissions as a quick look at the selection:

- Page 4--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-24.png)

Summarizing: The strength of Mem0 is"Quick access to Saas Agent's long-term memory"Weakness is..."Anything that is readable, auditable,

Explainable scenes". The three factions can coexist (§ 1d has said) and the key is to use the right place rather than the "most powerful" .

The facts mentioned in these three snapshots — project background, home page matrix, mechanism flow lines, production pits — are then developed in depth.

### Project background

Mem0 was created by Taranjeet Singh and Deshraj Yadav in 2024 by YC W24, and is located in the "AI Agent's Universal Memory

Layer"— The goal is to..."Remember user preferences, cross-session sustainability, personalization."This set of capabilities is drawn from every Agent project.

Come on, make SaaS / OSS double-form service available for independent deployment.

Development trajectory (as at 2026-05):

| Time | Milestone |
| --- | --- |
| 2024<br>Q1 | YC W24 Add, first edition of OSS release |
| 2025-<br>04 | Mem0 Paper (arXiv 2504.1943) Launched, submitted"Extract + Decision-Making"Two-stage water flow line + LOCOMO<br>benchmark |
| 2025-<br>10 | Cumulative Finance Disclosure ( 3.9M Kindred Ventures) + Series A $20M Basis Set<br>Ventures, with Y Combinator, Peak XV Partners, GitHub Fund) |
| 2025-<br>12 | GitHub Stars Break 50k, monthly API calls 180 million times (found team disclosed) |
| 2026-<br>02 | OSS main line upgraded to the 2.0 series, introducing ADDITERVIE_EXTRACTION_PROMPT, right. 1.x is breaking<br>change |
| 2026-<br>04 | Launch"Single Scan Layer Extract + Multiple Signal Retrieval"Algorithms, further compression token and delay |

Thesis is the biggest difference between it and the other memory frameworks - the vast majority of the projects in the same period (including many automatic housekeepers) have only README.

No paper. Mem0 papers run through with LOCOMO data sets (10 long conversations x approximately 600 rounds x approximately 26K tokens per conversation)

A set of factual comparisons:

- Page 5--

| Methodology | p95 Response delay<br>Late | Storage token<br>Number | J Indicators (with human markers)<br>Inclination (degrees) |
| --- | --- | --- | --- |
| Full-context (full historical insertion)<br>prompt) | 17.117s | 26,031 | baseline |
| Mem0 | 1.440s | ~7,000 | Higher |

p95 Delayed 91%, Storage token 73%, and search quality is higher - this is Mem0 to"Use an extra LLM once.

Called for extraction, reset with a big compression of context"The official answer to this trade-off.

Landing of enterprises (public cases 2025-2026):

Client service / Personal assistant SaaS:50k+ Developer Integration (from Mem0 Official Bulletin), mainly for"Remember user preference, cross.

Duration of sessions"scene

MultiAgent system: CrewAI provides examples of official integration of Mem0 as one of the default memory backends, AutoGen and AG2

Vertical: ASAI assistants to the Medical, Finance, Education Platform (SOC 2 Type II + HIPAA) have opened up procurement in these industries

(Perhaps)

### Project home page matrix

The first thing to do when you select the memory frame is to make sure that the information is reliable. The four official pages below are from Mem0."Full entrance.", recommendations

The participants opened the four tabs first.

(e) Mem0.ai — the latest functionality, Pricing, Mem0 Cloud entrance, Business Advisory Channel.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-25.png)

GitHub (github.com/mem0ai/mem0) - OSS Source Code, issue and community discussion, Release Notes, contributor

List. All watch-out can recheck -- like the one mentioned in § 1c as issue #4573 that 97.8% junk audit.

- Page 6--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-26.png)

Official documents (docs.mem0ai) - Platform Overview, API Reference, Migration Guide, Information

list. All versions of the difference (e. g. 1.x 2.0 formulae changes) are based on this.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-27.png)

Academic dissertation (arXiv 2504.1941) —"Mem0: Building Production-Ready AI Agents with Scalable

Long-Term Memory", Chhikara et al. 2025-04 were launched, defining extraction + two-stage decision-making current line and LOCOMO assessment

Methodology. This section is followed by a direct reference to paper terminology in the context of mechanisms.

- Page 7--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-28.png)

### Status of projects

Compress the key facts behind the 4 above home pages to a table as a follow-up control:

| Item | Value |
| --- | --- |
| Project name | Mem0(github.com/mem0ai/mem0) |
| Current Version | 2.0.2 (OSS main line, up to 2026-05 public course recording week) |
| GitHub<br>Stars | 55.6k (as of 2026-05 Public Course Recording Week) |
| Allow | Apache-2.0 |
| Team | Mem0 Inc. (YC W24 alumni, Taranjeet Singh / Deshraj Yadav) |
| Academic origin | Mem0 paper, arXiv 2504.19413 (Chhikara et al., 2025-04 launched) |
| Financing | (3.9M by Kindred Ventures + Series A $20M by Basis Set<br>Votes lead, 2025-10 published) |
| Deployment pattern | OSS Self-Adviser (pip install mem0ai)/Mem0 Cloud SaaS (app.mem0.ai) |
| Client | Python SDK(mem0 )/ TypeScript SDK / REST API |
| Default Stack | Qdrant (Type Bank) + OpenAI gpt-5-mini (LLLM) + text-embedding-3-<br>small (embeding, 1536 D) + SQLite (History) |
| Compliance | SOC 2 Type II + HIPAA |

| Mainstream integration | CrewAI, AutoGen, AG2, LangChain, LlamaIndex |

- Page 8--

Note: As of 2026-05 OSS mainline version is 2.0.2; series 2.0 relative 1.x is breaking change

readch API from readch (user_id=...) to readch (filters=...){"user_id": ...},

version="v2"Many Mem0 courses online are written in the 1.x era, and the photo will be empty. § 2b will follow this.

The difference is obvious.

### Draw + Decision Two Stages of Water Flow Line

The core of understanding Mem0 is to see it every time."zhang"What's inside? It's not Jane.

Single."Keep messages in the database.", instead of 2 LLM calls + 1 embedding full flow line. Use §1d for the "weekend" below

The example of the project is taken once — the participants are familiar with the scene and are using it as a validation mechanism.

Looking back at the scene: Saturday 0900, the participants said,"I'd like to be a blog, well known to Python, like to be deployed in a simple way.", AI recommended FastAPI; Saturday

1500, class change of mind. "FastAPI's too complicated, Flask."Look at how Mem0 handles it.

Stage 1: Extration Phase

Adjust LLM to extract the current message from the dialogue summary + several recent contexts (the default window m=10) into a prominent factual collection:

```text
Saturday. 09:00 Message is right:
user:      "I'd like to be a blog, well known to Python, like to be deployed in a simple way."
assistant: "Recommended, FastAPI, simple deployment."
→ LLM Extract (one call):
fact_1: "User is making a personal blog"
fact_2: "User is familiar with Python"
fact_3: "User prefers simple deployment"
```

Mem0 default extract programt in V3(2.0 series) changed name to ADDITIVE_EXTRACTION_PROMPT, source code in

mm0.configs. prompts. It defaults to translate dialogue facts into short-form storage

(use_input_language default False) - this explains why the fact above is in English. This is §2b presentation

Medium"Chinese Input  ⁇  English fact"The origin of the phenomenon.

Stage 2: Update Phase

For each fact, several entries with the highest similarity of the vector Curcha are remembered (default top 10) and LLM is re-modified

One of the four types of operation:

| Operation | Trigger Condition | Example of a weekend project scenario |
| --- | --- | --- |
| ADD | New fact in existing memory<br>No semantic equivalent | Saturday, 0900, three facts, all ADDs. |
| UPDATE | New fact enhancement/ detail<br>I've got a memory. | Assumptions exist "User prefers Python",New fact "User is familiar<br>with Python for 5 years" Should trigger UPDATE (detailed) |
| DELETE | New fact already exists with an article<br>The memory is in direct contradiction. | Saturday, 15:00. "Change Flusk" Theoretically DELETE "decided<br>FastAPI"--but 2.0 Default ADD-only does not make this judgement |
| NOOP | Existence or absence of dialogue<br>Off | The second time."I'll use Python."-LLM determination duplicates with Cooke |

- Page 9--

Key design trade-offs: ADDITIVE_EXTRACTION_PROMPT constricts default decision-making to ADD-only --

The first sentence of the source code is: "Your sole operation is ADD" . 1.x has automatic UPDATE / DELETE decision-making

(FACT_RETRIEVAL_PROMPT + DEFAULT_UPDATE_MEMORY_PROMPT 2 Steps), 2.0 Remove it,

The reason is..."Recall rates take precedence over consistency"And the consequence is that there's a contradiction between the facts -- that's the weekend project."Auto butler pie.

60-75% Accuracy rate"Table"Lord LLM guess between conflicting facts". Full UPDATE / DELETE decision-making depends on business

Side-to-side triggers with optional parameters for m.add(), not in default pipe, §2c

It will be confirmed with real data.

Hide Cost

M.add() triggers at least two LLM calls (stripping + decision-making) and one embedding call each time. 5 rounds of dialogue

Add usually takes 4-6 seconds (measured by deepseek-chat). Loading a batch of 100 conversations equals about 200+ LLM calls - into

This is the cost of using LLM as a back-office housekeeper. Mem0 offers the AsyncMemory type for differentiation, and toggle.

Same way with memoory.

Phase 3: Retrieval Phase

Write the flow lines, read the flow lines -- m.search() each time, do what internally, how much fact goes into the program, business

How do you recall the results?

Continue the weekend project scene: Alice Sunday at 10:00, reopening the conversation."What did I do with RAG?"- How does the business side work?

Mem0 answer that question?

```text
# A complete search call
hits = m.search(
query="What did I do with RAG?",
filters={"user_id": "alice"},   # Pull Alice's fact, not all users
version="v2",                    # It will be filled, 2.0 API
limit=10,                        # Default 10, reversible
threshold=None,                  # Default without threshold
)
# Mem0 internal three steps:
#   1) query embedding: make query vectors with configured embedder (one embedding call)
#   2) Vector Retrieval: Search top-limit by cosine import in vector library (default Qdrant)
fact
#   3) Metadata filter: Filter by fillers - returns only entries of user_id=alice
#
# Return structure:
hits["results"]
# [
#   {"memory": "User uses LangChain for long-doc RAG", "score": 0.91, "id":
"..."},
#   {"memory": "User struggles with chunking strategy", "score": 0.87, "id":
"..."},
#   {"memory": "User prefers Cursor over VSCode",       "score": 0.42, "id":
"..."},
#   ...of the N strips
# ]
```

How do you get the recall results into LLM program - Mem0 doesn't take over the prompt structure, the side of the operation spell:

```text
# Get the hits on the side of the business and spell it yourself.
context = "\n".join(f"- {h['memory']}" for h in hits["results"][:5])
```

- Page 10--

```text
system = f"""You are. SaaS Learning assistant. Known about the user:
{context}
Please answer the user question on the basis of these facts."""
resp = client.chat.completions.create(
model="deepseek-chat",
messages=[
{"role": "system", "content": system},
{"role": "user", "content": "What did I do with RAG?"},
],
)
```

This is the key difference with Letta - Mem0's search is voluntary pull (business side itself m.search()), self-proclaiming.

Prompt), Letta is passive looking (working context automatically in prompt). So Mem0 puts"When?

Return, call back a few pieces, plug them into the prompt."These decisions are left to the business community, with a high degree of flexibility, but also means that these decisions are made

Business needs to design itself.

How many lines into the prompt? The three parameters actually adjust the production side:

| Parameters | Default value | Adjusting motivations |
| --- | --- | --- |
| limit | 10 | Want more / less fact into prompt. limit=20 to call back more full-time but prompt<br>Double occupancy; limit=3 very simple but easily missing key |
| threshold | None<br>"But...<br>Filter | Add threshold = 0.5 to retain only similarity  ⁇  0.5 fact, filter low relevance noise<br>Sound - score < 0.5 fact is usually a different subject that has been forcibly recalled,<br>It's a problem. It's a problem. |
| filters | None | Seal namespace by user_id / angent_id / run_id<br>Categories filtered by business category (§ 2c Step 5 details) |

Production side-of-the-side experience: limit=5+reshold=0.5 is the most common combination - both cost and quality control. Less than threshold

The fact that you don't get into prompt increases the quality of your answers.

Token estimate for limit: Mem0 fact averages about 30-50 tokens per piece (V3 draw by default) short-

Form). limit=5  ⁇ 200 tokens into prompt, limit=20  ⁇ 800 tokens. Compare §2c step 1 to count

It's..."Industry Standard 25k tokens Full History",Mem0 recall program program prompt a small scale --

This is the source of the Merm0 paper 91% of the delayed reduction.

### Structure Icon

Combining the extracting and/or decision-making two-stage water lines and the default storage:

- Page 11--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-29.png)

The storage backend for column 4 in the figure is the Mem0 OSS default configuration - Qdrant moves local Mode lasting in ~/.mem0/,

SQLite save history changes, text-embeding-3-small provides 1536-dimensional vectors. All three sets are fungible:

Pinecone / Chroma / Milvus change vector_store.provider for Anthropic / DeepSeek / Qwen

Change llm.provider, replace Cohere / Qwen embeding with embedder. provider. Full removable rectangles

♪ 2d quick check out given.

### Core concepts addressed in this section

| Concept | Definition of a sentence |
| --- | --- |
| Auto butler pie. | Using LLM as a back-office housekeeper to refine the conversation into a structured fact and to do the CRUD<br>Agent's Memory Design Parameter |
| Mem0 | Representative Project of the Auto-Managers, 2024 YC W24 Alumni Taranjeet<br>Singh / Deshraj Yadav Created |
| Extraction Phase | Mem0, first phase of the water line, one LLM to extract the dialogue into a prominent event.<br>Gather up. |
| Update Phase | Mem0 Waterline Phase 2, matching each new fact to the existing memory<br>Planning ADD / UPDATE / DELETE / NOOP |
| ADDITIVE_EXTRACTION_PROMPT | Mem0 V3(2.0 series) default extract programt, source code in<br>Mem0.configs.prompts, default ADD-only and translated into English |
| LOCOMO benchmark | The Mem0 paper uses a long dialogue memory benchmark, 10 dialogues x approximately 600 rounds<br>xx About 26K tokens per dialogue |
| Mem0 Cloud | Mem0 provided SaaS form (app. mem0.ai), SOC 2 Type II<br>+HIPAA Compliance |

The abstract mechanism is here. § 2b below runs all of this -- a pip install, a config, a line add()

– Check the concept and look back at the real production pits that will be hit under the default configuration.

- Page 12--

## § 2b exercise: rigging, matching LLM, running through hello mem0

Mem0's entry path is the shortest of three representative items: a pip install, an OpenAI-style config, a line

Ard(). This section runs through the true process of the trainee developer, authenticates that Deepseek-chat access Mem0 via OpenAI protocol, and

See the key phenomenon of Mem0 automatically extracting the Chinese conversation from the English-language factual memory.

Environment and data for outputs.

### Preconditions

| Item | Request | Check Commands |
| --- | --- | --- |
| Python | 3.10-3.12 (use 3.11 in this section) | python3 --<br>version |
| Package Manager | pip or uv (recommended uv, installed 5-10 times) | pip-version or<br>uv --version |
| DeepSeek<br>API Key | Application after registration (first visit)<br>See below) | Write to the following config |
| OpenAI API<br>Key | For embedding (text-embedding-3-small only),<br>1536 D) No OpenAI chat | Write to the following config |
| Network | DeepSeek Direct Domestic Link; OpenAI embeding to replace<br>Rin. | See Mac proxy note below<br>♪ I mean it ♪ |

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-30.png)

Mac Agent Note: A system agent has been opened (e.g. http_proxy=)http://127.0.0.1:10080 ), need to ensure

No_PROXY contains localhost, 127.0.0.1, otherwise the request of the successor Qdrant will be blocked by the agent. See below.

Example code is visible.

- Page 13--

For demonstration models: this section is fixed with Deepseek-chat + text-embeding-3-small. Deepseek-chat

It's the DeepSeek aliases, as of 2026-05, non-thining mode for DeepSeek V4-Flash

DeepSeek-reassoner points to thinking patterns during the same period. DeepSeek Officially announces that these aliases will be 2026 to 2026.

07-24 depriced, then migrate to a prominent name (e. g. deepseek-v4-flash). The code for this section is"I can run now."It's...

Write 2026-07 to replace the model string with the official Models & Pricing page at the time.

To change other OpenAI / Anthropic / Qwen compatible models of OpenAI protocols, just change the config

Model, openai_base_url and api_key fields, the rest of the process remains unchanged.

### Step 1: Pack

Creates an independent venv in the work directory and then installs mem0ai. This section uses uv and commands pip equivalents.

```text
# Recommendation: uv (Quick)
uv venv --python 3.11 .venv
VIRTUAL_ENV=$PWD/.venv uv pip install mem0ai
# or: pip
python3.11 -m venv .venv
.venv/bin/pip install mem0ai
```

Load tail output (end of dependent list intercepted):

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-31.png)

Signs of success: The installation process is not popular and ends with the qdrant-client, pydantic, sqlalchemy, tqdm etc.

Mem0 defaults to use Qdrant as a local vector library (persistent at ~/.mem0/) and does not need a separate Qdrant service.

Tips for spaCy / fastembed: Failed to load spaCy lemma Model and

BM25 Keyword researched two choices.

Dependence (spaCy for NLP word reduction, fastembed for BM25 keyword retrieval) does not load or affect vector search.

I'll take these two.[nlp] fastembed .

### Step 2: Validate Versions and Report

Fill up the direct Import and confirm that the Mem0 2.0 series version is in place.

`.venv/bin/python -c 'import mem0; print("mem0 version:", mem0.__version__)'`

- Page 14--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-32.png)

Key Alarm (API breaking change): All codes in this section are based on Mem0 2.0. Mem0 1. x and 2.0

Seech API incompatibility -- m.search (query, user_id=)"alice"2.0 must be written

m.search(query, filters={"user_id": "alice"}, version="v2"Many Mem0 courses online.

If you see a pip show mem0ai displaying 2.0x, press this section.

Can not delete folder: %s: No such folder

### Step 3: LLM and embedding, separate missions

Run the mem0 backend first and sift the three types of problems ahead. The code below is three things:

Import Mem0, run a conversation with DeepSeek API, and take embedding once with OpenAI API.

```text
# demo_step1_install_check.py
import os
# Mac system agent to OpenAI must open.
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:10080"
os.environ["HTTP_PROXY"]  = "http://127.0.0.1:10080"
os.environ["NO_PROXY"]    = "localhost,127.0.0.1,::1"
import mem0
print(f"mem0 version: {mem0.__version__}")
from openai import OpenAI
# DeepSeek (OpenAI Protocol)
ds = OpenAI(api_key="sk-deepseek-...", base_url="https://api.deepseek.com/v1")
r = ds.chat.completions.create(
model="deepseek-chat",
messages=[{"role": "user", "content": "Answer one word: Okay."}],
max_tokens=8,
)
print(f"deepseek-chat ok: {r.choices[0].message.content}")
# OpenAI Embedding
oa = OpenAI(api_key="sk-proj-...")
e = oa.embeddings.create(model="text-embedding-3-small", input="hello")
print(f"text-embedding-3-small ok: {len(e.data[0].embedding)} dim")
```

Implementation:

`.venv/bin/python demo_step1_install_check.py`

- Page 15--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-33.png)

Success mark: three rows in a row, ok output. Any line that is stuck or dropped is marked by the following table:

| phenomena | Reason | Solve |
| --- | --- | --- |
| httpx.ConnectTimeout:<br>Timed out in<br>This is the first step we've got, embedings. | OpenAI API<br>The domestic straight-line timeout. | Turn the system agent on and...<br>os.environ["HTTPS_PROXY"]=... Sync<br>Here, Python. |
| 502 Bad Gateway.<br>When you're in the air, | Agent.<br>localhost<br>The traffic has been stolen. | Strict Settings<br>NO_PROXY=localhost,127.0.0.1 |
| 401 Authentication Fails<br>from DeepSeek | API Key Wrong or<br>No balance. | API Keys and Er<br>Degree page confirmation |
| 404 model not found from<br>DeepSeek | DeepSeek Model<br>Misspelled or otherwise<br>Name is offline. | Now use Deepseek-chat (point V4-<br>Flash; 2026-07-24, after which the official will drop this off.<br>Name, see Models & Pricing Replace |

### Step 4: Run through hello mem0-5 round conversation feeding, see Mem0 auto-extract

Here's the code."5 rounds of client dialogue between Agent and Alice"Enter as a m.add() input by Mem0 automatically extracting the facts.

This is the smallest skeleton of the follow-up § 2c case.

```text
# demo_step3_hello_mem0.py
import os
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:10080"
os.environ["HTTP_PROXY"]  = "http://127.0.0.1:10080"
os.environ["NO_PROXY"]    = "localhost,127.0.0.1,::1"
OPENAI_KEY   = "sk-proj-..."
DEEPSEEK_KEY = "sk-..."
os.environ["OPENAI_API_KEY"] = OPENAI_KEY  # Embedder of mem0 is taken from here by default
from mem0 import Memory
m = Memory.from_config({
"llm": {"provider": "openai", "config": {
"model": "deepseek-chat",
"openai_base_url": "https://api.deepseek.com/v1",
"api_key": DEEPSEEK_KEY,
"temperature": 0.0,
}},
"embedder": {"provider": "openai", "config": {
"model": "text-embedding-3-small",
```

- Page 16--

```text
"api_key": OPENAI_KEY,
}},
})
dialog = [
{"role": "user",      "content": "Hello, my name is... Alice Wang,2021 Joined the Ali Thong experiment in the year.
Room, do it RAG Optimizing direction."},
{"role": "assistant", "content": "Hello, Alice! What can I do for you today?"},
{"role": "user",      "content": "I'm used to it. Cursor Write the code, Bee. VSCode Go ahead. I've been doing it lately.
One. LangChain RAG,Long document search is not working well."},
{"role": "assistant", "content": "Long Document RAG,Suggested trial hierarchical chunking +
parent document retrieval."},
{"role": "user",      "content": "Okay, I'll try next week. I'm right. Multi-Agent The system is very excited.
Fun. Any introspectives?"},
]
# dd trigger Mem0 Internal two steps: 1 LLM extracting facts 2 LLM decision ADD/UPDATE/DELETE/NENE
res = m.add(dialog, user_id="alice")
for ev in res["results"]:
print(f"[{ev['event']}] {ev['memory']}")
# Seech writes in the tilters of 2.0 + version='v2'
hits = m.search("Alice, what editor do you like to use?",
filters={"user_id": "alice"}, version="v2")
for h in hits["results"][:3]:
print(f"score={h['score']:.3f}  {h['memory']}")
```

Execute (preliminary ~/.mem0 to ensure clean start):

```text
rm -rf ~/.mem0
.venv/bin/python demo_step3_hello_mem0.py
```

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-34.png)

The output is worth looking at by article:

1. All the facts drawn are in English short-form -- input is Chinese conversation, Mem0 is stored after translation into English

(if "Alice Wang prefers using Cursor for coding over VSCode". This is Mem0 extraction memory pie

§ 2c will be used as a high-light contrast.

<! - Page 17 >

Warning

Uncertainty about extracting bar numbers: The extraction stream line for Mem0 V3 is LLM driven, fact that each time the same conversation comes out

Quantity is not stable - the results are measured in this screenshot, but the actual runback of the trainees may vary from 1 to 4 (depending on LLM at the time)

Yeah."What's worth saving for?"This is not an error in configuration, it's an inherent feature of extracting the memory pie. See the number of bars and the screenshots?

There's no need to be nervous about this. Next, m.search() can find Alice's name + Python's preference is satisfactory.

2. Seech query still hits English -- text-embeding-3-small is multilingual.

The participants do not have to translate in advance.

3. filters={"user_id":"alice"} + version="v2" Mem0 2.0 for search, 1.x

Seech (user_id=...) at 2.0, it's not wrong, it's ignored, it's debugged to think the index is broken -- it's Mem0.

2.0 The most easy pit to step on when upgraded.

### The output of this section is linked to the follow-up

That's it. 2b running through."Outcome"There are four kinds:

| Outputs | Where do you want it to follow? |
| --- | --- |
| .venv installed mem0ai 2.0x | § 2c Full reuse |
| ~/ .mem0/ Alice 3 | § 2c Multi-user demonstration comparison benchmark |
| verified deepseek + openai embeding double API access | § 2c Continue with this configuration for full cases |

### Watch-out: real production pits that must be known after running through

§ 2a mentioned in the last paragraph"The details of the deployment and the actual production pit are placed in § 2b, running through hello world, and then we'll talk about it."- Now it's time to talk about them.

The next five things are not Mem0. Make the bug, yes. "Let LLM decide what to write in the backstage."The cost of this route. Put § 2b

The environment must be read before it reaches production.

1. Default prompt all-97.8% real production pit (structure cost)

§ 1c Limitation 4 The audit mentioned: 32 days to go, 10134 memories to go, and only 38 are found available by manual evaluation -

97.8% is garbage. The source of trash is not wrong, it's the default programt that"What's worth remembering?"Give it to LLM - heart rate/

The / NO_REPLY tag/ system configuration is fully stored. More subtle is the feedback loop: recalled memories are fed back to the extraction phase, same

One. "User uses she/her pronouns" Repeatedly.

Step four, run for hello world."ADD comes up consecutively"- It's good to get out, but it's out of control in the production environment.

Mem0 can't go directly to the core of the ship's production.

Custom Prompt:Memory.from_config({"custom_fact_extraction_prompt": "..."}Substitute

Change the default prompt to tell LLM clearly that only a few types of facts are relevant to your business.

Conditional Persistence: Filter by a light-weight sorter before m.add() to decide whether or not to enter the extract - the society

This has already been achieved in the Fork area, and there are official migration guidelines on this issue in the comment area.

2. V3 ADDITIVE_EXTTRACTION_PROMPT more than 1.x - single plain string frequency
NOOP

V3 default for Mem0 2.0 is more selective than 1.x / early 2.0 - single plain string m.add()"I use Python five.

It's years.", user_id="alice") often return in deepseek {"results": []} (NOOP). The conservative approach is:

Messages array + multi-wheel context + information density content. This design trend is for the Mem0 team to be proactive in tightening"What's worth it?

The facts."— gpt-4o-mini extracts from the same data are more conservative than earlier versions.

- Page 18---

3. 2.0 is breaking change-search API silent fallback

Step 2 The hole that has been highlighted: m.search (query, user_id) ="alice") (1.x ) In 2.0 no error - it will

Quietly ignored, returns the user-wide mixed result. The correct writing is m.search (query, filters={)"user_id":

"alice"}, version="v2"). The Mem0 tutorial in 2024 is mostly 1.x, and copying paste will think the index is bad.

It's--it's actually a silent fallback.

4. Default model compatible scene in OpenAI may expire

Mem0 2.0 OSS default LLM for unobserved configuration is OpenAI gpt-5-mini. Problems arise in two scenarios:

OpenAI key balance insufficient or restricted - withdrawal phase direct throw 401 / 429, whole add failed

Go DeepSeek / Qwen and other OpenAI protocols compatible endpoint - some models do not support GPT-5 series-specific

max_complement_tokens arguments, which do not support error

Visible designation of LLM program is mandatory - Step 3 of Memoory. from_config(){...}) The configuration can be directly reused.

5. m.add() Synchronized blockage 4-6 seconds - Batch load is budgeted time

m.add() triggers at least two LLM calls + one EMbeding call per session. 5 Rounds of dialogue are about 4-6 seconds (deepseek-chat)

Measured). Load 100 batch dialogues 200+ LLM calls - cost and time cannot be ignored. Production environment

AsyncMemory is a necessity (the mode of call is fully in line with Memory).

Default Storage Location

Default at ~/.mem0/ (Qdrant local mode). A simple rm-rf ~/.mem0 is the only way to empty a rerun.

For a remote §2d for Qdrant / Postgres + pgvector.

## § 2c Case: Technical Learning SaaS AI Assistant - Single Agent Example Service
Multi-User

§ 2b runs through Mem0 single-user minimum skeleton. This section puts it in a real SaaS product structure, an AI learning assistant.

Radio, single Mem0 instance serves multiple independent users - and demonstrates Mem0's three cores that actually perform differentiated values when product level is down

Heart function (not the basis for add/search):

1. Four-range memory model (user_id / angent_id / run_id / app_id) - single example multiple scope isolation, SaaS

Product architecture building blocks

2. Custodial Categories + Filter Retrieval by Category - Allows case to be archived on a business dimension to avoid noise interference and accurate recommendations

3. get_all + metadata time filter + delete governance - batch management and forgotten strategy for production operations

The three functions are covered."Product architecture / Retrieving precision / Production governance"The whole link, it's actually using Mem0."III

Packages"- Much deeper than add/search.

### Real scene: SaaS Product Architecture Challenge

Imagine you're doing an AI learning assistant for technologists.

Coach, ChatGPT's Custodial GPT.

| Dimensions | Annotations |
| --- | --- |
| Agent<br>Example | A core Agent template ("Friendly technical learning assistant") for all participants of the platform |

- Page 19---

| Dimensions | Annotations |
| --- | --- |
| User size | 1000+register users, individual learning paths per person + card points + tool preferences |
| Typical interactive | Participants initiate sessions  ⁇ Agent answer/ recommend/ proofread  ⁇  turn off and come back the next day |
| Structural constraints | No Agent process for each user; no one can talk to the same user<br>Contact (context window burst in hours + cross-user serial) |
| The real need.<br>Please. | Single Agent instance + multi-user independent lasting memory + cross-session personalization |

This product structure is common in SaaS - Character.AI, Repika, Notion AI, Cursor's Personal

Memories are all the same. This section uses this real scene to demonstrate the three core functions of Mem0.

### Presentation data set: 3 user x 50 x 5 theme = 150 pre-generated dialogues

This section uses pre-generated datasets such as pre-generated datasets/ data-gen/output/ mem0/conversions.jsonl.

It's small but well designed - open it up:

Dataset fields and size

```text
{"user_id": "alice", "content": "I'm using it.LangChainDo it.RAG,But the long document always falls into the context. How can it be?
- What?"}
{"user_id": "bob",   "content": "I always wanted to quote the papers when I was blogging on weekends, but it was inefficient to read them, and there was no quick-reading tool.
Hot?"}
{"user_id": "carol", "content": "I want to... Agent Automatically comparing differences between old and new contract versions, similar
diff."}
```

Each jsonl contains both user_id and content fields (simplified mode to allow Mem0 to feed directly). Size 3

50 = 150.

Three user roles (real background)

| user id<br>_ | Role Background | Data Features |
| --- | --- | --- |
| alice | Senior Python Foundation Group, Alithong Laboratory<br>Engineer, 5 years Python experience, RAG optimization<br>Direction | Overwrite RAG Optimization / FastAPI Performance / Qwen-VL<br>Integrated / Multi-Agent Learning / P7 Promotion/ Tool<br>Preferences |
| bob | The anti-fraud team, Python Engineer, 4 years<br>Go backend experience, turn to LLM application direction | Override anti-fraud real-time / LLM reasoning delay / Go<br>Toolbar / Learning Path / Weekend Blog / Reference Paper |
| carol | AI Legal Science and Technology Corporation<br>+ Byte Technical Officer, Qinghuamoto + Stanford<br>Suk-suk | Override compliance / contract diff tool / domestic cloud<br>/ Node.js + React Wall / Team Management / Business<br>Console |

Theme distribution (wideness of coverage)

50 dialogues per user span five broad themes - this is designed for: a single theme (e.g. only covered)"Technical issues"None

The method demonstrates the value of the Custodial Categories archive by category.

⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇  20  ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇   ⁇

| Thematic category | Content Samples |
| --- | --- |
| Technical issues | RAG / FastAPI / Qwen-VL / LangChain / Vector DB |
| Working scene | Teamwork / System Design / Performance Modified / Online |
| Tool preference | Editor (Cursor / VSCode / Vim)/ LLM framework/ deployment platform |
| Learning and growth | Learning path / course referral / paper reading / skills mapping |
| Personal preferences | Weekend activities / Communication style / Time management / Long-term objectives |

Check data set ready

```text
head -3 experiments/data-gen/output/mem0/conversations.jsonl
wc -l experiments/data-gen/output/mem0/conversations.jsonl
python3 -c '
import json
from collections import Counter
d = [json.loads(l) for l in open("experiments/data-
gen/output/mem0/conversations.jsonl")]
print("by user:", Counter(x["user_id"] for x in d))
'
```

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-35.png)

Success mark: 3 linesample both {"user_id": ..., "content": ...} Format, wc-l Report 150, three user

Each article 50.

### Step 1: Industry standard practice + which three scenarios it hit against the wall

Mem0 values are given first - if not Mem0, SaaS multi-user scenes are standard practice.

Each user assigns an independent review session, each time an API calls for the user 's history of conversation. This does not happen at all

There is a cross-user string - because the session of user A and session of user B are completely isolated at the data level.

Standard practice in industry: Per-user session + Data Inventory Dialogue History

OpenAI officially recommended Reponses API as the official realization of this idea; Redis, PostgreSQL, MongoDB

As a conversion history backend (Azure Redis official tutorial). A minimum workable achievement:

```text
# Industry standard practice (not Mem0): individual session for each user
import json, redis
from openai import OpenAI
client = OpenAI(api_key=DEEPSEEK_KEY, base_url="https://api.deepseek.com/v1")
r = redis.Redis()
```

- Page 21--

```text
SYSTEM_PROMPT = "You're an AI learning assistant on the SaaS platform, answering the user's technical questions."
def chat(user_id: str, message: str) -> str:
# 1. Get the user ' s history of dialogue from Redis
history_key = f"conv:{user_id}"
history = json.loads(r.get(history_key) or "[]")
# 2. Add the current message
history.append({"role": "user", "content": message})
# 3. LLM to plug in the full history of the user
resp = client.chat.completions.create(
model="deepseek-chat",
messages=[{"role": "system", "content": SYSTEM_PROMPT}, *history],
)
answer = resp.choices[0].message.content
# 4. Ansistant also wrote back to Redis
history.append({"role": "assistant", "content": answer})
r.set(history_key, json.dumps(history))
return answer
# The session of Alice and Bob physically isolated (differently key) in Redis, and only current users are seen in LLM programt
Dialogue
chat("alice", "I like to use Claude Code.")
chat("bob",   "You mentioned before what I like about editors?")   # There is no Alice preference in the bob program
```

This program is fully adequate when there's a small amount of user dialogue, a single session -- a lot of SaaS is on it, and there's no need for it.

What a memory frame.

But when business size and time go up, this standard approach will hit the wall in three scenarios -- the three pain points below are Mem0 in standard practice.

The real problem on it is not mem0 instead of session, but superimposed on session.

Pain point 1: Accumulation of single-user long conversations

Alice is active in your SaaS assistant for 30 days, cumulative 200+ rounds of conversation ( ⁇ 25k tokens).

API call plug 25k tokens history + hundreds of tokens new messages  ⁇  every call is made to"Retransmit History"Payment

Assume that 5 rounds of dialogue per day x 30 days x 1000 users: full platform ~ 75% of token costs are spent on re-transmitting history

Single head start token Delay following the array size O(n2) growth - 25k tokens prompt 1k tokens

Number of Levels

Common practice in industry: Slide window (most recent 20 rounds only) + Manual Windows Dialogue

Strategies. But sliding windows throw early important facts (e.g."Alice, he's a Python engineer."The quality of the manual summary

Quantification determines the quality of memory -- the poor is Alice 50th round asked."What's your name?".

Pain point 2: context rot under long context

Even if the trainees were willing to pay for long context, LLM's recall precision in long context is itself falling -- this is Anthropic.

2026 Officially studied context rot phenomenon (§ 1b has been initiated).

- Page 22--

```text
alice Talk Monday:
"I'm a Python engineer at the Alithong Lab, and I'm gonna use Long-doc RAG with Lang Chain."
"I love Cursor because LSP is the best integration."
... Cumulative to 50 Wheel ...
alice The new Friday session will be asked directly:
"What editor do I like before?"
Industry standard practice: Monday to Thursday full 50 History in a Round messages Numeric Passes LLM
Consequences:context rot——25k tokens Recall specific fact Accuracy rate around 70-80%(Claude Opus 4.6 Yes. 1M
token Actual MRCR v2 Accuracy Rate 76%)
Trainee experience: every 5 I'll take it all. 1 ♪ One answered ♪"You never mentioned it before."——It's in history.
```

Pain Point 3: Multiple / MultiAgent Status Synchronization Standard session does not represent a hierarchy

The industry session is a flat leveling review history -- it doesn't make sense."Which are the long-term preferences of the users (cross-the-borders)

What is the current Agent working state, what is the temporary state of this session (end or loss)"Here.

Speculation level.

Specific scenes:

```text
alice Yes. web Use"Assistant teacher Agent"Talk. RAG(Should be shared across ends alice It's... Python Preferences + Assistant teacher working
state)
↓ Cut mobile End, use"Recommendations Agent"Find. Multi-Agent Courses
Practice in industry: all content is in one copy alice It's... conversation history Lee.
Consequences:
- alice Yes. web End"Lang Chain"It's a lot of stuff. mobile End"Recommendations Agent"prompt → Error Recommendations
LangChain Introduction
- If you want to be quarantined, Agent,We have to build an extra layer of our own. agent_id → conv_id Map, double the amount of work.
- Cross Agent Share alice It's..."Like Python + simple deployment"You're gonna have to build another layer of yourself.
user_preferences Table
```

The real location of Mem0

Mem0 is not a substitute for per-user session (the one that continues with Redis / Postgres), but superimposes on the standard session

It's..."Structured long-term memory layer":

| Role | Standard practices in industry | Mem0. What do you put on it? |
| --- | --- | --- |
| History of short-term dialogue (current)<br>Session / Recent N Round) | Redis + conversation id<br>_ | No substitute -- continue with session |
| Long-term user facts (preference /)<br>Identities / Long-term objectives) | ♪ ♪ No-- just let LLM be long ♪<br>Check it out. | ⁇ Mem0 extracts into structured fact, press<br>query smart recall top-k (5-10) |
| MultiAgent / Multi-end | ♪ And I'll be back in a minute ♪ | Four-range memory model (user id /)<br>_<br>agent id / run id / app id)<br>_ _ _ |
| Category archive and precision retrieval | ⁇  None | ✅ Custom Categories |
| Batch Governance / Decay Cleaning | ⁇  Manual scripts | Get all + metadata time filters+<br>_<br>delete |

- Page 23--

Real evolution path:

```text
Programme 0:Nothing. Every time. API Callback Full History               ← Minimum industry threshold
Programme 1:Slide Window + Manual Summary                                ← Secondary-level programmes in industry
Programme 2:RAG over conversation history(Quantified History + Call back)  ← Intra-industry progression programmes
Programme 3:Use it. Mem0 Specialized memory frame                             ← This section is about to be demonstrated.
```

The next three steps will be to run the unsolved problem with Mem0 -- note the demonstration's Alice / Bob / carol.

I'm talking to you."Long-term fact extraction + multi-user + more Agent isolation"When the scene is compressed, it's shown in the course of the open class, not in three.

User demo Mem0 resolved"User isolation"(User isolation Redis has done it).

### Step 2: Foundation - use m.add() to structure dialogue into long-term fact

1+2 (long dialogue context explosion + context rot), Mem0 core action: let dialogue be extracted

The phase is settled into structured long-term fact - LLM no longer looks at the original conversation history but only at a few relevant facts recalled by Mem0.

6 noodles per user"Introduction + Workground + Preferences"Talk, let Mem0 do a real extraction, look at the long constext.

How it was compressed into a fact library.

Note: The role of ourr_id here is:"Call user attribution tags for fact"_M.search() press user_id

Back to the user's fact library, and the Redis session separation mechanism for step 1 is two dimensions (the former manages)"Long-term fact attribution"After,

Master."Historical attribution of short-term dialogue". . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

```text
# Demo_2c_resolution.py's core
PROFILES = {
"alice": [
"I graduated undergraduate from the University of Science and Technology in China. I was admitted to the University in 2021.",
"I'm a senior Python engineer at the basic infrastructure team of the general lab.",
"I particularly like to use Claude Code to think structurally, more than Cursor.",
"I don't like overly abstract frameworks, black box systems give me headaches.",
"I'm in charge of an in-house knowledge, Agent, for the sales team, to support multiple rounds of dialogue.",
"I want to be promoted to P-7 this year, and I need a full Multi-Agent project.",
],
"bob": [
"I'm Bob Chen, the Python engineer who's been calling the anti-fraud team, 31 years old this year.",
"I've been writing on the back end for over four years, and I've had a lot of experience with this big model, but this is completely new.",
"Anti-fraud requires real time and LLM reasoning delays cannot exceed 200 ms.",
# Article 6
],
"carol": [
"I'm undergraduate Qinghua, Master Stanford C.S., who, on my return home, was the manager of the telecommunication products and the byte technical director.",
# Article 6
],
}
for uid, items in PROFILES.items():
msgs = []
for txt, reply in zip(items, ASSIST_REPLIES[uid]):
msgs.append({"role": "user", "content": txt})
msgs.append({"role": "assistant", "content": reply})
res = m.add(msgs, user_id=uid)            # ⁇  Key: user_id completely quarantined the three men
facts = [ev for ev in res["results"] if ev["event"] == "ADD"]
```

- Page 24--

Critical Operations: Must Run After rm-ref ~/.mem0 /private/tmp/qdrant. Mem0 Defaultly places metadata

~.mem0, but the qdrant vector is defaulted /tmp/ qdrant - only clears the former will leave the old fact residual and contaminate

Only the first of the three users will be able to make a normal ADD, the last two will be misjudged by the LLM"Exists".

Run results (21 facts all completed and automatically translated):

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-36.png)

There are several points worth looking at:

1. The last of the conversations, "P7+Multi-Agent Project" was broken down into more detailed facts.

Disassemble"P7 Objective"and"Need to deliver a Multi-Agent project"Two facts. This is Mem0 V3"Atomization of Information"Features

— Multiple dimensions of independence in one sentence are to be broken into several facts.

2. Of the seven cases of bob,"31 years + Python Engineer + Information against fraud"Merged into an information-intensive fact. Same

The properties associated with the strong in the sentence will be packaged and the weak related will be divided - the criterion for the division will be determined immediately by LLM at the time of extraction.

3. seven cases of carol "Carol" Start (no) "User"Because she gave a name in the first.

I gave them names, but only for the first one. "Bob Chen"We'll use it later. "User"- This little instability with consistent names, is...

Mem0 default prompt common phenomena on deepseek do not affect retrieval.

4. All 21 facts are in English - this is Mem0 default programt (V3 ADDITIVE_EXTTRACTION_PROMPT)

. Use_input_language default False for downstream effect. If Chinese fact is needed, build a custom manually

Prompt or replace the old version of Mem0.configs. prompts with USER_EMORY_EXTTRACTION_PROMPT.

### Step 3: Basic validation - Draw top-k related fact by user with m.search()

Step 2 has deposited the dialogue into the fact library. The key reading behavior is verified below - for the same sentence query, Mem0 for each user

Fact Curly independently does semantic searches, returning only to the user's relevant fact. This step corresponds to step 1 pain point 2 solver: main LLM

Prompt does not fill full dialogue history, only top-k recalls the relevant fact.

```text
# demo_2c_search_isolation.py
QUERY = "What are the key technical challenges encountered in the work?"
for uid in ("alice", "bob", "carol"):
hits = m.search(QUERY, filters={"user_id": uid}, version="v2")
for h in hits["results"][:3]:
print(f"  score={h['score']:.3f}  {h['memory'][:90]}")
```

- Page 25--

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-37.png)

Each user has access to the query-related top-3 fact and only comes from its own fact library:

| user id<br>_ | Top-3 fact theme |
| --- | --- |
| alice | Advanced Python Engineer / Sales Team Knowledge |
| bob | LLM Reconstruct / Go Four End Experiences |
| carol | Node.js + React technology warehouse / telecommunication byte experience / domestic compliance requirements |

Step 1 here, pain point 1 + 2 core closed loop has run through -- dialogue has been extracted and deposited to act and query has been called back top-k

– LLM no longer needs to find its own things in 25k tokens long context. Alice cumulative 200 rounds of dialogue to ask questions, Lord

LLM policy requires only five to ten relevant facts (approximately 500 to 1000 tokens), saving money and avoiding context rot.

2.0 API Key Irons: Must Write m.search(query, fillters=){"user_id": uid}, version="v2") .

m.search (query, user_id=uid) for Mem0 1.x is 2.0 no error - it returns the whole user's mix

Go. This silent fallback is § 2b, the easiest pit to step on when upgrading Mem0.

Here's the base."Extract + Callback"The closed ring is done, but the pain of step 1 is not yet in 3 (more Agent / multiple levels)

Solve -- user_id is just the first dimension of Mem0's four-range memory model. The next three steps are to expand Mem0 in the product.

Levels actually perform three core functions of differentiated value - four-range memory model / Custom Categories / Production governance.

### Step 4: Core function 1 — Four-range memory model (user_id / agent_id /
run_id / app_id)

Our_id is just the first dimension of Mem0 four-range memory model. SaaS product structures usually require more finer particles -- the same user.

The status of the different Agent/ Different Session/ Different App end should be isolated. Mem0's four-scales allow individual examples to be carried simultaneously

Four quarantine dimensions.

Semantics of four scopes

| Scope | Separating Particle Degrees | Typical application |
| --- | --- | --- |
| user_id | An independent user memory. | Cross-session enduring personal preferences (stepping already)<br>2-3 Presentation) |
| agent_id | Different from the one user<br>state quarantine | SaaS Platform MultiAgent Services (Associate/ Recommended/ School)<br>Yes, Agent. |

- Page 26---

| Scope | Separating Particle Degrees | Typical application |
| --- | --- | --- |
| run_id | Short-term memory of individual assignments | Working memory, over.<br>Then you can throw it away. |
| app_id | Application-level naming space | Same company Web / Mobile / Desktop / Segregation |

Combined use in production scenes

```text
# The student Alice launched a question session at web-based assistant Agent
m.add(messages,
user_id="alice",
agent_id="tutor",
run_id="session-2026-05-14-001",
app_id="learnsmart-web")
# Combining business needs when searching
# Case A: Individual preferences of the participants (cross angent / cross run, long-term personalized core data)
m.search("Learning preferences", filters={"user_id": "alice"}, version="v2")
# Case B: Working memory for this question session
m.search("The question I just asked.", filters={
"user_id": "alice",
"run_id": "session-2026-05-14-001"
}, version="v2")
# Case C: Alice, all interactions under assistant Agent (exclusion of recommended/ proofreading Agent contamination)
m.search("The history of the assistant teacher dialogue", filters={
"user_id": "alice",
"agent_id": "tutor"
}, version="v2")
```

Presentation: Feed two anent_id to watch working state quarantine

```text
# Alice used the assistant teacher Agent to learn long-doc RG
m.add([
{"role": "user", "content": "I'm trying to fix Long-doc RAG in Lang Chain. It's not working."},
{"role": "assistant", "content": "I'd like to suggest that we try it."},
], user_id="alice", agent_id="tutor")
# Alice is also using the Recommended Age to find Multi-Agent system resources.
m.add([
{"role": "user", "content": "Recommend some good lessons for Multi-Agent"},
{"role": "assistant", "content": "..."},
], user_id="alice", agent_id="recommender")
# Agent Search: get along-doc RAG / radioarchical chunking
print(m.search("Alice, what are you studying?",
filters={"user_id": "alice", "agent_id": "tutor"}, version="v2"))
# Recommended for search under Agent: get Multi-Agent related fact
print(m.search("Alice, what are you studying?",
filters={"user_id": "alice", "agent_id": "recommender"},
version="v2"))
```

- Page 27--

```text
# Unlimited angent Retrieval: Cross Agent to look at Alice's full learning status (applies to cross Agent synergism)
print(m.search("The study of Alice.",
filters={"user_id": "alice"}, version="v2"))
```

Why is this the cornerstone of SaaS's product architecture?

Without angent_id, all Agent shares the same fact library of Alice -- recommended Agent will get Alice as a tutor.

In Agen"Debug LangChain"Card points, error recommendation."LangChain, introductory class."_But Alice is recommending Agent at this time

It's a goal."Multi-Agent". angent_id quarantine keeps every Agent working state from polluting each other, while

The user_id level's personal preferences are still divided over the Agent sharing -- this kind of"Personal preference sharing + operational independence"The two-tiered structure is SaaS.

Agent's product architecture is key.

Run_id for a subsecond response scenario - working memory()"What were we talking about?

Step"Run-end clean-up to avoid contamination of long-term memory. App_id for cross-segregation-web-end dialogue and mobile-end

Dialogue can be independent, or can be shared with user_id on the way across app.

### Step 5: Core function 2 — Custom Categories + filter search by category

Default Mem0 extracted fact is flat - the 50 conversations of Alice were drawn to 50+ fact, they are not visible in the vector library

. Only by"Semantic Similarity + recernity"Recalls cannot be accurately screened by operational dimension.

Give me a little more details: Agent, when he wants to give Alice the information, he wants to see the history of Alice.

) do not want to look at Alice 's weekends preference -- but default search does not distinguish between these two categories, and is not affected by fact, recommended quality

The discount.

Custom Categories is Mem0 's engineering answer to the production environment - declare business categories at m.add() and press when searching

Mediadata filter.

```text
# 1. Declaration of custom categories when configured
config = {
"llm": {...},
"embedder": {...},
"custom_categories": [
{"name": "technical_stack",     "description": "Technology warehouse preferences (languages, frameworks, jobs)
(in thousands of United States dollars)"},
{"name": "learning_history",    "description": "Learning history (with knowledge) / Where's the card? /
Study path)"},
{"name": "personal_preferences","description": "Personal preferences (communication style, time, long term)
(Target)"},
{"name": "work_context",        "description": "Workground (teams) / Item / Online.
(Processs)"},
],
}
m = Memory.from_config(config)
# 2. When feeding into the conversation, let LLM be classified simultaneously.
m.add([
{"role": "user", "content": "I love Cursor because LSP is the best integration."},
{"role": "assistant", "content": "..."},
], user_id="alice")
# Fact: "User prefers Cursor for LSP integration"
# Auto-categorization: categories=['technical_stack']
m.add([
```

- Page 28---

```text
{"role": "user", "content": "I'd like to get a P-7 this year. I need to deliver a Multi-Agent project."},
{"role": "assistant", "content": "..."},
], user_id="alice")
# Fact: "User aims for P7 promotion and needs a Multi-Agent project"
# Auto-categorization: categories=['learning_history', 'personal_preferences']
# 3. Precision screening by category during retrieval
recommend_context = m.search(
"Recommended learning materials",
filters={"user_id": "alice", "categories": ["learning_history"]},
version="v2"
)
# • Recall history-related facts without being interfered with by means of irrelevant content, such as weekend events
style_context = m.search(
"User communication preferences",
filters={"user_id": "alice", "categories": ["personal_preferences"]},
version="v2"
)
# ⁇  For Agent to adjust the response style
# Cross-category search (business cross-section)
plan_context = m.search(
"Learning planning",
filters={"user_id": "alice", "categories": ["learning_history",
"work_context"]},
version="v2"
)
# ⁇  Also Recall History + Work Background for Agent
```

Contrast: Noise when the categors are not used

```text
# Default search (without cases)
hits = m.search("Recommended learning materials", filters={"user_id": "alice"}, version="v2")
# Top-5 mixed in:


#   "User uses Cursor"                                  ⁇ technic_stack

`Current)`

#   "User watches funny videos on weekends"             ❌ personal_preferences

`(# Shouldn't have come #`

#   "User wants P7 promotion"                           ⁇ Learning_history

`Current)`

#   "User has 5 years Python experience"                ⁇  technical_stack (marginalization)

`Off)`

#   "User joins Alibaba via 2021 campus recruitment"    ⁇ work_content (not supposed to happen)

`# Master, LLM, get this pile of stuff and recommend quality discounts.`

Why? categories It's a production requirement.

Back §1c Limits 4 It's... 97.8% junk Problem——Gene is default. prompt Put!"What's worth remembering?"Give it all to me. LLM.Custom

Categories It's an engineering constraint to this limitation:"Classification by operational dimension"As a hard constraint at the extraction stage, Jean-Face. LLM I'm smoking. fact

The production environment is usually used. 4-8 Category, Override 90% Business scene——The rest."Unclassified"

fact Take the default channel without affecting the main path.


## Step 6: Core function 3 — get_all + metadata time filter +

## Delete Governance (in combination with information evolution)

Operationalization of the production environment Mem0 There's two things you can't get around.——Existing fact Bulk management (by time window) / Press score / Cleaning up by category)+

Governance of old and new contradictions (no automaticity) DELETE And what does it do? This steps together into a complete governance chain demonstration.
```
6.1 Information evolution scenario: alice jumper

The user's state in the business scene will change: alice to P7, jump, change the toolbox. Mem0 how to handle this."New things that contradict the old fact

Minoru"?

```text
# demo_2c_evolution.py
# Watch in front of the slot
hits_before = m.search("Alice, what company is it now?",
filters={"user_id": "alice"}, version="v2")
# Feeding new facts.
m.add([
{"role": "user", "content": "Actually, I'm out of Ari. Next month. Anthropic China Office
Room."},
{"role": "assistant", "content": "Congratulations, Anthropic. The Chinese office is a new opportunity."},
], user_id="alice")
# After jumping the chute, search the same question.
hits_after = m.search("Alice, what company is it now?",
filters={"user_id": "alice"}, version="v2")
```

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-38.png)

Observations:

1. Feed in."I'm leaving Ali."⁇ Mem0 ADD new fact "User left Alibaba and will join

Anthropic's China office in June 2026" .

2. Old fact "User works at Alibaba's Tongyi Lab" There is still no automatic Delete.

3. After jumping, search the same question, Top-1 is new fact (score 0.493), Top-2 is old fact (score 0.414) --

The two contradictory facts coexisted and were ranked in relation to relevance.

- Page 30---

This is Mem0 2.0 V3 ADDITIVE_EXTRACTION_PROMPT design trade-off -- do only ADD, do not

UPDATE/DELETE. The first sentence of this program in the source code is: "Your sole operation is ADD" . 1.x Ages have

Automatic UPDATE/DELETE Decision (FACT_RETRIEVAL_PROMPT + DEFAULT_UPDATE_MEMORY_PROMPT)

Step), 2.0, replace it with ADD-only single-step line, on the grounds that"Recall rates take precedence over consistency".

The cost is: the operator needs to clean up the expired fact. If the Agent system is sensitive to consistency (e.g. based on"User Current Public

Division"We can't just use Mem0's search results -- add one layer to it."Press Created_at to get the latest

+ LLM summary to heavy", or scrutinise history tune m.delete().

```text
# Minimal manual cleanup of old fact
old_alibaba = next(h for h in hits_after["results"]
if "Tongyi Lab" in h["memory"])
m.delete(memory_id=old_alibaba["id"])
```

6.2 Batch Governance: Get_all + Metadata Time Filter

The management of the production environment cannot be done manually by delete — the following is the bulk management of the script skeleton that is commonly used to operate the SaaS platform:

```text
# Lists all the facts of a user (ordered by created_at)
all_facts = m.get_all(filters={"user_id": "alice"}, version="v2")
print(f"Alice is currently in the same group {len(all_facts['results'])} bar")
for f in all_facts["results"]:
# Each fact customta: id / memory / cases / score / crimed_at /
updated_at
print(f"  [{f['created_at'][:10]}] {f['memory'][:80]}")
# 2. Cleaning old fact by time window (e.g., cleaning low value 90 days ago)
from datetime import datetime, timedelta, timezone
cutoff = datetime.now(timezone.utc) - timedelta(days=90)
for f in all_facts["results"]:
created = datetime.fromisoformat(f["created_at"].replace("Z", "+00:00"))
if created < cutoff and f.get("score", 1.0) < 0.5:
# 90 days ago + low importance cleanup
m.delete(memory_id=f["id"])
# 3. Reclassify by batch (commonly used when the Custodian Categories upgrade)
# Example: Take 'personal_references'"Tool preference", and then reset to 'technic_stack'
hits = m.search("Tool preference", filters={
"user_id": "alice",
"categories": ["personal_preferences"]
}, version="v2")
for h in hits["results"][:10]:
# Re-feeding, reclassification of LLM (with new categories configuration)
m.delete(memory_id=h["id"])
m.add([{"role": "user", "content": h["memory"]}],
user_id="alice")  # Retract under new configuration + automatically group
```

- Page 31---

6.3 Governance counterpart § 1c Limitation 4 Forgetful strategies

Go back to §1c limit 4 the iron law - no memory system to fully solve the forgotten problem.

Probability. Mem0 's governance programme does not automatically forget, but gives the operator a complete operational interface (get_all / metadata time)

Filter / delete / reclassification. The production side is usually accompanied by a curon running script on a regular basis, combined with the §1c presentation of Generative

Agents Trigener Retrieval formula (recency x import x relevance)"Press score+ Timewindow Cleanup"- That's it.

Put!"Automatically forget."The problem turns into..."Engineering governance"Standard paradigm of the problem.

### Step 7: Em0 is embedded in the real code skeleton of SaaS assistant teacher Agent

Put the six-step together -- one full."SaaS Assistant based on Mem0 Agent"Bones. Each student asks a question: use the four first.

Wrap the filer and pull the user's relevant fact, type the system program, and let LLM answer; and finally write back to Mem0 for this conversation.

```text
def serve_learner(user_id: str, question: str,
agent_id: str = "tutor",
run_id: str = None) -> str:
# 1. History from Mem0 of user-related fact (four-range filler combination)
#    Our_id will pass the core of the cross-session personalization
#    Agent_id Optionally Separated from Agent
#    Categories Optional Quickly Filter by Business Dimension (recommended for learning_history, chatting)
personal_preferences)
filters = {"user_id": user_id, "agent_id": agent_id}
if "Recommendations" in question or "Learn." in question:
filters["categories"] = ["learning_history", "technical_stack"]
```

```text
hits = m.search(question, filters=filters, version="v2")
context = "\n".join(f"- {h['memory']}" for h in hits["results"][:5])
# 2. Construct a system program (includes only the relevant fact under this user, this entry_id)
system = f"""You are. SaaS Platform. AI Teaching assistant, serving users {user_id}.
The following are known facts about the user:
{context}
Please respond to these facts on a personal basis, without mixing information with other users and without responding in a general manner."""
# 3. LLM generation of responses
resp = ds.chat.completions.create(
model="deepseek-chat",
messages=[
{"role": "system", "content": system},
{"role": "user", "content": question},
],
temperature=0.0,
)
answer = resp.choices[0].message.content
# 4. Write back to Mem0 as a follow-up memory gain
#    Bring run_id to make this session temporary working memory independently clean-up
m.add([
{"role": "user", "content": question},
{"role": "assistant", "content": answer},
], user_id=user_id, agent_id=agent_id, run_id=run_id)
return answer
```

- Page 32--

```text
# Question under assistant teacher Agent in Bob (sequent case of echoing step 1)
print(serve_learner("bob", "What editor do I like to use?", agent_id="tutor"))
```

Real run result:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-39.png)

Watch this output:

1. Mem0 retrieved four pieces of fact that all belonged to Bob himself - Tencent Anti-Fraud Engineer Python, not like

LangChain, 4 years Go Back End Experience, LLM newcomers. Alice's Cursor/ Claude Code preferences and Carol's

Node.js technology vault was completely absent.

2. Agent's answer is based on these four facts extrapolated by Bob using Vim -- this is LLM-based."Go Engineer + Against Heavy Python Box

Argument + Performance Prejudice"It's a reasonable inference (Vim is a common choice in Go Circle). Bob's fact does not mention it explicitly.

Editor, but in the right direction, no step 1 has emerged that favors Claude Code with Alice's string.

Back to step 1 to compare the serial cases:

| Dimensions | Step 1 | Step 5 Access Mem0 |
| --- | --- | --- |
| The same question"Bob said hi.<br>What editor?") | Claude Code | Vim (Go + Sex based on Bob)<br>I can't say it's a good idea. |
| Whether or not to serial | Yes. | Yes |
| Context Length | 9 user-wide history | 4 Bob exclusive |
| Extensionability | The number of users is worse (O(N)context increases)<br>Long +context rot) | Not related to number of users (each time)<br>Only top-k) |

One side of production: m.add() of step 4 triggers an LLM call ( ⁇ 3-5 seconds). If the passenger is a guest

Request a subsecond response and suggest that this step be moved - asyncio.create_task (m_async.add(...)) immediately

Returns answer to the user to write memory to run backstage. Mem0 provides the AsyncMemory class, how to call with

Memoory is perfectly consistent.

### What did this section do / do nothing + apply scene judgement

Summary of outputs in this section

| It's a demonstration. | Presentation Points |
| --- | --- |
| The plan is to hit the wall under the SaaS. | System program plugged in full context string + constext<br>rot |

- Page 33--

| It's a demonstration. | Presentation Points |
| --- | --- |
| Base: user_id unidimensional isolation | 3 User Independent Fact Library under the same Mem0 instance |
| Core function 1 Four-range memory model | We have a group of people who are not allowed to use this technology, and who are not allowed to use it.<br>SaaS Product Architecture |
| Core function 2 Custom Categories + by category<br>Filter | Force business classification at extraction stage, search precision |
| Core function 3 get_all + metadata past<br>Filter +delete Governance | Production and operation interfaces,"Automatically forget."Convert"Engineering governance" |
| Full SaaS Assistant Agent Integrated Bones | service_learner function + four-range filler + cases<br>Filter |

Apply scene judgement

Mem0 fit for scenario - the core feature is"Personal preference / cross-session personalization / SaaS multi-user":

AI Learning Assistant / Custom GPT / Personal AI Assistant (Character.AI class)

⁇  Visitor service SaaS

⁇  Recommended system (recommended based on long-term interest image generation under user_id)

⁇  MultiAgent collaboration (different Agent sharing personal preferences, working state)

Open source replacement for the Anthropic Memorial Tool / OpenAI Conference memory

Mem0 is not a suitable scenario -- it's better to use another faction:

• Strongly consistent state systems (e.g. financial transactions/ compliance audits) - ADD-only side effects + conflicting facts exist

error;select Letta or Zep (temporal-graph)

Knowledge management / Personal repo (e. g. Obsidian-style deposition of notes) - no readable markdown / no

glit controllable; selecting gbrain

⁇ stateful anent runtime (e. g. long-duration running, observable Memoory Pressure trigger) - None

working context real-time visible; choosing Letta

⁇  Heavy multi-hop relationship reasoning (e. g. intellectual mapping construction) - OSS default no graph store; choose Cognee or

Zep

• Audit / Compliance to trace the writing history of each fact - m.add() Blackbox, process not retroactive; selection of document pie

(GBrain / OpenClaw memory-wiki)

§ 2d will list all of Mem0's."It's not open."Interface (m.update() / m.get_all() full parameters / remote Qdrant)

Toggle / Mem0 Cloud access / Graph Memory Pro features) to expand as needed when reusing this section code skeleton.

## § 2d Mem0 quick check.

§2b / §2c demonstrates the three core APIs of Mem0 (add / search / delete) and user_id in isolation of one dimension. This section places

The remaining capacity of Mem0 - Level 3 isolation, vector backend switching, Mem0 Cloud, mainstream integration - compressed speed sheets, easily available

The development is continued by Tuso.

- Page 34---

### Level 3 memory isolation

The add / search / get_all / delete receives three separate scope fields for Mem0. Grouping is a three-tiered partition

Off:

| scope word<br>Paragraph | Role | Typical business scene |
| --- | --- | --- |
| user_id | Separating the memory of different end users | Customer service Agent multi-client, copilot multi-service<br>Developer |
| agent_id | Separate multiple accesses to the same user, Agent | A user uses both "mail assistant" and "code."<br>Hand, the two sides of the story are divided. |
| run_id | Separated from the same (user id, anent id)<br>_ _<br>Multiple sessions | Long-term business with the field, each task run one independent<br>Run, avoid crossing the line. |

```text
# Example: Alice uses both Mail Assistant and Code Assistant
m.add(messages, user_id="alice", agent_id="email_assistant")
m.add(messages, user_id="alice", agent_id="code_assistant")
# Seech only looks at the fact that the "Code Assistant" doesn't get the mail assistant's content.
m.search("A tool preference for Alice", filters={"user_id": "alice", "agent_id":
"code_assistant"}, version="v2")
# Add run_id further quarantine to current task
m.search("...", filters={"user_id": "alice", "agent_id": "code_assistant",
"run_id": "task_2026_q1_refactor"}, version="v2")
```

The isolation particle size is determined by the caller - Mem0 does not require all three layers to be filled. The fields are filled in when dd, and the search is used

The same field filter, the rule is symmetrical.

### Full API Table

| API | Role | Key parameters |
| --- | --- | --- |
| Memory.from_config(config) | Create Memoory<br>Example | llm / embedder / vector_store<br>/ history_db_path /<br>custom_instructions |
| m.add(messages, user_id,<br>agent_id?, run_id?, metadata?) | Write New Facts | Infer=False Skipping Direct Access to Originals |
| m.add(messages, user_id, | (Default triggers)<br>LLM extract) |  |
| m.search(query, filters,<br>version="v2", limit=5) | Vector Retrieval | filters answer user/agent/run three IDs<br>Any grouping |
| m.get_all(filters,<br>version="v2") | List in scope<br>All fact | For audit/ cycle clean-up |
| m.update(memory_id, data) | Modify an entry<br>Contents | It's on the side of the operation. |

- Page 35---

| API | Role | Key parameters |
| --- | --- | --- |
| m.delete(memory_id) | Delete a fact | Complement with get_all for batch cleaning |
| m.delete_all(filters) | Press scope batch<br>Remove the service | User cancel / GDPR data erase |
| m.history(memory_id) | Checking for a fact<br>Modify History | Audit / Debug |
| m.reset() | Clear the whole thing.<br>instance of memoory | Test scenes are common |

### Vector Backend Switch

Mem0 default with Qdrant local mode (written to /tmp/ qdrant) to be replaced with any backend below, with all writing changes

config["vector_store"] :

| Backend | PROVIder Fields | Application |
| --- | --- | --- |
| Qdrant Local (Default) | qdrant (with path) | Single / Demo |
| Qdrant Cloud/ Remote | qdrant (with<br>host/port/api key)<br>_ | Production, long-lasting + polytechnic<br>Case Sharing |
| Postgres + pgvector | pgvector | PG cluster already in place, trying to harmonize<br>Store |
| Pinecone | pinecone | You want SaaS, you don't want to take care of yourself.<br>vector DB |
| Weaviate / Milvus / OpenSearch /<br>Redis / MongoDB | Provider | There's a compost, press.<br>Namespace reuse |
| Chroma / FAISS | chroma / faiss | Offline scene / embedded |

Toggle (for example, Postgres + pgvector):

```text
config["vector_store"] = {
"provider": "pgvector",
"config": {
"host": "localhost", "port": 5432,
"user": "mem0", "password": "...", "database": "mem0_prod",
"collection_name": "mem0_alice",
"embedding_model_dims": 1536,  # Text-embeding-3-small dimensions
},
}
```

- Page 36--

### LLM Switches to Embeding

LLM is consistent with the transition principle of embedding - Mem0 abstracts them into provider + OpenAI compatible config:

| PROVIder Fields | Actual backend | Remarks |
| --- | --- | --- |
| openai | OpenAI / Any OpenAI Compatibility (DeepSeek /<br>Qwen / Anthropic via Compat/ Self-deployment vLM) | Use of the subject |
| anthropic | Anthropic Native API | OpenAI.<br>compat |
| gemini | Google Gemini | Original API |
| together / groq / xai<br>/litellm etc. | Originals in each family | See mem0<br>docs |
| ollama | Local Ollama | Full offline scene. |
| huggingface | HF Transformers Local | Small model from deployment |

Common domestic combination: LLM uses Deepseek-chat (through openai program with base_url) + embedding

Text-embeding-v3 (Qwen DashScope, OpenAI compatible mode)

OpenAI embeding because of its multilingual, 1536-dimensional demo, the most stable, Qwen embeding only has to change

config.

### Difference between OSS and Mem0 Cloud

| Dimensions | OSS (self-custody) | Mem0 Cloud(SaaS) |
| --- | --- | --- |
| Deployment | pip install mem0ai<br>Use it. | - Yeah, yeah. |
| Transport | Control yourself vector DB/<br>Postgres / Backup | All Hosts |
| Supervisory authority | No interior. Add it yourself. | OAuth 2.0 / API Key System |
| Dashboard | None | Web UI See/ change fact, including audit log |
| Periodic cleanup | Write yourself, Cron. | Internal auto-cleanup policy |
| Graph<br>Memory | 2.0 Removed | Still provided (based on Neo4j) |
| Compliance | Look at the environment where you're deployed. | SOC 2 Type I certified, HIPAA-ready, SOC 2<br>Type II under audit |
| Price | Free. | Call billing by fact / API |
| Fit | Development / Small / Intranet<br>Office | SaaS / Conformity certificate required for production period / multi-tenant |

- Page 37--

Code change from OSS to Cloud: replace Memoory. from_config (config) with

MemoryClient(api_key=os.environ["MEM0_API_KEY"]) the rest of the add / search / transfer

It's completely consistent in the way.

### The current status of Graph Memoory

§2a refers to "Mem0 ⁇ g enhancement" which needs correction: Mem0 OSS 2.0 removed graph_store and available_graph

Configure item, local Neo4j integration is no longer supported. Graph Memoory is now available only in Mem0 Cloud.

If the business really needs entity-relationship level graph query ("Who's Alice's subordinate to the management?"This Traversal

Question), two current paths:

1. Cuts to Mem0 Cloud, with its graph function.

2. Use Mem0 OSS to save facts + to create an ounce relationship layer of Neo4j / KuzuDB by pressing memory_id.

### List of mainstream integrations

Mem0 has already made a set of official integrations that can be developed directly by pip access without writing itself:

| Integrated Objects | Package Name | Annotations |
| --- | --- | --- |
| OpenAI Agents SDK | Internal | Make Mem0 a memory tool for Agent. |
| LangChain /<br>LangGraph | LangChain-mem0 | LangChain Memoory intoterface's Mem0<br>Achieved |
| LlamaIndex | Inline Chat memory | Mem0Memory |
| Vercel AI SDK | Internal protocol | TS / JS Project |
| CrewAI | Inline Memoory<br>backend | MultiAgent collaboration |
| Pydantic AI | Internal | Structure Output |
| MCP server | mem0-mcp | To Claude Code/ Any MCP Client |

### When should I not use Mem0?

Put!"When will it be used?"In turn, the following scenario, Mem0, is not the preferred scenario:

| scene | It's more appropriate. |
| --- | --- |
| The main requirement is RAG."Use<br>Household preferences") | Directly use vector bank + LangChain RetrievalQA |
| Agent is needed to control the memory when it is put in / out | Letta (OS pie) |
| Operations are sensitive to coherence and intolerable"Old and new act co-exist" | Write your own fact layer, or change to Letta's working<br>context block |
| Main data carrier is markdown/ document/ code | Gbrain (documentary pie), Mem0 lost original knot after extraction<br>Structure |
| One session is enough, no cross-session | Directly with LLM |

<! - Page 38 >

| scene | It's more appropriate. |
| --- | --- |
| Full offline / Unable to move cloud LLM extract | Letta Self-host + Local LLM, or Gbrain |

### Official documentation and community resources

| Resources | URL | Use |
| --- | --- | --- |
| Project home page | mem0.ai | Comprehensive introduction, Cloud registration |
| Official documents | docs.mem0.ai | API ref, Integrating Guide, Migration<br>South |
| GitHub Repository | mem0ai/mem0 | Source, Issue, Release<br>Notes |
| OSS V2 ⁇ V3 Migration | docs.mem0.ai/migration/oss-v2-to-v3 | breaking of 1.x l 2.0<br>Change List |
| Security compliance | mem0.ai/security | SOC 2 / HIPAA Document |
| Series A Bulletin | mem0.ai/series-a | $24M Financing details, investor back<br>View |
| Papers | arXiv 2504.19413 | Mem0 vs full-context p95<br>Latency Arguments |
| State of AI Agent<br>Memory 2026 | mem0.ai/blog/state-of-ai-agent-<br>memory-2026 | Mem0 team for 2026.<br>The whole picture of the track. |

### One word for the scene.

| Operations | Go Mem0 or not | Remarks |
| --- | --- | --- |
| Multi-user preferences for the client service Agent | Straight ahead. | We're gonna need a quarantine box. |
| Copilot Multi-session Speech Developer preferences | Straight ahead. | angent_id Distinct Copilot |
| More Agent shares a client's"Clients<br>Archives" | Go + Add Yourself Heavy<br>Layer | Default ADD-only accumulates redundancy |
| Long-task internal status of Agent | Not - Use Letta | Mem0 couldn't do it working context |
| The existing markdown knowledge base is changing<br>Agent Memory | No, it's not working.<br>GBrain | Mem0 removes the original structure |
| The history of changes that need to be audited for each memory | OSS does it on its own. / Go<br>Cloud | OSS m.history() is enough to base the scene, reset<br>Quick audit needs Cloud |
