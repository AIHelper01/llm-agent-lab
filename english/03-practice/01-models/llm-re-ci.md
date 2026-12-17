<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/LLM%E7%83%AD%E8%AF%8D.md -->

# Common LLM terms

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/LLM%E7%83%AD%E8%AF%8D.md)

A token is a unit of text. The context window limits how many tokens a model can work with at once. Latency measures waiting time, while throughput measures work per unit of time.

**Discuss**  Which measure matters when a class sends 30 requests at once?

---

> **Source Description**This paper gives priority to original papers, official standards and official technical blogs of manufacturers. The technology that can be identified for the first time or published for the first time will be clearly labelled as "presented"; the concept of engineering, which does not have a recognized single source, will be based or representative, and will not equate "representative work" with "starting up".

## Token

The text generation model and the embedded model are both described in one way or another. **Token** . Token usually corresponds to the frequent combination of characters in the text.

For example, the string " Tokenization " may be split into " Token " and " ization " Token; a short and common word such as " the " is usually considered to be a complete Token. Note that in English sentences, the first token corresponding to each word usually contains spaces in front of the word.

Token can be understood as a model reading unit. We humans read Chinese word by word, English by word. But models are neither word by word nor word by word -- they cut text into pieces of varying sizes with a set of their own "tookenizers", each of which is Token.

Why not just word by word or word? Because the model needs to balance the words "show size" and "sequence length":

- Each HK type is a Token, with a small vocabulary but a long sequence (models need to add more steps).
- Each word is a Token, short sequence, but the vocabulary explodes (too many words in Chinese).

So the actual compromise is--**Subsymmetrical split method**(e.g. BPE, Unigram), high frequency words are kept as a whole and low frequency words are broken into smaller pieces.

You can imagine Token as a Lego block. The usual blocks are bigger (like "hello" might be a Token), and the non-used words can be broken into smaller blocks.

Token is not a strict equivalent of a word or a word:

- One word may have been broken down into more than one word in English.
- Chinese may be broken down into more than one word, or multiple words may be combined into one word (depending on the frequency of the word and the vocabulary).

It's usually used in engineering.**Empirical estimates**Do capacity planning, use**Actual API returned usage**I'm doing exact billing and monitoring.

**Source for Token, BPE and Unigram**

Token is the basic concept of long-standing linguistics, codification principles, and the processing of natural languages, and is not the first to be presented in a large-language model or in a paper.

