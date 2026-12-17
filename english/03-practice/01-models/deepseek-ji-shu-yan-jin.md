<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/DeepSeek%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md -->

# How DeepSeek models changed

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/DeepSeek%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B.md)

Compare two versions on the same task. Look for changes in attention, expert selection and training. Keep architecture changes separate from test scores.

**Discuss**  Which change affects the work required for a single token?

---

> From DeepSeekMoE, MLA, FP8, MTP, GRPO, to DSA, mHC, DeepSeek-V4 and Agenic Intelligence

---

# Number one: Main model evolution

## First, look at the whole picture: DeepSeek, what's the problem?

DeepSeek's technological evolution is not simple:

```text
V1 → V2 → V3 → R1 → V3.2 → V4
```

To be more precise, it is a continuous optimization around several core issues:

| Core issues | DeepSeek Technology | One word. |
| --- | --- | --- |
| **How do you make the models big?** | DeepSeekMoE | The total parameter is large, each Token is less active |
| **How did you save the KV?** | MLA | Compress KV |
| **How does the context work?** | NSA → DSA → CSA/HCA | From All to Selection, Compression and Drill Count |
| **How can a supermodel be saved?** | FP8 → FP4 QAT | Less precision training |
| **MoE, how do you do that?** | Aux-loss-free Load Balancing | Experts load equal but less interference with the main mission |
| **How can generation be more efficient?** | MTP | And predict a lot of futures, Token. |
| **How do you know how to do that?** | GRPO → R1-Zero → R1 | Stimulate Reasoning with RL |
| **From Reasoning to Agent?** | V3.2 Agentic RL | Reasoning + Tool Use |
| **How do we get the message from the deep web?** | mHC | Upgrade Regular Compliance |
| **How do millions of contexts land?** | V4 Hybrid Attention | Compression + Sparse + Dense |

The whole route can be understood as:

```text
It's big.
  ↓
I can save it.
  ↓
It's working.
  ↓
You're a good teacher.
  ↓
Nice and steady.
  ↓
It's a theory.
  ↓
You use tools.
  ↓
Support 1M Context
```

---

## II. DeepSeek Main Model Timeline

This article retains only the "official master model" and does not mix independent research papers such as NSA, mHC and Muon into the version line.

```text
2024.01
DeepSeek LLM
Scaling Law
     │
     ▼
2024.05
DeepSeek-V2
DeepSeekMoE + MLA
"Less activated + Save KV"
     │
     ▼
2024.12
DeepSeek-V3
MLA + MoE
FP8 + MTP + Aux-loss-free
"You're a good teacher. + Nice and steady."
     │
     ├───────────────┐
     │               │
     │               ▼
     │          2025.01
     │        DeepSeek-R1
     │        GRPO + RL
     │         "It's a theory."
     │               │
     └───────┬───────┘
             ▼
          2025.12
       DeepSeek-V3.2
             │
            DSA
      Scalable RL
   Agentic Task Synthesis
             │
       "Context +
       Reasoning Agent"
             │
             ▼
          2026
       DeepSeek-V4
             │
        CSA + HCA
           mHC
          Muon
        FP4 QAT
             │
             ▼
        1M Context
```

---

## Key papers / Timeline for Technical Reports

