<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Kimi%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md -->

# How Kimi models handle long tasks

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/Kimi%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md)

Long inputs let us include more evidence. To test whether the model uses it, put the same fact near the start, middle and end of a document.

**Discuss**  Can the model point back to the right passage each time?

---

> From Mooncake, MoBA, Kimi K1.5, Kimi-VL, Kimi K2, Kimi Linear, Kimi K2.5, to the latest Kimi K3

------------------------------------------------------------------------

# Title I: Main model and technology landscape

## First, look at the whole picture: What is Kimi trying to solve?

Kimi's technological evolution cannot simply be understood as:

``` text
K1 → K2 → K2.5 → K3
```

More precisely, Kimi surrounds **Context, Training Extension, Reasoning, Multi-Performance, Agent, Serving** Many routes are evolving in parallel:

| Core issues                        | Kimi Technology              | One word.                                  |
|:--------------------------------|:-----------------------|:--------------------------------------------|
| **How do you serve the context?**          | Mooncake               | Prefill / Decode Separation + Distribution KV Cache     |
| **How can you save yourself from the long context?**        | MoBA                   | Press Block to focus on dynamically.                       |
| **Reasoning. How?**          | Kimi k1.5              | Scaling RL + Long2Short                     |
| **How can you see a model?**          | Kimi-VL / MoonViT      | Native Resolution Vision                    |
| **How can a big model be steady?**          | MuonClip               | Muon + QK-Clip                              |
| **How do you make the models big?**              | MoE → Stable LatentMoE | High capacity, low activation, stabilization training                    |
| **KV Cache, how do we get further down?**     | MLA → KDA + Gated MLA  | Go from compressed KV to fixed state + small global Attention |
| **How did it happen?**       | Kimi Linear → K3       | KDA Main, Gated MLA Global Completion                  |
| **How do you pass the message when the model's deep?**        | Attention Residuals    | Retrieve historical layers along depths                    |
| **How's it going from Agent to parallel?** | Agent Swarm            | Autodisassembly task in parallel                          |
| **How does it form a prototype, Agent?**  | K2.5 → K3              | Text + Vision + RL + Agent                  |
| **How does a 3T model stabilize and expand?**     | Stable LatentMoE       | 896 Express / Top-16 + Stable Design           |

The main line of Kimi can be understood as:

``` text
Contextual Services
Mooncake
    ↓
Long context, less counting.
MoBA
    ↓
Reasoning
Kimi k1.5
    ↓
Native Visualization
Kimi-VL
    ↓
Agentic Intelligence
Kimi K2
    ↓
Linear / Recurrent Attention
Kimi Linear
    ↓
Visual Agentic Intelligence
Kimi K2.5
    ↓
1M Context + Frontier Agent
Kimi K3
```

However, particular emphasis needs to be placed on:

> **This is not a strict "structure-replacement chain".**

Mooncake belongs to Serving Infra; MoBA belongs to Sparse Attention; MLA belongs to KV Compression; KDA belongs to Linear / Recurent Attention; K2.5 focuses on polymodulates and Agent, while K3 actually introduces KDA into the backbone on a large scale.

------------------------------------------------------------------------

## II. Kimi Key papers / Timeline for Technical Reports

| Time    | Model / Technology     | Type               | Papers / Technical reports                                                          | Core technology                                              |
|:--------|:----------------|:-------------------|:-------------------------------------------------------------------------|:------------------------------------------------------|
| 2024.06 | **Mooncake**    | Serving Infra      | *Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving* | P/D Separation, Distributed KV Cache                        |
| 2025.01 | **Kimi k1.5**   | Reasoning / RL     | *Kimi k1.5: Scaling Reinforcement Learning with LLMs*                    | Scaling RL, Long Context, Long2Short                  |
| 2025.02 | **MoBA**        | Attention Research | *MoBA: Mixture of Block Attention for Long-Context LLMs*                 | Block-level Sparse Attention                          |
| 2025.04 | **Kimi-VL**     | Multimodal         | *Kimi-VL Technical Report*                                               | MoonViT, 128K, Multimodal Reasoning                   |
| 2025.07 | **Kimi K2**     | Main Model             | *Kimi K2: Open Agentic Intelligence*                                     | 1T MoE, MLA, MuonClip, Agentic RL                     |
| 2025.10 | **Kimi Linear** | Attention Research | *Kimi Linear: An Expressive, Efficient Attention Architecture*           | **KDA + MLA Hybrid**                                  |
| 2026.02 | **Kimi K2.5**   | Main Model             | *Kimi K2.5: Visual Agentic Intelligence*                                 | Native Multimodal, Agent Swarm, Joint RL              |
| 2026.07 | **Kimi K3**     | Recent Master Model         | *Kimi K3: Open Frontier Intelligence*                                    | **KDA + Gated MLA + AttnRes + Stable LatentMoE + 1M** |

