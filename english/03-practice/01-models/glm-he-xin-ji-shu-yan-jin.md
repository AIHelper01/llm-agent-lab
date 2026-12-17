<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/GLM%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md -->

# How GLM models changed

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/GLM%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md)

Follow one input from the prompt to the output. Compare what each version can read and how it handles a call to a tool.

**Discuss**  What result would show that a tool actually ran?

---

> From GLM, GLM-130B, ChatGM, GLM-4, to GLM-4.5, GLM-5, GLM-5.2 and the latest GLM-5.3

---

# Title I: Main model and technology landscape

## First, look at the whole picture: What is the problem with the GLM?

GLM has a long evolution. It does not start with ChatGM, but dates back to 2021. **General Language Model(GLM)**.

If only by name, it is easy to get:

```text
ChatGLM
  ↓
ChatGLM2
  ↓
ChatGLM3
  ↓
GLM-4
  ↓
GLM-4.5
  ↓
GLM-5
```

But from a technical point of view, the more precise route is:

```text
GLM Pretraining
      ↓
GLM-130B
Large-scale bilingual pre-training
      ↓
ChatGLM
Dialogue / Command Alignment
      ↓
ChatGLM2 / 3
Context + Tool Use
      ↓
GLM-4
128K / 1M + All Tools
      ↓
GLM-4.5
MoE + ARC
Agentic / Reasoning / Coding
      ↓
GLM-5
DSA + Async RL
      ↓
GLM-5.1
Long-Horizon Agent
      ↓
GLM-5.2
1M + IndexShare + MTP + Long-Horizon RL
      ↓
GLM-5.3
Scaling Post-training
Frontier Coding + Long-Horizon Agent
```

---

## II. GLM Map of core issues

| Core issues | GLM Technology / Model | One word. |
| --- | --- | --- |
| **How does pre-training target fit?** | GLM | Autoregressive Blank Infilling |
| **How do we stabilize the 10 billions?** | GLM-130B | Large-scale bilingual pre-training + stability engineering |
| **How does it become a chat model?** | ChatGLM | Instruction / Dialogue Alignment |
| **How do you support the context?** | ChatGLM2 → GLM-4 → GLM-5.2 | 32K → 128K / 1M → Solid 1M |
| **How do you use the tools?** | ChatGLM3 → GLM-4 All Tools | Function Call → Autonomous Tool Use |
| **How do you calculate the model with big, controlled calculations?** | GLM-4.5 / GLM-5 | MoE |
| **Context Attention** | GLM-5 | DSA |
| **How does 1M Context reduce further costs?** | GLM-5.2 | IndexShare for DSA |
| **How much faster can it be?** | GLM-5.2 | Improved MTP + Speculative Decoding |
| **Ressoning / Coding / Agent?** | GLM-4.5 | ARC Foundation Model |
| **How does RL extend to complex?** | GLM-5 | slime + Asynchronous Agent RL |
| **- How long?** | GLM-5.1 → 5.2 → 5.3 | 8h Execution → 1M Context → Scaling Post-training |
| **How do you deduce a model?** | CogVLM → GLM-4V → GLM-4.1V / 4.5V → GLM-5V | Visual Expert → Scalable Multimodal RL |

---

## Key papers / Timeline for Technical Reports

| Time | Model / Technology | Type | Papers / Technical reports | Core technology |
| --- | --- | --- | --- | --- |
| 2021.03 | **GLM** | Pretraining | *GLM: General Language Model Pretraining with Autoregressive Blank Infilling* | Autoregressive Blank Infilling, 2D Position Encoding |
| 2022.10 | **GLM-130B** | Base-seat model | *GLM-130B: An Open Bilingual Pre-trained Model* | 130B, Bilingual, Training Stability, INT4 |
| 2023 | **ChatGLM / 2 / 3** | Chat / Tool | ChatGLM Family | Dialogue Alignment, Long Context, Tool Use |
| 2024.06 | **GLM-4** | Main Model | *ChatGLM: A Family of Large Language Models from GLM-130B to GLM-4 All Tools* | 10T Tokens, 128K / 1M, All Tools |
| 2025.07 | **GLM-4.1V-Thinking** | Multimodal Reasoning | *GLM-4.1V-Thinking and GLM-4.5V* | Scalable RL, Multimodal Reasoning |
| 2025.08 | **GLM-4.5** | Main Model | *GLM-4.5: Agentic, Reasoning, and Coding Foundation Models* | MoE, 355B / 32B Active, ARC, Hybrid Reasoning |
| 2025.09 | **GLM-4.6** | Main model iterative | Official technical publication | 200K, Coding, Reasoning, Agent |
| 2026.02 | **GLM-5** | Main Model | *GLM-5: from Vibe Coding to Agentic Engineering* | 744B / 40B Active, DSA, slime, Async Agent RL |
| 2026.04 | **GLM-5.1** | Main model iterative | Official technical publication | Long-Horizon Agent, 8h Autonomous Execution |
| 2026.06 | **GLM-5.2** | Main model iterative | Official technical publication | **1M Context, IndexShare, MTP, Long-Horizon RL** |
| 2026.08 | **GLM-5.3** | Recent Master Model | Official technical publication | **Scaling Post-training, Frontier Coding, Long-Horizon Agent** |

