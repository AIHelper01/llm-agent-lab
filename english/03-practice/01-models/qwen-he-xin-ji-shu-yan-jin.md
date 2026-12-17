<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Qwen%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md -->

# How Qwen models changed

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Qwen%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md)

Start with the task, then compare the model versions that can do it. Check the input types, model size and memory available before choosing a version.

**Discuss**  Which model would you try first on a small machine?

---

> From Qwen, Qwen1.5, Qwen2, Qwen2.5, Qwen3, Qwen3-Next, to Qwen3.5 in 2026, and Code / VL / Omni / Agent

---

# Title I: Main model and technology landscape

## First, look at the landscape: What is Qwen solving?

Qwen features different from DeepSeek, Kimi, GLM:

> **Qwen has been a model family from the beginning of the parallel development of the General Base + Specialized Model + Multimodular + Agent Tool Chain.**

So it's not easy to paint:

```text
Qwen → Qwen2 → Qwen3 → Qwen3.5
```

More precisely:

```text
                           Qwen Family
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
    General LLM             Specialized             Multimodal
        │                       │                       │
 Qwen → Qwen2              Math / Coder           VL / Audio
        │                       │                       │
     Qwen2.5                   QwQ                  Qwen2.5-VL
        │                       │                       │
      Qwen3                Qwen3-Coder            Qwen2.5-Omni
        │                                               │
   Qwen3-Next                                      Qwen3-VL
        │                                               │
      Qwen3.5 ◀─────────────────────────────────────────┘
        │
 Native Multimodal Agent
        │
   Qwen Code / CUA
```

---

## II. Qwen Map of core issues

| Core issues | Qwen Technology / Model | One word. |
| --- | --- | --- |
| **How do we do a generic model?** | Qwen → Qwen2 → Qwen2.5 | Data, model size, training formula continuity Scaling |
| **KV Cache, how?** | Qwen2 GQA | Multiple Q Head Sharing KV Head |
| **How does the context expand?** | Qwen2.5-Turbo → Qwen3-Next → Qwen3.5 | 1M, Hybrid Attention, Linear Attention |
| **How do you calculate the models?** | Qwen1.5-MoE → Qwen3 MoE → Qwen3-Next | Moe's getting thinner. |
| **Reasoning?** | QwQ → Qwen3 | Thinking + Non-thinking Unified |
| **How do you control the reasoning budget?** | Qwen3 | Thinking Budget |
| **Attention, how do you count further?** | Qwen3-Next / Qwen3.5 | Gated DeltaNet + Gated Attention Hybrid |
| **How much faster can it be?** | Qwen3-Next | Multi-Token Prediction |
| **How do we unify the polymorphics?** | Qwen-VL → Qwen2.5-Omni → Qwen3.5 | Vision → Audio/Video → Native Multimodal |
| **How does the visual preserve the original resolution?** | Qwen2-VL / Qwen2.5-VL | Naive Dynamic Resolution |
| **How do you model video time?** | MRoPE / TMRoPE | Harmonizing space and time location codes |
| **- How's the code going to go, Agent?** | Qwen3-Coder | Agentic Coding |
| **How do we operate the computer?** | Qwen-CUA | Screenshot → Mouse / Keyboard Native Computer Use |
| **How to form the Agent tool chain?** | Qwen Code | Skills, Sub-agent, Agent Team, Review |

---

# Title II: The General Language Model Main Line

# Qwen: Model family starting point

## 3.1 Technical report

**Qwen Technical Report**

https://arxiv.org/abs/2309.16609

Qwen, the first generation has formed:

```text
Base Model
   │
   ├─ Qwen
   └─ Qwen-Chat
```

Of which:

```text
Qwen
Pre-training
Next Token Prediction

Qwen-Chat
SFT
+
RLHF
```

The following are some of the most important examples:

```text
Code-Qwen
Math-Qwen
Qwen-VL
Qwen-Audio
```

So Qwen was not a model, but:

> **Foundation Model Family.**

---

# IV. Qwen1.5: Engineering ecology and MoE mature

Qwen1.5 was released in early 2024.

Model coverage:

```text
0.5B
1.8B
4B
7B
14B
32B
72B
110B
+
MoE
```

One of the great significance of this generation is that:

> **Model code formally enters the Hugging Face Transformers main line and no longer relies on trust_remote_code.**

The following are also available:

```text
GPTQ
AWQ
GGUF
```

, etc.

One sentence:

> **Qwen1.5: Model capabilities continue to expand, while deployment and development experiences become mature open-source ecology.**

---

# V. Qwen2: GQA + Stronger Multilingualism

## 5.1 Technical report

**Qwen2 Technical Report**

https://arxiv.org/abs/2407.10671

Qwen2 model size:

```text
0.5B → 72B
Dense
+
MoE
```

Supported by:

```text
30 Languages
```

---

## 5.2 GQA

Qwen2 A structural change worth speaking of is:

# GQA

**Grouped Query Attention**

MHA:

```text
Q1 → K1 V1
Q2 → K2 V2
Q3 → K3 V3
...
```

