<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/00_%E8%AE%B0%E5%BF%86%E4%B8%8E%E6%A3%80%E7%B4%A2.md -->

# Memory and retrieval

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/00_%E8%AE%B0%E5%BF%86%E4%B8%8E%E6%A3%80%E7%B4%A2.md)

Memory stores information for later. Retrieval chooses what to bring back for the current question. A stored preference helps only if the agent retrieves it at the right time.

**Discuss**  Should a preference for train travel affect a question about Python?

---

In the previous section, we built the basic architecture of the HelloAgents Framework, which has achieved a variety of agent paradigms and tool systems. However, our framework lacks a key capability:<strong>Memory</strong>If an agent cannot remember previous interactions or learn from historical experience, its performance will be greatly limited in successive dialogues or complex missions.

This chapter will add two core competencies for HelloAgents, based on the framework established in Chapter VII:<strong>Memoory System</strong>and<strong>Retrieving Enhanced Generation (Retrieving-Augmented General, RAG)</strong>. We'll adopt"Framework Extension + Knowledge Popular"In a way that deepens the theoretical basis of the Memoory and RAG in the construction process, it will eventually lead to an agent system with full memory and knowledge retrieval capabilities.


## 8.1. From cognitive science to agent memory

### 8.1.1 Inspired by human memory systems

Before building the smart memory system, let us understand how humans handle and store information from the point of view of cognitive science. Human memory is a multi-level cognitive system that not only stores information, but also categorizes and collates it according to its importance, time and context. Cognitive psychology provides a classic theoretical framework for understanding the structure and processes of memory.<sup>[1]</sup>As shown in figure 8.1.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-1.png" alt="Structure of the human memory system" width="85%"/>
  <p>Figure 8.1 Level structure of the human memory system</p>
</div>

According to the study of cognitive psychology, human memory can be divided into the following levels:

1. <strong>Sensory Memoory</strong>: very short duration (0.5-3 seconds) and very large capacity to temporarily preserve all information received by senses
2. <strong>Working Memory</strong>Short duration (15-30 seconds), limited capacity (7 ±2 projects) responsible for information processing for current tasks
3. <strong>Long-term memory (Long-term Memoory)</strong>: Long duration (and life expectancy) with almost unlimited capacity, further divided into:
   - <strong>Procedural memory</strong>: skills and habits (e.g. cycling)
   - <strong>Presentational memory</strong>_: Knowledge that can be expressed in language, divided into:
     - <strong>Semantic Memory</strong>: general knowledge and concepts (e.g."Paris is the capital of France.")
     - <strong>Scenario memory</strong>: personal experience and events (e.g."Yesterday's meeting.")

### 8.1.2 Why agents need memory and RAG

Drawing on the design of human memory systems, we can understand why agents need similar memory capabilities. An important feature of human intelligence is the ability to remember past experiences, learn from them, and apply them to new situations. Similarly, a truly intelligent intelligence needs memory capabilities.<strong>The Forgotten Status of Dialogue</strong>and<strong>Limits of built-in knowledge</strong>.

(1) Limitation I: The absence of a state of affairs leads to a forgotten dialogue

The current large-language model, though powerful, is designed to be<strong>No Status</strong>This means that each user request (or API call) is an independent, unrelated calculation. The model does not automatically "remember" the content of the last conversation. This raises several questions:

1. <strong>Context Missing</strong>: In long conversations, important early information may be lost due to context window limitations
2. <strong>Personalization Missing</strong>: Agent cannot remember user preferences, habits or specific needs
3. <strong>Limited learning capacity</strong>: unable to learn from past successes or failures
4. <strong>Coherence issues</strong>: Possible inconsistencies in responses during multiple rounds of dialogue

Let us understand this through a specific example:

```python
# Chapter VII. Agent Usage
from hello_agents import SimpleAgent, HelloAgentsLLM

agent = SimpleAgent(name="Learning Assistant", llm=HelloAgentsLLM())

# First Dialogue
response1 = agent.run("My name is Zhang San. I'm studying Python. I've mastered basic grammar.")
print(response1)  # "Good! Python's basic grammar is the essential foundation for programming..."

# Second dialogue (new session, e.g. recreate Agent after restarting)
agent = SimpleAgent(name="Learning Assistant", llm=HelloAgentsLLM())
response2 = agent.run("Do you remember how I was studying?")
print(response2)  # "I'm sorry, I don't know about your study..."
```

It needs to be noted, in Chapter VII, `SimpleAgent` It'll be the same example. `_history` The current dialogue is kept in the middle, so that the same process, the continuous dialogue in the same example, can carry the most recent context. But this history is only a provisional list of messages, which does not last long across sessions, nor does it allow for long-term retrieval, neglect and integration.

To solve this problem, our framework needs to introduce memory systems.

(2) Limitation II: Limitations of knowledge built into models

Apart from forgetting the history of dialogue, another central limitation of LLM is that its knowledge is that it's not the only one that's the only one that's got a history of dialogue.<strong>Static, limited.</strong>This knowledge is entirely derived from its training data and therefore raises a number of questions:

1. <strong>Timeliness of knowledge</strong>: Large model training data have deadlines and cannot be updated
2. <strong>Knowledge in the professional field</strong>: the depth of knowledge of generic models in a given area may be insufficient
3. <strong>Factual accuracy</strong>: Reduce the problem of illusions in models by searching for validation
4. <strong>Explanatory</strong>_: provide a source of information to enhance the credibility of responses

In order to overcome this limitation, RAG technology emerges. Its core idea is to retrieve the most relevant information from an external knowledge base (e.g., files, databases, API) before the model generates responses, and to make it available to the model as its context.

### 8.1.3 Memory and RAG architecture design

Based on the foundation and cognitive science of the framework established under Chapter VII, we have designed a hierarchical architecture of memory and RAG, as shown in figure 8.2. This structure draws not only on the hierarchical structure of the human memory system, but also takes full account of the expansiveness of the project. In achieving this, we have designed memory and RAG as two separate tools:`memory_tool`(b) To store and maintain interactive information during the dialogue,`rag_tool`It is responsible for retrieving the relevant information from the knowledge base provided by the users as context and for automatically storing important retrieval results into the memory system.
<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-2.png" alt="HelloAgentsMemory andRAGSystem Architecture" width="95%"/>
  <p>Figure 8.2 HalloAgents Memory and RAG system architecture</p>
</div>

The memory system is designed with four layers of architecture:

```
HelloAgentsMemory system
├── Infrastructure level (Infrastructure Layer)
│   ├── MemoryManager - Memory Manager (Universal Movement Control and Coordination)
│   ├── MemoryItem - Memory data structure (standardized memory item)
│   ├── MemoryConfig - Configure Management (system parameters settings)
│   └── BaseMemory - Memory base category (common interface definition)
├── Memory Type Layer (Memory Types Layer)
│   ├── WorkingMemory - The work memory (temporary information),TTLManagement)
│   ├── EpisodicMemory - Scenario memory (specific events, time series)
│   ├── SemanticMemory - Semantic memory (abstract knowledge, mapping relationships)
│   └── PerceptualMemory - Perceptive memory (multi-modular data)
├── Backend (Storage Backend Layer)
│   ├── QdrantVectorStore - Vector storage (high performance semantic search)
│   ├── Neo4jGraphStore - Image storage (knowledge mapping management)
│   └── SQLiteDocumentStore - Document storage (structured and sustained)
└── Embedded Service Level (Embedding Service Layer)
    ├── DashScopeEmbedding - It's a good idea to embed it.API)
    ├── LocalTransformerEmbedding - Locally embedded (offline deployment)
    └── TFIDFEmbedding - TFIDFEmbedded (lightweight poaching)
```

RAG focuses on the acquisition and use of external knowledge:

```
HelloAgents RAGSystem
├── Document Process Layer (Document Processing Layer)
│   ├── DocumentProcessor - Document Processor (Multiform Resolution)
│   ├── Document - Document object (metadata management)
│   └── Pipeline - RAGPipes (end-to-end processing)
├── Embedded Expression Layer (Embedding Layer)
│   └── Unified embedded interface - Reuse memory system embedded service
├── Vector Storage (Vector Storage Layer)
│   └── QdrantVectorStore - Vector database (name space quarantine)
└── Smart question and answer level (Intelligent Q&A Layer)
    ├── Multi-Tactical Search - Vector Retrieval + MQE + HyDE
    ├── Context Build - Smart Snippets Merge and Interrupt
    └── LLMEnhance Generation - Accurate question and answer based on context
```

### 8.1.4 Learning objectives and rapid experience in this chapter

Let us first look at the core learning elements of Chapter 8:

```
hello-agents/
├── hello_agents/
│   ├── memory/                   # Memory system module
│   │   ├── base.py               # Basic data structure (MemoryItem, MemoryConfig, BaseMemory)
│   │   ├── manager.py            # Memory Manager (UCC)
│   │   ├── embedding.py          # Harmonization of embedded services (DashScope/Local/TFIDF)
│   │   ├── types/                # Memory Type Achieved
│   │   │   ├── working.py        # Work memory (TTL management, pure memory)
│   │   │   ├── episodic.py       # Scenario memory (incident sequence, SQLite+Qdrant)
│   │   │   ├── semantic.py       # Semantic memory (knowledge mapping, Qdrant+Neo4j)
│   │   │   └── perceptual.py     # Perceptive memory (multi-modular, SQLite+Qdrant)
│   │   ├── storage/              # Storage backend achieved
│   │   │   ├── qdrant_store.py   # Qdrant vector storage (high performance vector retrieval)
│   │   │   ├── neo4j_store.py    # Neo4j image storage (knowledge mapping management)
│   │   │   └── document_store.py # SQLite Document Storage (Structified Endurance)
│   │   └── rag/                  # RAG System
│   │       ├── pipeline.py       # RAG Conduit (end-to-end processing)
│   │       └── document.py       # Document Processor (Multiform Resolution)
│   └── tools/builtin/            # Expand Internal Tools
│       ├── memory_tool.py        # Memory Tool (Agent Memory)
│       └── rag_tool.py           # RAG Tool (Intelligence Questions and Answers)
└──
```

<strong>Quick Start: Installation of the HelloAgents Framework</strong>

In order to enable readers to experience the full functionality of this chapter quickly, we provide a Python package that can be installed directly.

```bash
# If version 0.2.0 is not available, see issue #320 or switch version 0.2.9 for testing
pip install "hello-agents[all]==0.2.0"
python -m spacy download zh_core_web_sm
python -m spacy download en_core_web_sm
```

Besides, it needs to be`.env`Configure the map database, vector database, LLM, and the Embedding API. Use Qdrant in the intermediate vector database, Neo4J in the chart database, and Embedding in the first-choice platform, without which the API can be replaced by a local deployment model programme.

