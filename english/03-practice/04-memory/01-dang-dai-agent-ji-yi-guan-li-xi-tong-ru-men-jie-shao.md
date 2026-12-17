<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/01_%E5%BD%93%E4%BB%A3Agent%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%85%A5%E9%97%A8%E4%BB%8B%E7%BB%8D.md -->

# How agent memory works

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/01_%E5%BD%93%E4%BB%A3Agent%E8%AE%B0%E5%BF%86%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%85%A5%E9%97%A8%E4%BB%8B%E7%BB%8D.md)

Follow one fact through four steps. Decide whether to save it, find it again, update it and remove it when it no longer applies.

**Discuss**  What happens when a user changes their home city?

---

## §1a opening: the AI tool you use every day is strong because they have memory systems.

### The context is everything.

After most junior Agent engineers first came into contact with LangChain / LlamaIndex, the first real pain that affected business was not the prompt project, not the RAG recall, but the -- the conversation that Agent became stupid.

Specific performances on the operational side are:

- The client's uniform, Agent, talked to the user on the 20th round, and started to forget the user's preference in the second round.

- The programming assistant did a slightly longer project, restarting the process without any recollection of the structure decisions discussed earlier.

- Agent, you have to re-post background information every new session. It's reset.


A lot of people react first."Then turn the subject window up a bit."But this road has been repeatedly false in the middle of 2025 -- the long context is not a memory system, and the engineering boundaries of the two are completely different.

And the tools that you work with every day -- Claude Code, OpenClaw, Cursor -- that make it possible to do a week-long project that remembers the demand, upgrades the version and runs your previous work stream, not just how strong LLM is, but because they each have a visible Agent memory system.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-1.png)

### Top-rate tool."Memory"Design

#### CLADE.md + Auto Memory

Claude Code is an Agent programming tool for the Anthropic official line.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-2.png)

It is designed to be a two-track "Man's Instruction to Claude + Claude's Notes":

CLUDE.md is a manually maintained command file with four fields:

- Managed policy (organizational strategy, IT deployment)
- User(~/.claude/CLAUDE.md, personal preferences)
- Project(./CLAUDE.md, Team Sharing)
- Local(./CLAUDE.local.md, private)

Claude Code will also superimpose the CLUDE.md up the directory level so that the subdirectories can partially overwrite Auto Memoory as a constant addition to Claude's notes based on user corrections and preferences, stored on a fixed path ~/.claude/projects/<project-name>/ memoory/, read only Memory.md first 200 rows (or 25KB) at startup

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-3.png)

The first thing you've written about when you built a new project, the CLUDE.md, is essentially Claude Code's Enduring Memory Carrier -- it chose the markdown file as the source of memory.



#### Memory.md/SOUL.md/HEARTEBEAT.md

OpenClaw is one of the most familiar open-source AI assistants in the country (GitHub 37.2 million stars, as of 2026-05-14).

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-4.png)

Its memory design is further divided over Claude Code:

- MEMORY.md: A refined long-term knowledge base (decision-making, interpersonal, project-level context)

- SOUL.md: Personality / Values / Constraints

- AGENTS.md: Operating rules, secure boundaries

- HEARTBEAT.md: Timed Task Schedule

- memory/YYYY-MM-DD.md: daily work memory, automatic reading of yesterday and today's notes at the beginning of the session


It's here."Notes"What exactly is it? OpenClaw considers both the content."Notes"Treatment - Agent 's history of conversations with users will be added by Agent to memory/ YYYY-MM-DD.md; project notes / decision records / documents manually maintained by the operator are written directly in structured markdown files such as EMORY.md / SOUL.md. Both types of notes are ultimately Markdown text in the file system, none of which is available."Database table"Concept.

OpenClaw folds a vector index on these markdown files - slices each note into a bit (chunk) of about 400 token (a token ⁇ , a word or half a word), leaves an overlap (overlap) of 80 token between the clips in order to avoid a break in the context, and all vectors are stored in the sqlite-vec extension of the SQLite database to allow memory queries to read both the original file and semantic search.

The common denominator of these two tools is not to hide memories in a database, but rather to put them in the file system, expressed in markdown, and to make the operator visible for editing version control. This design choice is not a coincidence, it represents an entire genre: a document pie.

### Three-part panorama overview

Some of the tools that are familiar are of different genres. This is what this class is about to create:

| Genre       | It's a common saying.                                                     | Topcase Cases                                               | Representation of items          |
| ---------- | ------------------------------------------------------------ | ------------------------------------------------------ | ----------------- |
| Auto butler pie. | Let the backstage, LLM, sneak through the memory.                                      | (Consumer-class chatbot in large quantities)                          | Mem0(55.6k ⭐)   |
| OS pie      | Let LLM itself switch memory "forgive" (suppage in/ out of operating system) | (MemGPT THROAT)                                    | Letta(22.7k ⭐)  |
| Document pie     | The markdown file is the truth.                                      | Claude Code, OpenClaw, Karpathy LLM Wiki, Cursor Rules | GBrain(15.5k ⭐) |

This section establishes a simple intuition:

> You have a memory system behind the tools you use every day, and they're not just "LLM calls much more."

### Scope of content covered in this volume

The series covers three specific outputs:

1. A three-way party comparison table - grouping the Mem0 / Letta / Zep / LangMem / Gbrain / Anthropic Memoory Tool projects by design philosophy, allowing quick comparison when team selection takes place

2. Three local deployments representing the project + core functional exercise - Mem0 / Letta / Gbrain with a real working scene around the same group of user roles (Alice /Bob / Carol three Python engineers) with a different memory of the same type of information from three flow parties

State.

3. Top-rate tool memory system classification - Claude Code, OpenClaw early, Karpathy LLM Wiki, Cursor, each of which groups, why?

The next gathering is based on these three outputs and takes a further step - giving a full source code (GitHub) for web dialogue products that can be switched between the three back ends of memory.

## §1b Agent What is Memory: Different from Context Engineering/ RAG

### Definition of a sentence

Agent Memory = Sustainable, self-evolving, cross-conference external state management.

Take this definition apart.

- Endurance: Data is in storage outside the LLM reasoning cycle (database / filesystem / vector library), process restarts without loss

- Self-evolution: Content will follow Agent 's interaction with users ADD / UPDATE / DELETE, not just static assets

- Cross-session: new session recovers when it is open, without relying on all history being inserted into the programt

- External state: relative to LLM itself"Arguments weight"and"Context"The third status.


You've got to think about it as a human being: LLM is the brain, prompt is the thing that's going on, Agent's memory is the notebook outside of the brain. The brain is limited in capacity, it's limited in attention, so humans need notes -- LLM too.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-5.png)

### Relationship: Agent Memory Context Engineering RAG

These three concepts are most easily confused for the first time, but their boundaries, objectives and life cycles are fundamentally different in engineering.

| Dimensions       | Context Engineering                              | RAG                                 | Agent Memory System                                     |
| ---------- | ------------------------------------------------ | ----------------------------------- | -------------------------------------------------- |
| Nature       | The programt assembly policy that the current reasoning calls for                   | Static Document Retrieval + Injecting Prompt          | Sustainable, evolutable external layers                         |
| Life cycle   | Single call (disappears as soon as requested)                     | Single Query (each re-research)            | Cross-call, cross-session, inter-process durability                       |
| Data sources   | User Current Message + System Prompt + Tool Results + Historical Dialogue | Pre-prepared document library (no change)          | Facts from developments during interaction with users / Notes              |
| Who's writing it?     | System Tip Engineer / Caller                          | Document preparation phase (manual or ETL data conduit) | Agent himself (Automated housekeeper / OS) or operator (documentary) |
| Issues addressed | Load maximum information in limited context                      | Allow LLM to acquire knowledge of fields that are not available   | Allow Agent to cross-session 'Remember Users '/ 'Remember Your Last Doing' |
| Typical scene.   | "Rag Results + Tool Description + History Compressed to 50k tokens" | "Manual of customer robotic survey products"              | "Agent, remember the preferences of each user."                    |

