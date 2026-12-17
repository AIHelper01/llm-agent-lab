<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/01_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B.md -->

# Choose what the model sees

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/01_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B.md)

A request can include instructions, chat history, tool results and retrieved text. Keep the pieces that help answer the current question. Remove copies and stale details.

**Discuss**  Which parts of a ten-turn chat do we need to change a travel date?

---

## Introduction

Why has the context project recently re-heated? [Podcasts](https://youware.app/project/7529x70z4p)and dialogue,
Open source dominant in the Chroma vector database. Even the famous Voyager paper uses it.
The CEOJeff dialogue, entitled "RAG is dead", clearly illustrated in the video the limitations of the original RAG and the importance of the current context englisher.

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-1.png)

This chapter begins with a comprehensive discussion of the concept of context engineering, which is a very important tool for the development of the environment.
And then at the end of the article, we're going to talk about how Rag is dead.

## What is context engineering?

After several years of suggesting that the Prompt Engineering project became the focus of the application AI, a new term came to the stage:<strong>Context Engineering</strong>Now, the system is built with a language model that is no longer simply looking for words and words in the hints, but answers a more macro question:<strong>What context configuration is most likely to allow the model to produce the behaviour we expect?</strong>

The context refers to the group of tokens that is included in the sampling of large language models (LLM). The engineering problems at hand are inherent in the LLM.<strong>Optimizing the utility of these tokens</strong>, so that the desired results can be achieved in a stable manner. To manage LLM effectively, it often requires "thinking in context" — that is, looking at the overall state of LLM visible at any call and prejudging the behaviour that may induce it.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/9-1.webp" alt="" width="85%"/>
  <p>Prompt engraining vs Context engineering</p>
</div>



This section will explore the context work that is emerging and give a view for construction<strong>Controllable, effective.</strong>agent's refined mind model.

<strong>Context Project vs. Tip Project</strong>

As shown in figure 9.1, context works are a natural development in the perspective of the current front modeler. The context works are a reminder of how to prepare and organize LLM instructions to achieve better results (e.g., system alerts and structured strategies); the context works are<strong>At the reasoning stage, how to plan and maintain "best information collections"</strong>, which contains not only the hint itself, but also all other information that enters the context window.

In the early stages of the LLM project, tips are often the main task, because most examples (except for routine chats) require fine-tuned tips for single-wheel classification or text generation. By definition, the core of the project is "how to write a valid tip," especially a system tip. However, as we begin to build stronger intelligents, they work in longer time frames and multiple reasoning shifts, we need to be able to manage them.<strong>Full Context Status</strong>Strategies - including system instructions, tools, MCP (Model Context Protocol), external data, news history, etc.

A cycled intelligence that will generate data that may be relevant to the next round of reasoning, and that information must be made available to the public.<strong>Periodical refining</strong>So, the "art and art" of context engineering is from the continuing expansion of the "Class of Candidate Information",<strong>Screening of which elements should enter a limited context window</strong>.



## What is context engineering?

We can give you an example. Agent's like one.[New operating system](https://www.youtube.com/watch?si=-aKY-x57ILAmWTdw&t=620&v=LCEmiRjPEtQ&feature=youtu.be&ref=blog.LangChain.com)LLM is like CPU, it's...[Context Window](https://docs.anthropic.com/en/docs/build-with-claude/context-windows?ref=blog.LangChain.com)Like RAM, working memory as a model. Like RAM, LLM context window.[Limited capacity](https://lilianweng.github.io/posts/2023-06-23-agent/?ref=blog.LangChain.com), it is not possible to process the context of the various sources. The context project, like the RAM of CPU, manages the context window of LLM and determines when to fill it.[Karpathy summed it up well.](https://x.com/karpathy/status/1937902205765607626?ref=blog.LangChain.com):
_"Context Project is... the fine art and science that fills the right information for the next step in context window."_



## The concept of context engineering

References:https://blog.LangChain.com/context-engineering-for-agents/

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-2.png)

Context is all that the model "sees" does, and the model is not based solely on the prompt responses we entered, but on the rest of the information that is used to generate the responses. The context project is used as an umbrella for several different context types:

- <strong>Instracts (register context)</strong> : prompting, memory, a few examples, etc., including:
  - System Hint: Define AI Roles, Codes of Conduct and Response Style
  - User command: Describe specific tasks and requirements
  - A few sample examples: an input-output example to help understand the expected format
  - Tool Description: Regulation and Description of Use of Functions or Tools
  - Format constraints: Format and structural requirements for output