---

# Part 2: GLM Foundation Evolution

# IV. GLM: From GPT / BERT dichotomy to unified pre-training

## 4.1 Articles

**GLM: General Language Model Pretraining with Autoregressive Blank Infilling**

https://arxiv.org/abs/2103.10360

Early NLP pre-training is broadly divided into:

```text
BERT
Autoencoding
Good at understanding.

GPT
Autoregressive
It's good at generating.

T5
Encoder-Decoder
I'm good at condition generation.
```

GLM wants to cover it with a unified framework:

```text
NLU
+
Conditional Generation
+
Unconditional Generation
```

Core:

# Autoregressive Blank Infilling

Conceptually:

```text
Original language:

The quick brown fox jumps over the lazy dog.

↓

Dig it out. Span:

The [MASK] fox jumps over [MASK].

↓

Model self-regression generation:

quick brown
+
the lazy dog
```

Unlike normal Masked Language Modeling:

> The GLM does not independently predict each Mask, but produces the covered Span by self-return.

---

## 4.2 2D Positional Encoding

GLM also uses a 2-D location code so that the model also knows:

```text
Here. Span Where's the original?
        +
Span Where is the current internal generation?
```

One sentence:

> **GLM: Harmonize "filling emptys" and "regressive generation".**

This is the real technical starting point for the entire GLM family name.

---

# V. GLM-130B: Expand GLM to a trillion parameters

## 5.1 Articles

**GLM-130B: An Open Bilingual Pre-trained Model**

https://arxiv.org/abs/2210.02414

Model size:

```text
130B Parameters
Chinese + English
```

The GLM-130B means more than "great."

It focuses on:

```text
100B+ Training
     │
     ├─ Loss Spike
     ├─ Divergence
     ├─ Training Stability
     └─ Engineering Efficiency
```

The paper also demonstrated the quantitative capacity of the GM-130B, including INT4 reasoning.

One sentence:

> **GLM-130B: The real expansion of GLM from the pre-training method to the tens of billions/kilogram of base models.**

---

# VI. ChatGM: From Foundation Model to Chat Model

ChatGM further turns the GLM base to:

```text
Foundation Model
       ↓
Instruction Alignment
       ↓
Dialogue Alignment
       ↓
Chat Model
```

Early route:

```text
GLM-130B
   ↓
ChatGLM-6B
   ↓
ChatGLM2
   ↓
ChatGLM3
```

Three stages can be understood simply as:

| Model | Focus |
| --- | --- |
| **ChatGLM** | Chinese / English Dialogue Capacity |
| **ChatGLM2** | Stronger + Longer Context |
| **ChatGLM3** | Tool Use / Function Call / Agent Capability |

---

# VII. GLM-4: From Chat to All Tools

## 7.1 Technical report

**ChatGLM: A Family of Large Language Models from GLM-130B to GLM-4 All Tools**

https://arxiv.org/abs/2406.12793

The GLM-4 series has reached approximately the following levels of pre-training:

```text
10T Tokens
```

and covers:

```text
Chinese
English
+
24 Languages
```

Contextual entry:

```text
128K
+
1M Variant
```

---

## 7.2 GLM-4 All Tools

GLM-4 is a very important change:

> The model begins to determine when and what tools to use.

Tools include:

```text
Web Browser
Python Interpreter
Text-to-Image
User-defined Functions
```

Route:

```text
ChatGLM
I can talk.
   ↓
ChatGLM3
Yes. Function Call
   ↓
GLM-4 All Tools
Select tools on your own.
```

One sentence:

> **GLM-4: From "will answer" to "will call on tools to accomplish your mission".**

---

# Title III: ARC-Agenda, Ressoning, Coding

# VIII. GLM-4.5: ARC Foundation Model

## 8.1 Articles

**GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models**

https://arxiv.org/abs/2508.06471

GLM-4.5 is an important watershed in the GLM technology route.

It combines three capacities:

# ARC

```text
A = Agentic
R = Reasoning
C = Coding
```

Namely:

```text
                    GLM-4.5
                       │
          ┌────────────┼────────────┐
          │            │            │
       Agentic      Reasoning      Coding
```

---

## 8.2 MoE of GM-4.5

GLM-4.5:

```text
355B Total Parameters
32B Active Parameters
```

Also:

```text
GLM-4.5-Air
106B Total
```