------------------------------------------------------------------------

# Volume II: Technological evolution in long context

# Mooncake: "How to serve the long context first"

## 3.1 Articles

**Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving**

https://arxiv.org/abs/2407.00079

Mooncake is not a model Attention structure, but a Kimi Serving Infrastructure.

Core:

``` text
Request
   │
   ├──────────────┐
   ▼              ▼
Prefill Cluster  Decode Cluster
   │              │
   └──────┬───────┘
          ▼
 Distributed KV Cache
 CPU / DRAM / SSD / GPU
```

Main ideas:

1.  **Prefill / Decode Separation**
2.  **KVCache-centric Scheduling**
3.  Build distribution KV Cache Pool using CPU, DRAM, SSD etc.
4.  Optimizing SLO through scheduling long context

One sentence:

> **Mooncake: Upgrading KV Cache from the single card issue to the whole cluster of storage and movement control issues.**

It should therefore be classified as:

``` text
Inference / Serving
      │
      ├─ I can save it.
      └─ I've got a lot to carry.
```

Not Attention Architecture.

------------------------------------------------------------------------

# iv. MoBA: From "All Token" to "Click" Block.

## 4.1 Articles

**MoBA: Mixture of Block Attention for Long-Context LLMs**

https://arxiv.org/abs/2502.13189

MoBA:

**Mixture of Block Attention**

The core idea is to apply MoE's Routing idea to Attention.

Full Attention:

``` text
Query
  ↓
All history. Token
  ↓
Attention
```

MoBA:

``` text
Long Context
     ↓
Split into Blocks
     ↓
Block Router
     ↓
Top-K Relevant Blocks
     ↓
Attention
```

One sentence:

> **MoBA: Not every history Token looks at, but first it's important Block.**

Unlike fixedSlidingWindow:

``` text
SWA
Just look at the nearby window.

MoBA
The model decides what to look at. Block
```

Thus, it can be noted that:

> **SWA: Look around.**
>
> **MoBA: Pick Block, look.**

MoBA has been used in Kimi's context request, but it is more suitable as a Sparse Action research and engineering route than a strict K2/K3 alternative chain.

------------------------------------------------------------------------

# V. MLA: KV compression route for Kimi K2

The text backbone for Kimi K2 is MLA.

MLA:

**Multi-head Latent Attention**

Core ideas:

``` text
K / V
 │
 ▼
Low-Rank Compression
 │
 ▼
Latent KV
 │
 ▼
KV Cache
```

One sentence:

> **MLA: Compress KV so that the long context is "a little less."**

So MoBA and MLA are not solving the same problem:

``` text
                    Context Cost
                         │
             ┌───────────┴───────────┐
             │                       │
       KV Cache Too big.            Attention It's too expensive.
             │                       │
             ▼                       ▼
            MLA                     MoBA
             │                       │
           We're missing it. We're missing it.
```

------------------------------------------------------------------------

# Kimi Linear: KDA official appearance

## 6.1 Articles

**Kimi Linear: An Expressive, Efficient Attention Architecture**

https://arxiv.org/abs/2510.26692

This is understanding Kimi K3's most critical predisposition.

Kimi Linear writes:

# KDA

**Kimi Delta Attention**

KDA is a Linear / Recurent Attention.

Its core is not:

> Pick a few tokens from history.

It is:

> **Write history information continuously to fixed size recurent state.**

Conceptually:

``` text
Traditional Attention

Token 1 ─┐
Token 2 ─┤
Token 3 ─┤──→ KV Cache With sequences.
...      │
Token N ─┘
```

KDA:

``` text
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
   ↓
...
```

Therefore:

> **The historical state of KDA does not increase linearly with the length of the sequence.**

One sentence:

> **KDA: Not all history Token is saved, but history continues "into the state".**

------------------------------------------------------------------------

## 6.2 Where did KDA come from?

KDA builds on Gated DeltaNet.

One of the key changes of Kimi Linear is:

> **More finer than Channel-wise Gating.**

This can vary from feature to feature:

``` text
Remember
Forget
Update
```

Behavior.

It's intuitive to understand:

``` text
Historical information
   ↓
Channel-wise Gate
   │
   ├─ Keep this information in mind.
   ├─ This information is weakened.
   └─ This information is updated.
   ↓
Recurrent State
```

------------------------------------------------------------------------

## 6.3 Why does KDA still need MLA?

Linear / Recurent Attention's Advantage:

``` text
Fixed Status
Low KV Cache
Long sequence efficiency.
```

But it also has a natural problem:

> How exactly can history be re-accessed to the specific information of a long time ago when it has been condensed into a limited state?

So Kimi Linear didn't use KDA all.

It is:

``` text
KDA
KDA
KDA
MLA
KDA
KDA
KDA
MLA
...
```

That is:

> **KDA is responsible for efficient and continuous memory, and MLA is responsible for visible global retrieval.**

This is the direct frame of K3.

------------------------------------------------------------------------

## 6.4 Efficiency implications of Kimi Linear

Thesis reports that in its testing settings:

- KV Cache Up to around **75%**
- 1MContext Up to Decode Throughput **6×**

As a result, the long context route of Kimi began to change fundamentally:

``` text
Past:
How to reduce KV Cache?

↓

Now:
Can you make most of the floors completely non-existent? Token Growth KV Cache?
```

------------------------------------------------------------------------

# vii. Kimi K3: KDA + Gated MLA official entry to the 2.8T main model

## 7.1 Technical report

**Kimi K3: Open Frontier Intelligence**

https://arxiv.org/abs/2607.24653

K3 is the most important upgrade of the Kimi architecture route until July 2026.

Core specifications:

| Item              | Kimi K3                   |
|:------------------|:--------------------------|
| Total parameters            | **2.8T**                  |
| Activate Parameters          | **104B**                  |
| Main layers          | **93**                    |
| KDA Layers        | **69**                    |
| Gated MLA Layers  | **24**                    |
| Routed Experts    | **896**                   |
| Every Token Activate Expert | **16**                    |
| Shared Experts    | **2**                     |
| Context           | **1,048,576 Tokens**      |
| Vision Encoder    | **MoonViT-V2**            |
| Model form          | **Native Multimodal MoE** |

------------------------------------------------------------------------

## 7.2 K3 Attention Structure

93rd floor of K3:

``` text
69 KDA
+
24 Gated MLA
```

The general approach is to:

``` text
KDA
 ↓
KDA
 ↓
KDA
 ↓
Gated MLA
 ↓
KDA
 ↓
KDA
 ↓
KDA
 ↓
Gated MLA
 ↓
...
```

Namely:

> **About 3 KDA: 1 Gated MLA.**

An additional MLA layer is eventually retained for global information processing.

So K3 is not:

``` text
Pure Linear Attention
```

It is:

# Hybrid Attention

``` text
KDA
+
Gated MLA
```

------------------------------------------------------------------------

## 7.3 Division of two Attentions

### KDA

Responsible for:

``` text
Long series continuous modelling
+
Fixed Size Recurrent State
+
Lower KV Cache
```

One sentence:

> **KDA: Remember history efficiently.**

### Gated MLA

Responsible for:

``` text
Visible Global Attention
+
Accurate access history Token
+
Compensatory limited state of information compression
```

One sentence:

> **Gated MLA: Re-open the search when needed.**

So:

``` text
KDA
Responsible"Keep remembering."

+

Gated MLA
Responsible"Exactly."
```

------------------------------------------------------------------------

# How should Kimi draw the context technology line?

It's not recommended to be:

``` text
MoBA → MLA → KDA
```

Because the three deal with different issues.

More precisely, there are three routes:

``` text
                 Kimi Long Context

        ┌────────────┼────────────┐
        │            │            │
   Sparse Attention  KV Compression  Linear / Recurrent
        │            │            │
       MoBA         MLA          KDA
        │            │            │
    Don't look. Block      Save KV      Fixed status memory
                                  │
                                  ▼
                           KDA + Gated MLA
                                  │
                                  ▼
                              Kimi K3
                                  │
                                  ▼
                              1M Context
```

Infra:

``` text
Mooncake
   │
   ▼
KVCache-centric Serving
```

Therefore:

> **Mooncake: How to serve the context.**
>
> **MoBA: How to count less.**
>
> **MLA: How to save KV.**
>
> **KDA: How to change the way historical information is stored.**

------------------------------------------------------------------------

# Title III: Model size and training techniques

# IX. KDI K2: Open Agency Information

## 9.1 Technical report

**Kimi K2: Open Agentic Intelligence**

https://arxiv.org/abs/2507.20534

K2 is the key node for Kimi to transition from a long context model to an Agency Model.

Core specifications:

``` text
1T Total Parameters
32B Active Parameters
MoE
MLA
```

But K2 is not just the size of the model, but:

``` text
MuonClip
+
Large-Scale Agentic Data Synthesis
+
Joint Reinforcement Learning
```

------------------------------------------------------------------------

# X. Muonclip: Make Muon more stable on a mega-model

K2 proposes:

# MuonClip

It is based on Muon Optimizer.

Muon has the advantage of better Token Efficity, but stability problems such as the Attention Logit explosion may arise during large-scale training.

K2 Add:

> **QK-Clip**

Formation:

``` text
Muon
  ↓
QK-Clip
  ↓
MuonClip
```

Objectives:

> **The effectiveness of Muon ' s training is preserved while improving the stability of training on a super-large scale.**

K2 reports that its 1T model achieves zero lost Spike during approximately 15.5 T Token pre-training.

One sentence:

> **MuonClip: Add a QK stabilizer to Muon.**