GQA:

```text
Q1 ─┐
Q2 ─┼→ K1 V1

Q3 ─┐
Q4 ─┼→ K2 V2
```

Namely:

> **Several Query Head groups share KV Head.**

Role:

```text
KV Heads ↓
   ↓
KV Cache ↓
   ↓
Memory Bandwidth ↓
   ↓
Decode Efficiency ↑
```

One sentence:

> **GQA: Save KV but retain the ability to express more Query Head.**

---

# VI. Qwen2.5: from 7T to 18T Tokens

## 6.1 Technical report

**Qwen2.5 Technical Report**

https://arxiv.org/abs/2412.15115

The core of Qwen2.5 is not a radical Attention restructuring.

It is:

# Data + Post-training Scaling

Pre-training data:

```text
Qwen2
Approximately 7T Tokens
    ↓
Qwen2.5
Approximately 18T Tokens
```

Post-training:

```text
> 1M SFT Samples
+
Multi-stage RL
```

Focus up:

```text
Knowledge
Reasoning
Math
Coding
Instruction Following
Long-form Generation
Structured Data
```

One sentence:

> **Qwen2.5: The data and post-training of the traditional Transformer route are strong first.**

---

# VII. Qwen2.5-Turbo: 1M Context Explore

Qwen2.5-Turbo expands the context to:

# 1M Tokens

This phase indicates that Qwen has already begun entering Million-token Context.

But the government has also made it clear:

> " Can enter 1M " does not mean that all real long sequence tasks have been resolved.

There are still:

```text
Long-context Stability
+
Inference Cost
+
Long-sequence Alignment
```

Questions and questions.

This is also a follow-up:

```text
Qwen3-Next
   ↓
Qwen3.5
```

Re-engineered the ambush of the Attention Architecure.

---

# Part Three: Reasoning Evolution

# VIII. QwQ: Special Resson Model

QwQ is the branch of the reasoning model of Qwen.

Representative model:

# QwQ-32B

Official technical articles:

**QwQ-32B: Embracing the Power of Reinforcement Learning**

https://qwenlm.github.io/blog/qwq-32b/

Core ideas:

```text
Base Model
    ↓
Reinforcement Learning
    ↓
Long Reasoning
    ↓
Math / Coding / Planning
```

The meaning of QwQ is:

> **Qwen started to expand its core competencies with Test-time Reasoning and RL alone.**

But at this point:

```text
Normal Chat Model
and
Reasoning Model
```

It's still relatively separate.

---

# IX. Qwen3: formal harmonization of Thinking and Non-Thinking

## 9.1 Technical report

**Qwen3 Technical Report**

https://arxiv.org/abs/2505.09388

Qwen3 One of the greatest power innovations:

# Hybrid Thinking

A model also supports:

```text
Thinking Mode
+
Non-thinking Mode
```

Traditional:

```text
Chat Model
Quick answer.

Reasoning Model
He's in charge of deep thinking.
```

Qwen3:

```text
                    Qwen3
                      │
            ┌─────────┴─────────┐
            │                   │
        Thinking            Non-thinking
            │                   │
      Complex Task           Simple Task
```

One sentence:

> **Qwen3: The switch between Chat Model and Reasing Model is no longer needed.**

---

# X. Shining Budget

Qwen3 adds:

# Thinking Budget

Namely:

> **Users can control how much reasoning the model is willing to take.**

Conceptually:

```text
Simple Task
   ↓
Small Thinking Budget
   ↓
Fast Response

Complex Task
   ↓
Large Thinking Budget
   ↓
Deep Reasoning
```

This means that the ability to reason begins:

```text
Think / Don't Think
```

And it's gonna be:

```text
How Much to Think
```

One sentence:

> **Thinking Budget: Turning reasoning itself into a deployable resource.**

---

# Pre-training Scaling from Qwen3

Qwen3 Data further expands:

```text
Qwen2
Approximately 7T

↓

Qwen2.5
Approximately 18T

↓

Qwen3
Approximately 36T
```

Language / dialect:

```text
Qwen2.5
Approximately 29

↓

Qwen3
119
```

Pre-training for Qwen3 is roughly:

```text
Stage 1
General Pre-training
>30T Tokens
4K Context

↓

Stage 2
Knowledge-intensive
STEM / Coding / Reasoning
Approximately 5T

↓

Stage 3
Long-context
32K
```

One sentence:

> **Qwen3: The amount of data continues to double, while increasing the proportion of STEM, Coding, Reasoning data.**

---

# XII. Qwen3: Dense + MoE Double Route

Qwen3 also provides:

```text
Dense Models
+
MoE Models
```

Typical:

| Model | Total parameters | Activate Parameters | Structure |
| --- | ---: | ---: | --- |
| Qwen3-32B | 32B | 32B | Dense |
| Qwen3-30B-A3B | 30B | 3B | MoE |
| Qwen3-235B-A22B | 235B | 22B | MoE |

MoE:

```text
Token
  ↓
Router
  ↓
128 Experts
  ↓
Activate 8
```