- <strong>Knowledge (knowledge context)</strong> : Facts, knowledge base, etc., rag, including:
  - Knowledge in the field: factual information on a particular trade or profession
  - Memory: user preferences, history interactions and session logs
  - Knowledge base: to obtain relevant information from a database or knowledge base
  - Real-time data: dynamically updated current status information
- <strong>Tools (texture of tools)</strong> : Tool description and tool call feedback angent, including:
  - Function Call result: API response or query result
  - Tool execution status: success, failure or error feedback
  - Multi-step tool chain: inter-tool dependency and data transmission
  - Implementation history: records and results of tool calls


### Example: Smart assistant to the tourist APP


![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-5.png)


In order to divide the four concepts clearly, we set a unified practical scene and then look at how each approach addresses the problem.

<strong>Scene: A smart assistant to the APP for Tourism</strong>

<strong>User needs:</strong> "Take me a three-day trip to Beijing. We're two adults and a five-year-old, like history and culture, and we want some fun and easy activities. Our total budget is $8,000."

---

#### 1. Phrasing Project (Prompt Engineering)

It's the most basic, direct method. The core of it is:<strong>How to ask a good question about the language model (LLM)</strong>So that it can provide the best answers by simply providing a common knowledge base within it.

*   <strong>Core ideas:</strong> Optimizes the command input to the model (Prompt) to enable it to output more in line with expectations.
*   <strong>Working methods:</strong>
    1.  Developer or user elaborates all needs into a detailed reminder.
    2.  Sends this hint directly to a generic large language model (e.g. GPT-4).
    3.  The model relies entirely on its in-house knowledge up to the training date (e.g. 2023).

*   <strong>Example:</strong>
    ```
    You are a professional travel planner. Please design a detailed trip for a three-day family trip to Beijing.

    # Family members
    - 2An adult.
    - 1One.5Children

    # Interest preferences
    - History and culture (the palace, the Great Wall, etc.)
    - Easy and fun for children.

    # Budget
    - Total budget not exceeding8000In RMB, give an approximate estimate of the cost.

    # Output Requirements
    - Daily schedule (morning, afternoon, evening)
    - Transport advice
    - Catering recommendations (including children-friendly restaurants)
    - Budget breakdown
    ```

*   <strong>Limitations:</strong>
    *   <strong>Information is outdated:</strong> It is not possible to provide real-time ticket prices, opening hours or up-to-date traffic information.
    *   <strong>Inaccuracy of information:</strong> The budget estimates may be very rough, as it is not aware of current hotel and air fare prices.
    *   <strong>Lack of personalization:</strong> It is not possible to make a recommendation based on the historical preferences of the user.
    *   <strong>"A serious bollocks:</strong> There may be a number of non-existent "child parks" or restaurants.

---

#### 2. Retrieval enhancement generation (RAG)

In order to solve the problem of "old knowledge" of the hint project, RAG was introduced.<strong>External knowledge base</strong>.

*   <strong>Core ideas:</strong> Before generating answers, relevant information is retrieved from a specific, credible database and then made available to the model together with user questions.
*   <strong>Working methods:</strong>
    1.  <strong>Knowledge base prepared:</strong> A database containing up-to-date travel plans, site presentations, hotel lists, restaurant reviews (e.g. a collection of PDFs, web pages or database records) is prepared in advance.
    2.  <strong>Retrieve:</strong> When asked by the user, the system first searchs the knowledge base for document clips related to "Pre-Child Tour Beijing" and "History cultural sites".
    3.  <strong>Enhancement:</strong> Information that will be retrieved (e.g.: "The latest ticket to the Palace is 60 yuan, Monday closes", "Beijing Global Film is a hot family project") and the original questions of the users are combined into a new, more informative text.
    4.  <strong>Generating (Generate):</strong> Send this enhanced reminder to LLM to enable it to generate the process based on these "fresh" information.

*   <strong>Example:</strong>
    The system found three words in its internal knowledge base: (a) the opening hours and fares of the official network; (b) a blog on "Bringing the World to the Heaven"; and (c) a list of "family friendly hotels in Beijing".
    It then gives the LLM instructions: "On the basis of the following information:[Text of paragraphs A, B and C]For the users, a three-day parent-child trip to Beijing is planned, with a budget of $8,000."

*   <strong>Limitations:</strong>
    *   <strong>Passive response:</strong> It can only reply on the basis of the information you have provided, that it is unable to perform its tasks on its own initiative.
    *   <strong>One-way interaction:</strong> One search and generation is complete and multistep reasoning and action is not possible.
    *   <strong>The knowledge base relies on:</strong> The effectiveness depends heavily on the quality and frequency of updating of the knowledge base.