------------------------------------------------------------------------

# XI. Width extension route for Stable LatentMoE: K3

K3 Expand the model to:

``` text
2.8T Total
104B Active
```

Its MoE structure:

``` text
896 Routed Experts
      │
      ▼
Top-16 / Token
      +
2 Shared Experts
```

But K3's focus is not just "more experts."

It is:

# Stable LatentMoE

It can be understood by three key words:

``` text
Latent Projection
+
Extreme Expert Sparsity
+
Stable Routing / Activation
```

K3 project Hidden Renewal first to the lower-dimensional Latin MoE Space and then to perform Expert Computation.

Conceptually:

``` text
Hidden State
7168
  ↓
Latent Projection
3584
  ↓
Router
  ↓
16 / 896 Experts
  ↓
Output
```

This allows K3 to control the active calculation of each Token while maintaining a large model capacity.

One sentence:

> **Stable LatemoE: First enters a more compact specialist space and activates 16 of 896 experts.**

------------------------------------------------------------------------

# 12, K2  ⁇  K3: MoE how to expand

``` text
Kimi K2
1T Total
32B Active
     │
     ▼
Kimi K3
2.8T Total
104B Active
     │
     ├─ 896 Routed Experts
     ├─ Top-16
     ├─ 2 Shared Experts
     └─ Stable LatentMoE
```

K3 Technical Report indicates that when combined with the new training formula KDA, Attention Reviews, Stable LatemoE, the overall Scaling Efficacy K2 Upgrade **2.5×**.

------------------------------------------------------------------------

# Low precision route for 13, K3

K3 The official model configuration also introduces:

``` text
MXFP4 Weights
+
MXFP8 Activations
+
Quantization-Aware Training
```

Attention needs to be paid to:

> It's not simple deployment after PTQ.

It is the QAT route that considers quantitative behavior in model training.

One sentence:

> **K3: Directly integrate low accuracy into model training and deployment design at 2.8T scale.**

------------------------------------------------------------------------

# Title four: Deep Scaling

# XIV. Attention Reviews: not only Sequence, but Deep

K3, a very important innovation that KDA can easily distract from:

# Attention Residuals

Abbreviations:

**AttnRes**

Traditionsformer Resic:

``` text
Layer 1
  ↓
Layer 2
  ↓
Layer 3
  ↓
Layer 4
```

The information accumulates mainly along layers.

AttnRes writes:

> The current layer allows for dynamic weighting of historical layers.

Conceptually:

``` text
Layer 1 ───────┐
Layer 2 ───────┤
Layer 3 ───────┤
Layer 4 ───────┤
               ▼
        Attention over
        Historical Layers
               │
               ▼
          Current Layer
```

It therefore deals with:

``` text
KDA / MLA
Token ↔ Token

AttnRes
Layer ↔ Layer
```

------------------------------------------------------------------------

## 14.1 Sequence Scaling vs Depth Scaling

K3 is a good framework to understand:

``` text
                   Kimi K3 Scaling

              ┌──────────┴──────────┐
              │                     │
       Sequence Length          Model Depth
              │                     │
              ▼                     ▼
      KDA + Gated MLA             AttnRes
              │                     │
        Token ↔ Token           Layer ↔ Layer
```

One sentence:

> **KDA addresses the flow of information in the sequence direction, and AttnRes addresses the flow of information in the depth direction.**

This is consistent with the location of two technologies in the K3 technical report.

------------------------------------------------------------------------

# Title Five: Ressoning and RL

# 15, Kimi K1.5: Scaling Renewal Learning

## 15.1 Articles

**Kimi k1.5: Scaling Reinforcement Learning with LLMs**

https://arxiv.org/abs/2501.12599

Kimi k1.5 is the main node of Kimi Reasoning's route.

The core does not propose complex new RL algorithms, but stresses that:

> **Scaling RL itself is the new Scaling Axis.**

The main technologies include:

``` text
Long Context Scaling
+
Improved Policy Optimization
+
Long-CoT RL
+
Long2Short
```

------------------------------------------------------------------------

## 15.2 Long2Short

Kimi k1.5 is an important idea:

> Improved Short-CoT models using Long-CoT models.

Conceptually:

``` text
Long Reasoning
      │
      ▼
Strong Long-CoT Policy
      │
      ▼
Long2Short
      │
      ▼
Shorter Reasoning
+
Strong Performance
```

One sentence:

> **Learn to think long, then to think shorter.**

------------------------------------------------------------------------

# XVI, K2: Agency RL

Post-training for K2 no longer only:

``` text
Math
Reasoning
```

It's a big addition:

``` text
Real Environment
+
Synthetic Environment
+
Tool Interaction
+
Agentic Data
```

Core:

``` text
Large-Scale Agentic
Data Synthesis
      +
Joint RL
```

So the RL evolution of Kimi can be summarized as:

``` text
Kimi k1.5
Scaling RL
    ↓
Reasoning
    ↓
Kimi K2
Agentic Data + Joint RL
    ↓
Agentic Intelligence
```

------------------------------------------------------------------------

# XVII, K3: General + Agency + Coding RL

K3 further expands RL to a number of areas:

``` text
General
   +
Agentic
   +
Coding
```

And support:

``` text
Multiple Reasoning Effort Levels
```

Namely:

> The model would use different reasoning budgets depending on the complexity of the task.

And K3 also targets:

> **Long-Horizon Agent Execution**

Large-scale training and Infra optimization were carried out.

So:

``` text
k1.5
Mr. Chairman, think.
   ↓
K2
You can use the environment. / Tools
   ↓
K2.5
I'll see. + Yes, I will. + More Agent
   ↓
K3
Context + Long Time Agent
```

------------------------------------------------------------------------

# Part Six: Multimodular Evolution

# 18, Kimi-VL: Native Resolution Vision

## 18.1 Technical report

**Kimi-VL Technical Report**

https://arxiv.org/abs/2504.07491

Kimi-VL is an important node of Kimi's multi-modular route.

Core:

# MoonViT

Native-Resolution Vision Encoder

It doesn't require all pictures to be simple Resize to fixed low resolution.

The main objectives are:

``` text
High Resolution Image
Document
OCR
Screenshot
Chart
Video
```

Kimi-VL supports:

``` text
128K Context
+
Native Resolution
+
Multimodal Reasoning
+
Agent
```

One sentence:

> **MoonViT: Keep the original map as detailed as possible, rather than pressurizing high-resolution information first.**

------------------------------------------------------------------------

# XIX, Kimi K2.5: Visa Agency Inteligence

## 19.1 Technical report

**Kimi K2.5: Visual Agentic Intelligence**

https://arxiv.org/abs/2602.02276

K2.5 The focus is not on KDA.

This requires particular attention:

> **K2.5 Still belongs to the K2 / MLA Foundation Generation.**

Its real focus is on:

# Native Multimodal + Agent

Course of training:

``` text
Joint Text-Vision Pre-training
        ↓
Zero-Vision SFT
        ↓
Joint Text-Vision RL
        ↓
Visual Agentic Intelligence
```

Core ideas:

> **Instead of putting the visual model outside the text model, it's going to let Text and Vision optimize it from the training stage.**

------------------------------------------------------------------------

# XX Agent Swarm: From Single Agent to Parallel Agent

K2.5 It is also proposed that:

# Agent Swarm

Heritage:

``` text
Task
 ↓
Agent
 ↓
Step 1
 ↓
Step 2
 ↓
Step 3
```

Agent Swarm:

``` text
                  Complex Task
                       │
                       ▼
                 Task Decompose
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
     Agent A         Agent B         Agent C
        │              │              │
     Subtask A       Subtask B       Subtask C
        │              │              │
        └──────────────┼──────────────┘
                       ▼
                    Merge
```

One sentence:

> **Agent Swarm: Complex tasks are automatically split and multiple Agents are executed in parallel.**

Thesis reported that under its test settings, Agent Swarm had the highest possible reduction compared to the single Agent baseline **4.5× latency**.

------------------------------------------------------------------------

# XXI. K3: Further entry of native multimodules into the backbone

K3 does not consider polymorphics as separate branches, but rather:

> **Native Multimodal Frontier Model**

K3 Usage:

# MoonViT-V2

Visuality and:

``` text
Text
Vision
Reasoning
Coding
Agent
```

Common access to uniform models.

So the multi-modular route can be written as:

``` text
Kimi-VL
   │
MoonViT
Native Resolution
   │
   ▼
Kimi K2.5
   │
Joint Text-Vision Training
+
Joint RL
+
Agent Swarm
   │
   ▼
Kimi K3
   │
MoonViT-V2
+
Native Multimodal
+
Long-Horizon Agent
```

------------------------------------------------------------------------

# Title VII: Kimi K3 Architecture Panorama

# Twenty-two, K3 3 Scaling dimensions

The best way to understand K3 is not by backing up a technical name, but by re-establishing a flow of information in three directions at the same time.

``` text
                         Kimi K3
                            │
       ┌────────────────────┼────────────────────┐
       │                    │                    │
 Sequence Dimension    Depth Dimension      Width Dimension
       │                    │                    │
       ▼                    ▼                    ▼
 KDA + Gated MLA          AttnRes        Stable LatentMoE
       │                    │                    │
 Token ↔ Token          Layer ↔ Layer      Expert Routing
       │                    │                    │
 Long context efficiency, deep stream, model capacity.
```

It's the K3's most central framework.

------------------------------------------------------------------------

# XXIII. Sequence: KDA + Gated MLA

``` text
93 Layers
   │
   ├─ 69 KDA
   │
   └─ 24 Gated MLA
```