This means that GLM officially enters the large MoE route:

```text
Dense / Earlier GLM
       ↓
GLM-4.5 MoE
355B / 32B Active
       ↓
GLM-5 MoE
744B / 40B Active
```

One sentence:

> **Model capacity has increased significantly, but only a few parameters are activated per Token.**

---

## 8.3 Hybrid Reasoning

GLM-4.5 Support:

```text
Thinking Mode
+
Direct Response Mode
```

That is:

```text
Complex tasks
   ↓
Thinking
   ↓
Long Reasoning

Simple task
   ↓
Direct Response
```

One sentence:

> **In-depth reasoning when thinking is needed, and direct answers are not required.**

---

## 8.4 Multi-stage Training

GLM-4.5 Use approx:

```text
23T Pre-training Tokens
```

And then through:

```text
Pre-training
     ↓
SFT
     ↓
Expert Model Iteration
     ↓
Reinforcement Learning
```

Strengthening:

```text
Agent
Reasoning
Coding
```

Therefore, the GLM-4.5 location is not just Chat Model, but:

> **For General / Reasoning / Coding Foundation Model.**

---

# IX. GLM-4.6: Context and Agent continue to enhance

GLM-4.6 Put the context from:

```text
128K
 ↓
200K
```

At the same time, efforts continue to be made to:

```text
Coding
+
Reasoning
+
Tool Use
+
Search Agent
```

It's more like an enhanced version of the GLM-4.5 ARC route than a major change in the base structure.

---

# Title IV: GLM-5 -- From Vibe Coding to Agenic Engineering

# X. GLM-5: Re-enlargement

## 10.1 Technical report

**GLM-5: from Vibe Coding to Agentic Engineering**

https://arxiv.org/abs/2602.15763

GLM-5:

```text
744B Total Parameters
40B Active Parameters
28.5T Pre-training Tokens
```

GLM-4.5:

| Model | Total parameters | Activate Parameters | Pre-training Tokens |
| --- | ---: | ---: | ---: |
| GLM-4.5 | 355B | 32B | 23T |
| GLM-5 | 744B | 40B | 28.5T |

As can be seen:

```text
Model Capacity ↑↑
Active Compute ↑
Training Data ↑
```

---

# XI. GLM-5: Formal introduction of DSA

GLM-5 is a very important structural change:

# DSA

**DeepSeek Sparse Attention**

In particular, it needs to be stated that:

> **DSA is not an original GLM, but rather a Sparse Attention technology for GLM-5 integration.**

Dense Attention:

```text
Query
  ↓
All history. Token
  ↓
Attention
```

DSA:

```text
Query
  ↓
Indexer
  ↓
Top-K Relevant Tokens
  ↓
Sparse Attention
```

One sentence:

> **DSA: First find the important Token, then really make Attention.**

Role:

```text
Long Context
    ↓
Attention FLOPs ↓
    ↓
Training / Inference Cost ↓
```

Therefore:

> **GLM-5 calculates costs using DSA to solve the long context.**

---

# XII. GLM-5: slime step RL infrastructure

Another core route of the GM-5 is not model Architecure, but:

# RL Infrastructure

GLM team development:

**slime**

Its core is:

> General decoupling with Training.

Traditional Synchronization RL:

```text
Generate
   ↓
Wait
   ↓
Train
   ↓
Wait
   ↓
Generate
```

RL:

```text
Generation Workers ─────┐
Generation Workers ─────┤
                        ▼
                    Experience
                        │
                        ▼
                   RL Training
                        │
                        └──Update on an ongoing basis
```

Objectives:

```text
GPU Utilization ↑
RL Throughput ↑
Iteration Speed ↑
```

One sentence:

> **Slime: So that Agent RL doesn't have to "generate later training" but to move around.**

---

# Thirteen, Asynchronous Agent RL

GLM-5 further proposes a different RL approach to Agent.

Because the Agent mission has:

```text
Long Horizon
+
Different Trajectory Length
+
Tool Interaction
+
Environment Feedback
```

The execution time for Rollout varies greatly.

If all are synchronized:

```text
Short assignment done.
   ↓
Waiting for longest assignment
   ↓
GPU / Worker Empty.
```

Step:

```text
Agent A ──Completed──→ Training
Agent B ─────Completed────→ Training
Agent C ───────────Completed────→ Training
```

One sentence:

> **Agent RL: Whoever runs first goes into training without all Agents waiting together.**

---

# Book Five: Long-Horizon Agent

# XIV. GLM-51: Implementation from Agent to 8 hours ongoing

GLM-51 does not focus on expanding Context again.

Its subject remains:

```text
200K
```

The real focus is:

# Long-Horizon Task

Official location:

> A single job can continue to work autonomously for up to 8 hours.

Capability from:

```text
Prompt
  ↓
Answer
```