```bash
# ================================
# Qdrant vector database configuration - Get API keys:https://cloud.qdrant.io/
# ================================
# Use Qdrant Cloud Service (recommended)
QDRANT_URL=https://your-cluster.qdrant.tech:6333
QDRANT_API_KEY=your_qdrant_api_key_here

# Use local Qdrant (Docker required)
# QDRANT_URL=http://localhost:6333
# QDRANT_API_KEY=

# Qdrant Pool Configuration
QDRANT_COLLECTION=hello_agents_vectors
QDRANT_VECTOR_SIZE=384
QDRANT_DISTANCE=cosine
QDRANT_TIMEOUT=30

# ================================
# Neo4j Map Database Configuration - Get API Key:https://neo4j.com/cloud/aura/
# ================================
# Use the Neo4j Aura cloud service (recommended)
NEO4J_URI=neo4j+s://your-instance.databases.neo4j.io
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_neo4j_password_here

# Or use local Neo4j (need Docker)
# NEO4J_URI=bolt://localhost:7687
# NEO4J_USERNAME=neo4j
# NEO4J_PASSWORD=hello-agents-password

# Neo4j Connection Configuration
NEO4J_DATABASE=neo4j
NEO4J_MAX_CONNECTION_LIFETIME=3600
NEO4J_MAX_CONNECTION_POOL_SIZE=50
NEO4J_CONNECTION_TIMEOUT=60

# ==========================
# Example of Embedding configuration - from the Aliyun console:https://dashscope.aliyun.com/
# ==========================
# - if empty, text-embeding-v3; local default
EMBED_MODEL_TYPE=dashscope
EMBED_MODEL_NAME=
EMBED_API_KEY=
EMBED_BASE_URL=
```

The study of this chapter can be carried out in two ways:

1. <strong>Experiential learning</strong>: Direct use`pip`Install frames, run example codes, quickly experience functions
2. <strong>In-depth learning</strong>: Follow the contents of this chapter and achieve each component from zero, with a deeper understanding of the design thinking and details of the framework

We recommend it."First experience, then reality."The learning path. In this chapter, we provide a complete test file, so you can rewrite the core function and run the test to test whether you're doing it correctly.

Following the design principles set out in Chapter VII, we make memory and RAG capability a standard tool, rather than creating a new Agent category. Before we start, let's experience the use of Hello-AGents to build agents with memory and RAG capabilities!

```python
# Configure the large model API in the same folder.env
from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools import MemoryTool, RAGTool

# Create LLM instance
llm = HelloAgentsLLM()

# Create Agent
agent = SimpleAgent(
    name="Smart Assistant",
    llm=llm,
    system_prompt="You're an AI assistant with memory and knowledge retrieval skills."
)

# Create Tool Registration Form
tool_registry = ToolRegistry()

# Add Memory Tool
memory_tool = MemoryTool(user_id="user123")
tool_registry.register_tool(memory_tool)

# Add RAG Tool
rag_tool = RAGTool(knowledge_base_path="./knowledge_base")
tool_registry.register_tool(rag_tool)

# Configure Tools for Agent
agent.tool_registry = tool_registry

# Commence dialogue.
response = agent.run("Hello. Remember my name is Chang San. I'm a Python developer.")
print(response)
```

If all are configured, the following can be seen.

```bash
[OK] SQLite Database table and index creation completed
[OK] SQLite Initialization of document storage completed: ./memory_data\memory.db
INFO:hello_agents.memory.storage.qdrant_store:✅ Successfully connected toQdrantCloud services: https://0c517275-2ad0-4442-8309-11c36dc7e811.us-east-1-1.aws.cloud.qdrant.io:6333
INFO:hello_agents.memory.storage.qdrant_store:✅ Use existingQdrantGather!: hello_agents_vectors
INFO:hello_agents.memory.types.semantic:✅ Embedded model ready, dimensions: 1024
INFO:hello_agents.memory.types.semantic:✅ QdrantInitialization of vector database completed
INFO:hello_agents.memory.storage.neo4j_store:✅ Successfully connected toNeo4jCloud services: neo4j+s://851b3a28.databases.neo4j.io      NFO:hello_agents.memory.types.semantic:✅ Neo4jInitialization of the chart database completed
INFO:hello_agents.memory.storage.neo4j_store:✅ Neo4jIndex created complete
INFO:hello_agents.memory.types.semantic:✅ Neo4jInitialization of the chart database completed
INFO:hello_agents.memory.types.semantic:🏥 Database health status: Qdrant=✅, Neo4j=✅
INFO:hello_agents.memory.types.semantic:✅ Load ChinesespaCyModel: zh_core_web_sm
INFO:hello_agents.memory.types.semantic:✅ Load EnglishspaCyModel: en_core_web_sm
INFO:hello_agents.memory.types.semantic:📚 Available Language Models: Chinese, English
INFO:hello_agents.memory.types.semantic:Enhance initialization of semantic memory (use)Qdrant+Neo4j(Professional database)
INFO:hello_agents.memory.manager:MemoryManagerInitialization complete. Enable memory type: ['working', 'episodic', 'semantic']
✅ Tools 'memory' Registered.
INFO:hello_agents.memory.storage.qdrant_store:✅ Successfully connected toQdrantCloud services: https://0c517275-2ad0-4442-8309-11c36dc7eNFO:hello_agents.memory.storage.qdrant_store:✅ Use existingQdrantGather!: rag_knowledge_base
811.us-east-1-1.aws.cloud.qdrant.io:6333
INFO:hello_agents.memory.storage.qdrant_store:✅ Use existingQdrantGather!: rag_knowledge_base
✅ RAGTool initialization successful: namespace=default, collection=rag_knowledge_base
✅ Tools 'rag' Registered.
Hello, Zhang San. Nice to meet you. As a member.PythonDeveloper, you must be very enthusiastic about programming. If you have any technical questions or need to discuss them,PythonRelevant
I'll do my best to help you. Is there anything I can do to help you now?
```

## 8.2 Memory Systems: To give agents memory

### 8.2.1 Workflow of memory systems

We need to define the work flow of the memory system before entering the code realization phase. The process refers to memory models in cognitive science and maps each cognitive phase into specific technical components and operations. Understanding this mapping relationship helps us achieve subsequent code.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-3.png" alt="Memory formation process" width="90%"/>
  <p>Figure 8.3 Cognitive process of memory formation</p>
</div>

As shown in figure 8.3, according to the study of cognitive science, human memory is formed through the following stages:


1. <strong>Encoding</strong>: Convert sensory information to a storeable form
2. <strong>Store</strong>: Save coded information in memory system
3. <strong>Retrieval</strong>: To extract relevant information from memory, as required
4. <strong>Integration</strong>: conversion of short-term memory into long-term memory
5. <strong>Forgotten</strong>: Remove non-important or outdated information

Based on this inspiration, we have designed a complete memory system for HelloAgents. Its core idea is to replicate the way human brains handle different types of information, divide them into specialized modules and create a smart management mechanism. Figure 8.4 details the system's workflow, including the key links of memory addition, retrieval, integration and forgotten.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-4.png" alt="Memory system workflows" width="95%"/>
  <p>Figure 8.4 Full workflow of the HelloAgents Memory System</p>
</div>

Our memory system consists of four different types of memory modules, each of which is optimized for specific application scenarios and life cycles:

First of all,<strong>Working Memory</strong>It acts as a "short-term memory" of a agent, which is used to store context information for the current conversation. To ensure high-speed access and response, its capacity is deliberately limited (for example, by default 50) and its life cycle is tied to a single session, which is automatically cleaned up after it has ended.

And then...<strong>Scenario Memory (Episodic Memoory)</strong>It is responsible for the long-term storage of specific learning experiences of interactive events and agents. Unlike working memory, scenario memory contains a wealth of context information and supports retrospective retrieval by time series or theme, which is the basis for intelligent "reverse" and learning from past experience.

And in relation to the specific event,<strong>Semantic Memory</strong>It contains more abstract knowledge, concepts, and rules. For example, user preferences learned through dialogue, commands or domain knowledge points that require long-term compliance are suitable for storage here. This part of memory is highly persistent and important, and is at the heart of intelligence formation of "knowledge systems" and linkage reasoning.

And finally, to interact with the growing multimedia, we introduced it.<strong>Perceptual Memory</strong>. The module specializes in the processing of multimodular information, such as images, audio and other audio, and supports cross-modular retrieval. Its life cycle is dynamically managed according to the importance of the information and the storage space available.

### 8.2.2 Rapid experience: 30 seconds of hand memory function

Before we go further into detail, let's quickly experience the basic functions of the memory system:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools import MemoryTool

# Create an Agent with Memory
llm = HelloAgentsLLM()
agent = SimpleAgent(name="Memory assistant.", llm=llm)

# Create Memory Tool
memory_tool = MemoryTool(user_id="user123")
tool_registry = ToolRegistry()
tool_registry.register_tool(memory_tool)
agent.tool_registry = tool_registry

# Experience memory function
print("♪ Add multiple memories ♪")

# Add first memory
result1 = memory_tool.execute("add", content="User Zhang San is a Python developer, focusing on machine learning and data analysis.", memory_type="semantic", importance=0.8)
print(f"Memory 1: {result1}")

# Add a second memory
result2 = memory_tool.execute("add", content="Lee is a front-end engineer. He's good at React and Vue.js.", memory_type="semantic", importance=0.7)
print(f"Memory 2: {result2}")

# Add a third memory
result3 = memory_tool.execute("add", content="Wang is the product manager, who is responsible for user experience design and needs analysis.", memory_type="semantic", importance=0.6)
print(f"Memory 3: {result3}")

print("\n== sync, corrected by elderman ==")
# Search for memory associated with the front end
print("⁇  Search for 'front engineer':")
result = memory_tool.execute("search", query="Front Engineer", limit=3)
print(result)

print("\n== sync, corrected by elderman ==")
result = memory_tool.execute("summary")
print(result)
```

### 8.2.3 MemoryTool Details

Now let's take a top-down approach, starting with the specific operations supported by the MemooryTool, and go down to the bottom. The MemooryTool is designed as a unified interface for memory systems."Harmonization of entrances, distribution processing"The structure model:

````python
def execute(self, action: str, **kwargs) -> str:
    """Execute Memory Operations

    Supported operations:
    - add: Add memory (support)4Type: working/episodic/semantic/perceptual)
    - search: Search for memory
    - summary: Retrieving Memory Summary
    - stats: Access to statistical information
    - update: Update Memory
    - remove: Remove Memory
    - forget: Forgetful memory (multiple strategies)
    - consolidate: Integration of memory (short term)→Long term)
    - clear_all: Clear all your memories.
    """

    if action == "add":
        return self._add_memory(**kwargs)
    elif action == "search":
        return self._search_memory(**kwargs)
    elif action == "summary":
        return self._get_summary(**kwargs)
    # Other Operations
````

It's the same thing.`execute`The interface design simplified the way Agent was called, by`action`Parameters specify specific operations, use`**kwargs`Allows each operation to have different parameter requirements. Here, we will list some of the more important operations:

(1) Operation 1:add

`add`The operation is the foundation of the memory system, which simulates the process by which the human brain encodes sensory information into memory. In doing so, we not only store memory content, but also add a wealth of context to each memory, which will play an important role in subsequent retrieval and management.

````python
def _add_memory(
    self,
    content: str = "",
    memory_type: str = "working",
    importance: float = 0.5,
    file_path: str = None,
    modality: str = None,
    **metadata
) -> str:
    """Add memory"""
    try:
        # Ensure session ID exists
        if self.current_session_id is None:
            self.current_session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # Sensory Memory File Support
        if memory_type == "perceptual" and file_path:
            inferred = modality or self._infer_modality(file_path)
            metadata.setdefault("modality", inferred)
            metadata.setdefault("raw_data", file_path)

        # Add Session Information to Metadata
        metadata.update({
            "session_id": self.current_session_id,
            "timestamp": datetime.now().isoformat()
        })

        memory_id = self.memory_manager.add_memory(
            content=content,
            memory_type=memory_type,
            importance=importance,
            metadata=metadata,
            auto_classify=False
        )

        return f"⁇  Memory added (ID: {memory_id[:8]}...)"

    except Exception as e:
        return f"Add memory failed: {str(e)}"
````

Three key tasks have been achieved: automatic management of session ID (ensure that each memory has a clear session attribution), intelligent processing of multi-mode data (auto extrapolation of file type and preservation of relevant metadata), and automatic supplementation of context information (adding time stamp and session information to each memory).`importance`Parameters (default 0.5) are used to mark the importance of memory, with values ranging from 0.0 to 1.0, a mechanism that simulates the assessment of the human brain of the importance of different information. This design enables Agent to automatically distinguish between time-specific dialogues and provides rich context information for subsequent retrieval and management.

Of these, we provide different examples of use for each memory type:

```python
# Work memory - temporary information, limited capacity
memory_tool.execute("add",
    content="User just asked about Python function",
    memory_type="working",
    importance=0.6
)