In general:

``` text
[KDA → KDA → KDA → Gated MLA] × N
                     +
                Final MLA
```

Role:

``` text
KDA
Fixed Status
Efficient and sustained memory

+

Gated MLA
Visible Global Attention
Accurate Search
```

------------------------------------------------------------------------

# XXIV. Depth: Attention Reviews

Traditional:

``` text
Layer N
Only receive an accumulation of an upper layer
```

AttnRes:

``` text
Historical Layers
       ↓
Depth Attention
       ↓
Dynamic Weighted Retrieval
       ↓
Current Layer
```

Role:

> **Allow deeper models to have more flexible access to sub- and meso-level expressions.**

------------------------------------------------------------------------

# 25, Width: Stable LatentMoe

``` text
Hidden State
    ↓
Latent Space
    ↓
Router
    ↓
16 / 896 Experts
    +
2 Shared Experts
```

Role:

> **Keeps the 2.8T model at a large capacity while controlling each Token activation calculation and improving training stability.**

------------------------------------------------------------------------

# Twenty-six, K-3.

Not on a single technology.

It is:

``` text
                       1M Context
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
       KDA             Gated MLA          Infra
        │                  │                  │
Fixed-state memory accurate global search      KDA Kernel /
Lower KV A few layers of retention. KV       Serving Co-design
        │                  │                  │
        └──────────────────┼──────────────────┘
                           ▼
                   Million-Token Model
```

Therefore:

> **1MContext is the result of Architecture + Training + Infra Co-design.**

------------------------------------------------------------------------

# Title VIII: Kimi Complete Technology Tree

# XXVII. Full technology tree

``` text
                              Kimi / Moonshot
                                    │
         ┌──────────────────────────┼──────────────────────────┐
         │                          │                          │
   Long Context                  Reasoning                 Multimodal
         │                          │                          │
      Mooncake                  Kimi k1.5                  Kimi-VL
         │                          │                          │
 Serving / KV Cache             Scaling RL                 MoonViT
         │                          │                          │
         ▼                          ▼                          ▼
       MoBA                    Long2Short                 Kimi K2.5
         │                          │                          │
 Sparse Block Attn                 │                 Joint Text-Vision
         │                          │                    + Agent Swarm
         │                          │                          │
         └──────────────┐           │                          │
                        │           │                          │
                        ▼           ▼                          │
                       Kimi K2                                 │
                          │                                   │
                  1T MoE + MLA                                │
                  MuonClip                                    │
                  Agentic RL                                  │
                          │                                   │
              ┌───────────┴───────────┐                       │
              │                       │                       │
              ▼                       ▼                       │
        Kimi Linear               Kimi K2.5 ◀─────────────────┘
              │                       │
             KDA                Visual Agentic
        + Hybrid MLA             Intelligence
              │                       │
              └───────────┬───────────┘
                          ▼
                       Kimi K3
                          │
       ┌──────────────────┼──────────────────┐
       │                  │                  │
 KDA + Gated MLA        AttnRes       Stable LatentMoE
       │                  │                  │
Sequence Scaling     Depth Scaling      Width Scaling
       │                  │                  │
       └──────────────────┼──────────────────┘
                          │
                    MoonViT-V2
                          │
                    1M Context
                          │
               General / Coding /
                  Agentic RL
                          │
                          ▼
                Open Frontier Intelligence
```

------------------------------------------------------------------------

# XXVIII. REVISION BY CAPACITY

| Capacity             | Kimi Technology                   | One word.                          |
|:-----------------|:----------------------------|:--------------------------------|
| **Context of service** | Mooncake                    | P/D Separation + Distributed KV Cache |
| **Don't count.**         | MoBA                        | It's important, Block. Look.                 |
| **Save**         | MLA                         | Compress KV                         |
| **Fixed status memory** | KDA                         | History continues to write    |
| **Get the information from the whole place.**   | Gated MLA                   | A small number of layers to perform visible global search          |
| **Look away.**       | KDA + Gated MLA             | 1M Context Hybrid Attention     |
| **It's a big model.**   | Stable LatentMoE            | 2.8T / 104B Active              |
| **Nice and steady.**       | MuonClip / Stable LatentMoE | Control of super-scale training stability          |
| **That's a good one.**   | AttnRes                     | Layer  ⁇  Layer Dynamic Search          |
| **It's a theory.**       | k1.5 Scaling RL             | Long-CoT + Long2Short           |
| **I do things.**       | K2 Agentic RL               | Environment Interactive + Tool Use             |
| **We'll work in parallel.**   | Agent Swarm                 | Multiple Agent Autodismant parallel execution       |
| **I can see it.**       | MoonViT                     | Native Resolution Vision        |
| **He's got a lot of mosaics.**   | K2.5 / K3                   | Text + Vision Joint Training    |
| **Long Time** | K3                          | 1M Context + Agentic RL         |