One sentence:

> **Qwen3: Use MoE to decompose model capacity with each Token calculation.**

---

# Title four: Qwen3-Next - The architecture really started to re-create

# XIII. Qwen3-Next: Towards Ultime Trading & Inference Efficacy

Official technical articles:

**Qwen3-Next: Towards Ultimate Training & Inference Efficiency**

https://qwen.ai/blog?id=qwen3-next

Qwen3-Next is the most critical architecture precursor to understand Qwen3.5.

It was introduced, inter alia:

```text
Hybrid Attention
+
Ultra-Sparse MoE
+
Training Stability Designs
+
MTP
```

Representative model:

```text
Qwen3-Next-80B-A3B
```

Namely:

```text
80B Total
3B Active
```

---

# XIV. Hybrid Attention: Linear Attention + Standard Attention

Qwen3-Next no longer allows all layers to use traditional Attention.

It's about introducing:

# Gated DeltaNet

belongs to the Linear / Recurent Actment route.

Concept:

```text
Token 1
   ↓
State
   ↓
Token 2
   ↓
Update State
   ↓
Token 3
   ↓
Update State
```

Historical information is written to a fixed state, instead of the complete KV being kept on an ongoing basis on all layers.

But pure Linear Attention exists:

> **There was limited capacity to access exact details long ago.**

So Qwen3-Next uses Hybrid:

```text
Gated DeltaNet
Gated DeltaNet
Gated DeltaNet
Gated Attention
Gated DeltaNet
...
```

One sentence:

> **Most layers of efficient "Record", a small number of traditional Attention layers are responsible for accurate "seek."**

---

# 15. Ultra-Sparse MoE

Qwen3:

```text
128 Experts
Activate 8
```

Qwen3-Next:

```text
512 Experts
10 Routed
+
1 Shared
```

Representative model:

```text
80B Total
3B Active
```

Activate ratio around:

```text
3.7%
```

So:

> **Qwen3-Next put MoE on a much more thinner footing.**

One sentence:

> **There are more experts, but every Token still uses only a few.**

---

# XVI. Trading Stability

The high-spectrum MoE + Linear Attention raises new training stability issues.

Qwen3-Next introduces:

```text
Attention Output Gating
+
Zero-Centered RMSNorm
+
Router Initialization Normalization
```

For mitigation:

```text
Attention Sink
Massive Activation
Norm Weight Growth
Router Bias
```

One sentence:

> **Qwen3-Next: The structure is more radical, so it goes directly into the architecture with stability design.**

---

# XVII. MTP: Multi-Token Production

Qwen3-Next introduces:

# Multi-Token Prediction

Traditional:

```text
Token t
  ↓
Predict t+1
```

MTP:

```text
Token t
  ↓
Predict
t+1
t+2
t+3
...
```

Role:

```text
Training Signal ↑
+
Speculative Decoding
+
Decode Speed ↑
```

One sentence:

> **MTP: Training predicts more of the future, Token, and deductions as Draft of Spectural Decoding.**

---

# XVIII. Efficiency implications of Qwen3-Next

In official experiments:

```text
Qwen3-Next-80B-A3B
```

Only about 3B parameters are activated.

Qwen3-32B:

```text
4K Context
Prefill ~7× throughput

>32K
Prefill / Decode
>10× throughput
```

And training costs have been significantly reduced.

So:

> **Qwen3-Next is Qwen's key node from "Traditional Transformer Scaling" to "Architecure Efficacy Scaling".**

---

---

# Qwen3.5  ⁇  Qwen3.8: Hybrid Architecure becomes the backbone

# XIX. Qwen3.5: Qwen3-Next structure formally enters the main model

The role of Qwen3-Next is critical:

```text
Qwen3
Traditional Transformer / GQA + MoE
        ↓
Qwen3-Next
Architectural Experiments and Validation
        ↓
Qwen3.5
Hybrid Architecture Enter the main model series officially.
```

Qwen, in a follow-up to the Qwen3.8-Flash-Next statement, clearly recalled that:

> Qwen3-Next introduced **Gated DeltaNet + Gated Attention** Hybrid Design, subsequently used in Qwen3.5, Qwen3.6, Qwen 3.7 and Qwen 3.8 series.

Therefore, it is understood that the core of Qwen in 2026 should not be viewed only by model numbers, but rather by this architecture main line:

```text
GQA
 ↓
Gated DeltaNet
+
Gated Attention
 ↓
Hybrid Attention
 ↓
Qwen3.5 / 3.6 / 3.7 / 3.8
```

One sentence:

> **Qwen3-Next is the architecture test site, Qwen3.5, followed by the size of the Hybrid Architecture.**

---

# XX, Qwen3.6: Actic Coding and Multimodules continue to enhance

Qwen3.6 continues the Qwen3.5 Hybrid Architecture and continues to strengthen:

```text
Coding
+
Agent
+
Multimodal Reasoning
```

The representative open model includes:

```text
Qwen3.6-35B-A3B
Qwen3.6-27B
```