And it's gonna be:

```text
Goal
 ↓
Plan
 ↓
Execute
 ↓
Test
 ↓
Analyze
 ↓
Fix
 ↓
Optimize
 ↓
Repeat
 ↓
Deliver
```

One sentence:

> **GM-5.1: The measure for Agent begins with a shift from "how smart one-wheel" to "how long can you work for stability".**

---

# XV. GLM-5.2: Solid 1M Context

In June 2026, GLM-5.2 put Context from:

```text
200K
  ↓
1M
```

However, the official emphasis is on:

> The focus is not on " able to enter 1M " , but rather **Solid 1M Context**.

That is:

```text
1M Input
   +
Long-Horizon Training
   +
Coding-Agent Trajectory
   +
Stable Execution
```

One sentence:

> **It is not a window that is named 1M, but it is a window that allows 1M to really support the long-term Agent job.**

---

# XVI. IndexShare: GLM-5.2 Key context innovation

Use DSA for GLM-5:

```text
Layer 1 → Indexer → Top-K
Layer 2 → Indexer → Top-K
Layer 3 → Indexer → Top-K
Layer 4 → Indexer → Top-K
```

Question:

> Each layer is run by Indexer, and it is costed itself.

GLM-5.2 proposes that:

# IndexShare

```text
Layer 1
  ↓
Indexer
  ↓
Top-K Indices
  │
  ├────→ Layer 1
  ├────→ Layer 2
  ├────→ Layer 3
  └────→ Layer 4
```

Namely:

> **Shares one indenter for every 4 Spark Attention Layers.**

Official reports:

> Under 1M Context, IndexShare can reduce the associated per-token FLOPS by about 2.9x.

One sentence:

> **DSA is "Select Important Token," and IndexShare is "Selection once, four layers together."**

---

# XVII. GLM-5.2: MTP continues to optimize

GLM-5.2 further optimizes:

# MTP

**Multi-Token Prediction**

For:

```text
Speculative Decoding
```

Its optimization includes:

```text
IndexShare
+
KVShare
+
Rejection Sampling
+
End-to-End TV Loss
```

and share the parameters of different MTP Step.

Concept:

```text
Main Model
    ↓
MTP Draft
    ↓
I've put forward several candidates at once. Token
    ↓
Main Model Verify
    ↓
Accept more than one time Token
```

In the official experiment, the final plan is about to be raised against the baseline Acceptance Length:

```text
20%
```

One sentence:

> **MTP: Make the model a " guess" more Token and accept it in bulk by validation.**

---

# XVIII. GLM-5.2: Change in RL long time distance

Agent Trajorry poses a problem:

```text
The same. Prompt
   ↓
Different. Rollout
   ↓
It's completely different in length.
   ↓
Compaction The number of rear tracks is different.
```

Therefore, the long-range training of GM-5.2 is further implemented:

```text
Critic-based PPO
+
Single-rollout Optimization
+
Token-level Advantage / Loss
```

It's very interesting here:

> **GLM-5.2 is not simply a follow-up to Group-relative RL.**

In the hyperlong Agent trajectory scenario, it is re-introduced to the Cristic-based PPO to fit single Rollout and Company of varying lengths.

One sentence:

> **Short reasoning can be compared within the group, and the excessive length of Agent requires a separate valuation of each track.**

---

# XIX. GLM-5.2 Long context technology lines

```text
GLM-4
128K / 1M Variant
     │
     ▼
GLM-4.5
128K
     │
     ▼
GLM-4.6 / GLM-5 / GLM-5.1
200K
     │
     ▼
GLM-5
DSA
"Don't count."
     │
     ▼
GLM-5.2
DSA + IndexShare
"Pick one. Multi-layer sharing."
     │
     ▼
Solid 1M Context
```

---

# XX. GLM-53: The latest route - Scaling Post-training

On August 14, 2026:

# GLM-5.3

The official message is very important:

> **GLM-5.3 uses the same Base Model as GLM-5.2.**

That means:

```text
GLM-5.2 Base
     │
     ├─ IndexShare
     ├─ 1M Context
     ├─ Long-Horizon RL Stack
     └─ slime
     │
     ▼
Continue to expand. Post-training
     │
     ├─ More Environments
     ├─ More Diverse Tasks
     └─ More RL Compute
     │
     ▼
GLM-5.3
```

So the core of GM-5.3 is not:

```text
New Attention
New MoE
New Base Architecture
```

It is:

# Scaling Post-training

One sentence:

> **GLM-5.3: The bottom seat remains unchanged and the environment, tasks and RL Company continue to be large.**

It's important because it shows that Frontier Model's Scaling has been from:

```text
Pre-training Scaling
Parameters / Data / I'm counting.
```

Further extend to:

```text
Post-training Scaling
Environment / Tasks / Rollout / RL Compute
```