------------------------------------------------------------------------

# XXIX. Summary of key technical sentences

## Mooncake

> **KV Cache is used as a cluster infrastructure.**

## MoBA

> **Pick the important Block look.**

## MLA

> **Not less, but less.**

## Kimi k1.5

> **Think of RL itself as the new Scaling Axis.**

## Long2Short

> **Learn to think long, then learn to think short.**

## MoonViT

> **Keeps the original resolution as much as possible to allow the model to see the details.**

## MuonClip

> **Give Muon a QK stabilizer.**

## Kimi K2

> **Moving from a large model to a larger model.**

## KDA

> **It's not history, Token, but it's constant.**

## Gated MLA

> **Re-engineering of global accuracy at a small number of critical layers.**

## Attention Residuals

> **The current layer is dynamically looking back at historical expressions.**

## Stable LatentMoE

> **A very rare expert calculation is done in a more compact Latent Space.**

## Agent Swarm

> **Complex tasks are automatically split, multiple Agents are performed in parallel.**

## Kimi K3

> **KDA pipe sequence, AttnRes tube Depth, Stable LatemoE tube width, superseding original multimodular and Agenic RL.**

------------------------------------------------------------------------

# 30, Kimi and Transformer

Traditionsformer:

``` text
Sequence:
Full Attention

Depth:
Residual Connection

Width:
Dense FFN / Conventional MoE
```

Kimi K3:

``` text
Sequence:
KDA + Gated MLA

Depth:
Attention Residuals

Width:
Stable LatentMoE
```

So K3 can understand:

> **Reconstructs the three information flow dimensions of the Transformer sequence, depth and width.**

------------------------------------------------------------------------

# Final summary of the long context route

The easiest version to remember:

``` text
Mooncake
Solve"How?"
    ↓
MoBA
Solve"Don't look at it."
    ↓
MLA
Solve"How do you keep it?"
    ↓
Kimi Linear / KDA
Solve"Can't we just leave? Token Growth Storage KV"
    ↓
KDA + Gated MLA
Solve"Efficient memory. + Accurate global search"
    ↓
Kimi K3
1M Context
```

But the more technically rigorous expression is:

``` text
Serving Infra:
Mooncake

Sparse Attention:
MoBA

KV Compression:
MLA

Linear / Recurrent Attention:
KDA

Hybrid Long Context:
KDA + Gated MLA
```

------------------------------------------------------------------------

# The difference between XXXII, K2, K2.5, K3

| Model          | Core positioning                    | Attention           | Key innovations                                                | Context |
|:--------------|:----------------------------|:--------------------|:--------------------------------------------------------|:--------|
| **Kimi K2**   | Open Agentic Intelligence   | MLA                 | 1T MoE, MuonClip, Agentic RL                            | 128K    |
| **Kimi K2.5** | Visual Agentic Intelligence | MLA Generations            | Joint Text-Vision, Agent Swarm                          | 256K    |
| **Kimi K3**   | Open Frontier Intelligence  | **KDA + Gated MLA** | AttnRes, Stable LatentMoE, Native Vision, 1M Agentic RL | **1M**  |

The most important difference:

``` text
K2
Focus:MoE + Agent

↓

K2.5
Focus:Vision + Agent Swarm

↓

K3
Focus:
Architecture Scaling
+
1M Context
+
Native Multimodal
+
Long-Horizon Agent
```

------------------------------------------------------------------------

# XXXIII. COMPLETE INSTRUMENT OF THE SUBMISSION / TECHNICAL REPORT

## A. Context / Attention / Serving

