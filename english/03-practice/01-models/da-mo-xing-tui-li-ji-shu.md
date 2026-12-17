<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%8A%80%E6%9C%AF.md -->

# How a model generates a reply

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8E%A8%E7%90%86%E6%8A%80%E6%9C%AF.md)

During prefill, the engine reads the prompt. During decode, it uses the stored keys and values to generate more tokens. A long prompt and a long answer put pressure on different stages.

**Discuss**  What would you measure if users say the reply starts slowly?

---

> This paper is oriented towards a large model course, focusing on the main line at the centre of the larger model's reasoning, and does not allow for too many bottom-up optimization details.
>
> The core answer was five questions:
>
> 1.  What's the big model reasoning?
> 2.  Prefill / Decode, what are the two phases?
> 3.  How can the reasoning performance of the large model be measured?
> 4.  What are TensorRT-LLLM, vLM, SSGLang?
> 5.  Why are there more concerns about the separation of Prefil / Decode now?

------------------------------------------------------------------------

## I. WHAT'S A BIG MODEL ELECTION?

The model parameters are basically fixed when the large model training is completed. User input
Prompt, the model predicts the next Token from the front to the computation, and eventually produces an answer, and this is the process.
**LLM Reference**.

For Decoder-only LLM, text generation is usually self-repeated:

``` text
Prompt
  │
  ▼
Projections Token 1
  │
  ▼
Projections Token 2
  │
  ▼
Projections Token 3
  │
  ▼
 ...
```

The model does not generate the entire response at once, but is being implemented on an ongoing basis:

``` text
Context
    ↓
Transformer Forward
    ↓
Projections Next Token
    ↓
Add Context
    ↓
Keep predicting.
```

From a systematic implementation perspective, this process can be further divided into two very important phases:

``` text
Prefill + Decode
```

------------------------------------------------------------------------

## II. Two phases of the larger model reasoning: Prefill / Decode

### 1. Prefill and Decode

This is 2023. **SARATHI** Thesis as Prefill / Decode
Representative sources of the two-stage divide.

#### Representational papers

**SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills(2023)**

Papers:

https://arxiv.org/abs/2308.16369

SARATHI clearly describes LLM reference as two different stages:

``` text
                         LLM Inference
                              │
                 ┌────────────┴────────────┐
                 ▼                         ▼
            Prefill Phase             Decode Phase
                 │                         │
                 ▼                         ▼
          Processing Input Prompt          Self-repeal generation Output
                 │                         │
          More Token Parallel calculations Token Generate
```

It can be simply understood that:

> **Prefil: Read user input.**

> **Decode: Start with a Token and a Token site to generate answers.**

------------------------------------------------------------------------

### 2. Prefill phase

Assume the user enters a package containing a lot of Token Prompt:

``` text
Token 1
Token 2
Token 3
...
Token N
    │
    ▼
┌──────────────────┐
│    Transformer   │
│                  │
│  Deal with the whole thing. Prompt  │
└────────┬─────────┘
         │
         ├────────→ KV Cache
         │
         ▼
   First Output Token
```

Prefil, mainly:

1.  Process the whole Input Prompt;
2.  Transformer Forward;
3.  Generate follow-up required by Decode **KV Cache**;
4.  Generates the first output token.

A large number of Prompt Tokens in Prefill can calculate in parallel, and therefore usually have a higher GPU Company
Utilization factor.

SARATHI has a clear analysis of this feature: Prefil can be used effectively in smaller Batch.
GPU Compute, while Decode generates only one at each request
Token, the calculation utilization factor is significantly different.


#### What further does SARATHI say?

The value of SARATHI is not just a two-stage description of Prefil / Decode, but more importantly:**The two phases have distinct computational features and therefore require different approaches to movement control and optimization.**

| Dimensions | Prefill | Decode |
| --- | --- | --- |
| Deal with objects | All Known Prompt Token | One of the latest generation per round Token |
| Parallel features | Prompt Token is available in parallel | Single request for internalization Token self-return |
| KV Cache | Create and write history K/V | Read history K/V and add the latest K/V |
| Main performance indicators | TTFT | TPOT / TBT |

Therefore, the "slow response of models" requires further differentiation: it is a result of long input **Prefil, slow.**, or token-by-token generation resulting **Decode Slow**. The instruments for optimizing the two types of problems are different.

SARATHI further presents **Chunked Prefill** Mixed Schedules: Splits the longer Prefils into smaller Chink and executes it with Decode Token, making the GPU more even. This also provides a basis for a follow-up understanding of the separation of Continouous Batching from Prefill / Decode.

![Paper Figure 1: Compare normal iterative movement with chunked-prefil, decode-maximal watching](C:\Users\will\Downloads\assets\arXiv-2308.16369-v2.0-figure-1.png)