---

A simpler formulation:

> Context Engineering pipe "Put what in the program."\
>
> RAG pipe "What to find in the static library."\
>
> Agent's memory tube, "What's the dynamic build-up, when's it going into the prompt."

The three are collaborative relationships, not alternative ones.

### A common error zone: long context, oscillation, memory system.

LLM's contact window is growing longer (Gemini 1.5 Pro 1M, Claude Opus 4.6 is also declared available at 1M token), and some will say:"What's the need for the memory system? Put the whole history of the conversation in it."

This seemingly reasonable inference doesn't work on the project. There are three reasons:

**Layer 1: context rot problem (attention not evenly distributed)**

Context rot (curation of context) refers to the constant decline in the number of prompt tokens and the accuracy of the model's recall of specific information in the long context. Anthropic 2026, the official study and Chroma's Context Rot experiment, confirmed this time and again — and the more complex the task, the more the task is. Anthropic says:"Contact must be managed as a limited resource plus marginal gain diminishing.". Even if Claude Opus 4.6 (MRCR v2 (Multi-needle Retrieval v2, multi-target accurate recall benchmark) on 1M token) the accuracy rate is only 76% ( 18.5% compared to Sonet 4.5 is four times higher, but far from it."Perfect recall.").

**Layer 2: Costs and Delays (millions token not sustainable)**

Every call to plug into a million-degree token program:

- Logo costs increase by token linear value (million token call unit price is much higher)"Retrieving 1k token related memory before calling")

- First token delay significantly increased (attention matrix sizes double-growth)

- This delay is not acceptable in interactive applications (chat / programming assistant / guest service)


A comparison of measurements given in the Mem0 paper: full-content method p95 17.117 seconds delay, Mem0 p95 1.440 seconds delay - 91% decrease. Source: arXiv 250419413.

**Layer 3: Philosophy boundaries (context is instant, memory is durable)**

Even if context window is unlimited and reasoning is free, constext is still a single-twice instantaneous mode. New session opens and it disappears. Agent remembers not to answer questions."How to put more information in a deduction."♪ But ♪"How to keep the information in between calls, processes and weeks". These are two engineering questions, and the long context does not answer the second.

There's a reverse version of this error."I already have the RAG, and the memory system is gone.". The RAG is also not. The RG is a static document, and memory is a dynamic fact. The client's Agent product manual is RAG, users prefer to remember, and both are in charge.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-6.png)



### The typical structure of triad collaboration

The chart below shows how the three of us in the mature Agent system work together:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-7.png)

In a full call:

1. **Agent Memory Layer:**Recall relevant entries from the Enduring Memory (Database / File System) according to the current query

2. **RAG Layer:**Recall relevant paragraphs from the static document library

3. **Context Engineering:**Compress the two results above + history dialogue + tool description + system programt assembly into the final prompt (control within reasonable token numbers)

4. **LLM reasoning:**Generate responses based on this assembled prompt

5. **Rewrite memory layer:**After the call, we'll interact with the current round."It's worth remembering."Write back to Agent Memory Layer (Auto-Manager)

Backstage LLM extraction, OS-based by Agent, document-based by Agent markdown file)

This is a simplified model -- there are more variations between the three layers of the actual system (e.g. RAG can also check memory, Memory can also do semantic indexes). But understanding this division of labour is the basis for a subsequent selection.

### Core concepts addressed in this section

| Concept                | Definition of a sentence                                                   |
| ------------------- | ------------------------------------------------------------ |
| Agent Memory System      | Sustained, self-evolving, cross-session external state management                   |
| Context Engineering | Compress multi-source information (query/ tool/ history/ search results) to a limited policy of prompt |
| RAG                 | Retrieval-Augmented General, injected from external static documents |
| context rot         | The decrease in the accuracy of the model 's recall of specific information in the long context as the number of prompt tokens increases |
| MCR v2              | Multi-needle Retrieval benchmark v2, measure multiple target recall capabilities in long context |

## §1c RAG for memory limitations: from OpenClaw early memory.md to evolution

### Cognitive anchors

The engineers who worked on the Agent project in the country, almost all of them did the RAG.

The most common practice is to insert field document slices into vector banks (Qdrant / Milvus / FAISS / Chroma optional) and add a keyword to retrieve BM25 and combine the results of the two-way search (mixed search) into the prompt and spell them for LLM to see.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-8.png)

"hybrid retrievation" = vector recall (symmetrical similarity) + BM25 (keyword exact matching) + weighted integration. The common ratio in production is vector 70% / BM25 30%, OpenClaw ' s memolly-lancedb-pro plugin, LangClaw ' s EnsembleRetriever, LlamIndex ' s QueryFusion Retriever is all this idea. The integration phase is often based on RRF (Reciprocal Rank Füsion), which ranks reciprocally - in the penultimate order of the results and avoids direct additions to different scales - and then Cross-Encoder rerank (crossing-coding - sending query and candidate files together in one-time order, more expensive than separate codes).

For the first time, a lot of people thought,"Here, give Agent a memory."And the first reaction is -- can't we just use the history of conversation as a document and get into the same RAG pipe?

This road runs in engineering, and OpenClaw's early memory.md is the way it works. But running doesn't mean that it solves the problem -- using RAG directly as a memory system, it hits a few structural walls. This section opens up this evolutionary path.

### Phase 1: Psi programme - memoory.md+Mixed Retrieval

OpenClaw's early version (early 2026) has a very simple memory program:

- Carrier: a memory.md file (or several markdown notes under memory/ directory)

- Writing: At the end of each session by Agent himself"Something worth remembering."Add to markdown

- Index: Filling of blackdown slices (approximately 400 token / chunk + 80 token overlap) into SQLite + sqlite-vec (SQLite) official vector extension to allow regular SQLite databases to directly support vector similarities)

- Retrieval: query comes with mixed search - vector 0.7 + BM25 0.3, top-k spell back prompt


The scheme has one of the advantages of being comfortable: it looks exactly like the RAG you already know, and almost zero cognitive costs are tied up.

To measure the problems it can solve:

- After the long conversation was cut off, Agent could still find the footage of the conversation a few weeks ago.

- Cross-session, retrieving history at the start of a new session

- Deployment of simple -- SQLite + an embedding model is enough


This program is still active today in small team / personal brain scenario. OpenClaw's memory-lancedb-pro plugin (vector 0.7 / BM25 0.3 + RRF Integration + Cross-Encoder rerank) is the thicker version of the route.`github.com/CortexReach/memory-lancedb-pro`.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-9.png)

### Stage 2: Wall-to-wall - four structural limitations to memory

After a while, a few structural problems will emerge. It's not that the project was not done well, it's that the RAG model itself was designed in terms of the assumptions of the project."Memory"The scene doesn't match.

**Limitation 1: RAG hypothesis"The document library is essentially unchanged"Memory is dynamic.**

RAG's standard usage is checking."Product Manual""Policy documents""Technical documents"— These documents are written and then checked, and are updated only a few months later.

The memory is the opposite -- it's produced in every interaction between Agent and the user:

- User preferences (%1)"I like to answer in a simple manner."→"I've changed my mind again. I need to be more detailed.")

- Project Status (%2)"Today we discussed architecture A."→"I'll reject it tomorrow. Ace, switch to B.")

- User Identity (%1)"My name is Alice."→"Change of job. Now Alice Wang.")


Think of these dynamics, contradictions, and sometimes sequenced facts."Document"Into RAG, you'll hit the next question:

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-10.png)

Limitation 2: RAG does not write a strategy,"What's in there?"It's an open question.

The RAG document preparation phase has a clear process - a person or an ETL to decide which documents enter the library, and to cut them by what particle.

But there is no such process in the memory scene. The defaults of what Agent is talking to the user are all potential memories: user message, Agent response, tool call results, system message...Pretty RAG program either fully (necessarily explodes) or completely unfilled (similar to memory).