# Scenario memory - specific events and experiences
memory_tool.execute("add",
    content="On 15 March 2024, user Zhang San completed the first Python project",
    memory_type="episodic",
    importance=0.8,
    event_type="milestone",
    location="Online learning platform"
)

# Semantic memory - abstract knowledge and concepts
memory_tool.execute("add",
    content="Python is an explanatory, object-oriented programming language",
    memory_type="semantic",
    importance=0.9,
    knowledge_type="factual"
)

# 4. Perceptive memory - multi-modular information
memory_tool.execute("add",
    content="User uploaded a Python code screenshot containing functional definitions",
    memory_type="perceptual",
    importance=0.7,
    modality="image",
    file_path="./uploads/code_screenshot.png"
)
```

(2) Operation 2:search

`search`The operation is the core function of the memory system, which needs to quickly find the most relevant elements of the query in a large number of memories. It involves several links, such as semantic understanding, correlation calculations and sequencing of results.

````python
def _search_memory(
    self,
    query: str,
    limit: int = 5,
    memory_types: List[str] = None,
    memory_type: str = None,
    min_importance: float = 0.1
) -> str:
    """Search for memory"""
    try:
        # Standardised processing of parameters
        if memory_type and not memory_types:
            memory_types = [memory_type]

        results = self.memory_manager.retrieve_memories(
            query=query,
            limit=limit,
            memory_types=memory_types,
            min_importance=min_importance
        )

        if not results:
            return f"⁇  Not found with '{query}' Relevant memory"

        # Format Results
        formatted_results = []
        formatted_results.append(f"I've got it. {len(results)} A related memory:")

        for i, memory in enumerate(results, 1):
            memory_type_label = {
                "working": "Work memory.",
                "episodic": "Scenario memory",
                "semantic": "Semantic Memory",
                "perceptual": "Sensory memory."
            }.get(memory.memory_type, memory.memory_type)

            content_preview = memory.content[:80] + "..." if len(memory.content) > 80 else memory.content
            formatted_results.append(
                f"{i}. [{memory_type_label}] {content_preview} (Significant: {memory.importance:.2f})"
            )

        return "\n".join(formatted_results)

    except Exception as e:
        return f"⁇  Search for memory failed: {str(e)}"
````

The search operation supports both the singular and the plural parameter forms in the design.`memory_type`and`memory_types`In this case, the user will be able to express his needs in the most natural way.`min_importance`Parameters (default 0.1) are used to filter low-quality memories. This example can be consulted for the search function.

```python
# Basic Search
result = memory_tool.execute("search", query="Python Programming", limit=5)

# Specify memory type search
result = memory_tool.execute("search",
    query="Learning progress",
    memory_type="episodic",
    limit=3
)

# Multiple types of search
result = memory_tool.execute("search",
    query="Function Definition",
    memory_types=["semantic", "episodic"],
    min_importance=0.5
)
```

(3) Operation 3:forget

The forgotten mechanism is the most cognitive science-based function, which simulates the selective forgotten process of the human brain and supports three strategies: one based on importance (delegate insignificant memories), one based on time (delegate outdated memories) and one based on capacity (delegate the least important memories when storage approaches the ceiling).

````python
def _forget(self, strategy: str = "importance_based", threshold: float = 0.1, max_age_days: int = 30) -> str:
    """Forgetful memory (support for multiple strategies)"""
    try:
        count = self.memory_manager.forget_memories(
            strategy=strategy,
            threshold=threshold,
            max_age_days=max_age_days
        )
        return f"♪ I've forgotten ♪ {count} A note (strategy: {strategy})"
    except Exception as e:
        return f"♪ Forgetful memory failure: ♪ {str(e)}"
````

<strong>The use of three forgotten strategies:</strong>

```python
# 1. Forgotten on the basis of importance - remove memory of importance below the threshold
memory_tool.execute("forget",
    strategy="importance_based",
    threshold=0.2
)

# 2. Time-based forgotten -- remove memory beyond a specified number of days
memory_tool.execute("forget",
    strategy="time_based",
    max_age_days=30
)

# 3. Capacity-based forgotten - removal of the least important when memory numbers are exceeded
memory_tool.execute("forget",
    strategy="capacity_based",
    threshold=0.3
)
```

(4) Operation 4: Consolidate

````python
def _consolidate(self, from_type: str = "working", to_type: str = "episodic", importance_threshold: float = 0.7) -> str:
    """Integration of memory (upgrading critical short-term memory to long-term memory)"""
    try:
        count = self.memory_manager.consolidate_memories(
            from_type=from_type,
            to_type=to_type,
            importance_threshold=importance_threshold,
        )
        return f"⁇  Integrated {count} A note is a long-term memory.{from_type} → {to_type}threshold ={importance_threshold})"
    except Exception as e:
        return f"⁇  Integration memory failed: {str(e)}"
````

Consolidate draws on the concept of memory solidification in neuroscience, and simulates the process by which human brains transform short-term memory into long-term memory. Default settings are the conversion of work memory of more than 0.7 importance to scenario memory, a threshold that ensures that only information of real importance is preserved over time. The process is automated, and the user does not need to manually select specific memory, and the system is smart in identifying eligible memory and implementing type conversions.

<strong>Example of use of memory integration:</strong>

```python
# Turning important work memories into scenario memories
memory_tool.execute("consolidate",
    from_type="working",
    to_type="episodic",
    importance_threshold=0.7
)