---

# Title 6: GLM technology main line dismantling

# XXI. Attention / Long Context Technology Line

It is suggested that this be understood as follows:

```text
GLM / ChatGLM
Short Context
    ↓
ChatGLM2 / 3
Long Context
    ↓
GLM-4
128K / 1M
    ↓
GLM-4.6
200K
    ↓
GLM-5
DSA
    │
    │ It's important. Token
    ▼
GLM-5.2
DSA + IndexShare
    │
    │ Multi-layer sharing Index
    ▼
Solid 1M Context
```

The easiest to remember:

```text
DSA
It's important. Token

↓

IndexShare
Pick one. Use it on multiple levels.
```

---

# XXII. MoE / Model Scaling Technology Line

```text
GLM-130B
Dense 130B
    ↓
GLM-4.x
Scaling Foundation Model
    ↓
GLM-4.5
355B Total
32B Active
    ↓
GLM-5
744B Total
40B Active
```

Core changes:

> **The total model capacity is nearly doubled, but the growth of activated parameters is much smaller than that of total parameters.**

Therefore:

```text
Model Capacity ↑↑
       +
Per-token Compute Controlled
```

One sentence:

> **MoE: Model knowledge capacity continues to expand, but each Token does not need to calculate the full parameters.**

---

# Twenty-three, Training Scaling Technology Line

```text
GLM-130B
Training Stability
      ↓
GLM-4
10T Tokens
      ↓
GLM-4.5
23T Tokens
      ↓
GLM-5
28.5T Tokens
      ↓
GLM-5.3
Post-training Scaling
```

You can see a change in the focus of Scaling:

```text
Early:

Parameter Scaling
+
Data Scaling

↓

Now:

Pre-training Scaling
+
Post-training Scaling
+
Environment Scaling
+
RL Compute Scaling
```

---

# XXIV. Ressoning / RL technology line

```text
GLM-4
SFT + Human Feedback
      ↓
GLM-4.5
Hybrid Reasoning
+
Multi-stage RL
      ↓
GLM-5
slime
+
Asynchronous Agent RL
      ↓
GLM-5.2
Long-Horizon RL
+
Critic-based PPO
      ↓
GLM-5.3
Scaling Post-training
```

One sentence:

> **GL's RL route has moved from "Better Answer" to "Agent works in complex environments for a long time".**

---

# 25, Agent technology line

```text
ChatGLM
I can talk.
   ↓
ChatGLM3
Yes. Function Call
   ↓
GLM-4 All Tools
Select tools on your own.
   ↓
GLM-4.5
Agentic Foundation Model
   ↓
GLM-5
Agentic Engineering
   ↓
GLM-5.1
8h Long-Horizon Execution
   ↓
GLM-5.2
1M Context Long-Horizon Agent
   ↓
GLM-5.3
Scaling Agent Post-training
```

This line is very clear:

> **Chat → Tool → Agent → Engineering Agent → Long-Horizon Agent**

---

# Title VII: Multimodular Technology Lines

# XXVI, CogVLM: Visual Express

## 26.1 Articles

**CogVLM: Visual Expert for Pretrained Language Models**

https://arxiv.org/abs/2311.03079

The key idea of CogVLM:

# Visual Expert

Traditional:

```text
Vision Encoder
    ↓
Projection
    ↓
LLM
```

CogVLM:

```text
Vision Encoder
     ↓
LLM Layers
     │
     ├─ Language Path
     └─ Visual Expert
```

That is:

```text
Attention
+
FFN
```

(c) The inclusion of trained visual experts in-house.

One sentence:

> **CogVLM: Not just to map the picture at the entrance to Token, but to add visual experts to the LLM.**

---

# XXVII. GLM-4V: Multi-modular into GLM Main Model family

GLM-4V will:

```text
Image
+
Text
```

Incorporated in the GLM-4 series.

This marks the beginning of multi-modularization, which is no longer a CogVLM stand-alone route, but enters:

> **GLM main model system.**

---

# XXVIII. GLM-4.1V-Thinking: Multimorphology also begins

## 28.1 Articles

**GLM-4.1V-Thinking and GLM-4.5V: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning**

https://arxiv.org/abs/2507.01006

Core changes:

```text
Multimodal Understanding
        ↓
Multimodal Reasoning
        ↓
Scalable Reinforcement Learning
```

The model is no longer just:

```text
Look at this.
 ↓
Answer!
```

It is:

```text
Look at this.
 ↓
Reasoning
 ↓
Verification
 ↓
Answer / Action
```

One sentence:

> **GLM-4.1V-Thinking: Extending RL Reassoning to visual tasks.**

---

# XXIX. GLM-4.5V  ⁇  GLM-5V

Multimodules continue:

```text
Image
Video
Document
GUI
Coding
Tool Use
```