---

#### 3. Agent (agent)

Agent, let AI evolve from a "question and answer robot" to one.<strong>"Actors" who can think and use tools</strong>.

*   <strong>Core ideas:</strong> The model is given a "Rethinking-Action Loop" cycle that allows it to plan its own steps and use external tools (e.g. API) to perform complex tasks.
*   <strong>Working methods:</strong>
    1.  <strong>Thinking and planning:</strong> LLM (as the brain of Agent) receives user needs and then thinks first: "To do this, I need to: 1. Check the air ticket and hotel prices; 2. Check the ticket; 3. Plan the route; 4. Combine the process."
    2.  <strong>Selection tool:</strong> It decided to use the first tool:`search_flight_api(from="Shanghai", to="Beijing", date="...")`.
    3.  <strong>Observation:</strong> API returned the ticket price: $5,000.
    4.  <strong>Think again:</strong> "The ticket cost 5,000, leaving 3,000. I need to find a hotel that costs less than $800 a night."
    5.  <strong>Reaction:</strong> Use Tools `search_hotel_api(city="Beijing", price_max=800, family_friendly=true)`.
    6.  This cycle will continue until it gathers all the necessary information to finalize its planning.

*   <strong>Example:</strong>
    This assistant will work like a real human assistant:
    *   "Okay, I'm asking for you... and I found that the flight to Beijing next Friday would take about $5,000."
    *   "In view of the budget, I have screened several family hotels that are well evaluated and priced at $600-800/night."
    *   "The tickets to the palace have been approved. `ticket_api` Ask, children are given no tickets. I have added this information to the itinerary."

*   <strong>Limitations:</strong>
    *   <strong>Complex and unstable:</strong> Agent's behavior path is not fixed, it can be wrong (e.g., falling into a loop, using tools wrongly), and debugging and controlling is difficult.
    *   <strong>Cost high:</strong> Every step of thinking and tool call could be a LLM API call at a higher cost.

---

#### 4. Context Engineering

Context Project is<strong>A much bigger, much more discipline.</strong>♪ It's looking at ♪<strong>How best to build context windows for models (whether simple RAG or complex Agent)</strong>It is the optimization and improvement of all the above methods.

*   <strong>Core ideas:</strong> All the information that enters the context of the model (directives, retrieved data, historical conversations, tool outputs, etc.) is carefully designed and structured to achieve the most efficient and reliable output. It is a science about "what to feed" and "how to feed."
*   <strong>Working methods:</strong>
    It's not a stand-alone system type, it's an optimisation of the RAG and Agent methodology. Return to the example of travel planning:
    1.  <strong>Collection phase (Gather):</strong>
        *   <strong>Parallel search:</strong> Not only would it be retrieved from the Tourist Strategy (RAG), it would also be:
            *   Call `weather_api` In the next few days in Beijing.
            *   Call `events_api` (c) To inquire whether there are any special children ' s exhibitions or events.
            *   From the user image database (CRM), "the user booked museum tickets for his last trip".
            *   A multi-road search was conducted for the vague questions of users on "easy and interesting activities", including "Beijing Playground", "Beijing Science and Technology House", and "Child Fit".
    2.  <strong>Filter and compression phase (Glean & Compact):</strong>
        *   <strong>Reorder:</strong> It found that weather forecasts showed rain the following day, which led to a lowering of the priority of Foreign Minister Ho ' s city and to an increase in the recommended weight of the indoor science and technology library.
        *   <strong>Compression:</strong> It does not throw a long hotel commentary to the model, but extracts the key message: "The hotel has a children's playground and provides baby beds".
        *   <strong>Formatting:</strong> It integrates all the information collected, which is messy (weather, airline tickets, user preferences, site presentations) into a highly structured and concise JSON object.
    3.  <strong>Final delivery:</strong> Finally, it gave the "perfect" context to Agent's brain (LLLM), and the directive might be: "Please base this verified, structured data. `[JSON object]`, generate the final process for the user."

*   <strong>Example:</strong>
    The output of the context project is not a direct journey to the user, but a model-based, optimized "operational map." As the context project optimizes, Agent's work becomes extremely simple and efficient, and it does not have to go through the wrong steps of its own making, but is based on a perfect brief that is directly planned and generated.

#### Summary comparison