# Turn important scenario memories into semantic memories.
memory_tool.execute("consolidate",
    from_type="episodic",
    to_type="semantic",
    importance_threshold=0.8
)
```

Through these core operational collaborations, MemooryTool has built a complete memory life cycle management system. From the creation, retrieval, summary, and management of memory, a closed-ring system of intelligent memory management has been created, giving Agent a real human memory capability.

### 8.2.4 Memory Manager ' s Details

Understanding the MemooryTool interface design, let's go down to the bottom and see how MemooryTool works with MemooryManager. This stratification reflects the principle of focus separation in software engineering, which focuses on user interfaces and parameter processing, while MemooryManager is responsible for the core memory management logic.

The MemooryTool will create an example of the MemooryManager at the time of initialization, and enable different types of memory modules to be activated according to configuration. This design allows users to choose which memory types to enable, based on specific needs, both to ensure functional integrity and to avoid unnecessary resource consumption.

````python
class MemoryTool(Tool):
    """Memory Tool - Provides Agent with Memory Functions"""

    def __init__(
        self,
        user_id: str = "default_user",
        memory_config: MemoryConfig = None,
        memory_types: List[str] = None
    ):
        super().__init__(
            name="memory",
            description="Memory tools - the history, knowledge and experience of dialogue can be stored and retrieved"
        )

        # Initialization Memory Manager
        self.memory_config = memory_config or MemoryConfig()
        self.memory_types = memory_types or ["working", "episodic", "semantic"]

        self.memory_manager = MemoryManager(
            config=self.memory_config,
            user_id=user_id,
            enable_working="working" in self.memory_types,
            enable_episodic="episodic" in self.memory_types,
            enable_semantic="semantic" in self.memory_types,
            enable_perceptual="perceptual" in self.memory_types
        )
````
Memoory Manager, as the central coordinator of the memory system, manages different types of memory modules and provides a unified operational interface.

````python
class MemoryManager:
    """Memory Manager - Unified Memory Operating Interface"""

    def __init__(
        self,
        config: Optional[MemoryConfig] = None,
        user_id: str = "default_user",
        enable_working: bool = True,
        enable_episodic: bool = True,
        enable_semantic: bool = True,
        enable_perceptual: bool = False
    ):
        self.config = config or MemoryConfig()
        self.user_id = user_id

        # Initialise storage and retrieval components
        self.store = MemoryStore(self.config)
        self.retriever = MemoryRetriever(self.store, self.config)

        # Initialize all types of memory
        self.memory_types = {}

        if enable_working:
            self.memory_types['working'] = WorkingMemory(self.config, self.store)

        if enable_episodic:
            self.memory_types['episodic'] = EpisodicMemory(self.config, self.store)

        if enable_semantic:
            self.memory_types['semantic'] = SemanticMemory(self.config, self.store)

        if enable_perceptual:
            self.memory_types['perceptual'] = PerceptualMemory(self.config, self.store)
````
### 8.2.5 Four types of memory

Now let us understand in depth the concrete realization of the four types of memory, each of which has its own unique characteristics and application:

(1) Work Memoory

Work memory is the most active part of the memory system, which stores temporary information from the current conversational sessions. The work memory design focuses on rapid access and automatic clean-up, which ensures the speed of response and resource efficiency of the system.

Work memory uses pure memory storage programs, which are automatically cleaned up in conjunction with the TTL (Time To Live) mechanism. The advantage of this design is that access is fast, but it also means that the work memory content is lost when the system is restarted. This feature fits into the location of the work memory, storing temporary, variable information.


````python
class WorkingMemory:
    """Work memory realization
    Characteristics:
    - Limited capacity (default)50(Articles)+ TTLAutoclean
    - Pure memory storage. Access speed is high.
    - Mixed search:TF-IDFQuantified to + Keyword Match
    """

    def __init__(self, config: MemoryConfig):
        self.max_capacity = config.working_memory_capacity or 50
        self.max_age_minutes = config.working_memory_ttl or 60
        self.memories = []

    def add(self, memory_item: MemoryItem) -> str:
        """Add Job Memory"""
        self._expire_old_memories()  # Expired clean-up

        if len(self.memories) >= self.max_capacity:
            self._remove_lowest_priority_memory()  # Capacity management

        self.memories.append(memory_item)
        return memory_item.id

    def retrieve(self, query: str, limit: int = 5, **kwargs) -> List[MemoryItem]:
        """Mixed Retrieval: TF-IDF matching quantitative + keywords"""
        self._expire_old_memories()

        # Try TF-IDF vector search
        vector_scores = self._try_tfidf_search(query)

        # Compute composite fractions
        scored_memories = []
        for memory in self.memories:
            vector_score = vector_scores.get(memory.id, 0.0)
            keyword_score = self._calculate_keyword_score(query, memory.content)

            # Mixed Rating
            base_relevance = vector_score * 0.7 + keyword_score * 0.3 if vector_score > 0 else keyword_score
            time_decay = self._calculate_time_decay(memory.timestamp)
            importance_weight = 0.8 + (memory.importance * 0.4)

            final_score = base_relevance * time_decay * importance_weight
            if final_score > 0:
                scored_memories.append((final_score, memory))

        scored_memories.sort(key=lambda x: x[0], reverse=True)
        return [memory for _, memory in scored_memories[:limit]]
````
The search of working memory uses a combination of search strategies, starting with an attempt to use TF-IDF to semantically retrieve a quantification, and returning to keyword matching if it fails. This design ensures reliable retrieval services in all settings. The rating algorithm combines semantic similarity, time decay and weight of importance, and the final score formula is:`(Similarity × Time decay) × (0.8 + Importance × 0.4)`.

(ii) EpisodicMemory

Scenario memory is responsible for storing specific events and experiences, and its design focuses on maintaining the integrity of events and time-series relationships. Scenario memory follows the mixed storage programme of SQLite+Qdrant, which is responsible for the storage of structured data and complex queries, and Qdrant for efficient vector retrieval.

````python
class EpisodicMemory:
    """Scenario memory realization
    Characteristics:
    - SQLite+QdrantMixed storage structure
    - Supports time series and session-level retrieval
    - Structured Filter + Semantic Vector Retrieval
    """

    def __init__(self, config: MemoryConfig):
        self.doc_store = SQLiteDocumentStore(config.database_path)
        self.vector_store = QdrantVectorStore(config.qdrant_url, config.qdrant_api_key)
        self.embedder = create_embedding_model_with_fallback()
        self.sessions = {}  # Session Index

    def add(self, memory_item: MemoryItem) -> str:
        """Add Scenario Memory"""
        # Creates a scenario object
        episode = Episode(
            episode_id=memory_item.id,
            session_id=memory_item.metadata.get("session_id", "default"),
            timestamp=memory_item.timestamp,
            content=memory_item.content,
            context=memory_item.metadata
        )

        # Update Session Index
        session_id = episode.session_id
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append(episode.episode_id)

        # Enduring Storage (SQLite + Qdrant)
        self._persist_episode(episode)
        return memory_item.id

    def retrieve(self, query: str, limit: int = 5, **kwargs) -> List[MemoryItem]:
        """Mixed Search: Structured Filter + Semantic Vector Search"""
        # 1. Structured pre-filtration (timescale, importance, etc.)
        candidate_ids = self._structured_filter(**kwargs)

        # 2. Vectorized search
        hits = self._vector_search(query, limit * 5, kwargs.get("user_id"))

        # 3. Integrated scoring and sequencing
        results = []
        for hit in hits:
            if self._should_include(hit, candidate_ids, kwargs):
                score = self._calculate_episode_score(hit)
                memory_item = self._create_memory_item(hit)
                results.append((score, memory_item))

        results.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in results[:limit]]

    def _calculate_episode_score(self, hit) -> float:
        """Scenario Memory Rating Method"""
        vec_score = float(hit.get("score", 0.0))
        recency_score = self._calculate_recency(hit["metadata"]["timestamp"])
        importance = hit["metadata"].get("importance", 0.5)

        # Rating formula: ( vector similarity x 0.8 + time proximateness x 0.2) x weight of importance
        base_relevance = vec_score * 0.8 + recency_score * 0.2
        importance_weight = 0.8 + (importance * 0.4)

        return base_relevance * importance_weight
````
The search of scenario memory shows a complex multifactor rating mechanism. It takes into account not only semantic similarities, but also the proximity of time, which is ultimately regulated by weight of importance.`(Vector Similarity × 0.8 + Time proximity × 0.2) × (0.8 + Importance × 0.4)`to ensure that the results of the search are both semantic and time-relevant.

(3) Semantic Memory

Semantic memory is the most complex part of the memory system, which is responsible for storing abstract concepts, rules and knowledge. Semantic memory is designed to focus on the structured expression of knowledge and the ability of intelligent reasoning. Semantic memory uses a hybrid structure of the Neo4j and Qdrant vector databases, which allows the system to conduct rapid semantic retrieval and complex relationship reasoning using knowledge maps.

````python
class SemanticMemory(BaseMemory):
    """Semantic Memory Realization

    Characteristics:
    - UseHuggingFaceChinese pre-training model for text embedding
    - Vector search for rapid similarity matching
    - Entities and relationships for knowledge mapping storage
    - Mixed search policy: vector+Figure+Semantic reasoning
    """

    def __init__(self, config: MemoryConfig, storage_backend=None):
        super().__init__(config, storage_backend)

        # Embedded Model (Universal Provision)
        self.embedding_model = get_text_embedder()

        # Professional database storage
        self.vector_store = QdrantConnectionManager.get_instance(**qdrant_config)
        self.graph_store = Neo4jGraphStore(**neo4j_config)

        # Entity and relationship caches
        self.entities: Dict[str, Entity] = {}
        self.relations: List[Relation] = []

        # NLP Processor (Supporting Chinese/English)
        self.nlp = self._init_nlp()
````
The addition process of semantic memory reflects the complete process of building a knowledge map. The system not only stores memory content, but also automatically extracts entities and relationships.

```python
def add(self, memory_item: MemoryItem) -> str:
    """Add semantic memory"""
    # 1. Generate text embedded
    embedding = self.embedding_model.encode(memory_item.content)

    # 2. Withdrawal entities and relationships
    entities = self._extract_entities(memory_item.content)
    relations = self._extract_relations(memory_item.content, entities)

    # 3. Storage into the Neo4j chart database
    for entity in entities:
        self._add_entity_to_graph(entity, memory_item)

    for relation in relations:
        self._add_relation_to_graph(relation, memory_item)

    # 4. Storage to Qdrant Vector Database
    metadata = {
        "memory_id": memory_item.id,
        "entities": [e.entity_id for e in entities],
        "entity_count": len(entities),
        "relation_count": len(relations)
    }

    self.vector_store.add_vectors(
        vectors=[embedding.tolist()],
        metadata=[metadata],
        ids=[memory_item.id]
    )
```

Semantic memory retrieval has resulted in a mixed search strategy combining the semantic understanding of vector search and the relationship reasoning of chart retrieval:

```python
def retrieve(self, query: str, limit: int = 5, **kwargs) -> List[MemoryItem]:
    """Retrieving semantic memory"""
    # Vector search
    vector_results = self._vector_search(query, limit * 2, user_id)

    # Figure search
    graph_results = self._graph_search(query, limit * 2, user_id)

    # Mixed sorting
    combined_results = self._combine_and_rank_results(
        vector_results, graph_results, query, limit
    )

    return combined_results[:limit]
```

The mixed ranking algorithm uses a multifactor rating mechanism:

```python
def _combine_and_rank_results(self, vector_results, graph_results, query, limit):
    """Mixed Sort Results"""
    combined = {}

    # Merge vector and chart search results
    for result in vector_results:
        combined[result["memory_id"]] = {
            **result,
            "vector_score": result.get("score", 0.0),
            "graph_score": 0.0
        }

    for result in graph_results:
        memory_id = result["memory_id"]
        if memory_id in combined:
            combined[memory_id]["graph_score"] = result.get("similarity", 0.0)
        else:
            combined[memory_id] = {
                **result,
                "vector_score": 0.0,
                "graph_score": result.get("similarity", 0.0)
            }

    # Calculate Mixed Scores
    for memory_id, result in combined.items():
        vector_score = result["vector_score"]
        graph_score = result["graph_score"]
        importance = result.get("importance", 0.5)

        # Base Similarity Score
        base_relevance = vector_score * 0.7 + graph_score * 0.3

        # Weight of importance [0.8, 1.2]
        importance_weight = 0.8 + (importance * 0.4)

        # Final score: Similarity* Weight of importance
        combined_score = base_relevance * importance_weight
        result["combined_score"] = combined_score

    # Sort and return
    sorted_results = sorted(
        combined.values(),
        key=lambda x: x["combined_score"],
        reverse=True
    )

    return sorted_results[:limit]
```

Semantic memory is rated as:`(Vector Similarity × 0.7 + Figure Similarity × 0.3) × (0.8 + Importance × 0.4)`The core idea of this design is:

- <strong>Vector search weight (0.7)</strong>: Semantic similarity is the main factor in ensuring that search results are relevant to the semantics of the query
- <strong>Figure search weight (0.3)</strong>: Relationship reasoning to complement the discovery of an implicit correlation between concepts
- <strong>Scale of weights of importance[0.8, 1.2]</strong>: to avoid excessive importance affecting the sorting of similarities and to maintain the accuracy of the search

(4) Perceptual Memory

Sensory memory supports the storage and retrieval of data in a variety of mosaics, such as text, image, audio. It uses the storage strategy of the mosaic separation, creating an independent vector collection for data in different mosaics, which avoids the problem of dimensional mismatches and ensures the accuracy of the search:

````python
class PerceptualMemory(BaseMemory):
    """Sensory memory realization

    Characteristics:
    - Support multimodular data (text, image, audio, etc.)
    - Cross-modular Similarity Search
    - Semantic Understanding of Perceptive Data
    - Support content generation and retrieval
    """

    def __init__(self, config: MemoryConfig, storage_backend=None):
        super().__init__(config, storage_backend)

        # Multimodular Encoder
        self.text_embedder = get_text_embedder()
        self._clip_model = self._init_clip_model()  # Image Encoding
        self._clap_model = self._init_clap_model()  # Audio Encoded

        # Vector storage separated by mollusc
        self.vector_stores = {
            "text": QdrantConnectionManager.get_instance(
                collection_name="perceptual_text",
                vector_size=self.vector_dim
            ),
            "image": QdrantConnectionManager.get_instance(
                collection_name="perceptual_image",
                vector_size=self._image_dim
            ),
            "audio": QdrantConnectionManager.get_instance(
                collection_name="perceptual_audio",
                vector_size=self._audio_dim
            )
        }
````
The search of sensory memory supports both the same pattern and the cross-modular pattern. The exact matching of the same type of search is done using a specialized encoder, which requires a more complex semantic alignment mechanism:

```python
def retrieve(self, query: str, limit: int = 5, **kwargs) -> List[MemoryItem]:
    """Retrieving sensory memory (siftable mode; homometric vector search + integration of time/materiality)"""
    user_id = kwargs.get("user_id")
    target_modality = kwargs.get("target_modality")
    query_modality = kwargs.get("query_modality", target_modality or "text")

    # Same-state vector search
    try:
        query_vector = self._encode_data(query, query_modality)
        store = self._get_vector_store_for_modality(target_modality or query_modality)

        where = {"memory_type": "perceptual"}
        if user_id:
            where["user_id"] = user_id
        if target_modality:
            where["modality"] = target_modality

        hits = store.search_similar(
            query_vector=query_vector,
            limit=max(limit * 5, 20),
            where=where
        )
    except Exception:
        hits = []

    # Integration Sorting (Variance Similarity + Time proximity + material weight)
    results = []
    for hit in hits:
        vector_score = float(hit.get("score", 0.0))
        recency_score = self._calculate_recency_score(hit["metadata"]["timestamp"])
        importance = hit["metadata"].get("importance", 0.5)

        # Rating Method
        base_relevance = vector_score * 0.8 + recency_score * 0.2
        importance_weight = 0.8 + (importance * 0.4)
        combined_score = base_relevance * importance_weight

        results.append((combined_score, self._create_memory_item(hit)))

    results.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in results[:limit]]