Of these, Qwen 3.6-27B is Dense 27B multi-modular model.

This phase is very noteworthy:

> **Model evolution has not merely continued to add parameters, but has reinforced the Agenic Coding at different parameters scales.**

So Qwen3.6 is more suitable for:

```text
Architecture Continuation
        +
Post-training / Agent Capability Scaling
```

This line understands.

---

# XXI. Qwen3.7: Relaying Hybrid Architecure

The Qwen official in the Qwen3.8-Flash-Next framework notes clearly states:

```text
Qwen3.5
Qwen3.6
Qwen3.7
Qwen3.8
```

Included in Qwen3-Next's introduction:

```text
Gated DeltaNet
+
Gated Attention
```

Follow-up model series for Hybrid Design.

Therefore, Qwen 3.7 does not need to create a new Attention generation by humans in this Core Algorithm Evolution document.

The more appropriate positioning is:

> **Qwen3.5  ⁇  3.8 Continuing Scaling and empowerment of the same generation Hybrid Architecure.**

---

# XXII. Qwen 3.8:2026 The latest master model generation

To Qwen 3.8, Qwen has developed many models of size and positioning.

Public information includes:

```text
Qwen3.8-Max
2.4T-scale flagship

Qwen3.8-27B
Dense model

Qwen3.8-Flash-Next
New Architecture Preview
```

A special distinction needs to be made:

```text
Qwen3.8
= Current Model Generation

Qwen3.8-Flash-Next
= A new architecture test model
  Synchronising folder Qwen4 Architecture
```

Therefore, it cannot be written that:

```text
Qwen3.8
 ↓
Qwen4 Published
```

More precisely:

```text
Qwen3.8
   │
   └──────────────┐
                  ▼
        Qwen3.8-Flash-Next
                  │
          Architecture Preview
                  │
                  ▼
               Qwen4
             (future master model)
```

---

# Title 6: Qwen3.8-Flash-Next-Qwen4 Architecture Preview

# Twenty-three, why is Qwen 3.8-Flash-Next particularly important?

Published:

```text
2026-08-26
```

Official location:

> **Qwen3.8-Flash-Next is a Multimedia MoE Model, also the Earth Preview of the structure used by Qwen4.**

It's very similar to the previous generation:

```text
Qwen3-Next
    ↓
Preview Qwen3.5 Structure

Qwen3.8-Flash-Next
    ↓
Preview Qwen4 Structure
```

So Qwen 3.8-Flash-Next is even more important in technical courses than Benchmark, which is a simple comparison of Qwen 3.8.

Because it answers:

> **What about the infrastructure of the next generation, Qwen?**

---

# XXIV. Upgrading of the four core structures

Qwen3.8-Flash-Next has officially summarized the changes in four articles:

| Dimensions | Core technology | Main objectives |
| --- | --- | --- |
| **Attention** | **GDN + QSA** | Low-calculation context while keeping precise search |
| **Residual** | **Gated Residual(GR)** | Enhancing the stability of cross-layer information flows and training |
| **Embedding** | **N-gram Embedding** | Increased model capacity with low costing |
| **Optimization** | **Muon** | Improved supermodel efficiency and stability |

These four articles correspond to:

```text
Token How do we communicate?
→ GDN + QSA

Layer How do we communicate?
→ Gated Residual

How do we keep building up the model capacity?
→ N-gram Embedding

How do you train a model like this?
→ Muon
```

---

# XXV. Attention: GDN + QSA

This is the most valuable line of the latest Qwen architecture.

## 25.1 GNN: Condensed history

GDN:

# Gated DeltaNet

The core idea remains:

```text
History Token
   ↓
Updates on an ongoing basis
   ↓
Compact State
```

And not every layer does the whole history.

It can be understood that:

> **Compresses a large amount of historical information into a state of continuous updating.**

Advantages:

```text
Long Sequence
     ↓
Attention Cost ↓
KV / Memory Pressure ↓
```

But the problem is clear:

> Compression is appropriate for "collecting the whole", but it is not necessarily good at finding some old-time detail precisely.

Part II is therefore required:

# QSA

---

## 25.2 QSA:Qwen Sparse Attention

QSA:

# Qwen Sparse Attention

Core processes:

```text
Long Context
     ↓
Micro-block
     ↓
Compressed Lightweight Indexer
     ↓
Importance Selection
     ↓
Relevant Context
     ↓
Sparse Attention
```

With Dense Attention:

```text
Query
 ↓
Look at all the history. Token
```

Compared to, QSA:

```text
Query
 ↓
Let's go through the light. Indexer Get to the point.
 ↓
Only important. Context Do it. Attention
```

One sentence:

> **QSA: First, use cheap Indexer to find important context, then use expensive Attention in a really worthwhile place.**

---

# Twenty-six. Why would GDN and QSA use it together?

The two issues are different.

| Technology | Main roles | Intuitive understanding. |
| --- | --- | --- |
| **GDN** | Compress History | "Record the past" into State |
| **QSA** | Accurate Search | "Look for focus" from a long history. |
| **GDN + QSA** | Hybrid Long Context | It's both efficient and accurate. |