Extension.

To the GLM-5V series, visual ability is further linked to:

```text
Agent
+
Coding
+
GUI Interaction
+
Skills
```

Combining.

Thus, the multi-modular route can be summarized as follows:

```text
CogVLM
Visual Expert
   ↓
GLM-4V
Multimodal GLM
   ↓
GLM-4.1V-Thinking
Multimodal Reasoning
   ↓
GLM-4.5V
Versatile Multimodal
   ↓
GLM-5V
Visual Agent
```

---

# XXX, CogVideoX: Generating Multimodular Branches

## 30.1 Technical report

**CogVideoX: Text-to-Video Diffusion Models with an Expert Transformer**

https://arxiv.org/abs/2408.06072

CogVideoX belongs to:

> **Multimodal Generation**

Instead of GLM-V understanding routes.

Core:

```text
Text
 ↓
Expert Transformer
 ↓
Diffusion Transformer
 ↓
3D VAE
 ↓
Video
```

Key technologies:

```text
3D VAE
+
Expert Transformer
+
Progressive Training
+
Text-Video Data Pipeline
```

So it's better to break the GLM polymorphics into two pieces:

```text
                 GLM Multimodal
                       │
          ┌────────────┴────────────┐
          │                         │
   Understanding / Agent        Generation
          │                         │
       CogVLM                  CogVideoX
          ↓
       GLM-V
          ↓
  Multimodal Reasoning
          ↓
     Visual Agent
```

---

# Title VIII: GLM-5.2 / 5.3 Recent technology landscape

# Three tiers of GLM-5.2 optimization

GLM-5.2 is best understood from three levels:

| Level | Technology | Issues addressed |
| --- | --- | --- |
| **Architecture** | DSA + IndexShare | 1M Context Attention Cost |
| **Inference** | MTP + IndexShare + KVShare | Decode, accelerate. |
| **Post-training** | Long-Horizon RL + Critic PPO | Agent Trajory |

Overall:

```text
                    GLM-5.2
                       │
          ┌────────────┼────────────┐
          │            │            │
    Architecture    Inference       RL
          │            │            │
      IndexShare       MTP      Long-Horizon
       for DSA       Improved        PPO
          │            │            │
          └────────────┼────────────┘
                       ▼
                  Solid 1M
                       +
               Long-Horizon Agent
```

---

# Thirty-two, GLM-5.3, why is it worth speaking alone?

Because it represents a new Scaling idea.

Past:

```text
GPT-3 / GLM-130B
Parameter Scaling
```

Later:

```text
GLM-4 / GLM-4.5 / GLM-5
Parameter
+
Data
+
Architecture
```

GLM-5.3:

```text
Same Base Model
      ↓
More Environments
      +
More Diverse Tasks
      +
More RL Compute
      ↓
Better Coding / Agent
```

Therefore:

> **GLM-5.3 Upgrade the "Post-training Scaling" from the ancillary phase to one of the main sources of growth for Frontier Capital.**

---

# Title nine: Full technology tree

# XXXIII. GLM complete technology tree

```text
                                  GLM
                                   │
                     GLM Pretraining · 2021
                                   │
                     Autoregressive Blank Infilling
                                   │
                                   ▼
                              GLM-130B
                                   │
                         130B Bilingual LLM
                                   │
                                   ▼
                              ChatGLM
                                   │
                     Instruction / Dialogue
                                   │
                                   ▼
                      ChatGLM2 → ChatGLM3
                                   │
                        Long Context + Tools
                                   │
                                   ▼
                                GLM-4
                                   │
                      128K / 1M + All Tools
                                   │
                                   ▼
                               GLM-4.5
                                   │
                 ┌─────────────────┼─────────────────┐
                 │                 │                 │
                MoE            Reasoning           Agent
                 │                 │                 │
           355B / 32B          Hybrid Mode        ARC Model
                 │                 │                 │
                 └─────────────────┼─────────────────┘
                                   ▼
                                GLM-5
                                   │
                 ┌─────────────────┼─────────────────┐
                 │                 │                 │
                DSA              slime          Async Agent RL
                 │                 │                 │
              Don't count.             RL Infra          Long-time Interactive
                 │                 │                 │
                 └─────────────────┼─────────────────┘
                                   ▼
                              GLM-5.1
                                   │
                          8h Long-Horizon
                                   │
                                   ▼
                              GLM-5.2
                                   │
                ┌──────────────────┼──────────────────┐
                │                  │                  │
           IndexShare             MTP          Long-Horizon PPO
                │                  │                  │
          DSA Multi-layer sharing        Spec Decode       Agent Training
                │                  │                  │
                └──────────────────┼──────────────────┘
                                   │
                              Solid 1M
                                   │
                                   ▼
                              GLM-5.3
                                   │
                         Same Base Model
                                   │
                         Scaling Post-training
                                   │
                    More Environments / Tasks /
                             RL Compute
                                   │
                                   ▼
                    Frontier Coding + Agent
```