| Concept | Core thinking | Working methods | Limitations |
| :--- | :--- | :--- | :--- |
| <strong>Phrasing Project</strong> | That's right. | A perfect Prompt | Knowledge is outdated and cannot interact with the outside world |
| <strong>RAG</strong> | References | Get the information from the knowledge base before asking questions. | Responsiveness, inability to implement mandates, reliance on knowledge base |
| <strong>Agent</strong> | Empowerment for action | Use tools and accomplish tasks through the Think-Action cycle | Complex, unstable, expensive. |
| <strong>Context Project</strong> | Make perfect input | Systematically collect, filter, compress and format all information to provide optimal context for the model | A methodological/scientific, not a specific system, to achieve complexity |

In short, they are progressive:
*   <strong>Phrasing Project</strong> Yes.<strong>Interlocutors</strong>.
*   <strong>RAG</strong> It's a guy with a book.<strong>Interlocutors</strong>.
*   <strong>Agent</strong> It's a guy who can make phone calls, check online, book your tickets.<strong>Assistant</strong>.
*   <strong>Context Project</strong> It's behind this assistant.<strong>Chief of Staff</strong>It is responsible for gathering and collating all information in advance and ensuring that the assistant is able to make the most informed decision.



## Why do we need it?

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-3.png)


As LLM becomes better in terms of reasoning and tools, interest in Agent has grown considerably. Agent has interwoven LLM calls and tools with them, usually for missions that are running for a long time. Agent uses the tool feedback to determine the next move.


However, the long-duration tasks and accumulated tools call for feedback means that Agent usually uses a large number of tokens. This may lead to many problems: it may exceed the size of the context window, increase costs/delayed or reduce the Agent performance.

As the context window grew longer, we thought that memory problems could be solved by "spinting all conversation history and information into models." But experiments show that reality is far more complicated than it would have been. As the context grows longer, models become harder to maintain the accuracy and consistency of information, as it is."<strong>Memory rots.</strong>”.

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-4.png)

These phenomena are referred to in the Chroma study as Contex Rot — that is, the model's performance "corrosion" in a long-term context. This is the underlying reason why the role of Context Engineer was born: it needs to be confronted and repaired by people who "decomposed" and, by tailoring, compressing, reorganizing and retrieving it, allow the model to remain reliable in the limited resources of attention.

## Why is context work important?

Although the model is growing faster and the amount of data that can be processed is growing, we observe that LLM, like humans, is "disordered" or "disordered" at some point. The needle-in-a-haystack benchmark reveals a phenomenon:<strong>Context corrosion (context rot)</strong>— As the context window increases tokens, the model's ability to accurately remember information from the context decreases.

The degradation curves of different models may be smoother, but this feature appears in almost all models. So,<strong>Context must be considered a limited resource with marginal gains diminishing</strong>Like humans have limited work memory, LLM has a "pay attention budget." Every new token consumes part of that budget, so we need to carefully screen which tokens should be given to LLM.

This scarcity is not an accident, but a structure that stems from LLM. Transformer allows each token to be able to relate to the context.<strong>All</strong> Token establishes connections and theoretically develops two-fold attention relationships at a level. As the length of the context increases, the modelling capacity of the two relationships will be "weather" and thus naturally generate tension between the "span of the context" and "focus of attention." In addition, the model's focus model is derived from the distribution of training data – shorter series are usually more common than long series, so that the model has fewer experience with "full context-dependent" and fewer specific parameters.

Technology such as location encoding input allows models to "adapt" a series longer than the training period when deduced, but at the expense of some precise understanding of the location of the token. Overall, these factors are a combination of<strong>Performance gradient</strong>, rather than a "crawl" collapse: the model remains strong in a long context, but in a shorter context the precision of information retrieval and long-range reasoning will decline.

Based on the above-mentioned reality,<strong>Conscious Context Project</strong>It is essential to build strong intelligence.

### Anatomy with a valid context

Under the constraints of the "limited attention budget", the excellent contextual goals are:<strong>Maximize the probability of achieving desired results with minimum but high signal density tokens</strong>In practice, we propose that the following components be constructed:

- <strong>System Prompt</strong>: Language is clear, plain, and the level of information is at the "just right" height.
  - Over-hard encoding: Write in the hints a complex and fragile if-else logic with high long-term maintenance costs and fragilities.
  - Too broad: only macro-targeting and generalization guidelines are given, and there is a lack of expected output<strong>Specific signal</strong>Or a false "shared context" is assumed.
    Suggested hints to subregional organizations (e.g., <background_information>, <instructions>, tool guide, output description, etc.) divided by XML/Markdown. Whatever the format, what you want is<strong>The "minimum necessary set of information" that captures the desired behaviour in its entirety</strong>("Minimum" does not mean "minimal"). First, run with the best model on the minimum hint, then add clear instructions and examples based on the failure pattern.