Therefore:

```text
                 Long Context
                      │
          ┌───────────┴───────────┐
          │                       │
         GDN                     QSA
          │                       │
   Compress History        Select Context
          │                       │
     Efficient“Remember”                 Exact“Find.”
          │                       │
          └───────────┬───────────┘
                      ▼
               Hybrid Attention
```

One sentence:

> **GNN for "Record", QSA for "Find."**

---

# What does QSA have to do with DSA?

At the ideological level, both belong to:

```text
Sparse Attention
```

It's all over:

> **There's no need in the context for every Query to look at all history token.**

However, realization cannot be simply written as "QSA = DSA".

It can be distinguished as follows:

| Technology | Model Route | Select the particle size/ mechanism | Core objectives |
| --- | --- | --- | --- |
| **DSA** | DeepSeek / GLM Route | Indexer → Top-K Relevant Tokens | Token Sparse Attention |
| **QSA** | Qwen3.8-Flash-Next | Compressed Indexer → Micro-block Selection | Lower |

One sentence:

```text
DSA
It's important. Token

QSA
Compress index, press Micro-block It's important. Context
```

---

# XXVIII. RERESIDUAL: GATED RESIDUAL (GR)

Traditionsformer:

```text
x
│
├──────────────┐
│              ▼
│          Attention
│              │
└────── + ◀────┘
       ↓
      x'
```

The core is:

# Residual Connection

But as the model gets deeper and deeper:

```text
Layer 1
 ↓
Layer 2
 ↓
...
 ↓
Layer N
```

The trans-layered stream of information has also become a Scaling problem.

Qwen3.8-Flash-Next introduces:

# Gated Residual(GR)

Officially described:

```text
Residual Stream
      ↓
Widen to 4 Branches
      ↓
Dynamic Gate
      ↓
Control Read / Write
```

Namely:

> **Expands Resicual Stream into four branches and controls the reading and writing of information through data-related dynamics.**

Role:

```text
Cross-layer Information Flow ↑
Training Stability ↑
```

One sentence:

> **Attention solves how Token communicates, G.R. solves how information between Layer flows better.**

---

# Twenty-nine, Embeding: N-gram Embeding

Qwen3.8-Flash-Next is another interesting change:

# N-gram Embedding

Token Embeding:

```text
Token
 ↓
Embedding Table
 ↓
Vector
```

N-gram Embedding:

```text
Local Context
Token_{t-n} ... Token_t
        ↓
N-gram Address
        ↓
Lookup Table
        ↓
Additional Representation
```

Its key value is not complex calculations, but rather:

> **Increase model capacity through the Lookup Memoory.**

The official scale of the model:

```text
Main Model
125B

+

N-gram Embedding
51B

=

Large Capacity
```

But every Token activates:

```text
6B Parameters
```

And N-gram Embeding can:

```text
Offload to Host Memory
        +
Asynchronous Prefetch
        +
Overlap with Model Compute
```

One sentence:

> **N-gram Embeding: The model capacity is expanded using a "checklist" rather than a large matrix.**

---

# XXX. Optimization: Muon

Qwen3.8-Flash-Next used:

# Muon Optimizer

But here's the thing:

> **Muon is not an original Qwen.**

Qwen's focus on Muon in the new architecture has been optimized:

```text
Orthogonalization Accuracy
+
Muon / AdamW Parameter Assignment
+
Fused Parameter Splitting
+
Architecture-specific Scaling Law
```

Therefore, it cannot be simplistic:

```text
AdamW
 ↓
Muon
```

More precisely:

```text
Different Parameter Types
        │
        ├─ Muon
        │
        └─ AdamW
```

One sentence:

> **Qwen divides Muon from AdamW and re-formulates Scaling Law for the new architecture.**

---

# XXXI. Qwen3.8-Flash-Next model specifications

| Item | Qwen3.8-Flash-Next |
| --- | --- |
| Model Type | Multimodal MoE |
| Main Model Parameters | **125B** |
| N-gram Embedding Parameters | **51B** |
| Activated Parameters / Token | **6B** |
| Native Context | **262,144 Tokens** |
| Extended Context | **1,000,000 Tokens with YaRN** |
| Attention | **GDN + QSA** |
| Residual | **Gated Residual** |
| Embedding | **N-gram Embedding** |
| Optimizer | **Muon + AdamW Division of Labour** |
| The next generation means something. | **Qwen4 Architecture Early Preview** |

Note:

> 51B N-gram Embeding parameters are not entered by the regular per-token Matrix Multiplication Budget through the Lookup access.

---

# XXXII. TRAINING AND EFFECTIVENESS

Official comparison Qwen3.7-Plus:

```text
Qwen3.7-Plus
397B Total
17B Active

vs

Qwen3.8-Flash-Next
125B Main
+ 51B N-gram
6B Active
```

Official reports:

> The training cost for Qwen3.8-Flash-Next is approximately Qwen3.7-Plus **1/9**, also perform better on Coding and Office Tasks.

This reflects Qwen's new Scaling idea:

```text
Previously:
Parameter Count ↑
Compute ↑

Now:
Architecture Efficiency ↑
Sparse Compute ↑
Lookup Memory ↑
Active Parameters ↓
```

One sentence:

> **Instead of seeking "more models", it is seeking "more capacity, less activation, more training".**

---

# Title VII: Qwen Attention Full Evolution

# XXXIII. From MHA to GDDN+QSA

```text
Qwen
MHA
 │
 ▼
Qwen2
GQA
 │
 │ Multiple Q Share KV
 │ Save
 ▼
Qwen2.5
GQA + Long Context
 │
 ▼
Qwen3
GQA / MoE
 │
 ▼
Qwen3-Next
Gated DeltaNet
+
Gated Attention
 │
 │ Linear + Dense Hybrid
 ▼
Qwen3.5 / 3.6 / 3.7 / 3.8
Hybrid Architecture
 │
 ▼
Qwen3.8-Flash-Next
GDN
+
QSA
 │
 │ Linear + Sparse Hybrid
 ▼
Qwen4 Architecture Preview
```

Core changes can be compressed to:

```text
MHA
All heads stand alone. KV

↓

GQA
Share KV
Solve“Save”

↓

GDN
Compress History State
Solve“How do long sequences work?”

↓

Gated Attention
Small Dense / Precise Attention
Solve“How exactly?”

↓

QSA
Sparse Context Selection
Solve“The exact search doesn't depend on everything.”
```

---

# XXXIV. Qwen Long Context Route

| Phase | Core technology | Focus |
| --- | --- | --- |
| Qwen / Qwen1.5 | MHA / Context Extension | Basic context |
| Qwen2 | GQA | KV Cache |
| Qwen2.5 | Long Context Scaling | 128K / Million-token Exploration |
| Qwen3 | GQA + Better Training | Reasoning + Long Context |
| Qwen3-Next | GDN + Gated Attention | Linear + Dense Hybrid |
| Qwen3.5–3.8 | Hybrid Architecture | Structure scale |
| Qwen3.8-Flash-Next | **GDN + QSA** | **Linear + Sparse Hybrid** |
| Qwen4 | **Not yet officially published** | Full family of future models using the new architecture |

---

# Title VIII: MoE / Capability Scaling

# XXXV. MoE route

```text
Qwen1.5
MoE Exploration
    ↓
Qwen2
Dense + MoE
    ↓
Qwen3
235B-A22B
30B-A3B
    ↓
Qwen3-Next
80B-A3B
Ultra-Sparse MoE
    ↓
Qwen3.5+
Hybrid Attention + Sparse MoE
    ↓
Qwen3.8-Flash-Next
125B Main
6B Active
+
51B N-gram Lookup Capacity
```

The biggest changes in this phase are:

> **Model capacity is no longer only from Transformer Parameter.**

_Other Organiser

```text
Compute Parameters
      +
Sparse Experts
      +
Lookup Memory
```

Three sources of capacity.

---

# Thirty-six, Capital Scaling, new ideas.

| Route | Volume Increase Mode | Costing |
| --- | --- | --- |
| Dense | Add all parameters | High |
| MoE | Add Experts, only a small amount activated | Medium and Low |
| N-gram Embedding | Add Lookup Table | Low Additional Matrix Calculator |

So:

```text
Dense Scaling
     ↓
Sparse MoE Scaling
     ↓
MoE + Lookup Memory Scaling
```

It could be an important context for understanding Qwen4.

---

# Title IX: Deep Scaling

# Thirty-seven, where should I put it?

Do not put the GR in the Attention chapter after it's over.

It actually belongs to another Scaling line:

# Depth Scaling

```text
Sequence Scaling
Token More and more.
    ↓
GDN + QSA

Model Capacity Scaling
There's more and more parameters.
    ↓
MoE + N-gram Embedding

Depth Scaling
The network is getting deeper and deeper.
    ↓
Gated Residual
```

The best thing to say about course memory:

> **Attention solves how Token communicates, Residual solves how Layer communicates.**

---

# Title 10: Trading Scaling

# XXVIII. Division of labour from AdamW to Muon + AdamW

Qwen's training technique is not simple:

```text
AdamW → Muon
```

It should be understood as:

```text
Large Model Parameters
        │
        ├─ Suitable Matrices
        │       ↓
        │     Muon
        │
        └─ Other Parameters
                ↓
              AdamW
```

Qwen3.8-Flash-Next further addresses:

```text
Orthogonalization
Parameter Assignment
Fused Matrix Splitting
Scaling Law
```

Make joint optimization.

This reflects:

> **Optimizer also started with Architecture Co-désign.**

---

# Title XI: Reassoning / Multimedia / Agent

# 39, Reasoning

```text
Qwen2.5
Strong General Model
    ↓
QwQ
Dedicated RL Reasoning
    ↓
Qwen3
Thinking + Non-thinking
    ↓
Thinking Budget
    ↓
Qwen3.5+
Multimodal Thinking
    ↓
Qwen3.8
Agentic Reasoning
```