| Time | Model / Technology | Type | Papers / Technical reports | arXiv | Core technology |
| --- | --- | --- | --- | --- | --- |
| 2024.01 | **DeepSeek LLM** | Main Model | *DeepSeek LLM: Scaling Open-Source Language Models with Longtermism* | [2401.02954](https://arxiv.org/abs/2401.02954) | Scaling Law, SFT, DPO |
| 2024.01 | **DeepSeekMoE** | Independent technical paper | *DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models* | [2401.06066](https://arxiv.org/abs/2401.06066) | Fine-Grained Experts, Shared Experts |
| 2024.02 | **DeepSeekMath** | Math / RL | *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* | [2402.03300](https://arxiv.org/abs/2402.03300) | **GRPO** |
| 2024.05 | **DeepSeek-V2** | Main Model | *DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model* | [2405.04434](https://arxiv.org/abs/2405.04434) | **MLA + DeepSeekMoE + 128K** |
| 2024.12 | **DeepSeek-V3** | Main Model | *DeepSeek-V3 Technical Report* | [2412.19437](https://arxiv.org/abs/2412.19437) | **MTP, FP8, Aux-loss-free, MLA, MoE** |
| 2025.01 | **DeepSeek-R1** | Reasoning / RL | *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning* | [2501.12948](https://arxiv.org/abs/2501.12948) | **R1-Zero, GRPO, Cold Start, Multi-stage RL** |
| 2025.02 | **NSA** | Independent research papers | *Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention* | [2502.11089](https://arxiv.org/abs/2502.11089) | Compression + Selection + Local Attention |
| 2025.09 | **V3.2-Exp** | Main Model Experiment | DeepSeek official technical release | — | **DSA First Public** |
| 2025.12 | **DeepSeek-V3.2** | Main Model | *DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models* | [2512.02556](https://arxiv.org/abs/2512.02556) | **DSA, Scalable RL, Agentic Task Synthesis** |
| 2025.12 | **mHC** | Independent framework paper | *mHC: Manifold-Constrained Hyper-Connections* | [2512.24880](https://arxiv.org/abs/2512.24880) | **Deep Stream / Resicual Upgrade** |
| 2026.06 | **DeepSeek-V4** | Main Model | *DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence* | [2606.19348](https://arxiv.org/abs/2606.19348) | **CSA + HCA, mHC, Muon, FP4 QAT, 1M Context** |

---

## DeepSeek LLM: Building Scaling Methodologies

### 4.1 Articles

**DeepSeek LLM: Scaling Open-Source Language Models with Longtermism**

https://arxiv.org/abs/2401.02954

The focus of this phase is not on MLA, DSA, but on building a basic model extension:

```text
Scaling Law
    +
Data Scaling
    +
7B / 67B
    +
SFT
    +
DPO
```

One sentence:

> **DeepSeek LLM: How should the model be extended and trained first?**

---

## V. DeepSeek-V2: DeepSeek backbone configuration

### 5.1 Articles

**DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model**

https://arxiv.org/abs/2405.04434

Two core key words for V2:

```text
                 DeepSeek-V2
                      │
            ┌─────────┴─────────┐
            │                   │
           MLA             DeepSeekMoE
            │                   │
         Save KV              Less activated arguments
```

Model size:

```text
236B Total Parameters
21B Active Parameters
128K Context
```

From this generation onwards, DeepSeek's successor backbone can be summarized as follows:

> **MLA + DeepSeekMoE**

---

## DeepSeek-V3: From structural innovation to system-level efficiency optimization

### 6.1 Technical report

**DeepSeek-V3 Technical Report**

https://arxiv.org/abs/2412.19437

V3 Continuation of use:

```text
MLA
+
DeepSeekMoE
```

At the same time, add the following:

```text
                   DeepSeek-V3
                        │
          ┌─────────────┼─────────────┐
          │             │             │
         FP8           MTP      Aux-loss-free
          │             │       Load Balancing
          │             │             │
        You know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know, you know,
```

Model size:

```text
671B Total
37B Active
```

---

## DeepSeek-R1: From Architecure to Reasoning

### 7.1 Articles

**DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning**

https://arxiv.org/abs/2501.12948

R1 's innovation focus is not on redesigning Attention, but on:

> **Ressoning Capitality how to get out of intensive learning.**

Core route:

```text
DeepSeekMath
     │
    GRPO
     ▼
R1-Zero
     │
   Pure RL
     ▼
Reasoning Emergence
     │
     ▼
DeepSeek-R1
     │
Cold Start
+
Multi-stage RL
```

One sentence:

> **R1 changed not how Transformer calculated, but how the model learned to reason.**

---

## viii. DeepSeek-V3.2: Long Context + Age

### 8.1 Technical report

**DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models**

https://arxiv.org/abs/2512.02556

Three core breakthroughs for V3.2:

```text
                    DeepSeek-V3.2
                          │
            ┌─────────────┼──────────────┐
            │             │              │
           DSA       Scalable RL   Agentic Task
            │             │          Synthesis
            │             │              │
          Efficiency         Reasoning        Agent
```

It takes DeepSeek's main line from:

```text
Reasoning
   ↓
Answer
```

Advance to:

```text
Reasoning
   ↓
Tool Call
   ↓
Observation
   ↓
Reasoning
   ↓
Action
```

One sentence:

> **V3.2: Addressing the efficiency of calculation of the long context and moving Reassoning to Agent.**

---

## ix. DeepSeek-V4: Millions of context architecture upgrades

### 9.1 Technical report

**DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence**

https://arxiv.org/abs/2606.19348

The focus of V4 is not simply to pull Text Windows to 1M, but to redesign the context cost structure:

```text
DeepSeek-V4
     │
 ┌───┼───────────────┐
 │   │               │
CSA HCA             mHC
 │   │               │
 └─Hybrid Attention──┘
         │
        Muon
         │
      FP4 QAT
         │
         ▼
     1M Context
```

The core ideas of the V4 can be summarized as follows:

> **Reduces the sequence expression and then combines Sparse with Dense Attention.**

---

# Title II: Core technical specialization

# X. MOE: How can models be "big and cost-effective"

## 10.1 DeepSeekMoE Original paper

**DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models**

https://arxiv.org/abs/2401.06066

There are two core innovations:

```text
Fine-Grained Expert Segmentation
+
Shared Expert Isolation
```

---

## 10.2 Fine-Grained Expert Segmentation

MoE:

```text
Expert 1         Expert 2         Expert 3
████████         ████████         ████████
```

DeepSeekMoE:

```text
E1  E2  E3  E4    E5  E6  E7  E8
██  ██  ██  ██    ██  ██  ██  ██
```

Dismantling larger experts into more finer particle sizes, allowing Router to form more flexible combinations.

One sentence:

> **The experts are more detailed and the professional division of labour is clearer.**

---

## 10.3 Shared Expert Isolation

```text
                   MoE
                    │
            ┌───────┴───────┐
            │               │
      Shared Experts   Routed Experts
            │               │
         Public knowledge and expertise
```

One sentence:

> **DeepSeekMoE = expert disaggregation + independent public expert.**

---

## 10.4 MoE Technological Evolution

```text
Normal MoE
   │
   ▼
DeepSeekMoE
   │
   ├─ Fine-Grained Experts
   └─ Shared Experts
   │
   ▼
DeepSeek-V2
236B / 21B Active
   │
   ▼
DeepSeek-V3
671B / 37B Active
   │
   ├─ Auxiliary-Loss-Free
   └─ Node-Limited Routing
   │
   ▼
DeepSeek-V4
Larger. MoE
```

The core logic has remained unchanged:

> **The total parameters are growing, but one Token actually activates only a part of them.**

---

# XI. Attention: How does the long context evolve

This is the most important line in DeepSeek's technology system.

```text
                DeepSeek Long Context Evolution

MHA
 │
 │ Save All + All of it.
 ▼
MLA · DeepSeek-V2
 │
 │ Compression KV
 ▼
"Save"
 │
 ▼
NSA · Research
 │
 │ Compression
 │ Selection
 │ Sliding Window
 ▼
Sparse Attention Explore
 │
 ▼
DSA · DeepSeek-V3.2
 │
 │ Lightning Indexer
 │ Top-K
 ▼
"Don't count."
 │
 ▼
CSA + HCA · DeepSeek-V4
 │
 ├─────────────┐
 │             │
 ▼             ▼
CSA           HCA
 │             │
Compression+Sparse   Hard compression+Dense
 │             │
 └──────┬──────┘
        ▼
Hybrid Attention
        │
        ▼
    1M Context
```

---

## 11.1 MLA: Solving KV Cache is too big

MLA:

**Multi-head Latent Attention**

Source:

**DeepSeek-V2**

https://arxiv.org/abs/2405.04434

MHA:

```text
Token
 │
 ├──────── K ─────────→ KV Cache
 │
 └──────── V ─────────→ KV Cache
```

MLA:

```text
K / V
 │
 ▼
Low-Rank Compression
 │
 ▼
Latent Representation
 │
 ▼
KV Cache
```

One sentence:

> **MLA: Not less, but less.**

Special distinctions need to be made:

```text
MLA ≠ KV Cache Quantization
```

MLA is:

> The lower dimension of the architecture is the compression.

KV Quantification is:

```text
FP16 → FP8 → INT8 → INT4
```

is a numerically accurate compression.

---

## 11.2 NSA: Exploration of Sparky Attention

Papers:

**Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention**

https://arxiv.org/abs/2502.11089

Core structure:

```text
                     Query
                       │
         ┌─────────────┼─────────────┐
         │             │             │
         ▼             ▼             ▼
   Compression      Selection    Sliding Window
         │             │             │
     Global compression, focus selection, local information
         │             │             │
         └─────────────┼─────────────┘
                       ▼
                Sparse Attention
```

One sentence:

> **NSA: The whole world is looking down + the focus is on looking + looking directly around.**

Attention needs to be paid to:

```text
NSA ≠ DSA
```

The NSA is more suitable for positioning as:

> **DeepSeek's major independent research exploration in the direction of Sparse Attention.**

Instead of an " alternative node" in the main model version chain.

---

## 11.3 DSA: Solve Attention

DSA:

**DeepSeek Sparse Attention**

Official origin:

**DeepSeek-V3.2**

https://arxiv.org/abs/2512.02556

Core:

```text
Query
  ↓
Lightning Indexer
  ↓
Token Importance Score
  ↓
Top-K
  ↓
Sparse Attention
```

One sentence:

> **DSA: Pick important Token look.**

---

## 11.4 MLA Relationship to DSA

It's the easiest place to confuse.

```text
                    Context Cost
                         │
            ┌────────────┴────────────┐
            │                         │
       KV Cache Too big.             Attention It's too expensive.
            │                         │
            ▼                         ▼
           MLA                       DSA
            │                         │
          We're missing it. We're missing it.
```

So:

> **MLA solves how much is saved, and DSA solves how much.**

The two are not substitutes, but synergies.

---

## 11.5 CSA: Compress first, then focus.

CSA:

**Compressed Sparse Attention**

Source:

**DeepSeek-V4**

https://arxiv.org/abs/2606.19348

It can be understood that:

```text
1M Tokens
    ↓
Sequence / Token Compression
    ↓
Compressed Representation
    ↓
Sparse Selection
    ↓
DSA
    ↓
Attention
```

One sentence:

> **CSA: Compress first, then pick it up.**

---

## 11.6 HCA: Press harder, then look at the whole picture.

HCA:

**Heavily Compressed Attention**

```text
Original Sequence
      ↓
Heavy Compression
      ↓
Short Global Representation
      ↓
Dense Attention
```

So:

```text
CSA
Compression
 ↓
Sparse


HCA
Hard compression
 ↓
Dense
```

One sentence:

> **HCA: Press harder and look at it all.**

---

## 11.7 Why would V4 want Hybrid Attention?

If all Sparks:

```text
Sparse
Sparse
Sparse
Sparse
```

Efficient, but possibly losing part of the global message.

If all Dense:

```text
Dense
Dense
Dense
Dense
```

Global information is complete, but 1MContext is too expensive to calculate.

So V4 uses:

```text
CSA
 │
CSA
 │
HCA
 │
CSA
 │
CSA
 │
HCA
 │
...
```

Core ideas:

> **Most layers seek efficiency while retaining global information channels.**

---

## 11.8 Evolution into a summary

```text
MHA
All of it. All of it.

↓

MLA
They're holding them together. They're still looking.

↓

DSA
Compressed storage and focused attention.

↓

CSA / HCA
Compress the sequence first.
And decide whether to look at it or to look at it all.
```

---

# XII. Training: How can models be more efficient?

The training efficiency line proposal is separated from mHC, which is part of the network connection structure and not the Optimizer/ Precision technology.

---

## 12.1 FP8: Low precision training

Main sources:

**DeepSeek-V3 Technical Report**

https://arxiv.org/abs/2412.19437

Precision evolution:

```text
FP32
 ↓
BF16 / FP16
 ↓
FP8
```

Objectives:

```text
GPU memory ↓
Bandband ↓
Communications ↓
Costing ↓
```

One sentence:

> **FP8: Making megamodels more expensive for training.**

---

## 12.2 Auxiliary-Loss-Free Load Balancing

MoE is prone to an uneven load of experts:

```text
Expert 1 ███████████████
Expert 2 ██
Expert 3 █
Expert 4 █████
```

Traditional methods:

```text
Main Loss
   +
Auxiliary Balance Loss
```

Question:

> Auxiliary Los is too powerful to interfere with the main mission of the model.

DeepSeek-V3 writes:

**Auxiliary-Loss-Free Load Balancing**

One sentence:

> **Let Expert eat evenly, but try not to interfere with the model itself.**

---

## 12.3 Muon: Optimizer upgrade

DeepSeek-V4 uses Muon.

However, it needs to be emphasized that:

> **Muon is not the first of DeepSeek.**

Representative ' s paper:

**Muon is Scalable for LLM Training**

https://arxiv.org/abs/2502.16982

Route:

```text
AdamW
  ↓
Muon
  ↓
DeepSeek-V4
```

One sentence:

> **Muon: Improve the efficiency of training in large models by means of updates more appropriate to the matrix parameters.**

---

## 12.4 FP8 → FP4 QAT

DeepSeek's low-precision route:

```text
BF16
 │
 ▼
DeepSeek-V3
FP8 Training
 │
 ▼
DeepSeek-V4
FP4 QAT
```

Misstatements need to be avoided:

> "V4 Training in the use of FP4 for the entire model."

More precisely understood:

> **V4 Introduction of FP4 Quantification-Aware Training to a key path or weight suitable for low accuracy.**

---

# XIII. Introduction: How can models be more efficient

## 13.1 MTP

MTP:

**Multi-Token Prediction**

Source:

**DeepSeek-V3 Technical Report**

https://arxiv.org/abs/2412.19437

Traditional:

```text
Token N
  ↓
Projections N+1
```

MTP:

```text
Token N
  │
  ├── N+1
  ├── N+2
  └── ...
```

It begins with:

> **Training objectives.**

Role:

```text
Next-Token Prediction
        ↓
Multi-Token Prediction
        ↓
More training signals.
        +
Services available Speculative Decoding
```

One sentence:

> **MTP: One learning predicts multiple futures Token.**

---

# XIV. DIPH Scaling: How do you get the message when the model is deep?

This recommendation is independent.

```text
                Model scale extension

          ┌──────────┴──────────┐
          │                     │
 Sequence Length             Model Depth
          │                     │
          ▼                     ▼
 MLA / DSA / CSA-HCA           mHC
          │                     │
  Token ↔ Token             Layer ↔ Layer
```

---

## 14.1 mHC

Papers:

**mHC: Manifold-Constrained Hyper-Connections**

https://arxiv.org/abs/2512.24880

Evolution:

```text
Residual Connection
       ↓
Hyper-Connections
       ↓
Manifold Constraint
       ↓
mHC
```

It addresses:

> How to maintain stability and training stability after the Hyper-Connactions expand the inter-layered flow of information.

One sentence:

> **mHC: Upgrade the information highway between Layer and Layer.**

---

# 15 Ressoning: How does the reasoning work?

```text
DeepSeekMath
2024
 │
GRPO
 │
 ▼
DeepSeek-R1-Zero
 │
Pure RL
 │
 ▼
Reasoning Emergence
 │
 ▼
DeepSeek-R1
 │
Cold Start
+
Multi-stage RL
 │
 ▼
DeepSeek-V3.2
 │
Scalable RL
```

---

## 15.1 GRPO

Original source:

**DeepSeekMath**

https://arxiv.org/abs/2402.03300

I'm not a DeepSeek-R1.

GRPO:

**Group Relative Policy Optimization**

Traditional PPO:

```text
Policy Model
     +
Reward Model
     +
Critic / Value Model
```

GRPO:

```text
                    Question
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
      Response 1   Response 2   Response 3
          │            │            │
        Reward       Reward       Reward
          │            │            │
          └────────────┼────────────┘
                       ▼
               Group Relative
                  Advantage
```

One sentence:

> **The same question generates a few answers and who is better in the group.**

---

## 15.2 R1-Zero:Pure RL

```text
Base Model
    ↓
Large-Scale RL
    ↓
Reasoning
```

During the course of training:

```text
Long Reasoning
     │
     ├── Reflection
     ├── Verification
     ├── Error Correction
     └── Strategy Change
```

Namely:

> **Reasoning Emergence**

But at the same time there are:

- Poor readability
- Language mix
- Output structure unstable

---

## 15.3 R1:Cold Start + Multi-stage RL

```text
Base Model
    ↓
Cold Start Data
    ↓
Reasoning RL
    ↓
Rejection Sampling
    ↓
SFT
    ↓
RL
    ↓
DeepSeek-R1
```

One sentence:

> **Cold Start + RL, which allows the ability to reason to change from "emerging" to "more stable available".**

---

# XVI. Agent: From the inference to the work.

Don't repeat it again, R1, but emphasis on changes in the boundaries of capabilities.

```text
Reasoning
DeepSeek-R1
    │
    ▼
Reasoning + Tool Use
DeepSeek-V3.2
    │
    ▼
Agentic Intelligence
DeepSeek-V4
```

Changes in capacity:

```text
R1:

Reasoning
   ↓
Answer
```

And it's gonna be:

```text
V3.2 / V4:

Reasoning
   ↓
Tool
   ↓
Observation
   ↓
Reasoning
   ↓
Action
```

V3.2 for:

**Large-Scale Agentic Task Synthesis Pipeline**

It can be abstracted into:

```text
Environment
+
Tools
+
Goal
+
Multi-step Interaction
```

One sentence:

> **From "will want" to "do it."**

---

# Title III: Specialized models and branches

# XVII. Code branch

## 17.1 DeepSeek-Coder

Papers:

**DeepSeek-Coder: When the Large Language Model Meets Programming — The Rise of Code Intelligence**

https://arxiv.org/abs/2401.14196

Characteristics:

- 1.3B–33B
- 2T Tokens
- Project-Level Code Corpus
- Fill-in-the-Middle
- 16K Context

---

## 17.2 DeepSeek-Coder-V2

Papers:

**DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence**

https://arxiv.org/abs/2406.11931

Coder-V2 is based on the DeepSeek-V2 architecture and therefore inherits:

```text
DeepSeekMoE
+
MLA
```

At the same time:

```text
Programming Languages
86
 ↓
338

Context
16K
 ↓
128K
```

Code Route:

```text
DeepSeek-Coder
      ↓
DeepSeek-Coder-V2
      ↓
Reasoning Coding
      ↓
Agentic Coding
```

---

# XVIII. Math / Formal Reasoning Branch

## 18.1 DeepSeekMath

Papers:

**DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models**

https://arxiv.org/abs/2402.03300

Core:

> **GRPO**

---

## 18.2 DeepSeek-Prover

Papers:

**DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data**

https://arxiv.org/abs/2405.14333

Keywords:

> **Lean 4 + Mass Synthetic Proof Data**

---

## 18.3 DeepSeek-Prover-V1.5

Papers:

**DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search**

https://arxiv.org/abs/2408.08152

Core:

```text
Proof Assistant Feedback
+
Reinforcement Learning
+
Monte-Carlo Tree Search
```

---

## 18.4 DeepSeek-Prover-V2

Papers:

**DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition**

https://arxiv.org/abs/2504.21801

Core:

```text
Complex Theorem
      ↓
Subgoal Decomposition
      ↓
Goal 1 / Goal 2 / Goal 3
      ↓
RL
      ↓
Formal Proof
```

The whole math route:

```text
DeepSeekMath
     │
    GRPO
     │
     ├────────────→ DeepSeek-R1
     │
     └────────────→ DeepSeek-Prover
                        ↓
                  Prover-V1.5
                   RL + MCTS
                        ↓
                  Prover-V2
             Subgoal Decomposition
                      + RL
```

---

# XIX. Multimodular Branches

DeepSeek's multi-module can be divided into two:

```text
               DeepSeek Multimodal
                       │
            ┌──────────┴──────────┐
            │                     │
           VL                   Janus
            │                     │
        Understand, understand, understand. + Generate
```

---

## 19.1 DeepSeek-VL

Papers:

**DeepSeek-VL: Towards Real-World Vision-Language Understanding**

https://arxiv.org/abs/2403.05525

Core:

**Hybrid Vision Encoder**

The main objectives are:

```text
OCR
PDF
Chart
Screenshot
Natural Image
Document
```

Objectives:

```text
High-Resolution Details
+
Semantic Information
```

One sentence:

> **Sees the details and understands the semantics.**

---

## 19.2 DeepSeek-VL2

Papers:

**DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimodal Understanding**

https://arxiv.org/abs/2412.10302

Visual side:

```text
Dynamic Tiling
```

Language side:

```text
DeepSeekMoE
+
MLA
```

One sentence:

> **MoE and MLA in the DeepSeek text model start migrating to a polymodular.**

---

## 19.3 Janus

Papers:

**Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation**

https://arxiv.org/abs/2410.13848

Traditional unity multimodules:

```text
Same Visual Encoder
       │
       ├─ Understanding
       └─ Generation
```

Janus:

```text
                 Unified Transformer
                       ▲
             ┌─────────┴─────────┐
             │                   │
      Understanding          Generation
         Encoder               Encoder
```

One sentence:

> **Understands and generates different visual encoded paths, then integrates into Transformer.**

---

## 19.4 Janus-Pro

Papers:

**Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling**

https://arxiv.org/abs/2501.17811

Core:

```text
Better Training Strategy
+
More Data
+
Model Scaling
```

It also strengthens:

```text
Image Understanding
+
Image Generation
```

---

# Title IV: Summary and Index to Papers

# XX. DeepSeek complete technology tree

```text
                               DeepSeek
                                  │
       ┌──────────────────────────┼──────────────────────────┐
       │                          │                          │
     Model                    Reasoning                  Specialist
       │                          │                          │
DeepSeek LLM               DeepSeekMath                    │
       │                      GRPO                          │
       ▼                          │                          │
DeepSeekMoE                     ▼                          │
       │                  DeepSeek-R1                      │
       │                          │                          │
       ▼                          │                          │
DeepSeek-V2                      │                          │
       │                          │                          │
   MLA + MoE                     │                          │
       │                          │                          │
       ▼                          │                          │
DeepSeek-V3                      │                          │
       │                          │                          │
FP8 + MTP + Aux-free            │                          │
       │                          │                          │
       └──────────────┬───────────┘                          │
                      ▼                                      │
               DeepSeek-V3.2                                │
                      │                                      │
          ┌───────────┼─────────────┐                        │
          │           │             │                        │
         DSA      Scalable RL   Agentic Data                 │
          │           │             │                        │
          └───────────┼─────────────┘                        │
                      ▼                                      │
                 Reasoning Agent                             │
                      │                                      │
                      ▼                                      │
                DeepSeek-V4                                  │
                      │                                      │
            ┌─────────┼─────────┐                            │
            │         │         │                            │
           CSA       HCA       mHC                           │
            │         │         │                            │
            └──Hybrid Attn──────┘                            │
                      │                                      │
                 Muon + FP4                                  │
                      │                                      │
                  1M Context                                  │
                      │                                      │
                 Agentic Coding                               │
                                                             │
            ┌────────────────────┬────────────────────────────┤
            │                    │                            │
          Code                 Math                       Multimodal
            │                    │                            │
     DeepSeek-Coder       DeepSeek-Prover               DeepSeek-VL
            │                    │                            │
        Coder-V2           Prover-V1.5                      VL2
                                 │
                             Prover-V2

Multimodal Generation Branch:

Janus
  ↓
Janus-Pro
```

---

# ARRANGEMENTS BY CAPACITY

| Capacity | Technology | One word. |
| --- | --- | --- |
| **It's big.** | DeepSeekMoE | Expert Dismantling + Shared Express |
| **I can save it.** | MLA | Compress KV |
| **Count it fast.** | DSA | It's important, Token. Look. |
| **Look away.** | CSA + HCA | Serial compression + Hybrid Attention |
| **You're a good teacher.** | FP8 / FP4 QAT | Less precision training |
| **Nice and steady.** | Aux-loss-free | Expert load balance |
| **Deep down, it's steady.** | mHC | Upgrade Trans-Streak |
| **Learn more.** | MTP | Multi Token Forecast |
| **It's a theory.** | GRPO + R1 | RL Exciting |
| **I do things.** | Agentic RL | Reasoning + Tool Use |

---

# XXII. Summary of the sentence on key technologies

## DeepSeekMoE

> **Expert breakdown + shared by public experts.**

## MLA

> **Not less, but less.**

## FP8

> **It's a lot easier to train a megamodel with lower precision.**

## Auxiliary-Loss-Free

> **Let Expert eat evenly and try not to interfere with the main mission.**

## MTP

> **One learning predicts more than one future, Token.**

## GRPO

> **The same question generates a few answers and who is better in the group.**

## R1

> **Put Reasoning capabilities out through the big RL.**

## NSA

> **Global compression looks + focus on looking + look directly around.**

## DSA

> **Pick the important Token look.**

## mHC

> **Upgrade the information highway between Layer and Layer.**

## CSA

> **Compress, then focus.**

## HCA

> **More pressure, look at it all again.**

## DeepSeek-V4

> **Compress +Sparse + Dense Hybrid to make millions of context more economical.**

---

# xxiii. Full index of papers / technical reports

## A. Main model and core architecture

| Time | Papers / Technical reports | Core technology |
| --- | --- | --- |
| 2024.01 | [DeepSeek LLM](https://arxiv.org/abs/2401.02954) | Scaling Law, SFT, DPO |
| 2024.01 | [DeepSeekMoE](https://arxiv.org/abs/2401.06066) | Fine-Grained Experts, Shared Experts |
| 2024.05 | [DeepSeek-V2](https://arxiv.org/abs/2405.04434) | MLA + DeepSeekMoE |
| 2024.12 | [DeepSeek-V3](https://arxiv.org/abs/2412.19437) | FP8 + MTP + Aux-loss-free |
| 2025.01 | [DeepSeek-R1](https://arxiv.org/abs/2501.12948) | GRPO + Pure RL + Cold Start |
| 2025.02 | [Native Sparse Attention](https://arxiv.org/abs/2502.11089) | NSA |
| 2025.12 | [DeepSeek-V3.2](https://arxiv.org/abs/2512.02556) | DSA + Scalable RL + Agentic Task Synthesis |
| 2025.12 | [mHC](https://arxiv.org/abs/2512.24880) | Hyper-Connections / Depth Scaling |
| 2026.06 | [DeepSeek-V4](https://arxiv.org/abs/2606.19348) | CSA + HCA + mHC + Muon + FP4 QAT + 1M |

---

## B. Reasoning / Math

| Time | Papers | Core technology |
| --- | --- | --- |
| 2024.02 | [DeepSeekMath](https://arxiv.org/abs/2402.03300) | GRPO |
| 2024.05 | [DeepSeek-Prover](https://arxiv.org/abs/2405.14333) | Synthetic Formal Proof Data |
| 2024.08 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) | RL + Proof Assistant + MCTS |
| 2025.04 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) | Subgoal Decomposition + RL |

---

## C. Code

| Time | Papers | Core technology |
| --- | --- | --- |
| 2024.01 | [DeepSeek-Coder](https://arxiv.org/abs/2401.14196) | Project-Level Code Corpus, FIM |
| 2024.06 | [DeepSeek-Coder-V2](https://arxiv.org/abs/2406.11931) | MoE + MLA + 128K |

---

## D. Multimodal

| Time | Papers | Core technology |
| --- | --- | --- |
| 2024.03 | [DeepSeek-VL](https://arxiv.org/abs/2403.05525) | Hybrid Vision Encoder |
| 2024.10 | [Janus](https://arxiv.org/abs/2410.13848) | Decoupled Visual Encoding |
| 2024.12 | [DeepSeek-VL2](https://arxiv.org/abs/2412.10302) | Dynamic Tiling + MoE + MLA |
| 2025.01 | [Janus-Pro](https://arxiv.org/abs/2501.17811) | Unified Understanding + Generation |

---

## E. Optimizer / Infrastructure

| Time | Papers | Core technology |
| --- | --- | --- |
| 2025.02 | [Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982) | Muon Scaling |
| 2025.05 | [Insights into DeepSeek-V3](https://arxiv.org/abs/2505.09343) | MLA, MoE, FP8, hardware co-design, network roll-up |

---

# XXIV. Course recommendations: thesis at three levels

## Level A: Chief of Staff

1. **DeepSeekMoE**
2. **DeepSeekMath**
3. **DeepSeek-V2**
4. **DeepSeek-V3**
5. **DeepSeek-R1**
6. **Native Sparse Attention**
7. **DeepSeek-V3.2**
8. **mHC**
9. **DeepSeek-V4**

These papers basically form the core technical skeleton of DeepSeek.

---

## Level B: presentation of thematic courses

- DeepSeek-Coder
- DeepSeek-Coder-V2
- DeepSeek-Prover
- DeepSeek-Prover-V1.5
- DeepSeek-Prover-V2
- DeepSeek-VL
- DeepSeek-VL2
- Janus
- Janus-Pro

---

## Level C: background supplement

- DeepSeek LLM
- Muon is Scalable for LLM Training
- Insights into DeepSeek-V3

These are better used as background information for Scaling, Optimizer, Infrastructure, etc.

---

# XXV. FINAL SUMMARY

The technology evolution of DeepSeek can be condensed into:

```text
It's big.
DeepSeekMoE
     ↓
I can save it.
MLA
     ↓
You're a good teacher.
FP8
     ↓
Nice and steady.
Aux-loss-free
     ↓
Learn more. / Push fast.
MTP
     ↓
It's a theory.
GRPO + R1
     ↓
It's got a long context.
DSA
     ↓
Millions of context is more economical
CSA + HCA
     ↓
Deeper model information flows more steadily.
mHC
     ↓
Thinking, calling tools, carrying out tasks.
Agentic RL + DeepSeek-V4
```

So DeepSeek's real evolution is not simple:

```text
V1 → V2 → V3 → V4
```

It's a couple of synergetic technical routes:

```text
MoE:
DeepSeekMoE → V2 → V3 → V4

Attention:
MLA → DSA → CSA / HCA
        ↑
      NSA Research

Training:
FP8 → Muon / FP4 QAT

Depth Scaling:
Residual → Hyper-Connections → mHC

Reasoning:
GRPO → R1-Zero → R1 → Scalable RL

Agent:
Reasoning → Tool Use → Agentic Task Synthesis

Code:
Coder → Coder-V2 → Agentic Coding

Math:
DeepSeekMath → Prover → R1

Multimodal:
VL → VL2
Janus → Janus-Pro
```

Finally, it can be summed up in one sentence:

> **DeepSeekMoE addresses "models are too big to count"; MLA addresses "KV is too big"; FP8 and Auxiliary-Loss-Free addresses "super-MoE training"; MTP increases future Token learning and accelerates supported reasoning; GRPO and R1 resolves "Reasoning how"; DSA addresses "Attention too long;" CSA/HCA further presses and Sparse/Dense Hybrid, and keeps the calculation of millions of Token and KV costs down; mHC improves trans-layer information transmission from the depth of the model, ultimately allowing DeepSeek to move further from the large-language model to the lateral Reasoning Agent.**