| Time    | Papers                                            | Core technology                                |
|:--------|:------------------------------------------------|:----------------------------------------|
| 2024.06 | [Mooncake](https://arxiv.org/abs/2407.00079)    | KVCache-centric Serving, P/D Separation |
| 2025.02 | [MoBA](https://arxiv.org/abs/2502.13189)        | Mixture of Block Attention              |
| 2025.10 | [Kimi Linear](https://arxiv.org/abs/2510.26692) | KDA + MLA Hybrid                        |
| 2026.07 | [Kimi K3](https://arxiv.org/abs/2607.24653)     | KDA + Gated MLA + 1M                    |

------------------------------------------------------------------------

## B. Reasoning / RL / Agent

| Time    | Papers                                          | Core technology                         |
|:--------|:----------------------------------------------|:---------------------------------|
| 2025.01 | [Kimi k1.5](https://arxiv.org/abs/2501.12599) | Scaling RL, Long2Short           |
| 2025.07 | [Kimi K2](https://arxiv.org/abs/2507.20534)   | Agentic Data Synthesis, Joint RL |
| 2026.02 | [Kimi K2.5](https://arxiv.org/abs/2602.02276) | Visual Agent, Agent Swarm        |
| 2026.07 | [Kimi K3](https://arxiv.org/abs/2607.24653)   | General / Agentic / Coding RL    |

------------------------------------------------------------------------

## C. Multimodal

| Time    | Papers                                          | Core technology                         |
|:--------|:----------------------------------------------|:---------------------------------|
| 2025.04 | [Kimi-VL](https://arxiv.org/abs/2504.07491)   | MoonViT, Native Resolution, 128K |
| 2026.02 | [Kimi K2.5](https://arxiv.org/abs/2602.02276) | Joint Text-Vision Training / RL  |
| 2026.07 | [Kimi K3](https://arxiv.org/abs/2607.24653)   | MoonViT-V2, Native Multimodal    |

------------------------------------------------------------------------

## D. Model Architecture / Training

| Time    | Papers                                            | Core technology                            |
|:--------|:------------------------------------------------|:------------------------------------|
| 2025.07 | [Kimi K2](https://arxiv.org/abs/2507.20534)     | 1T MoE, MuonClip                    |
| 2025.10 | [Kimi Linear](https://arxiv.org/abs/2510.26692) | KDA                                 |
| 2026.07 | [Kimi K3](https://arxiv.org/abs/2607.24653)     | Stable LatentMoE, AttnRes, 2.8T MoE |

------------------------------------------------------------------------

# XXXIV. Course recommendations: thesis at three levels

## Level A: Chief of Staff

1.  **Mooncake**
2.  **Kimi k1.5**
3.  **MoBA**
4.  **Kimi K2**
5.  **Kimi Linear**
6.  **Kimi K2.5**
7.  **Kimi K3**

The most critical of these framework papers recommended that emphasis be placed on:

``` text
MoBA
   ↓
Kimi Linear
   ↓
Kimi K3
```

But be clear:

> **They represent the evolution of Sparse Attention  ⁇ Linear Attention  ⁇ Hybrid Long-Context, not a simple code version replacement relationship.**

------------------------------------------------------------------------

## Level B: Multi-modular topics

- Kimi-VL
- MoonViT
- Kimi K2.5
- MoonViT-V2

------------------------------------------------------------------------

## Level C: Infra topic

- Mooncake
- Mooncake Transfer Engine
- Distributed KV Cache
- Prefill / Decode Disaggregation
- KDA Kernel / System Co-design
- Million-token Agentic RL Infrastructure

------------------------------------------------------------------------

# XXXV. FINAL SUMMARY

Kimi ' s technological evolution can be condensed into five stages.

## Phase One: Long Context First Break from Infra

``` text
Mooncake
    ↓
P/D Separation
+
Distributed KV Cache
```

Resolve:

> **How the context really serves.**

------------------------------------------------------------------------

## Phase 2: Attention starts reducing invalid calculations

``` text
MoBA
   ↓
Block Routing
   ↓
Sparse Attention
```

Resolve:

> **Not all Tokens are worth looking at in the context.**

------------------------------------------------------------------------

## Phase III: Ressoning + Agent

``` text
Kimi k1.5
Scaling RL
    ↓
Kimi K2
Agentic RL
```

Resolve:

> **The model will not only answer, but will also provide a reflection and use the environment to accomplish its mission.**

------------------------------------------------------------------------

## Phase IV: Multimodal Agent

``` text
Kimi-VL
MoonViT
    ↓
Kimi K2.5
Joint Text-Vision
+
Agent Swarm
```

Resolve:

> **Agent can read not only text, but also screens, pictures, documents and perform parallel tasks.**

------------------------------------------------------------------------

## Phase 5: K3 Reconstruct Transformer 3 Scaling dimensions

``` text
                         Kimi K3
                            │
       ┌────────────────────┼────────────────────┐
       │                    │                    │
    Sequence              Depth                Width
       │                    │                    │
       ▼                    ▼                    ▼
KDA + Gated MLA          AttnRes        Stable LatentMoE
       │                    │                    │
       └────────────────────┼────────────────────┘
                            │
                       MoonViT-V2
                            │
                      1M Context
                            │
               General / Coding / Agentic RL
                            │
                            ▼
                 Open Frontier Intelligence
```

And finally, it can be summed up in one sentence.

> **Mooncake solves how to service the long-term context; MoBA solves how to count how; MLA solves how KV is missing; Kimi k1.5 solves how "Ressoning" is strengthened by Scaling RL; K2 pushes 1T MoE to Agent with Muonclip and Agent RL; K2.5 integrates visual and Agent Swarm into the unified system; Kimi Linear transforms most historical information from KV Cache to fixed size recurrent state; K3 uses KDA+ Gated MLA to process serial dimensions, Attenment Processing Studies to depth, Stable Latent MoE to width, to re-enactivate MoonViT-V2 and Large Agenic RL, to push Kimi towards BDA + Gate MLA, 104M tractor, and to activate the original Mode.**