- <strong>Tools</strong>_: tools define the compact of agents and information/action spaces, which must promote efficiency: both return and return<strong>Token friendly</strong>The tool should:
  - Single, low-overlapping responsibilities, clear-cut interfaces;
  - Right wrongs, right?
  - The reference is clear and unambiguous, and the model ' s ability to express and reason is fully utilized.
    The common pattern of failure is the "swollen tool set": the decision to "choice which tool" is per se ambiguous because of the blurring of functional boundaries.<strong>If human engineers say no tools, don't expect smart people to do better.</strong>. A careful screening of a "minimum viable tool set (MVTS)" often significantly enhances stability and viability in long-term interactions.

- <strong>Example (Few-shot)</strong>always recommends examples, but does not recommend a list of "all boundary conditions" as a reminder. Please select a group.<strong>Different and typical.</strong>The example of this is a direct image of "expective behavior." For LLM,<strong>A good example is a thousand words.</strong>.

The general philosophy is:<strong>Information is sufficient but tight</strong>, as shown in figure 9.2, is the dynamic search that enters the running time.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/9-2.webp" alt="" width="85%"/>
  <p>Figure 9.2 Calibrating the system program</p>
</div>



###  Context Retrieval and agent Search

A simple definition:<strong>Smart = LLM for autonomous calls in the cycle</strong>. With the increased capacity of the bottom model, the level of self-government of the intelligent is enhanced: it is more independent in exploring complex problem space and recovering from mistakes.

The engineering practice is moving from "embeding search" to "retribution."<strong>Just-in-time, JIT context</strong>"The latter no longer preloads all relevant data, but maintains<strong>Light Quantification Reference</strong>(file path, storage query, URL, etc.), when running, loads the required data dynamically through a tool. This allows models to write specific queries, cache the necessary results, and use, for example, <code>head</code>/<code>tail</code> The order analyses the mass data -- there is no need to put the whole data in the context once and for all. The cognitive pattern is more closely related to humans: we do not write down all the information, but we use external indices such as file systems, inboxes, bookmarks, etc., to extract it on demand.

In addition to storage efficiency,<strong>Quoted metadata</strong>In itself, it can help to refine behaviour: cataloguing levels, naming protocols, time stampes, etc. are all implicitly conveying "purposes and time limits".<code>tests/test_utils.py</code> and <code>src/core/test_utils.py</code> The semantics suggest that it is different.

Allowing agents to navigate and retrieve independently.<strong>Progressive disclosure</strong>: Each step of interaction produces a new context, which in turn guides the decision-making process at a later stage — document size suggests complexity, name implies use, time stamp implies relevance. agents are structured to understand in layers, retain "current necessary subsets" only in their work memory, and add to them by "take notes", thereby maintaining the focus rather than "largely and completely toppled".

What needs to be weighed is that running-time exploration tends to be slower than the expected search, and that engineering designs are needed to ensure that models have the right tools and inspiration. Without guidance, intelligents may misuse tools, pursue dead ends, or miss key information, causing context to be wasted.

In a lot of scenes,<strong>Mixed Policy</strong>More effective: A small number of "high value" contexts are pre-loaded to ensure speed and then allow agents to continue to explore on their own terms as needed. The choice of boundaries depends on the dynamic nature of the task and the time-frame requirements. <code>glob</code>, <code>grep</code> Like the original language, allow agents to retrieve specific files immediately, thus circumventing the costs of sinking out of outdated indices and complex grammar trees.

###  Context Project for Long-Term Tasks

Long-term missions require agents to remain consistent, context-specific and target-oriented in long sequence actions that go beyond context windows. For example, large code libraries migrate, and a systematic study across several hours. Expecting an unlimited increase in context windows does not address the degradation of "situational pollution" and relevance, and therefore requires engineering tools that directly address these constraints:<strong>Compress Integration</strong>, <strong>Structured notes (strutted note-taking)</strong>and<strong>Sub-Agent Arbitrators</strong>.

- <strong>Compress Integration</strong>
  - Definition: When the dialogue is close to the upper limit of the context, it is summed up with a high level of accuracy and used to re-establish a new context window to maintain long-range coherence.
  - Practice: Allow models to compress and retain structured decision-making, unsolved deficiencies, realization of details, discarding duplicate tool outputs and noise; new windows carry compressed summaries + a small number of recent high-level related work (e.g., "a number of recently visited documents").
  - Reference proposal: optimization first<strong>Call back.</strong>(Ensure that key information is not omitted) optimized<strong>Accuracy</strong>(Elimination of redundancies); a safe "light touch" compression is a clean-up of "tools in deep history and results".