If you choose"Filling with rules"The next question is, who will write the rules that determine what to fill:

- Make people write rules, and maintain them at a high cost, and they don't cover them.

- Let LLM judge automatically."Auto butler pie."Route (see § 1d/ § 2)

- Let Agent volunteer to twrite with a tool."OS pie"Route

- Let the operator manually maintain markdown. This is the modern evolution of document pie.


That is, the emergence of the three contemporary memory genres is essentially an answer to the RAG that didn't answer."Writing Policy"Problem.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-11.png)



**Limitation 3: There is no conflict resolution and conflicting facts are recalled at the same time**

Take a specific scene. Alice said it for the first time."I'm doing back-end development."The second moon jumper says,"I'm doing the AI algorithm now."PARK Soo-rag, pour both of them into the library. Next time, ask"Alice, what does she do?"- The recall results contain two conflicting facts, and Agent probably gave the wrong answer.

The mature memory system is marked by conflict resolution:

- The LLM tool call for Mem0 will sentence UPDATE / DELETE / NOOP - find old memories similar to synonyms, compare"Information content"To decide whether to replace or add

- Zep hits each fact with a bi-temporal model"Effective Time Window"- And it's also on record."When was the fact written?"and"When the facts become effective/failure in reality"Two time lines, the old fact is marked as invalid, but physical retention (for the retrospection of time)

- Letta places core facts in a fixed-sized working context block, and angent calls proactively to cover old values by core_memoory_replace

- Document pies natural from markdown files"Coverage effective"-Agent, change the line.


PARK RAG doesn't have any such mechanism, it'll only get more and more.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-12.png)

**Limitation 4: No forgotten strategy, the noise will grow.**

It's the most lethal limit to remembering.

Mem0 itself (a much more sophisticated system than a simple RAG design) has been published by a well-known audit in the community - a user has run away in production for 32 days, accumulated 10134 memories, and after an article-by-article manual analysis, 97.8 per cent was found to be garbage - only 38 were available. Source:`mem0ai/mem0 issue #4573(Submitted by @jamebobob,2026-03-27)`. Assue gives a 5-type junk fine-discretion rag: 52.7% is boot file repeated extraction, 11.5% is heart Beat noise, 8.2% is system structure dumping, 7.4% is instantaneous state, 5.2% is hallucinating user file."Upgrade to Sonnet 4.6 does not reduce the junk ratio"— the root is the default prompt, not the LLM capability. The user then fork one and adds the term validity (user confirmation only) as a remedy.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-13.png)

The source of the waste has been identified as three:

1. Recall memories are fed back to the extraction phase, creating feedback loops - the same facts (e.g. "User uses she/her pronouns") Retracted repeatedly.

2. Mem0 default FACT_RETRIEVAL_PROMPT wrote 7 extract categories equal to"Pull out all the structured messages from the conversation."- Heart beat / cron log / NO_REPLY tag/ System configuration is fully saved

3. Missing pre-storage filters - any conversation clip is defaulted"It's worth remembering."

It's a pit where a much more sophisticated system than a simple RAG design can step on. Recall mass collapses faster if it simply injects the history of dialogue into the RAG without a mechanism of oblivion/ importance rating/ decay function.

Generative Ages (Stanford Town 25 NPC, UIST 2023) The largest legacy left to industry is a three-factor search formula - a three-factor search formula. `score = α_recency × recency + α_importance × importance + α_relevance ×relevance` , of which `recency = exp(-decay × hours_since_last_access)` It's a visible time decay, imitation from LLM, which is given 1-10 minutes at writing. The subsequent Mem0/ A-MEM search almost fully inherited this three-factor frame. Park RAG has only the third relevance -- that's why the dialogue history is going to get more and more messy.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-14.png)

### Stage 3: Evolution - Modern Memory Structure for OpenClaw (mid-2026)

OpenClaw's memory system has evolved more thoroughly over the past six months. By comparing the current image (2026-05) to the plain memory.md + RAG at the beginning of 2026, you can see what document pies do in engineering response to each of the four structural limitations -- a familiar real system that is used to understand."How the document pie counters the RAG limitations".

#### Evolution 1: from one layer to three layers

OpenClaw's current memory is in three layers (official document):

- Core Layer: MAMORY.md / SOUL.md - Long-term certified knowledge, each session starts loading to top of the program

- Working Layer: memory/YYYY-MM-DD.md Daily Work Note + active-content.md Context of the current task - Agent intermittent session sharing

- Peripheral Layer: chunk in the vector index by hybrid searching for a recall-on-demand history clip, wiki page

Autopromotion / demotion - The fact that there is a permanent high frequency access between the three levels is automatically elevated to the Core level by Agent, and the long-unvised content is reduced to Peripheral. This is an answer to document party § 1c limit 3 conflict resolution: use"Level"Replace"Overwrite"Let the important facts naturally sink up.

#### Evolution 2: from single to more memory engine

OpenClaw 2026.3+ plugin architecture (before_prompt_build hook, replacing the abandoned before_agent_start) allows third parties seamless access to memory engine. At least six are currently active in the ecology:

| Memory engine                     | Route                           | Key competencies                                                     |
| --------------------------------- | ------------------------------ | ------------------------------------------------------------ |
| builtin (default)                   | SQLite + sqlite-vec            | Zero configuration, quickest move.                                             |
| memory-lancedb-pro(CortexReach) | LanceDB                        | hybrid(vector 70% / BM25 30%)+ Cross-Encoder rerank + recency scoring |
| Image-wiki (OpenClaw official)      | Compiled wiki vaault              | `wiki_search` / `wiki_get` / `wiki_apply` / `wiki_lint` Consistency check |
| ClawMem(yoloshi)                | Hooks + MCP                    | QMD Multiple Signal Retrieving (BM25 + vector + RRF + Query export + cross-encoder rerank) + MAGMA Intent Classification |
| MemOS Cloud(MemTensor)          | AI-native crosssession memory      | Three types of memory                   |
| Cognee (official integration)                | Knowledge graph + memory + RAG | Relationship extraction + entity integration                                          |

Not when choosing."Use OpenClaw memory vs."♪ But ♪"Which one?"This is the engineering answer to the document party § 1c limit 2 for writing the policy:"What's in there?"It's a plug-in strategy for the user to choose.

#### Evolution 3: Retrieve from full text to hybrid + decay + re-align full streaming line

OpenClaw's current standard search stream (LanceDB official blog):

```text
Vector Call back. → BM25 Call back. → Hybrid Fusion (vector 70% / BM25 30%, RRF)
→ Cross-Encoder Rerank → Lifecycle Decay → Noise Filter → top-k
```

In which Lifecycle Decay uses the Weibulll Decay - high frequency/ high importance memory rankings to float, long untouched memory rankings to sink. It's a file party § 1c limit 4 - an attempt to forget the strategy (this limitation in the industry is not fully resolved, OpenClaw is a small number of people)"Visible decay function"One of the realizations of engineering).

#### Evolution 4: Scroll from all to 12-level semantic index

Community project Openclaw-Memory-architecure expands on OpenClaw the 12 layers of memory architecture - knowledge mapping with 3K+facts, multillingual semantic search (7ms GPU delayed), multicity/statility/graph-memoury three complementary plugins, activity/decay system, and domain RAG.

The details of this architecture are beyond the scope of this lesson, but its very existence proves one thing: document pie is not."rawdown"It's got a much higher ceiling than stage § 1c."Parky.md + RAG"Much higher.

**Synopsis: OpenClaw's current full picture**

See these four evolutions together: OpenClaw's current memory system is a complex of "multilayer markdown files + multiple engine can be inserted +hybrid flow lines + visible decay" -- it is still a document pie because:

- The carrier is still a file system.

- The operation is still mainly called by visible tools / hook-up trigger (not backstage LLM sneaking)

- Operator (person) can still read and write files directly (share the truth with Agent)

- This is one of the top engineering peaks of the document pie - and Mem0 "backstage LLM automatic extraction" and Letta "OS analogy + MemooryPressure" are three completely different philosophy of design.