---

# 40, polymorphic

```text
Qwen-VL
Image + Text
    ↓
Qwen2-VL
Dynamic Resolution + MRoPE
    ↓
Qwen2.5-VL
Visual Agent
    ↓
Qwen2.5-Omni
Thinker-Talker
    ↓
Qwen3-VL
Long Multimodal Context
    ↓
Qwen3.5+
Native Multimodal
    ↓
Qwen3.8-Flash-Next
Multimodal MoE
```

---

# Agent / Coding

```text
Qwen-Chat
Tool Use
   ↓
Qwen2.5
Better Tool Calling
   ↓
Qwen3
Agent Capability
   ↓
Qwen3-Coder
Agentic Coding
   ↓
Qwen Code
Agent Harness
   ↓
Qwen3.6 / 3.8
Agentic Coding Scaling
   ↓
Computer Use / Multimodal Agent
```

---

# Part XII: The latest complete technology tree

# 42, Qwen complete technology tree

```text
                                  Qwen
                                   │
                             Foundation Model
                                   │
                                   ▼
                               Qwen1.5
                                   │
                         Ecosystem + MoE
                                   │
                                   ▼
                                Qwen2
                                   │
                                  GQA
                              "Save KV"
                                   │
                                   ▼
                               Qwen2.5
                                   │
                         Data + Post-training
                                   │
                  ┌────────────────┼────────────────┐
                  │                │                │
                 QwQ            Qwen-VL          Coder
                  │                │                │
             RL Reasoning     Multimodal       Coding
                  │                │                │
                  └────────────────┼────────────────┘
                                   ▼
                                Qwen3
                                   │
                     Thinking + Non-thinking
                         Thinking Budget
                                   │
                                   ▼
                             Qwen3-Next
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                    │
       Gated DeltaNet        Gated Attention       Ultra-Sparse MoE
              │                    │                    │
              └────────────────────┼────────────────────┘
                                   │
                                  MTP
                                   │
                                   ▼
                       Qwen3.5 → 3.6 → 3.7 → 3.8
                                   │
                         Hybrid Architecture
                                   │
                                   ▼
                         Qwen3.8-Flash-Next
                                   │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
    Attention                  Residual                   Capacity
        │                          │                          │
   GDN + QSA              Gated Residual            N-gram Embedding
 Linear + Sparse           4 Branches                Lookup Memory
        │                          │                          │
        └──────────────────────────┼──────────────────────────┘
                                   │
                                  Muon
                                   │
                                   ▼
                       Qwen4 Architecture Preview
                                   │
                          (Complete Qwen4 Not yet published)
```

---

# Title XIII: Recapitulation by competency

# XLIII. CAPACITY MISSITION

| Capacity | Qwen Technology | One word. |
| --- | --- | --- |
| **It's big.** | Sparse MoE | Large total capacity, low activation. |
| **Further expansion** | N-gram Embedding | Increased capacity with checklists |
| **I can save it.** | GQA | MultiQ Shared KV |
| **Look away.** | GDN + QSA + YaRN | Native 262K, scalable 1M |
| **Efficient memory** | GDN | History Pressure |
| **Exactly looking for history.** | QSA | Micro-block Sparse Selection |
| **It's steady.** | Gated Residual | Branch 4 + Dynamic Gate |
| **/ Stable** | Muon + AdamW | Optimizer and architecture |
| **Spit it out fast.** | MTP | Multi Token Protection |
| **It's a theory.** | QwQ → Qwen3 | RL → Unified Thinking |
| **Controlling Thinking Costs** | Thinking Budget | How long do you think it's gonna take? |
| **I can read the modulations.** | Qwen-VL / Omni | Image / Video / Audio |
| **It's a project code.** | Qwen3-Coder / Qwen3.6+ | Agentic Coding |
| **I do things.** | Qwen Code / Agent | Tool + Environment |
| **Next Generation Structure** | Qwen3.8-Flash-Next | Qwen4 Early Preview |

---

# IV. Summary of key technical sentences

## GQA

> **Multiple Query Head shared KV, core of which is "reduced".**

## Gated DeltaNet

> **Keep the long history compressed into a fixed state, with "efficient memory" at its core.**

## QSA

> **Indexer press Micro-block to select the key subject, the core is "lowly looked but well found."**

## GDN + QSA

> **GDN is in charge of writing, QSA is in charge of finding.**

## Gated Residual

> **Expands Resicual Stream into multiple branches, using dynamic Gate to control cross-layer reading and writing.**

## N-gram Embedding

> **Increase model capacity through the Lookup Memoory instead of turning all capacity into matrix calculations.**

## Muon

> **Division of labour with AdamW and re-optimization of the new architecture, parameters and Scaling Law.**

## Qwen3-Next

> **Qwen moves from traditional Transformer Scaling to the key node of Hybrid Attention + Ultra-Sparse MoE.**