```

The rating formula for sensory memory is:`(Vector Similarity × 0.8 + Time proximity × 0.2) × (0.8 + Importance × 0.4)`. The rating mechanism for sensory memory also supports cross-modular retrieval, which enables the semantic alignment of the different mosaic data, such as text, image, audio, etc., in a single vector space. When cross-modular searches are performed, the system automatically adjusts the weight of rating to ensure the diversity and accuracy of the search results. In addition, the temporal proximity calculation of sensory memory uses an index decay model:

```python
def _calculate_recency_score(self, timestamp: str) -> float:
    """Calculating proximity factor scores for time"""
    try:
        memory_time = datetime.fromisoformat(timestamp)
        current_time = datetime.now()
        age_hours = (current_time - memory_time).total_seconds() / 3600

        # Index decline: maintain high scores within 24 hours and then gradually decline
        decay_factor = 0.1  # Decomposition factor
        recency_score = math.exp(-decay_factor * age_hours / 24)

        return max(0.1, recency_score)  # Base score of 0.1 minimum maintained
    except Exception:
        return 0.5  # Default Medium Score
```

This time decay model simulates the oblivion curve in human memory, ensuring that sensory memory systems give priority to more relevant memory content in time.

## 8.3 RAG systems: Knowledge retrieval enhancements

### 8.3.1 Basic knowledge of RAG

Before the RAG system, which is deep in the HelloAgents, is realized, let us understand the underlying concepts, development history, and core principles of RAG technology. As the content of this paper is not based on RAG, it is intended to help readers to quickly refine the concepts in order to better understand the technological options and innovation points of the system.

(1) What's RAG?

Retrieving enhanced generation (Retrieving-Augmented General, RAG) is a technology that combines information retrieval and text generation. Its core idea is to retrieve relevant information from the external knowledge base before generating responses, and then provide the information retrieved as context to large language models, thereby generating more accurate and reliable answers.

Thus, the search for enhanced generation can be divided into three words.<strong>Search</strong>(a) Means searching for relevant information from the knowledge base;<strong>Enhanced</strong>is the integration of the results of the search into the hints and the generation of supporting models;<strong>Generate</strong>. The answer is both accuracy and transparency.

(2) Basic workflow

A full RAG application is divided into two main core elements.<strong>Data preparation phase</strong>The system is through.<strong>Data extraction</strong>, <strong>Text Split</strong>and<strong>Quantified to</strong>, external knowledge is built into a searchable database.<strong>Application phase</strong>The system will respond to users.<strong>Question</strong>, From Database<strong>Search</strong>Relevant information, make it<strong>Injection Prompt</strong>, and eventually drive the large language models<strong>Generate Answers</strong>.

(3) Development experience

Phase I: Psi RAG (Naive RAG, 2020-2021). This is the embryonic phase of RAG technology, whose processes are direct and simple, commonly referred to as the Retriev-Read model.<strong>Retrieving Method</strong>: mainly rely on traditional keyword matching algorithms, such as:`TF-IDF`or`BM25`. These methods calculate word frequency and document frequency to assess relevance, which is good for text matching, but it is difficult to understand semantic similarities.<strong>Generating Mode</strong>: The contents of the document that is retrieved will be spelled into the context of the reminder without processing and sent to the generator model.

Phase 2: Advanced RAGs (Advanced RAG, 2022-2023). As vector databases and text embedded technologies mature, RAGs enter a rapid development phase.<strong>Retrieving Method</strong>: Turning to based on<strong>Dense Embedding</strong>. By converting the text to a high-dimensional vector, the model understands and matches semantic similarities, not just keywords.<strong>Generating Mode</strong>: A number of optimization techniques have been introduced, such as rewrite of queries, split of documents, reordering, etc.

Phase III: Modular RAG, 2023-to date. Building on advanced RAG, modern RAG systems are moving further in the direction of modularization, automation and intellectualization.<strong>Retrieving Method</strong>: For example, mixed search, multiple query extension, hypothetical document embedded, etc.<strong>Generating Mode</strong>: thought chain reasoning, self-reflection and revision, etc.



### 8.3.2 The rationale for RAG systems

Before further details are achieved, flowcharts can be used to combo the full RAG workflow of the Hololagents:

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-5.png" alt="RAGCore principles of the system" width="85%"/>
  <p>Figure 8.5 Core working principles of RAG</p>
</div>

As shown in figure 8.5, the two main working models of the RAG system are illustrated:
1. <strong>Data-processing processes</strong>: Process and store knowledge files, here we take tools`Markitdown`, the design idea is to convert all incoming external sources of knowledge into the Markdown format for processing.
2. <strong>Query and Generation Process</strong>: Retrieve the relevant information and generate answers based on a query.

### 8.3.3 Quick experience: 30 seconds for RAG function

Let's get a quick look at the basic functions of the RAG system:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools import RAGTool

# Create RG-capable Agent
llm = HelloAgentsLLM()
agent = SimpleAgent(name="Knowledge Assistant", llm=llm)

# Create RAG Tool
rag_tool = RAGTool(
    knowledge_base_path="./knowledge_base",
    collection_name="test_collection",
    rag_namespace="test"
)

tool_registry = ToolRegistry()
tool_registry.register_tool(rag_tool)
agent.tool_registry = tool_registry

# Experience RAG function
# Add first knowledge
result1 = rag_tool.execute("add_text",
    text="Python is an advanced programming language first published in 1991 by Guido van Rossum. Python's design philosophy emphasizes the readability and simplicity of codes.",
    document_id="python_intro")
print(f"Knowledge 1: {result1}")

# Add a second knowledge
result2 = rag_tool.execute("add_text",
    text="Machine learning is a branch of artificial intelligence, which uses algorithms to enable computers to learn from data.",
    document_id="ml_basics")
print(f"Knowledge 2: {result2}")

# Add a third knowledge
result3 = rag_tool.execute("add_text",
    text="RAG (Retrievation Enhancement Generation) is an AI technology that combines information retrieval and text generation. It enhances the generation of large-language models by retrieving knowledge.",
    document_id="rag_concept")
print(f"Knowledge 3: {result3}")


print("\n== sync, corrected by elderman ==")
result = rag_tool.execute("search",
    query="History of Python programming language",
    limit=3,
    min_score=0.1
)
print(result)

print("\n♪ Knowledge base statistics ♪")
result = rag_tool.execute("stats")
print(result)
```

And we're going to go into the specifics of the helloAgents RAG system.

### 8.3.4 RAG system architecture design

In this section, we speak in a different way than the memory system.`Memory_tool`It's a systematic realization, and RAG is defined in our design as a tool that can be combed into a pipeline. The core architecture of our RAG system can be summarized as:"Five floors, seven steps."Design mode:

```
User level:RAGToolUnified interface
  ↓
Application level: smart questions and answers, search, management
  ↓
Process layer: document resolution, segmenting, quantification
  ↓
Storage layer: vector database, document storage
  ↓
Base layer: embedded model,LLM, Database
```

The advantage of this layer design is that each layer can be independently optimized and replaced while maintaining stability in the system as a whole. For example, embedded models can be easily switched from sentence-transformers to acquit API, without affecting the business logic of the upper layer. Similarly, the process codes for these processes are fully usable and can also select their own components for inclusion in their projects.

````python
class RAGTool(Tool):
    """RAGTools

    Provide complete RAG Capacity:
    - Add Multi-Format Document(s)PDF, Office, Photos, audio, etc.)
    - Smart Retrieval and Recall
    - LLM Enhanced question and answer
    - Knowledge base management
    """

    def __init__(
        self,
        knowledge_base_path: str = "./knowledge_base",
        qdrant_url: str = None,
        qdrant_api_key: str = None,
        collection_name: str = "rag_knowledge_base",
        rag_namespace: str = "default"
    ):
        # Initialise RAG Pipe
        self._pipelines: Dict[str, Dict[str, Any]] = {}
        self.llm = HelloAgentsLLM()

        # Create Default Conduit
        default_pipeline = create_rag_pipeline(
            qdrant_url=self.qdrant_url,
            qdrant_api_key=self.qdrant_api_key,
            collection_name=self.collection_name,
            rag_namespace=self.rag_namespace
        )
        self._pipelines[self.rag_namespace] = default_pipeline
````
The overall processing process is as follows:
```
Any Document Formatting → MarkItDownConvert → MarkdownText → Smart Segments → Quantified to → Storage Search
```

(1) Multimodular Document Loading

One of the core strengths of the RAG system is its strong multi-module document processing capability. The system supports almost all common document formats using MarkItDown as a unified document conversion engine. MarkItDown is a common document conversion tool for Microsoft Opens, a core component of the HelloAgents RAG system that harmonizes documents in any format into structured Markdown text. Ultimately, input is converted to standard Markdown formats, and then enters a unified segment, quantification and storage process.

```python
def _convert_to_markdown(path: str) -> str:
    """
    Universal document reader using MarkItDown with enhanced PDF processing.
    Core function: Convert any format document toMarkdownText

    Support format:
    - Documents:PDF, Word, Excel, PowerPoint
    - Image:JPG, PNG, GIF(It's through.OCR)
    - Audio:MP3, WAV, M4A((by transcribing)
    - Text:TXT, CSV, JSON, XML, HTML
    - Code:Python, JavaScript, JavaWait.
    """
    if not os.path.exists(path):
        return ""

    # Use enhanced processing of PDF files
    ext = (os.path.splitext(path)[1] or '').lower()
    if ext == '.pdf':
        return _enhanced_pdf_processing(path)

    # Harmonized conversion of other formats with MarkItDown
    md_instance = _get_markitdown_instance()
    if md_instance is None:
        return _fallback_text_reader(path)

    try:
        result = md_instance.convert(path)
        markdown_text = getattr(result, "text_content", None)
        if isinstance(markdown_text, str) and markdown_text.strip():
            print(f"[RAG] MarkItDown was successfully converted: {path} -> {len(markdown_text)} chars Markdown")
            return markdown_text
        return ""
    except Exception as e:
        print(f"[WARNING] MarkItdown conversion failed {path}: {e}")
        return _fallback_text_reader(path)
```

(2) Smart segment strategy