The next section will completely dismantle the three factions.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-15.png)

### Contemporary memory systems outside RAG: five-line landscapes

After the RAG hit the wall, five main routes were explored in the industry. The differences seemed complex, and they were essentially answering the same question -- this."Medical records"Who should write, what format, when to clean up.

Using a life-style metaphor: talking as a patient's statement,"Memory"Five types of medical records."I'll write my medical records."It's a five-way street.

```text
The patient said:"This week's headache, halfway through last week, has been repeated today."
↓
┌───────────┬──────────┬──────────┬──────────┬───────────┐
① Stacking list    ② Employment AI Assistant   ③ The doctor wrote it himself.   ④ Template Filling     ⑤ Double time stamp
(Static RAG)   (Auto butler pie.)    (OS Pie.)       (Document pie)      (temporal-graph)
```

1 Static RAG as memory: all registered units piled together, flipped over the container every time. Cheap but messy.

2 Backstage LLM auto-scratch: hire an AI assistant to put together a structured medical history behind your back. Save your heart but black box.

3Agent Active Tool: Let the Doctor make every decision of his own"It's worth writing in the medical records."- Exact but tired.

4 Structured documents: Each field must be filled in, validated and lintdable with a printed medical record template. Transparently, but pre-designable.

5 Temporal-graph: standard for each diagnosis"When it is diagnosed, when it does not work."Double-time stamp. Strict but expensive.

The extent to which the five routes and the four limitations in the previous section were addressed is as follows:

| Route               | Common analogy   | Representation of items                                                     | Core changes                                                     | What are the limitations that have been addressed?                                           |
| ------------------ | ---------- | ------------------------------------------------------------ | ------------------------------------------------------------ | -------------------------------------------------------- |
| Static RAG as memory    | Stacking list   | Simple memory.md +hybrid                                 | None                                                           | Start-up option, only to address "recall history"; limitations 1-4 are not resolved            |
| Backstage LLM auto-extract  | Employment of AI Assistant | Mem0 / LangMem-background / A-MEM                            | Extract ADD / UPDATE / DELETE / NOOP Decision-Making                     | Resolution of Limitations 2: Writing Strategies; Resolution of Limitations 3: Conflict Resolution               |
| Agent Active Tool | The doctor wrote it himself. | Letta / Anthropic Memory Tool / LangMem-hot-path             | Agent Call Att's Start `core_memory_replace` / `archival_memory_insert` | Solving the limitations 1: Dynamic generation; Addressing the limitations 2: Writing the policy               |
| Structured Document         | Template Filling   | GBrain / OpenClaw(memory-wiki / Lifecycle Decay)/ Anthropic Skills | Markdown upgraded to a scheme with a schema and added lint + decay mechanism    | Addressing the limitations 2: Writing strategies; limiting 3: Conflict resolution; limiting 4: Partial mitigation |
| temporal-graph     | Double time stamp   | Zep / Graphiti                                               | Add bi-temporal effective time window to each fact                        | Resolution of limitations 3: Conflict resolution (the most stringent option)                       |

None of the routes completely solved the constraint of the forgotten strategy -- the biggest unresolved problem of the 2026 industry.

The MemoryAgentBench measurements show that all modern memory systems are in"I should have forgotten."The highest accuracy rate for the mission is only 7% (the vast majority is below 5%). Anthropic has a name on Claude Code. "Auto Dream"The function - regular consolity / dedup / prune - is still only a mitigation. OpenClaw's Weibulll decay is another engineering attempt (see § 1c above, phase 3)."Agent Memory System"But their design philosophy differs much more than the project. The next section (§1d) will pass three of the most mainstream articles - AMS, OS, Documentary - through one."Weekend Item + Multi-project Re-use in a week"The real scene is contrasted. After that section, you can see intuitively why the difference between the three is not simple to compare between the benchmark numbers.

## §1d Three-way party ratio: Auto housekeeper/ OS pie/ document pie

Mem0, Letta, Zep, LangMem, A-MEM, MemOS, MirIX, Anthropic Memory Tool -- they think they're stealing the same cake, actually."What's Agent's memory?"The answer is completely different. The contemporary Agent memory system is condensed to three main genres by design philosophy:

- Auto butler pie.
- OS pie
- Document pie

Note: This table uses a "common name" rather than an academic translation. The more precise academic names are: Memoory Manager (Automous Housekeeper), OS-style Memoory (OS), File-as-Memoory (documentary), all of which come from the engineering literature and thesis of 2025-2026.

### A real scene: a weekend project + cross-project reuse in a week

To make clear the difference between the three, let's see a real conversation -- a little bit of an AI programming assistant doing a weekend project, then next week.

Start a new project. The whole timeline is compressed in three days, but it contains four core challenges for the Agent memory system:

| Time                 | Say what?                                               | Hidden memory challenge                                               |
| -------------------- | ---------------------------------------------------- | ------------------------------------------------------------ |
| Saturday 09:00.           | "I'd like to be a personal blog, familiar with Python, and simple deployment." | **1 Writing Policy**: Which of these words should be written? The blog is the project state, the "Python Cure" is the user preference, the "simplified deployment" is the condition – how do you cut the particle? |
| Saturday, 10 a.m.           | (AI recommends FastAPI + Docker)                         | —                                                            |
| Saturday, 15:00.           | "FastAPI deployment is too complicated. Let's change the flash."                  | **2 Conflict resolution**: How does the morning "FastAPI Decision" cover? Is it a new one or is it old? |
| Sunday, 10 a.m.           | "What was the frame we finally used last time? The database still uses PostgreSQL?" | **3 Crosssession Callback**: The process has been restarted once, and the memory is still there? Will the conflicting facts return at the same time? |
| Sunday 14:00           | "Change the database to SQLite. PostgreSQL is too heavy."            | **2 Second conflict + evolution of decision-making chain**(FastAPI → Flask,PostgreSQL → SQLite) |
| Monday 09:00 (one week later) | "Start another project, simple todo list, recommended by the technology vault?"   | **4 Cross-project reuse**The blog project is over, and the next project will remember "This user likes Python + Light Bar." The project needs to be switched, but the user prefers to continue across the project. |

These five lines of dialogue hide all the core issues of Agent's memory system.**Writing policy/ conflict resolution/ crosssession recall/ cross-project reuse**And the answers from the three factions are completely different. The following one by one.

### Ideas one: Auto-Managers Pie - Backstage LLM Sneaks the fact sheet

Mechanism: m.add (messages, user_id) ="zhang"Call, backstage, LLM, get the message structured."Facts"(fact) Enter. The next query will be to retrieve similar facts from a vector search and spell back into the main LLM prompt. The extraction process is not visible - so-called"Auto butler.".

Writing path (key code in the weekend project scenario):

```text
# Saturday, 0900. Message in.
m.add([{"role":"user", "content":"I'd like to be a blog, familiar with Python, like a simple deployment."}],
user_id="zhang")
# Backstage LLM pulls out 3 sheets fact:
#   "User is making a personal blog"
#   "User is familiar with Python"
#   "User prefers simple deployment"
# Saturday, 15:00. Decision-making changes
m.add([{"role":"user", "content":"Let's change Flask."}], user_id="zhang")
# Mem0 V3 Default ADD-only -- Keep Old "decided FastAPI" + Add "decided Flask"
# The paradox of the truth.
# Sunday 14:00 Second Decision Making Change
m.add([{"role":"user", "content":"Change database to SQLite"}], user_id="zhang")
# Another new fact library - three facts co-exist (PostgreSQL / SQLite / Flask / FastAPI)
```

Read Path (Sunday 10 Query)"What kind of frame is it?" Agent how to answer:

```text
# Master Agent, do you have a problem?
user_query = "What was the frame we finally used last time? The database still uses PostgreSQL?"
# Step one: transfer m.search to recall the facts
relevant_facts = m.search(user_query, filters={"user_id":"zhang"})
# Recall to the top-5 in order of similarity (default V3 without visible timetamp):
# [
#   "User decided FastAPI"        (similarity 0.89),
#   "User decided Flask"          (similarity 0.87),
#   "User prefers simple deploy"  (similarity 0.72),
#   "User uses PostgreSQL"        (similarity 0.85),
#   "User changed to SQLite"      (similarity 0.83),
# ]
# Step 2: spell back the callback fact back to the main LLM program
prompt = f"""_Other Organiser{user_query}
Known facts:
{format_facts(relevant_facts)}
Please answer the user's question."""
answer = main_llm.complete(prompt)
# Lord LLM sees the contradictory facts."Which is more specific / which is like the latest decision"Guess--
# Measure: Framework question answer probability ~70%; database question answer probability ~65%
# Answers when you fail. "You first decided to use FastAPI." Or list multiple options for user confirmation
```

Monday, 09:00, new projects are used across projects:

```text
m.search("Recommended technology vault", filters={"user_id":"zhang"})
# Facing"User is familiar with Python", "User prefers simple deployment")
# Automatic cross-project recall - shared with user_id without additional configuration
# But the old project's specific decision-making (Flask/SQLite) could also be recalled to the cross-project noise.
```

Performance on four challenges:

| Challenges              | Performance               | Annotations                                                         |
| ----------------- | ------------------ | ------------------------------------------------------------ |
| 1 Writing Policy        | It's all automatic.           | Backstage, LLM decides what to smoke and how to cut.                            |
| 2 Conflict resolution        | ♪ There's a contradiction ♪         | V3 Default ADD-only, master LLM recall with FastAPI + Flask (time order accuracy 60-75%) |
| 3 Crosssession Callback | ⁇  Persistence           | Factual inventory in vector bank, new session direct `m.search()`               |
| 4 Cross-project reuse      | ⁇  Automatic (including side effects) | The same `user_id` The bottom preference is automatic sharing, but the old project noise will be recalled.          |

Cost: Black box -- do not know what Mem0 is smoking by default, do not draw right. Mem0 runs in production for 32 days, 97.8% of the 10134 memories may be garbage (§ 1c limit 4), that's what this is."No brain infusion."Side effects of routes.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-16.png)

### Ideas Two: OS-Agent Active"Switch Out"

Mechanism: Compare LLM's contact window to RAM, external databases. Disk. Agent has its own initiative to maintain a fixed size working contact block - core_memory_replace overlays old values, archival_memory_insert archive unused facts, and archival_memory_search recalls history.

Writing path (key code in the weekend project scenario):

```text
# Saturday 0900
agent.tool.call("core_memory_append", label="human",
value="Familiar with Python; prefers simple deployment")
agent.tool.call("core_memory_append", label="project",
value="Personal blog; framework: FastAPI")
# Saturday, 15:00 Decision Change - Active Replace instead of Add
agent.tool.call("core_memory_replace", label="project",
old="framework: FastAPI", new="framework: Flask")
# Working const. There's only Flusk, FastAPI, gone.
# Sunday 14:00 Database decision-making changes
agent.tool.call("core_memory_replace", label="project",
old="database: PostgreSQL", new="database: SQLite")
# Project block current values: Personal blog; tradework: Flusk; database: SQLite
# End of Sunday Pressure Trigger Old Item Page out to archival
agent.tool.call("archival_memory_insert",
content="Project 2026-W19: blog (Flask, SQLite, Docker)")
```

Read Path (Sunday 10 Query)"What kind of frame is it?" Agent how to answer:

Lettta's core reading mechanism and Mem0 are completely different - it does not search only when searching, but keeps working context in the program. Agent sees prompt on each round automatically contains:

```text
system Command
+ persona block(Agent Identity-setting)
+ human block(User files, e.g.:"Familiar with Python; prefers simple deployment")
+ project block(Project status, e.g.:"Personal blog; framework: Flask; database:
SQLite")
+ recent FIFO messages((A number of recent rounds of dialogue)
```

That's why I asked."Which frame is the end of it?"_Other Organiser

```text
# Reloading session from PostgreSQL after restarting
# Agent received the question, Main subject automatically injecting working context
# Agent's prompt is already visible. "project: framework: Flask"
# Agent immediately answers:"You're finally using Flash. The database is replaced by SQLite."
# Exact rate ~95% - working context does not have the old FastAPI value
# If working subject does not contain the required facts (page out), Agent has the following:
agent.tool.call("archival_memory_search", query="framework decision")
# The result of the recall is to enter Agent in the next round following
```

Monday, 09:00, new projects are used across projects:

```text
# project block page out, working context reset to empty project
# Human block automatically following Agent (user files are not related to the project)
# Agent saw human block:"Familiar with Python; prefers simple deployment"
# Directly based on preference for recommendation - but specific technical decision-making needs:
agent.tool.call("archival_memory_search", query="previous blog project")
# Recall from Archival. "Project 2026-W19: blog (Flask, SQLite, Docker)"
# Agent Consolidated Human Preference + History Project Files give new suggestions
```

Performance on four challenges:

| Challenges              | Performance         | Annotations                                                         |
| ----------------- | ------------ | ------------------------------------------------------------ |
| 1 Writing Policy        | ⁇ Agent-led | LLM must judge for itself whether "append or replace" by missing the old values at once. |
| 2 Conflict resolution        | ⁇  Exact coverage   | `core_memory_replace` Override directly, working context only with the latest value |
| 3 Crosssession Callback | Full recovery.   | Session restart loading from PostgreSQL, working context fully restored     |
| 4 Cross-project reuse      | Zip, semi-automatic.     | human block automatically follows Agent, but project experience requires `archival_memory_search` |

Cost: Context block size fixed (typical 2-8KB) with required page out. All writings rely on Agent's active tool call - project compared to Mem0"Brainless."It's much more complex, but it's good to be observed - working context is visible in real time at the end of the Letta ADE page.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-17.png)

### Ideas three: Document pie - markdown file is the source of the truth

Mechanisms: Memory carriers are the markdown files in the file system. Agent reads and writes notes through document operating tools such as View / Create / Str_replace. Operators (persons) can also edit the same document — the same person and Agent share the same truth. All changes go to the gist, decision-making evolves and diff can roll back.

Writing path (key code in the weekend project scenario):

```text
# Saturday 09:00 Agent creates two files: user files + project notes
agent.tool.call("create", path="notes/user-zhang.md",
content="# User files\n- Language: Python\n- Deployment preferences: simple")
agent.tool.call("create", path="notes/blog-2026-w19.md",
content="# Personal blog project\n- Frame: FastAPI\n- Database: PostgreSQL")
# Saturday 15:00 Decision Change - st_replace change file, git autocommittee
agent.tool.call("str_replace", path="notes/blog-2026-w19.md",
old="Frame: FastAPI", new="Framework: Flask (deployment considerations)")
# Let history preserve the evolution of FastAPI  ⁇ Flask
# Sunday 14:00 Database decision-making changes
agent.tool.call("str_replace", path="notes/blog-2026-w19.md",
old="Database: PostgreSQL", new="Database: SQLite (light quantification)")
# Current notes/blog-2026-w19.md:
#   # Personal blog project
#   - Frame: Flask (deployment considerations)
#   - Database: SQLite (light quantification)
```

Read Path (Sunday 10 Query)"What kind of frame is it?" Agent how to answer:

The document pie reads the most direct - Agent directly view the file, seeing the latest truth:

```text
# Ask "What was the frame we finally used last time? The database still uses PostgreSQL?"
# Agent chooses which file to read.
# Path A: Accurately read (Agent knows where the project notes are)
agent.tool.call("view", path="notes/blog-2026-w19.md")
# Returns the full file content (current status, no contradiction):
#   # Personal blog project
#   - Frame: Flask (deployment considerations)
#   - Database: SQLite (light quantification)
# Agent answers directly:"You're finally using Flash. The database has been replaced with SQLite."
# Accuracy ~ 100% ~ documents are the truth.
# Path B: Fuzzy Query (hybrid search required after many notes)
gbrain query "Which frame is the end of it?" --no-expand
# Trigger hybrid retrieval ( vector similarity + BM25 keyword match + RRF merge)
# Recall relevant clips from notes/blog-2026-w19.md
# Agent, comprehensive recall response.
# You want to see the evolution of decision-making?
git log -p notes/blog-2026-w19.md
# Show the full Diff history of FastAPI, PostgreSQL, SQLite
```

Monday, 09:00, new projects are used across projects:

```text
# Agent creates new project notes, visible link user files
agent.tool.call("create", path="notes/todo-2026-w20.md",
content="""# Todo list
- User files:[See user-zhang.md](user-zhang.md)
- Historical project reference:[blog-2026-w19.md](blog-2026-w19.md)
- Technology warehouse: (based on preference recommendations:Flask + SQLite + Simple deployment)""")
# Multi-project reuse occurs visible through markdown link - readable, retroactive, git blame
```

Performance on four challenges:

| Challenges              | Performance            | Annotations                                         |
| ----------------- | --------------- | -------------------------------------------- |
| 1 Writing Policy        | ⁇  Visibility          | Agent has to figure out which document to write and what to write. |
| 2 Conflict resolution        | File Overwrite      | `str_replace` Directly modify, Git diff to preserve full evolution  |
| 3 Crosssession Callback | ⁇  Document duration      | The file system is natural and persistent.`view` That's it. No complicated queries.  |
| 4 Cross-project reuse      | ✅ markdown link | Visible link references, cross-project relationships           |

Cost: Reliance on Agent (or operator) Visible maintenance of files - unlike auto-keepers"No brain infusion."That's how it's safe. Retrieving efficiency is a problem when the number of notes is large, so Gbrain, Anthropic Memoory Tool, Claude Code all folds vector indexes over markdown + hybrid search (§ 4 Gbrain chapter is a practical demonstration).

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-18.png)

### Three parties, four challenges.

You're gonna put the three ideas together. There's no one."Winner."– Each faction has made trade-offs at different dimensions:

| Challenges              | Mem0                | OS pie Letta                           | Document pie (Gbrain)                       |
| ----------------- | --------------------------------- | ---------------------------------------- | -------------------------------------- |
| 1 Writing Policy        | ⁇  Full automatic (black box)                  | Agent, take the initiative to call                   | Visible file operation                         |
| 2 Conflict resolution        | ⁇  V3 ADD-only, Concordant (60-75%) | ✅ `core_memory_replace` Accurate coverage (~95%) | ✅ `str_replace` + git history(~100%) |
| 3 Crosssession Callback | ♪ The truth is persistent ♪                      | PostgreSQL Loading                        | ⁇  Document duration                             |
| 4 Cross-project reuse      | ⁇ System user_id automatic                 | ⁇ human Auto / project semi-automatic            | Markdown link                   |
| Internal Status Visibility    | Black box.                            | ⁇  ADE is visible in real time                           | Look directly at the file / guit diff                |

This table is at the heart of the three parties -- reading here should create a simple intuition: automatic housekeepers sacrifice detectability for writing easy, OS sacrifice convenience for accurate control, and document pie for full transparency. The three trade-offs fit different scenarios.

### Three party scale.

As at 2026-05-14 GitHub Stars, same.

Abbreviation of terms (for the first time in the table):

- CRUD = add/ change/ delete/ read the synonym of the four types of operation;
- RAM / Disk = memory / hard disk;
- FIFO queue = first in advance and first out of line;
- Pgvector = vector extension of PostgreSQL;
- SaaS = software is a service (the cloud hosting is paid for on a case-by-case basis).

| Dimensions         | Auto butler pie.                                               | OS pie                                                        | Document pie                                                       |
| ------------ | -------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Representation of items     | Mem0 (55.6k  ⁇ , $24M A)                                | Letta (22.7k  ⁇ , ex-MemGPT)                                | Gbrain (15.5k  ⁇ , 2026-04-05 open source)                           |
| Design philosophy     | LLM, as a back-office housekeeper, extracts the conversation into a structured reality, and does the CRUD.          | LLM is CPU, memory is RAM/ Disk, let LLM page in/ out         | The file system is the source of the truth, Markdown, directly recording the memory vector.                |
| Academic system     | ArXiv 2504.19413 (Chikara et al., 2025-04)                  | arXiv 2310.08560(Berkeley Sky Computing Lab,2023-10)      | "PDFs/notes are source code, wiki is binary" The engineering of ideas     |
| Writing with     | Step-by-step, backstage LLM automatic determination ADD / UPDATE / DELETE / NOOP | Agent Active Call(Function)`core_memory_replace`, `archival_memory_insert`) +Memory Pressure Trigger Flush | Visible file operation (%1)`view`, `create`, `str_replace`, `insert`, `delete`, `rename`) |
| Storage carrier     | Entrenched Natural Language Factual Entries (Technology + SQLite History)             | Working relation block + FIFO queue + archival / recall database | markdown file + vector index + optional knowledge map                      |
| Organisation     | Self-hosted or Mem0 Cloud (SaaS Double)                 | Self-hosted (PostgreSQL + pgvector) or Letta Cloud           | Clint-side (operate in your own file system)                      |
| Typical fit scenario | Client service Agent, personalized recommendation - no white box, fast access.           | Stateful anent runtime, long-mission running - visible, manual memory   | Knowledge management, individual brain, cross-tool reuse - searchable, diff, versionable  |

The fundamental difference between the three parties is that"Who's gonna get the right to write?"The decision is to give the automatic housekeepers to the backstage LLM, the OS to Agent himself, and the document to the operator. The decision is to determine the full direction of the follow-up detectability, controllability, portability.

### Three treatments in the same sentence (proof of the most intuitive differences)

It shows the difference over the entire time line with a weekend project."My name is Alice Wang. I'm Ali Baba. Python Engineer."The feed to the three-party representation project, which is being stored in a completely different way:

| Genre               | Internal storage form                                                 | Control the particle size            |
| ------------------ | ------------------------------------------------------------ | ------------------- |
| Mem0 | Backstage LLM extracts and translates it into English`"User's name is Alice Wang and she is a Python engineer at Alibaba"` | Black Box / Automatic         |
| OS pie Letta     | Writing Name `human` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Semi-automatic /Agent lead |
| Document pie (Gbrain)   | **Keep original markdown complete + embedding index**"As long as the user writes." | White Box / Operator Lead   |

The complete comparison (carrying form, search method, portability) will be presented in uniform at the § 5a beam.

### Quick check of other projects in the congener class

The following table shows other mainstream projects of the same class, which are easily cross-referenced when choosing a type:

| Genre       | Representation of items | Other projects of congener origin (quick check)                                       |
| ---------- | -------- | ------------------------------------------------------------ |
| Auto butler pie. | Mem0     | LangMem (background mode, LangChain)/ A-MEM (Zettelkasten, evolving memory of card note style, NeuurIPS 2025)/ Zep (temporal-graph, a time-dimensional picture dedicated to time-series facts) |
| OS pie      | Letta    | MIRIX(six types of memory + more Agent division + screen activity tracking)/ MemOS (textual + activity + three types of memory OS) |
| Document pie     | GBrain   | Anthropic Memoory Tool (first-party API-based document pie, 2025-09)/Anthropic Skills (procedural memory loaded on demand)/Claude Code |

Zep, strictly, is a temporal-graph faction, but its engineering pattern is the closest to automatic housekeepers."Backstage.

Take + Proactively maintain the repository". Zep opposes the automatic extraction of all forms of schema.

In, it's the backstream on this route.

### Selective proposal by scene