| Technology | Origin or representational information | Annotations |
| --- | --- | --- |
| BPE Original Algorithm | Philip Gage,[*A New Algorithm for Data Compression*](https://www.derczynski.com/papers/archive/BPE_Gage.pdf),1994 | Initial data compression algorithm, not proposed for NLP |
| BPE Subsymmetrics | Sennrich, wait.["Neural Machine Translation of Rare Words with Subword Units"](https://aclanthology.org/P16-1162/),ACL 2016 | Use BPE systems for sub-symmetrical translation of nerve machines to promote their spread in NLPs |
| Unigram Subword Model | Taku Kudo,["Subword Regularization"](https://aclanthology.org/P18-1007/),ACL 2018 | Proposes regularisation of sub-words and sub-words based on Unigram Language Model |
| SentencePiece | Kudo, Richardson,["SentencePiece"](https://aclanthology.org/D18-2012/),EMNLP 2018 | From original text training, non-linguistic subwords Tokenizer |

**Example of the Token conversion process**:

- Original language:`Hello, I'm little. G.`
- Cut:`[Hello.]` `[,]` `[I am.]` `[Small G]` `[.]`
- Statistics: Original 9 characters  ⁇  Token 5  ⁇  compressions about 1.8 times

![Example of the Token conversion process](https://oss.javaguide.cn/github/javaguide/ai/llm/llm-token-process.png)

N.B.: The actual Token cut is achieved by Tokenizer of the model supplier, and different suppliers may have different Token sequences for the same text.

For example, in openai:

OpenAI large language model **Token** Token processes text for basic units. Token is a common combination of characters that are summarized from a large number of text. Models understand language by learning statistical relationships between Token and predict the next Token according to the existing Token sequence.[Get more.](https://platform.openai.com/docs/concepts#tokens).

You can use the bottom tool to see how a text may be broken down by a language model into Token, and the total number of Tokens that this text contains.

![image-20260901094743532](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901094743532.png)

![image-20260901094759876](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901094759876.png)

## Embedding

Embedding is a numerical expression of the transformation of the concept into a set of digital sequences that allows computers to understand more easily the relationship between different concepts. Our Embedding model performed better than the leading model at the time in the three standard benchmark tests, where the code search performance increased by 20% in relative terms.

Embedding is particularly suited to natural languages and codes. The resulting vector can easily enter other machine learning models and algorithms for clustering, search, etc.

![image-20260901120253466](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120253466.png)

Embedding, which is closer to the value, is usually the more semanticly similar. For example, the embedded vector of "canine companies say" (says canine partners) is closer to the embedded vector of "woof" and is further away from the embedded vector of "meow".

![image-20260901120353106](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120353106.png)

I'm sorry, I'm sorry.[https://projector.tensorflow.org/](https://projector.tensorflow.org/)

**Origin and representation of Embeding**

Embedding/distributional expressions are not first presented in a single paper. The word vectors in modern neurolinguistic models usually trace to the following jobs:

| Technology | Origin or representational information | Annotations |
| --- | --- | --- |
| Distributional expression in a neurolinguistic model | I don't know what to do with it.["A Neural Probabilistic Language Model"](https://www.jmlr.org/papers/v3/bengio03a.html),JMLR 2003 | Continuous vectors of joint learning words in neurolinguistic models |
| Word2Vec | Mikolov and others are not the same.["Efficient Estimation of Word Representations in Vector Space"](https://arxiv.org/abs/1301.3781),2013 | Large-scale application of the CBOW and Skip-gram drive |
| Sentence-BERT | Reimers, Gurevych,["Sentence-BERT"](https://arxiv.org/abs/1908.10084),EMNLP 2019 | Generate a sentence vector suitable for semantic similarity and retrieval using a twin network |
| OpenAI Embeddings API | OpenAI,["Introducing text and code embeddings"](https://openai.com/index/introducing-text-and-code-embeddings/),2022 | Direct source of pictures and illustrative text of this section, also the OpenAI Embedings product release page |





## Sample parameters

The model gives the vocabulary every step of the way**Every one.**Token, give me a score. **logits**) The higher the score, the more the model feels the word should appear here.

So, for example, the hypothetical model is completing "The Weather Today."__It may give such a score:

| Candidate Token | Original Scores (logit) |
| ---------- | ----------------- |
| Okay.         | 5.0               |
| Good.       | 3.2               |
| Great.         | 2.1               |
| Oh, shit.       | 0.5               |
| Purple       | -8.0              |

Original scores are not probabilities. They need to pass. **softmax** Assuming that the pool of candidates is only five in the table, the result of the calculation is about:

| Candidate Token | Probability     |
| ---------- | -------- |
| Okay.         | 81.21%   |
| Good.       | 13.42%   |
| Great.         | 4.47%    |
| Oh, shit.       | 0.90%    |
| Purple       | < 0.001% |

Finally, the model distributes "draw lots" (sampling) on this probability to determine which token to output.

Decoded parameters (Temperature, Top-p, Top-k, etc.) are controlled in this process of "scoring probabilities and drawing lots":

- Temperature: Adjusts the shape of the probability distribution to make the high-point options more prominent or evenly balanced.
- Top-p / Top-k: Cut off the undesired candidate and narrow down the "drawing pool".
- Penalty Series: Reduce the scoring of words that have appeared to prevent "repeat machines".

![Temperature parameter: control randomity of model output](https://oss.javaguide.cn/github/javaguide/ai/llm/llm-temperature-params.png)

**Source and representative work on sampling strategy**

Softmax and Temperature, which predate the LLM era, are common methods in probabilistic modelling; more explicit representation in modern text generation is as follows:

| Technology | Origin or representational information | Annotations |
| --- | --- | --- |
| Softmax Probability Model | I don't know what to do with it.["A Neural Probabilistic Language Model"](https://www.jmlr.org/papers/v3/bengio03a.html),2003 | Representational early work using Softmax to calculate probabilities in neurolinguistic models |
| Top-k Sampling | Fan Wait,["Hierarchical Neural Story Generation"](https://arxiv.org/abs/1805.04833),2018 | A representative work using Top-k random sampling in text generation |
| Top-p / Nucleus Sampling | Holtzman, wait.["The Curious Case of Neural Text Degeneration"](https://arxiv.org/abs/1904.09751),2019 | Nucleus Sampling, which is what Top-p used to say today |
| Temperature, Top-p, Penalty Arguments | [OpenAI API Reference](https://developers.openai.com/api/reference/resources/completions/methods/create/) | Official definition of API parameters; Presence/Frequency Penalty is controlled by product-level decodement and does not have a single recognized first paper |

## Function Calling

Objective: To enable the model to use new functions and data, thereby improving compliance with directives and responding to user requests.

**Function Calling**It's also called**Tool Call (Tool Calling)**This provides a powerful and flexible way for the OpenAI model to connect external systems and access information other than training data.

This guide will describe how the model can be linked to the data and operations provided by your application, including:

- Use a function tool defined by JSON Schema;
- Use a custom tool to support the input and output of free-format text.

**Tool Call Process**

The tool call is a multi-step process of interaction between the application and the model through OpenAI API. The whole tool call process can be summarized as five main steps:

1. Send requests to models and provide tools that the models can call;
2. (a) Call requests for the tool to receive the model return;
3. The application implements the corresponding code locally based on the parameters provided by the tool;
4. Sending the results of the implementation of the tool back to the model;
5. Receives the final response generated by the model or continues to process a new set of tools initiated by the model.

![Function Calling Flowchart](https://cdn.openai.com/API/docs/images/function-calling-diagram-steps.png)

**Source of the Function Calling**

OpenAI on **13 June 2023**Published API capability called Function Calling:["Function calling and other API updates"](https://openai.com/index/function-calling-and-other-api-updates/). The current official document will also name the Fund Calling as Tool Calling:[Function Calling Guide](https://developers.openai.com/api/docs/guides/function-calling).

What needs to be distinguished is that the idea of "letting the language model use external modules" has emerged earlier, for example, [MRKL Systems](https://arxiv.org/abs/2205.00445)(2022) and [Toolformer](https://arxiv.org/abs/2302.04761)(2023); however **Function Calling, this API name and JSON Schema interface, usually dating back to OpenAI 2023 for product release**.

# Three projects

## Prompt&Prompt Engineering

Prompt is an input instruction for the large language models (LLM) that can contain tasks, background, constraints and output formats.

The LLM generates follow-up Token based on the current context. When the project boundary, the information and the form of the result required are not specified, the model can only complete these conditions on its own, making it easier for the output to deviate from or fabricate them. Prompt's role is to clarify this part of the condition.

In short, Prompt is the command that we enter into the large language models (LLM). From the mechanism of generation, LLM generates follow-up to the Token based on context; from the effect of application, it displays a certain semantic understanding and command follow-up. But this ability depends on input into the context, and borders are prone to distortion or fabrication.

Prompt's going to do it to narrow down the search of the model.

The more vague the command, the easier the model is to guess. The more structured the command, the easier the output is to be controlled.

Prompt writes well, not for length, to see if it's clear about the mission.

A qualified Prompt usually has four things to say: Role, Task, Context, Format.

**Source and representation of Prompt Engineering**

Prompt Engineering is the project direction that has evolved with pre-trained language models and In-content Learning, and there is no recognized single inventor.

| Work | Origin | Contribution |
| --- | --- | --- |
| GPT-3 / In-context Learning | Brown, wait.["Language Models are Few-Shot Learners"](https://arxiv.org/abs/2005.14165),NeurIPS 2020 | Show new tasks performed in context through natural language commands and a few examples |
| Prompt Programming | Reynolds, McDonell,["Prompt Programming for Large Language Models"](https://arxiv.org/abs/2102.07350),2021 | The early system discussed how to use natural language Prompt to control large models |
| Prompt-based Learning Overview | I don't think so.["Pre-train, Prompt, and Predict"](https://arxiv.org/abs/2107.13586),2021/2023 | Systemize Prompt templates, answer maps and Prompt learning methods |
| Chain-of-Thought | Wei wait.["Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"](https://arxiv.org/abs/2201.11903),NeurIPS 2022 | Proposing the enhancement of the performance of complex reasoning tasks through intermediate reasoning steps |

![image-20260901120427565](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120427565.png)

| Elements              | Role                             | Common expression                                        |
| ----------------- | -------------------------------- | ----------------------------------------------- |
| Rolle.      | Tell the model where to use knowledge and tone. | "You're a 10-year-old Java Architect."              |
| Task      | It's a sign of what to do.               | "Please evaluate the performance of the following codes"                      |
| Context. | Supplementary and mandate-related background             | "QPS 2000 on current line, response time exceeding 500 ms"           |
| Format    | What does it look like?                 | "Output JSON, with bottleneck, solution" |



## Context & Context Engineering

**Context Window**It is LLM's Work Memoory. It determines the amount of text that the model can process or "remember" at any given time (in Token).

- Continuity of dialogue: determine how long the model can have multiple rounds of dialogue without forgetting early details.
- Single processing capacity: determines the maximum document, code library or data sample that the model can handle once in a while.

"Model support 128K/200K/1M" refers to the total Token ceiling that can be placed in the model at a call. Most of the context windows of the models contain the sum of inputs and outputs, but some suppliers (e.g. Google Gemini) have separate restrictions on inputs and outputs, with specific API documents available before use.

Context windows are often hidden:

![Context Windows = "Working Memory" of LLM](https://oss.javaguide.cn/github/javaguide/ai/llm/llm-context-window.png)

- System Prompt: System command to regulate model behaviour (hidden to users, but occupied window).
- User Prompt: Business data and instructions.
- History of multi-cycle dialogues: a record of past events.
- RAG Retrieving Stake: Additional information retrieved from the external knowledge base.
- Tool calls Schema: Function definition and parameter structure.
- Format cost: Special characters, line breaks, Markdown tags, etc.
- Token:**Output also takes context window**.

So, you can really plug into Prompt's "effective business content" much less than the nominal ceiling.

**Context Engineering**

The context window contains more information, which does not mean that Agent will use it steadily. After a call is mixed with an expired state, irrelevant logs or dozens of similar tools, the model may still miss the conditions that really influence decision-making.

Context Engineering deals with the assembly of pre-recall information: rules for access to information, evidence to search as needed, tools to see at this stage, when history is compressed, and how the original results are to be quoted. Long tasks also deal with cross-window state interfaces, avoiding the loss of bindings, version numbers and unfinished matters after summary.

**Same Agent, why is it so bad?**

![It's the same as the electrician. Why is it so bad?](https://oss.javaguide.cn/github/javaguide/ai/context-engineering/why-the-same-agent-performs-so-differently.png)

Here's the example of when the electrician sells.

G.A.: "Md, what about the earphone I bought last week?

If Agent has very little context, it's probably going to go back like this: "Sorry for the inconvenience. What headphones are you buying? What is the order number? Can you describe the exact performance of the malfunction?"

It's not a very problematic answer, but it's very annoying about a post-sales scene. It's only a question-and-answer process, and it doesn't go to the initiative.

Let's see what we can do with a full rewriting.

Before calling LLM, the system will find out what information is available:

- Checking order system, tracking the purchase of records until last week: WH-10000XM5, March 25th.
- Checking for warranty. We've found it in seven days without reason.
- Checking history sheets, finding that the user is an old customer, and there was no post-sale dispute.
- Mount `create_return_order` and `check_inventory` Tools

Then Agent can reply: "Hello, find out what Sony WH-1000XM5 you bought on March 25 is still in the reversion period. My request is for you to start a transfer, the warehouse shows the same amount in stock, and it's expected to be sent out in 2-3 days. Do you want me to run it?"

This gap came out in a moment, and the latter response was a real solution, not a continuing question of the user.

Of course, many of the Agent's failures do relate to context, but context is not the only reason. Tools design, task dismantling, state management, certification mechanisms are usually seen together.

But one thing is certain:**When the context is inadequate, the model can only be guessed; the context is right and the medium-level model can carry the task forward.**

**Context Engineering, what the hell are you doing?**

What Context Engineering does is feed the most useful information to the model in the limited Token window and block the noise outside. It's easy to mix it with Prompt Engineering.

Prompt Engineering is more indicative of how to write it, and Context Engineering is much broader, including rules, memory, tool description, session status, external observations, Token budget.

![Context Engineering and Prompt Engineering](https://oss.javaguide.cn/github/javaguide/ai/context-engineering/context-engineering-vs-context-engineering-dimension-comparison.png)

**Context Window and Context Engineering Source**

The Context Window is a generic concept for serial models that can handle input ranges, and is not unique to a company or a paper. Transformer and GPT series make it an important specification for a large model:["Attention Is All You Need"](https://arxiv.org/abs/1706.03762)(2017) and ["Language Models are Few-Shot Learners"](https://arxiv.org/abs/2005.14165)2020 is the basic paper on representation.

Context Engineering is an evolving engineering concept for industry, with no single recognized first paper. In 2025, the term was systematized extensively in the Agent project, representing:

- LangChain:["The rise of “context engineering”"](https://www.LangChain.com/blog/the-rise-of-context-engineering)June 2025;
- LangChain:["Context Engineering for Agents"](https://www.LangChain.com/blog/context-engineering-for-agents)July 2025;
- Anthropic:["Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)September 2025.



## Harness Engineering

You can start with a rough but good note: Agent = Model + Harness. You're not a model, so what you do is probably Harness.

This is a somewhat categorical statement, but it captures the focus. Harness is referring to the whole system that goes beyond the model: system hints, tool calls, file systems, sandbox environment, organization logic, hooks intermediate, feedback loops, restraint mechanisms. The model provides only reasoning and generation capabilities, and Harness connects the state, tools, feedback, implementation environment and security boundaries so that Agent can actually start working.

The video Trivedi of LangChain wrote "The Anatomy of an Agent Harness" with a thought worth remembering: first to figure out what the model is responsible for, then to see what the rest of the system has to add. With this line, many Agent questions are no longer "Models Can't Work," but "Is the system ready for what the model needs?"

You can think of the model as CPU, you can think of Harness as an operating system. The CPU is strong, and OS is not good if it crashes. You buy the latest M5 chip, but the system's stuck, driving it around, and the actual experience may be less stable than the old chip.

![Agent = Model + Harness](https://oss.javaguide.cn/github/javaguide/ai/harness/harness-agent-equals-model-harness-arch.png)

Prompt Engineering, Contex Engineering, Harness Engineering are not suitable for comparison at the same level. They are more like a layer, with a wider range of issues.

![The relationship between Harness and Prompt/Context Engineering](https://oss.javaguide.cn/github/javaguide/ai/harness/harness-engineering-layers-arch.png)

**The source of Harness Engineering**

Harness is a term that exists in software engineering, and it is also a term that has evolved in agent product practice.**There is currently no recognized first academic paper or sole author**"Agent =Model + Harness" and "The system composition outside the model" used in this section are derived directly from the Vivek Trivedi of LangChain:["The Anatomy of an Agent Harness"](https://www.LangChain.com/blog/the-anatomy-of-an-agent-harness).

It is therefore more appropriate to refer to the course as "LangChain's Summary of Representative Works for Agent Harness", rather than "LangChain first invented Harness".

# RAG

## What's RAG?

**Source of RAG**

**RAG (Retrieval-Augmented General, Retrieval Enhancement)**This term is derived from a paper published by Patrick Lewis and others in 2020:

> **"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"**
>  Retrieval enhancement generation for knowledge-intensive NLP missions

- By Patrick Lewis, Ethan Perez, Aleksandra Piktus, Douwe Kiela, etc.
- Research institutions: mainly Facebook AI Research (now Meta AI)
- Initial submission: 22 May 2020
- Published by: NeurIPS 2020
- [arXiv paper page](https://arxiv.org/abs/2005.11401)
- [Articles PDF](https://arxiv.org/pdf/2005.11401)
- [NeuIPS Official Page](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)

Before the RAG paper, the search for enhanced language models has been explored, e.g. Google ["REALM: Retrieval-Augmented Language Model Pre-Training"](https://arxiv.org/abs/2002.08909)2020. **The name Retrieva-Augmented General (RAG) and the two models RAG-Sequence, RAG-Token, 2020 paper from Lewis et al.**.

**RAG (Retrieval-Augmented General, Retrieval Enhancement)** The system first retrieves footage from the knowledge base that is relevant to the current problem, which can be a database, a collection of documents, or an enterprise's internal system. It then feeds the footage together with the original questions to LLM, so that the model is based on the search for content answers, rather than on the knowledge that is learned during training.

![RAG graph](https://oss.javaguide.cn/github/javaguide/ai/rag/rag-simplified-architecture-diagram.jpeg)

The LLM training data is bigger, and there are no problems. RAG can make up for them.

**The first is the timeliness of knowledge.**

The knowledge of the pre-training model will stop at the training data cut-off point. New events, new policies, new product files that occur after the training, are not known by default, unless they are supplemented by networking, tool calls, or external knowledge. The RAG approach is to dynamically retrieve external sources of knowledge, sending the latest relevant content directly to LLM, so that it does not rely solely on old knowledge in parameters.

**The second is private data access.**

In-house product files, knowledge banks, and client data cannot be accessed by the public LLM. The RAG only extracts and questions-related clips to LLM when asked by the user, without exposing all data, and models can be based on the enterprise's own knowledge.

**The third is the problem of hallucinations.**

The LLM fiction has been encountered. RAG does reduce the probability of hallucinations by providing clear reference texts that allow models to be as evidence-based as possible. But do not expect it to be completely hallucinating. Retrieving errors, context noises, referencing misalignments, and models that do not follow instructions can lead to wrong answers. Production-level RAGs are usually accompanied by reference checks, answer evaluations, denial mechanisms and manual feedback closed loops.

## Vector Search and Vector Database

The most fundamental step in the RAG search process is to turn user problems and documents into vectors, and to find the most relevant document clips with similarity.

It can be understood as follows:

1. When the document enters the knowledge base, it is cut to the chunk.
2. Each chunk converts through the Embeding model into a vector.
3. Vectors and originals, metadata are written together in vector databases.
4. When asked by the user, the question is also turned into a query vector.
5. Vector database retrieves the most similar Top-K document vector.
6. The system places these document clips in Prompt and gives them to LLM to generate answers.

![What's Embeding and Vector Retrieval?](https://oss.javaguide.cn/github/javaguide/ai/rag/rag-embedding-vector-retrieval.png)

Embedding is responsible for transforming the text into a comparable vector whereby vector search searches for semantic proximity. Vector search is only one of the achievements of RAG; RAG can also use BM25, SQL, knowledge mapping, search for API or other business queries to obtain external evidence.

In small Demo, thousands of document vectors can be searched directly in memory. But in real RAG systems, the number of files will soon reach million, tens of millions, or even larger.

The vector database addresses not so simple an array, but a few engineering issues:

**Source and representation of vector search and vector database**

The Vector Database is the product form of multiple vector expressions, similarity calculations and near-recent engineering integration of NRI techniques, and does not have a recognized "Presentation paper for vector databases". The technology main lines are as follows:

| Technology | Origin or representational information | Contribution |
| --- | --- | --- |
| Twilight semantic search DPR | Karpukhin and others.["Dense Passage Retrieval for Open-Domain Question Answering"](https://arxiv.org/abs/2004.04906),EMNLP 2020 | The use of double encoders to generate problems and document vectors is an important basis for modern RAG dense search |
| BM25 | Robertson, et al., Okapi at TREC-3, 1994; see overview ["The Probabilistic Relevance Framework: BM25 and Beyond"](https://dl.acm.org/doi/10.1561/1500000019),2009 | Classic rare keyword search method |
| HNSW | Malkov, Yashunin,["Efficient and Robust Approximate Nearest Neighbor Search Using HNSW"](https://arxiv.org/abs/1603.09320),2016/2018 | Near-nearest search of multi-layer structure, widely used for vector database indexing |
| FAISS | Johnson, Douze, Jégou,["Billion-scale Similarity Search with GPUs"](https://arxiv.org/abs/1702.08734),2017 | Drive a billion-degree vector similarity search and GPU acceleration |
| Retrieving in RAG - Generating Combined | Lewis, wait.["Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"](https://arxiv.org/abs/2005.11401),2020 | Combining dense vector searchers with generating model end-to-end |

![RAG scenes why do they need vector databases?](https://oss.javaguide.cn/github/javaguide/ai/rag/rag-why-need-vector-store.png)

# Agent

## What's Agent?

If you look at LangChain's Agen source code, you'll find that its core is not mysterious, and it's often a cycle of time.

AI Agent is understood as a software system that understands the environment, makes decisions, executes actions. LLM is responsible for understanding and decision-making, tools are responsible for implementation, and memory is responsible for preserving context and historical experience.

And the difference between it and the normal chat robot is that Agent is not just responding to the news, but it keeps observing, judging, executing in a dynamic environment until the end of the mission.

This formula can generally be summarized as follows:**Agent = LLM + Planning + Memory + Tools** .

![AI Agent Core Architecture](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-core-arch.png)

**Source for AI Agent and LLM Agent**

Agent is a classic research orientation in artificial intelligence, much earlier than a large-language model. Modern LLM Agent was created by a combination of work in 2022-2023, and there is no single "LLM Agent" first paper.

| Phase | Origin or representational information | Contribution |
| --- | --- | --- |
| Classic agent theory. | Wooldridge, Jennings,["Intelligent Agents: Theory and Practice"](https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/ker95.pdf),1995 | Systematic discussion of Agent ' s autonomy, responsiveness, initiative and social capabilities |
| LLM Connection External Module | Karpas et al.["MRKL Systems"](https://arxiv.org/abs/2205.00445),2022 | Combining LLM with external knowledge, computing and discrete reasoning modules |
| The reasoning-- the closed circle of action. | Yao, wait.["ReAct"](https://arxiv.org/abs/2210.03629),2022/ICLR 2023 | Create a core paradigm for rotating Reasoning, Acting and Observation |
| Memory - Reflection - Planning | Park, wait.["Generative Agents"](https://arxiv.org/abs/2304.03442),2023 | Build a generating smart structure that includes memory retrieval, reflection and planning |
| Summary of the engineering architecture | Lilian Weng,["LLM Powered Autonomous Agents"](https://lilianweng.github.io/posts/2023-06-23-agent/),2023 | Outline the LLMAgent system as LLM, Planning, Memoory and Tool Use |
| Systematization of the field | Wang wait.["A Survey on Large Language Model based Autonomous Agents"](https://arxiv.org/abs/2308.11432),2023 | System combo for construction, application and evaluation of LLM autonomous intelligence |

**Reasoning / Planning**LLM analyses the current mission state, dismantles the target, and decides what to do next. Chain-of-Thought (CoT) suggests that technology can allow models to reason over time and reduce the probability that they will be able to give answers directly to their heads.

Short-term memory is two layers. Short-term memory is usually context history and is used to maintain continuity in dialogue; long-term memory is usually an external knowledge base, such as vector databases or knowledge mapping. Short-term memory solves what "just said" and long-term memory solves what "accumulated in the past".

**Tools**Let LLM actually operate the outside world, for example, by checking data, modulating API, reading files, performing codes. Without tools, Agent can stop in a lot of cases by "Proposing what you do."

This feedback loop is Observation, which is the key to Agent Loop turning around.



## Agent Loop

Agent Loop is where Agent really ran up.

It does about three things in each round: let LLM reason, call the tools, write the results back to the context. It's going around until the mission is completed or the condition for cessation is triggered.

![Agent Loop workflow](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-loop-flow.png)

The process is probably this:

1. Load System Prompt at initialisation, list of available tools, user initial request
2. Cycle iterative - Read context, LLM reasoning determines the next step (call tool or direct response), triggers and executes the tool, and captures return results added to context
3. LLM judge that the task is done, exit the loop when no more tools are called
4. Safe Pocket - prevent the dead cycle, with maximum inverted rotation caps (general 10 to 20 rounds) or token consumption threshold

The difficulty of the project is not in the cycle itself, but in the context.

The longer the mission goes, the longer the context gets. Once key information is diluted, the model is easily lost. This is also the problem that Context Engineering is trying to solve.

LangChain, LlamaIndex, Spring AI, all these frameworks have sealed Agent Loop, but the bottom line is similar.

**Origin of Agent Loop**

The sense-decision-action cycle is derived from the classic Agent theory, while the closed circle of the modern LLM Age "Mode-generated action-environment-return observation-models continue to make decisions" is the most representative and direct source of information. ["ReAct: Synergizing Reasoning and Acting in Language Models"](https://arxiv.org/abs/2210.03629)The papers alternated the logic trajectory with the environment-oriented actions and used Observation to update subsequent decisions.

Thus, Agent Loop was not invented by frameworks such as LangChain, which mainly re-engineered the cycle to complement the cessation conditions, tool execution, unusual handling and state management.

## ReAct

REACT is Reassoning + Acting, presented by Shunyu Yao et al., 2022, paper by["ReAct: Synergizing Reasoning and Acting in Language Models"](https://react-lm.github.io/).

**React official source**

- Papers:["ReAct: Synergizing Reasoning and Acting in Language Models"](https://arxiv.org/abs/2210.03629);
- Initial submission: October 2022;
- Officially published: ICLR 2023;
- Author project page:[ReAct Project](https://react-lm.github.io/);
- Google Research explains:[ReAct: Synergizing Reasoning and Acting in Language Models](https://research.google/blog/react-synergizing-reasoning-and-acting-in-language-models/).

Many of the Agent modules in frameworks such as LangChain, LlamaIndex and AgentScope can see the shadow of this paradigm.

It is intuitive: the model starts with one step in reasoning, gets feedback from the external environment, then goes with the next step, and alternately.

LLM itself is prone to a lack of real-time information and to hallucinations. React makes it a "step-by-step" step, and continues to judge each step according to the return of the tool.

![ReAct-LLM](https://oss.javaguide.cn/github/javaguide/ai/agent/ReAct-LLM.png)

React usually needs these components to be matched when you land:

1. Historical context: preserving reasoning steps, execution actions, feedback observations
2. Real-time environment input, such as system alarms, user feedback, etc. external variables
3. LLM Logic Module: Responsible for logical analysis and next planning
4. Toolkit and skills pool, including atomic tools and Skills
5. Feedback observation mechanism, capture tool response and add context

![Rect Mode Process](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-react-flow.png)

The advantage of Rect is that it reduces illusions, that complex missions are more successful and that it is easier to explain why each step is done.

The costs are also clear: multiple iteratives increase response delays, and the effects depend heavily on the quality of tools and Skills.

## Memory

![image-20260901120506917](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120506917.png)

The memory system usually has two layers: short-term memory and long-term memory. Short-term memory is a session level that serves current tasks; long-term memory is a cross-session, which settles user preferences, historical decisions, and past experience. Both should be physically and logically separated, not conflated.

![AI Agent Memory System Architecture](https://oss.javaguide.cn/github/javaguide/ai/agent/agent-memory-arch.png)

In terms of functional purposes, Agent memory can be divided into three categories.

| Function Type | Core issues           | Storage content                     | Typical scene.               |
| -------- | ------------------ | ---------------------------- | ---------------------- |
| Factual memory | What do intelligence know?     | User preferences, state of the environment, visible facts | Remember the technology preferences of the user.   |
| Experience memory | How do you improve your intelligence?     | Past trajectory, successes and failures, strategic knowledge | Learn from failed code reviews |
| Work memory. | What's the intelligence thinking? | Context of the current reasoning, progress of the mandate     | Middle state in multistep reasoning   |

Long-term memory and RAG technology are similar, and they are searchable in vectors and semantics. They serve different audiences.

RAG is mounted on searchable sources of knowledge, such as company regulations, product files, real-time database queries. It can serve to share knowledge, filter or personalize access according to user, tenant, role and session execution privileges. The main difference between RAG and long-term memory is in the data source and life cycle: the former retrieves external knowledge, while the latter preserves information that is created in interaction and that requires cross-conference re-use.

The long-term memory management is the individualized experience of the dynamic sedimentation of Agent in interaction with specific users, such as user preferences, habits, historical decisions, exclusive backgrounds. It is highly personalized, and varies from person to person.

![image-20260901120519315](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120519315.png)

**Agent Memoory's origin and representational work**

Short-term memory, work memory, and long-term memory are first and foremost established concepts in cognitive psychology and the classical computer system; LLM Agent Memoory has no single origin paper. The following work has a greater impact on modern Agent memory structures:

| Work | Origin | Contribution |
| --- | --- | --- |
| Generative Agents | Park, wait.["Generative Agents: Interactive Simulacra of Human Behavior"](https://arxiv.org/abs/2304.03442),2023 | Make the case for memory stream and support reflection and planning by retrieving memories of relevance, proximateness and importance |
| CoALA | I don't know.["Cognitive Architectures for Language Agents"](https://arxiv.org/abs/2309.02427),2023 | Harmonized analysis of language intelligence from the perspective of work memory, scenario memory, semantic memory and program memory |
| MemGPT | Packer, wait.["MemGPT: Towards LLMs as Operating Systems"](https://arxiv.org/abs/2310.08560),2023 | Switching out of a limited context window with layered storage and context |

The trio of "Factual memory, experience memory, work memory" in this paper is subject-oriented.**Functional summary**If you need a paper framework, you should refer to the COALA classification of memory as a priority.

## MCP

MCP, full name of Modere Context Protocol, is commonly known as the Model Context Protocol in Chinese.

To take the full MCP apart, it's clear:

- Model: Large model-oriented applications;
- Context: Bring external context, tools and data sources to the model;
- Protocol: The interactive approach is defined by a set of standard protocols.

But it's not as simple to understand MCP as adding a plugin to the model. Many of your students thought that when you were watching the MCP in the stars.

More precisely, MCP is... **Communication agreement between MCP Clent and MCP Server**. Host is responsible for carrying user interaction and model calls, Client is responsible for talking to Server, Server is responsible for exposing specific capabilities.

![MCP Figure](https://oss.javaguide.cn/github/javaguide/ai/skills/mcp-simple-diagram.png)

For the first time, many readers and friends learned about MCP, they mixed it with Function Calling, Agen, and Skills.

They do appear together often, but not on the same floor.

Function Calling solves:**The model shows how it wants to adjust the tools.**

MCP addresses:**Where this tool comes from, how does the host find out, how does it really connect to back-end services?**

Agent, next up, is concerned:**How the mission is done step by step.**

![FC/MCP/Agent Three Layer Relationship Chart](https://oss.javaguide.cn/github/javaguide/ai/skills/mcp-fc-agent-layer.png)

**Source of MCP**

MCP by Anthropic **25 November 2024**Officially proposed and open source:

- Officially:["Introducing the Model Context Protocol"](https://www.anthropic.com/news/model-context-protocol);
- Official norms:[Model Context Protocol Specification](https://modelcontextprotocol.io/specification/latest);
- Official documents:[Model Context Protocol Documentation](https://modelcontextprotocol.io/docs/getting-started/intro).

It can therefore be accurately described as:**MCP is an open set of agreements proposed by Anthropic to connect AI applications to external data sources, tools and workflows.**

## Skills

Agent Skills is a lightweight open format for expanding the capabilities of AI intelligents through expertise and workflows.

Structurally, a Skyll is essentially a component. **`SKILL.md`** The folder of the file. The file must contain at least one **`name`** and **`description`** The metadata, and an operational description that guides how an agent accomplishes a specific task.

Skill may also contain scripts, references, templates and other relevant resources.

```text
my-skill/
├── SKILL.md          # Required: metadata and instructions for operations
├── scripts/          # Optional: Executable Code
├── references/       # Optional: Reference Documents
├── assets/           # Optional: Templates and Resources
└── ...               # Other documents or directories
```

Why do you need Agent Skills?

The capabilities of the intelligent are growing, but in carrying out their actual tasks, they often lack the expertise, operating processes and context required to do their work reliably.

Skills covers operational knowledge, as well as the specific context of the enterprise, team and user, into portable, versionable folders, and is loaded with intelligence as needed. It brings the following capabilities to the intelligence:

- **Field expertise**Expertise on legal review processes, data analysis pipelines, presentation layout specifications, etc., are used as a reusable operational description and accompanying resource.
- **Duplicable workflows**: Translating complex multi-step tasks into consistent, standardized and auditable implementation processes.
- **Cross-product reuse**: A Skill can be used in any agent product that is compatible with Agent Skills once.

How does Agent Skills work?

Smart through.**Progressive Disclosure**The mechanism loads Skills and the process is divided into three phases:

1. **Discovery**
   When an agent starts, only the name and description of each Skill is loaded. This information is sufficient to help the smart person judge in what circumstances a Skill may apply.
2. **Activation**
   Smart read complete when the user task matches a description of a Skill **`SKILL.md`** The document and the instructions for its operation are loaded into the context.
3. **Execute**
   agents perform their tasks as described in the Skill and run the accompanying codes or load the documents and information they cite, as required.

Only when the task actually requires a Skill will the complete statement of operations be loaded. As a result, the intelligence can be configured to a large amount of Skills at the same time, and only in less context. It is placed in a real link, roughly:

![image-20260901120534221](C:\Users\KeychronK3\AppData\Roaming\Typora\typora-user-images\image-20260901120534221.png)

1. Tasks proposed by the user (Prompt)
2. Host places a short description available for Skills in context (Skill metadata)
3. The model judge that the current mission hit a Skill.
4. And the host will be intact. `SKILL.md` Load in (delayed loading)
5. Models to adjust tools, read materials, write results according to the process in Skill (execution)

**Agent Skills' source**

Agent Skills was first launched by Anthropic in Claude's product system and was later opened to cross-platform standards:

| Time | Origin | Events |
| --- | --- | --- |
| 16 October 2025 | Anthropic,["Introducing Agent Skills"](https://www.anthropic.com/news/skills) | Officially release Agent Skills; Skill extended in folders containing instructions, scripts and resources Claude |
| 18 December 2025 | [Agent Skills Open Standards](https://agentskills.io/home) | Anthropic posts Agent Skills as an open standard across platforms |
| Follow-up | [OpenAI Skills API](https://developers.openai.com/api/docs/guides/tools-skills) | Platforms such as OpenAI use a Skyll mechanism compatible with open Agent Skills standards |

Skill's format is as follows: [Agent Skills Specification](https://agentskills.io/specification)There you go. `SKILL.md`, `name`, `description` Both in official regulation and in the publication of Anthropic articles, the progressive disclosure mechanism can be found.
