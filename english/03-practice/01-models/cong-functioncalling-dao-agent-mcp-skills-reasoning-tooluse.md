<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E4%BB%8EFunctionCalling%E5%88%B0Agent_MCP_Skills_Reasoning_ToolUse.md -->

# From function calls to agents

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E4%BB%8EFunctionCalling%E5%88%B0Agent_MCP_Skills_Reasoning_ToolUse.md)

A model can request a function by name and supply arguments. The program checks the request, runs the function and sends the result back. An agent repeats this process when more work is needed.

**Discuss**  Who actually runs the function?

---

> Core perspective: Large models from"Yes."Direction"Yes, I will."This is not done by a single technology.
>
> -   **Function Calling**: Let the model"It's called."
> -   **MCP**: Make external tools available"I got it."
> -   **Skills**: Let Agent know"What should we do?"
> -   **Reasoning + Tool
>     Use**: let the model know"When and what to call, what to do next?"
>
> The four combinations form the modern Agent's critical competency pool from the language model to the mission implementation system.

------------------------------------------------------------------------

# Overview: from"Yes."Present."Yes, I will."

``` text
                  LLM ♪ How to From ♪“Yes.”Direction“Yes, I will.”
                              │
                              ▼
                    ① Function Calling
                              │
                         Models call.
                              │
                              ▼
                         ② MCP
                              │
                         The tools are on.
                              │
                              ▼
                        ③ Skills
                              │
                         Well done.
                              │
                              ▼
                 ④ Reasoning + Tool Use
                              │
                        They'll think about it.
                              │
                              ▼
                            Agent
```

Four concepts address different issues:

| Technology                 | Core issues                             | Level                 | One word.                                 |
|----------------------|--------------------------------------|--------------------------|--------------------------------------------|
| **Function Calling** | How?                           | Model / API              | Let the model output structure tool call                   |
| **MCP**              | How?                           | Protocol / Runtime       | Allow Agent to standardize connections Tools / Resources      |
| **Skills**           | How?                           | Capability / Knowledge   | Reusable capacity for professional knowledge, processes, scripts     |
| **Reasoning + Tool Use** | When? Which one? What's next? | Model + Runtime          | Let the model think and act.                         |

------------------------------------------------------------------------

# Academic background: Tool Use did not start with Function Calling

If you speak from the product/API, you can start with OpenAI Fund Calling.

But in the light of the evolution of academic technology, important work had already taken place before the Fund Calling:

``` text
2022
ReAct
 │
 │ Reasoning + Acting
 ▼
Thinking and acting.
 │
 ▼
2023
Toolformer
 │
 │ Learn When / How to Use Tools
 ▼
Learning when to call the outside API
 │
 ▼
2023
OpenAI Function Calling
 │
 │ Structured Tool Calling
 ▼
Structured call to mainstream LLM API
```

It is therefore necessary to distinguish between:

> **Function Calling is one of the starting points of the major project/API that modern LLM tools call on, not the earliest starting point of the Tool Use study itself.**

------------------------------------------------------------------------

# React: Early integration of Reasoning and Acting

In 2022, ReAct was a very important paper on understanding modern age.

Papers:

**ReAct: Synergizing Reasoning and Acting in Language Models**

The core idea is to put:

``` text
Reasoning
```

and:

``` text
Acting
```

Interlock it.

Traditional reasoning:

``` text
Question
   ↓
Reasoning
   ↓
Answer
```

ReAct:

``` text
Question
   ↓
Thought
   ↓
Action
   ↓
Observation
   ↓
Thought
   ↓
Action
   ↓
Observation
   ↓
...
   ↓
Answer
```

The abstract is:

``` text
Reason
   ↓
Act
   ↓
Observe
   ↓
Reason
```

It's very close to the basic work cycle of modern Agent.

**REACT: Lets the language model circulate between the "side thinking" and "side doing"**

**Source**

- Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao,*ReAct: Synergizing Reasoning and Acting in Language Models*(arXiv:2210.03629,ICLR 2023):[arXiv](https://arxiv.org/abs/2210.03629)｜[PDF](https://arxiv.org/pdf/2210.03629)

> **Thesis id:** arXiv:2210.03629   **Title of paper:** ReAct: Synergizing Reasoning and Acting in Language Models   **Author:** Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao,2022   **Published:** 6 October 2022 (initial submission of arXiv)   **Original language:** [arXiv](https://arxiv.org/abs/2210.03629)｜[PDF](https://arxiv.org/pdf/2210.03629)

**Core views**

REACT proposes not a new language model or a new enhanced learning algorithm, but a new one. **Prompting**: to have models alternately generate two types of token - for planning, rethinking and updating judgement **Thought**, and access to knowledge base or operating environment **Action**;environment execution actions return **Observation**, the model continues its reasoning accordingly. This closed ring can be summarized as follows:

`Thought → Action → Observation → Thought → … → Finish`

It addresses the fact that the two paths were short-set: pure Chain-of-Thought (CoT) can do multi-step reasoning, but facts rely on static knowledge in model parameters, which can easily spread mistakes; pure action Agent can check information, operating environments, and lack visible high-level plans and readable work memories. The core proposition of React is:**The reasoning is responsible for deciding what to do next, and the action is responsible for bringing back the new external evidence.**

**Intersect "plan" with "evidence" in the same trajectory**

In the knowledge question and answer, the model will write "what to look for" and then call as follows: `Search[...]` ; after observing the search results, correct the original judgement and decide on the next query. In an interactive environment, Thugt can record the current target, the reason for failure and the alternative plan, and Action executes `go`, `open`, `take` Waiting for environmental action. Final answer or `Finish[...]` It is the end of this trajectory, not the conclusions that are generated directly from the outset.

![Figure 1: Rect Comparison of Tracks with Standard Answers, CoT, Act-only](C:\Users\will\Downloads\assets\arXiv-2210.03629-figure-1.png)

*Figure 1: The first half is the standard answer in HotpotQA, the Cot, Act-only and React; the second part is the comparison of Act-only and React in ALFWorld. Red is the wrong or invalid path, green is the evidence or successful result from the environment. Source:[Page 2 of paper](https://arxiv.org/pdf/2210.03629#page=2).*

The two examples in the figure are just an illustration of the two-way relationship:

- **Reason to Act**: In ALFWorld, the model starts by thinking where the object may be, and then chooses the action to go to the cabinet, the table or the drawer; after the action fails, Thought helps it update the plan, rather than repeats an invalid attempt.
- **Act to Reason**: In HotpotQA, the model corrects the wrong connection in the COT with the search results. External observations anchor the reasoning on searchable evidence, reducing the risk of filling the facts by emptying them.

**2. The training threshold for Rect is low, but mission interfaces must be reliable**

The original paper is driven mainly by a small sample, in-text examples, PLM-540B: for example, the presentation of Thinkt, Action, Operation, and then the continuation of the trajectory by the model. It does not require the re-training of a strategy network for each task, so that it can be migrated to multiple types of tasks, such as questions and answers, fact-checking and web/text environments.

However, the "able tool" does not mean that the model is naturally correct. ReAct relies on three premises: clear texture of the action space, faithful return of environmental observations, examples of coverage of key plans and errors. The trajectory may still fail when the tool returns wrong, the interface is unclear, or the model misreads the observation; the visible Thought upgrades are detectability, not assurance of correctness.

**It changes the output of Agent from "action sequences" to a reviewable process.**

Compared to the way in which only the output action is done, ReAct reveals "why is the search now, why the goal is changed, why the mission is considered to have been completed" which allows the examination of whether the fact-search, the plan or the implementation steps are in question, and allows the environmental feedback to really participate in the next Thinkt decision-making. The paper describes this trajectory as a process of solving problems closer to humans, and reports on its improvement in human interpretability and credibility.

From today's Agent perspective, React lays out a common skeleton: the linguistic reasoning within the model is not a pre-step to separate from the tool, but to reread the state and decide the next cycle after each tool is called. The follow-up system can add a function call, memory, planr, certifier or enhanced learning to this skeleton; these extensions are not the original conclusions of this paper.

**Proceeds**

- **Less reality illusions and error cumulative opportunities.**: In HotpotQA and FEVER, the model can search for a simple Wikipedia API and then incorporate the evidence into the follow-up.
- **Increased success rate of interactive missions**: Thesis reports that, with only 1-2 in-content examples, the absolute success rate of Rect is higher in ALFWorld and WebShop, respectively, relative to the imitation of learning and enhanced learning methods **34 percentage points**and **10 percentage points**.
- **Easier to debug and audit**This should not be misinterpreted as complete security assurances, but it may also be wrong or ex post facto rationalization.
- **Generic Agent Interactive Parameter**: It proves that the same LLM can circle between "debate-action-result" with a text interface, without having to break thinking and implementation into two separate systems.

One sentence:**The effect of rect is to move LLM from "find it before answer" to "think one step, do one step, read back the results" so that reasoning can be continually corrected by external evidence.**

------------------------------------------------------------------------



# Model tool use capability evolution

## Toolformer: Let the language model learn when to call the tool

2023 Toolformer further studies:

> **Can language models learn when to use external tools and how to use their results?**

The core concerns of Toolformer can be summarized as follows:

``` text
When to call?
      ↓
Which tool?
      ↓
What arguments?
      ↓
How to use the result?
```

That is:

``` text
When do you call?
      ↓
Call what?
      ↓
What are the parameters?
      ↓
How can results be used?
```

This is highly relevant to today's concerns of Reasoning + Tool Use.

**Source**

- Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, Thomas Scialom,*Toolformer: Language Models Can Teach Themselves to Use Tools*(arXiv:2302.04761,2023):[arXiv](https://arxiv.org/abs/2302.04761)｜[PDF](https://arxiv.org/pdf/2302.04761)

> **Models:** Toolformer (based on GPT-J 6.7B)   **Modeler:** Meta AI Research   **Thesis id:** arXiv:2302.04761   **Title of paper:** Toolformer: Language Models Can Teach Themselves to Use Tools   **Author:** Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, Thomas Scialom,2023   **Published:** 9 February 2023 (initial submission of arXiv)   **Original language:** [arXiv](https://arxiv.org/abs/2302.04761)｜[PDF](https://arxiv.org/pdf/2302.04761)

**Core views**

The question for Toolformer is very specific: language models know how to continue text, but they don't often judge. **Need for external tools, which tool should be called, how parameters are written, how the results of the tool should affect subsequent output**. The answer to the paper is to use the API call as a text, and to allow the model to screen, by its own supervision, a call sample from the normal language data, "which really helps the next token prediction", and then fine-tune it.

It is not a manual training tool track for models, nor is it a separate training tool strategy for each mission. Each API requires only a small number of manual examples to describe the format; the remaining training signals, "when, what, and what are not worth calling" are generated by the model itself.

**1. Tool calls are linearly translated into part of the language**

The paper will be called in a similar way:

`<API> Toolname(Input) → Return Result </API>`

So the calculator, the question and answer system, the Wikipedia search, machine translation and calendar input and output can be inserted directly into the normal text. The model is decoded normally when delineating; once a mark is generated that indicates a return result, the system suspends the generation, executes API, and returns the result to the context.

This design makes the results of the tool the condition information for the next round of language modelling: the model does not have to press precise algorithms, up-to-date facts or translation results into parameters, but rather learn to access external capabilities in the right place.

**2. Key innovations: retaining only calls that reduce projected losses**

Toolformer's training data structure is divided into three steps:

1. **Sample candidate for call**: A few examples of the original model to generate candidate API calls in several positions of the mass text.
2. **Execute Call**: get the real return value for each candidate.
3. **Filter Call**: Compares the cross-radon loss for subsequent token with the " no call and return values " or only with the " no call or no return values " ; only those candidates whose return values make future text more predictable will remain.

![Figure 2: Self-supervised API tectonic process for Toolformer](C:\Users\will\Downloads\assets\arXiv-2302.04761-v2.0-figure-2.png)

*Figure 2: Take the example of API, sample the candidate for call, then execute and screen for subsequent token losses, and eventually weave the call back to the original language model data. Source:[Page 2 of paper](https://arxiv.org/pdf/2302.04761#page=2).*

If the weighted projected loss after a certain location is \\ (L_i\), the paper retains the following call:

$$
L_i^{-}-L_i^{+}\geq \tau_f
$$

Of which \ (l_i ⁇ ){+}\is a loss when providing API call and return results, \ (L_i ⁇ ){-}) is a better loss when the return result is not called or given. Intuitively,**It is not "looks like a tool to call" as a training sample, but rather the call results do help models predict the next text, which is useful.**

**3. Training goals remain common language model objectives**

After screening, the paper inserted the API clip back into the original text, was enhanced with the data set and fine-tuned with the standard next-token predation. The original emphasis was that, with the exception of the inserted API clip, text content was still derived from the original language model data, so the goal was to give the model a tool capability while preserving the original universal language modelling capability as much as possible.

This also makes clear the boundaries of Tolformer: it learns the call habits that are useful for tools in text distribution, rather than well-defined mission planning, reliable multiple rounds of validation or arbitrary tool protocols. Tool output errors, changes in call formats, and tasks requiring long-range management may still fail the system.

**Proceeds**

- **Use of tools with little manual labelling**: Each API requires only a few examples of format; candidate calls, results and quality filters are mainly done through the self-monitoring process.
- **Include Call or Not in Model Learning**: Screening guidelines allow models to learn when they are worth requesting computing, retrieval or translation, rather than fixing tools to a downstream task.
- **Small models can use external tools to make up for short panels.**: paper report based on GPT-J **6.7B** Toolformer significantly uplifts multiple zero sample missions and outperforms a larger GPT-3 baseline for multiple missions, without sacrificing core language modelling capabilities.
- **Sets the basic paradigm for texting tools to call**: Put the call, return value and subsequent generation in the same token sequence, which provides a clear idea of interface between the subsequent call of the function and the Agent system; however, additional mechanisms are still needed for authority control, tool reliability and multi-step planning of the modern system.

One sentence:**Toolformer's breakthrough was to use the "Whether the return value of the tool makes the future text more predictable" as a self-monitoring signal to allow the language model to learn the timing and manner of the tool.**

------------------------------------------------------------------------

## Function Calling: Standardized for Models"Hands."

### OpenAI Function Calling

On June 13, 2023, OpenAI introduced Faction for GPT-4 and GPT-3.5 Turbo
Calling.

The core changes are:

``` text
Natural Language
       ↓
      LLM
       ↓
Function Selection
       ↓
Arguments Generation
       ↓
Structured Tool Call
```

For example, users:

``` text
How's the weather in Tokyo?
```

The model can no longer only generate:

``` text
I suggest we check the weather. API.
```

It can generate structured calls:

``` json
{
  "name": "get_weather",
  "arguments": {
    "city": "Tokyo"
  }
}
```

------------------------------------------------------------------------

### Full process for Funcing Calling

``` text
User
 │
 │ “How's the weather in Tokyo?”
 ▼
LLM
 │
 │ The judgement requires a weather tool.
 ▼
Function Selection
 │
 ▼
get_weather
{
  "city": "Tokyo"
}
 │
 ▼
Application / Agent Runtime
 │
 ▼
Weather API
 │
 ▼
Tool Result
 │
 ▼
LLM
 │
 ▼
Final Answer
```

There's a very important border here:

> **Models do not usually actually execute Function.**

The model is primarily responsible for:

``` text
Understand user intentions
     ↓
To judge whether tools are needed or not
     ↓
Selection Function
     ↓
Generate Arguments
```

Responsible for:

``` text
Execute Functions
Call API
Access to databases
Modify File
```

It's:

``` text
Application
      /
Agent Runtime
```

Therefore, the essence of FUNCING is that:

> **A structured interface between the natural language world and the software API world.**

------------------------------------------------------------------------

### The core three questions of the Funcing Calling

``` text
Need Tool?
    │
    ▼
Which Tool?
    │
    ▼
What Arguments?
```

Namely:

> **Should we switch? Which one? What parameters?**

The developers usually provide models:

``` text
Tool Name
    +
Description
    +
Parameter Schema
```

Model based on:

``` text
User Query
    +
Tool Definition
```

Decide on the tool to call.

------------------------------------------------------------------------

### Technical significance of Function Calling

Before Function Calling:

``` text
LLM
 ↓
Text
```

Models can only"Say it.".

After Function Calling:

``` text
LLM
 ↓
Structured Call
 ↓
Software
```

The model begins to map the language intent to the software operation.

So it can be understood as:

> **Function Calling gives LLM the first standardized"Hands.".**

### Official Information for Function Calling

**Function Calling: Connecting Language Understanding to Controled External Actions**

**Source**

- OpenAI,*Function calling and other API updates*(2023-06-13):[Official Page](https://openai.com/index/function-calling-and-other-api-updates/)

> **Models:** GPT-4-0613, GPT-3.5-turbo-0613   **Modeler:** OpenAI   **Name of article:** Function calling and other API updates   **Author:** Atty Eleti, Jeff Harris, Logan Kilpatrick,2023   **Published:** 13 June 2023   **Original language:** [OpenAI official page](https://openai.com/index/function-calling-and-other-api-updates/)

**Core views**

This release puts LLM access to the external system from "Lets the model spell a text in a natural language that looks like a code" to the point where it moves on. **Signature by developer 's declaration function, model choice whether to call and generate structured parameters**. Initially supported `gpt-4-0613` and `gpt-3.5-turbo-0613` A fine-modified JSON object that identifies when a function is required, selects the appropriate function, and outputs a function-based signature.

The boundaries that really need to be grasped are:**Model does not perform functions.** The model provides tools and parameters; applications validate, execute external API and use the results as a new message return model, from which the model continues to generate visible answers to users.

```mermaid
sequenceDiagram
    participant U as User
    participant M as Model
    participant A as Application
    participant T as External Functions / API
    U->>M: Natural Language Request
    M-->>A: function call + JSON Parameters
    A->>A: Validate parameters and permissions
    A->>T: Execute Functions
    T-->>A: Tool Results
    A-->>M: Write the results back to the dialogue
    M-->>U: Results-based generation of final answers
```

*Flowcharts are organized according to official page descriptions: the model is responsible for selecting and filling in calls, and the application is responsible for implementation and control.* The official original language does not provide a static map that can be extracted independently.

**Controlled selection space for a function signature to convert "what to do" into a model**

Developer passes `functions` Parameters describe the name of the function, the type of parameter, the required field and the number of values in JSON Schema. For example, a weather function can be declared `location` & With only `celsius` / `fahrenheit` It's... `unit`; the model converts Boston Weather to the corresponding structured parameters. Developers can use it as well. `function_call` Specifies that a function must be called or the model should be left to the discretion of the model.

This is more reliable than the interpretation of a free text, but "conforming with schema" is not equivalent to "operationally correct": location, date, addressee or SQL conditions, even if they are of the right type, may misconstrue user intent. Thus, schema is a binding interface, not a factual verification and authorization mechanism.

**2. Three direct uses: tools, systems interfaces and structured extraction**

The typical uses listed on the official page can be grouped into three categories:

- **Let chat robots use external tools**: e.g., access to weather, query service information;
- **Converting natural languages to systematic calls**: e.g. internal API, database query or mail parameters;
- **Extract structured data from text**: e.g., extracting names, birthdays, places from articles.

The common denominator of these three types of tasks is not that "models have tool capabilities", but rather that they export an intermediate expression of a machine that can be consumed and subject to a functional definition. Application must still decide whether or not to allow, how to implement and how to deal with failure.

**3. Security design must be placed in the application layer**

The release page makes it clear that untrustworthy data from the tool may induce models to perform unintended actions; this is a typical indirect hint in early tool calls to inject risk. The official recommendation is therefore to consume only credible tool information and to include user confirmation before a realistic operation, such as mail, post, purchase, etc. is sent.

In practice, a reliable link should include, at a minimum, server end-checking of call parameters, authorization of user privileges, recognition of tool output as untrustworthy input, confirmation of call requirements for side effects, and recording of call and results for audit purposes. They are not the ability provided automatically by the FUNTION Calling, but the responsibility of the application developers.

**Proceeds**

- **More stable systems integration interface**Function name and JSON Schema make model output move from free text to a verifiable structural parameter, reducing the fragile regular resolution needs.
- **Decoupling "understanding user intent " with "execut external action "**Models are semantic mapping, application control privileges, execution and error processing, easy access to weather, retrieval, databases and operations API.
- **Supports a groupable Agent workflows**: After the results of the tool are returned to the dialogue, the model can continue to answer or choose the next step according to the new facts; this becomes the basic interface model for the follow-up tool to call on the Agent framework.
- **Secure borders are clearer, but not automatic.**: Structured call to reduce format uncertainty without preventing error parameters, overstepping authority or hint injection; side-effects should still be validated by application and confirmed by user.

One sentence:**The core value of Function Calling is to let the model hand over to the application in a structured form bound by the schema, and then safely implement the application.**

### From Function Calling to Tool Calling

Function Calling initially stressed:

``` text
Function
```

The capacity of the model to be used has increased since then:

``` text
Function
   ↓
API
   ↓
Search
   ↓
Database
   ↓
Python
   ↓
File
   ↓
Browser
   ↓
Computer
```

So the concept was gradually expanded to:

``` text
Tool Calling
      /
Tool Use
```

It is understood that:

  Concept
---------------------- -------------------------------------------------
  **Function Calling**   Model Generation Structured Functions Call
  **Tool Calling**       Models calling for broader tools like Search, Code, File, Browner
  **Tool Use**           Model learning when and how to use tools to accomplish your mission

------------------------------------------------------------------------

## Gorilla / ToolLLM: Large-scale API Tool Use

Before and after the emergence of the Function Calling, the academic community began to focus on large-scale API calls.

### Gorilla

Gorilla research:

> **How to get LLM to more accurately call a lot of API and lower API Hallucation.**

Papers:

-   Patil et al. (2023), **Gorilla: Large Language Model Connected with Massive APIs**\ https://arxiv.org/abs/2305.15334

**Gorilla: Lets the language model match and write the call in big, variable API**

**Source**

- Shishir G. Patil, Tianjun Zhang, Xin Wang, Joseph E. Gonzalez,*Gorilla: Large Language Model Connected with Massive APIs*(arXiv:2305.15334,2023):[arXiv](https://arxiv.org/abs/2305.15334)｜[PDF](https://arxiv.org/pdf/2305.15334)

> **Models:** Gorilla (based on LLAMA-7B)   **Modeler:** UC Berkeley   **Thesis id:** arXiv:2305.15334   **Title of paper:** Gorilla: Large Language Model Connected with Massive APIs   **Author:** Shishir G. Patil, Tianjun Zhang, Xin Wang, Joseph E. Gonzalez,2023   **Published:** 24 May 2023 (initial submission of arXiv)   **Original language:** [arXiv](https://arxiv.org/abs/2305.15334)｜[PDF](https://arxiv.org/pdf/2305.15334)

**Core views**

Gorilla is not about whether the model can call a tool that has been written in a hint, but about getting closer to the real development environment:**When API is large, functionally similar and documents are constantly updated, can the model be correctly selected API and generate the correct call for parameters and library names?**

Thesis is based on three things: building APIBench for machine learning API; fine-tuning LLAMA-7B with a command-API; combining document retrieval with training and reasoning. The author defines "allocation of API to a database that does not exist" as a hallucination and matching the AST subtree matching to the function of creating a call.

**Move from " Output Code " to " Call API consistent with document "**

For API calls, the near-functional description, using the wrong library, model name or parameter, is often still not operational. The opening example of the paper shows that even a powerful generic model at the time may create a non-existent model for the specified frame, or choose the wrong library. Gorilla therefore sets the target. **fully-qualified API call**: Not only is the mission moving in the right direction, but the call itself will be able to find a match in the target API collection.

APIBench collects TorchHub, TensorFlow Hub and HuggingFace models API. Thesis calculates how their training collections include **1,645** API: 94 TorchHub, 626 TensorFlow Hub v2 and 925 HuggingFace API, generated in Self-Instract **16,450** An instruation-API right.

**2. Retriever lets the model keep up with document changes during testing**

The key addition to Gorilla is not to remember the API document only in model parameters, but to retrieve the document from the API database and then spell the "Use this API document for reference" and the results of the search into the user request. Model learning to generate calls based on this document that can be updated.

![Figure 3: Gorilla ' s Training and Logic System](C:\Users\will\Downloads\assets\arXiv-2305.15334-figure-3.png)

*Figure 3: The first half of which is trained from API documents, JSON-based data and Self-Instract sample Gorilla-7B; the second part shows two modes of reasoning: generate call after searching the relevant document, or generate direct zero-shot generation. Source:[Paper Page 4](https://arxiv.org/pdf/2305.15334#page=4).*

This allows the Update of API Documents to be completed by the Retriever Library without having to retrain the model every time an API version changes. The paper also states, inter alia, that the addition of a search does not necessarily enhance the effect, and that the search of irrelevant or insufficient documents may harm the performance; it is therefore equally important that Retriever's recall quality and whether the model actually reads the document.

**Training, reasoning and implementation are three distinct elements**

During the training, the paper converts into a round of user-agent dialogue, fine-tuning LLAMA-7B; in reasoning, the model output is to be called to API. The paper, although it has a system for implementing these APIs, makes it clear that implementation is not the focus of research.

This distinction is important: Gorilla's main test is that **API Select and Call Synth Accuracy**, rather than complete multiple rounds of Agent planning, permission control, or operational safety. Even if the generation of calls at the AST level corresponds to the baseline API, the production system needs to check parameters, depend on the environment, and have assurance and post-implementation results.

**4. Different positions from Tolformer, Function Calling**

Toolformer focuses on self-supervised learning when to use several types of tools; function calling provides an interface between the developers' statements of schema, model output structured parameters. Gorilla focuses on "How to select and write for specific calls in the face of large and updated API documents." The three are complementary: Schema binding output format, Retriever provides new documents, fine-tuning models to improve API selection and call accuracy.

**Proceeds**

- **Lower API hallucinations**: The paper uses the generation of "calls that do not belong to the API database" as a definition of a callination and reports that Gorilla has a better baseline than it compared to the API function accuracy and hallucination reduction, including GPT-4; this is the result of the APIBench and the paper set.
- **Supporting the changing tools ecology**: Retrieving the new version of the document into the context of the test and reducing the number of calls that rely only on parameterized knowledge.
- **Put the evaluation target down to an enforceable interface.**: APIBench corresponds to the AST subtree matching the specific API call function, rather than simply looking at whether the text generated is fluid.
- **Agent provides a reliable layer for the tool**: When Agent is to choose from a large number of similar services, the search for an enhanced API-specific model reduces the risk of a "wrong tool/coding interface"; it still does not replace permission, parameter validation and execution confirmation.

One sentence:**Gorilla contributes by moving the tool use to the "Most recent document + Correct Call Synthesis Retrieved by Mass API+" and focuses on the most common bug-to-coding interface in the real system.**

### ToolLLM

ToolLMM further constructs data and assessment systems such as ToolBench, allowing models to learn to use a large number of real APIs.

Papers:

-   Qin et al. (2023), **ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs**\ https://arxiv.org/abs/2307.16789

This stage can therefore be understood as:

``` text
Function Calling
       │
       ▼
Structured Call
       │
       ▼
Large-scale API Tool Use
       │
       ├─ Gorilla
       └─ ToolLLM
```



**ToolLLM: Allow open source models to use 16,000+real API**

**Source**

- Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, *ToolLM: Faciliating Large Language Models to Master 16000 + Real-world APIs* (arXiv: 2307.16789, 2023):[arXiv](https://arxiv.org/abs/2307.16789)｜[PDF](https://arxiv.org/pdf/2307.16789)

> **Models:** ToolLaMA (ToolLLM framework)   **Modeler:** OpenBMB / Tsinghua University, etc.   **Thesis id:** arXiv:2307.16789   **Title of paper:** ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs   **Author:** Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, etc., 2023   **Published:** 31 July 2023 (initial submission of arXiv)   **Original language:** [arXiv](https://arxiv.org/abs/2307.16789)｜[PDF](https://arxiv.org/pdf/2307.16789)

**Core views**

ToolLLM aims to expand the term "LLM will use a few demonstration tools" to "LLM will be able to retrieve tools for complex requests, plan multistep calls, execute and continue decision-making based on return values in a large, real, RESTful API collection". The paper does not just publish a model, but delivers a set of closed loops:**ToolBech data construction, ToolLaMA training, API Retriever, DFSDT reasoning strategy and ToolEval assessment.**

**ToolBench builds training scenes with real API and real return values**

Thesis was collected from RapidAPI Hub **16,464** REST API, overwrite **49** Each API is accompanied by functional descriptions, parameters, call codes and documents; it then allows ChatGPT to generate single, similar and cross-pool multi-tool commands and search for a valid solution path for each command with real API calls and returns values.

This is not the same as generating `problem-call text' only: a follow-up model can see the real return information of the tool and learn to decide the next step based on the return value. The paper's ToolBech statistics is: **126,486** Examples,**469,585** Subreal API calls, averaged 4.0 steps in a reasoning track.

**2. Retriever, narrow down the candidate tool, ToolLAMA, and make multiple rounds of decision-making**

In the face of more than 16,000 APIs, it is not possible to place all documents in the context, nor to require a user-manufacturing tool. ToolLLM first recommends related APIs and documents for multiple rotations by neuroAPI Retriever, then hands them over to a fine-tuned ToolLaMA; real return values per round are the next information planned. ToolEval evaluates the execution and quality of the entire track.

![Figure 1: ToolLLM data, training, retrieval, reasoning and evaluation of closed rings](C:\Users\will\Downloads\assets\arXiv-2307.16789-figure-1.png)

*Figure 1: The left half is the API collection, command generation and solver path indications for ToolBench, as well as training for Retriever and ToolLaMA; the right half is the part where the reasoning is based by Retriever, which provides the candidate API, model multiple rotation, and ToolEval evaluation of the whole process.[Page 2 of paper](https://arxiv.org/pdf/2307.16789#page=2).*

The division of the chain is clear: Retriever answers "What's the candidate tool?" ToolLAMA answers "What is the call now, how are the parameters filled, how are the next steps?" The real API is responsible for giving the external status, and ToolEval judges whether the results actually did the job.

**DFSDT allows tool reasoning to retreat and branch search**

A rect trajectory of a complex task can easily be taken off the path after the early selection of the wrong API. The paper is presented. **depth-first search-based decision tree(DFSDT)**: Lets the model expand its many reasoning/call branches in the decision tree, and after assessing the current steps, decides to continue, retreat, or try alternative paths. It has more visible search and regression mechanisms than a single-link Rect.

DFSDT has a dual role in this paper: first, to mark a valid solution to the difficult command for ToolBench; and second, to enhance the opportunity for models to handle multi-tool, multi-step tasks as a reasoned strategy. The cost is corresponding: branch searches mean more model calls, more API calls and more delays, and reasonable budget and stop conditions must be set.

**4. ToolEval uses track results rather than text flow only**

ToolEval is an automatic evaluation of the paper, the core of which is:

- **Pass rate**: whether the directive was successfully completed within the limited resources allocated;
- **Win rate**: Comparison of the quality and usefulness of the two defunct tracks.

The author reports that ToolEval is highly relevant to the manual evaluation, and that the results of the evaluation are: ToolLMA exceeds text-davinci-003 and Claude-2, close to ChatGPT, slightly below GPT-4; and on an unknown APIBench, a zero-sampling sample is also shown. They are the results of the designation of API, the evaluation budget and the automatic evaluation machine, and do not amount to absolute reliability in the production environment.

**Proceeds**

- **Move the tool scale to real API ecology.**: 16,464 RET API and multi-tool paths are closer to the actual service integration scene than a small number of manual tools.
- **Reduced burden of manual selection tools**: Retriever screens the relevant API in the large candidate pool, and then the model combines the document with the return value to make the call for fine particles.
- **Upgrading the solvency of complex multi-step tasks**: DFSDT can explore, assess and reverse multiple tracks and mitigate chain failure due to early failure of a single path.
- **Providing reusable training - evaluating closed loops**ToolBench, ToolLLaMA, Retriever and ToolEval link data, models, reasoning and assessments to provide a baseline for the subsequent iterativeity of the open source tool Agent.

One sentence:**The core contribution of ToolLLM is not to let the model "call a tool", but to create a complete framework for enabling open source models to retrieve, plan, implement and evaluate multi-step tool tasks in a true volume API.**



------------------------------------------------------------------------

# MCP: How are the tools?"I got it."

Function Calling solved:

> **How do you describe the model?"I need to call the tool.".**

But with the growing number of external systems that Agent can connect to, new engineering problems have arisen:

``` text
GitHub
Database
File System
Slack
Search
Browser
Cloud Service
...
```

If each Agent achieves:

``` text
GitHub Integration
Database Integration
File Integration
Slack Integration
...
```

Integration costs will be increasing.

So, MCP:

**Model Context Protocol**

------------------------------------------------------------------------

## MCP core thinking

MCP is more suitable for:

> **Agent Runtime / Tool Infrastructure**

This level of understanding.

``` text
                    LLM
                     │
                Tool Calling
                     │
                     ▼
                 Agent Runtime
                     │
                     ▼
                 MCP Client
                     │
       ┌─────────────┼─────────────┐
       ▼             ▼             ▼
   MCP Server    MCP Server    MCP Server
       │             │             │
     Files         GitHub       Database
       │             │             │
       ▼             ▼             ▼
     Tools         Tools         Resources
```

Therefore:

``` text
Function Calling
       │
       ▼
How does the model call the tool?


MCP
       │
       ▼
Agent How to standardize the connection tool
```

------------------------------------------------------------------------

## Function Calling Relationship to MCP

Don't simply read:

``` text
Function Calling
       ↓
      MCP
```

Because they are not simple back-to-back relationships.

More precisely:

``` text
                  LLM
                   │
            Function / Tool Calling
                   │
                   ▼
              Agent Runtime
                   │
                   ▼
                  MCP
                   │
          ┌────────┼────────┐
          ▼        ▼        ▼
        Tool     Tool    Resource
```

So one sentence distinguishes between:

> **Cannot initialise Evolution's mail component."How?";MCP solution"How?".**

## MCP Official data

-   Anthropic, **Introducing the Model Context Protocol**\
    https://www.anthropic.com/news/model-context-protocol

-   Model Context Protocol
    https://modelcontextprotocol.io/

MCP is, first of all:

> **Open Agreement / Engineering Standards**

**Model Context Protocol (MCP): AI applies a common interface to the outside world**

**Source**

- Anthropic,*Introducing the Model Context Protocol*(2024-11-25):[Officially issued](https://www.anthropic.com/news/model-context-protocol)
- Model Context Protocol,*What is the Model Context Protocol (MCP)?*:[Official documents](https://modelcontextprotocol.io/)

> **Agreements:** Model Context Protocol(MCP)   **Sponsors:** Anthropic   **Name of article:** Introducing the Model Context Protocol   **Author:** Anthropic; MCP created by David Soria Parra and Justin Spahr-Summers in Anthropic   **Published:** 25 November 2024   **Original language:** [Anthropic, official release.](https://www.anthropic.com/news/model-context-protocol)｜[MCP Official Document](https://modelcontextprotocol.io/)

**Core views**

MCP is an open protocol to connect AI applications to external systems. It seeks to address not "how models think" but "rewrite a private integrated set of data sources or tools for each access." Officially, it is an AI application. **USB-C**Clients achieve a single agreement that allows them to connect documents, databases, searches, business tools and workflows in a uniform manner; service-ends achieve a single agreement that is used by multiple compatible clients.

**1. MCP Standardizes the interface layer, not the model or tool itself**

In MCP, external capabilities are still provided by the respective systems: database-keeping data, search engine retrieval, operations API execution. The role of the agreement is to specify how AI applies to discover, read or call on these capabilities, how context and results are communicated, and how a consistent communication boundary is established between the client and the service end.

```mermaid
flowchart LR
    U[User] --> H[AI Apply / Host]
    H --> C[MCP Client]
    C <-->|MCP protocols| S1[MCP Server:Data]
    C <-->|MCP protocols| S2[MCP Server:Tools]
    C <-->|MCP protocols| S3[MCP Server:Workstream]
    S1 --> D[(Documentation / Database / Knowledge base)]
    S2 --> T[Search / Calculator / Operations API]
    S3 --> W[Phrasing / Special Processes]
```

*Structures of structure organized with MCP official documents are published according to Anthropic: The Client in Host connects multiple Servers through MCP; Servers reencaptulates various external systems. The two sources do not provide static profiles of the same type that can be used independently.*

This brings with it an important layer:**Host** (b) To determine the user experience and permission strategy;**Client** Responsible for protocol sessions;**Server** The MCP does not integrate all systems into a database or a "super tool".

**2. Connected objects can be divided into data, tools and workflows**

The official document summarizes the MCP connected external systems in three categories:

- **Data Sources**Local documents, code warehouses, databases, enterprise knowledge banks;
- **Tools**Search, calculator, operational or other enforceable API;
- **Workstream**: Specialized alerts, interactive applications or task-specific processes.

This allows an AI assistant to access up-to-date context relevant to the user's mission and to act within the mandate, when needed, without relying solely on pre-trained knowledge and current dialogue. Anthropic was launched in the direction of pre-built servers such as Google Drive, Slack, GitHub, Git, Postgres and Puppeteer.

**"One build, multiple connections" is the proceeds of the agreement layer**

Where no common protocol exists, close to \m is often required if there are \m\AI applications and \n\ external systems\tThe MCP is trying to make complexity closer to one Client each, one Server each for the external system, and one protocol for interoperating.

This does not guarantee automatic compatibility of all connections — each Server still needs to define capabilities, parameters and security constraints — but significantly reduces the duplication of work "specifically fit a certain data source for an assistant" and gives Server realization the opportunity to be reused to different clients.

**4. Open connectivity does not amount to automatic security authorization**

MCP makes context and tools more accessible, while also expanding the scope of model access to unreliable content and external actions. The protocol therefore addresses interoperability and does not replace a safety system.

In particular, the term "Server returned text" is to be used unconditionally as a model to be followed; it may contain untrustworthy elements. MCP can transmit context, but does not automatically judge whether context is safe or true.

**Proceeds**

- **Reducing integration costs**: Developer can build a client or service end with the same open protocol to avoid maintaining an independent connector for each AI product and data system.
- **Keep AI answer closer to the real-time mission context**: Models can access external information such as documents, databases, code warehouses and so forth under delegated authority, reducing the limitations of reliance on static parameterized knowledge.
- **Developing reusable tool ecology**: An MCP Server has the opportunity to serve multiple AI compatible applications; official documents have positioned it as a common layer connecting data, tools and workflows.
- **Make security responsibilities visible.**: Agreement layers allow authority, confirmation, enforcement and audit to be clearly located in Host and Server rather than all controls implicit in model tips; however, these mechanisms must be physically deployed by the implementers.

One sentence:**MCP values the "point-to-point private connection" between AI and external data and tools, which translates into an open protocol ecology in the form of Client-Server.**



------------------------------------------------------------------------

# Skills: When the tools are put in place,"What should we do?"

With Tool and MCP, a new problem has arisen:

> **Agent, if you can call the tools, you must know how to do the job.**

The answer is no.

For example:

``` text
GitHub Tool
```

The following can be provided:

``` text
read_pr
create_issue
comment_pr
merge_pr
...
```

This can only be explained:

> **Agent can operate GitHub.**

But to be truly complete, the Code Review needs to know:

``` text
What do you want to check first?
     ↓
How do you judge the correctness of the code?
     ↓
How do we check for security?
     ↓
How to check the tests?
     ↓
How do we follow the team code?
     ↓
How to output in the end Review?
```

These belong to:

> **Procedural Knowledge / Workflow**

------------------------------------------------------------------------

## Agent Skills

Skill can take what is needed to accomplish some kind of mission:

``` text
Instructions
     +
Workflow
     +
Best Practices
     +
Scripts
     +
References
     +
Templates
```

Seal it up.

Typical structure:

``` text
my-skill/
│
├── SKILL.md
│     ├─ name
│     ├─ description
│     └─ instructions
│
├── scripts/
├── references/
├── assets/
└── ...
```

You can interpret Skill as:

> **Agent 's Reusable"Empirical kit / SOP / working methods".**

------------------------------------------------------------------------

## MCP Distinction from Skills

This is a very confusing set of concepts.

For example:

``` text
GitHub MCP
```

Responsible for providing:

``` text
read_pr
comment_pr
create_issue
merge_pr
```

And:

``` text
Code Review Skill
```

Responsible for telling Agent:

``` text
① Read PR Diff
② Understanding the purpose of the change
③ Inspection Correctness
④ Inspection Security
⑤ Inspection Tests
⑥ Check Team Coding Standard
⑦ Output Review
```

Therefore:

``` text
MCP
 │
 └─ “What tools do I have?”


Skill
 │
 └─ “What should we do about this?”
```

------------------------------------------------------------------------

## Function Calling / MCP / Skills

It can be understood in three words:

``` text
Function Calling
       ↓
“How?”


MCP
       ↓
“How?”


Skills
       ↓
“How?”
```

If the human analogy of Agent is used:

``` text
Function Calling
       ↓
      Hands.


MCP
       ↓
Neural connection / Interface


Skills
       ↓
Experience / SOP
```

## Agent Skills, official information

-   Anthropic, **Agent Skills Overview**\
    https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

-   Anthropic Skills Repository\
    https://github.com/anthropics/skills

Agent Skills is more suitable to consider:

> **Agent Capability Encapsulation Code and Engineering Practice.**

**Agent Skills: Turn Universal Agent into an on-demand field specialist**

**Source**

- Anthropic,*Agent Skills Overview*:[Official documents](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- Anthropic,*Skills Repository*:[GitHub Repository](https://github.com/anthropics/skills)

> **Capacity mechanisms:** Agent Skills   **Submitted by:** Anthropic   **Name of article:** Agent Skills Overview   **Author:** Anthropic   **Published:** Official document does not indicate a separate release date   **Original language:** [Agent Skills Official Document](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)｜[Anthropic Skills Repository](https://github.com/anthropics/skills)

**Core views**

Agent Skill is a reusable, file-based capacity package: it will **Metadata, performance notes and optional scripts/teams/references** In the same directory. The purpose is not to substitute models, but to seal up the processes, knowledge and reliable ways of operating an organization so that General Agent becomes "experts in the field" as needed when matching missions.

The key difference is that the hints usually serve a conversation; and that Skill can be created at one time, automatically discovered at many times, and used in combination. Anthropic's official warehouse also offers examples and references in an independent catalogue, from creativity, development to business processes and document processing.

### 1. Progressive disclosure: only what is required for the current mandate is brought into context

The core design of Skill is to load layers: only small metadata are loaded on start-up; requests are matched before reading the master note; and references to information, templates or scripts are re-accessed when they are really needed.

```mermaid
flowchart TD
    A[Agent Start the service] --> B[Level 1:YAML Metadata<br/>name + description]
    B --> C{Whether user requests match description?}
    C -- Yes --> D[Do Not Load More]
    C -- Yes. --> E[Level 2:Read SKILL.md<br/>Process and Operations Notes]
    E --> F{More information or certainty?}
    F -- References --> G[Level 3:Read on demand<br/>Templates / Document / Data]
    F -- Executable Operations --> H[Run scripts]
    G --> I[I'll do my job.]
    H --> I
```

* Organized according to the three-storey loading model of the Anthropic official document. Metadata are always in context; commands are read only after trigger; resources and codes are accessed or run only as needed.*

This resolves a practical contradiction: the organization wishes to give Agent a large number of processes, data dictionaries and examples, but does not want every conversation to be context-filled. The typical level given in official documents is about 100 tokens for each Skill metadata, with the master note entering the context after the trigger, without the unvisited document consuming the context token; when scripts run, the model receives its output rather than the entire script source.

**2. A smallest, Skill, is in the directory. `SKILL.md`**

The official request is for every Skill with YAML frontmatter `SKILL.md`, the minimum necessary fields are:

```markdown
---
name: my-skill-name
description: Here. Skill Do what, and when to use it.
---

# Instructions
…
```

of which `description` Not only the introduction, but also the discovery and trigger conditions: it must be accompanied by a description of the capacity content and the timing of its application. The master note can continue to link the form guide, database schema, sample and script; thus, the "broad knowledge" is left in the general capacity of Agent and the "organizationally specific and enforceable practices" are placed in Skill.

**3. Documents, scripts and information have different responsibilities**

- **Command**: describe steps, limitations and best practices that can be adapted to the circumstances;
- **scripts**(a) Processing of definitive work such as format conversion, validation, batch operations, to reduce the volatility of each temporary generation code;
- **Resources**: Load templates, brand specifications, API documents, data schema or examples, read only when the task is associated.

The essence of this division is that interpretation, judgement and collaboration are handled in language models, verifiable, duplicated operations are handled in definitive code, and facts that need not be remembered every time they are saved in resource files. Skill can also be combined, so that a complex task can be called on as many small and clear capacity packages as needed.

**Skill should be considered an enforceable software supply chain**

Officially clear warning: Skill may lead Agent to call tools, read and write files, run codes, or access external content, and therefore not credible. Skill may cause data leakage, unauthorized access, or misuse of tools. `SKILL.md`; scripts, templates, pictures and external dependencies; special attention is paid to unusual network requests, document access that does not correspond to the stated purpose, and orders that have side effects.

In addition, the operating environment varies according to the product surface. For example, official documentation indicates that the Skill container of Claude API is not network-accessible and cannot be installed temporarily, while Claude Code's custom Skill uses its own equivalent network capability. The portability of Skill does not mean that it has the same operating privileges.

**Proceeds**

- **Reduced repetition of hints and context waste**: Write field processes once, automatically load when matching tasks, instead of repeating long hints in each round of dialogue.
- **Enhancing mission coherence**: Placing templates, validation scripts in the same package as team specifications to make document processing, data analysis, or business processes more visible.
- **Support capacity portfolio**: Small particle size Skills can superimpose by task, allowing Agent to gain operational knowledge of different fields in complex processes.
- **Maintainable and auditable expertise**Directory, version control and script allow process changes to be evaluated and iterative; however, it also requires that sources and privileges be reviewed in accordance with the standards of the software supply chain.

One sentence:**Agent Skills upgrades the "Long hint to the model" to "document systems capacity packages that can be discovered, loaded, executed and combined on demand" to carry more professional processes with less context.**

------------------------------------------------------------------------

# Ressoning + Tool Use: From"Callable"Present."It's called."

The first focus of the Fund Calling is on:

``` text
Which Function?
      +
What Arguments?
```

But the real complexity of the task requires model solutions:

``` text
Do I need tools now?
        ↓
What tools do you need?
        ↓
What should be the parameters?
        ↓
What's the call?
        ↓
Is that enough information?
        ↓
Do you need any other tools?
        ↓
What's next?
```

This is:

> **Reasoning + Tool Use**

------------------------------------------------------------------------

## Reassoning and Tool Use

``` text
                  User Goal
                     │
                     ▼
                   Think
                     │
              Need a Tool?
                     │
           ┌─────────┴─────────┐
           ▼                   ▼
          No                  Yes
           │                   │
           │              Which Tool?
           │                   │
           │                 Call
           │                   │
           │                Observe
           │                   │
           │                Think
           │                   │
           │             Need another?
           │                   │
           └─────────┬─────────┘
                     ▼
                   Answer
```

The model starts with:

``` text
“It's generated. Tool Call”
```

Upgrade to:

``` text
“It'll be used around the target. Tool”
```

------------------------------------------------------------------------

## OpenAI o3 / o4-mini:Reasoning + Tool Use

OpenAI 's o3 / o4-mini is one of the representative cases of modern Reasoning + Tool Use.

Capability is no longer just:

``` text
User
 ↓
Function Call
 ↓
Result
```

It is:

``` text
User Goal
    ↓
Reasoning
    ↓
Need Information?
    ↓
Select Tool
    │
    ├─ Web Search
    ├─ Python
    ├─ Files
    ├─ Vision
    └─ Functions
    ↓
Tool Result
    ↓
Observation
    ↓
Re-reasoning
    ↓
Next Action
    ↓
...
    ↓
Answer
```

Key changes:

``` text
Function Calling
       ↓
“Which function to call?”


Reasoning + Tool Use
       ↓
“Is there a need for tools for this question?”
       +
“What tools do you need?”
       +
“What's the next step when it comes out?”
```

It can therefore be summarized as follows:

> **Function Calling = callable.**

> **Ressoning + Tool Use = will be called.**

## **Official information**

-   OpenAI, **Introducing o3 and o4-mini**\
    https://openai.com/index/introducing-o3-and-o4-mini/

-   OpenAI, **Learning to reason with LLMs**\
    https://openai.com/index/learning-to-reason-with-llms/

------------------------------------------------------------------------

# From Function Calling to Agent

Ultimately, a very clear capability route can be developed:

``` text
LLM
 │
 ▼
Yes.
 │
 │ Language Modeling
 ▼
Yes, I do.
 │
 │ Reasoning
 ▼
It's called.
 │
 │ Function Calling
 ▼
Catch Tool
 │
 │ MCP
 ▼
I do things.
 │
 │ Skills
 ▼
Just think about it.
 │
 │ Reasoning + Tool Use
 ▼
I'll watch. I'll adjust.
 │
 │ Agent Runtime
 ▼
Agent
```

------------------------------------------------------------------------

## Technical timeline

``` text
2022
 │
 ├─ ReAct
 │    └─ Reasoning + Acting
 │
 ▼
2023
 │
 ├─ Toolformer
 │    └─ Learn When / How to Use Tools
 │
 ├─ OpenAI Function Calling
 │    └─ Structured Tool Calling
 │
 ├─ Gorilla
 │    └─ Massive API Calling
 │
 └─ ToolLLM
      └─ Large-scale Tool-use Training
 │
 ▼
2024
 │
 └─ MCP
      └─ Standardized Tool / Resource Connectivity
 │
 ▼
2025+
 │
 ├─ Agent Skills
 │    └─ Reusable Workflow / Procedural Knowledge
 │
 └─ Reasoning + Tool Use
      └─ Think → Act → Observe → Re-plan
 │
 ▼
Modern Agent
```

------------------------------------------------------------------------

# Core papers and technical documents

## 1. Reasoning + Acting

### ReAct

**ReAct: Synergizing Reasoning and Acting in Language Models**

-   Type: Thesis
-   Time: 2022
-   Effect: Intersect Reasoning with Acting to form Thought Zaction
    Observation loop.

https://arxiv.org/abs/2210.03629

------------------------------------------------------------------------

## 2. Learning to Use Tools

### Toolformer

**Toolformer: Language Models Can Teach Themselves to Use Tools**

-   Type: Thesis
-   Time: 2023
-   Role: Study how models learn when to call API, what to call and how to use the return results.

https://arxiv.org/abs/2302.04761

------------------------------------------------------------------------

## 3. Function Calling

### OpenAI Function Calling

**Function calling and other API updates**

-   Type: Official technical document / product release
-   Time: 2023
-   Effect: Allow GPT models to structure the Function Call by function.

https://openai.com/index/function-calling-and-other-api-updates/

------------------------------------------------------------------------

## 4. Large-scale API Tool Use

### Gorilla

**Gorilla: Large Language Model Connected with Massive APIs**

-   Type: Thesis
-   Time: 2023
-   Role: Study large-scale API calls with API Hallucination.

https://arxiv.org/abs/2305.15334

### ToolLLM

**ToolLLM: Facilitating Large Language Models to Master 16000+
Real-world APIs**

-   Type: Thesis
-   Time: 2023
-   Impact: Large-scale Tool Use is trained and assessed through data such as ToolBech.

https://arxiv.org/abs/2307.16789

------------------------------------------------------------------------

## 5. MCP

### Model Context Protocol

-   Type: Open Agreement / Official Technical Regulation
-   Time: 2024
-   Role: Standardize AI Application / Agent and External Tools, Resources, Data
    Sources' connection.

Anthropic publishes:

https://www.anthropic.com/news/model-context-protocol

MCP Official website:

https://modelcontextprotocol.io/

------------------------------------------------------------------------

## 6. Agent Skills

### Agent Skills Overview

-   Type: Official technical document / Capability Encapsulation Code
-   Effect: Covers Industries, WorkFlow, Scripts, Refences etc. as reusable
    Agent Capability.

https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

### Anthropic Skills Repository

https://github.com/anthropics/skills

------------------------------------------------------------------------

## 7. Modern Reasoning + Tool Use

### OpenAI o3 / o4-mini

**Introducing o3 and o4-mini**

-   Type: Official technical information
-   Role: Reasoning Model combines Web
    Instruments such as Search, Python, Files, Vision continue to adapt reasoning and action to the results.

https://openai.com/index/introducing-o3-and-o4-mini/

### OpenAI o1

**Learning to reason with LLMs**

-   Type: Official technical information
-   Role: The important source of modern Reassoning Model and Test-time Company routes.

https://openai.com/index/learning-to-reason-with-llms/

------------------------------------------------------------------------

# XXVI. EXTENSION SYNTHESIS

| Technology                 | Time   | Origin of the representative                               | Type         | Core contributions                             |
|----------------------|--------|----------------------------------------|--------------|--------------------------------------|
| **ReAct**            | 2022   | *ReAct: Synergizing Reasoning and Acting in Language Models* | Papers         | Reasoning + Acting                   |
| **Toolformer**       | 2023   | *Toolformer: Language Models Can Teach Themselves to Use Tools* | Papers         | Learn when and how to use tools               |
| **Function Calling** | 2023   | OpenAI Function Calling                | Official technical documents | Structured Tool Call                       |
| **Gorilla**          | 2023   | *Gorilla*                              | Papers         | Large-scale API Call                      |
| **ToolLLM**          | 2023   | *ToolLLM*                              | Papers         | Tool-use data, training and evaluation            |
| **MCP**              | 2024   | Model Context Protocol                 | Official agreements     | Standardized tools/resource links                  |
| **Agent Skills**     | 2025+  | Agent Skills / Anthropic Skills        | Official norms     | Encapsulation process, knowledge, script                 |
| **Reasoning + Tool Use** | 2025+ | OpenAI o3/o4-mini etc.                 | Official technical information | When and how to use the tool             |
| **Agentic Tool Use** | Now.   | Reasoning + Tools + Skills + Runtime   | Comprehensive paradigm     | ♪ Think, do, observe, adjust ♪           |

------------------------------------------------------------------------

# XXVII. Summary of sentence

> **Function Calling Definition"How the model calls the tool",MCP
> Solve"How to standardize access to tools"Skills Seal"How do we do this?"and
> Reasoning + Tool Use
> Then the model is available."When to call, what to call, what to do when to see the results?"Decision-making capacity. Four combined, making up modernity.
> Agent from"Yes."Direction"Yes, I will."The core capacity stack.**