| Business scene                                                  | Priority factions               | Suggested items                                    | Rationale                                                         |
| --------------------------------------------------------- | ---------------------- | ------------------------------------------- | ------------------------------------------------------------ |
| Guest / Chat Assistant<br>Need to be personalized (user preferences, historical topics) | Auto butler pie.             | Mem0                                        | It's a low-cost, multi-user-segregated box, and it's a good way to get access.`add()` One Line Embedded             |
| Long-term cross-session running<br>(Programming assistant, research assistant)           | OS pie                  | Letta                                       | Working context real-time visible, cross-session lasting, manual        |
| Knowledge deposition / already markdown notes reuse / request readable diff       | Document pie                 | GBrain                                      | markdown is memory, knowledge mapping visualization, consistent with Obsidian / Cursor rule |
| I don't know. I want to be a Poc.                                          | The three of you run through it, Demo. Choose again. | Mem0 (fast) Letta (medium) Gbrain (medium) | It's getting harder to deploy. The three teams run through each other, and they feel the difference the most.                   |

### A common error zone: not between genres."Which one's the strongest?"

The first time I've had contact with these projects, it's the easiest to get caught in."Top of the list."– Put Mem0, Letta, Zep together and ask which benchmark scores are high. This road usually doesn't work:

- The three are not on the same track. Mem0 optimised"Consumer-level catbot development experience",Letta Optimization"Observable stateful runtime"Gbrain Optimization"The knowledge workers own it, brain repo". Place them on the same LOMO benchmark, similar to the PostgreSQL, Redis, ElasticSearch"Which one's the fastest?"— The problem itself is not valid.

- The same LOCOMO assessment, Mem0 self-measured Zep 65.99, Zep self-measured 75.14, Letta obtained 74.0 with grep violent search - three conflicting figures. During this period in 2026, Benchmark could not be the main source of selection, and the vector form and writing approach were closer to the essence.

- The three parties can be found in a project. A slightly more complex Agent system can be used at the same time: Mem0 management user preferences, Letta running missions runtime, Gbrain as a team knowledge base. They are not alternative relationships, they are division of labour.


### Genre Icons

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-19.png)

The above diagram is a design schematic of three main genres - the same user enters a separate extraction link into Mem0 backstage, a Lettaworking contact link, and a Gbrain markdown file link.

## § 1e Topstream tool memory system classification

§ 1d Concentrate contemporary Agent memory systems by design philosophy to the three main genres / OS/ document pie. This section folds the map onto the daily top-flowing tool to solve a specific problem: what memory systems are running behind when you use Claude Code, OpenClaw, Cursor, Karpathy LLM Wiki, Anthropic Memoory Tool, which one of them belongs to, and why they are so chosen.

This section is a speed check + the reasoning path, which allows for team selection"Opposite Topstream"Make a reasonable judgment.

### Speed Map

The following table numbers (stars / time of publication) are as measured as 2026-05-14.

| Tools                                    | Memory system design                                                 | Genres belong                                        | Why did you do that?                                                 |
| --------------------------------------- | ------------------------------------------------------------ | ----------------------------------------------- | ------------------------------------------------------------ |
| Claude Code                             | `CLAUDE.md` 4 Layer Field (Managed policy / Organisation / User Personal / Project Team / Local on-board) + Memoory Tool (Claude writes his own notes) + Memoory Tool (API form) | Document pie                                          | User has full control, glit versionable, cross-tool reuse (Cursor etc. can read markdown) |
| OpenClaw (early)                        | `memory.md` + Mixed search (vector 0.7 + BM25 0.3)              | Document pie + RAG                                    | Minimum cost option for start-up phase, with markdown eco-knowledge                 |
| OpenClaw (2026-04 memory-wiki plugin) | Yes. `memory.md` superstition `memory-wiki` Plugin (Structified claim assertion/fact library + program is source trace metadata + `wiki_lint` Autocheck) | Document pie (structured upgrade)                          | Two Walls for Writing Strategy / Conflict Resolution for Hot Solutions                      |
| OpenClaw Full Memory Inn                     | `MEMORY.md`(long term)+ `memory/YYYY-MM-DD.md`+ SQLite + `AGENTS.md`(Rules)+ `HEARTBEAT.md`(Strategic assignment) | Document pie (multi-file stratification)                            | Content from different life cycles is carried with different files, matching the focus (separation of concerns) |
| Karpathy LLM Wiki           | Obsidian Note Library + LLM auto-maintenance wiki (trigger updating of existing pages per new document / revise summary / tab / two-way reference) | Document pie (Preception prototype)                              | "PDFs and notes are source code, wiki is binary" -- make memories a translation |
| Cursor Rules + Memories                 | `.cursor/rules/*.mdc` File (mdc = Cursor custom markdown variant, YAML frontmotter metadata + markdown text)+Team / Project / User Level 3 domain + Memories automatically generated | Document pie (with metadata)                              | Mdc's frontmatter can declare trigger conditions (globals / angentRequested, etc.) to activate the rule scene rather than to force loading |
| Anthropic Memory Tool                   | 6 original language commands (`view` / `create` / `str_replace` / `insert` / `delete` / `rename`) + client-side exception (command executed in your application, Anthropic service without data, file storage at your discretion) | Document pie (first-party APIization, official API level support) | The official API can call any app that explicitly keeps document-type workflows and does not make wheels of its own |
| Anthropic Skills                        | `.skills/{name}/SKILL.md` + Skills loading (progressive disclosure, progressive disclosure: read metada first, then SKILL.md subject, read referred files when needed) | Document pie (procedural memory)                            | Making "what to do with something" as a loaded resource is the beginning of the evolution of the Vibe Coding/Agent project. (Open the world to Agent according to NVIDIA 2023 paper, suggesting the idea of an "Accumulation Skills Bank") |

### A commonality: top-flowing tools are not the same as document pies

The combination of these tools reveals an anti-intuitive fact - the most widely deployed and user-intensive Agent tools of our time, most of them.

Numbers are all document pies.

Why isn't the Autohousehold and OS in the top position?

| Perspective       | Why isn't the auto butlers too good for knowledge streaming tools?                         | Why is OS pie not a good tool for knowledge flow?                           |
| ---------- | ------------------------------------------------------------ | --------------------------------------------------------- |
| User control | Backstage LLM decision ADD / UPDATE / DELETE, invisible to users and unable to change manually  | Working context led by Agent, with high cost of user intervention             |
| Portability   | The data is stored in a database, and the tools are lost.                                 | Force binding of specific runtime (Letta server/ PostgreSQL)           |
| Readability     | The extracting English fact does not necessarily match user expression. | Working context is a structured field, not a natural reading form            |
| Debugability   | 97.8% junk, a problem that the user finds out later.                          | Shifting business value block to a markdown file process long |

The document pie happens to give the answer at these four points: the Markdown file is visible, reversible, glit, readable by any tool. This is the underlying reason why it can be the top-channel default selection.

It's not about paper pie."We won."- § 2 / 3 below shows Mem0 / Letta is still better off in their respective settings. Top-flowing tool selection document pie § § § 2 / 3 should also select document pie. The selection still has to go back to § 1d's three parties to judge it over the table."I'm going to solve a problem closer to what faction's strength.".

### Inference: How?"Tool Images"Invert"Memory genre"

When you encounter a new Agent tool, you can quickly judge which of the following three steps it belongs to:

| Problem                                                         | Answer "Yes"  ⁇  tends to... |
| ------------------------------------------------------------ | ------------------ |
| 1. Do memory appear on disks as a human-readable document?                  | Document pie             |
| Is there a clear "back-stage process / walk-in task" that moves outside the dialogue?     | Auto butler pie.         |
| 3. Will Agent be calling in front of me? `memory_*` Something like that to read and write? | OS pie              |

The same tool may have different genres in different dimensions -- for example, OpenClaw has both markdown files and file pies."Active Memory + Dreaming"The mechanism (near the backstage refining of the AMS). There are not many pure single streams, but the main carriers determine attribution.

### A map to see the top flow map

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-20.png)