*Figure 1()[Source: SARATHI PDF Page 1](https://arxiv.org/pdf/2308.16369#page=1). The figure above will interpolate Prefil and Decode directly, and the current line will create Bubble; the figure below will cut Prefill into small blocks and will be executed with Decode Token, which will make GPU work more evenly.*

> One sentence:**Prefil is " Read the context in parallel, write KV Cache " , Decode is " Read the cache, write by Token " ; and they have different computational features, so there is a difference between movement control and optimization.**

------------------------------------------------------------------------

### 3. Decode Phase

Prefil produced the first output, and then the model entered Decode:

``` text
First Token
     │
     ▼
Decode
     │
     ▼
Token 2
     │
     ▼
Decode
     │
     ▼
Token 3
     │
     ▼
   ...
```

Decode is a typical self-regressive process:

> **Each time a new Token is generated, then the next Token is projected.**

Therefore:

``` text
Prefill
   ↓
Processing Prompt
   ↓
First Token
   ↓
Decode
   ↓
Token 2
   ↓
Token 3
   ↓
Token 4
   ↓
...
```

![img](C:\Users\will\Downloads\assets\d47179f14cc956af02601d3199726b59.png)


------------------------------------------------------------------------

### What is KV Cache?

Decode, for every token that comes out, needs to focus on the history ahead.

In Transformer Attention:

``` text
Attention(Q, K, V)
```

History Token has calculated Key and Valle without having to recalculate each time.

So the reasoning system saves them:

``` text
                     KV Cache

            ┌──────────────────────┐
            │ Token 1 → K1 / V1    │
            │ Token 2 → K2 / V2    │
            │ Token 3 → K3 / V3    │
            │ Token 4 → K4 / V4    │
            └──────────┬───────────┘
                       │
                       │ Reuse
                       ▼
                  Next Decode
```

That's it. **KV Cache**.

One sentence is understood:

> **KV Cache is to save Key / Value from history already calculated by Token for follow-up
> Decode is used directly to avoid double counting.**

So Prefill / Decode's relationship with KV Cache is:

``` text
                       Prompt
                         │
                         ▼
                  ┌─────────────┐
                  │   Prefill   │
                  └──────┬──────┘
                         │
                ┌────────┴────────┐
                ▼                 ▼
          First Token          KV Cache
                │                 │
                └────────┬────────┘
                         ▼
                  ┌─────────────┐
                  │   Decode    │
                  └──────┬──────┘
                         │
                         ▼
                   Output Tokens
```

KV Cache avoids a lot of double counting, but also uses the GPU display, so KV Cache
Management became one of the key issues of modern LLM Serving.

------------------------------------------------------------------------

## Key indicators for large model reasoning

The ultimate goal of the excellence of the reasoning framework is not"The more technology the better."Instead, it allows users to obtain lower delays while allowing the system to obtain higher levels of throughput.

It is proposed to focus on three indicators:

``` text
                LLM Inference Metrics
                         │
            ┌────────────┼────────────┐
            ▼            ▼            ▼
           TTFT         TPOT       Throughput
            │            │            │
            ▼            ▼            ▼
         First word speed, generation speed, system throughput.
```

------------------------------------------------------------------------

### 1. TTFT:Time To First Token

TTFT means:

> **From the time the user submits the request to the time the model returns to the first Token experience.**

``` text
User Request
     │
     ▼
  Prefill
     │
     ▼
First Token

<------ TTFT ------>
```

So TTFT is closely related to the Prefill phase.

User's visual feeling:

> "When did the first word start to appear when it was sent?"

------------------------------------------------------------------------

### 2. TPOT:Time Per Output Token

TPOT means:

> **After entering the generation phase, it takes an average of how long it takes to generate each follow-up Token.**

``` text
Token 1
  │
  ▼
Token 2
  │
  ▼
Token 3
  │
  ▼
Token 4
```

Therefore, the TOT is closely related to the Decode phase.

User's visual feeling:

> "After you start answering, how's it going?"

------------------------------------------------------------------------

### 3. Throughput: throughput

For online Serving, it is not enough to be fast enough for a single user.

The system also needs to consider:

> **The unit time can handle how many requests / how many tokens you generate.**

Common expressions include:

``` text
Tokens / second
Requests / second
```

Thus, three indicators can be easily matched:

| Indicators           | Questions answered                 | Main relevant phases     |
|----------------|----------------------------|------------------|
| **TTFT**       | How long have you been answering?             | Prefill          |
| **TPOT**       | How fast do you spit when you start answering?       | Decode           |
| **Throughput** | How many requests can the system serve at the same time?   | Whole Serving     |

## IV. A framework for the reasoning of mainstream mega-models

With the development of LLM Serving, multiple high-performance reasoning systems emerged.

The focus of the course was on:

``` text
                  LLM Inference / Serving
                           │
            ┌──────────────┼──────────────┐
            ▼              ▼              ▼
      TensorRT-LLM        vLLM          SGLang
```

There is already a considerable overlap in the functions of the three today and therefore should not be simply understood as three types of technology that are completely separate from each other.

The curriculum is more appropriate for understanding through their respective representative technical entry points.

------------------------------------------------------------------------

### 1. TensorRT-LLM

#### NVIDIA High Performance LLM Logic System

TensorRT-LLLM is an open source high performance reasoning library for large language models in NVIDIA.

Official technical documents:

https://nvidia.github.io/TensorRT-LLM/

NVIDIA official presentation:

https://developer.nvidia.com/tensorrt-llm

TensorRT-LLLM can be understood in the curriculum as:

> **Optimizing the whole house performance of LLM reasoning around NVIDIA GPU.**

``` text
                     LLM
                      │
                      ▼
                TensorRT-LLM
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
        Kernel    Quantization   Runtime
          │           │           │
          └───────────┼───────────┘
                      ▼
                 NVIDIA GPU
```

According to the NVIDIA official technical document, the current optimization capabilities offered by TensorRT-LLLM include:

-   Custom / Optimized Attention Kernels
-   Quantization
-   In-flight Batching
-   Paged KV Cache
-   KV Cache Reuse
-   Speculative Decoding
-   Parallelism
-   Disaggregated Serving

Therefore:

> **The representative character of TensorRT-LLLM is from Kernel to Runtime on NVIDIA GPU
> The whole-of-the-mart reasoning optimizes.**

------------------------------------------------------------------------

### 2. vLLM

vLM is the current very representative LLM Serving system.

#### Representational papers

**Efficient Memory Management for Large Language Model Serving with
PagedAttention(2023)**

Papers:

https://arxiv.org/abs/2309.06180

One of the core concerns of the vLM paper is:

> **The KV Cache is large and the length of each request changes dynamically, and traditional storage management can easily produce significant waste.**

To this end, it is proposed that:

#### PagedAttention

It is based on the idea of operating system Paging, which is part of KV Cache's management:

``` text
                KV Cache
                    │
                    ▼
              PagedAttention
                    │
                    ▼
             Block / Page
              Memory Mgmt
```

The traditional approach can be simply understood as:

``` text
Request A

┌──────────────────────────────┐
│           KV Cache           │
└──────────────────────────────┘

Needed a large, continuous storage area.
```

PagedAttention:

``` text
KV Cache

Block 1
Block 2
Block 3
Block 4
   │
   ▼
GPU Memory

┌───────┐      ┌───────┐
│Block 1│      │Block 3│
└───────┘      └───────┘

     ┌───────┐      ┌───────┐
     │Block 4│      │Block 2│
     └───────┘      └───────┘
```

Therefore:

> **vLM's most representative technical catcher is PagedAttention: through more efficient KV Cache memory management, Batch Capability and Serving Thoroughput.**

#### Thesis reads: vLLM - managing dynamics with PagedAttention KV Cache

##### Source

- Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, Ion Stoica,*Efficient Memory Management for Large Language Model Serving with PagedAttention*(SOSP 2023):[arXiv](https://arxiv.org/abs/2309.06180)｜[PDF](https://arxiv.org/pdf/2309.06180)
- vLM projects:[GitHub](https://github.com/vllm-project/vllm)

> **Thesis id:** arXiv:2309.06180  **Title of paper:** Efficient Memory Management for Large Language Model Serving with PagedAttention  **Author:** Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, Ion Stoica,2023  **Published:** 12 September 2023 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/2309.06180)｜[PDF](https://arxiv.org/pdf/2309.06180)

##### Core views

The key judgement of the vLM paper is:**LLM service is often limited by KV Cache 's active storage capacity, rather than by GPU 's computing power.** The KV Cache of each request will be released as it generates dynamic growth and after the request is completed; if managed in a manner that still "prescribes a large number of continuous visible deposits for each request", many of the visibles will be unable to service the new request because of pre-positioning, internal debris and external debris, ultimately limiting watch size and throughput.

###### Why would KV Cache become a bottleneck?

In Decode, the old token's Key/Value will be cached to avoid recalculating the history of each step. However, KV Cache's size increases with the following factors: layer, hidden dimensions, context length, output length and simultaneous request.

Traditional programs usually pre-allocated a continuous area for requests and reserved space for maximum possible serial length. This creates three types of waste:

| Wasted source               | Meaning                                 | Consequences                                 |
| ---------------------- | ------------------------------------ | ------------------------------------ |
| Reservation            | Pre-positioning of the potential token for the future      | Not at this time. No other requests.         |
| Internal fragmentation | Unfilled space within the last or reserved area | Distributed continuous blocks are not filled with valid KV data |
| External fragmentation | Free blocks are scattered and cannot form the required large continuum.   | There's plenty of spare time to open up, and it may not be possible to receive new requests. |

![Figure 2: The ratio of actual token status to three types of KV Cache waste in different systems](C:\Users\will\Downloads\assets\arXiv-2309.06180-figure-2.png)

*Thesis Figure 2[Source: PDF Page 2](https://arxiv.org/pdf/2309.06180#page=2)Green is the actual token states; yellow is reserved, red is internal, gray is external and so on. Thesis experiments show that vLLLM actually token states account for 96.3% of KV Cache, while three Orca configurations are clearly wasteful.*

###### PagedAttention: manage KV Cache as a virtual memory of the operating system

PagedAttention Re-entry Operating System Pages: cut each requested KV Cache into a fixed token number **KV blocks**. Logically adjacent to the token block, no physical continuity is required; the system maintains the map of the "logic block" with a block table.

```text
Logic of requests KV Cache:Block 0 → Block 1 → Block 2 → …
                              │          │          │
GPU Physical Visibility: Any Free Blocks, Any Free Blocks, Any Free Blocks
```

So, the new token comes only on the basis of a fixed size block, without having to pre-empt the whole continuous display. Attention kernel is based on block-by-block reading of K/V; then the equivalent value is calculated; therefore the "physical inconsistency" does not change the semantic results of the model.

![Thesis Figure 5: PagedAttention Visit Key/Value on Inconsistent Physics Blocks](C:\Users\will\Downloads\assets\arXiv-2309.06180-figure-5.png)

*Figure 5()[Source: PDF Page 5](https://arxiv.org/pdf/2309.06180#page=5)).Query token `forth` Access to Key/Value, in Block 0, 1, 2 respectively; these blocks may not be continuous in physical presence, but they logically constitute the historical context of the request.*

###### 3. In addition to saving for visibility, it allows KV Cache to share.

Fixed size block is the smallest unit to be quoted, so multiple candidate sequences for the same request, as well as a series with shared prefixes, can be reused with the same KV blocks; new blocks are assigned to new token only after the split. This is particularly important for parallel sampling, beam search and sharing prompt prefixes. The paper also achieves block-level management, fine particle control, and distributed workr synergy over vLLM.

The point is not "KV Cache gets smaller," but:**Virtually all assigned KV Cache displays are converted to a real token capacity and shared into an operational memory management capability.**

##### Proceeds

- **Increased effective visibility utilization**: Of the paper 's Figure 2 ', 96.3% of the VLM KV Cache is used for actual token states; this directly increases the number of requests that can be processed together.
- **Same delay down to boost the throughput**: paper report, compared to FastTransformer and Orca, vLLM brought to the assessed LLM with similar delays **2–4×** Increased throughput; benefits are more visible when the sequence is longer, the model is larger or the decoding algorithm is more complex.
- **Support dynamic length task load**: The request does not need to know the length of the final output, nor does it need to set aside a continuous large amount of visibility for the maximum output, suitable for real chats and API services.
- **Making advanced decoding more practical.**: Share the KV blocks corresponding to the prefix to be reused and reduce the additional visible cost of multiple candidates such as parallel Sampling and beam search.

These results depend on the the thesis ' s model, hardware, length of request distribution and configuration. PagedAttention primarily addresses KV Cache 's capacity and debris problems; if bottlenecks are converted to computing, network transmission or model weighting, it will still need to be optimized in a combination of batting, parallel and movement control strategies.

One sentence:**vLM replaces KV Cache with "Structically distributed, mapable, shared, fixed sizes of blocks" from "the visible storage of each request for a continuous, prefixed maximum length" to "the fixed sizes of the requested, mapable, shared" so that more real generation requests are carried with the same GPU memory.**

------------------------------------------------------------------------

### 3. SGLang

SGLang is another high-performance LLM Serving/ Runtme system.

#### Representational papers

**SGLang: Efficient Execution of Structured Language Model Programs(2023)**

Papers:

https://arxiv.org/abs/2312.07104

#### Articles Interpretation: SGLang - Auto-repeat shared prefix KV Cache with RadixAttention

##### Source

- Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, Ying Sheng,*SGLang: Efficient Execution of Structured Language Model Programs*(2023):[arXiv](https://arxiv.org/abs/2312.07104)｜[PDF](https://arxiv.org/pdf/2312.07104)
- SGLang project:[GitHub](https://github.com/sgl-project/sglang)

> **Thesis id:** arXiv:2312.07104  **Title of paper:** SGLang: Efficient Execution of Structured Language Model Programs  **Author:** Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis, Ion Stoica, Joseph E. Gonzalez, Clark Barrett, Ying Sheng,2023  **Published:** December 12, 2023 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/2312.07104)｜[PDF](https://arxiv.org/pdf/2312.07104)

##### Core views

SSGLang is oriented towards multiple LLM calls, branches, examples of few-shots, structured outputs and multi-cycle dialogues **Language Model Programs**. its representative techniques **RadixAttention** The propositions are:**Keeps the calculated KV Cache token prefix in a Radix Tree; then requests that the prefix be shared and used directly, instead of repeating the same paragraph.**

###### 1. It does not address a single request for a cache, but a pre-suffix re-entry that crosses the call.

In normal LLM reasoning, KV Cache makes it clear that Decode, who is the same request, does not have to double-count history token; but after a call, many service systems will recover or discard caches. For this type of load, repeating Prefill is very obvious:

```text
System Hints + Example: 1 + Example: 2 + Problem A
System Hints + Example: 1 + Example: 2 + Problem B
System Hints + Example: 1 + Example: 2 + Problem C
```

The three-time request for sharing the "systemt hint + example" should have been calculated only once. RadixAttention aims to make it an automatic run-time operation, rather than using a manual declaration to fix the prompt Cache.

###### 2. Index of Radix Tree: Token prefix with KV Cache

SGLang uses Radix Tree (compression prefix tree) to maintain the map of "token sequence  ⁇  for KV Cache":

- **Side** Marks a variable token sequence of lengths, while a single token in a non-traditional Trie; trees are tighter.
- **Public prefix** Only one copy, the corresponding KV Cache, only one to calculate and keep.
- When new requests arrive, the maximum prefix is matched; the hit part skips Prefil, counting only the suffix that has not yet appeared.
- The newly generated prompt/reactions are written in trees; in successive batches, the nodes that are still in operation are avoided by reference counts.

It can be understood as pushing Cache Cache from a string level prompt Cache **KV Cache diagram structure at the token-prefix level, forkable and incrementally maintained**.

###### 3. LRU Phase-out and Cache-aware Schedule to enable caches to run on a long-term basis

The GPU display cannot accommodate an unlimited prefix. RadixAttention uses the LRU policy to prioritize the elimination of the least recently used leaf nodes; the leaves are removed before the space can be released without damaging the public ancestral prefixes that are still in use. Schedulers also tend to bring higher prefix-cache hits, thus reducing the size of the rash (screw out and recalculated just once written).

![Thesis 3: Radix Tree evolved at nine points in time with requests to arrive, hit, fork and LRU phase-out](C:\Users\will\Downloads\assets\arXiv-2312.07104-figure-3.png)

* Paper 3[Source: PDF Page 5](https://arxiv.org/pdf/2312.07104#page=5). Green is the new node, blue is the cache in this life cycle, red dot nodes are indicated to be obsolete. It also shows the common system prompt, few-shot example sharing, and the duplicate fork of a consistent sample.*

###### RadixAttention relation to vLM PagedAttention

They deal with different levels of issues and can be used in combination:

| Technology                    | Main issues                                            | Core Object                  |
| ----------------------- | --------------------------------------------------- | ------------------------- |
| PagedAttention / vLLM   | KV Cache how to distribute and reduce debris according to needs                     | Physical Visibility Block Management       |
| RadixAttention / SGLang | Which history KV Cache should keep, hit, share or phase out | Logical token prefix and cache index |

The paper made it clear that RadixAttention could be compatible with continuous watching, PagedAttention, and tensor parallelism. The former made KV block easy for dynamic distribution, while the latter decided on prefixing strategies across requests; the two were not a substitute.

##### Proceeds

- **Avoid duplication, Prefill.**: The longer the prefix is shared, the more frequent it is reused, the clearer the calculation of savings and KV Cache distribution in multi-cycle dialogues, few-shot, RAG templates and angent workflows.
- **Automatically overwrite multiple reuse forms**: Following rotation of the same session, multiple requests for a public system hint, parallel candidate branches can be expressed naturally through the branch of the tree.
- **Increase complex LM process swallowing**: dissertation report, complete SGLang system on its multilingual/multi-modular model and work load, the highest level of programming and reasoning compared to the comparable system at the time **6.4×** Swallow-up; this comes from a combination of RadixAttention, restricted decodes and API specular exclusion, which cannot all be attributed to RadixAttention.
- **It's a low-cost cache.**: The paper states that when reusable prefixes are not available, RadixAttention introduces only negligible time and memory maintenance costs; however, the actual proceeds are still dependent on the actual sharing of token prefixes between requests, as well as the apparent storage capacity and phase-out strategy.

One sentence:**RadixAttention organises KV Cache into a matching, forkliftable, phase-out prefix tree, making the "same prompt prefix count only once" the default capability for LLM programs to run.**

------------------------------------------------------------------------

### 4. TensorRT-LLLM, vLM, SGLang

In the course, the following table can be used to create awareness:

| Logical system             | Representative entry points                           | Significance Technology / Capabilities                                                   |
|----------------------|----------------------------------------|---------------------------------------------------------------------|
| **TensorRT-LLM**     | How does NVIDIA GPU run as fast as possible?          | Kernel, Quantization, Batching, KV Cache, Runtime                   |
| **vLLM**             | KV Cache, how do you manage efficiently and how do you improve Serving Swallow? | **PagedAttention**                                                  |
| **SGLang**           | Repeat, Prefix. How efficiently?             | **RadixAttention**                                                  |

It needs to be emphasized that:

> **It's for course understanding."Representative entry points"This is not the strict capacity boundary of today ' s three frameworks.**

Today, all three have developed into full high-performance LLM Serving systems and continue to join KV
Cache, Batching, Quantification, Spectative Decoing, Distribution Serving, PD
Capacity, etc., separation.

------------------------------------------------------------------------
## V. WHY ARE THE CONTEXT OF PD DISTRIBUTION AGO?


### 1. Why does PD separation be needed?

#### Continuous Batching Challenge

Modern`LLM`The reasoning system is widely used`Continuous Batching`The technology is to increase the throughput.`Prefill`and`Decode`The response characteristics of the batch at the stage are very different:

![image-20260907231946462](C:\Users\will\Downloads\assets\image-20260907231946462.png)

- **Prefil phase**: as it is computational intensive, with`Batch Size`The increase in the volume of stale throughput has been smoothing down, due to the ability to calculate it.
- **Decode phase**: As memory bandwidth is intensive, with`Batch Size`The growth in the volume of throughput is increasing.

#### Performance bottlenecks in traditional structures

In the traditional integrated deployment model, when`Prefill`and`Decode`When implemented on the same equipment, there will be serious competition for resources:

![image-20260907232009247](C:\Users\will\Downloads\assets\image-20260907232009247.png)

When a new request is made (as shown in the figure above)`request5`or`request6`On arrival, the system will prioritize new requests.`Prefill`Phase. This will have a direct impact on the ongoing process.`Decode`Tasks`request2/3/4`) which leads to:

1. **TBT instability**: Generating`token`Requests interrupted and responses increased.
2. **User experience is declining**:`token`Consistency created is undermined.
3. **Low utilization of resources**: Two phases of resource requirements characteristics cannot be optimized

#### PD Separated Solutions

In order to solve the above problems,`PD`The separation structure will be`Prefill`and`Decode`Deployment in clusters of different specifications:

![image-20260907232026345](C:\Users\will\Downloads\assets\image-20260907232026345.png)

Through this separate deployment programme, with intelligent mission deployment strategies, it can be met`TTFT`and`TBT`with indicators, in combination`Continuous Batching`Maximize the mechanism`Decode`Phased co-processing capacity, which provides a better user experience while significantly improving the utilization of computing power.

### PD Core rationale for separation

#### PD Separation Technical Thought

`PD`The core idea of separation technology is**Solving and specialization**:

1. **Phase decomposition**_Other Organiser`Prefill`and`Decode`These two stages are completely logical and physically separate.
2. **Equipment specialization**: select the hardware configuration best suited to its characteristics for each stage
3. **Optimizing independence**: Optimal parallel strategies and optimization techniques for each phase

#### Realization of the architecture

Yes.`PD`In the separation structure:

- **Prefill Cluster**: deployed at high-calculation`GPU`(if`A100`, `H100`) On, make full use of its powerful parallel computing capability and focus on fast processing of input sequences
- **Decode Cluster**: deployed in high-profile, high-RAM bandwidth`GPU`(as with large RAM)`L40`On, focus on efficiency.`token`Generate and`KV Cache`Management
- **Network connectivity**: two clusters through high-speed networks (e.g.,`NVLink`or`RDMA`) the intermediate state of transmission, mainly`KV Cache`Data

#### Key technical challenges

`PD`The separation system needs to address several core technical issues:

1. **Efficient data transfer**: How is it`Prefill`and`Decode`There's a lot of efficient transmissions between nodes.`KV Cache`Data
2. **Smart Schedule Policy**: how to design a schedule algorithm to ensure smooth flow of requests between stages
3. **Parallel strategy optimization**: how to choose the best parallels of scales, water lines, etc. for each phase
4. **Status Consistency**: How to ensure a distributed environment`KV Cache`Coherence and correctness

#### Status of technological development

Modern`PD`Separation systems (e.g.,`DistServe`, `Mooncake`These challenges have been successfully addressed through innovative technologies:

- **Compressed transfer algorithm**: Reduction`KV Cache`Transfer Costs
- **Projected dispatch strategy**: Smart task allocation based on load predictions
- **Step-by-step mechanism**:`overlap`Calculating and Communication Operations
- **Dynamic load balance**: adjusted for real-time load

These technological innovations have led to`PD`The separation structure can keep the additional expenses within acceptable limits while achieving significant performance improvements.

### 3. PD separate user access sequences for deployment

Yes.`PD`In the separate deployment architecture, a complete user request involves the teamwork of three actors: the user (user)`Client`), `Prefill`Node(s)`P`and`Decode`Node(s)`D`) The following figure shows in detail the full time series of data interactions between the three parties.

```text
User (%1)Client)
    │ Send Prompt
    ▼
Schedule level
    │ Route to. Prefill Nodes
    ▼
Prefill Node(s)P)
    ├─ Process All Inputs in Parallel Token
    ├─ Build KV Cache
    └─ Generate first output Token  ──→ Return user (%1)TTFT ♪ End of ♪
             │
             │ KV Cache Transfer(RDMA / High-speed connectivity)
             ▼
Decode Node(s)D)
    ├─ Load KV Cache
    ├─ Self-return. Token Generate
    └─ Continuous flow back Token(TPOT / TBT)
             │
             ▼
          EOS / End
```

#### Description of the key elements of the time series

| Phase             | Participants                  | Core Actions                                                     | Key indicators     |
| ---------------- | ----------------------- | ------------------------------------------------------------ | ------------ |
| One, request access.       | `Client` ♪ Schedule layer ♪ `P` | The user initiates the request and the dispatch level will be complete.`Prompt`Route to`Prefill`Nodes        | -            |
| ② `Prefill`Calculator  | `P`                     | Process all inputs in parallel`Token`, complete construction`KV Cache`First output`Token` | `TTFT`       |
| ③ `KV Cache`Transfer | `P` → `D`               | Through a high-speed network`RDMA`/`NVLink`) will`KV Cache`From`P`Transfer to`D`    | Transfer delay     |
| ④ `Decode`Take over.   | `D`                     | Load`KV Cache`And then it's a self-returning process that gradually generates follow-up.`Token`              | `TPOT`/`TBT` |
| 5 Fluid delivery       | Schedule Layer `Client`       | Every one of them.`Token`It's a real-time feed to the user to ensure consistency of response.            | `TBT`        |
| 6 End of request       | `D` ♪ Schedule layer ♪ `Client` | Send an end signal after a termination condition, turn off the current connection                     | -            |

#### Comparison with traditional integration structures

In the traditional integrated deployments,`Prefill`and`Decode`Execute in a serial line at the same node, new request`Prefill`The calculations are going to take over.`Decode`It's...`GPU`Resources, resulting`TBT`Dithering.`PD`After separation:

- `P`Focus on Nodes`Prefill`Calculate that the release of resources immediately upon completion is not affected by the release of resources for the next new request`D`Node`Decode`Process
- `D`It's not just about the return generation, it's about the sustainability of the nodes.`TBT`Not to be disturbed by the arrival of new requests
- Control level is independent.`P`and`D`Combination of clusters to achieve fine-tuned flexible build-up

### 4. PD Advantages from Separation

Pass by by General`Prefill`and`Decode`Phased separation of deployments, which has resulted in significant improvements in many ways, particularly in the context of handling (see para.`long context`The advantage is even more obvious when it comes to scenes.

#### Optimization of resource allocation and utilization

##### Full utilization of isomer equipment

- **Maximizing cost-effectiveness**:`Prefill`Phase calculation is intensive and suitable for deployment at high-calculation.`GPU`(if`A100`, `H100`high-end calculator; and`Decode`It's a highly visible stage. It can be low-calculated but high-visibility.`GPU`(as with large RAM)`L40`This differentiated configuration can significantly reduce the total cost of hardware while increasing the utilization of each equipment.
- **Flexible resource management**: Independently based on actual loads`Prefill`and`Decode`Clusters are scaled up. During peak periods of operations, more resources can be allocated to bottlenecks in a targeted manner, without the need to scale up the system as a whole, greatly increasing the system ' s resilience and cost-effectiveness.

#### Overall upgrading of performance indicators

##### Multiple indicator synchronized optimization

- **Avoid balancing performance.**: Optimization in traditional structures`TTFT`It tends to affect.`TPOT`And vice versa.`PD`Separation allowed in`Prefill`Stage limit`Batch Size`Reduced`TTFT`♪ And at the same time ♪`Decode`Phases expanded`Batch Size`To improve co-processing capacity, such strategies can simultaneously improve all key performance indicators without the need to balance different indicators.
- **Stable user experience**: New requests through separate deployments`Prefill`The calculation won't take over.`Decode`and thereby ensuring stability`TBT`, provide users with a more fluid and consistent interactive experience.

#### Flexibility in technology realization

##### Independent Optimization Strategy

- **Phase-specificization optimization**: Yes`Prefill`and`Decode`The stage uses the most appropriate model optimization techniques. For example, in`Prefill`Phases with computational optimization techniques such as quantification, matrix decomposition, etc.`Decode`Phase focus.`Continuous Batching`and`KV Cache`Management optimization.
- **Hardware eco-extension**: This separation structure opens up the possibility of using different types of hardware accelerators.`Prefill`Use of tradition at the stage`GPU`, and`Decode`The phase attempts to use dedicated reasoning chips or other emerging hardware to further reduce costs and increase efficiency.

#### System reliability and maintenance improvements

##### Fault isolation and high availability

- **Single point failure.**: When`Prefill`or`Decode`In the event of a failure of one of the clusters, it would not directly affect the normal functioning of the other phase and would significantly improve the overall reliability and availability of the system.
- **Portability flexibility**_Other Organiser`Prefill`or`Decode`Cluster upgrades, configuration adjustments or maintenance operations have significantly reduced the impact of system maintenance on online services and have improved the efficiency of operations.

##### Extension and future adaptation

- **Technology evolution adaptation**: With the emergence of new hardware technologies and algorithm optimizations, new technologies can be applied independently at some stage without the need to redesign the entire system architecture.
- **Business scene fit**: Different business scenarios`Prefill`and`Decode`Performance requirements vary, and the separation structure allows flexibility in adjusting the two phases of the resource allocation and optimization strategy to specific operational needs.

Through these full-scale advantages,`PD`The separation structure is not just a solution to tradition.`LLM`The performance bottlenecks of the reasoning system also provide a more flexible and scalable technology programme for the efficient deployment and application of large models.

------------------------------------------------------------------------

### 5. DistServe: PD Segregation Representative paper

#### Representational papers

**DistServe: Disaggregating Prefill and Decoding for Goodput-optimized
Large Language Model Serving(OSDI 2024)**

Thesis / USENIX:

https://www.usenix.org/conference/osdi24/presentation/zhong-yinmin

https://arxiv.org/abs/2401.09670

DistServe points out that Prefill and Decode code will produce a clear Prefill-Decoding approach, which combines two phases of resource allocation and parallel strategies.

Therefore:

``` text
Prefill
   ↓
TTFT
```

And:

``` text
Decode
   ↓
TPOT
```

(c) To optimize independence.

This can be summarized as follows:

``` text
                 Traditional Serving
                         │
                    P / D - You're a jerk.
                         │
                         ▼
                Resource Interference
                         │
                         ▼
                  PD Disaggregation
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
         Prefill Pool          Decode Pool
              │                     │
              └──── KV Cache ───────┘
```

PD Primary value of separation:

-   Reduction of P / D resource interference;
-   Prefill / Decode can independently configure GPU;
-   Two phases can be scaled up independently;
-   You can optimise for TTFT and TPOT, respectively.

But at the same time, add:

-   KV Cache Transfer;
-   Networks and high-speed connectivity needs;
-   Schedule complexity.

Therefore:

> **PD Separation is not simple."It's faster than that."Instead, KV Cache Transfer and more complex movements are used in exchange for Prefil / Decode resource decoupling and independent optimization.**

#### Thesis reads: DistServe - Deployment of Prefil and Decode, Optimizing TTFT and TOT

##### Source

- Yinmin Zhong, Shengyu Liu, Junda Chen, Jianbo Hu, Yibo Zhu, Xuanzhe Liu, Xin Jin, Hao Zhang,*DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving*(OSDI 2024):[USENIX Official Page](https://www.usenix.org/conference/osdi24/presentation/zhong-yinmin)｜[Meetings PDF](https://www.usenix.org/system/files/osdi24-zhong-yinmin.pdf)｜[arXiv](https://arxiv.org/abs/2401.09670)
- DistServe Project:[GitHub](https://github.com/LLMServe/DistServe)

> **Thesis id:** arXiv:2401.09670  **Title of paper:** DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving  **Author:** Yinmin Zhong, Shengyu Liu, Junda Chen, Jianbo Hu, Yibo Zhu, Xuanzhe Liu, Xin Jin, Hao Zhang,2024  **Published:** 18 January 2024 (arXiv initial submission)  **Original language:** [arXiv](https://arxiv.org/abs/2401.09670)｜[OSDI 2024 PDF](https://www.usenix.org/system/files/osdi24-zhong-yinmin.pdf)

##### Core views

DistServe Presents **PD Separation (Prefill-Decode Disagregation)**Instead of allowing the same set of GPUs to implement Prefill and Decode, the two phases are configured with different examples of GPUs, separate allocation of resources and parallel strategies. The goal is not simply tokens/s, but to maximize the capacity of each GPU to reach, as the paper says, under the double SLO of TTFT and TPAT. **per-GPU goodput**.

###### 1. Fundamental problems of mixing with cards: TTFT and TOT interference

The traditional service system mixes the newly requested Prefill with the already requested Decode. This facilitates overall utilization, but binds two different phases of resource characteristics and user indicators:

| Phase    | Main user indicators                  | Typical resource characteristics                                      |
| ------- | ----------------------------- | ------------------------------------------------- |
| Prefill | TTFT (first token delay)         | Process the whole segment prompt, usually more calculatingly intensive                 |
| Decode  | TPOT (each subsequent token time) | Self-regression token, usually more influenced by visible bandwidth and watch status |

When Prefil inserts Decode watch for a longer period, Decode token must wait, and TOT rises; in turn, Deode will take over resources and raise the request for TTF. Even cutting off Prefil and working with Decode pigyback, the paper considers that the interference can only be mitigated and cannot be eliminated.

![Thesis Figure 2: Add an extra Prefill task to Decode Catch, which slows down Decode and Prefill](C:\Users\will\Downloads\assets\arXiv-2401.09670-figure-2.png)

*Thesis Figure 2[Source: OSDI PDF page 196](https://www.usenix.org/system/files/osdi24-zhong-yinmin.pdf#page=5)The Blue Line is "Decode watch + a Prefil", and the orange line is pure Decode watch; the addition of Prefil under both input lengths increases the performance time of the watch. The arrows mark Decode follow and Prefield follow down.*

###### 2. PD Separation: Two types of GPU example, KV Cache as a stage delivery

DistServe replaces a request with the following path:

```text
Request Prompt
   ↓
Prefill instances(Independence GPU Ike)
   ├─ Process Complete prompt
   ├─ Generate Head token:Decision TTFT
   └─ Generate KV Cache
          ↓ Intermediate state of transmission (mainly) KV Cache)
Decode instances(Another independent. GPU Ike)
   ├─ PV token Generating: Decision TPOT
   └─ Until... EOS / Achieving the generation ceiling
```

After separation, a Prefill input only does Prefill, a Decode only produces follow-up; therefore, the two are no longer competing for an executive window in the same GPU watch. The cost is to transfer KV Cache between the GPU pools, and each case requires a copy of the model weight (which can be configured in parallel with the respective model).

###### Core freedom brought about by "separation": a phased approach to independent scaling up and choice of parallel strategies

DistServe is not fixed. Prefil and Decode uses the same number and type of GPU. It selects the following according to the TTFT/TPOT target for the operation:

- How much GPU is invested in each stage;
- A parallel approach to models appropriate within the phase;
- Prefill and Decode examples should be deployed in clusters to take advantage of higher bandwidth and lower KV Cache transfer costs;
- How the number of examples is replicated as the rate of arrival increases.

This makes the allocation of resources from the "same GPU to the two types of SLO" coupling problems to two sub-issues that can be optimized and reconnected through KV.

![Thesis Figure 1: Mixed services differ from requests for speeds under independent Prefil/Decode services, TTFT, TOT](C:\Users\will\Downloads\assets\arXiv-2401.09670-figure-1.png)

*Figure 1()[Source: OSDI PDF Page 193](https://www.usenix.org/system/files/osdi24-zhong-yinmin.pdf#page=2). In the 13B model/A100 synthesis load experiment, mixed systems are both subject to TTFT and TOT SLA restrictions, with only about 1.6 rps; separate services can be provided under TTFT SLA to about 5.6 rps and separate services can be provided under TOT SLA to about 10 rps. The figure illustrates that the capacity and bottlenecks of the two phases are different and cannot be efficiently covered by a single configuration.*

###### 4. Goodput is a closer target to the SLO on the line than the total swallowing.

If the number of requests is higher than that of TTFT or TPOT, it makes no sense to look at total ingestion alone. Dissterserve is goodput with "Fulfilling the request rate for TTFT and TOT SLO" and measures resource efficiency with a goodput per GPU. The paper concludes that PD separation does not only improve a delayed number, but also makes strict SLOs not have to overconfigure the entire hybrid system to guarantee a certain phase.

##### Proceeds

- **Elimination of inter-stage interference**: Prefill will no longer directly block Decode bat, TTFT and TOT to meet their respective targets.
- **Independent scaling-up to reduce resource mismatches**: Increase Prefill capability when long prompt pressure is high; increase Decode capacity when long output or high is high, without synchronizing to expand another phase.
- **Higher SLO internal service capacity**: Thesis is reported under various LLM, applications and delayed targets, and DisstServe can serve under more than 90% of requests to meet the delay constraint compared to the then-comparable system **7.4×** More requests, or satisfaction **12.6×** More stringent SLO.
- **Sets the deployment paradigm for the follow-up PD disaggregation**: Harmonize KV Cache transmission, bandwidth sensoring, phased parallel to online movement control into one serviceing system problem.

PD separation is not free: it increases the complexity of model weights, KV Cache network transmission and movement; if cluster bandwidth is insufficient, requests are short or there is no strict SLO in TTFT/TPOT, the benefits may decrease. The key condition of the paper is that the two-stage resource characteristics and operational delay targets are indeed different and the clusters can be transferred with sufficient bandwidth to complete the phase.

One sentence:**DistServe replaces the words "Mixed with cards, Prefil and Decode" with the words "two dedicated GPU pools are connected through KV Cache", enabling TTFT and TOT to be optimized independently and thus improve the effective service capacity of each GPU under the strict line SLO.**

------------------------------------------------------------------------

## VI. FINAL SUMMARY

The whole..."Large model reasoning"The chapter can be bound to a very simple main line:

``` text
                         Large model reasoning
                             │
                             ▼
                     Prefill / Decode
                        │         │
                        ▼         ▼
                      TTFT       TPOT
                        │         │
                        └────┬────┘
                             ▼
                    The reasoning. / Serving Frame
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
        TensorRT-LLM        vLLM          SGLang
         GPU All-Inner Optimization    PagedAttention  RadixAttention
              │              │              │
              └──────────────┼──────────────┘
                             ▼
                       Large Serving
                             │
                             ▼
                          PD Separation
                             │
                  ┌──────────┴──────────┐
                  ▼                     ▼
             Prefill Pool          Decode Pool
                  │                     │
                  └──── KV Cache ───────┘
```

I'll just have to remember five things:

1.  **Large model reasoning**: Model based on Prompt self-regression Token.
2.  **Prefill / Decode**:Prompt, Decode-by-Token
    Generated; this paper is available as a representative paper from SARATHI (2023).
3.  **Key indicators**TTFT, look."How long do you have to start answering?",TPOT
    Look."How fast did you spit after the answer?"Throughput, look."How many requests can the system carry?".
4.  **Mainstream framework**: TensorRT-LLLM for NVIDIA GPU full house optimization; vLLM for
    PagedAttention / KV Cache manages representative entry points; SGLang uses
    RadixAttention / Prefix KV Cache is reused as a representative entry point.
5.  **PD Separation**:Prefill and Decode
    The calculation features vary, so they can be removed to different pools for independent optimization and through KV Cache
    Transfer connects two stages.

------------------------------------------------------------------------

## VII. Core references

| Theme                     | Articles / Technical Documents                                                                 | Year |
|--------------------------|----------------------------------------------------------------------------------|------|
| **Prefill / Decode**     | *SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills* | 2023 |
| **vLLM / PagedAttention** | *Efficient Memory Management for Large Language Model Serving with PagedAttention* | 2023 |
| **SGLang / RadixAttention** | *SGLang: Efficient Execution of Structured Language Model Programs*              | 2023 |
| **TensorRT-LLM**         | NVIDIA TensorRT-LLM Official Documentation                                        | Update on an ongoing basis |
| **PD Separation**              | *DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving* | 2024 |

### Source

-   SARATHI:https://arxiv.org/abs/2308.16369
-   vLLM / PagedAttention:https://arxiv.org/abs/2309.06180
-   SGLang:https://arxiv.org/abs/2312.07104
-   TensorRT-LLM:https://nvidia.github.io/TensorRT-LLM/
-   NVIDIA TensorRT-LLM:https://developer.nvidia.com/tensorrt-llm
-   DistServe:https://www.usenix.org/conference/osdi24/presentation/zhong-yinmin