After MarkItdown conversion, all documents are harmonized into standard Markdown formats. This provides a structured basis for subsequent smart segments. HelloAgents achieves a smart segment policy that is specific to Marktown format and uses Marktown ' s structured features to accurately divide.

Markdown structural sense partition process:

```
StandardMarkdownText → Title Level Parsing → Semantic Division of Paragraph → TokenCalculating Segments → Overlap strategy optimization → Preparation to Quantification
       ↓                ↓              ↓            ↓           ↓            ↓
   Harmonized format          #/#/### semantic boundary Size control information continuity embedded vector
   Clear structure, level recognition, integrity assurance, search optimization, context maintenance, similarity matching.
```

As all documents have been converted to Markdown format, the system can use Marktown ' s title structure (#, #, #, #, etc.) to sever the semantics precisely:

```python
def _split_paragraphs_with_headings(text: str) -> List[Dict]:
    """Split the paragraphs according to the title level, keep semantic integrity"""
    lines = text.splitlines()
    heading_stack: List[str] = []
    paragraphs: List[Dict] = []
    buf: List[str] = []
    char_pos = 0

    def flush_buf(end_pos: int):
        if not buf:
            return
        content = "\n".join(buf).strip()
        if not content:
            return
        paragraphs.append({
            "content": content,
            "heading_path": " > ".join(heading_stack) if heading_stack else None,
            "start": max(0, end_pos - len(content)),
            "end": end_pos,
        })

    for ln in lines:
        raw = ln
        if raw.strip().startswith("#"):
            # Deal with title rows
            flush_buf(char_pos)
            level = len(raw) - len(raw.lstrip('#'))
            title = raw.lstrip('#').strip()

            if level <= 0:
                level = 1
            if level <= len(heading_stack):
                heading_stack = heading_stack[:level-1]
            heading_stack.append(title)

            char_pos += len(raw) + 1
            continue

        # Paragraph content cumulative
        if raw.strip() == "":
            flush_buf(char_pos)
            buf = []
        else:
            buf.append(raw)
        char_pos += len(raw) + 1

    flush_buf(char_pos)

    if not paragraphs:
        paragraphs = [{"content": text, "heading_path": None, "start": 0, "end": len(text)}]

    return paragraphs
```

Based on the partitioning of the Markdown paragraph, the system further uses the Token number of smart segments. As the input is already a structured Markdown text, the system controls the boundary more precisely, ensuring that each segment is suitable for quantitative processing while maintaining the integrity of the Markdown structure:

```python
def _chunk_paragraphs(paragraphs: List[Dict], chunk_tokens: int, overlap_tokens: int) -> List[Dict]:
    """Smart segment based on Token number"""
    chunks: List[Dict] = []
    cur: List[Dict] = []
    cur_tokens = 0
    i = 0

    while i < len(paragraphs):
        p = paragraphs[i]
        p_tokens = _approx_token_len(p["content"]) or 1

        if cur_tokens + p_tokens <= chunk_tokens or not cur:
            cur.append(p)
            cur_tokens += p_tokens
            i += 1
        else:
            # Generate the current segment
            content = "\n\n".join(x["content"] for x in cur)
            start = cur[0]["start"]
            end = cur[-1]["end"]
            heading_path = next((x["heading_path"] for x in reversed(cur) if x.get("heading_path")), None)

            chunks.append({
                "content": content,
                "start": start,
                "end": end,
                "heading_path": heading_path,
            })

            # Build overlap
            if overlap_tokens > 0 and cur:
                kept: List[Dict] = []
                kept_tokens = 0
                for x in reversed(cur):
                    t = _approx_token_len(x["content"]) or 1
                    if kept_tokens + t > overlap_tokens:
                        break
                    kept.append(x)
                    kept_tokens += t
                cur = list(reversed(kept))
                cur_tokens = kept_tokens
            else:
                cur = []
                cur_tokens = 0

    # Process the last segment
    if cur:
        content = "\n\n".join(x["content"] for x in cur)
        start = cur[0]["start"]
        end = cur[-1]["end"]
        heading_path = next((x["heading_path"] for x in reversed(cur) if x.get("heading_path")), None)

        chunks.append({
            "content": content,
            "start": start,
            "end": end,
            "heading_path": heading_path,
        })

    return chunks
```

In order to be compatible with different languages, the system has achieved a Token estimation algorithm for mixed Chinese and English text, which is essential to accurately control the size of the segments:

```python
def _approx_token_len(text: str) -> int:
    """Approximate estimate of Token length, supporting Chinese/English blending"""
    # CJK character calculated by 1 token
    cjk = sum(1 for ch in text if _is_cjk(ch))
    # Other characters are calculated by blanks
    non_cjk_tokens = len([t for t in text.split() if t])
    return cjk + non_cjk_tokens

def _is_cjk(ch: str) -> bool:
    """Determines whether or not it is a CJK character"""
    code = ord(ch)
    return (
        0x4E00 <= code <= 0x9FFF or  # CJK Unified Hulk
        0x3400 <= code <= 0x4DBF or  # CJK Extension A
        0x20000 <= code <= 0x2A6DF or # CJK Extension B
        0x2A700 <= code <= 0x2B73F or # CJK Extension C
        0x2B740 <= code <= 0x2B81F or # CJK ExtensionD
        0x2B820 <= code <= 0x2CEAF or # CJK Extension E
        0xF900 <= code <= 0xFAFF      # CJK Compatibility
    )
```

(3) Harmonization of embedded and vector storage

Embedding models are at the heart of RAG systems, which convert text to high-dimensional vectors that enable computers to understand and compare semantic similarities in text. RAG systems ' search capabilities depend heavily on the quality of embedded models and the efficiency of vector storage. HelloAgents achieve a uniform embedded interface. Here, for demonstration purposes, use aply-improvements, if not yet configured, to switch to local.`all-MiniLM-L6-v2`Models, if neither option is supported, are also equipped with TF-IDF algorithms to cover the bottom. You can use models that you want to replace, or API, or try to expand the framework?

```python
def index_chunks(
    store = None,
    chunks: List[Dict] = None,
    cache_db: Optional[str] = None,
    batch_size: int = 64,
    rag_namespace: str = "default"
) -> None:
    """
    Index markdown chunks with unified embedding and Qdrant storage.
    UsesBainimarama. API with fallback to sentence-transformers.
    """
    if not chunks:
        print("[RAG] No chunks to index")
        return

    # Use a unified embedded model
    embedder = get_text_embedder()
    dimension = get_dimension(384)

    # Create DefaultQdrant Storage
    if store is None:
        store = _create_default_vector_store(dimension)
        print(f"[RAG] Created default Qdrant store with dimension {dimension}")

    # Preprocess Markdown text to obtain better embedded quality
    processed_texts = []
    for c in chunks:
        raw_content = c["content"]
        processed_content = _preprocess_markdown_for_embedding(raw_content)
        processed_texts.append(processed_content)

    print(f"[RAG] Embedding start: total_texts={len(processed_texts)} batch_size={batch_size}")

    # Batch Encoding
    vecs: List[List[float]] = []
    for i in range(0, len(processed_texts), batch_size):
        part = processed_texts[i:i+batch_size]
        try:
            # Use a uniform embedded device (internal processing cache)
            part_vecs = embedder.encode(part)

            # Standardise as List[List[float]]Format
            if not isinstance(part_vecs, list):
                if hasattr(part_vecs, "tolist"):
                    part_vecs = [part_vecs.tolist()]
                else:
                    part_vecs = [list(part_vecs)]

            # Process vector formats and dimensions
            for v in part_vecs:
                try:
                    if hasattr(v, "tolist"):
                        v = v.tolist()
                    v_norm = [float(x) for x in v]

                    # Dimensions check and adjust
                    if len(v_norm) != dimension:
                        print(f"[WARNING] Vector dimension anomaly: expectation{dimension}actual{len(v_norm)}")
                        if len(v_norm) < dimension:
                            v_norm.extend([0.0] * (dimension - len(v_norm)))
                        else:
                            v_norm = v_norm[:dimension]

                    vecs.append(v_norm)
                except Exception as e:
                    print(f"[WARNING] Vector conversion failed: {e},using zero vectors")
                    vecs.append([0.0] * dimension)

        except Exception as e:
            print(f"[WARNING] Batch {i} encoding failed: {e}")
            # Achieving a re-testing mechanism
            # Try again the logic...

        print(f"[RAG] Embedding progress: {min(i+batch_size, len(processed_texts))}/{len(processed_texts)}")
```

### 8.3.5 Advanced search strategies

The RAG system's retrieval capability is its core competitiveness. In practical applications, there may be a difference in the user's query expression from the actual content of the document, which makes the document unretributable. To address this problem, HelloAgents has achieved three complementary advanced search strategies: multiple query extensions (MQE), hypothetical document embedding (HyDE) and a unified extended search framework.

(1) Multiple Query Extension (MQE)

Multi-Query Outreach is a technique that increases retrieval recall rates by generating semantic equivalents. The core insight of this approach is that the same issue can be expressed in many different ways, while different formulations may match different relevant documents. For example,"How to Learn Python"Could be expanded to"Introduction to Python", "Python learning method", "Python Programming Guide". By performing these extended queries in parallel and consolidating the results, the system can cover a wider range of relevant documents and avoid missing critical information due to word differences.

MQE has the advantage of automatically understanding the multiple possible meanings of a user query, particularly for vague queries or professional term queries. The system uses LLM to generate extended queries to ensure the diversity and semantic relevance of the extension:

```python
def _prompt_mqe(query: str, n: int) -> List[str]:
    """Generate diversified query extensions using LLM"""
    try:
        from ...core.llm import HelloAgentsLLM
        llm = HelloAgentsLLM()
        prompt = [
            {"role": "system", "content": "You are a search extension assistant. Generate semantic equivalents or complementary diversity queries. Use Chinese, short, and avoid points."},
            {"role": "user", "content": f"Original query:{query}\nPlease give.{n}A query with different expressions, one per line."}
        ]
        text = llm.invoke(prompt)
        lines = [ln.strip("- \t") for ln in (text or "").splitlines()]
        outs = [ln for ln in lines if ln]
        return outs[:n] or [query]
    except Exception:
        return [query]
```

(2) Assumptions document embedding (HyDE)

Assuming that the document is embedded (Hyphothetic Document Embedings, HyDE) is an innovative search technique, the core idea is:"Use the answer to find the answer."The traditional search method is to match the document with a question, but the distribution of questions and answers in semantic spaces often varies — questions are usually questions, and documents are statements. Hyde narrows the semantic divide between queries and documents by making Mr. LLM a hypothetical paragraph of the answer, and then using this paragraph to retrieve the real document.

The advantage of this approach is that assuming that the answer is closer to the true answer in the semantic space, it is able to match the document more accurately. Even assuming that the answer is not entirely correct, the key terms, concepts, and presentation style it contains can effectively guide the search system to find the correct document. In particular, for inquiries in specialized fields, HyDE can generate hypothetical documents containing field terms, significantly increasing the search accuracy:

```python
def _prompt_hyde(query: str) -> Optional[str]:
    """Generate hypothetical documents for improved retrieval"""
    try:
        from ...core.llm import HelloAgentsLLM
        llm = HelloAgentsLLM()
        prompt = [
            {"role": "system", "content": "Depending on the user's question, a possible paragraph for a search document (without an analysis of the process) is written."},
            {"role": "user", "content": f"Question:{query}\nPlease write directly a paragraph of medium length, objective and containing key terms."}
        ]
        return llm.invoke(prompt)
    except Exception:
        return None
```

(3) Extension of the search framework

HelloAgents integrates the MQE and HyDE strategies into a single extended search framework.`enable_mqe`and`enable_hyde`Parameters allow users to choose which strategies to use according to the specific scene: two strategies can be activated at the same time for scenarios that require high recall rates, and performance-sensitive scenarios can be searched only on the basis.

The core mechanism for expanding access is"Extension-Research-Consolidation"Three-step process. First, the system generates multiple extended queries based on the original query (including the MQE-generated diversity query and HyDE-generated hypothetical documents); then, each extended query carries out a vector search in parallel to the candidate file pool; and finally, the most relevant top-k documents are returned by combining all results by weighting and fraction.`candidate_pool_multiplier`Parameters (default 4) expand the candidate pool to ensure that there are enough candidate documents to screen, while avoiding the return of duplicate content with intelligence.

```python
def search_vectors_expanded(
    store = None,
    query: str = "",
    top_k: int = 8,
    rag_namespace: Optional[str] = None,
    only_rag_data: bool = True,
    score_threshold: Optional[float] = None,
    enable_mqe: bool = False,
    mqe_expansions: int = 2,
    enable_hyde: bool = False,
    candidate_pool_multiplier: int = 4,
) -> List[Dict]:
    """
    Search with query expansion using unified embedding and Qdrant.
    """
    if not query:
        return []

    # Create Default Storage
    if store is None:
        store = _create_default_vector_store()

    # Query Extension
    expansions: List[str] = [query]

    if enable_mqe and mqe_expansions > 0:
        expansions.extend(_prompt_mqe(query, mqe_expansions))
    if enable_hyde:
        hyde_text = _prompt_hyde(query)
        if hyde_text:
            expansions.append(hyde_text)

    # To reset and trim.
    uniq: List[str] = []
    for e in expansions:
        if e and e not in uniq:
            uniq.append(e)
    expansions = uniq[: max(1, len(uniq))]

    # Allocation of candidate pools
    pool = max(top_k * candidate_pool_multiplier, 20)
    per = max(1, pool // max(1, len(expansions)))

    # Build RAG data filter
    where = {"memory_type": "rag_chunk"}
    if only_rag_data:
        where["is_rag_data"] = True
        where["data_source"] = "rag_pipeline"
    if rag_namespace:
        where["rag_namespace"] = rag_namespace

    # Collect the results of all extended queries
    agg: Dict[str, Dict] = {}
    for q in expansions:
        qv = embed_query(q)
        hits = store.search_similar(
            query_vector=qv,
            limit=per,
            score_threshold=score_threshold,
            where=where
        )
        for h in hits:
            mid = h.get("metadata", {}).get("memory_id", h.get("id"))
            s = float(h.get("score", 0.0))
            if mid not in agg or s > float(agg[mid].get("score", 0.0)):
                agg[mid] = h

    # Return in fraction order
    merged = list(agg.values())
    merged.sort(key=lambda x: float(x.get("score", 0.0)), reverse=True)
    return merged[:top_k]
```

MQE is good at word diversity, HyDE is good at semantic divides, and the Unified Framework ensures quality and diversity of results. For general queries, MQE is recommended; for field queries, MQE and HyDE are recommended; for performance sensitive scenarios, only basic search or MQE is possible.

There are, of course, many interesting ways, which are just an appropriate extension for you, and there is also a need to try to find solutions to the problem in the actual context of use.



## 8.4 Building Smart Document Question and Answer Assistant

In the previous section, we have detailed the design and realization of the HelloAgents memory system and the RAG system. Now, let's show how to organicize the two systems through a full field case, building an intelligent document question-and-answer assistant.

### 8.4.1 Case background and objectives

In practice, we often need to process a large number of technical files, research papers, product manuals, and so forth. Traditional document reading methods are inefficient, it is difficult to quickly locate key information, and it is even less possible to establish links between knowledge.