---

# XXXIV. ARRANGEMENTS BY CAPACITY

| Capacity | GLM Technology | One word. |
| --- | --- | --- |
| **Unified pre-training** | GLM | Fill empty for return |
| **It's big.** | GLM-130B → MoE | From 130B Dense to 744B MoE |
| **Context** | GLM-4 → GLM-5.2 | 128K / 1M → Solid 1M |
| **Count it fast.** | DSA | It's important, Token. Look. |
| **Even less.** | IndexShare | One index, multiple layers shared |
| **Spit it out fast.** | MTP | Token Speculative Decoing |
| **It's a theory.** | GLM-4.5 Hybrid Reasoning | Thinking / Direct |
| **You use tools.** | GLM-4 All Tools | Auto Selection Tool |
| **We'll do engineering.** | GLM-5 | Agentic Engineering |
| **Keep working.** | GLM-5.1 | 8 hours Long-Horizon Agent |
| **It handles super long tracks.** | GLM-5.2 | 1M + Long-Horizon PPO |
| **Post-training Extension** | GLM-5.3 | Environment + Task + RL Company Scaling |
| **I can read the map.** | CogVLM / GLM-V | Visual Expert |
| **The visuals can also be deduced** | GLM-4.1V-Thinking | Multimodal RL |
| **Generate Video** | CogVideoX | 3D VAE + Expert DiT |

---

# XXXV. Summary of key technical sentences

## GLM

> **The fill-off understanding mission and self-regression generation are harmonized.**

## GLM-130B

> **Extend the GLM to 130B bilingual megamodels and address super-scale training stability.**

## ChatGLM

> **Turn GLM into a really user-oriented dialogue model.**

## GLM-4 All Tools

> **Not only would it be fun to call, but it would judge when to use what tools.**

## GLM-4.5

> **@ARCFoundationModel. #Agentic, Ressoning, Coding**

## MoE

> **Model capacity is large, but each Token is less active.**

## DSA

> **Pick the important Token look.**

## slime

> **Let the RL generation and training walk up.**

## GLM-5

> **From Vibe Coding to Agency Engineering.**

## GLM-5.1

> **Agent's ability depends not only on single-wheel fractions, but also on the ability to work continuously for eight hours.**

## IndexShare

> **DSA picks up important Token and re-uses it on multiple levels.**

## MTP

> **Token was presented at one time and accepted in bulk by validation.**

## GLM-5.2

> **DSA +IndexShare + MTP + Long-Horizon RL, turning 1M Context into a working Agent base.**

## GLM-5.3

> **The base seat remains unchanged and the environment, mission and RL Company continue to expand, shifting capacity growth towards Post-training Scaling.**

## CogVLM

> **Add visual experts to the LLM, rather than only visual mapping at the entrance.**

## GLM-V

> **From multi-modular understanding to multi-modular Reasoning and Visa Age.**

---

# Title X: Papers / Index to Technical Reports

# Main model / Foundation