The chart above maps five commonly used tools (Claude Code / OpenClaw / Cursor / Karpathy LLM Wiki / AnthropicMemory Tool) to three colour bands - document-based colour bands to carry all tools together, and automatic housekeepers and OS to leave Mem0 / Letta, respectively, as a representative for the follow-up chapter of the project.

### Get to the ground.

§1 The background recognition is in place - the panorama of the three factions, the boundary with the RAG, and the classification of the top-flowing tools. Starting with the next section (§ 2), the three-party representation projects are being conducted on a case-by-case basis:

| Chapter | Genre       | Representation of items | Presentation Focus                                          |
| ---- | ---------- | -------- | ------------------------------------------------- |
| §2   | Auto butler pie. | Mem0     | Backstage extraction + multi-user isolation + search score                  |
| §3   | OS pie      | Letta    | Working context real-time evolution + cross-session memory        |
| §4   | Document pie     | GBrain   | markdown is memory + hybrid retrieve + admin UI knowledge map |

Each section is based on a demonstration of a pre-generated real data set (Mem0 150 / Letta 80 turn / Gbrain 225 notes), with no light examples of hello-world.

## § 5a Summary

§1 Finish background recognition, § 2/ § 3 / § 4 run the Mem0, Letta, and Gbrain on behalf of the project separately. This section tightens the cognitive puzzles from the above set - how the three sides deal with the same sentence, the core cognitive insights involved in this set, and the succession of the next set of Part 3 engineering projects.

### Three treatments in the same sentence (core binding)

Put!"My name is Alice Wang, and I'm Ali Baba Python Engineer."This sentence is fed to the three-party representation project, and the internal state is completely different. The following table compares the results of the § 2c / § 3 / § 4c -- the most specific of the previous collections."Genre Different Coordinates".

| Dimensions           | Mem0                                           | OS pie Letta                                               | Document pie (Gbrain)                                             |
| -------------- | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| carrier form       | Fact entry in vector bank (intensity natural language)                         | `human` Working context block (structured field)                  | A markdown file                                           |
| Storage Location       | Default Qdrant vector library (in `/tmp/qdrant`) +SQLite History Change Library (in `~/.mem0`) | PostgreSQL + pgvector | `~/notes/people/alice-self-intro.md`                         |
| Internal representation       | English`"User's name is Alice Wang and she is a Python engineer at Alibaba"` | Writing `human` value field for block, to be used by ant `core_memory_replace` Make subsequent modifications at your own discretion | I'm Alice Wang. I'm Ali Baba Python Engineer.      |
| Process Particle Degree       | Atomization of information - a multi-dimensional dimension is to be broken into multiple pieces of fact, with strong correlation properties combined and packaged  | The entire text is written in block, with ant deciding when to merge/ overwrite             | A complete chunk (with frontmatter + text + link)               |
| Whether or not to convert language | ⁇  Autotranslation into English (V3 ADDITIVE_EXTRACTION_PROMPT default act)`use_input_language=False`) | ⁇  Keep the original text and angent can be rewritten later                              | • Complete retention                                                   |
| Writing Trigger       | Step - Backstage LLM extract  ⁇ ADD (V3 no longer automatic UPDATE/DELETE)       | Agent Visible Call `core_memory_replace` Or memory Pressure trigger | Visible `gbrain import` or `gbrain sync --watch` Document listening       |
| It's the same thing.     | Old fact does not automatically delete, business preference needs manual cleanup                  | Working context is overwritten by an ant-active replace                   | markdown edits or adds notes directly                                  |
| Portability       | Cut tools and throw them away.                           | Forced Letta runtime + PostgreSQL                            | One directory allows migration                                             |
| Readability         | Read for SDK and see English fact                               | Need Letta SDK / ADE to read                                      | Any markdown editor can be opened                                 |
| Search Path       | `m.search(query, filters={"user_id": uid}, version="v2")` - Default Qdrant vector similarity, filter file | Working context in-content;archival / recall passed `archival_memory_search`, `conversation_search` Tool Call | `gbrain query "..." --no-expand --limit 5` - Vector +BM25 + RRF integration |

The same message, the three factions give three completely different internal states. It's not."What's the best?"The question is the fundamental difference in design philosophy -- who will have the right to write the memory: the automatic housekeeper sent to the backstage LLM, the OS sent to Agent himself, and the document sent to the operator.

![Pictures](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/assets/agent-mem-21.png)

### Core Cognitive Insight (5 articles)

| #    | Insight.                                                         | Empirical sources                                        |
| ---- | ------------------------------------------------------------ | ----------------------------------------------- |
| 1    | **Agent Memory Context Engineering**— Three are collaborations and not substitutes. Context Engineering controls prompt length, RG Queue files, Agent memory is an external status layer of protracted/ self-evolving / cross-conference | §1b Three-fold relationship table + Anthropic context rot official endorsement |
| 2    | **Three-part picture: Automation Housekeepers send backstage LLM to sneak back in and send LLM to fit itself in/ out/ document the truth. Three families are not on the same track, benchmark suggests each other that LOCOMO cannot be the basis for the selection.** | ♪1d Three Party Table ♪ ♪ LOCOMO 3-way data            |
| 3    | **The top-flowing tool has been chosen with the following document pies: Claude Code, OpenClaw, Cursor, Karpathy LLM Wiki, Anthropic Memory Tool all use the markdown file as the memory truth - commonality is user control / portability / readability / debugging. This is the same as your project - your type is going back to §1d** | §1e Topstream map                                  |
| 4    | **Carrier form determines what can be done: the same three treatments directly show the different advantages and disadvantages of Chinese autotranslation vs writing working context vs. saving markdown in portability / readability / debugability. Technically, no best solution, mode-off** | § 2c / § 3 / § 4 Measured + comparison table for this section                 |
| 5    | **Default Configuration  ⁇  Production Configuration: Mem0 Default programt runs on production for 32 days 97.8% junk (issue #4573), and Gbrain query expansion also causes 30s+, Lettta retrievable-free key to fail. Any memory system is to read default, prompt, embedding Moder before production. Selective Forgetting is 2026-wide unsolved problem, all modern systems have no advantage at this point, with a task accuracy of up to 7%.** | § 1c Limit 4 + § 2 / § 3 / § 4 items watch-out      |

### Back to the opening question.

§ 1a begins with a question - Claude Code, OpenClaw, Cursor can still remember the need, upgrade the version and run your previous work stream, not the strength of LLM, but the fact that each of them has a visible Agent memory system.

By this section, this judgement has been broken down:

| Topstream Tool              | Genres belong                  | You can say it now.                                                 |
| --------------------- | ------------------------- | ------------------------------------------------------------ |
| Claude Code           | Document pie                    | `CLAUDE.md` 4 Managed policy / User / Project / Local) + Auto Memoory, carrier is markdown file |
| OpenClaw              | Document pie (multi-file stratification)      | `MEMORY.md` Long term + `memory/YYYY-MM-DD.md` Daily + `SOUL.md` Personality, 2026.4.7 and memory-wiki structured plugins from the beginning |
| Cursor                | Document pie (with metadata)        | `.cursor/rules/*.mdc` +Team / Project / User Level 3     |
| Karpathy LLM Wiki     | Document pie (Preception prototype)        | Obsidian Notebook + LLM maintenance wiki,"PDFs is source code, wiki is binary" |
| Anthropic Memory Tool | Document pie (first-party API) | 6 original language commands, file-side exception, depending on your application  |

And that's what the last episode was about to solve.

### The three can live together.

It needs to be made clear once again: the three schools of thought are not a substitute, but a division of labour. A slightly complex Agent system can only make it possible for the three schools to be integrated.

With:

- Mem0 handles personalized user preferences (Remembers of the client service Agent / Assistant Agent)"What do users like?")

- Letta, run with you for a long mission (programming assistant/ research assistant)"Working context automatically page in/out")

- Gbrain as team knowledge base (existing Obsidian / Cursor Rules / CLAUDE.md sediment reuse)


Plus RAG Checks Product Document, Context Engineering controls prompt length, forming a complete memory stack for mature Agent systems.