This case will be based on another Datawhale manual for measuring PDF files from the Happy-LLM curriculum.`Happy-LLM-0727.pdf`For example, build one<strong>Web application based on Gradio</strong>, display how to build a full interactive learning assistant using RAGTool and MemooryTool.[Link](https://github.com/datawhalechina/happy-llm/releases/download/v1.0.1/Happy-LLM-0727.pdf)Get in.

We want to achieve the following functions:

1. <strong>Smart Document Processing</strong>: Harmonized conversion of PDF to Markdown using MarkItDown, smart block policy based on MarkDown structure, efficient quantification and indexing

2. <strong>Advanced search question and answer</strong>: Multiple Query Extension (MQE) enhances recall rate, assuming document embedding (HyDE) improves search accuracy, smart question and answer in context

3. <strong>Multilevel memory management</strong>Work memory management of current learning tasks and context, scenario memory recording of learning events and search history, semantic memory storage concept knowledge and understanding, sensor memory processing document characteristics and multimodular information

4. <strong>Personalized learning support</strong>• Individualized recommendations based on learning history, memory integration and selective forget-outs, production of learning reports and tracking progress

To provide a clearer picture of the system-wide workflow, figure 8.6 shows the relationship between the five steps and data flow. Five steps form a complete closed loop: step 1 records information after PDF files are processed into the memory system, step 2 retrieves are also recorded into the memory system, step 3 displays the full functionality of the memory system (addition, retrieval, integration, forget), step 4 integrates RAG and Memoory to provide smart paths, and step 5 collects all statistical information to generate learning reports.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-6.png" alt="" width="85%"/>
  <p>Figure 8.6 Five-step implementation process for smart question and answer assistants</p>
</div>

Next, we'll show how to make this Web application happen. The whole application is divided into three core parts:

1. <strong>Core Assistant (PDFLearningAsistant)</strong>: Call logic for sealing RAGTool and MemooryTool
2. <strong>Gradio Web Interface</strong>: provide a user-friendly interface, which can be studied by reference to the illustrative code
3. <strong>Other core functions</strong>: Notes, learning reviews, statistical viewing and report generation

### 8.4.2 Achievement of core assistants

First of all, we're working on the core of the assistant category.`PDFLearningAssistant`It sealed the call logic of RAGTool and MemooryTool.

Initialization of category (1)

```python
class PDFLearningAssistant:
    """Smart Document Query Assistant"""

    def __init__(self, user_id: str = "default_user"):
        """Initializing Learning Assistant

        Args:
            user_id: UserID,Data used to isolate different users
        """
        self.user_id = user_id
        self.session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # Initialise Tool
        self.memory_tool = MemoryTool(user_id=user_id)
        self.rag_tool = RAGTool(rag_namespace=f"pdf_{user_id}")

        # Learning statistics
        self.stats = {
            "session_start": datetime.now(),
            "documents_loaded": 0,
            "questions_asked": 0,
            "concepts_learned": 0
        }

        # Document currently loaded
        self.current_document = None
```

In the process of initialization, we made several key design decisions:

<strong>The Initialization of MemooryTool</strong>_: adopted`user_id`Parameters isolate memory at the user level. Learning memory of different users is completely independent, with each user having its own working memory, scenario memory, semantic memory and sensory memory space.

<strong>Initialization of RAGTool</strong>_: adopted`rag_namespace`Parameters separate the namespace of the knowledge base.`f"pdf_{user_id}"`Each user has its own independent PDF knowledge base as a namespace.

<strong>Session Management</strong>:`session_id`A complete process is being used to track individual learning sessions and facilitate follow-up learning history review and analysis.

<strong>Statistical information</strong>:`stats`The dictionary records key learning indicators for generating learning reports.

(2) Load PDF documents

```python
def load_document(self, pdf_path: str) -> Dict[str, Any]:
    """LoadPDFDocument to Knowledge Base

    Args:
        pdf_path: PDFFile Path

    Returns:
        Dict: OrganisationsuccessandmessageResults
    """
    if not os.path.exists(pdf_path):
        return {"success": False, "message": f"File does not exist: {pdf_path}"}

    start_time = time.time()

    # [RAGTool] Process PDF: MarkItDown Convert Smart Segment Quantification
    result = self.rag_tool.execute(
        "add_document",
        file_path=pdf_path,
        chunk_size=1000,
        chunk_overlap=200
    )

    process_time = time.time() - start_time

    if result.get("success", False):
        self.current_document = os.path.basename(pdf_path)
        self.stats["documents_loaded"] += 1

        # [MemoryTool]
        self.memory_tool.execute(
            "add",
            content=f"Loaded Document{self.current_document}"",
            memory_type="episodic",
            importance=0.9,
            event_type="document_loaded",
            session_id=self.session_id
        )

        return {
            "success": True,
            "message": f"Loaded successful! {process_time:.1f}sec)",
            "document": self.current_document
        }
    else:
        return {
            "success": False,
            "message": f"Loading failed: {result.get('error', 'Unknown error')}"
        }
```

We can complete the PDF by a line of code:

```python
result = self.rag_tool.execute(
    "add_document",
    file_path=pdf_path,
    chunk_size=1000,
    chunk_overlap=200
)
```

This call triggers the full processing of RAGTool (MarkItdown conversion, enhanced processing, smart segment, quantitative storage), which is described in detail in section 8.3. All we need to do is focus on:

- <strong>Operation Type</strong>:`"add_document"` - Add document to knowledge base
- <strong>File Path</strong>:`file_path` - Path to PDF files
- <strong>Segment Arguments</strong>:`chunk_size=1000, chunk_overlap=200` - Control text segments
- <strong>Return Result</strong>: Dictionary containing processing status and statistical information

When the document was loaded successfully, we recorded the scenario memory using the MemoryTool:

```python
self.memory_tool.execute(
    "add",
    content=f"Loaded Document{self.current_document}"",
    memory_type="episodic",
    importance=0.9,
    event_type="document_loaded",
    session_id=self.session_id
)
```

<strong>Why are you remembering things in the picture?</strong> Because it is a specific, time-stamped event, it is appropriate to record it with a scenario.`session_id`Parameters link the event to the current learning session and facilitate follow-up learning.

This memory has laid the foundation for a follow-up personalization service:

- User Ask"What documents have I loaded before?" ~ Retrieving from scenario memory ~
- The system can track user learning and document usage

### 8.4.3 Smart question-and-answer function

When the document is loaded, the user can ask the document. We achieve one.`ask`Methods to address user problems:

```python
def ask(self, question: str, use_advanced_search: bool = True) -> str:
    """Question the document

    Args:
        question: User problems
        use_advanced_search: Whether to use advanced search (%2)MQE + HyDE)

    Returns:
        str: Answer
    """
    if not self.current_document:
        return "Please load the document first!"

    # [MemoryTool] Recording problems to work memory
    self.memory_tool.execute(
        "add",
        content=f"Question: {question}",
        memory_type="working",
        importance=0.6,
        session_id=self.session_id
    )

    # [RAGTool] Use advanced search to get answers
    answer = self.rag_tool.execute(
        "ask",
        question=question,
        limit=5,
        enable_advanced_search=use_advanced_search,
        enable_mqe=use_advanced_search,
        enable_hyde=use_advanced_search
    )

    # [MemoryTool]
    self.memory_tool.execute(
        "add",
        content=f"About'{question}'Learning.",
        memory_type="episodic",
        importance=0.7,
        event_type="qa_interaction",
        session_id=self.session_id
    )

    self.stats["questions_asked"] += 1

    return answer
```

When we call...`self.rag_tool.execute("ask", ...)`At that time, the following advanced search processes were implemented within RAGTool:

1. <strong>Multiple Query Extension (MQE)</strong>:

   ```python
   # Generate diversity queries
   expanded_queries = self._generate_multi_queries(question)
   # For example,"What's a large language models?", may generate:
   # - "What is the definition of the large language models?"
   # - "Please explain the large language models."
   # - "What does llm mean?"
   ```

   MQE generates semantic equivalents but expresses different queries through LLM, understanding user intent from multiple angles and increasing recall rates of 30-50%.

2. <strong>Assume document embedding (HyDE)</strong>:

   - Generate semantic divides between hypothetical answer documents, bridge queries and documents
   - Search using the vector of the hypothetical answer

The internal realization of these advanced search technologies is described in detail in section 8.3.5.

### 8.4.4 Other core functions

In addition to loading documents and smart questions and answers, we need to perform the functions of recording notes, learning reviews, statistical viewing and report generation:

```python
def add_note(self, content: str, concept: Optional[str] = None):
    """Add Learning Notes"""
    self.memory_tool.execute(
        "add",
        content=content,
        memory_type="semantic",
        importance=0.8,
        concept=concept or "general",
        session_id=self.session_id
    )
    self.stats["concepts_learned"] += 1

def recall(self, query: str, limit: int = 5) -> str:
    """Looking back at the learning experience"""
    result = self.memory_tool.execute(
        "search",
        query=query,
        limit=limit
    )
    return result

def get_stats(self) -> Dict[str, Any]:
    """Access to learning statistics"""
    duration = (datetime.now() - self.stats["session_start"]).total_seconds()
    return {
        "Length of Session": f"{duration:.0f}sec",
        "Load Document": self.stats["documents_loaded"],
        "Number of questions asked": self.stats["questions_asked"],
        "Learning notes": self.stats["concepts_learned"],
        "Current Document": self.current_document or "Unmounted"
    }

def generate_report(self, save_to_file: bool = True) -> Dict[str, Any]:
    """Generate learning reports"""
    memory_summary = self.memory_tool.execute("summary", limit=10)
    rag_stats = self.rag_tool.execute("stats")

    duration = (datetime.now() - self.stats["session_start"]).total_seconds()
    report = {
        "session_info": {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "start_time": self.stats["session_start"].isoformat(),
            "duration_seconds": duration
        },
        "learning_metrics": {
            "documents_loaded": self.stats["documents_loaded"],
            "questions_asked": self.stats["questions_asked"],
            "concepts_learned": self.stats["concepts_learned"]
        },
        "memory_summary": memory_summary,
        "rag_status": rag_stats
    }

    if save_to_file:
        report_file = f"learning_report_{self.session_id}.json"
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2, default=str)
        report["report_file"] = report_file

    return report
```

These approaches have achieved, respectively:

- <strong>add_note</strong>: Save learning notes to semantic memory
- <strong>recall</strong>: Retrieving learning from memory systems
- <strong>get_stats</strong>: Get statistical information about the current session
- <strong>generate_report</strong>Generate detailed learning reports and save them as JSON files

### 8.4.5 Presentation of running effects

The next is the display of running effects, as shown in figure 8.7, which requires initializing the assistant after entering the main page, i.e. loading our databases, models, APIs, etc., and then uploading into PDF documents and clicking on the loading document.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-7.png" alt="" width="85%"/>
  <p>Figure 8.7 Question and answer assistant main page</p>
</div>

The first function is smart questions and answers, which will be searchable on the basis of uploaded documents and return to the similarity of reference sources and related information, which is a reflection of RAG tool capabilities, as shown in figure 8.8.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-8.png" alt="" width="85%"/>
  <p>Figure 8.8 Question and answer assistant main page</p>
</div>

The second function is learning notes, which, as shown in figure 8.9, allow for the cross-checking of concepts and the writing of notes, which are used in the context of memory tool, and which will be stored in a database to facilitate statistics and follow-up on learning reports as a whole.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-9.png" alt="" width="85%"/>
  <p>Figure 8.9 Question and answer assistant main page</p>
</div>

Finally, the generation of statistics and reports on the progress of learning, as shown in figure 8.10, will show the number of documents loaded during the use of assistants, the number of questions asked, the number of notes taken, and ultimately the results of our questions and answers and notes returned in one JSON document.

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-10.png" alt="" width="85%"/>
  <p>Figure 8.10 Question and answer assistant main page</p>
</div>

Through this case of question and answer assistant, we showed how to build a complete structure using RAGTool and MemooryTool.<strong>Web-based smart document question and answer system</strong>. The complete code can be`code/chapter8/11_Q&A_Assistant.py`. Post-start access `http://localhost:7860` You can use this smart learning assistant.

Readers are advised to run the case in person, to experience the ability of RAG and Memory and build on it to expand and customize and build smart applications that meet their needs!

## 8.5 Summary of this chapter and outlook

In this chapter, we have succeeded in adding two core competencies to the HelloAgents framework: memory systems and RAG systems.

For readers who wish to learn further and apply the contents of this chapter, we provide the following recommendations:

1. From zero to one, a basic memory module is designed hand in hand and is gradually iterative, adding more complex features to it.

2. To try and assess different embedded models and search strategies in projects in order to find the best solutions for a given task.

3. Application of the acquired memory and RAG system to a real personal project to test and upgrade capabilities in the field.

Progress Exploration

1. Following and studying front-line memory, rag warehouse to learn excellence.
2. Explore the possibility of applying RAG structures to multimodular (text + images) or cross-modular scenarios.
3. Participated in the HelloAgents Open Source project, contributing their ideas and codes

This interdisciplinary thinking will provide a solid foundation for your further development in the field of AI.

Finally, let us sum up the entire knowledge system of this chapter through a thought map, as shown in figure 8.11:

<div align="center">
  <img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/04_%E8%AE%B0%E5%BF%86%E4%B8%93%E9%A2%98/images/8-11.png" alt="" width="85%"/>
  <p>Figure 8.11 Summary of Chapter VIII knowledge of Hello-agents</p>
</div>

This chapter shows the capacity of the HoloAgents Framework Memory System and RAG technology, and we have succeeded in building a real, real-life system."Smart"This structure can easily be extended to other applications such as customer services, technical support, personal assistants, etc.

In the next chapter, we will continue to explore ways to further improve the quality of the dialogue and user experience of agents through context engineering, and please look forward!

## Exercises

> <strong>Hint</strong>Some of the exercises have no standard answers, and the focus is on developing a comprehensive understanding and practical capacity of learners on memory systems and RAG technologies.

1. This chapter describes four types of memory: working memory, scenario memory, semantic memory and sensory memory.

   - In section 8.2.5, each memory type has a unique scoring formula."Time proximity"(0.2 weights) with semantic memory more emphasis"Figure Retrieving"(0.3)?
   - If you want to design one,"Personal Health Management Assistant"How do you combine these four types of memory? Please design specific application scenarios for each type of memory.
   - Work memory automatically cleans out outdated data using the TTL mechanism."Integration"(consolidate) For long-term memory? How can an automatic integration trigger be designed?

2. In the RAG system in section 8.3, we use MarkItDown to convert documents in various formats to Markdown.

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - The current smart segment policy is divided according to Markdown's title level (#, #, ##). If you are dealing with a document with no clear title structure (e.g. novels, legal provisions), how should you optimize the segment strategy? Try to achieve a based approach."Semantic Borders"is the split algorithm.
   - In section 8.3.5, two advanced search strategies are presented for MQE (multi-search extension) and HyDE (assuming that files are embedded). Please select a physical scene (e.g. technical document questions and answers, medical knowledge retrieval), comparing the effects of the three basic search methods, MQE and HyDE, and analysing the respective applicable scenarios.
   - The quality of the RAG system's retrieval depends to a large extent on the selection of embedded models. Compare the three embedded options mentioned in this chapter (API, local Transformer, TF-IDF), assess from the dimensions of accuracy, speed, cost, offline deployment, etc., and give selection recommendations.

3. Memory system"Forgotten."The mechanism is an important design to simulate human awareness. Based on section 8.2.3 of the "MemoryTool", please complete the following extended practice:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - There are currently three forgotten strategies: one based on importance, one based on time, one based on capacity."Smart forget."Strategies, taking into account a combination of factors such as importance, frequency of access, time decline, and using weighting to determine which memory should be forgotten.
   - In a long-run smart system, memory databases may accumulate a lot of data."Memory Archive"Mechanisms: Transfer long-term, but potentially valuable, memories to cold storage and then recover when needed. How should this mechanism be integrated with the four existing types of memory?
   - Thinking: If intelligence needs"Forget it."Is it sufficient to remove certain sensitive information (e.g. user privacy data) from the database alone? How can data be completely removed when vector and graphic databases are used?

4. In Section 8.4."Smart Learning Assistant"In this case, we combine the same thing with the same thing as memorytool and RGtool.

   - In the case.`ask_question()`The methodology uses both RAG search and memory retrieval. Please analyse: Under what circumstances should RAG be preferred? Under what circumstances should Memory be preferred? How should one be designed?"Smart route"Mechanisms to automatically select the most appropriate search method?
   - Current Learning Report (LA)`generate_report()`Please expand this function to design a more intelligent learning report generator: to be able to analyze the learning trajectory of users, identify knowledge blind points, and recommend next learning. What kind of memory and search strategies will this require?
   - Assuming that you will deploy this learning assistant to a multi-user Web service, each user will have an independent memory and knowledge base. Please design a data isolation program: How to isolate data at the user level in Qdrant and Neo4j? How to optimize search performance in a multi-user scenario?

5. The semantic memory uses the Neo4j map database to store knowledge maps.

   - In the semantic memory of section 8.2.5, the system automatically extracts the entity and relationship to construct the knowledge profile. Please analyse: How accurate is this automatic extraction? Under what circumstances may an error be extracted from an entity or relationship? How is a project designed?"Quality assessment of knowledge maps"Mechanisms?
   - An important advantage of knowledge mapping is to support complex relationship reasoning. Please design a search scene that makes full use of Neo4j's chart search capabilities (e.g. multiple jump relationships, path search) to achieve tasks that cannot be retrieved in pure vectors.
   - Compare semantic memories."Vector + Diagram Retrieval"Mixed policy and pure vector search: In what type of query, chart search can lead to significant performance improvements? Please provide examples.

## References

[1] Atkinson, R. C., & Shiffrin, R. M. (1968). Human memory: A proposed system and its control processes. In *Psychology of learning and motivation* (Vol. 2, pp. 89-195). Academic press.