| Time | Papers / Reports | Core technology |
| --- | --- | --- |
| 2021.03 | [GLM](https://arxiv.org/abs/2103.10360) | Autoregressive Blank Infilling |
| 2022.10 | [GLM-130B](https://arxiv.org/abs/2210.02414) | 130B, Bilingual, Training Stability |
| 2024.06 | [ChatGLM Family / GLM-4](https://arxiv.org/abs/2406.12793) | ChatGLM → GLM-4, All Tools, Long Context |
| 2025.08 | [GLM-4.5](https://arxiv.org/abs/2508.06471) | ARC, MoE, Hybrid Reasoning |
| 2026.02 | [GLM-5](https://arxiv.org/abs/2602.15763) | DSA, slime, Async Agent RL |

---

# Thirty-seven, 2026, latest master model release

| Time | Model | Core changes | Type of documentation |
| --- | --- | --- | --- |
| 2026.02 | **GLM-5** | 744B / 40B, DSA, Agentic Engineering | Technical Report |
| 2026.04 | **GLM-5.1** | 8h Long-Horizon Agent | Official technical publication |
| 2026.06 | **GLM-5.2** | 1M, IndexShare, Improved MTP, Long-Horizon PPO | Official technical publication |
| 2026.08 | **GLM-5.3** | Same Base + Scaling Post-training | Official technical publication |

Officially:

- GLM-5: https://z.ai/blog/glm-5
- GLM-5.1: https://docs.z.ai/guides/llm/glm-5.1
- GLM-5.2: https://z.ai/blog/glm-5.2
- GLM-5.3: https://z.ai/blog/glm-5.3

---

# XXXVIII. Multi-model papers

| Time | Articles / Models | Core technology |
| --- | --- | --- |
| 2023.11 | [CogVLM](https://arxiv.org/abs/2311.03079) | Visual Expert |
| 2024.08 | [CogVideoX](https://arxiv.org/abs/2408.06072) | 3D VAE + Expert Transformer |
| 2025.07 | [GLM-4.1V-Thinking / GLM-4.5V](https://arxiv.org/abs/2507.01006) | Multimodal Reasoning + Scalable RL |
| 2026 | **GLM-5V Series** | Visual Coding + GUI / Agent |

---

# XXXIX. Course recommendations: thesis at three levels

## Level A: Chief of Staff

1. **GLM**
2. **GLM-130B**
3. **ChatGLM Family / GLM-4**
4. **GLM-4.5**
5. **GLM-5**
6. **GLM-5.2 Official technical report / Blog**
7. **GLM-5.3 Official technical publication**

Core route:

```text
GLM
 ↓
GLM-130B
 ↓
ChatGLM
 ↓
GLM-4
 ↓
GLM-4.5
 ↓
GLM-5
 ↓
GLM-5.2
 ↓
GLM-5.3
```

---

## Level B: Multi-modular topics

1. **CogVLM**
2. **CogVideoX**
3. **GLM-4.1V-Thinking / GLM-4.5V**
4. **GLM-5V**

---

## Level C: Age / Infra

The focus of the recommendations adds:

```text
GLM-4 All Tools
+
slime
+
Asynchronous Agent RL
+
IndexShare
+
MTP
+
Long-Horizon PPO
+
1M Context Serving
```

---

# 40, GLM and DeepSeek/ Kimi's Long Context Course

These three have developed very interesting different technology paths by 2026:

| Vendor / Model | Core route | Main ideas |
| --- | --- | --- |
| **DeepSeek-V4** | CSA + HCA | Sparse / Dense Hybrid |
| **Kimi K3** | KDA + Gated MLA | Recurent State + Small Global Attention |
| **GLM-5.2** | DSA + IndexShare | Sparse Attention + Multilayer Sharing Index |

One sentence:

```text
DeepSeek
Compress it, then decide what to think.

Kimi
Most history is written in state. We need to look all over.

GLM
It's important. Token,And we share the results over and over again.
```

The three routes were eventually resolved:

```text
1M Context
     │
     ├─ KV Cache
     ├─ Attention FLOPs
     ├─ Decode Speed
     ├─ Training Cost
     └─ Long-Horizon Agent
```

---

# Final summary

GLM technology evolution can be condensed into six stages.

## Phase I: Unified pre-training

```text
GLM
 ↓
Autoregressive Blank Infilling
```

Resolve:

> **(c) Whether a unified pre-training framework can be used for understanding and generation.**

---

## Phase II: Large modeling

```text
GLM-130B
 ↓
130B Bilingual
+
Training Stability
```

Resolve:

> **Ten billion / 100 billion models how to stabilize training.**

---

## Phase III: from Model to Chat + Tool

```text
ChatGLM
   ↓
ChatGLM2
   ↓
ChatGLM3
   ↓
GLM-4 All Tools
```

Resolve:

> **From session language to session dialogue, call tools.**

---

## Phase IV: ARC

```text
GLM-4.5
   │
   ├─ Agentic
   ├─ Reasoning
   └─ Coding
```

Resolve:

> **Bringing Agent, Reasoning, Coding into a Foundation Model.**

---

## Phase V: Agenic Engineering

```text
GLM-5
   │
   ├─ 744B / 40B MoE
   ├─ DSA
   ├─ slime
   └─ Async Agent RL
```

Resolve:

> **From code generation upgrade to long-term complex engineering tasks.**

---

## Phase VI: 1M + Long-Horizon + Post-training Scaling

```text
GLM-5.1
8h Agent
    ↓
GLM-5.2
1M Context
+
IndexShare
+
Improved MTP
+
Long-Horizon PPO
    ↓
GLM-5.3
Same Base
+
More Environments
+
More Tasks
+
More RL Compute
```

Resolve:

> **Let Agent not only be smart, but also work steadily in a very long context and complex environment.**

Finally, it can be summed up in one sentence:

> **GLM has been able to upgrade from Chat to All Tools from 2021, starting with the Unified Language Understanding and Generation in 2021, through GLM-130B to address training stability in mega-bilingual models, and then through ChatGM and GLM-4 to upgrade capacity from Chat to All Tools; GM-4.5 to expand the context to practical work through MoE and multi-stage training; GM-53 to expand the context to 1M as well as the most recent GM-5.3 to maintain the same Base Model, to continue to expand the environment, tasks and RCP, indicating that the Scage Moder is moving further from DSA + Indexshare, improving MTP and RL, and moving further to a Pline-Train.**