## Qwen3.8-Flash-Next

> **Go further from Linear + Dense Hybrid to Linear + Sparse Hybrid and preview the Qwen4 architecture.**

---

# Fourteenth: Key papers / Index of official information

# IV. MAIN MODEL AND STRUCTURE

| Time | Model / Technology | Information | Core technology |
| --- | --- | --- | --- |
| 2023 | Qwen | https://arxiv.org/abs/2309.16609 | Foundation Model Family |
| 2024 | Qwen2 | https://arxiv.org/abs/2407.10671 | GQA, Multilingual |
| 2024 | Qwen2.5 | https://arxiv.org/abs/2412.15115 | 18T Tokens, Post-training |
| 2025 | Qwen3 | https://arxiv.org/abs/2505.09388 | Hybrid Thinking, Thinking Budget |
| 2025.09 | Qwen3-Next | https://qwen.ai/blog?id=qwen3-next | GDN + Gated Attention, Ultra-Sparse MoE, MTP |
| 2026.04 | Qwen3.6-27B | https://qwen.ai/blog?id=qwen3.6-27b | Dense Multimodal, Agentic Coding |
| 2026.08 | Qwen3.8-Flash-Next | https://qwen.ai/blog?id=qwen3.8-flash-next | GDN + QSA, GR, N-gram, Muon |
| 2026.08 | Qwen3.8-Flash-Next Repo / Tech Report | https://github.com/QwenLM/Qwen3.8-Flash-Next | Qwen4 Architecture Preview |

---

# 46, Qwen 3.8-Flash-Next four major technological sources

| Technology | Official description of the focus |
| --- | --- |
| **GDN + QSA** | GDN compression history;QSA selects important context with compact light in Micro-block particle size |
| **Gated Residual** | Resic Stream expanded to 4 branch, Dynamic Gate controlled reading and writing |
| **N-gram Embedding** | Local Context scale expansion, with Offload to Host Memoory |
| **Muon** | Optimizing Orthogonalization, Muon/AdamW Division of Labour, Fused Parameter Splitting |

---

# Title XV: Horizontal Comparison with DeepSeek / Kimi / GM

# Forty-seven, 2026 Long context framework route

| Vendor / Model | Core route | One word. |
| --- | --- | --- |
| **DeepSeek** | Compression + Sparse / Hybrid Attention | Compress first, then reduce what needs to be seen. |
| **Kimi** | Recurrent / Linear + Global Attention | Most history is written in state. We need to look all over. |
| **GLM** | DSA + Index Sharing | Sparse Attention + Multilayer Reuse Selection |
| **Qwen3.8-Flash-Next** | **GDN + QSA** | **Efficient Recording History + Sparse** |

From the point of view of teaching, it can be noted that:

```text
DeepSeek
We'll see when it's compressed.

Kimi
Write the status. Find it when you need it.

GLM
It's important. Token,Multi-layer sharing

Qwen
GDN Take care of it.
QSA I'm in charge.
```

---

# 48, four Scaling dimensions of Qwen 's latest architecture

```text
                     Qwen3.8-Flash-Next
                              │
          ┌───────────────────┼───────────────────┐
          │                   │                   │
       Sequence             Depth              Capacity
          │                   │                   │
      GDN + QSA        Gated Residual      Sparse MoE
          │                   │             + N-gram
          │                   │                   │
          └───────────────────┼───────────────────┘
                              │
                         Optimization
                              │
                             Muon
```

It can therefore be summarized as follows:

| Scaling dimensions | Technology |
| --- | --- |
| **Sequence Scaling** | GDN + QSA |
| **Depth Scaling** | Gated Residual |
| **Width / Capacity Scaling** | Sparse MoE + N-gram Embedding |
| **Optimization Scaling** | Muon + AdamW Co-design |

---

# Part XVI: Final summary

The core technology evolution of Qwen can be condensed into seven stages:

```text
Qwen
Foundation Model Family
        ↓
Qwen2
GQA
"Save KV"
        ↓
Qwen2.5
Data + Post-training Scaling
        ↓
QwQ → Qwen3
RL Reasoning
Thinking + Non-thinking
        ↓
Qwen3-Next
GDN + Gated Attention
Ultra-Sparse MoE
MTP
        ↓
Qwen3.5 → 3.6 → 3.7 → 3.8
Hybrid Architecture Scale-up
        ↓
Qwen3.8-Flash-Next
GDN + QSA
Gated Residual
N-gram Embedding
Muon
        ↓
Qwen4 Architecture Preview
```

Finally, it can be summed up in one sentence:

> **Qwen's main line has gradually shifted from early reliance on data, parameters and GQA's tradition Transformer Scaling to Architecture Scaling: Qwen3-Next, building Linear + Dense Hybrid Attention with the Gated Delta Net + Gated Attention, and introducing Queen 3.8-Flash-Next from "Linear + Base" to "Linear + Sparse" by Ultra-Sparse MoE and MTP to enhance cross-level information flows, N-gram Embed to calculate cost capacity, and Muon Optimizing training.**