- <strong>Structured notes (strutted note-taking)</strong>
  - Definitions: Also known as "agent memory". agent writes key information at a fixed frequency<strong>Enduring storage outside context</strong>, as required during the follow-up phase.
  - Value: Maintaining a durable relationship with dependency at very low context costs. For example, maintaining the TODO list, items NOETS.md, indexing key findings/dependency/blocking items, several dozen tool calls and multi-wheel contexts can still keep pace and consistency.
  - Note: Also valid in non-coding scenarios (e.g., long-term strategic missions, game/simulation of target management and statistical counts). <code>MemoryTool</code>, the external memory of the file/ vector can be easily realized and retrieved while running.

- <strong>Sub-Agent Arbitrators</strong>
  - Ideas: Senior planning and integration is the responsibility of the principal agent, with multiple specialist agents digging, calling and exploring each other's tools in a clean context window, and only returning.<strong>Condensed Summary</strong>(commonly 1,000-2,000 tokens).
  - Advantages: separate focus. A complex search context remains within the sub-agents, who focus on integration and reasoning; complex research/analysis tasks that need to be explored in parallel.
  - Experience: Open multi-intellectual body research systems show that the model has a significant advantage over single-agent baselines in complex research missions.

The method of trade-off can be based on the following empirical principles:

- <strong>Compression Integration</strong>: Fits to the task of requiring continuity in dialogue, emphasizing the "connection" of context.
- <strong>Structured Notes</strong>: iterative development and research appropriate for milestones/phased results.
- <strong>Sub-agent structure</strong>: Fits to complex research and analysis and can benefit from parallel exploration.

Even with continued growth in model capacity, "maintain coherence and focus in long interactions" remains a central challenge in building strong intelligence. Carefully, the context of the system will retain its critical value over the long term.



## Context Challenge

The main context challenges exist[Four aspects.](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html?ref=blog.LangChain.com), described separately as:

- Contamination in context - when hallucinations enter context
- The context is scattered - when the context overwhelms the training data
- Confusion - when redundant context influences response
- Context Conflict - When Different Parts of Context



### Context Poisoning: When a Hallucination Makes It into the Context

Context poisoning refers to hallucination (i.e. error or fiction of model generation) or other errors that enter context windows and are repeatedly quoted, thereby embedding the wrong information and leading to de-orbiting of agent (agent) performance. This situation can "toxicate" key parts, such as targets or summaries, so that the model is entrenched in an impossible or irrelevant objective, leading to repeated and meaningless behaviour.

### Context Distraction: When the Context Overwhelms the Training

Context Disruption occurs when the context grows too long (e.g., over 100,000 tokens), leading the model to rely too heavily on historical detail, ignoring its ability to pre-trained knowledge or to generate innovative solutions. This triggers repetitive action rather than creative problem solving, and has reduced sex before the context window is loaded.


The model does not evenly remember all the information as hard as a hard drive when it comes to hundreds of thousands of tokens. The experiment found that a leaner version of input (only a few hundred tokens) is better than a full input (tens of thousands of tokens). The results show that models perform significantly better on a leaner version than a full version. This suggests that it is difficult to capture key information when entering too long and too much noise, even in the most advanced model.

### Context Confusion: When Superfluous Context Influences the Response

Context Confusion means that irrelevant or redundant information (such as redundant tool definitions) is included in the context, forcing the model to consider it, thereby producing a suboptimal response. Even if the additional content is harmless, it dilutes the focus and reduces the quality.
In real dialogue and information, there are often "noises" that are synonyms similar but irrelevant. Models in short context can be distinguished, but in long context they are more misleading. This requires people to screen and denominate the context, so that models focus on information that is really relevant. In long context, models need to not only find the information but also to distinguish between "which is right and which is just the jamming item".

### Context Clash: When Parts of the Context Disagree

Context Clash is a more serious form of confusion, referring to conflicting information in the context (e.g. new tools or facts that contradict existing content), thus undermining reasoning, usually because the model is locked in an earlier hypothesis. This is more destructive than nothing: the bad subject here is not irrevant, it directly affects with other information in the program." In multistep interaction, early errors spread out, and models rely on flawed premises.


 Lack of "computer" reliability
We want LLM to get output of the same quality, even if it is the simplest copying task, the model will go wrong under long input. It is not a word-to-word symbol processor, but a probabilistic language generator. So it cannot be expected to handle the long context as precisely as a database or a computer, but must be compensated by structured design.




Effective context window management and context engineering are therefore essential.







## How to select context

The previous section refers to how to overcome the many challenges that the context faces. It relies on context work. The strategy of context work is divided into four main categories: writing (storage), selection, compression and isolation.

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-6.png)

### Writing Context

<strong>Writing Context</strong>This means saving it outside the context window to help Agent carry out his task.
There are two main groups:

- <strong>Temporary Noteboard</strong>
A temporary workspace that records the middle reasoning of the model, so that the process of thinking is visible."Temporary Noteboard"Note is a method of keeping information permanently while Agent is on mission. The idea is to keep the information outside the context window so that Agent can use it.
- <strong>Memory</strong>
Agent combined the newly occurring context with existing memories, processed into updated memories

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-8.png)



### Select Context

When the amount of information is increasing, the choice is more important than how it is stored. The context is to select the truly relevant part from all available sources of information at each call.

Specific possible contexts are:

- <strong>Temporary Noteboard (Scratchpad)</strong>: i.e. the temporary board referred to above, as a model"Work memory."Space to record the reasoning process, intermediate results and thinking steps. In multistep tasks, the model can include information on the current state of reasoning, completed sub-tasks, issues to be addressed, etc., in the provisional notebook board, to facilitate reference and adjustment of subsequent steps.

- <strong>Memoory</strong>The short-term memory preserves historical dialogue and context information from current sessions and ensures consistency in dialogue; the long-term memory stores long-term information on the sustainability of cross-session messages such as user preferences, historical interactions, personalization settings, etc., and helps models to provide more personalized and consistent service experiences.

- <strong>Tools</strong>In the Agent system, the tool itself is a context. When the model calls API, plugins or external functions, it must understand the description of the tool (including functional description, parameter requirements, return formats, etc.) and select the right tool in the right context. Feedback from the call is also entered as a new context to guide the next decision of the model. The availability of the tool, the state of implementation, and the history of the call are all important context information.

- <strong>Knowledge</strong>This includes structured data (e.g. database tables), unstructured documents (e.g. technical files, product manuals), semantic search results in vector databases, etc. These external knowledge compensates for the time-limited nature and insufficient knowledge coverage of model training data, and enhances the accuracy and professionalism of model responses by dynamically retrieving relevant information.

### Compact Context




![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-9.png)


The compression of the context involves retaining only the token required to perform the task and optimizing the efficiency of the use of the context window by reducing redundancy information.

#### Context Summary

<strong>Summary of the dialogue:</strong>
In long, multiple rounds of interaction, the complete retention of all historical dialogues quickly consumes the context window. Through the dialogue abstract technology, early rounds of dialogue can be condensed into a concise summary format, with key messages (e.g. user preferences, important decisions, problem-solving, etc.) preserved, while leaving out redundant colds and duplicates. This will maintain the coherence of the dialogue and allow sufficient space for new interactions.

<strong>Summaries of tools:</strong>
Tool calls often return large amounts of raw data (e.g. complete API response, database query results, etc.). Through tool digests, the most relevant result fields can be extracted and retained, and non-essential elements such as metadata, debugging information can be filtered. For example, weather API may return detailed meteorological parameters, but only core information such as temperature, weather conditions, etc. will be retained after the summary, significantly reducing token consumption.

#### Context trim

<strong>Rules-based trim:</strong>
A hard-coding-inspired approach can be used to proactively remove outdated or low-priority contexts. Common strategies include:
- Remove older news from the history of the dialogue and keep the latest N-round of dialogue
- Remove completed sub-task records, only keep current task-related information
- Delete expired temporary data or failed tool call result

<strong>Smart trim:</strong>
A higher-level approach can dynamically select which context clips to retain on the basis of a correlation rating. By calculating semantic similarity or by scoring materiality, priority is given to retaining the information most relevant to the current task, and the historical content of low relevance is automatically phased out.


### Segregation Context

The isolation context involved the division of the context to assist Agent in carrying out his mission.

#### MultiAgent Structure

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-10.png)

<strong>Attention separated:</strong>
Disaggregating complex and large tasks into separate sub-tasks, each of which is the responsibility of a dedicated Agent. This design follows the principle of single responsibility, which focuses each Agent on specific areas and enhances the maintenance and scalability of the system as a whole.

<strong>Agent isolation:</strong>
Each sub-unit has separate resources and configurations:
- <strong>Specialized Tool Set</strong>: each Agent can only access the specific tools needed to fulfil its mandate and avoid the selection difficulties caused by the proliferation of tools
- <strong>Independent System Command</strong>: mission-specific system alerts, defining Agent ' s role positioning and code of conduct
- <strong>Separated Context Window</strong>_: Agents maintain their context space without interference and avoid unrelated information contamination

<strong>Agent Collaboration:</strong>
Communications and data transmission between multiple Agents are carried out through clear interfaces, with Agent or route layers responsible for task allocation and integration of results, resulting in a collaborative workflow.

#### Implementation of environmental segregation

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-11.png)

<strong>Context separated from execution:</strong>
The code execution environment is isolated from the LLM context window, which does not require direct access to the original output data of all tools.

<strong>Process layer design:</strong>
Add a layer between tool implementation and LLM:
- The tool is implemented in a separate sandbox environment, producing raw output
- Process layer filtering, conversion and summary of original results
- Only refined key messages will be passed to the LLM context

This isolation has increased security and reduced token consumption, allowing LLM to focus on top-level decision-making rather than bottom-up detail.




### Summary

The four actions of the context project — writing, selecting, pressing, sequestering — are not piecemeal techniques, but a system approach.
They address, respectively, the loss of information, redundancies, overloading and conflicts of information.
When these four strategies are systematically implemented, Agent can operate in a complex environment.


## Put context engineering into practice


The context works are performed using LangSmith and LangGraph, and this part may be referred to in chapter IX.



## Summarizing and thinking: RAG is dead?

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image.png)


Jeff mainly criticized the traditional RAG."Retrieval, Enhancement, Generation"Three different concepts are bound together, leading to conceptual confusion and practical ambiguity. Re-examine RAG from the context engineering perspective, which can be broken down into clearer steps:

<strong>Traditional RAG vs context engineering perspective (Advanced RAG):</strong>

| Phase | Traditional RAG | Context Engineering Method |
|------|---------|----------------|
| <strong>Search</strong> | Simple vector similarity search | Mixed search: multiple strategies combining vector search, keyword matching, reordering, etc. |
| <strong>Filter</strong> | Usually missing or poor. | Smart filter: remove redundant, obsolete or unrelated content |
| <strong>Sort</strong> | Based on a single similarity fraction | Multi-dimensional sequencing: prioritize the delivery of the most critical information, taking into account factors such as relevance, freshness, credibility, etc. |
| <strong>Evaluation</strong> | Lack of systematic assessment | Build gold data sets to quantify the quality of retrieval, the accuracy of answers and the efficiency of context utilization |

<strong>Core improvements:</strong>
- <strong>Diversification of search strategies</strong>: No longer rely on a single vector search, but instead use techniques such as dense search, thin search, semantic reordering, etc., according to the profile of the mission
- <strong>Context Quality Priority</strong>: The emphasis is not on sending LLM"The more, the better."♪ But ♪"The more precise the better.", by filtering and sorting to ensure the quality of the context
- <strong>Closed circle optimization</strong>: Optimizing search strategies, filtering rules and sequencing algorithms through assessment of data sets for continuous iterative use to produce measurable and improved engineering processes

This perspective transforms the RAG from a black box process to a decompositionable and optimized context engineering issue, making it more operational and scalable.

So context engineering is both a systematic engineering practice and an art that requires trade-offs. It requires us to judge with precision the following four questions in mass information:

- <strong>Write</strong> • What information should be included in the context?
- <strong>Select</strong> - What are the most relevant and necessary elements?
- <strong>Compress (compression)</strong> • What can be summarized or simplified?
- <strong>Isolate (separate)</strong> — Which need to be separated into independent space?

It is only by understanding these issues that effective context work can be achieved and the perfect combination of art and engineering can be achieved.

![alt text](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/05_%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B/images/image-12.png)


## References


In the end, the sea is a nine-year-old. Context Project: Key Technologies for Optimizing Agent 's Performance[EB/OL]. (2025-07-10)[2025-10-21]. https://www.bilibili.com/video/BV1w3GNzeEHb/?spm_id_from=333.1387.upload.video_card.click&vd_source=0f47ed6b43bae0b240e774a8fd72e3e4


Drew Breunig. How Long Contexts Fail[EB/OL]. (2025-06-22)[2025-10-21]. https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html?ref=blog.LangChain.com


Latent.Space, Jeff Huber, Swyx. RAG is Dead, Context Engineering is King[EB/OL]. (2025-08-19)[2025-10-21]. https://www.latent.space/p/chroma

RAG is dead. Why is context engineering king?[EB/OL]. (2025-09-03)[2025-10-21]. https://www.woshipm.com/ai/6264065.html
