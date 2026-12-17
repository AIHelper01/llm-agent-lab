<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B_Agent%E6%97%B6%E4%BB%A3.md -->

# What an agent needs from a model

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%8A%80%E6%9C%AF%E6%BC%94%E8%BF%9B_Agent%E6%97%B6%E4%BB%A3.md)

An agent may need to read a long request, select a tool and use its result. Test these skills separately so that a failure tells you which step to inspect.

**Discuss**  Could a model choose the right tool but give it the wrong city?

---

> **Core main line: Large models as the "brain" of Agent, technology evolves away from Training / Inference, but around capabilities: learns to think, see, understand, run, and call.**
>
> ⁇ Training and Information are no longer cataloguing, but are two types of technical means of capacity formation and capability landing.  ⁇  * For example, long context requires both model-side capacity-building such as RoPE, context training, and direct operational problems such as KV Cache, Attention, Prefil.

> **Version description:** This edition has been structured and supplemented by papers/official blogs based on the original text.**Keep the original technical dissertation body**. The focus of the new or completed focus includes PagedAttention, RadixAttention, Toolformer, Spectative Decoding, Continual Catching / Orca, Chunked Prefill / Sarathi-Serve, Mooncake, Gated DeltaNet, and DeepSeek / GLM / Kimi / Qwen Official Technical Node as of August 2026.
>
> ## Reading Navigator: Six Capabilities Skipping

| The power leap.   | Core issues                                                           | Representation of technology                                                                              | Meaning of Agent                        |
|------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------------|----------------------------------------|
| **I'll learn.** | How does the model acquire knowledge, follow instructions and greater capacity?                       | Pre-training, Scaling Law, Post-training, Dense → MoE                                 | Providing common knowledge and basic capacity                 |
| **Thinking.** | How can complex reasoning be really developed into models?                                   | Reasoning Data, Reasoning SFT, RL/GRPO, Reasoning Model                               | To give models the ability to solve complex problems.             |
| **Look away.** | How does the model deal with longer documents, codes, tracks and tasks?                     | RoPE, YaRN, DCA, Long-context Training                                                | Expand the single working context of Agent            |
| **I can run.** | How can a model be enhanced to control visibility, delay, swallow up and add more calculations to the reasoning? | KV Cache, FlashAttention, MTP, PagedAttention, Continuous Batching, Test-time Scaling | Lets the strong model run efficiently and as needed "for longer." |
| **I understand.** | Do models understand images, audio, video and environmental information beyond text?               | ViT, CLIP, Flamingo, BLIP-2, LLaVA, ImageBind, Unified Token, Omni                    | Providing multi-modular sensory capability for Agent            |
| **Callable** | How can the model move from "producing text" to "choice and use external capabilities"?                     | Tool-use Training, Function Calling, Structured Output                                | Provide a model basis for Agent 's operational capacity          |

> **One sentence is understood as a whole: first, the brain is strong, then it is deep, far-sighted, understandable, able to run, and finally it is able to connect the tools to real action.**

------------------------------------------------------------------------

# I. Agent Background: Why big models need to continue to evolve

## 1.1 Agent, why do you need a bigger, bigger model in the age?

The traditional Chatbot core link is relatively simple:

``` text
User problems
   ↓
  LLM
   ↓
Text Answer
```

And Agent is faced with an ongoing, multi-step, interactive mission closed to the outside environment:

``` text
User Targets
   ↓
Understand the mission.
   ↓
The reasoning. / Planning
   ↓
Select and Call Tool
   ↓
Observation tools and environmental results
   ↓
Update Status / Memory
   ↓
Continue with reasoning and action.
   ↓
Until the end of the mission.
```

React will **Reasoning + Acting** Putting them in the same interactive cycle is an important representation of this paradigm.

Papers:[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)

As a result, Agent's demand for a large model is no longer merely "high quality of language generation", but rather a more complete set of capabilities.

## 1.2 What capacity requirements does Agent have for large models?

``` text
                         Smart Agent
                              │
                  Completing complex, long-cycle real tasks
                              │
                              ↓
                     Demand for bottom model
                              │
          ┌───────────────────┼───────────────────┐
          ↓                   ↓                   ↓
       Understandability, reasoning, mobility.
          │                   │                   │
       You're looking far away, you're thinking deep, you're going to call the tools.
       It'll decipher the mission, and it'll observe the results.
       Multimodules will plan and execute actions.
          │                 Could not close temporary folder: %s/Reflections              │
          └───────────────────┼───────────────────┘
                              ↓
                           Memory
                              │
                       Keep the context of the task
                       Maintaining the middle state
                       Use of historical information
                              │
                              ↓
                           Engineering capacity
                              │
                        I can save it. / Count it fast.
                        Spit it out fast. / I've got a lot to carry.
                              │
                              ↓
                      Operating sustainably Agent
```

### 1.2.1 Capability of understanding: far-sightedness and perceptiveness

Agent often needs to deal with:

- Long Document & Code Repository
- Multi-cycle history
- Tool Call Results
- State of Environment
- Long Task Track

Therefore, the context is not just "can add more words" but is an important basis for Agent's working memory and mission status.

Relevant technologies include:

- RoPE / RoPE Scaling
- YaRN
- DCA
- Long-context Training
- Long context assessment

### 1.2.2 Elaborative capacity: thought-provoking, planning, reflection

Agent is not usually faced with an "question-and-answer" but:

``` text
Complex objectives
  ↓
Decompose Tasks
  ↓
Plan development
  ↓
Implementation steps
  ↓
Check results
  ↓
Amend the plan as necessary
```

Therefore, stronger Reasoning, Planning, Verification and Reflection are needed.

### 1.2.3 Operational capability: tools are called upon, environment is observed

One of the greatest differences between Agent and normal Chatbot is that models can no longer generate text only, but can influence the outside world by means of tools:

``` text
LLM
 ├─ Web Search
 ├─ API
 ├─ Code
 ├─ Database
 ├─ Files
 ├─ Browser
 └─ Business System
```

Key technologies include:

- Function Calling
- Tool Use
- ReAct
- MCP
- Agent Runtime / Harness

### 1.2.4 Memory capacity: a mission cannot be "started from scratch" at every step

Agent needs to maintain:

- Current Task Status
- Completed steps
- Tool implementation results
- User and environmental information
- The necessary historical experience

Therefore, Memoory and Context Management will be an important part of the Agent system.

Here's the difference:

``` text
Model Context Window
        ↓
What do you see when you call a model?

Agent Memory
        ↓
The system decides what information should be saved, retrieved and re-replaced. Context
```

So, what is it?**The context expands the scope of the model to be `seeable at once', while Memoory addresses the issue of information management across Agent's steps and tasks.**

### 1.2.5 Engineering capability: the ability to run must also be able to run

Agent will increase the number of model calls:

``` text
Normal Chatbot
User → LLM → Answer

Agent
User
 ↓
LLM → Tool
 ↓
LLM → Tool
 ↓
LLM → Tool
 ↓
LLM → Final Answer
```

One mission may trigger multiple rounds of Prefil, Decode and tools to interact, so Agent demands a higher degree of reasoning:

- **I can save it.**: KV Cache does not become a visible bottleneck
- **Count it fast.**: Long Prompt / Tool Context fast Prefill
- **Spit it out fast.**: Reduce Decode Delay
- **I've got a lot to carry.**: Large number of simultaneous Agent requests that can still be swallowed

That's why GQA, MLA, Flash Attention, MTP, Paged Attention, Continouous Batching, etc., are still critical in the age of Agent.

------------------------------------------------------------------------

# II. A global picture of the evolution of large modelling capabilities

``` text
                         Agent It's...“Brain.”:LLM
                                  │
                                  ↓
                                I'll learn.
                   Pre-training / Post-training
                      Scaling / Dense → MoE
                                  │
                                  ↓
                                Thinking.
                      Reasoning Data / SFT / RL
                                  │
                                  ↓
                                Look away.
              RoPE / YaRN / Long-context Training
                                  │
                                  ↓
                                I understand.
                Vision / Audio / Video / Omni
                                  │
                                  ↓
                                I can run.
                  ┌───────────────┬───────────────┐
                  ↓               ↓               ↓
               Keep it. Count it fast. Spit it out.
              KV Cache   Attention / Prefill   Decode
                  └───────────────┬───────────────┘
                                  │
                                  ↓
                                Callable
                     Function Calling / Tool Use
                                  │
                                  ↓
                             Agent Runtime
```

> **Six power leaps: learning to think, to see, to understand, to run, to call.** Of these, "Standing/ Counting / Spit / Too / Carrying / Thinking Long" is unified as "runable" engineering sub-capacity, rather than being sidelined with six capabilities.

This route is not a strict timeline. It's a...**Competency perspective**The same technology supports multiple capabilities simultaneously. For example, MTP introduces multiple Token predictions in model training while helping to accelerate Decode at the generation stage; MLA is a model structure, but one of its important values is to reduce KV Cache pressure in a long context.

------------------------------------------------------------------------

# III. Learning from language models to stronger universal models

The learned answer is one question:**How can models acquire knowledge, command compliance capabilities and continue to expand capacity at manageable costing?**

## 3.1 Pre-training: Learning from world knowledge from mass Token

**Transformer: the frame starting point for a modern big model**

2017 Papers **"Attention Is All You Need"** Transformer, replaces the sequenced structure of RNN with Self-Attention, laying the basic structure of a modern large language model.

Core changes:

``` text
RNN:Token → Token → Token
             Serial

Transformer:
Token ─┐
Token ─┼→ Self-Attention → Parallel modelling relationships
Token ─┘
```

It's not the real impact."Attention itself"Instead, the model is equipped with more parallel training and scale-up capabilities.

**Attention Is All You Need:Transformer**

> **Thesis id:** arXiv:1706.03762\
> **Title of paper:** Attention Is All You Need\
> **Author:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin,2017\
> **Published:** 12 June 2017 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)

Core views

- **Full substitution of circulation and volume with attention.** Transformer remains an encoder-decoder, but the sequence locations must no longer be calculated step by step; encoders create internal input relationships through self-attraction, decoding devices with masked self-attraction, and then read source sequences through encoder-decoder attation.

- **The core algorithm is a scaling-up of attention:** $$
  \operatorname{Attention}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
  $$$ (QK ⁇ ) to measure query 's relevance to keyes, softmax is given weight and weight (V); divided by () to avoid softmax saturation and suffixing and ladders when the dimensions are greater.

- **Multiple attention is not simply a repetition.** project (Q,K,V) to multiple subspaces in parallel, and then collide output, so that the model captures different relationships simultaneously in different positions and expressed subspaces.

- **Show order without regression.** The papers add the chord/cosine location code to to theken embedding; each layer is also equipped with a pre-location feed network, a residual connection and layer integration.

<figure>
<img src="E:/arXiv/arXiv-1706.03762/assets/arXiv-1706.03762-figure-1.png" alt="Figure 1:Transformer Model structure" />
<figcaption aria-hidden="true">Figure 1: Transformer Model Structure</figcaption>
</figure>

*Figure 1 (original paper p. 3): Left encoder stacks: multiple attention and front feed networks; right, code decoder stacks: extra masked self-observation and cross-focus on encoder output. All sublayers are connected and packaged with a disabling and distillation.[Articles PDF](https://arxiv.org/pdf/1706.03762#page=3).*

Proceeds

- **Training can be highly parallel.** RNN position calculation is (O(n)); the minimum number of serial operations in the self-care layer is (O(1)), thus making fuller use of the parallel hardware training sequence.
- **Longer distance dependence paths are shorter.** Any two positions can be connected directly in a single layer of self-attension, with the theoretical shortest path being (O(1)); this is also its important advantage in dealing with long-distance relationships.
- **The results of the translation of the original paper.** Accessed on WMT 2014 English-German missions **28.4 BLEU**2 BLEU higher than the best result at the time (incorporated); in English, single model achieved **41.8 BLEU**, using 8 GPU training 3.5 days. These figures are the results of experiments at the time of the paper.
- **Boundary: The standard self-directional length cost is a double.** The complexity of each layer of full attention (O(n ⁇ 2d)) is such that the presence and computation of a long sequence can be a bottleneck; the subsequent context work is mainly about improving this limitation rather than the problem already addressed in the original paper.

Large language models such as GPT begin with large-scale self-supervised pre-training on language distribution.

$$
\mathcal{L}_{NTP}=-\sum_t \log P(x_{t+1}\mid x_{\le t})
$$

``` text
Mass Text / Code / Multimodular Data
          ↓
     Tokenization
          ↓
   Next Token Prediction
          ↓
Language Pattern + World Knowledge + Basic capacity
```



## 3.2 Post-training: Learning to give directions and preferences"Resumed"Present."I'll answer."



Why does Pre-training need post-training? What does the pre-training model have to do with "the text"? It is not natural for it to be the same as "the purpose of the user." It requires post-training.

Pre-training models are taught by:

```
Internet Text
      ↓
Next-token Prediction
```

For example, for models:

```
The capital of France is
```

Modeled learning predictions:

```
Paris
```

But when users interact with models, they really want them to understand:

```
What do the users want me to do?
      ↓
What are the specific requirements?
      ↓
What's the more appropriate answer?
```

Thus, there is a real difference between the two objectives:

| Phase              | Optimizing objectives                          | What did you learn?             |
| ----------------- | --------------------------------- | -------------------- |
| **Pre-training**  | Next-token Prediction             | Languages, knowledge, patterns     |
| **Post-training** | Instruction / Preference / Reward | How to answer according to the intent of the user |

InstractGPT sums up the difference:

```
Language Modeling Objective
            ≠
Follow User Intent
```

Models may already be "very well known", but they may still:

- (a) Not responding to the instructions;
- Ignore user constraints;
- (a) To fabricate facts;
- (a) Giving inappropriate answers;
- Complex Prompt is needed to get the job done correctly.

Therefore:

> **Models are powerful and do not match model behaviour to the intent of the user.**

### SFT + Reward Model + PPO

**Key paper: InstractGPT - Language model with human feedback training more in line with user intent**

> **Models:** InstructGPT  **Modeler:** OpenAI\
> **Thesis id:** arXiv:2203.02155\
> **Title of paper:** Training language models to follow instructions with human feedback\
> **Author:** Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida and others, 2022\
> **Published:** 4 March 2022 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2203.02155)｜[PDF](https://arxiv.org/pdf/2203.02155)

Core views

The central question of the paper is that pre-trained language models are good at predicting the next token of Internet text, but that does not mean that it will.**Helping, honest and harmlessly following user instructions**. InstractGPT uses human feedback to calibrate the GPT-3 strategy from " imitation of web text" to "generate a positive response from the pointer."

- **Step one: SFT.** The labeler writes the ideal answer to the distribution sample prompt from API to monitor learning fine-tuning GPT-3 to get the initial command followed by the policy.
- **Step 2: The reward model (RM).** For the same prompt, the SFT policy generates multiple candidate responses, indicating the difference between good and bad; model learning points the answer, making human preferences an optimised target reward.
- **Step 3: PPO.** From the SFT policy, you score with the PPO maximised incentive model; and you add KL punishments against the SFT strategy, avoiding deviation from language skills or the occurrence of rewarding in order to accommodate the incentive model.
- **PPO-ptx is the stability compromise.** In addition to PPO updates, the next-token target for mixing part of the original pre-training data aims to reduce the risk of "forgotten pre-training capacity after alignment".

![Figure 2: InstractGPT RLHF three-stage process](E:\arXiv\arXiv-2203.02155-v3.0\assets\arXiv-2203.02155-v3.0-figure-2.png)

*Figure 2 (original paper, p. 4): Manual training from SFT, followed by a sequenced data training incentive model, and finally PPO optimization strategy. The diagram summarizes the full RLHF pipe of the paper. Source:[Articles PDF](https://arxiv.org/pdf/2203.02155#page=4).*

Proceeds

- **Small models can outperform large base models.** In the the paper's API human assessment, the InstruttGPT output of the labeler's 1.3B parameter instead of 175B GPT-3 indicates that the "compatibility mass" is not the same dimension as the "pre-training parameter size".
- **Closer to the intent of the user.** A manual evaluation shows that InstractGPT is better able to follow clear instructions than GPT-3, to produce less non-relevant content, and to some extent to reduce the false and harmful output.
- **Engineering options to retain universal capability.** PPO-ptx allows the model to optimize while maintaining pre-training mission performance; the paper also compares SFT, PPO, PPO-ptx on NLP benchmark and user distribution policy.
- **Not the safe end.** Incentive models may be used strategically, the labeler preferences are limited, and training and assessment of the distribution of prompt do not cover all risks. The paper aligns this with "promising but incomplete" steps and emphasizes the need for continuous assessment, red team and deployment control.

### DPO: Direct utilization preferences versus optimization

The DPO (direct Access Optimization) bypasses the complex processes of the Visible Renewal Model + PPO (RLHF) by using the Chosen / reprojected preference for optimisation strategy.

``` text
Prompt
 ├─ Chosen Response
 └─ Rejected Response
          ↓
         DPO
          ↓
   Preference-aligned LLM
```

> **Thesis id:** arXiv:2305.18290\
> **Title of paper:** Direct Preference Optimization: Your Language Model is Secretly a Reward Model\
> **Author:** Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning, Chelsea Finn,2023\
> **Published:** 29 May 2023 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2305.18290)｜[PDF](https://arxiv.org/pdf/2305.18290)

**Core views**

The DPO (Direction Reference Operations) states that it is not necessary to follow the RLHF process of "Train for Incentive Models, and use PPO for Enhanced Learning" to allow language models to learn human preferences.

Under a KL bound RLHF target, the incentive function can be rewritten as a logarithmic probability ratio for the strategy model and its reference model. So, given the preference for which answer is better, a normal binary can be used to classify losses.**Directly trained language model for selected answers**.

> **DPO optimizes the two phases of the RLHF Visible Incentive Model and online intensive learning into a direct optimization of offline preferred data.**

<figure>
<img src="E:/arXiv/arXiv-2305.18290/assets/arXiv-2305.18290-figure-1.png" alt="Figure 1:Traditional RLHF and DPO Training process comparison" />
<figcaption aria-hidden="true">Figure 1: Traditional RLHF Training Process Comparison with DPO</figcaption>
</figure>

The traditional RLHF uses the preferred data training incentive model, which is followed by the continuous sampling and optimization of the language model through intensive learning; the DPO optimizes the final language model directly on the preferred data to be completed with maximum apparent training.

Typical RLHF process consists of three parts:

1.  Collecting human preference data;
2.  Training incentive model, which one of the answers is preferred by the predictor;
3.  Use enhanced learning algorithms such as PPO to maximize incentives for language models while using KL constraints to avoid deviations from the initial model.

This method works, but it is costly to do so: it is necessary to maintain incentive models and strategy models, to constantly sample them from a strategy in training, and to regulate a range of super-parameters such as incentives, KL coefficients, learning rates, etc. The incentive model may also be "driven" if it is not sufficiently reliable.

Major changes in DPO compared to PPO-RLHF

| Dimensions       | PPO-RLHF                      | DPO                              |
|------------|-------------------------------|----------------------------------|
| Incentive model   | Visible training and maintenance                | Inhibited in policy parameterization           |
| Policy Optimization   | Need for enhanced learning and online sampling        | Directly optimize the offline preferences           |
| Training objectives   | Maximize incentives and control KL           | Prefer Classification Losses                     |
| Project complexity | Multi-model, multi-stage, more participatory      | Single model, single phase, closer to SFT       |
| Core risks   | Reward errors, RL instability, reward hackers. | Prefer data quality, reference models and () selection |

## 3.3 Scaling Law: Why is the big model bigger and bigger?

**Scaling Laws**The work system has studied the loss of language models and the loss of their services.**Model size, data scale, training calculator**The relationship between the law and the law promotes the "large model scale training" route. Scaling Law reveals a key rule:

> **The model, Loss, will decline predictably when model parameters, training data and calculations increase.**

It's got the big model developed from..."Try to make the model bigger."♪ And it's becoming ♪"It's predictable, Scale.".

Representation:

-   **Kaplan et al., 2020** --- [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361)
-   **Chinchilla, 2022** --- [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556)

Cinchiilla further explains that the parameter mass is not the only focus, but that it is not the only one.**Model Size and Training
Tokens has to make a reasonable match.**.

``` text
Capacity enhancement
   │
   ├─ Model ↑
   ├─ Data ↑
   └─ Compute ↑
```

> **Thesis id:** arXiv:2001.08361\
> **Title of paper:** Scaling Laws for Neural Language Models\
> **Author:** Jared Kaplan, Sam McCandlich, Tom Henighan, and others, 2020\
> **Published:** 23 January 2020 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2001.08361)｜[PDF](https://arxiv.org/pdf/2001.08361)

The core of this paper is not simply to say, "Models as Large as Best", but to prove that language models work.**Model parameters, data volumes and training algorithms**Growth is smooth and predictable.

This has led to a shift in large-scale model training from "to know the effects after training" to "to predict large-scale training results based on small-scale experiments".

<figure>
<img src="E:/arXiv/arXiv-2001.08361/assets/arXiv-2001.08361-figure-1.png" alt="Figure 1:Model performance versus calculus, data volume, reference amount" />
<figcaption aria-hidden="true">Figure 1: Model performance versus calculus, amount of data, amount of reference</figcaption>
</figure>


**Models, data and algorithms follow Scaling Law**

The paper examined three core variables:

- (N): Model parameters, not containing embedding parameters;
- (D): Training data volume, calculated in token numbers;
- (C): Training in math.

Test loss (L) and it is nearly satisfied with them:

$$
L(X)\propto X^{-\alpha}
$$

The papers were prepared jointly with:

$$
L(N)\propto N^{-0.076},\qquad
L(D)\propto D^{-0.095},\qquad
L(C_{\min})\propto C_{\min}^{-0.050}
$$

The larger the model, the more data and the more powerful it is, the lower the test loss. But the decline is not linear, but the law of the law of marginal gains. Early resource increases are more cost-effective, and, on a large scale, more and more parameters, data, and algorithms are needed to lower Los. For example, when the number of parameters doubles, the loss becomes about 94.9 per cent, and not halves.

**GPT-3 further demonstrated the significant increase in Zero-shot / One-shot / Few-shot capabilities following the expansion of the self-repatriated language model.**

> **Thesis id:** arXiv:2005.14165\
> **Title of paper:** Language Models are Few-Shot Learners\
> **Author:** Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah and others, 2020\
> **Published:** May 28, 2020 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2005.14165)｜[PDF](https://arxiv.org/pdf/2005.14165)

This paper is published for possession. **17.5 billion parameters GPT-3**And prove that when the language model is expanded to a sufficient size, it can accomplish many new tasks only through natural language instructions and a few examples in the context.**No need to update or fine-tune the parameters for the task**.

The paper thus established one of the most important uses of the later large model:

> **The task can be described directly in text, the example can be placed directly in context, and the model completes context learning in the reasoning process.**

<figure>
<img src="E:/arXiv/arXiv-2005.14165/assets/arXiv-2005.14165-figure-1.3.png" alt="Figure 1.3:Under different models zero-shot, one-shot and few-shot Overall performance" />
<figcaption aria-hidden="true">Figure 1.3: Overall performance of zero-shot, one-shot and new-shot at different model scales</figcaption>
</figure>
The figure summarizes the 42 accurate-pointed benchmarks. As the size of the parameters expands, zero-shot, one-shot, and few-shot performance are rising; the speediest increase is the figure for the larger model, which suggests that the larger model is better at using the context. Light lines are tasks and rough lines are the general trend.

---

## 3.4 Expanded capacity: Dense  ⁇  MoE, starting to decorate the size of the parameter and the calculated amount

In the Dense model, each Token passes through the same group of FFN parameters, while the Mixed Expert Model (Mixture of Experts, MoE) calculates for each Token by choosing a small number of experts.

```
Dense
Token → Share All FFN

MoE
                ┌→ Expert 1
Token → Router ─┼→ Expert 2
                ├→ Expert 3
                └→ ...
              Only a few experts activated.
```

**Core ideas:**\
> Do a lot of the total parameters, but every Token activates only a fraction of them.

**Core values:**\
> Increases the total parameter capacity of the model while controlling the amount of parameters and calculations that each Token actually activates.

Modern MoE variants (e.g. DeepSeekMoE, Qwen MoE, Kimi Stable LatemoE, etc.) are constantly evolving in this direction.

---

### Representative paper I: Sparsery-Gated MoE (2017)

> **Title of paper:** *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer*\
> **Thesis id:** arXiv:1701.06538\
> **Author:** Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, Jeff Dean\
> **Published:** 23 January 2017 (arXiv initial submission)\
> **Original link:** [arXiv](https://arxiv.org/abs/1701.06538) | [PDF](https://arxiv.org/pdf/1701.06538)

**Core contributions**

A key paradigm of modern moE architecture:**The model can have a large number of parameters, but only a small part of each input is activated.** As a result, model capacity can be increased significantly, while the calculated volume of individual samples does not need to increase proportionately.

**Model structure**

The Sparsery-Gated MoE layer, presented in the paper, consists of a large number of front-loading "experts" and a trained door-control network. The door-control network targets each input, selects only Top-k experts to participate in the calculation, then combines its output with door-control weights. The author shows the feasibility of this calculation in language modelling and machine translation; the paper-reporting model can increase its capacity by more than 1,000 times, with only a small computing efficiency loss, with the largest model reaching 1370 billion parameters.

<figure>
<img src="E:/arXiv/arXiv-1701.06538/assets/arXiv-1701.06538-figure-1.png"  />
</figure>


MoE embeds a circular language model. For one input, only a small number of experts are selected by the door-control network (in two graphics) and the output is remodified with door-control powers.

**Element I: Conditionalization of the release of the "parameter quantity = calculated quantity"**

Every token in a dense network goes through all the parameters. When the model is bigger, the costs of training and reasoning rise rapidly. MoE changed the thing: it keeps many experts with different parameters, but it calls only a few experts for input.

The paper wrote MoE output as:

\[
y = \sum_{i=1}^{n} G(x)_i E_i(x),
\]

Of which \(i) is the expert, \(G(x)\ is the door-controlled vector. The point is that \(G(x)\) is thin: if \(G(x)_i=1 \w), the expert is not required. That is,**The total amount of parameters can be large, while the amount of activated parameters remains small.**

**Point two: Noisy Top-k Gating - both thin and training**

Simple softmax will give all experts a non-zero weight, which will still need to be calculated for all experts. **Noisy Top-k Gating**: Add a learning-scale noise to the door control logits, save only the maximum \\(k\) value, and then render the rest invalid and then perform softmax.

This has two levels of impact:
- **Top-k** Ensure that only \\k\) experts are activated for each input and that the calculated amount is controlled;
- **Noise** (c) Encourage exploration to mitigate the tendency of a small number of experts to have long-term monopoly over routes.

When \(k > ) is selected, the selected door control value can still be learned in reverse dissemination, so there is no need to train discrete route decision-making using a high-variant approach such as REINFORCE.

**Point three: The real dilemma is not "expert", but load balance and hardware efficiency**

The engineering insight of this paper is equally important. If the route is always biased towards a few experts, those experts will be trained more quickly, then selected more often, creating an imbalance of self-enhancement. Authors add supporting losses to this, making the door control received by each of the experts in a watch more evenly important.

In addition, the rare route will cut a large bat into a few smaller ones, reducing GPU utilization. The paper mitigates this "batch shrink" problem by adding a large volume, mixed data in parallel with models, and bringing together relevant samples from different devices to the same experts. The core experience is:**Screechness does not in itself automatically bring speed; route, load balance, communication and bulk organization must be designed together.**

**What's the point of today's big model?**

This gives the basic structure that the large-scale MoE model followed later: a large number of experts + thin path + load balance + distributed experts. Its essence is not to allow each token to use a larger network, but to give different tokens the opportunity to access different subsets of parameters in exchange for a much more controlled FLOPS conditioned capacity.

At the same time, the realization of the LSTM language model, the specific modules and the modern Transformer MoE are not identical in the papers; however, the idea of "sorting experts by token" is an important starting point for follow-up.

---

### Representative paper II: Switch Transformers (2021)

> **Title of paper:** *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity*\
> **Thesis id:** arXiv:2101.03961\
> **Author:** William Fedus, Barret Zoph, Noam Shazeer\
> **Published:** 11 January 2021 (initial submission of arXiv)\
> **Original link:** [arXiv](https://arxiv.org/abs/2101.03961) | [PDF](https://arxiv.org/pdf/2101.03961)

**Core contributions**

Switch Transformer further simplifies MoE's narrow path to a bold but effective rule:**Each token is only routed to one expert (Top-1/k=1) rather than multiple experts.** This allows for the expansion of total parameters, the reduction of inter-equipment communications and the easier training of large-scale thin models, with little increase in each token count.

The core of the paper was not the invention of "expert mix", but the proof that a simpler single expert route was good enough: it reduced route and communication costs, eased the problem of experts watching down, and extended the narrow Transformer to a trillion-billion-parameter scale, in line with load balance, capacity control and training stability techniques.

<figure>
<img src="E:/arXiv/arXiv-2101.03961/assets/arXiv-2101.03961-figure-1.png" alt="Figure 1:Switch Transformer and sample efficiency" />
<figcaption aria-hidden="true">Figure 1: Extension and sample efficiency of Switch Transformer</figcaption>
</figure>

The left figure shows a continuous decrease in test losses when adding experts to the thinr parameter volume; the right figure compares Switch-Base of different sizes with T5-Base under the same calculation budget, showing better training sample efficiency of the thinner model.

**Point 1: Single expert route - replace MoE from Top-k with Top-1**

Standard MoE calculates the probability of each expert for token (p_i(x)\), selects Top-k experts and weighs them together. Switch Transformer retains only one expert with the highest probability:

\[
i^* = \arg\max_i p_i(x), \qquad y = p_{i^*}(x) E_{i^*}(x).
\]

Here.{i^*}) is a selected ex-fern expert. Although only one specialist is called, door control probability \ (p_){i^*}(x) \ still in the output so that routers can transmit learning in reverse.

This simplification has a three-fold direct benefit: less for each token expert, less for each expert, easier for each expert to reserve, and simpler for token's route and communication between equipment. The paper has proved that Top-1 does not compromise quality, but is more efficient and practical.

<figure>
<img src="E:/arXiv/arXiv-2101.03961/assets/arXiv-2101.03961-figure-2.png" alt="Figure 2:Switch Transformer Encoder Blocks" />
<figcaption aria-hidden="true">Figure 2: Switch Transformer Encoder Block</figcaption>
</figure>

Replaces the regular Transformer 's dense FNN with Switch FFN. Two tokens in the diagram are sent independently to one of the four experts, who are selected to export and multiply by the door control value.

**Point two: Sludge amplification - more parameters, but FLOPS is basically manageable for each token**

A Switch FFN layer has many separate FFN experts, but token only executes one. So, the increase in the number of experts is mainly due to:**Total capacity**, instead of a single token activated calculation.

The Figure 1 left figure shows that test losses continue to decline with an increasing number of experts and a growing amount of thinner and thinner amounts; the right figure shows that under the same calculation budget, the Switch model achieves a better negative logarithmic confusion than dense T5-Base. The paper thus considers the "total parameter volume" as another effective extension axis different from that of each sample FLOPS.

**Point three: Routes are available - load balance, capacity and stabilization training are not necessary**

Top-1 routes risk a token concentration to a small number of experts. To avoid overloading of some experts and idleness of others, the papers use assistive load balancing losses and set a fixed token capacity for each expert; the larger the capacity factor, the smaller the token spills, the higher the calculation and communication costs.

The paper also introduced selective precision training, initialization and greater regularization for more specialists in response to the training instability of thin models. The key conclusions were:**The difficulty of MoE is not just to "select an expert", but to make all experts rational and efficient in the implementation of this choice by the distributed system.**

**Size and migration value**

In the T5-based experiment, the paper reports a maximum of seven times the acceleration of pre-training under the same computing resources; the trillion-parameter model is four times faster than the T5-XXL report. Authors also show the wide benefits of multilingual tasks and the possibility of distilling large and thin teachers into small dense models.

These results should be understood as the tasks used in the paper, the measurements under the system and model configuration, rather than "any MoE will necessarily be faster." The actual benefits still depend on parallel experts, bandwidth, load balances and token spills.

**Summary**

The key effect of Switch Transformer is to move MoE from being "large but complex" to a more practical formula:**A single expert Top-1 route is used to calculate costs by thinner activation in return for larger total parameter volumes and lower units.** It also clearly identifies the conditions for achieving the formula: balanced route, volume control, distributed communication, and numerical stability.

---

### Representative paper III: DeepSeek MoE (2024)

> **Title of paper:** *DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models*\
> **Thesis id:** arXiv:2401.06066\
> **Author:** Damai Dai, Chengqi Deng, Chenggang Zhao, R. X. Xu, etc.\
> **Published:** 11 January 2024 (initial submission of arXiv)\
> **Original link:** [arXiv](https://arxiv.org/abs/2401.06066) | [PDF](https://arxiv.org/pdf/2401.06066)

**Core contributions**

DeepSeekMoE's focus is not simply on increasing the number of experts, but on getting them to do it.**Real division of labour**The paper found that conventional MoE is prone to two types of waste: when there are too few experts, each expert has to learn a lot of different types of knowledge, and different experts repeat the learning of common knowledge. It then proposes two complementary designs:**Scratching specialist.**and**Sharing experts in isolation**.

The objective is to increase the efficiency and specialization of parameters by allowing routers to focus more on differentiated knowledge, while keeping the overall number of parameters and the number of active calculations largely unchanged, and by handing the shared knowledge of the cross-scenes to shared experts who have been activated.

<figure>
<img src="E:/arXiv/arXiv-2401.06066/assets/arXiv-2401.06066-figure-2.png" alt="Figure 2:DeepSeekMoE The Evolution of the Structure" />
</figure>


From left to right is the conventional Top-2 route, the fine particle size expert cut, the complete DeepSeekMoE after joining the shared expert isolation. The three designs keep the expert parameter numbers and costing constant.

**Problem: Knowledge mixing and knowledge redundancy**

General MoE-token selects Top- \\(K\) from among the experts. If you are smaller, the same expert will be exposed to a wide range of tokens, with multiple types of knowledge that are difficult to use at the same time in parameters, and the paper is called **I'm not sure if I'm a good friend, knowledge hybridity.**.

In turn, experts from different routes will encounter token again and again who need the same common sense or common model, so that many experts will learn similar skills and develop them. **♪ Knowledge redundancy ♪**Both phenomena weaken the ideal of "each expert having his or her own merit".

**Point one: fine particle size expert cut — smaller experts, more groupable methods**

The paper subdivided the original experts into smaller ones; accordingly, in order to maintain the calculation, the number of activated experts increased from \\(K\) to \\ (mK\). The median dimension of the FPN for each small expert was reduced, so that the total parameter and the overall calculation per token remained comparable.

This is not a simple addition of experts: under the same calculation budget, token can combine more relevant paths with more small modules. Intuitively, knowledge can be cut more thinly and routed more flexibly, making specialization easier.

**Point two: Sharing expertise in isolation - to store "everyone needs" knowledge in isolation**

DeepSeekMoE draws (K_s\) from all experts**Shared experts**, each token is activated; the rest of the experts continue to be selected by the router by token.

Sharing experts carries out common, recurring knowledge and changes, while route experts focus more on differentiated models. This reduces the number of routers who duplicate common knowledge and leaves more parameter space for specialization. Figure 2 Green modules on the right are shared experts.

**The efficiency boundary as expressed in the experiment**

The paper reported that DeepSeekMoE 2B had performance comparable to that of GShard 2.9B, which used approximately 1.5 times more expert parameters and calculations; 16B models achieved performance equivalent to LLAMA2 7B at approximately 40% of the calculated amount. Larger 145B pre-tests also showed comparative advantages for GShard.

At the heart of these figures are:**MoE's ceiling is influenced not only by the "how many parameters are activated", but also by whether the parameters are effectively divided.** However, specific speeds and effects are still dependent on training data, route balance, parallel systems and evaluation settings, and cannot be directly extrapolated from the paper configuration.

**Summary**

DeepSeekMoE specializes in two engineering actions: expanding the portfolio space with more finer particle sizes, and absorbing common knowledge with shared experts. Its key contribution is to give a structured approach to reducing knowledge mixing and redundancy and increasing the efficiency of MoE parameters, subject to the control of parameters and calculations.

---

**Summary**

MoE series of technologies is achieved by thin circuits**Parameter size and decomposition of calculated amount**allows the model to expand its capacity on a continuous basis at manageable cost. **Sparsely-Gated MoE** It's a rare expert route. **Switch Transformer** It's a simple project, then it's... **DeepSeekMoE** MoE's core objective has gradually shifted from a simple "minus activation, downcalculation" to "expert specialization, optimization of communication and fit-out of scenes".

This trend is more evident in the most recent generation of large-scale domestic production models.**Kimi K3** Scale Models to **2.8 trillion parameters**, with a view to the original multimodular, million Token context, and the long-range Coding and deep reasoning scene, representing MoE's path to the continued expansion of super-large model capacity. **DeepSeek-V4-Pro** And it's done. **1.6 trillion total, single Token only activated about 49 billion**, while maintaining large model capacity, significantly controls the actual reasoning calculations and further targets millions of Token context and Agent task optimization. **Qwen3.5-397B-A17B** Adoption **397B Total parameter, approximately 17B activated parameter**MoE, which is also a hybrid of MoE and linear attention, supports text, image and video input, and extends MoE to the original multimodular and Agent scene.

When the "capacity" problem is resolved, the next challenge is to allow models to reach the right conclusions through reasoning in the absence of direct memory answers.



# iv. Thinking: developing a model of Reasoning capabilities

Learning solves the question of whether models are knowledgeable, understandable and follow instructions, and "thinking" further:

> **Can models be derived from reasoning in the face of mathematical, code, logic and complex tasks that cannot rely directly on memory answers?**

There is a need to make a special distinction between two types of technology:

| Category                         | Core issues                                         | Typical technology                                                      | Whether or not it belongs to model capacity formation |
|------------------------------|--------------------------------------------------|---------------------------------------------------------------|----------------------|
| **Reasoning Training**       | How do you get the reasoning into a model?                         | Reasoning Data, Reasoning SFT, RL, GRPO                       | **Yes, focus of this chapter**     |
| **Inference-time Reasoning** | How can models that can already be reasoned be run with more thinking budgets? | CoT Prompting, Self-Consistency, Best-of-N, Test-time Scaling | **No, move to Longer Thinking** |

> **This chapter only discusses the first category: how Reasoning Capitality forms.**

## 4.1 COT: Important capability discovery, but not equal to Reasoning Training

**Chain-of-Thought Prompting Elicits Reasoning in Large Language Models**

> **Thesis id:** arXiv:2201.11903\
> **Title of paper:** Chain-of-Thought Prompting Elicits Reasoning in Large Language Models\
> **Author:** Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed H. Chi, Quoc V. Le, Denny Zhou,2022\
> **Published:** 28 January 2022 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2201.11903)｜[PDF](https://arxiv.org/pdf/2201.11903)

Core views

This paper is presented. **Chain-of-Thought (CoT, thought chain)Prompting**: In the example of few-shot, not only do you show the "Question Question Question Question Question Question Question Question Question Questions Question Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions . Q In Questions Questions Questions Questions Questions Questions Questions Questions Questions Questions Q About Questions Questions Questions Questions Questions Questions Q. Q. Q. Q. The The Q. The Q Q Q The Q The Q The The Q The Q The Q The Q The Q Q Questions Q The Q Questions Q Questions Questions Questions Questions Q Questions Questions Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Q Questions Questions Q Questions Questions Q Q Q Q Q Q Q Q Q Q Q

Its key finding is that for sufficiently large language models, this simple hint change can trigger complex reasoning without the need to fine-tune each task. Cot allows questions that were originally answered in one-time terms to be broken down into multiple intermediate steps that can be generated, giving the model more serial computation space.

<figure>
<img src="E:/arXiv/arXiv-2201.11903/assets/arXiv-2201.11903-figure-1.png" alt="Figure 1:Standard Tips and CoT Difference in hints" />
<figcaption aria-hidden="true">Figure 1: Distinction between standard and COT tips</figcaption>
</figure>

The left standard hint gives only questions and answers, and the model is wrong; the right COT hint gives the calculation in the example, and the model writes the middle reasoning before getting the right answer.

Specifically, the structure of the CoT example can be written (, ). The model continues to generate the reasoning text and answers by following the example. The paper does not train new reasoning models here; it shows that the large model is already capable of being activated by the appropriate context.

Proceeds

**A more complex representation of reasoning.** The paper observed COT upgrades in arithmetic, common sense and symbolic reasoning. The most visible result was from GSM8K: PLM 540B using eight CTTs reached 57% solver rate, 18% higher than standard tips, and slightly higher than the pre-optimal 55%.

<figure>
<img src="E:/arXiv/arXiv-2201.11903/assets/arXiv-2201.11903-figure-2.png" alt="Figure 2:GSM8K Quantified proceeds" />
<figcaption aria-hidden="true">Figure 2: Quantified proceeds from GSM8K</figcaption>
</figure>

The CTT for PaLM 540B is a 57% problem resolution rate for GSM8K; the standard tip for the same model is 18%, the best for the previous figure is 55%.

**Low adaptation costs and mission interoperability.** A simple change to the example in prompt, without the need for task-specific training data or fine-tuning, can be moved to different reasoning tasks at the same model checkpoint. This provides an important starting point for subsequent spontaneous sampling, tool call-up and post-debrising training; these follow-up methods are not the conclusions of this paper.

**Observable logic trajectory.** The intermediate text provides a clue to the error and can see a deviation in the model. But the paper also clearly preserves the boundary: CoT is an interpretable window for model behaviour, which does not assert that the text steps are complete and faithful to all calculations within the model.

**The benefits depend on the size of the model.** COT is not effective for all models. The paper observes that small models may generate fluid but illogical steps, with effects even below standard tips; and that benefits are mainly found in about 100 B parameters and above. This means that "making models longer" is not a theoretical guarantee in itself, and examples of quality, mission form and model capabilities are critical.

## 4.2 Ressoning Data: from "response data" to "debate process data"

Common forms of general command data:

``` text
Question
   ↓
Answer
```

Reasoning data further includes:

``` text
Question
   ↓
Reasoning Trace
   ├─ Step 1
   ├─ Step 2
   ├─ Step 3
   ↓
Answer
```

The key to change is not just "more answers", but training data began to include:

- How to dismantle the problem;
- How the intermediate conclusions are linked;
- How to validate or amend;
- How the final answer is derived from the reasoning process.

> **Reasoning Data helps to make models learn not only what the answer is, but also how it came out.**

## 4.3 Ressoning SFT: Modelling learns the reasoning paradigm first

Ressoning SFT can be understood as:

``` text
Pre-trained / Instruction Model
             ↓
      Reasoning Dataset
             ↓
            SFT
             ↓
      Reasoning-capable Model
```

It remains a monitoring learning process: the model is primarily a learning and imitation process on high-quality reasoning tracks.

It can therefore be simply understood that:

> **SFT lets the model first "see and learn" a good reasoning process.**

But there are limitations to imitation alone: training data cannot cover all complex issues, and models can easily learn superficial reasoning formats, without necessarily really finding better problem-solving strategies.

## 4.4 RL / GRPO: From imitation of reasoning to autonomous exploration

An important change in the Reasoning model is that intensive learning is beginning to be used more for training in complex reasoning.

``` text
Reasoning SFT
      ↓
Learning already Reasoning Trace
      ↓
RL / GRPO
      ↓
Based on mandate results Reward
      ↓
I'm exploring different things. Reasoning Strategy
```

The core change here is:

> **From "Imitation of how to push" to "exploring how to be more effective based on results rewards".**

**DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models**

> **Thesis id:** arXiv:2402.03300\
> **Title of paper:** DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models\
> **Author:** Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, etc., 2024\
> **Published:** 5 February 2024 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2402.03300)｜[PDF](https://arxiv.org/pdf/2402.03300)

Core views

DeepSeekMath claims:**High-quality, scalable mathematical data and high-impact enhanced learning are more powerful in driving the mathematical reasoning of open-source models than simply increasing the number of parameters.** The paper was based on DeepSeek-Coder-Base-v1.5 7B and continued to pre-trained 120B mathematically relevant token and blended into natural language and code data.

Data are not directly accessible. The author starts from Common Crawl, filtering, manually reviewing and updating the classification for seeds such as OpenWebMath, and building DeepSeekMath Corpus. This focuses on transforming scattered and more noiseful mathematical content from the public web page into high-quality language that can be used for pre-training.

In the post-training phase, the paper presents GRPO (Group Relative Policy Optimization). Instead of training PPOs individually, common critic/value model results are used to estimate relative baselines; this saves training resources and directly optimizes results awards on mathematical subjects. For output (i), comparative advantages within the group can be summarized as:

$$
A_i=\frac{r_i-\operatorname{mean}(r_1,\ldots,r_G)}{\operatorname{std}(r_1,\ldots,r_G)}.
$$

So this paper is not just a 7B mathematical model, but gives a combination path:**Code base  ⁇  pre-training data for fine-screened mathematics  ⁇  mathematical command fine-tuned  ⁇  low-cost grPO intensive learning.**

Proceeds

**Proof of data quality can significantly reduce the gap in scale.** DeepSeekMath-Base 7B, which in his thesis amounted to GSM 8K 64.2%, MATH 36.2%, shows that a much smaller model, with appropriate data, also has strong mathematical skills compared to the performance of Minerva 540B.

**It was a very good time to update the results of the open source mathematical reasoning.** DeepSeekMath-RL 7B reached 51.7% when using no external tools or voting; 60.9% when using 64 samples of self-consistency. Figure 1 shows that the model is clearly in the lead in the open source model compared to the paper and is close to the Gemini-Ultra / GPT-4 reference level indicated in the figure.

<figure>
<img src="E:/arXiv/arXiv-2402.03300/assets/arXiv-2402.03300-figure-1.png" alt="Figure 1:Open source model in MATH Top Top-1 Accuracy Rate" />
<figcaption aria-hidden="true">Figure 1: Top-1 accuracy of open source model on MATH</figcaption>
</figure>

*Figure 1 (dissertation PDF p. 1): When no external tools were used or votes were cast, DeepSeekMath-7B had a Top-1 accuracy of 51.7 per cent on the competition MATH benchmark, which is higher than the other open source models in the figure.[Figure 1](https://arxiv.org/pdf/2402.03300#page=1).*

**GRPO brings up in the field and beyond.** The paper reported that GRPO had raised DeepSeekMath-Instract's GSM8K from 82.9% to 88.2%, MATH from 46.8% to 51.7%, CCAMH from 84.6% to 88.8%. This supported the judgment that "rewards of results are not just memory training issues, but can also be migrated to relevant mathematical tasks".

**The applicable borders also exist.** These findings are mainly aimed at mathematical reasoning and the way in which the assessments, data and results are validated. Mathematic pre-training does not automatically make models stronger on all open missions; the effectiveness of GRPO also depends on the reliability of the rewards, the adequacy of sampling, and whether the answer to the subject matter can be judged. The closed-source model in the diagram is a reference line in the paper and cannot be considered a strict price comparison across the versions and settings.

## 4.5 DeepSeek-R1: Reasoning RL as a modeling ability to evolve the main line

**DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning**

> **Thesis id:** arXiv:2501.12948\
> **Title of paper:** DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning\
> **Author:** DeepSeek-AI et al., 2025\
> **Published:** 22 January 2025 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2501.12948)｜[PDF](https://arxiv.org/pdf/2501.12948)

Core views

The core conclusions of the paper are:**In missions where the answers can be reliably validated, language models can rely only on reward for results in enhanced learning, with the emergence of reasoning such as reflection, validation, and attempts at alternative strategies, without first being monitored by artificially marked reasoning tracks.**

The authors first train DeepSeek-R1-Zero: Building on DeepSeek-V3-Base, skips the conventional SFT pre-set, using GRPO (Growing Relative Policy Optimization) directly to RL. For the same question, the old strategy sample group answers; the comparative advantage of each response is grouped by a group of awards:

$$
A_i=\frac{r_i-\operatorname{mean}(r_1,\ldots,r_G)}{\operatorname{std}(r_1,\ldots,r_G)}.
$$

Incentives are derived mainly from the validity of the final answer, and format constraints are added to enable the model to place reasoning and answers in the specified label. It is important that the training goal does not specify "how to think step by step" but rather allows the model to find itself a more effective path of reasoning through feedback of results.

<figure>
<img src="E:\arXiv\arXiv-2501.12948\assets\arXiv-2501.12948-figure-1.png" alt="Figure 1:R1-Zero Yes. RL Accuracy and length of response" />
<figcaption aria-hidden="true">Figure 1: R1-Zero Accuracy and Response Length in RL</figcaption>
</figure>

*Figure 1 (paper PDF p. 4): The left figure shows R1-Zero's accuracy on AIME is increased with RL training; the right figure shows a synchronized increase in the average length of the response, indicating that the model is gradually investing more token to solve the reasoning tasks. Source:[Figure 1](https://arxiv.org/pdf/2501.12948#page=4).*

Full DeepSeek-R1 is not just a "pure RL". Using R1-Zero as the starting point for exploration, the paper combines rejection of sampling, RL and SFT: both retain the ability to reason and use additional data to improve the general performance of readability, linguistic consistency and open missions.

Proceeds

**It proved that a verifiable incentive could inspire reasoning.** Figure 1 directly quantifys the process: AIME's Pass@1 rose from 15.6% to 77.9% of the paper reports, while the average response length of the model increased significantly. The "longer" here is not the goal itself, but rather the model learns to invest in more reasoning steps under the pressure of the result.

**Reduce reliance on manual reasoning models.** Math, code competitions, and some STEM topics have answers or test examples as objective certifiers, which are trained to convert mass error into reliable signals. Models also have the opportunity to explore solutions different from human models, compared to only human-written COTs.

**Migration of reasoning to smaller models.** It was noted that the model's reasoning sample could be used to distill small models, which could be learned from effective tracks found by teachers without having to bear the same magnitude of RL search costs.

**The applicable borders were also clarified.** R1-Zero, which is a pure RL, has problems with readability, linguistic mixing, etc., and questions and answers to writing and open domains are inadequate; therefore, complete R1 still requires multi-stage data and post-training. More fundamentally, this path relies on automatic rewards and cannot be a direct substitute for human preferences for subjective, open missions. Nor is the resulting reasoning automatically equivalent to a complete and faithful record of internal model calculations.

## 4.6 Evolution of the ability to "think"

``` text
Large models have potential reasoning capabilities.
        ↓
CoT Prompting
Discovery: Intermediate steps can stimulate Reasoning
        ↓
Reasoning Data
Starts the dynamic log reasoning process
        ↓
Reasoning SFT
Learn high-quality reasoning tracks
        ↓
RL / GRPO
Explore the reasoning strategy based on the outcome reward.
        ↓
Reasoning Model
Put!“Thinking.”Turned into a more stable modeling capability.
```

> **The COT Propting, Self-Consistency, Best-of-N, Seach, Teest-time Scaling has not disappeared. They solve another problem: models that are already thinking, can you put more calculations into the reasoning for a better answer? This paper is "long thought" in the back.**

------------------------------------------------------------------------

# V. Looking far away: from short context to 1M+Context

The long context is the key chapter of this paper linking "model capabilities" and "debate engineering". It contains three continuing questions:**Can the window grow longer and then it can be used well and can really run at a cost.**

## 5.1 Length of Window: Extension

"Female" solution model**Up to how much context you can receive**. It deals with both the location code/Attention structure and the length of training and context data.

### 5.1.1 Value of context

The solution is a model.**Maximum number of Tokens allowed**It starts with the question of location and the length of training.

### 5.1.2 ROPE, YARN, DCA and iROPE

- Multiple technical specifications, contracts or product manuals analysed at the same time
- Understand files, configurations, logs and tests in code repository
- Keep the track and tool results of a long Agent task
- Cross-document, cross-section evidence in one reasoning

<figure>
<img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/images/image-20260821152358785.png" alt="A long context" />
<figcaption aria-hidden="true">A long context</figcaption>
</figure>

However, window 1M only allows input of 1M Token, which is not equal to the fact that the model is able to use each location accurately, or that deployment costs are reasonable.

### 5.1.3 ROPE: Giving focus a sense of relative location

**RoFormer: Enhanced Transformer with Rotary Position Embedding**

> **Thesis id:** arXiv:2104.09864\
> **Title of paper:** RoFormer: Enhanced Transformer with Rotary Position Embedding\
> **Author:** Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu,2021\
> **Published:** 20 April 2021 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2104.09864)｜[PDF](https://arxiv.org/pdf/2104.09864)

Core views

RoFormer Presents **RoPE (Rotary Cooperation Embeding, Rotation Location Encoding)**: do not add the position vector to the token, but rotate each pair of dimensions of Query and Key by their location. Thus, the attention score contains both absolute position information and naturally relies only on the relative distance between tokens.

In a two-dimensional scenario, the vector of position (m) will rotate an angle (m). Extension to (d) dimension time, RoPE will have two dimensions in two groups, each using a rotation matrix with a frequency (*i) (R*){,m}⁇ d). So the internal content of the attention is:

$$
(R_{\Theta,m}^d W_qx_m)^\top(R_{\Theta,n}^d W_kx_n)
=x_m^\top W_q^\top R_{\Theta,n-m}^d W_kx_n.
$$

Only (n-m) appears on the right, which is why RoPE encodes relative position information directly into anattention score. On the project, it is not a visible construction of a large rotation matrix, but a sin/ cos group of elements on an even/ odd dimension, so it is directly embedded in the attention Q, K calculations.

<figure>
<img src="E:/arXiv/arXiv-2104.09864/assets/arXiv-2104.09864-figure-1.png" alt="Figure 1:RoPE of the United Nations" />
<figcaption aria-hidden="true">Figure 1: An indication of the achievement of RoPE</figcaption>
</figure>

*Figure 1 (dissertation PDF p. 5): 2D rotation in the upper part to explain how the position is changed Query/Key; and 2D space in the lower part to extend the same operation to a multidimensional vector. Source:[Figure 1](https://arxiv.org/pdf/2104.09864#page=5).*

Proceeds

**The location code becomes relative distance.** The rotationed Q-K buildup is determined by location difference, not by each location vector. This allows the model to use "how far apart" information more directly in the focus calculation.

**Long-term flexibility and long-range decay.** The paper uses different frequency rotations and analyzes the long-range decay that occurs when relative distance increases: the dependence on distant tokens is naturally weaker. This is consistent with the instincts that there is usually greater local connection in many language assignments, without requiring a separate list of locations for each fixed location.

**Compatible linear attention.** Many relative location programs need to be adapted to the specific form of the focus fraction; RoPE only does the rotation associated with the position on Q, K, so it can be combined with linear attention and preserve the calculation of linear complexity. This is the engineering advantage highlighted in the paper relative to the additional location coding program.

<figure>
<img src="E:/arXiv/arXiv-2104.09864/assets/arXiv-2104.09864-figure-3.png" alt="Figure 3:RoPE Loss curve in pre-training" />
<figcaption aria-hidden="true">Figure 3: ROPE Loss curve in pre-training</figcaption>
</figure>

*Figure 3 (dissertation PDF p. 10): The MLM training losses for RoFormer in the left figure are lower than for BERT; the Performer language model losses for RoPE in the right chart are lower than those for the non-RoPE version. Source:[Figure 3](https://arxiv.org/pdf/2104.09864#page=10).*

**The benefits of the experiment have emerged across two categories of attention.** The paper report RoFormer stabilizes over several alternative location codes in long text classification data and observes faster contraction and lower training losses in figure 3; this appears in both standard Transformer pre-training and in the linear focus settings of Performer.

**Boundaries: RoPE is the location expression mechanism and is not an automatic context solution.** It provides the structure needed for extrapolation and relative location modelling, but the actual length of the context available is still influenced by the length of training, frequency design, attention realization and follow-up training strategy. The empirical evidence in this paper is derived mainly from the long text classification, translation and pre-training settings at the time, and should not be directly equivalent to the full capacity of the later hyper-text model.

### 5.1.4 YaRN: Expand the location of existing RoPE models

YaRN adjusts the scaling of different frequency dimensions to help the already existing RoPE model adapts to a longer context at lower cost. It solves the out-push and does not directly lower the Attention count.

**YaRN: An efficient extension of the context window of the large language models**

> **Thesis id:** arXiv:2309.00071\
> **Title of paper:** YaRN: Efficient Context Window Extension of Large Language Models\
> **Author:** Bowen Peng, Jeffrey Quesnelle, Honglu Fan, Enrico Shippole,2023\
> **Published:** 31 August 2023 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2309.00071)｜[PDF](https://arxiv.org/pdf/2309.00071)

Core views

- **Problem: The "location scale" of the RoPE model will cross the border.** The model pre-training has only seen a series of lengths (L); after pulling the context directly to (L ' ), the phase mode of RoPE, which rotates, falls outside the training distribution, and the long text capability is significantly degraded.
- **YaRN's claim is not that all the dimensions of the position should be scaled up without discrimination.** It consolidates the existing position plug-in (PI) and NTK-aware plugins into a line and proposes **NTK-by-parts**: Division of wavelengths according to the RPE dimensions. Short wavelengths are maintained to maintain local relative positions; long wavelengths are inserted to fit longer global positions; the middle area is smoothed.
- **And it's in line with the concentration temperature scaling.** The paper referred to this combination as YaRN, which made the distribution of attention more stable after the extension of length; the core was to address both "how the frequency of location changes" and "how the attention score calibrates".

<figure>
<img src="E:/arXiv/arXiv-2309.00071/assets/arXiv-2309.00071-figure-1.png" alt="Figure 1:From RoPE Present. YaRN Methodological relationship chart" />
<figcaption aria-hidden="true">Figure 1: Methodological relational chart from RoPE to YaRN</figcaption>
</figure>

*Figure 1 (page 2 of the original paper): YaRN's methodological context. The RoPE receives YARN via two lines of information, namely, Project International and NTK-aware; lastly, insert attention temperature scaling.[Articles PDF](https://arxiv.org/pdf/2309.00071#page=2).*

Proceeds

- **(c) Expansion of training in more provincial contexts.** Thesis reported that YaRN required approximately less training token to achieve the same effect than the previous method **10 times**There's about a few training steps. **2.5 times**;in less than the original pre-training data approximation **0.1%** These are the results of the papers set out in its LLAMA and other experiments.
- **It makes the long context more operational.** It translates the high-cost issue of "teaching a long window model" into relatively light-weight RoPE parameter adjustments and minor fine-tuning of a small number of long text, providing common thinking for the engineering practice of subsequent long context models.
- **Supporting a certain degree of non-division extension.** It was also suggested that Dynamic-YaRN: the dynamic scaling of reasoning could extend the context window to more than twice the original without fine-tuning; however, the actual length of available time still depended on model, task and long text assessments.
- **Boundary: Longer is not equal to free calculation.** YaRN is mitigated by an extrapolation of location codes and training efficiency; the presence and calculation of standard full attention will continue to grow rapidly with the length of the sequence, and thus often need to be matched with efficient attention, KV Cache or a thin/scattered mechanism.

### 5.1.5 Other location extension routes: DCA / iRoPE

DCA and iRoPE are both further explored for long context position modelling, but compared to **RoPE → YaRN → Long-context Training**, not as the main course line.

| Technology      | Core thinking                                                    | Origin of the representative                                               |
|-----------|-------------------------------------------------------------|--------------------------------------------------------|
| **DCA**   | Press the Chunk tissue to control the relative position after the length of the training   | [LongRoPE2 / DCA related context work](https://arxiv.org/) |
| **iRoPE** | Use of RoPE on some layers, partially weakened or cancelled rotations to improve length push | Just as a location code extension.                           |

> **The main course line continues: RoPE provides the basis for location,  ⁇  YaRN and so on, and Scaling Extension Window,  ⁇  Long-content Training determines whether the model really has a long context.**

## 5.2 Can it be used after a long period: Effictive Context

Support 128K, 1M Token only indicates that "windows are big enough" and does not mean that the model can reliably use each location in the window.

A distinction must be made between:

``` text
Maximum context length
      ↓
How long is the interface allowed?
      │
      ≠
      │
Valid Context Length
      ↓
How far can models really be retrieved, connected, deduced?
```

" Vision " is the length of the window, and " Vision " is the effective length. Even if the model allows the input of 1M Token, it can be forgotten, remote retrieval failed or cross-section reasoning decreased.

### 5.2.1 The length of the three contexts must be distinguished

| Concept               | Meaning                                 | Typical judgement.                           |
|--------------------|--------------------------------------|----------------------------------------|
| **Maximum context length** | Maximum number of API or model configurations accepted Token     | Configure ceilings, interface limits                     |
| **Valid Context Length** | How far can information still be reliably retrieved and reasoned?       | Needle-in-a-Haystack, LongBech, etc. |
| **Length of Project Available**   | How long can deployments be achieved with acceptable delays, costs and co-locations | TTFT, Visible Occupancy, Spam and Cost Test         |

### 5.2.2 Contextual training

Common practices include:

- Gradual extension of training from shorter series
- Add long documents, long code and multi-document training data
- Add remote search, cross-chapter linkages and long-range reasoning tasks
- Reinforcement of context instructions for post-training
- Use a special assessment instead of a configuration window

### 5.2.3 Long context, RAG and memory

| Programme               | Main roles                 | It's a better scene.                   |
|--------------------|--------------------------|--------------------------------|
| **Context**       | Read as a whole in a single task     | Limited material, need for global linkages         |
| **RAG**            | Screening of relevant materials from the mass of knowledge | The knowledge base is large, frequently updated and needs to be quoted |
| **Memory system**       | Inter-session to save information that can be maintained   | User preferences, long-term assignments, historical experience   |
| **RAG + Long Context** | I'll read it first.                 | Integrated analysis from mass screening   |

> RAG is responsible for "searching", long context is responsible for "reading", and memory systems are responsible for "long-term preservation and updating".

------------------------------------------------------------------------

## 5.3 Why is the context naturally leading to the optimization of reasoning?

``` text
                 Context Window It's getting longer.
                           │
              ┌────────────┴────────────┐
              ↓                         ↓
        KV Cache It's getting bigger.          Attention / Prefill It's getting heavy.
              │                         │
              ↓                         ↓
           It's saved. It's fast.
              │                         │
              └────────────┬────────────┘
                           ↓
                        I can run.
```

> **A long-term determination of whether the model has a context capability; a running decision of whether the context is really engineeringly useful.**

------------------------------------------------------------------------

> **Key turning points:** The longer the context, the bigger the KV Cache, the heavier the Prefill/Attention. And then, naturally, the problem is brought from the model capacity to the availability of the project:**When you look far, you have to live, count fast, throw up fast, carry too much, think too long.**

------------------------------------------------------------------------

# VI. UNDERSTANDING: From Text-only to Multimedia Perception

The context solves the information that the model can handle at once.**How long?**; multimodular solutions are information that models can understand**How rich is it?**.

```text
                         Model input capacity
                              │
                 ┌────────────┴────────────┐
                 ↓                         ↓
               I can see far away. I can understand.
           Long Context                Multimodal
                 │                         │
           4K → 128K → 1M+         Text → Image
                                  → Audio → Video
```

> **The "Face of View" of the long context extension model, and the "Sensitivity dimension" of the multi-modular extension model.**

This capacity is particularly important for Agent.

Traditional Text-only LLM must first translate the real world into words; Multimedia Model can read directly pictures, Screenshot, Audio, Video and even Environmental State, providing a sensory basis for GUI Age, Computer Use, and so on.

```text
The real world.
   │
   ├─ Text
   ├─ Image / Screenshot
   ├─ Audio
   ├─ Video
   └─ Environment State
             ↓
      Multimodal Model
             ↓
          Reasoning
             ↓
           Action
```

Thus, multi-modules correspond to a very basic capability in the Age of Agent:

> **Perception: To enable models to directly sense the environment.**

------

## 6.1 Multimodular Real Algorithms

The MMA model is not simply "adding pictures to LLM."

From the algorithm, it went through it. **Modality Tokenization, Cross-modal Alignment, Vision-Language Connection**Here. **Native Multimodal, Multimodal Reasoning, Multimodal Agent** I've changed the paradigm many times.

```text
Text-only
   ↓
Modality Tokenization
"How does a different pattern turn out? Token"
   ↓
Cross-modal Alignment
"How do you match the symmetry of different patterns?"
   ↓
Vision Encoder + Connector + LLM
"How do we get visual access? LLM"
   ↓
Multimodal Instruction Tuning
"How do you understand the polymorphic instructions?"
   ↓
Multi-Modality Expansion
"From Image Expand Audio / Video / Sensor"
   ↓
Unified Multimodal Modeling
"How do you model in one way or another?"
   ↓
Native / Omni
"Look. + Listen. + Say it."
   ↓
Multimodal Reasoning
"It's based on perception."
   ↓
Multimodal Agent
"Perception → The reasoning. → Action"
```

You can further compress it to:

> **Tokenization → Alignment → Connection → Instruction Tuning → Unification → Reasoning → Action**

| Phase                     | Representing technical / model                 | Core changes                                    |
| ------------------------ | ------------------------------- | ------------------------------------------- |
| **Modular Tokenization**        | ViT                             | Image → Patch → Visual Token                |
| **Cross-modular Alignment**           | CLIP                            | Image / Text → Shared Semantic Space        |
| **Modular Connection**             | Flamingo, BLIP-2, LLaVA         | Vision Encoder → Connector → LLM            |
| **Multi-modular command**         | LLaVA                           | Image + Instruction + Response              |
| **Multimodular Extension**           | ImageBind                       | Image / Text / Audio / Deep /... Alignment       |
| **Integrated Modelling Exploration**         | Chameleon                       | Mixed-modal Early Fusion                    |
| **Native / Omni**        | Gemini, Qwen3-Omni              | Text / Image / Audio / Video Joint Understanding and Generation |
| **Multimodal Reasoning** | Qwen3-VL, Qwen3-Omni Thinking   | Go further from "sension" to "sension-based reasoning"            |
| **Multimodal Agent**     | Visual Agent, Computer Use, VLA | Perception → Reasoning → Action             |

Attention needs to be paid to:

> **This is not a linear structure route that all models follow strictly, but rather the overall evolution of Multimedia Capital.**

For example, Chameleon represents the important exploration of Unified Token / Early Fusion, but does not mean that all follow-up Frontier Multimedia Model must adopt a fully unified separation of Token Architecure.

------

## 6.2 VIT: Images can also be token

Vision Transformer solves one of the most fundamental problems:

> **Can the image become a Token like a text, and then go straight to Transformer?**

The answer is yes.

VIT cut pictures into fixed size Patch:

```text
Image
  ↓
Image Patches
  ↓
Patch Embedding
  ↓
Visual Tokens
  ↓
Transformer
```

So the text and the image began to converge in the form of calculations:

```text
Text  → Text Token  → Transformer
Image → Patch Token → Transformer
```

------

**Key paper: Vision Transformer**

**An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale**

> **Models:** Vision Transformer(ViT)  **Modeler:** Google Research\
> **Thesis id:** arXiv:2010.11929\
> **Title of paper:** An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale\
> **Author:** Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, and others, 2020\
> **Published:** 22 October 2020 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2010.11929)｜[PDF](https://arxiv.org/pdf/2010.11929)

Core views

ViT's breakthrough is to consider images as token sequences: cut pictures to a fixed size patch, linear projection to embedding, encoded with a learningable `[CLS]` After the token, enter the standard Transformer Encoder.**CNN is no longer needed as a visual backbone.**

- **Patch is the word for visual.** Yeah. `H×W` Images, `P×P` Slice the pieces and get it. `N = HW/P²` token; e. g. 16x16 Patch conversion of space images to length in the title `N` the sequence.
- **The structure is extremely simple.** Watch embedding Transformer Encoder `[CLS]` This indicates that the MLP is classified as header; the encoder is still Layer Norm, Multi-Head Attention, MLP and disability.
- **The key premise is large-scale pre-training.** If only small and medium-sized visual data sets are trained, ViT is often less likely to summarize more biased CNN; Transformer's scalability appears when pre-trained and fine-tuned on big data such as JFT-300M.

![Figure 1: ViT structure overview](E:/arXiv/arXiv-2010.11929/assets/arXiv-2010.11929-figure-1.png)

*Figure 1 (page 3 of the original paper): Images are cut to a patch and lined into, stacking position code and learningable token and sent to Transformer Encoder; CLS indicates an output category by MLP Head. Source:[Articles PDF](https://arxiv.org/pdf/2010.11929#page=3).*

Proceeds

- **Proves that pure Transformer can be a strong visual backbone.** After large-scale pre-training, ViT can be comparable or better than the strongest CNN in relocation missions like ImageNet, CIFAR-100, VTAB.
- **Better scale paths.** The paper showed that with the expansion of models and pre-training data, ViT performance/calculation balances were better than multiple types of ResNet and hybrid models; this laid the backbone paradigm for subsequent visual base models.
- **Harmonization of structures.** Text and images can be expressed as token sequences, allowing the model, training and migration methods of Transformer to be reused in a polymodular.
- **Boundary: Attention remains bound by token numbers.** The higher resolution of images increases the number of watch tokens, with a double increase in standard full-occupancy spending; moreover, the lack of a CNN localization bias means that Vit is more sensitive to the scale of pre-training.

> **The key meaning of VIT is not "it is already a model of multimodulars", but it demonstrates that visual information can also be made available to Token and handed over to Transformer modelling, providing the basis for a subsequent unified multimodular architecture.**



------

## 6.3 CLIP: Make pictures and text "right"

There it is:

```text
Image Encoder
+
Text Encoder
```

This does not mean that the picture is naturally the same as the text, and that it is not the same as the text.

The next question, therefore, is:

> **How does the model know that a dog picture is the same semantic concept as Doug in the text?**

CLIP use:

**Contrastive Learning**

Fix it.

```text
Image → Image Encoder → Image Embedding ─┐
                                         ├→ Contrastive Learning
Text  → Text Encoder  → Text Embedding ──┘
                         ↓
                 Shared Semantic Space
```

| Technology     | Issues addressed                    |
| -------- | ----------------------------- |
| **ViT**  | How does the picture mean by Transformer? |
| **CLIP** | How do images and texts match semantics?  |

> **Change of abilities: from "see pictures" to "understand the correspondence between pictures and words".**

------

**Key paper: CLIP - Learning from graphics to obtain a zero-sampling migration visual model**

> **Models:** CLIP  **Modeler:** OpenAI\
> **Thesis id:** arXiv:2103.00020\
> **Title of paper:** Learning Transferable Visual Models From Natural Language Supervision\
> **Author:** Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, etc., 2021\
> **Published:** 26 February 2021 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2103.00020)｜[PDF](https://arxiv.org/pdf/2103.00020)

Core views

CLIP closes the training image encoder with text encoders with 400 million Internet images: draws up the true image pairs in a bat, and the matching pairs are distanced. After training, class names can be written as natural language tips and coded as text vectors; those with the highest similarities with text vectors are the zero sample classification results.

- **The monitoring was extended from fixed labels to open text.** The text describes the concept of natural coverage of more and avoids the recollection of artificial classification labels for each downstream data set.
- **The core objective is to compare learning within the bat.** Trains the matching of image text with text image, so that the two mosaics are aligned to a common embedded space.
- **Catalogue is constructed by prompt provisionally.** Will `a photo of a {label}` . The template text embeding as a sorter weight does not train downstream linear heads.

![Figure 1: CLIP comparative pre-training and zero sample classification](E:\arXiv\arXiv-2103.00020\assets\arXiv-2103.00020-figure-1.png)

*Figure 1 (original paper p. 2): Match the correct graphic matching on the left; fill the class name in prompt on the right, generate the classification by text encoder, and compare it with the image embedding to achieve zero sample predictions. Source:[Articles PDF](https://arxiv.org/pdf/2103.00020#page=2).*

Proceeds

- **Zero sample migration.** On more than 30 visual data sets, CLIP can move directly to missions such as OCR, action recognition, geopositioning and fine particle size classification.
- **ImageNet does not need to compete.** The paper reported that the ImageNet zero sample of CLIP had an accuracy rate of the original ResNet-50, which used an ImageNet tag image training of 1.2 million.
- **Build a model for pre-training in visual language.** The common representation of images and natural languages makes open terminology identification, retrieval and multi-modular models an extended route.
- **Boundaries: Data and tips shape behaviour.** The Internet graphics pair contains noise and prejudice; downstream zero sample effects also depend on category text expression and prompt design.

------

## 6.4 Vision + LLM: Visual Real Access to Language Model

The classic Vision-Language Model Architecture began to form:

```text
Image
  ↓
Vision Encoder
  ↓
Visual Features
  ↓
Connector / Modality Interface
  ↓
LLM
  ↓
Language Response
```

What is most understandable at this stage is not the name of the model itself, but:

> **The visual features are how to get into LLM.**

------

### 6.4.1 Flamingo:Cross-Attention

Flumingo usage:

```text
Vision Encoder
      ↓
Perceiver Resampler
      ↓
Visual Tokens
      ↓
Cross-Attention
      ↓
Frozen Language Model
```

Core ideas:

> **Through Cross-Attention, visual information is injected into the language model.**

**Papers:**

https://arxiv.org/abs/2204.14198

------

### 6.4.2 BLIP-2:Q-Former

BLIP-2 use:

**Q-Former**

As a bridge between Vision Encoder and LLM.

```text
Image
  ↓
Frozen Vision Encoder
  ↓
Visual Features
  ↓
Q-Former
  ↓
Small Query Tokens
  ↓
LLM
```

Core ideas:

> **Instead of poking all the Visual Features to LLM, you can extract the most relevant language-related information from a small number of Learnable Querys.**

**Papers:**

https://arxiv.org/abs/2301.12597

------

### 6.4.3 LLaVA:Projector + Visual Instruction Tuning

LLAVA uses a more direct approach:

```text
Image
 ↓
CLIP Vision Encoder
 ↓
Visual Features
 ↓
Linear Projector
 ↓
LLM
```

The real impact is as follows:

**Visual Instruction Tuning**

Training data from:

```text
Image ↔ Caption
```

It will be further transformed into:

```text
Image
 +
Instruction
 +
Response
```

So the model is from:

> "understanding whether the image and text correspond"

Further directions:

> "Perform user instructions based on pictures."

**Papers:**

https://arxiv.org/abs/2304.08485

------

### 6.4.4 Three Connector routes

| Work         | Key structures                              | Core role                                             |
| ------------ | ------------------------------------- | ---------------------------------------------------- |
| **Flamingo** | Perceiver Resampler + Cross-Attention | Injecting visual features into language models after compression                         |
| **BLIP-2**   | Q-Former                              | Extract language-related visual information from Learnable Query          |
| **LLaVA**    | Projector + Visual Instruction Tuning | Simple connection Vision Encoder with LLM and multimodular command training |

Together, they accomplish:

```text
Vision Encoder
      ↓
Visual Representation
      ↓
Connector
      ↓
LLM
```

> **It's not about three types of Connéctor who "finally wins" but about the visual token that enters LLM from independent Encoder and opens the Vision-Language Mode.**

------

## 6.5 From Image + Text to Real Multi-Modality

The early Multimedia LLM actually consisted mainly of:

```text
Image ↔ Text
```

That is:

**Vision-Language Model**

Then the model begins to process:

```text
Image
Text
Audio
Video
Depth
Thermal
IMU
...
```

The question comes from:

> **How do Image and Text?**

Expand to:

> **How can we share semantics of many different forms?**

------

### 6.5.1 ImageBind:One Embedding Space

ImageBind will:

```text
Image
Text
Audio
Depth
Thermal
IMU
```

When the many patterns are aligned to:

```text
One Embedding Space
```

Overall structure:

```text
Text ─────┐
Image ────┤
Audio ────┤
Depth ────┼→ Shared Embedding Space
Thermal ──┤
IMU ──────┘
```

It represents a technological change:

```text
Image ↔ Text
      ↓
Multiple Modalities
      ↓
Shared Semantic Space
```

**Papers:**

https://arxiv.org/abs/2305.05665

> **Evolution: Multimedia continues to move from "text alignment" to "multimodular sharing semantic space".**

There is no need to develop full training details for ImageBind because its main value in this paper is:

> **Marks the Multi-Modality Exchange, a technical node.**

------

## 6.6 Unified Multimedia Modeling: from an "outside model" to a unified model

VLM:

```text
Vision Encoder
      ↓
Connector
      ↓
LLM
```

The essence of this is that it is:

> **Different modes are handled by different modules and then access to the language model.**

Further research will be directed towards:

```text
Text  → Text Tokens  ─┐
Image → Image Tokens ─┼→ Transformer
Audio → Audio Tokens ─┘
```

That is:

> **Can we model different patterns in more uniform expressions and Transformer Architecture?**

------

### 6.6.1 Chameleon:Mixed-Modal Early Fusion

Chameleon is a very representative job in this direction.

It uses:

**Token-based Early Fusion**

Will:

```text
Text
 ↓
Text Tokens

Image
 ↓
Image Tokens
```

Composition:

```text
Mixed-modal Sequence
```

And then it's modeled by Unified Transformer.

```text
Text Tokens  ─┐
              ├→ Mixed-modal Sequence
Image Tokens ─┘
                       ↓
                Unified Transformer
```

**Papers:**

https://arxiv.org/abs/2405.09818

> **Evolution: Multimedia began to explore more uniform Token / Transformer Architecture by using the "Vision Encoder + Connéctor + LLM" peripheral connection.**

But here's what needs to be noted:

> **Unified Token / Earthly Fusion is an important technical route, not the only structure for all follow-up Frontier Multimedia Mode.**

Follow-up Qwen3-VL, Qwen3-Omni, etc. will still retain specific Encoder, Tokenizer, or General Module for different Modality.

So more precisely:

```text
Modular Multimodal
        ↓
Unified Multimodal Modeling Exploration
        ↓
Native Multimodal Foundation Model
```

It's not a simple interpretation:

```text
All molars
 ↓
It's all gonna have to be completely unified. Token
```

------

## 6.7 Native / Omni: Unified understanding, generation and real-time interaction

Multimedia Mode continues from:

```text
Image + Text
     ↓
Text
```

Direction:

```text
Text
Image
Audio
Video
  ↓
Native Multimodal Model
  ↓
Text
Speech
Image
Video
```

The focus is also from:

> **What input mode does the model support?**

Further extend to:

- Multimodal Joint Understanding;
- Multimodal Long Context;
- Spatial Reasoning;
- Temporal Reasoning;
- Audio / Video Understanding;
- Real-time Streaming Interaction;
- Speech-to-Speech;
- Multimodal Generation;
- Multimodal Reasoning.

This phase can be understood by two Qwen routes:

```text
                  Qwen Multimodal
                        │
            ┌───────────┴───────────┐
            ↓                       ↓
        Qwen3-VL               Qwen3-Omni
            │                       │
       Vision-Language            Omni-modal
            │                       │
       Image / Video        Image / Video / Audio
            │                       │
            ▼                       ▼
 Spatial-Temporal          Thinker-Talker MoE
    Reasoning               Real-time Speech
 Visual Agent              Multimodal Reasoning
```

The two are not a simple back-to-back version.

Simple understanding:

> **Qwen3-VL focuses on "better-sighted, longer-sighted, visual-based reasoning and action".**

And:

> **Qwen3-Omni focuses on "Look + Hear + Say + Logic" for a uniform real-time interaction.**

------

## 6.7.1 Qwen3-VL: From Vision-Language to Spatial-Temporal Reassoning

The VL route for Qwen can be summarized as:

```text
Qwen-VL
   ↓
Qwen2-VL
   │
   ├─ Dynamic Resolution
   └─ M-RoPE
   ↓
Qwen2.5-VL
   │
   ├─ Dynamic FPS
   ├─ Window Attention
   └─ Visual Agent
   ↓
Qwen3-VL
   │
   ├─ Interleaved-MRoPE
   ├─ DeepStack
   ├─ Text-based Time Alignment
   ├─ 256K Multimodal Context
   └─ Multimodal Reasoning / Agent
```

------

**Key papers: Qwen3-VL Technical Report**

**Qwen3-VL Technical Report**

> **Thesis id:** arXiv:2511.21631
> **Published:** November 2025
> **Core orientation:** Vision-Language, Long Multimodal Context, Spatial-Temporal Reasoning, Multimodal Agent

**Technical Report:**

https://arxiv.org/abs/2511.21631

Qwen3-VL focuses most on three issues:

| Technology                          | Role                               | One word.              |
| ----------------------------- | ---------------------------------- | ----------------------- |
| **Interleaved-MRoPE**         | Modelling space and time positions for uniform text, images and videos | **Better denote space + time** |
| **DeepStack**                 | Insert VIT multilayer visual features into LLM        | **Not just Vit. Last floor.** |
| **Text-based Time Alignment** | Use visible text timetamps to align video time     | **Video time position is more accurate.**  |



------

## 6.7.2 Qwen3-Omni: from multimodular understanding to real time Omni Interaction

The Qwen Omni route can be summarized as follows:

```text
Qwen-Audio
    ↓
Qwen2-Audio
    ↓
Qwen2.5-Omni
    │
    └─ Thinker-Talker
    ↓
Qwen3-Omni
    │
    ├─ Thinker-Talker MoE
    ├─ Multimodal Reasoning
    ├─ Multi-codebook Speech Codec
    ├─ Causal ConvNet
    └─ Real-time Streaming Speech
```

------

**Key paper: Qwen3-Omni Technical Report**

**Qwen3-Omni Technical Report**

> **Thesis id:** arXiv:2509.17765
> **Published:** September 2025
> **Core orientation:** Omni-modal Perception, Multimodal Reasoning, Real-time Speech

**Technical Report:**

https://arxiv.org/abs/2509.17765

The core structure of Qwen3-Omni is:

**Thinker-Talker MoE**

```text
        Text
        Image
        Audio
        Video
          │
          ▼
       Thinker
  "Understood. + The reasoning."
          │
      ┌───┴────┐
      │        │
      ▼        ▼
    Text     Talker
              │
              ▼
       Streaming Speech
```

------

## 6.7.2.7 Difference between Qwen3-VL and Qwen3-Omni

| Dimensions              | Qwen3-VL                              | Qwen3-Omni                           |
| ----------------- | ------------------------------------- | ------------------------------------ |
| **Core positioning**      | Vision-Language                       | Omni-modal                           |
| **Main Inputs**      | Text / Image / Video                  | Text / Image / Audio / Video         |
| **Focused capacity**      | Visual / Spatial / Temporal Reasoning | Omni Perception + Reasoning + Speech |
| **Representation structure**      | Interleaved-MRoPE, DeepStack          | Thinker-Talker MoE                   |
| **Video capability**      | Emphasis on Temporal Underwood           | Video + Audio Joint Understanding               |
| **Audio**         | It's not the core.                          | Core Input Model                         |
| **Speech Output** | It's not the core goal.                          | Real-time Streaming Speech           |
| **Agent Direction**    | Visual / GUI Agent                    | Real-time Multimodal Agent           |

Simplicity:

```text
Qwen3-VL
   =
More accurate.
+
It's longer.
+
Visual reasoning


Qwen3-Omni
   =
Look.
+
Listen.
+
Yes.
+
Say it.
```

> **Qwen3-VL emphasises Spatial-Temporal Vision Information; Qwen3-Omni emphasizes Omni-modal Protection + Reasing + Real-time International Action.**

------

## 6.7.3 From Multimedia Model to Native Multimedia Foundation Model

There is also a very important trend in 2025-2026:

> **Multimodal is moving from a "single model type" to the original capability of Frontier Foundation Model.**

Early:

```text
Vision Model
     +
LLM
 ↓
VLM
```

Further:

```text
Text
Image
Audio
Video
 ↓
Omni Model
```

Further:

```text
Multimodal
    +
Reasoning
    +
Long Context
    +
MoE
    +
Agent
    ↓
Native Multimodal
Foundation Model
```

That means:

> **The future need not necessarily emphasize "this is a multi-modular model", because Multimedia itself may become the foundational capability of Foundation Model as Long Context, Reassoning.**

For example, Qwen 3.8-Flash-Next in 2026 already has:

```text
Multimodal
     +
MoE
     +
Hybrid Attention
     +
Long Context
     +
Agent Capability
```

The official position is as follows:

**Qwen4 Architecture Preview**

It is therefore necessary to distinguish between:

```text
Qwen3-Omni
   ↓
Omni Specific model routes

Qwen3.8-Flash-Next
   ↓
General Frontier Foundation Model Route
```

Qwen3.8-Flash-Next is not:

```text
Qwen3-Omni The next generation.
```

It represents another larger trend:

> **Multimodal is entering General Frontier Model Architecture.**

------

## 6.8 Multimedia Reassoning: from "reading" to "thinking based on perception"

Multi-models with the previous Reasoning are not two completely separate routes.

Early Multimodal:

```text
Multimodal Input
      ↓
Understanding
      ↓
Text Response
```

The model focuses on:

> **Recognize and understand input.**

Further:

```text
Multimodal Input
      ↓
Cross-modal Understanding
      ↓
Reasoning
      ↓
Verification
      ↓
Response
```

Models require:

> **Multistep reasoning based on sensory information.**

------

### 6.8.1 Difference between Perception and Reasoning

A distinction can be made between:

| Capacity                     | Core issues                   | Example:                                 |
| ------------------------ | -------------------------- | ------------------------------------ |
| **Perception**           | What did the model see?           | There's a red car in the picture.                 |
| **Reasoning**            | What do you think you'll get out of the information? | The car is parked in front of the red light, so it's waiting for passage.     |
| **Multimodal Reasoning** | Can you combine multiple sensory information reasoning? | Judge events in relation to pictures, voices, video time relationships |

So:

```text
Perception
   ↓
Building the state of the world

Reasoning
   ↓
Thinking about the state of the world.
```

------

### 6.8.2 Changing Input

Text-only Reasoning:

```text
Text Tokens
    ↓
Reasoning
```

Multimodal Reasoning:

```text
Text
Image
Audio
Video
  ↓
Multimodal Representation
  ↓
Reasoning
```

So the real changes are:

> **Reassoning's input is no longer only Text Token, but is based on Image, Audio, Vidio, and others.**

This is also the reason why models like Qwen3-VL and Qwen3-Omni Thinking deserve attention.

They represent:

```text
Multimodal Understanding
        ↓
Multimodal Reasoning
```

And no longer just:

```text
Multimodal Input
        ↓
Text Description
```

------

## 6.9 From Perception to Action: Why Multimodests are Important to Agent

Multimedia will eventually meet with the Agent's Action Capability.

```text
                         Agent
                           │
                ┌──────────┴──────────┐
                ↓                     ↓
              I can read it. I can call.
           Perception               Action
                │                     │
        Image / Audio          Function Calling
        Video / GUI            Tool / MCP
                │              Computer Use
                │                     │
                └──────────┬──────────┘
                           ↓
                    Reasoning / Plan
                           ↓
                         Action
```

Finalization:

```text
Perception
    ↓
Reasoning
    ↓
Planning
    ↓
Action
    ↓
Environment
    ↓
New Perception
```

That is:

**Perception → Reasoning → Action Loop**

------

### 6.9.1 GUI Agent / Computer Use

For Computer Agent:

```text
Screenshot
    ↓
Vision Model
    ↓
Understood. GUI
    ↓
Reasoning
    ↓
Decision Action
    ↓
Mouse / Keyboard
    ↓
New Screenshot
```

Multimedia Model is no longer just:

> "Description of this Screenshot."

It's about answering:

> "Where should we click now?"

So the visual ability began to serve directly:

```text
Action Decision
```

------

### 6.9.2 VLA:Vision-Language-Action

This route is further illustrated in Robotics/Embodied AI:

**VLA(Vision-Language-Action)**

```text
Vision
Language
Robot State
    ↓
 VLA Model
    ↓
Reasoning / Policy
    ↓
Action Tokens
    ↓
Physical Action
```

The output of the model here is not necessarily:

```text
Text Token
```

It could be:

```text
Action Token
```

For example:

```text
Move Left
Move Forward
Rotate
Grasp
Release
```

So:

```text
Vision
  ↓
Understanding the environment

Language
  ↓
Understand the mission.

Action
  ↓
Operating environment
```

Finalization:

```text
Perception
    ↓
Reasoning
    ↓
Action
    ↓
Physical Environment
    ↓
Perception
```

The PLM-E, RT-2 and others have shown the route of combining Vision, Language, Robot State / Action.

------

## 6.10 Summary of multi-modular technological evolution

If you compress the entire Multimedia technology evolution into a map, you can get:

```text
                         Multimodal Evolution
                                  │
                                  ▼
                                ViT
                         Image → Visual Token
                           "Visual Token Chemicalization"
                                  │
                                  ▼
                                CLIP
                     Image ↔ Text Alignment
                           "Cross-modular Alignment"
                                  │
                                  ▼
                    Flamingo / BLIP-2 / LLaVA
                 Vision Encoder → Connector → LLM
                           "Visual access LLM"
                                  │
                                  ▼
                             ImageBind
                       Multiple Modalities
                           "Multimodular Extension"
                                  │
                                  ▼
                             Chameleon
                    Mixed-modal Early Fusion
                           "Integrated Modelling Exploration"
                                  │
                                  ▼
                    Native Multimodal / Omni
                       ┌─────────┴─────────┐
                       ↓                   ↓
                   Qwen3-VL           Qwen3-Omni
                       │                   │
              Spatial / Temporal     Thinker-Talker
                 Reasoning               MoE
                       │                   │
                       └─────────┬─────────┘
                                 ↓
                      Multimodal Reasoning
                                 │
                                 ▼
                       Multimodal Agent
                                 │
                    ┌────────────┼────────────┐
                    ↓            ↓            ↓
                GUI Agent   Computer Use     VLA
                    │            │            │
                    └────────────┼────────────┘
                                 ↓
                    Perception → Reasoning
                           → Action
```

If only the most memorable sentence at each stage is further retained:

| Technical / Stage                   | One word.                                                |
| ----------------------------- | --------------------------------------------------------- |
| **ViT**                       | You can also turn images into Token.                                      |
| **CLIP**                      | Let pictures and text "right on" in semantic space                            |
| **Flamingo / BLIP-2 / LLaVA** | Getting visual real access to LLM.                                        |
| **ImageBind**                 | Not just Image + Text, but more model sharing syntax                 |
| **Chameleon**                 | Explore a uniform model for Token in different forms                             |
| **Qwen3-VL**                  | Spatial-Temporal Ressoning |
| **Qwen3-Omni**                | Look + Listen + Think + Say, go to real time Omni Interaction              |
| **Multimodal Reasoning**      | It's not just perception, it's thinking based on sensory information.                          |
| **Multimodal Agent**          | Perception environment, reasoning decision-making and action                              |
| **VLA**                       | Further from Digital Action              |

And eventually, the whole technology evolves into:

```text
ViT
"I can see."
 ↓
CLIP
"It's right."
 ↓
Vision + LLM
"I can see and say."
 ↓
Multi-Modality
"It's not just pictures."
 ↓
Native / Omni
"Look. + Listen. + Say it."
 ↓
Multimodal Reasoning
"Based on sensory thinking."
 ↓
Multimodal Agent
"Perception → The reasoning. → Action"
```

> **So the real meaning of multimodules for Agent is not "models look at pictures," but rather gives Agent access to Perception: to read the state of the environment directly, then combine Reasoning with Action, and form the full closed circle of "Sensoring Deeds of Action Rediscovering."**

------------------------------------------------------------------------

# VII. Runable: how efficiently model capabilities land

Instead of using "Inference" as the main line of the entire text, this chapter focuses on:**How can a model that already has knowledge, Reasoning, and context skills be kept in a real system, counted fast, spit fast, carry too much, think long?**

## 7.1 Understanding the process first: Prefil and Decode

### 7.1.1 Prefill: First enter "read it out"

Prefil will handle all Token in Prompt in parallel and generate KV Cache for each layer.

``` text
Long documents, codes, historical conversations
          ↓
Process All Inputs in Parallel Token
          ↓
Generate KV Cache
          ↓
Output First Token
```

The main indicator is TTFT (Time to First Token, First Token Delay). The main bottlenecks include Attention Calculation, GPU Calculus, Intermediate Activation of Visibility and Multi-Equipment Communication.

### 7.1.2 Decode: Again, Token "pushing out"

Decode read history KV Cache at every step, predicts a new Token, and adds new Token 's K and V to the cache.

``` text
History KV Cache + Current Token
            ↓
       Forecast new Token
            ↓
       New KV Writing Cache
```

Key indicators include TPOT (Time per Output Token), ITL (Inter-Token Latency) and Tokens/s. The main bottlenecks are visible bandwidth, KV Cache capacity and self-regression string dependence.

| User Feels                     | Response phase | Optimizing direction                                            |
|------------------------------|----------|-----------------------------------------------------|
| When does the first word appear after the dot?   | Prefill  | FlashAttention, Chunked Prefill, Prefix Cache       |
| When you start answering, the text appears fast. | Decode   | GQA, MLA, KV Quantification, MTP, Decoded                    |
| Many people are using it together. Is it a Carden?         | Movement of services | PagedAttention, Constantouous Batching, Parallel and Cache Management |

## 7.2 Storage: Reduce KV Cache Costs

The solution to the problem of "sustained" is whether the cache of long context and multiple requests can be placed in the public domain.

### 7.2.1 KV Cache Why exists

When you return to create a cache, each Token generation recalculates the history of Token's Key and Value. KV Cache saves history K and V, so that only the new Token's representation is counted and the historical cache is read.

``` text
Prompt: t0 t1 t2 → Calculating & Cache K0..K2, V0..V2 → Generate t3
A new step.: Calculator t3 It's... Q/K/V → Read History K/V → Generate t4 → Append K3/V3
```

Simplified KV Cache size:

$$
2\times N_{layer}\times N_{token}\times N_{kv\_head}\times D_{head}\times B_{dtype}\times B_{batch}
$$

Therefore, it increases with layers, Token numbers, KV headcounts, numerical bytes and batches similar to linear growth.

> More precisely: KV Cache avoids a double projection of history K and V at every step; the current Token still needs to be focused on history K. It cannot be said in general terms that "the whole generation complex has changed from $O(n)2 to $O(n)".

### 7.2.2 Three compressed routes

| Optimizing the route         | Representation of technology        | Core instruments                         | What's the main reduction?                  |
|------------------|-----------------|----------------------------------|-------------------------------|
| **Reduce KV Header**   | MQA, GQA        | Multiple Query Head Sharing KV Head     | **KV Head Number**              |
| **Compress KV means** | MLA             | Compress K/V to a low-dimensional submersible vector and cache    | **KV Cache Dimensions for Every Token** |
| **Lower Storage Precision** | FP8, INT8, INT4 | In lower bit numbers, KV Cache is displayed and stored | **Bytes occupied per value**      |

The three routes can be summarized as a suitable formula:

> **KV Cache Visibility  ⁇ Token Number x KV Head Number x KV dimension x Nuscientity x Layer x Catch**
>
> **MQA/GQA  ⁇  less Head** **MLA  ⁇  dimension** **FP8/INT8/INT4  ⁇  bytes less**

The advantage of this is that the three types of technology are based on the KV Cache formula.**Subtract on different multipliers**.

### 7.2.3 MHA, MQA, GQA

| Attention mechanisms | Query Head count | KV head count | Query shares with KV headers     | Characteristics                     |
|:-----------|:----------|:-------|:------------------------|:-------------------------|
| **MHA**    | $h$       | $h$    | Each Q has a separate K, V. | Strong expression, maximum cache.     |
| **GQA**    | $h$       | $g$    | Share a group of K, V heads with each group of Q heads   | Effect and efficiency compromise           |
| **MQA**    | $h$       | $1$    | All Q heads share a group of K, V heads   | Minimum cache, which means a decrease in diversity |

#### 7.2.3.1 MHA: Independent use of KV for each Query head

``` text
Q₁ → K₁, V₁
Q₂ → K₂, V₂
...
Q₃₂ → K₃₂, V₃₂
```

**Attention Is All You Need: Multi-Focus (MHA)**

> **Thesis id:** arXiv:1706.03762\
> **Title of paper:** Attention Is All You Need\
> **Author:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin,2017\
> **Published:** 12 June 2017 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)

Core views

- **There's a focus first.** give query (Q), keep (K), value (V), zoom in to $$:
  \operatorname{Attention}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
  $$ (QK ⁇ ) gives the score "What is the current token token's concern; softmax turns it into weight; weights (V) weight sum. Divides by () inhibiting softmax saturation due to excessive accumulation of high-dimensional points.

- **MHA Key: Create multi-group projection for the same group of inputs, with parallel attention.** (i) Head is not directly shared raw (Q,K,V), but project first to its own subspace: $$
  \operatorname{head}_i=\operatorname{Attention}(QW_i^Q,KW_i^K,VW_i^V)
  Can't you see?
  \operatorname{MultiHead}(Q,K,V)=\operatorname{Concat}(\operatorname{head}_1,\ldots,\operatorname{head}_h)W^O
  $$

- **The meaning of "multiple" is a variety of perspectives of concern.** Different heads can be divided in different expression subspaces, different location relationships; the weighted average of individual heads may mix multiple relationships, while multiple heads are modelled separately and then integrated.

- **The configuration of the original paper.** Transformer base uses (h=8), head(d ⁇ ){model}=512), each head (d_k=d_v=64). Since each dimension is reduced to the total dimension (1/h), the overall calculation is roughly the same as the individual full dimension attention.

- **The mask is a necessary condition for the code decoder MHA.** In self-regression generation, set the attention score corresponding to the future position to (-), and the weight after softmax to 0, avoiding (t) token looking at the subsequent answer.

<figure>
<img src="E:/arXiv/arXiv-1706.03762/assets/arXiv-1706.03762-figure-2.png" alt="Figure 2:I'm trying to keep my attention and my attention." />
<figcaption aria-hidden="true">Figure 2: Focus and multi-focus</figcaption>
</figure>

*Figure 2 (original paper page 4): Show how a focus (Q, K, V) is exported by matrix multiplication, scaling, optional mask and softmax; show multiple independent linear projectiones running in parallel with attention, followed by Concat and integrated through linear layers.[Articles PDF](https://arxiv.org/pdf/1706.03762#page=4).*

Proceeds

- **It is more expressive than merely "broadening."** Multiple heads allow the model to retain different types of relying signals at the same time, avoiding a concentration distribution that covers the full semantic, syntax and locational relationship; this is the main design motive for MHA compared to one-sided attention.
- **It applies to three focus points.** The same MHA module can be used for encoders self-attention, decoding and encoder-cross-attention, except that the source (Q,K,V) is different from whether the mask is applied.
- **Balancing parallels with costs.** Each token's attention to all locations can be calculated in parallel by a matrix multiplication; the original paper brought multiple total costings closer to one-dimensional attention by lowering the monodimensional dimension.
- **Borders: The attention matrix continues to grow again with length.** MHA has improved the distribution of labour, but standard full attention still needs to be given to (nn) linkages, and the visible and computational pressures of long sequences have not been eliminated by the MHA itself.

Imaged metaphor:

<figure>
<img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/images/image-20260821161044532.png" alt="MHAOrganisation" />
<figcaption aria-hidden="true">MHA indicative</figcaption>
</figure>

#### 7.2.3.2 MQA: All Query shares a KV

``` text
Q₁  ─┐
Q₂  ─┤
...  │→ Share K₁, V₁
Q₃₂ ─┘
```

**Fast Transformer Decoding: Multiple Query Attention (MQA)**

> **Thesis id:** arXiv:1911.02150\
> **Title of paper:** Fast Transformer Decoding: One Write-Head is All You Need\
> **Author:** Noam Shazeer,2019\
> **Published:** 6 November 2019 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/1911.02150)｜[PDF](https://arxiv.org/pdf/1911.02150)

Core views

- **The bottlenecks are not trained, and KV Cache is read repeatedly while decoded by token.** Self-regression reasoning cannot be paralleled in the sequence position; each head of the standard MHA is cached (K, V). When the sequence is extended, reading these large sheets is limited by the apparent bandwidth, and GPU/TPU is difficult to calculate.
- **MQA only shares K/V, does not merge Q.** Standard MHA is (h) the head is generated separately (Q_h, K_h, V_h); MQA retains (h) group query and output projection, but all heads are in group (K, V). Therefore, multiple heads can still be used to observe the context differently than query, and the most expensive keys and values in the cache are no longer copied (h).
- **KV Cache's head dimension was removed.** For cache length (m), the standard MHA key/value shape contains (\\)[b,h,m,k\]), (\[b,h,m,v\]); MQA becomes ( ⁇ )[b,m,k\]), (\[b,m,v\]. Under the same conditions, KV Cache and double reading and writing volumes are reduced to approximately the original (1/h).
- **This is a framework replacement for reasoning.** It does not change the basic calculation of "every query attention to history" nor does it rely on shortening the context or reducing the head count of query; the paper aims to remove bandwidth bottlenecks at a lesser cost of quality.

Proceeds

- **Considerable reduction of the token decode time.** The original paper was reported on WMT14 English-German translation, length 128, TPUv2: Standard MHA decoder incremental reasoning **46 μs/token**,MQA is **3.8 μs/token**;Beam-4 decoding by **203 μs/token** Down to **32 μs/token**.
- **The cost of training remains largely unchanged.** In the same experiment, the training time was from MHA. **13.2 μs/token** To MQA **13.0 μs/token**, consistent with the positioning of the methodology, which optimizes reasoning rather than training.
- **Quality close to baseline.** In the author ' s WMT14 experiment, the dev BLEU of MQA was 26.5 (MHA 26.7); the Beam-4 test BLEU was 28.5 (MHA 284). The paper also reported that MQA generally had a slightly lower overall quality than the baseline, but that it was clearly better than simply reducing the head count or KV dimension.

<figure>
<img src="E:/arXiv/arXiv-1911.02150/assets/arXiv-1911.02150-table-2.png" alt="Table 2:MQA and MHA Training and reasoning cost comparisons" />
<figcaption aria-hidden="true">Table 2: MQA Training and Logic Costs Comparison with MHA</figcaption>
</figure>

* Original paper Table 2 (page 8): Microseconds for each output on TPUv2; "enc. + dec. " lists the costs of encoders and decoders separately. MQA ' s main proceeds are concentrated on the side of the decoder that needs to be generated gradually. The paper does not have a numbered chart, so the original speed table that most directly describes the contribution is retained here.[Articles PDF](https://arxiv.org/pdf/1911.02150#page=8).*

- **Boundary: This is the exchange of speed/quality.** Sharing (K, V) reduces the amount of content that can be expressed independently of each head, and the quality may be reduced slightly; the actual benefits also depend on the catch, the length of the sequence, the cache realization and the hardware bandwidth. The double correlation of the standard full attention to the length of the sequence still exists.

Imaged metaphor:

<figure>
<img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/images/image-20260821161330157.png" alt="MQAOrganisation1" />
<figcaption aria-hidden="true">MQA 1</figcaption>
</figure>

<figure>
<img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/images/image-20260821161706859.png" alt="MQAOrganisation2" />
<figcaption aria-hidden="true">MQA 2</figcaption>
</figure>

#### 7.2.3.3 GQA: Group sharing KV

**GQA: Query from MHA checkpoint training group Transformer**

> **Thesis id:** arXiv:2305.13245\
> **Title of paper:** GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints\
> **Author:** Joshua Ainslie, James Lee-Thorp, Michiel de Jong, Yury Zemlyanskiy, Federico Lebrón, Sumit Sanghai,2023\
> **Published:** 22 May 2023 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2305.13245)｜[PDF](https://arxiv.org/pdf/2305.13245)

Core views

- **GQA is the continuum between MHA and MQA.** There are (H) query heads, (G) KV heads: (G=H) are MHAs of each independent KV; (G=1) are MQAs of the same KV group when all query heads are shared; (<G\H) each group share a group of heads (K,V), or GQAs.
- **The core value is proportionally reduced KV Cache.** MHA needs to save KV for (H) head; GQA only saves (G) group, so KV Cache 's volume and related reading and writing volume is approximately (G/H) for MHA at the time of reasoning. It mitigates the visible bandwidth bottlenecks of the self-regression code, rather than changing the basic calculation of total attention.
- **Another methodological contribution is "uptraining".** No start-up training required: first, the K/V projection matrix of the same group of former MHA checkpoint is digitized and is shared with K/V of GQA/MQA; then continue training a small section of the original pre-training formulation to adapt the model to the new structure. The paper reports on the amount calculated using the original pre-training. **5%**.
- **Why don't you just pick MQA?** MQA presses all KVs into a group, which is very fast, but will significantly reduce the model capacity. GQA retains multiple groups of KVs, exchanges a small amount of extra bandwidth for most mass, and therefore selects the deployment target (G).

<figure>
<img src="E:/arXiv/arXiv-2305.13245/assets/arXiv-2305.13245-figure-2.png" alt="Figure 2:MHA, GQA and MQA It's... KV Share Method" />
<figcaption aria-hidden="true">Figure 2: KV sharing between MHA, GQA and MQA</figcaption>
</figure>

*Figure 2 (original paper p. 2): each query head on the left MHA has a separate K/V; all query heads on the right MQA share a K/V; and the middle GQA groupes by query head, shares a group K/V.[Articles PDF](https://arxiv.org/pdf/2305.13245#page=2).*

Proceeds

- **Quality close to MHA, speed close to MQA.** In the author 's T5-XXL experiment, the MHA-XXL reasoning time is **1.51 s/s sample**;MQA-XXL is **0.24 s**;GQA-8-XXL as **0.28 s**. The average cross-task results of the paper show that GQA-8 performance is close to MHA-XXL and at a speed close to MQA.
- **Available for reuse with high-quality checkpoint.** Only 5% of the original pre-training calculator is required to continue training after the average has been digitized, avoiding re-training a MQA/GQA model from the outset for reasoning efficiency. The paper also found that average values are better than a head or random initial KV sharing.
- **Provides a softer deployment button for large models.** Increase (G) increases the KV 's capacity at the expense of part of the speed; the paper is (G=8) as its T5-XXL favourable compromise.
- **Boundary: Limited scope and assessment of experiments.** The paper mainly uses GQA on encoder-decoder T5 for decoder self-attention and cross-attention, and is not used in parallel calculations; the author also makes it clear that automatic indicators of long series quality are incomplete when compared to XXL GQA, which is trained from scratch.

Imaged metaphor:

<figure>
<img src="../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/images/image-20260821161947553.png" alt="GQAOrganisation" />
<figcaption aria-hidden="true">GQA indicative</figcaption>
</figure>

Assuming 32 Query heads:

| Modalities    | KV Header | Relative share of KV Cache body |
|---------|-------|-----------------------|
| **MHA** | 32    | 100%                  |
| **GQA** | 8     | 25%                   |
| **MQA** | 1     | 3.125%                |

This ratio only describes the KV Cache body, and does not mean that the total presence of the model is reduced by the same percentage.

### 7.2.4 MLA: Cache low submersible expression

DeepSeek-V2 introduces MLA (Multi-head Late Attention). It is not the same route as GQA/MQA for "Reducing KV Head Numbers", but it compresses information in Key/Value that needs to be cached into lower submersible expression.

> **GQA/MQA is mainly "reduced groups KV" and MLA is closer to "compressing KV information to low submersible expression". The MLA is not a low bit quantification of KV Cache.**

MLA (Multi-head Late Attention) does not continue to reduce KV heads, but instead compress K-V by low-square projection to low-dimensional subspace:

$$c_t^{KV}=W^{DKV}h_t$$

Main Cache Low-Diving Variables during Delineation{KV}$k_t ⁇ R$:

$$\text{KV Cache}_{MLA}=d_c+d_h^R$$

``` text
History Token → Lower Spectrum Projection → Subtract cKV → Cache compression means
```

MLA's main gain is to reduce KV Cache, reduce Decode's visible bandwidth pressure and retain the ability to express multiple Query heads. It is not GQA, nor KV Cache quantify.

**DeepSeek-V2: KV Cache compression around MLA**

> **Thesis id:** arXiv:2405.04434\
> **Title of paper:** DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model\
> **Author:** DeepSeek-AI, Aixin Liu, Bei Feng, Bin Wang and others, 2024\
> **Published:** 7 May 2024 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2405.04434)｜[PDF](https://arxiv.org/pdf/2405.04434)

Core views

- **MLA (Multi-head Late Attention) addresses KV Cache, not attention itself.** K/V of history token is read at every step of the regression generation; standard MHA is the complete K/V cache of each layer, each head, and visible occupancy and bandwidth reading in the context becomes a reasoning bottleneck.
- **Core action: Compress K/V to a low-dimensional center.** For every history token, MLA does not slow down all heads (K, V), but project first to share KV space (c_t ⁇ ){KV}) the reasoning only saves the last; the attention needs to be calculated before the key/value components required for each head are obtained through a projection.
- **Why do you call it "latent attention"?** Cache object changes from a "Face Head Multiple K/V Scales" to a low-integral variable that carries its main information. If (d_c) is the total dimension of the laentent dimension, which is much smaller than all head K/V dimensions, the size of the cache is reduced by a degree of dimension.
- **Rope can't be directly and lowly absorbed.** The rotation of the position will make the projection matrix relevant to the location, preventing the consolidation of the projectile before the reasoning, as is the normal low-strength breakdown. MLA thus decompositions the RPE part: the content-related K/V is compressed with the content, and the smaller RPE key/query branch is calculated and cached separately, thus preserving position modelling.
- **MLA is not the same as MoE.** MLA reduces the KV bandwidth and display of reasoning; DeepSeekMoE in the first half of the chart is the FPN thinning used to reduce the active calculation of each token. Together, they constitute the efficiency design of DeepSeek-V2, but this document focuses on MLA.

<figure>
<img src="E:/arXiv/arXiv-2405.04434/assets/arXiv-2405.04434-figure-2.png" alt="Figure 2:DeepSeek-V2 Medium MLA With Cache Object" />
<figcaption aria-hidden="true">Figure 2: MLA and Cache Object in DeepSeek-V2</figcaption>
</figure>

*Figure 2 (original paper 5 p.): The second part is MLA. The shaded mark is the contents that were cached during the reasoning: the compressed (c_t ⁇ ){KV}) RoPE key; they replace the complete K/V cache of each MHA standard. The first half of DeepSeekMoE indicates another efficiency route for the model. Source:[Articles PDF](https://arxiv.org/pdf/2405.04434#page=5).*

Proceeds

- **Large compression long context KV Cache.** Paper relative to DeepSeek 67B Report KV Cache Decrease **93.3%**. This directly releases the visibility and reduces the data transfer required to read history at each step.
- **Raises the generation of swallowing.** In the same comparison, maximum generation throughput up to **5.76 times**; this corresponds to KV Cache 's reduction because the decoder phase is often limited by memory bandwidth rather than pure arithmetic.
- **Avoids a single path compromise for MQA/GQA.** MQA/GQA may reduce head KV expression capacity by sharing KV head compression caches; MLA is converted to combined compression KV in continuous space, and the paper reports that it maintains a strong performance while achieving CV compression.
- **Boundaries: Proceeds depend on low dimensions and realization.** Latet loses information at a small scale and reduces compression gains at a large scale; at the same time, MLA does not eliminate all calculations of the increase in standard attention with the length of the sequence, and the ROPE decoupling branch still needs to be saved. 93.3% of the paper is compared to 5.76% of the specific model, hardware and the resulting comparison.

### 7.2.5 KV Cache Quantification and Offload

- KV Cache Quantification: FP16/BF16  ⁇  FP8/INT8/INT4, lower bytes per number.
- KV Cache Offload: Enhances the capacity by storing part of the cache in the CPU memory or other storage level, but increases the PCIe/NVLink transmission delay.

### 7.2.6 PagedAttention: vLM How to "flex" KV Cache

PagedAttention does not address "what models should focus on Token" but **Serving Runtime how to manage the dynamic growth KV Cache display**. It draws on the operating system Virtual Memoory/ Paging, dividing each requested KV Cache into a fixed-size logic Block, which is then mapped through Block Table to a non-continuous physical display block.

> **Thesis id:** arXiv:2309.06180\
> **Title of paper:** Efficient Memory Management for Large Language Model Serving with PagedAttention\
> **Author:** Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, etc., 2023\
> **Original language:** [arXiv](https://arxiv.org/abs/2309.06180)｜[vLLM](https://github.com/vllm-project/vllm)

``` text
Traditional KV Cache
Request A → Need a large, continuous storage area
Request B → Need a large, continuous storage area
                ↓
          Fragments / Set aside waste

PagedAttention
Logical Block 1 ─→ Physical Block 7
Logical Block 2 ─→ Physical Block 21
Logical Block 3 ─→ Physical Block 3
                ↓
          Physical presence doesn't need continuity.
```

The paper noted that the traditional Serving system was prone to visible debris and duplicates on KV Cache, thus limiting the number of requests that could be made at the same time. vLM achieves near-zero waste KV Cache management on PagedAttention and supports the sharing of caches between requests and requests; the paper experiments report is available at the same delayed level compared to systems like FasterTransformer and Orca at that time. **2–4×** Swallow up.

> **One sentence: PagedAttention solves how KV is stored -- page-by-page management, with more flexibility.**

### 7.2.7 Prefix Caching and RadixAttention: Prefix Count No More

Long System Prompt, Few-shot Example, Shared RAG Document or Agent Fixed Commands often appear the same prefix between different requests. If each request is recreated, the same Prefix repeats the same KV Cache.

**Prefix Caching** The basic idea is that the same Prompt Prefix, whose KV Cache can be used directly to reduce duplication.

SGLang on this basis **RadixAttention**: Using Radix Tree token Sequence and KV Cache, multiple requests can automatically be discovered, shared with the maximum public Prefix, and managed to re-use KV in conjunction with the Cache Phase-out Strategy.

> **Thesis id:** arXiv:2312.07104\
> **Title of paper:** SGLang: Efficient Execution of Structured Language Model Programs\
> **Author:** Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyu Sun, etc., 2023/2024\
> **Original language:** [arXiv](https://arxiv.org/abs/2312.07104)｜[SGLang](https://github.com/sgl-project/sglang)

``` text
Prompt A:  A B C D E
Prompt B:  A B C D F
Prompt C:  A B C G H

Radix Tree
              A B C
             /     \
            D       G H
           / \
          E   F

A B C, A B C D Corresponding KV May be reused by multiple requests
```

The SGLang paper uses RadixAttention as one of the core optimizations of Runtime for the KV Cache Reuse that crosses multiple scenarios such as General Call, Few-shot, RAG, multi-cycle dialogues.

| Technology               | Representative framework                 | Core issues                           | One word.                    |
|--------------------|--------------------------|------------------------------------|---------------------------|
| **PagedAttention** | vLLM                     | KV Cache **How?**              | **Flexibility**                |
| **Prefix Caching** | vLM/ Multiple Serving Systems | Same Prefix Repeat       | **It's over.**          |
| **RadixAttention** | SGLang                   | How to automatically organize and reuse multiple requests Prefix KV | **Reuse KV with Radix Tree** |

> **Note: PagedAttention / RadixAttention, although the name is Attention, is mainly Serving / KV Cache Runtime and should not be confused with MHA, GQA, MLA, SparseAttention.**

------------------------------------------------------------------------

## 7.3 Count fast: Reduce Prefill and Attention costs

"Quick" main focus on Prefill and Long Sequence Attention. Full attention matrix is $n when sequence length is $n\times n$, calculates the complexity approximates $O(n ⁇ 2).

It would be better to separate the different levels of optimization:

| Optimizing direction                         | Main issues                     | Representation of technology                        | Technical level           | One word.                  |
|----------------------------------|------------------------------|---------------------------------|--------------------|-------------------------|
| **KV Size Optimization**         | KV Cache is too big.            | MQA / GQA / MLA                 | Model Architecture | **Save**                |
| **Sparse Attention**             | FullAttention $O (N ⁇ 2) | SWA / DSA / MoBA / QSA / CSA    | Model Architecture | **Less Count / Less Watch**         |
| **FlashAttention**               | HBM  ⁇  SRAM data removal too much      | FA / FA2 / FA3                  | Kernel             | **Don't move.**                |
| **Linear / Recurrent Attention** | Long history and the costs of long growth are high.       | GDN / KDA                       | Model Architecture | **Change the way you write it.**          |
| **Hybrid Attention**             | The balance between efficiency and accurate global visits     | CSA+HCA / GDN+QSA / KDA+MLA     | Model Architecture | **Efficient Note + Accurate Search**     |
| **KV Serving / Reuse**           | Visible debris and repetition Prefill       | PagedAttention / RadixAttention | Serving Runtime    | **Flexible storage + repetition is no longer counted** |

> **FlashAttention and Sparse Attention are two different routes: SparseAttention changes "Look Who" to reduce the actual Attention Pair; FlashAttention does not change the Attention mathematical results, but reduces data removal through IO-aware Kernel.**

### 7.3.1 Less moves (FlashAttention)

#### Flash Attention: less data, no change

FlashAttention notes that Attention is not just too many FLOPs, but that key bottlenecks are also the result of the multiple movement of intermediates between GPU HBM and SRAM on the film. It reduces high-cost visible reading and writing, including by tilling and overcaling, while maintaining the mathematical results of the exact entry.

> **FlashAttention optimizes the calculation of Attention, rather than changing the mathematical definition of the model "Look Who": less data is as important as simply counting FLOPS.**

FlashAttention reduces the data handling between HBM and the memory on the film by partitioning and IO-aware algorithms, without saving the complete attention matrix in a visible way.

- Lower intermediate visible occupancy
- Upgrade Training and Prefill Speed
- Maintains the exact result of the standard Attention
- The theoretical complexity will not be changed from $O(n2) to $O(n)

Source:[FlashAttention](https://arxiv.org/abs/2205.14135), [FlashAttention-2](https://arxiv.org/abs/2307.08691), [FlashAttention-3](https://arxiv.org/abs/2407.08608)

**FlashAttention: Precise attention to GPU IO**

> **Thesis id:** arXiv:2205.14135\
> **Title of paper:** FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness\
> **Author:** Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, Christopher Ré,2022\
> **Published:** 27 May 2022 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2205.14135)｜[PDF](https://arxiv.org/pdf/2205.14135)

Core views

- **The problem is not just FLOPS, but GPU memory IO.** The standard attention will write and read back HBM intermediate matrices (S=QK ⁇ ) and (P=(S)}. The difference in bandwidth between HBM and SRAM on a long series makes reading and writing a major bottleneck in actual running time and visibility.
- **FlashAttention calculates exactly the same exact attention.** It is not low, thin or near attention; the change is in the order of calculation and the location of storage, with the goal of non-materialization of the complete attention matrix.
- **Tiling: Move Q/K/V sections into SRAM.** The outer layer runs through K/ V block, the inner layer passes through Q block; each small block completes the array multiplication, mask, softmax and V on the fast plate, and only the necessary output is written back to HBM.
- **Online softmax lets the breakout still equal the global softmax.** Maximum value and aggregate amount of aggregation for each query line; the statistics and outputs are updated steadily with the addition of K block, so there is no need to hold a full line (N) attention score at a time.
- **Replace IO with a small number of heavy calculations.** Upwards do not save (NN) intermediate arrays; recalculate sections in SRAM based on saved softmax integration statistics. More FLOPS is usually moved faster than HBM.

<figure>
<img src="E:/arXiv/arXiv-2205.14135/assets/arXiv-2205.14135-figure-1.png" alt="Figure 1:FlashAttention It's... IO-aware Part Count" />
<figcaption aria-hidden="true">Figure 1: IO-aware segment calculation for FlashAttention</figcaption>
</figure>

*Figure 1 (original paper p. 2): The left is the GPU memory level; the middle displays the calculation of the segments in the K/V outer cycle, Q inner cycle and SRAM, avoiding the inclusion of (NN) attention matrices in HBM; the right is the time comparison of GPT-2 attention algorithms. Source:[Articles PDF](https://arxiv.org/pdf/2205.14135#page=2).*

Proceeds

- **Display storage is converted from a secondary intermediate to linear additional storage.** After unmaterialization (S) and (P), the additional memory of the attention is no longer dominated by (O(N ⁇ 2) intermediate matrix, leaving space for longer sequences or larger bats.
- **Real training speed up.** Paper report: BERT-large (long 512) end-to-end training faster than MLPerf 1.1 record **15%**;GPT-2 (long 1K) fast **3×**;Long Range Arena (long 1K-4K) fast **2.4×**. Figure 1's microbes also reported the highest **7.6×** Speed up.
- **It does not sacrifice accuracy and indirectly improves the quality of the context.** Saved visibility can be used for longer contexts; paper reports GPT-2 confusion improved 0.7, long document classification increased 6.4 points and achieved a higher than random Transformer result for the first time in Path-X (16K) and Path-256 (64K).
- **Boundary: There is no secondary calculus to eliminate total attention.** FlashAttention mainly lowers HBM IO and intermediate storage, with full attention pairing calculated twice; the actual acceleration depends on the length of the sequence, the length of the head dimension, GPU, kernel realization and IO constraints.

#### FlashAttention-2 / 3: Continue pushing ExactAttention to hardware limit

FlashAttention-2 and FlashAttention-3 do not change the mathematical definition of Attention, but continue to optimise GPU in parallel with current water in the IO-aware thinking of FlashAttention.

| Version                 | Core advance                                                           | Papers                                                 |
|----------------------|--------------------------------------------------------------------|------------------------------------------------------|
| **FlashAttention-2** | Better Work Parting, Lowering Non-matrix times FLOPS, Improving Block/Warp Parallel | [FlashAttention-2](https://arxiv.org/abs/2307.08691) |
| **FlashAttention-3** | For Hope, introduce a walk-in water, Warp Specification and low precision FP8        | [FlashAttention-3](https://arxiv.org/abs/2407.08608) |

One sentence:

``` text
FA1:Less data.
FA2:Better division of labour
FA3:Overstep + Hopper / FP8
```

> **The course focuses on the fundamental idea of FlashAttention: ExactAttention remains the same, by reducing the speed of HBM  ⁇ SRAM IO.**

### 7.3.2 Short Count (Sparse Attention)

#### Sparse Transformer: Generates a long sequence by factoration of thin attention

> **Thesis id:** arXiv:1904.10509\
> **Title of paper:** Generating Long Sequences with Sparse Transformers\
> **Author:** Rewon Child, Scott Gray, Alec Radford, Ilya Sutskever,2019\
> **Published:** 23 April 2019 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/1904.10509)｜[PDF](https://arxiv.org/pdf/1904.10509)

Core views

Sparse Transformer's key contribution is to tear the concentration of cause and effect into a few.**A thin but combo of attention.**: Each step connects only a small number of locations, and after multiple steps, any historical position can still influence the subsequent position within the constant number.

- **Decline from secondary complexity to (O(n)).** Full focus is to calculate the (n ⁇ 2) query-key; yes; the paper focuses on each location only on the (n) location and restores global information dissemination through two complementary links.
- **Strided (stepping) mode.** One head focuses on a continuous window in the vicinity, and the other press a fixed stide focus space; suitable for data with a rule-two-dimensional/cycle structure such as images, music, etc.
- **Fixed (fixed) mode.** The position is partly focused within the block, then the follow-up section accesss a small number of " abstract positions " in the front block. It does not depend on location periodicity and is more robust on text.
- **Maintain global accessibility.** Although the single layer is no longer fully connected, the design requires short paths from any early token to any subsequent token, and therefore does not degrade to a model that only looks at local windows.
- **Auxiliary training engineering.** The papers also support training on hundreds of layers, tens of thousands of tokens, through debris/initiation, attention weight reverse recosting and thinner kelnels, which are better suited to the deeper network.

<figure>
<img src="E:/arXiv/arXiv-1904.10509/assets/arXiv-1904.10509-figure-3.png" alt="Figure 3:Sparse Transformer Two types of factor to focus attention." />
<figcaption aria-hidden="true">Figure 3: Two types of factor focus for Sparke Transformer</figcaption>
</figure>

*Figure 3 (original paper 3 p.): Full-causal attention on the left; intermediate mode of strided connects local windows with leaps; right mode fixed connects future blocks with a block and fixed summary position. The bottom matrix shows the corresponding thin mode of connection.[Articles PDF](https://arxiv.org/pdf/1904.10509#page=3).*

Proceeds

- **Move Transformer to a longer sequence.** The paper presented tens of thousands of time-steps and hundreds of layers of Sparse Transformer and demonstrated that the methodology could in principle be used in a million-scale sequence; it was an important early route for the subsequent long context to divert attention.
- **Speed and quality can be obtained simultaneously.** On Enwik8(12,288) context, the bits/byte of Fixed Sparse Transformer is **0.99**Better than Dense Attention **1.00**, every time from **1.31** Down to **0.55**; however, Strided is 1.13 on the text, indicating that the mode selection is critical.
- **Multi-modular original sequence modelling.** The same architecture is used for text, images and original audio; the paper reports achieve the best results at that time on density modelling for Enwik8, CIFAR-10 and ImageNet-64.
- **Boundary: Connection mode is a summary bias.** Fixed slur maps cannot determine all connections according to the dynamics of the content, as is the case with full attention; Strided is more natural for data with spatial/cyclical structures, and non-cyclical data, such as text, are more suitable for the Fixed mode.

#### SWA: Look at only nearby windows

Sliding Windows Act only allows each Token to focus on the nearby fixed window, lowering the cost of the local Attention from the global level twice. Longformer is a classic representative; modern LLMs like Mistral follow the slider idea.

**Representative papers:** [Longformer: The Long-Document Transformer](https://arxiv.org/abs/2004.05150)

``` text
Full Attention:All Token Look at each other.
SWA:           Look around. Token
```

> **The effect of SWA is to establish "Local Attention can significantly reduce long-sequence costs", but modern frontier models are moving further towards dynamic Sparse Attention.**

#### DSA: Token Class Dynamic Sludge (DeepSeek)

``` text
Current Query
   ↓
Light Indexer Scan History Compression
   ↓
Selection Top-K Relevant Locations
   ↓
Only Top-K Implementation Sparse MLA
```

DSA reduces official Attention calculations and major Cache readings, but the Indexer scans, Top-K selections and historical compressions represent costs.

Source:[DeepSeek-V3.2-Exp](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp)

**DeepSeek Sparse Attention: First filter, then actuarial context**

> **Models:** DeepSeek-V3.2 **Modeler:** DeepSeek-AI\
> **Thesis id:** arXiv:2512.02556\
> **Title of paper:** DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models\
> **Author:** DeepSeek-AI, Aixin Liu, Axue Mei, etc., 2025\
> **Published:** 2 December 2025 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2512.02556)｜[PDF](https://arxiv.org/pdf/2512.02556)

Core views

The DSA (DeepSeek Sparse Attention) is formally adopted in DeepSeek-V3.2. Its core is not to allow each query to do its full attention with all history, but to:**A few of the most relevant KVs from the long history are selected with a light indexer, which allows for precise attention.**

- **Lightning Indexer: fast scores for history token.** Calculate index fractions for query token (h_t) and history (h_s){t,s}It uses a small amount of head, which can be achieved by FP8 in order to judge "who should look" at a cost far below the primary attention.
- **Top-k Select: Press token instead of a fixed block.** Each query independently selects the highest KV entry, so you can hit the key information directly from a distance; not just the nearest position, as the slide window does.
- **In MLA, land in MQA mode.** The selected MLA field KV is shared between multiple query heads of a query token that meets the requirement of efficient Kernel for sharing KV; the main focus is only on the selected entries.
- **Impersonate a dense focus, then switch it away.** Trains to freeze the main model, allowing indexer to keep a close focus distribution with KL dispersion; then toop-k and combine training. The thin phase of the paper selects each query **2048** KV token.

<figure>
<img src="E:/arXiv/arXiv-2512.02556/assets/arXiv-2512.02556-figure-2.png" alt="Figure 2:DSA Yes. MLA Structure in" />
<figcaption aria-hidden="true">Figure 2: DSA Structure in MLA</figcaption>
</figure>

*Figure 2 (Page 4 of the original paper): The green path is DSA. Lightning Indexer scores candidate history token, Top-k Selector selects a small number of KV entries and sends them to Multi-Query Attention core modules. Source:[Articles PDF](https://arxiv.org/pdf/2512.02556#page=4).*

Proceeds

- **The focus of attention has changed from (O(L ⁇ 2) to (O(Lk)).** (L) For serial length, (k L) is the selected number of tokens for each query. Indexer still has (O(L ⁇ 2) level, but the author points out that its calculations are much lower than the original MLA ' s primary attention and therefore the end-to-end context costs have decreased significantly.
- **The reduction in the cost of reasoning under the length of 128K is significant.** The paper in the chart of the H800 cluster estimated at $2/GPU hours, prefilling costs for 128K positions were approximately **$0.70/million token** Down to **0.23**Decode the contract. **2.2** Down to **0.27**About. **3×** and **8×** . The figure is influenced by hardware, realization and cost assumptions.
- **Maintaining context capability.** The authors report that the DSA version does not observe substantial degradation in short, long context tasks compared to DeepSeek-V3.1-Terminus; it is 4 points higher in AA-LCR3 reasoning. This conclusion is derived from the assessments and settings listed in the paper, and is not equivalent to the absence of any of the tasks.
- **Budgets for training and deployment are set aside for longer contexts.** When computing is no longer the same for all history tokens, there is greater scope for long sequence reasoning, service costs and the calculus available for post-training.

#### MoBA: Block Class Dynamics (kimi)

``` text
Full context:B₁ B₂ B₃ B₄ B₅ B₆
                  ↓
              Selection B₂ B₄ B₆
                  ↓
             Block Level Attention
```

Block selection is easier to match the GPU matrix calculation, but selects the particle size to be thicker than the Token level.

**MoBA: Bring MoE's dynamic path to the context**

> **Models:** Kimi (long context service) **Modeler:** Moonshot AI\
> **Thesis id:** arXiv:2502.13189\
> **Title of paper:** MoBA: Mixture of Block Attention for Long-Context LLMs\
> **Author:** Enzhe Lu, Zhejun Jiang, Jingyuan Liu, etc., 2025\
> **Published:** 18 February 2025 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2502.13189)｜[PDF](https://arxiv.org/pdf/2502.13189)

Core views

MoBA (Mixture of Block Attention) shifted MoE's path from FPN to its attention:**Each query does not look at the full context, but selects the most relevant KV blocks by the door-controlled network dynamically.** The paper emphasized "less predefined structures" - model learning where to look, rather than forcing the use of fixed windows or attitudinal sink.

- **Cut the block and then click the block to choose the path.** Splits the context with length (N) to (n) KV block;gate to calculate by query query relative to each block's key average pool, rechecking top-k block.
- **Keeps precise attention in the block.** The routed block still uses standard softmax attitudinal; thinness occurs in "choice which blocks" rather than approaching attention as linear.
- **(b) Ensuring causality and local information.** The choice of the future is prohibited by the option of block; query is currently mandatory in the block and is imposed in the block to avoid leaking information.
- **It can be smoothed with full attention.** MoBA, which corresponds to the size of the full-focus parameter, can rotate the paper by layer in the training; the last 3 floors of the experiment are used to keep the full attention, and the remaining 29 floors are changed to MoBA. In the evaluation, the MoBA is used only for prefill, and full attention is taken back to protect performance at the generation stage.

<figure>
<img src="E:/arXiv/arXiv-2502.13189/assets/arXiv-2502.13189-figure-1.png" alt="Figure 1:MoBA ♪ And the way and the way" />
<figcaption aria-hidden="true">Figure 1: MoBA route and realization</figcaption>
</figure>

*Figure 1 (page 3 of the original paper): In the left figure, different Query is assigned to different KV block; the right chart shows the path to access FlashAttention by router; and the right chart shows the path to access partitions, average pooling, Top-k Gate and index.[Articles PDF](https://arxiv.org/pdf/2502.13189#page=3).*

Proceeds

- **Very long sequences are faster.** In the paper's focus-level experiment, 1M token prefills the highest level of attention. **6.5×** Accelerator; fixed 95.31%; maximum reduction in time for calculating attention when the thinness rate is extended to 10M token **16×**. These are measurements of specific models, hardware and conditions of achievement.
- **Performance is close to full attention.** Llama-8B-1M-MoBA scores closely with most of the focus version of the benchmark under training conditions; RULER@128K is **0.7818 vs. 0.7849**.
- **Supports a million-degree context.** Experimental configuration block size = 4096, Top-k = 12, attention is thinner in 1M context **95.31%**, and the Needle-in-a-Haystack test is extended to 1M token.
- **The value of deployment is clear.** MoBA has been used in Kimi's context request; without rewrite Transformer's focus paradigm, replace "full scan history" with "regulating content by a few historical clips".

### 7.3.3 Alternative Note: Linear / Recurent Attention

The idea for Sparse Attention is still that "History Token continues to be saved and only a part of it is chosen"; Linear / Recurrent Attention further changes the way historical information is saved:**Instead of allowing all history KVs to grow with the length of the sequence, compress history into fixed size or near fixed size State.**

One of the important representatives is... **Gated DeltaNet(GDN)**:

> **Thesis id:** arXiv:2412.06464\
> **Title of paper:** Gated Delta Networks: Improving Mamba2 with Delta Rule\
> **Author:** Songlin Yang, Jan Kautz, Ali Hatamizadeh,2024/2025\
> **Published:** ICLR 2025\
> **Original language:** [arXiv](https://arxiv.org/abs/2412.06464)｜[NVIDIA Research](https://research.nvidia.com/labs/adlr/GatedDeltaNet/)

GDN will **gating** and **delta rule** Combining: Gate controls the retention/forgotten level of the old state, Delta Rule controls how new information is written in a meaningful way. Unlike FullAttention, which saves the full history KV, it compresses the past information continuously by looping State, and therefore the memory of long sequences is no longer linearly extended in a complete KV Cache.

``` text
Full Attention
History Token → Save All KV → Every step to revisit history

Sparse Attention
History Token → Save still → Select only some of the visits

GDN / KDA
History Token → Writing on an ongoing basis State → Load long-term information with status
```

> **In one sentence: Sparse Attention is "Record and look less"; GDDN/KDA is closer to "Record and Compress."**

Kimi subsequently proposed KDA (Kimi Delta Act) to further refine the GDN Delta Rule forget control into a more fine particle scale channel and to form Hybrid Attention with MLA; detailed dissertation is kept in the next section of KDA+MLA.

### 7.3.4 Efficient recording + precise search (Hybrid Attention)

#### CSA+HCA(DeepSeek)

**DeepSeek-V4 Mixed Attention: CSA Retrieving, HCA Extreme Compression**

> **Models:** DeepSeek-V4-Pro / DeepSeek-V4-Flash **Modeler:** DeepSeek-AI\
> **Thesis id:** arXiv:2606.19348\
> **Title of paper:** DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence\
> **Author:** DeepSeek-AI, Anyi Xu, Bangcai Lin, etc., 2026\
> **Published:** 26 April 2026 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2606.19348)｜[PDF](https://arxiv.org/pdf/2606.19348)

Core views

DeepSeek-V4's mixed attention isn't running both at the same level, but at the same time.**Intersperse CSA with HCA (Healthy Compressed Action)**The former retains a remote search capability related to content, while the latter provides a low-cost, long-range summary with more radical compression.

- **CSA = compressed + thin search.** Press every (m) token KV into one entry, then use Lightning Indexer and top-k elector to select the most relevant KV from the compressed entry, and finally make Shared-KV MQA.
- **Slides back local details.** CSA will collide the selected remote compression KV with a group of original slide windows KV so that the model can retrieve information from a distance and does not depend on the size of the particle close to the token because of the compression loss.
- **HCA = heavier compression layer.** HCA also goes ahead token-level company, but combines each (m'>>m) token into a KV entry; it**No more DSA top-k thin selection**, instead you use a very small amount of KV compression to make MQA and to close a slide window KV to maintain local details. The m'=128 in V4-Pro is much larger than the m=4 of CSA.
- **It's a layer of complementarity, not a choice.** V4 Intersects between CSA and HCA: CSA handles "What remote content should be looked at" and HCA provides "low-cost overview of long-term history". CSA (m=4) in V4-Pro configuration, top-k=1024, HCA (m ' =128) and uses 128-tokeen slider branch.

<figure>
<img src="E:/arXiv/arXiv-2606.19348/assets/arXiv-2606.19348-figure-3.png" alt="Figure 3:CSA compression, selection and local windows" />
<figcaption aria-hidden="true">Figure 3: CSA compression, selection and local windows</figcaption>
</figure>

*Figure 3 (original paper, p. 9): CSA first compresses KV token; Lightning Indexer scores the compression entry, Top-k Seller selects remote KV; while keeping the slide window KV and putting it together and sending it to Shared Key-Value MQA. Source:[Articles PDF](https://arxiv.org/pdf/2606.19348#page=9).*

<figure>
<img src="E:/arXiv/arXiv-2606.19348/assets/arXiv-2606.19348-figure-4.png" alt="Figure 4:HCA Extreme weight KV Compression" />
<figcaption aria-hidden="true">Figure 4: Extreme KV compression of HCA</figcaption>
</figure>

*Figure 4 (Page 11 of the original paper): HCA presses a long section of KV token into a small number of Heavily Compressed KV Entries without going through indexer/top-k; these rough global particle size memories are collided with Sliding Windows KV Entries and then enter Shared Key-Value MQA.[Articles PDF](https://arxiv.org/pdf/2606.19348#page=11).*

Proceeds

- **Millions of context token decode significantly lighter.** Under 1M subject, paper report DeepSeek-V4-Pro compared DeepSeek-V3.2 to just **27%** The list of token references to FLOPs, KV Cache **10%**;appointment **3.7×** Lower Calculating **9.5×** Smaller KV Cache.
- **Let millions of token become conventional.** The CSA "compression before top-k" avoids focusing on the entire history, while HCA reduces the cost of keeping information on a long-term basis; together, they push the extra-long context from an occasional large task to a sustainable service scenario.
- **The size and efficiency of the model can be combined.** DeepSeek-V4-Pro is 1.6T total parameter, 49B activated, V4-Flash is 284B total parameter, 13B activated; both support 1M const and complete post-training after 32T+token pre-training.
- **Boundary: Compression is the choice of information and not the non-destructive storage.** CSA mitigates the loss of information by thinning search and local slide windows, and HCA is used for more crude long-term memory; the final expression is the degree of detail required to rely on compression rates, top-k, inter-layer matching and tasks.

#### GDN+QSA(Qwen)

**Qwen3.8-Flash-Next: GDN Memory + QSA accurately retrieved mixed attention**

> **Models:** Qwen3.8-Flash-Next **Modeler:** Qwen Team / Alibaba Group\
> **Technical report:** On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability\
> **Author:** Qwen Team,2026\
> **Published:** August 26, 2026 (published on the official blog)\
> **Original language:** [Official Blog](https://qwen.ai/blog?id=qwen3.8-flash-next)｜[Official GitHub](https://github.com/QwenLM/Qwen3.8-Flash-Next)｜[Technical report PDF](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf)

Core views

The focus design of Qwen3.8-Flash-Next can be summarized as follows:**GNN is responsible for the low-cost and continuous compression of history, and QSA is responsible for accurate retrieval from the super-long context when required.** This is a hybrid structure with a ratio of 3 to 1:3: 3 floors per four floors is Gated DeltaNet (GDN) and 1 floor is the global Qwen Sparse Attention (QSA).

- **GDN: Fixed-size memory.** Gated DeltaNet writes history KV connections into a fixed-sized cycle state without the need to expand KV Cache with the length of the context; channel-level decay door to control the retention of old memories, to write to the door to control new information updates.
- **QSA: Compress the index and then click on the microcosm.** Lightweight indexer first aggregates the sequences to micro-block through AvgPool, grades and selects top-k at the block level; these indices then expand into micro-slush mask, allowing Sparse Core Attention to look only at important areas.
- **The QSA focus is even thinner.** Compared to the token-level DSA, QSA compresses the index sequence, thereby reducing the main attention and the cost of " important token" per se; and compresses independently at each level to avoid relying on cross-sectional similarities.
- **Models don't just divert attention.** Gated Resicual (GR) widens the gap stream to 4 branches and dynamically controls reading and writing; additional 51B N-gram Embeding provides local mode capacity by means of a certainty check; training in the use of refitted Muon optimizer.

<figure>
<img src="E:\arXiv\Qwen3.8-Flash-Next\assets\Qwen3.8-Flash-Next-figure-3.png" alt="Figure 3:Qwen Sparse Attention(QSA)" />
<figcaption aria-hidden="true">Figure 3:Qwen Sparse Attention(QSA)</figcaption>
</figure>

*Figure 3 (Official Technical Report, p. 5): Compressed Lightweight Indexer uses compressed cause and effect mask top-k; expands it to Mico-Block Sparse Attention Mask on the right to calculate the attention of the core only for the selected microcosm.[Technical report PDF](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf).*

Proceeds

- **There has been a significant increase in the incidence of paralysing in the long context.** Officially reported at 1M token, QSA highest prefill / decode **7.6× / 4.9×** Accelerating; in the 90% Prefix Cache on-line service representation settings, Qwen 3.8-Flash-Next 1M-token prefill swallowing is Qwen 3.7-Plus **8.6×**.
- **Low-activation parameters result in lower unit costs.** Main model 125B parameter, plus 51B N-gram embedding, but only active per token **6B** Parameters. Officially speaking, the training cost is about **1/9**, with stronger coding and office assignments.
- **Supports the super-long context.** Native context **262,144 token**, extended through Yarn to **1M token**;production model Qwen 3.8-Flash provides 1M context by default.
- **The capacity extension does not need to increase the GPU calculator in equal proportions.** N-gram embedding can be placed in the host memory and pre-empted with models to calculate a different step, thereby increasing local mode memory at a smaller cost per token matrix multiplication. The results are derived from official selected models, systems and assessment settings.

#### KDA+MLA(kimi)

> **Models:** Kimi Linear **Modeler:** Moonshot AI(Kimi Team)\
> **Thesis id:** arXiv:2510.26692\
> **Title of paper:** Kimi Linear: An Expressive, Efficient Attention Architecture\
> **Author:** Kimi Team: Yu Zhang, Zongyu Lin, Xingchen Yao and others, 2025\
> **Published:** 30 October 2025 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2510.26692)｜[PDF](https://arxiv.org/pdf/2510.26692)

Core views

Kimi Linear claims:**Pure linear attention has a limited memory capacity, but a layering of a stronger linear module, KDA, with a small global attention MLA, allows for full attention-level capabilities and context efficiency.**

- **KDA: fine-tune "forgotten" from one value per head to each channel.** Kimi Delta Attention inherited Delta rule from Gated DeltaNet, but changed the target to a cornered channel door; each dimension preserves or decays memory independently and increases the efficiency of RNN memory in a limited state.
- **Specialized chunkwise algorithm.** The KDA status shift is a special form of DDPLR (Diagonal-Plus-Low-Rank). The author binds two variables to the key, thereby reducing the intra-block matrix calculation, retaining the expression capability of delta rule and adapting to the high-intensity matrix multiplier.
- **3:1 for hybrid layer design.** Model repeats the 3rd floor KDA + 1 global MLA: KDA is responsible for the vast majority of token mixes, position and immediate information, and MLA is responsible for cyclical global retrieval. The 3B evented / 48B total parameter model of the paper uses this ratio.
- **Not a pure linear model.** The long-range search for pure linear attention remains a bottleneck, and therefore the MLA layer is retained; the paper also uses NoPE at the MLA level to centralize location coding functions to KDA.

<figure>
<img src="E:/arXiv/arXiv-2510.26692/assets/arXiv-2510.26692-figure-3.png" alt="Figure 3:Kimi Linear Mixed architecture" />
<figcaption aria-hidden="true">Figure 3: Kimi Linear Mixed Architecture</figcaption>
</figure>

*Figure 3 (original paper page 6): The left is token-mixing module - N and KDA layers back 1 and 1 MLA layers (achievement N=3); the right is to spread KDA, top right, MoE Channel-mixing. Source:[Articles PDF](https://arxiv.org/pdf/2510.26692#page=6).*

Proceeds

- **Lowers the long sequence KV Cache and decoded costs.** Because most layers are linear KDA, KV Cache decreases most when long series are generated. **75%**; decoded to the highest level of MLA under 1M context **6×**. Figure 1 data given by TPOT **1.84 ms vs. 11.48 ms**About. **6.3×**.
- **Maintaining or even exceeding quality in fair training comparisons.** When using the same training formulation, training 1.4T token, Kimi Linear uses short context, long context, and RL scaling as a better scenario than the full MLA baseline; e.g. RULER@128K **84.3**♪ and get a date ♪ **3.98×** Speed up.
- **Linear modules are more efficient.** Compared to the normal DPR formula, the author reports KDA increasing the algorithm efficiency by reducing the second-stage chunk matrix calculation and additional matrix multiplication **100%**.
- **It can be relocated to an existing deployment warehouse.** The authors provide KDA kernel, vLLM realization and model weights, and describe them as compatible with the cache/scheduling interface of the full focus line. Performance and ingestion data depend on the paper-specific model, realization and hardware environment.

------------------------------------------------------------------------

## 7.4 Quick-out: Speed up Decode

The traditional NTP always determines only one token:

``` text
Token 1 → Token 2 → Token 3 → Token 4
```

### 7.4.1 MTP: Presenting multiple futures at once

MTP (Multi-Token Protection) allows models to learn at the same location to predict multiple futures.

The training phase, which provides a more intensive monitoring signal to help models learn a longer range of future structures; the reasoning phase, the MTP module, can serve as an in-house Draft module:

``` text
MTP Multiple candidatures Token
          ↓
Master Model Parallel Validation
          ↓
Accept that it's the right thing. Token
          ↓
Continue from the first non-match position
```

MTP is not an unconditional one-off token. The actual acceleration depends on the candidate acceptance rate, the average length of acceptance, validation of expenses, Batch Size, frame and GPU Kernel.

Source:[Multi-token Prediction](https://arxiv.org/abs/2404.19737), [DeepSeek-V3](https://arxiv.org/abs/2412.19437)

##### Multi Token Forecast: Lets language models learn multiple future locations at the same time

> **Thesis id:** arXiv:2404.19737\
> **Title of paper:** Better & Faster Large Language Models via Multi-token Prediction\
> **Author:** Fabian Gloeckle, Badr Youbi Idrissi, Baptiste Rozière, David Lopez-Paz, Gabriel Synnaeve,2024\
> **Published:** 30 April 2024 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2404.19737)｜[PDF](https://arxiv.org/pdf/2404.19737)

Core views

Traditional self-return training only allows models to predict. `x_(t+1)`;presented here **Multi-token Prediction(MTP)**: Share Transformer mainman predicts the future at each location `n` Token and configure independent output headers for different predicted distances. It uses the longer future token as a supplementary monitoring signal, rather than a one-way inward drive token self-return generation.

- **Training objectives are more intensive.** The same context indicates simultaneous learning `x_(t+1), x_(t+2), …, x_(t+n)`; this encourages capture of structures and dependencies that are more than only localized and more supportive of subsequent generation.
- **Share the backbone, stand alone.** The forecast header shares Transformer trunk, but each is oriented towards different future offsets. The reasoning can only keep the next-tokeen head, so MTP is not the base generation interface for changing the model.
- **Avoid n-maximity.** Author sequences to execute the front/back and accumulate the main stem gradient of each output head, release the logits of the current head and then process the next head; thus save the peak extra logit display from the approximation `n` The increase has been brought closer to a single head and no additional training time has been reported.
- **The extra head can act as the model itself.** In the decodering, the longer-forwarders first propose the future token, the master authenticating; this does not require additional training for a small, independent draft model.

<figure>
<img src="E:/arXiv/arXiv-2404.19737-v2.0/assets/arXiv-2404.19737-v2.0-figure-1.png" alt="Figure 1:More Token Projected structural and scale gains" />
<figcaption aria-hidden="true">Figure 1: More Token predicts structure and scale gains</figcaption>
</figure>

*Figure 1 (original paper p. 1): The above figure is 4-token predation - a forecast head of 4 future locations for shared backbone connections, which, except for the next-token head, can be discarded in ordinary reasoning or used for acceleration. The following figure shows the MBPP 's Pass@1 gain which is more visible with the size of the model.[Articles PDF](https://arxiv.org/pdf/2404.19737#page=1).*

Proceeds

- **The benefits of large models and code generation are more evident.** Thesis's 13B model is relatively comparable to the next-tokeen baseline, with multiple decompositions at HumanEval **12%** The subject, the new MBP, the new contract. **17%**;Figure 1 also shows MBPP gains with size.
- **Training samples are used more effectively.** Several future goals provide additional oversight at each token location. This is considered particularly useful for multi-cycle training and tasks requiring algorithmic reasoning; the benefits of small models are unstable.
- **It can be converted directly into decoding acceleration.** Using a 4-token model, self-decoding top decodes in the paper setting **3×** The reasoning accelerates and is still valid under the Big Batch; the actual acceleration depends on the acceptance rate of the candidate token.
- **Fair comparison of parameters and calculations is required.** Adding the prediction head start will introduce parameters, and the paper will be compared with the removal of layers from shared backbone to control the total parameter volume. The core value of MTP is better training signal and reusable draft header, rather than increasing model capacity free of charge.

##### MTP for DeepSeek-V3: preserve chain order of causality token predictions

> **Models:** DeepSeek-V3 **Modeler:** DeepSeek\
> **Thesis id:** arXiv:2412.19437\
> **Title of paper:** DeepSeek-V3 Technical Report\
> **Author:** DeepSeek-AI, Aixin Liu, Bei Feng and others, 2024\
> **Published:** 27 December 2024 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2412.19437)｜[PDF](https://arxiv.org/pdf/2412.19437)

Core views

DeepSeek-V3 uses MTP as a training aid target, but it achieves a difference from the common MTP for "Sharing Mains + Independent Parallel Forecasting":**DeepSeek predicts the future depth by depth using the serial MTP module and keeps the full causal chain dependent on the expression at the previous depth.**

- **The main model predicts the next token, MTP module continues to be pushed forward.** I don't think so. `k` MTP module projection first `k+1` A future token; cross-breeding is calculated at each depth. DeepSeek-V3 actually uses 1-depth MTP, the second token extra projection.
- **Each step is visible access to "the next known token".** An MTP module integrates the hide of the previous depth with the next real token 's embedding (RMS Norm, fusion, linear projection), predicting further token after a Transformer block. This maintains the causal relationship between token, rather than allowing multiples to guess the future independently from one another.
- **Shares input and output interfaces.** All MTP modules share embedding player and output head; however, each depth has its own Transformer block and projection matrix. The total MTP loss is the average re-plication weight for each depth loss and thesis training `λ = 0.3`.
- **The default service does not have to carry MTP.** Its primary aim is to improve training in the main model; the MTP module can be discarded directly by conventional reasoning, and the main model behaviour and reasoning costs remain unchanged. If combined, the MTP module can also be a candidate for the same model as the token generator.

<figure>
<img src="E:/arXiv/arXiv-2412.19437/assets/arXiv-2412.19437-figure-3.png" alt="Figure 3:DeepSeek-V3 Order of MTP Module" />
<figcaption aria-hidden="true">Figure 3: Order of DeepSeek-V3 MTP module</figcaption>
</figure>

*Figure 3 (original paper 10): The main model completes the next-token predation; MTP Module 1 predicts the next 2 token, Module 2 predicts the next 3 token. Modules share embedding with output head, but token embedding to keep the full causal chain by a previous depth.[Articles PDF](https://arxiv.org/pdf/2412.19437#page=10).*

Proceeds

- **The quality of training is improved without increasing the cost of normal reasoning.** MTP has added value to most of the benchmarks in the digestion of two MoE scales; e.g. small model HumanEval from **20.7** Raise to **26.8**,GSM8K from **25.4** Raise to **31.4**;large model HumanEval from **44.5** Raise to **53.7**. These contrasts are the same when the MTP module is discarded and the reasoning activates the parameters.
- **More intensive monitoring and forward-looking representation.** The multi-projectional step allows the same training location to provide additional learning signals; the paper explains that it improves data efficiency as well as the dominant model as a more useful indication for future token organization.
- **It can be converted into actual decoded throughput.** DeepSeek-V3's second token predicts acceptance of multiple generation themes **85–90%**; in combination with specular decoding, paper reports are achieved **1.8× TPS**.
- **Boundaries: The support module for training is not cost-free.** MTP increases training calculations and parameters, and assumes that decodes accelerate the acceptance rate, catch and service. The conventional quality benefits of the paper are derived from the training target itself; 1.8 x is the decoded result of its specific model and assessment conditions.

------------------------------------------------------------------------

### 7.4.2 Spéculative Decoding: "drafted" and then tested in parallel with a large model

MTP is a candidate method that can be used to speed up Decode, but the more general technical paradigm is **Speculative Decoding / Speculative Sampling**: multiple candidates presented by a cheaper Draft Model at a time, Token, and the target large model to verify them in parallel at a time; strict acceptance/rejection rules can reduce the number of expensive large model serials while maintaining the target model output distribution.

Representative papers:

- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192),Leviathan et al.
- [Accelerating Large Language Model Decoding with Speculative Sampling](https://arxiv.org/abs/2302.01318),Chen et al.

``` text
Traditional Decode
Target → 1 token → Target → 1 token → Target → ...

Speculative Decoding
Draft → token1 token2 token3 token4
                   ↓
Target Multiple candidates verified at one time
                   ↓
Acceptance of several Token / Back off if you need to.
```

> **In one sentence: The SPDD is not reduced by the "standards" of the final target model, but by the number of times the target model must be carried out in a serial manner.**

------------------------------------------------------------------------

# viii. Callability: From Language Model to Agent Brain

"Able to call" means that the model can identify when external tools are needed, select tools and generate structured parameters.**This is the ability that models can be trained through Tool-use/Function-Calling data; the real implementation tool belongs to agent runtime.**

## 8.1 Function Calling: Making the model an implementable tool to call

> **Type:** OpenAI official product release\
> **Title:** Function calling and other API updates\
> **Author:** Atty Eleti, Jeff Harris, Logan Kilpatrick,2023\
> **Published:** 13 June 2023\
> **Original language:** [OpenAI](https://openai.com/index/function-calling-and-other-api-updates/)

Core views

The release was first systematized to launch the API **function calling**: The developer describes the available function with JSON Schema; the model selects whether to call the function according to the user 's intent and output the parameters that match the signature.**Models are responsible for understanding, selection and parameter generation; they are applied for real implementation tools and return the results to the model.**

``` text
User Natural Language
      ↓
Model selection tool and generate parameters JSON
      ↓
Apply verification parameters, perform controlled functions / External API
      ↓
Tool result returns model → Final answer for the user
```

- **Rendering unstructured requests to certainty systems.** At the time, Chat Complementes API passed `functions` and `function_call` Parameter acceptance function JSON Schema; the model output is " Calling Recommendations and Parameters " and does not execute code or access external systems.
- **Three types of typical use.** Call external tools (e.g. weather check), convert natural languages to internal API/ database queries, and extract structured fields from text.
- **Reliability comes from a clear interface, not a trust model.** The model has been published to optimize the " When to call function " and " Sign out JSON by function " , but the developers still need to verify the parameters and the results.
- **This is the early API form.** Models listed,`/v1/chat/completions` and `functions` / `function_call` Parameters belong to the interface that was released in 2023; they should not be considered the latest API guide for today 's new project.

Proceeds

- **Let LLM be the system organizer portal.** Users do not have to learn the parameter form of each internal API, and the model can map requests such as "Cell to Anya" "Query the top 10 clients of the month" into structured calls.
- **Reduced application layer resolution burden.** Function signatures and JSON parameters provide a more stable boundary for application than extracting operational intent from a free text; they also facilitate logs, validation, auditing and testing.
- **Support for multi-step tool-type products.** Chatbot, data queries, content extraction and business workflows can all re-use the same model as the Model Selection Tool, which applies the execution of the back-to-back results.
- **A secure border must remain on the application side.** Official publications have warned that tool outputs can contain untrustworthy instructions that may induce models to perform unintended actions. Real-world impact operations (mailing, posting, purchasing, etc.) should use only trusted tool data and include user confirmation and permission verification.

## 8.2 Tool-use Training: Let Models learn when to need tools

function calling provides a structured tool interface, but the model knows when it should be called, chooses which tools, or can be enhanced through training. Toolformer is representative of this direction: the model uses a small number of API examples to generate candidate tools for monitoring, and then retains calls that reduce the loss of language modelling as training data, so that model learning can be inserted into the API call if needed.

> **Function Calling is more like Call Interface; Tool-use Training is more concerned with "Selecting tools, working on models with tools."**

**Toolformer: Make language models use a few examples of self-supervising the Society ' s tools**

> **Thesis id:** arXiv:2302.04761\
> **Title of paper:** Toolformer: Language Models Can Teach Themselves to Use Tools\
> **Author:** Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, Thomas Scialom,2023\
> **Published:** 9 February 2023 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2302.04761)｜[PDF](https://arxiv.org/pdf/2302.04761)

Core views

The key proposition of Toolformer is:**There is no need to call for each tool to manually mark large amounts of data. Only a small number of API examples suggest that the language model is used to generate candidates for call, actually execute them, and then automatically filters on the basis of "Does the call help predict subsequent text" so that the retained call can be returned to pre-trained text and fine-tuned to the model.**

- **Tool calls are linearly converted to normal text.** API names, parameters and returns are inserted into the token sequence; models learn when to insert the call, what parameters to give, and use the return content as the context for subsequent predictions.
- **Self-monitoring screening is central.** Generate an API call for a given location in the text and execute it, comparing the next token loss with the " with call result " and the " without call " . Only the call that actually lowers the loss will stay, avoiding the model being copied without call.
- **A small number of reservations start automatic labels.** People need only give a few examples of the use of each API; papers demonstrate tools such as calculators, questions and answers, searches, translations and calendars.
- **The goal is a common tool-use strategy.** The model does not write a script for a fixed mission, but learns to determine the tools, timing, parameters and how to consume the return results during the text modelling process.

![Figure 2: Toolformer Generate a three-step process for training calls](E:/arXiv/arXiv-2302.04761/assets/arXiv-2302.04761-figure-2.png)

*Figure 2 (original paper, p. 2): Sample candidate API call from a language modelling medium, results are obtained from implementation and subsequent token loss filters are reduced; retention calls and results are inserted back into the text to create enhanced data that can be fine-tuned.[Articles PDF](https://arxiv.org/pdf/2302.04761#page=2).*

Proceeds

- **Handing over weaknesses to specialized systems.** The arithmetic, fact-finding, retrieval, translation and date calculation no longer rely exclusively on the memory of the internal parameters of the model; the model allows natural language tasks to be routed to the corresponding API.
- **Lower training labelling costs.** Compared to the large number of trajectories that are manually constructed for the tool, the method relies primarily on raw language, an implementable API and a few examples to automatically generate a training signal.
- **Small models can benefit from tools.** The paper was based on a 6.7B GPT-J-trained Toolformer that clearly outperformed the original model for several zero-shot missions and outperformed its GPS-3 in several scenarios; it also sought to maintain a general linguistic modelling capability.
- **Borders: Tool results and the implementation environment must be credible.** Whether or not a candidate can be called, the quality of the returned content, and the API coverage will limit the effectiveness. The paper addresses the "Tactical to call from text training tools" and does not replace the engineering requirements for verification of parameters, control of privileges, recognition of external side effects, and the export of untrustworthy tools.

## 8.4 MCP: Standardization of the connection between models and tools

MCP (Model Context Protocol) further addresses the issue of standardized connectivity of tool ecology.

It can be understood as:

``` text
Over there.
Agent A → Suit yourself. GitHub
Agent A → Self-adapted database
Agent A → Self-adapted file system

MCP
              ┌─ GitHub MCP Server
Agent / LLM ──┼─ Database MCP Server
              ├─ File MCP Server
              └─ Business MCP Server
```

Focus Calling More**How the model produces tools to call**;MCP focuses more on**How to use a uniform protocol connection between application, model and external tool/text**.

Source:[Model Context Protocol](https://modelcontextprotocol.io/)

------------------------------------------------------------------------

# Representation of how these capabilities and technologies are combined

> **Update: 29 August 2026.** Instead of treating the manufacturer model as a separate "list of products", this chapter looks at how the previous Attention, MoE, Training, Reassoning, Multimedia and Agent technologies are combined in the actual model.

As of August 2026, the most recent representative points that can be confirmed by public papers, technical reports and official bloggers are as follows:

| Vendor         | Up to 2026-08 Node               | Key changes                                                     |
| ------------ | ----------------------------------- | ------------------------------------------------------------ |
| **DeepSeek** | **DeepSeek-V4 / V4-Pro / V4-Flash** | 1MContext, V4 New architecture, Agent capacity continues to be enhanced                    |
| **GLM**      | **GLM-5.3-Flash(8/26)**           | **Sparse + Linear Hybrid Attention, mHC, Native Multimodal** |
| **Kimi**     | **Kimi K3(7/27)**                 | **KDA + Gated MLA, Attention Residuals, Stable LatentMoE, 1M** |
| **Qwen**     | **Qwen3.8-Flash-Next(8/26)**      | **GDN + QSA, Gated Residual, N-gram Embedding, Muon, Qwen4 Preview** |

------------------------------------------------------------------------

## 9.1 DeepSeek

DeepSeek's technology evolution is not an upgrade of a single model version, but a revolving around **MoE / Capacity, Attention / Context, Training / Infra, Reasoning / Agent** Four main lines continue to evolve.

| Main                    | Key technologies                                               | Core impact                                                |
| ----------------------- | ------------------------------------------------------ | ------------------------------------------------------- |
| **MoE / Capacity**      | DeepSeekMoE                                            | Fine-Grained Express + Shared Express, increasing parameter efficiency     |
| **Attention / Context** | MLA  ⁇  DSA  ⁇  V4 High Efficiency Long Context Structure                        | From Compress KV to Undercount Attention and Million-token Context |
| **Training / Infra**    | Auxiliary-Loss-Free Load Balancing, FP8, DualPipe, MTP | Reducing the super-MoE training and reasoning costs                           |
| **Reasoning / Agent**   | GRPO → R1 → Scalable RL / Agentic Training             | Learning from Mathematical Logical Enhancement to Reasoning Model and Agent         |

The overall technological evolution can be summarized as follows:

```text
                         DeepSeek Technological evolution
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
 Attention / Context        MoE / Capacity       Training / Reasoning
        │                       │                       │
        ▼                       ▼                       ▼
 DeepSeek-V2 · 2024        DeepSeekMoE              GRPO
       MLA              Fine-Grained Experts     DeepSeekMath
 "KV Compression: Saved"           + Shared Experts            │
        │                       │                       │
        ▼                       ▼                       ▼
 DeepSeek-V3 · 2024      671B / 37B Active      FP8 / MTP / DualPipe
    Continuation MLA                    │                       │
        │                       ▼                       ▼
        │              Auxiliary-Loss-Free       DeepSeek-R1 · 2025
        │                Load Balancing          Large-scale RL
        │                                               │
        ▼                                               ▼
 DeepSeek-V3.2 · 2025                         Scalable / Agentic RL
       DSA
"Sparse Attention:Don't count."
        │
        ▼
 DeepSeek-V4 · 2026
 Million-token Context
        │
        ├──────────────→ V4-Pro
        │
        └──────────────→ V4-Flash
        │
        ▼
 Long Context + Reasoning + Agent
```

### 9.1.1 DeepSeek-V2:MLA + DeepSeekMoE

2024. **DeepSeek-V2** Two of the most important foundations of DeepSeek's successor structure were laid down:

- **MLA(Multi-head Latent Attention)**
- **DeepSeekMoE**

#### MLA: from reduction KV Head to compression KV

Traditional Multi-head Attention needs to save a large number of Key / Valle:

```text
Token
 ↓
Complete K / V
 ↓
KV Cache
"Much more."
```

MLA uses Low-Rank Corporation to compress KV to a smaller Latent Repression:

```text
Token
 ↓
Low-Rank Compression
 ↓
Latent KV
 ↓
KV Cache
"It's not much."
```

So MLA and MQA / GQA, while solving the KV Cache problem, have different ideas:

| Technology    | Core thinking                      |
| ------- | ----------------------------- |
| **MQA** | All Query Heads share a KV  |
| **GQA** | Group Query Heads Share KV  |
| **MLA** | Compress KV to low-dimensional Latent Space |

One sentence:

> **GQA is shared KV, MLA is compressed KV, and the common goal is missing.**

#### DeepSeekMoE:Fine-Grained Experts + Shared Experts

DeepSeekMoE solves the Scaling problem from model capacity.

```text
Token
  ↓
Router
  ↓
Fine-Grained Experts
        +
Shared Experts
  ↓
Sparse Activation
```

This allows the model to have a very large total number of parameters, while each Token activates only a part of them.

**Key papers:**

[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)

> **The core contribution of DeepSeek-V2 can be summarized as follows: DeepSeekMoE is responsible for making the model larger, and MLA is responsible for keeping KV Cache from following the explosion when the context is deduced.**

------

### 9.1.2 DeepSeek-V3: Keep the training costs of the super-high MoE low

DeepSeek-V3 continues:

```text
DeepSeekMoE
     +
    MLA
```

Models reach:

```text
671B Total Parameters
        ↓
37B Active Parameters / Token
```

But the real focus of V3 is the creation of a training optimization around mega-moE.

| Technology                                   | Issues addressed                 | Core thinking                               |
| -------------------------------------- | -------------------------- | -------------------------------------- |
| **DeepSeekMoE**                        | Increase in the size of total parameters             | Sparse Activation                      |
| **MLA**                                | KV Cache is too big              | Latent Compression                     |
| **Auxiliary-Loss-Free Load Balancing** | Express Load Unequal            | Reducing Auxiliary Los interference with model capabilities |
| **FP8 Training**                       | Training calculations and visible cost         | Large-scale low-precision training                       |
| **DualPipe**                           | Pipeline Bubble / Communications | Communization and Computation Overlap   |
| **MTP**                                | Single Token predicts limited training signals  | And predict a lot of futures, Token.                 |

#### MTP: Linking points with access

MTP (Multi-Token Protection) is not a simple Decode technology.

During training:

```text
Current Token
     ↓
Projections t+1
Projections t+2
Projections t+3
...
```

In reasoning, this ability can be further used:

```text
MTP Draft
   ↓
I've raised it more than once. Token
   ↓
Main Model Verify
   ↓
Accept more than one time Token
```

Therefore MTP crosses:

```text
Training
   +
Inference
```

**Key papers:**

[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)

> **DeepSeek-V3 has an important effect not to re-create Transformer, but to prove that MoE can keep Scaling costs down by combining Architecture + Precision + Parallelism + Training Algorinthm.**

------

### 9.1.3 DeepSeekMath  ⁇  DeepSeek-R1: from GRPO to Reasoning Model

DeepSeek, another very influential route:

```text
Reasoning Training
```

One of the starting points is that... **DeepSeekMath** Presented by GRPO.

#### GRPO:Group Relative Policy Optimization

Traditional PPOs usually require:

```text
Policy Model
     +
Reward Model
     +
Critic / Value Model
```

GRPO uses a set of answers to estimate that Advantage:

```text
Prompt
  ↓
Generate a group Responses
  ↓
R1  R2  R3 ... Rn
  ↓
Reward
  ↓
Relative comparisons within groups
  ↓
Policy Update
```

This reduces the complexity of the training brought by the traditional PPO-Critic.

**Papers:**

[DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300)

------

#### DeepSeek-R1: Get Reasoning Through RL Scale

DeepSeek-R1-Zero shows a very important phenomenon:

> **Even without the traditional Reasoning SFT, large-scale RLs can induce models to form reasoning acts like Long COT, Self-Reflection, Verification, etc.**

Evolution relations:

```text
DeepSeekMath
     │
     ▼
    GRPO
     │
     ▼
Large-scale RL
     │
     ▼
DeepSeek-R1-Zero
     │
     ├─ Long CoT
     ├─ Self-Reflection
     └─ Verification
     │
     ▼
DeepSeek-R1
     │
     ▼
Reasoning Model
```

**Key papers:**

[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)

> **One of the biggest industrial impacts of DeepSeek-R1 is whether the "Reasoning capacity" can be pushed to the big model technology backbone by adding RL Compute Sustained Scale.**

------

### 9.1.4 DeepSeek-V3.2: MLA afterward to DSA

As Context gets longer, just reducing KV Cache is still not enough.

Because FullAttention's computational complexity will continue to grow rapidly with the length of the sequence.

So DeepSeek again:

```text
KV Optimization
```

Continue in the direction of:

```text
Attention Computation Optimization
```

The representative technique is:

**DSA(DeepSeek Sparse Attention)**

MLA and DSA solve two different problems:

| Technology    | Main issues                  | Core thinking           | One word.   |
| ------- | ------------------------- | ------------------ | -------- |
| **MLA** | KV Cache is too big             | Latent Compression | **Save** |
| **DSA** | Long Context Attention | Dynamic Selection Important Token | **Don't count.** |

So the Attention main line for DeepSeek can be summarized as follows:

```text
MHA
 ↓
MLA
"Compression KV"
 ↓
DSA
"It's important. Token"
```

**Key papers:**

[DeepSeek-V3.2](https://arxiv.org/abs/2512.02556)

> **This means that DeepSeek's long context optimization has continued from "KV How to Save" to "Attention How much Token."**

------

### 9.1.5 DeepSeek-V4: For Million-Token Context

2026, DeepSeek further in. **DeepSeek-V4**.

The focus of V4 should not be simply understood as "pull V3.2 Context to 1M", but rather as DeepSeek at:

```text
Long Context
     +
Efficient Attention
     +
Large-scale MoE
     +
Reasoning / Agent
```

Further integration.

**Key papers:**

**"DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence"**

arXiv:

[DeepSeek-V4 Technical Report](https://arxiv.org/abs/2606.19348)

V4 Targets are clearly advanced to:

```text
Million-token Context
        ↓
More efficient context modelling
        ↓
Reasoning / Coding / Agent
```

Thus, the Attention / Context route of DeepSeek can be further summarized as:

```text
DeepSeek-V2
     │
     ▼
    MLA
"KV Save"
     │
     ▼
DeepSeek-V3 / V3.2
     │
     ▼
    DSA
"Attention Don't count."
     │
     ▼
DeepSeek-V4
     │
     ▼
Million-token Context
"Further engineering of the context"
```

V4 is accompanied by models for different sizes, including:

```text
DeepSeek-V4
     │
     ├─ V4-Pro
     │
     └─ V4-Flash
```

Of these, Pro favours higher-capacity, complex Reasoning/Agent scenarios, and Flash favours efficiency and cost.

> **DeepSeek-V4 means that DeepSeek's technical objective has moved further from "training a high-value model" to the integration phase of Million-token Context + Reasoning + Agent.**

------

### 9.1.6 Full technological time line DeepSeek

Putting these technologies back on the timeline will make them clearer:

```text
2024
│
├─ DeepSeek-V2
│   ├─ MLA
│   │   "KV Save"
│   └─ DeepSeekMoE
│       "Sparse Activation"
│
▼
2024.12
│
├─ DeepSeek-V3
│   ├─ MLA
│   ├─ DeepSeekMoE
│   ├─ Auxiliary-Loss-Free Load Balancing
│   ├─ FP8 Training
│   ├─ MTP
│   └─ DualPipe
│
▼
2025
│
├─ DeepSeek-R1
│   ├─ GRPO
│   ├─ Large-scale RL
│   └─ Reasoning
│
├─ DeepSeek-V3.2
│   └─ DSA
│       "Sparse Attention:Don't count."
│
▼
2026
│
├─ DeepSeek-V4
│   ├─ Million-token Context
│   ├─ V4-Pro
│   └─ V4-Flash
│
▼
Long Context + Reasoning + Agent
```

------

### 9.1.7 Core implications of DeepSeek for the evolution of large model technology

DeepSeek, if it is not modelled on the model version, but recast by technical impact, is worth remembering most:

| Direction                       | Representation of technology                      | Core contributions                                      |
| -------------------------- | ----------------------------- | --------------------------------------------- |
| **Model Capacity**         | DeepSeekMoE                   | Sparse Activation Increase Model Capacity                |
| **KV Optimization**        | MLA                           | Late Compression, significant reduction of KV Cache         |
| **Attention Optimization** | DSA                           | Moving from "reduced" to "low"                      |
| **Long Context**           | V4 / Million-token Context    | Move Efficient Attention to Long             |
| **Training Efficiency**    | FP8, DualPipe, Load Balancing | Reducing the training costs of super MoE                       |
| **Training / Decode**      | MTP                           | Multi-Token Predation, with acceleration of auxiliary reasoning      |
| **Reasoning**              | GRPO, DeepSeek-R1             | Push Large-scale RL as Reasing Mode |

Finally, you can compress DeepSeek's technical route into a map:

```text
                         DeepSeek
                            │
          ┌─────────────────┼─────────────────┐
          │                 │                 │
        Scale            Efficiency        Reasoning
          │                 │                 │
          ▼                 ▼                 ▼
    DeepSeekMoE            MLA              GRPO
          │               Save                │
          │                 ↓                 ▼
          │                DSA               R1
          │               Don't count.                │
          │                 ↓                 ▼
          │                 V4          Reasoning / Agent
          │            Million Context
          │
          └──── FP8 / DualPipe / MTP ────┘
```

> **DeepSeek's most memorable is not a version, but a set of low-cost Scale lines:**
>
> **DeepSeekMoE is responsible for large models, MLA is responsible for low savings, DSA is responsible for low-calculation, FP8 / DualPipe is responsible for training, GRPO / R1 is responsible for translating more calculations into Realising Capitality, V4 is further pushing these capabilities to Million-token Context and Agent.**

## 9.2 GLM

GLM technology evolution can be summarized as four main lines:

| Main                    | Key technologies                                                | Core impact                                                     |
| ----------------------- | ------------------------------------------------------- | ------------------------------------------------------------ |
| **MoE / Capacity**      | MoE                                                     | From Dense to Sparse Activation, expand the size of the overall parameter while controlling Active Parameters |
| **Attention / Context** | DSA → DSA + IndexShare → Sparse + Linear Hybrid         | From Dynamic Undercounting to Index Re-entry and to Hybrid Attention |
| **Training / Infra**    | slime, Async RL, MTP                                    | Improved efficiency of large-scale RL, Agent Rollout and reasoning                      |
| **Reasoning / Agent**   | Agentic RL, SAO, Long-Horizon RL, Post-training Scaling | Moving further from Ressoning / Coding Long-Horizon Agent          |

The overall technical route can be summarized as follows:

```text
                           GLM Technological evolution
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
 Attention / Context        MoE / Capacity       Training / Agent
        │                       │                       │
        ▼                       ▼                       ▼
 GLM-4.5 · 2025          355B / 32B Active       slime / RL
    128K Context                │                       │
        │                       │                       │
        ▼                       ▼                       ▼
   GLM-5 · 2026          744B / 40B Active       Async RL
       DSA                                             │
"Sparse:Don't count."                                        │
        │                                              │
        ▼                                              ▼
   GLM-5.2 · 2026                                Long-Horizon RL
 DSA + IndexShare                                      │
"Indexer I'm not counting."                                      │
        │                                              │
        ├── 1M Context                                 │
        │                                              │
        ▼                                              ▼
   GLM-5.3 · 2026                              Post-training Scaling
"Base Model No change."                              More Environments
        │                                       More Tasks / Compute
        │
        ▼
 GLM-5.3-Flash · 2026
 Sparse + Linear Hybrid
        │
        ├─ IndexPool
        ├─ mHC
        ├─ Native Multimodal
        └─ 320B / 18B Active
```

------

### 9.2.1 GLM-4.5: From generic model to General Model

Issued in 2025 **GLM-4.5** This is an important starting point for understanding the next GLM technology route.

GLM-4.5 with MoE Architecure:

```text
355B Total Parameters
        ↓
32B Active Parameters
```

The core objectives of MoE, compared to traditional Dense Model, remain:

> **Expands the model capacity, but does not allow every Token to activate all parameters.**

GLM-4.5 also puts:

```text
Reasoning
   +
Coding
   +
Agentic Capability
```

As a common model training objective.

The model provides two modes of Thinking / Non-thining, and original support for Function Calling, indicating that the GLM goal has shifted significantly from traditional Chat Model to Agent-oriented Foundation Model.

#### slime: prepare infrastructure for training for Agenic RL

Another technology of interest to GM-4.5 is:

**slime**

Traditional RL Training:

```text
Rollout
   ↓
Waiting for the environment to return
   ↓
Training
   ↓
Again. Rollout
```

In the Agent scene, a task may involve:

```text
Model
 ↓
Tool
 ↓
Environment
 ↓
Model
 ↓
Tool
 ↓
Environment
 ...
```

This is why Rollout has a long time, and Long-tail is very serious.

Slime, therefore, uses a more decorated stept structure:

```text
Rollout Engines
       │
       │  Async
       ▼
Training Engines
```

To allow data generation and modelling training to be carried out in parallel to the extent possible.

The central significance is not to change the model Architecure but to:

> **Let Long-Horizon Agen RL really be able to Scale.**

**Official technical information:**

[GLM-4.5: Reasoning, Coding, and Agentic Abilities](https://z.ai/blog/glm-4.5)

------

### 9.2.2 GLM-5:MoE Scale + DSA

2026. **GLM-5** The first is to continue to scale up the model.

From GLM-4.5:

```text
355B Total
32B Active
```

Extension to:

```text
744B Total
40B Active
```

Pre-training Data also expanded from about 23T Token to 28.5T Token.

However, the more noteworthy structural change of GM-5 is the formal introduction of:

**DSA(DeepSeek Sparse Attention)**

Full Attention:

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
Lightweight Indexer
  ↓
Top-K Important Tokens
  ↓
Sparse Attention
```

The core objectives are:

> **Not all history Token is worth calculating Attention.**

Therefore:

```text
Full Attention
      ↓
Dynamic Sparse Attention
      ↓
Don't look.
      ↓
Don't count.
```

This is different from the problem addressed by MLA / GQA:

| Technology          | Main Optimizing Object          | Core thinking |
| ------------- | --------------------- | -------- |
| **GQA / MLA** | KV Cache              | **Save** |
| **DSA**       | Attention Computation | **Don't count.** |

GLM-5 also continues to use slime to support larger steps in RL and complex Agent Training.

**Official technical information:**

[GLM-5: From Vibe Coding to Agentic Engineering](https://z.ai/blog/glm-5)

> **The key GLM-5 changes can be summed up: the model continues to Scale, while Attention starts from Full Attention into Dynamic Sparse Attention.**

------

### 9.2.3 GM-5.2: DSA + IndexShare, Optimizing Sparse Index itself

When Context extends **1M Token** After that, the use of Sparse Attention alone remains a problem:

> **Although there are fewer Tokens to really calculate Attention, the "Find Which Token" itself needs to be calculated.**

DSA usually requires:

```text
Query
  ↓
Indexer
  ↓
Calculate Relevance
  ↓
Top-K
  ↓
Sparse Attention
```

That means:

```text
Attention Oh, come on.
      ↓
But... Indexer It's a cost to yourself.
```

GLM-5.2 therefore submits that:

**IndexShare**

The core idea is very direct:

```text
Traditional DSA

Layer 1 → Indexer → Top-K
Layer 2 → Indexer → Top-K
Layer 3 → Indexer → Top-K
Layer 4 → Indexer → Top-K
```

was replaced by:

```text
GLM-5.2 IndexShare

Layer 1 → Indexer → Top-K
                    │
                    ├→ Layer 1
                    ├→ Layer 2
                    ├→ Layer 3
                    └→ Layer 4
```

That is:

> **Lightwater Indexer is shared with every 4 Spark Attention Layers.**

So the four floors would have to be implemented:

```text
Dot Product
    +
Top-K Selection
```

Now only one execution.

Official report, in **1M Context** This makes it relevant. **Per-token FLOPS Reduction of approximately 2.9x**.

So the GLM Sparse Action route can be further written:

```text
DSA
 │
 └─ Attention Don't count.
        ↓
IndexShare
 │
 └─ Indexer I'm not counting.
```

------

#### MTP + IndexShare + KVShare

GLM-5.2 is being further optimized at the same time.

There are two objectives:

```text
MTP
 │
 ├─ Draft Model It's cheap enough.
 │
 └─ Acceptance Rate It's high enough.
```

GLM-5.2 further applies IndexShare to multiple MTP Steps and combines KVShare and other designs.

In official experiments, Acceptance Length from:

```text
4.56
 ↓
5.47
```

Raise the approximation **20%**.

This means that one time Spécumative Decoing can accept more Token on average.

------

#### 1M Context: not only "can get in", but also "stable jobs"

GLM-5.2 expands Context to:

```text
1,000,000 Tokens
```

However, the official emphasis is on:

> **1MContext is not just the maximum length of the configuration layer, but requires to be able to support Long-Horizon Coding/ AgenTraggerory.**

As a result, there has been a significant increase in training:

```text
Large-scale Implementation
Automated Research
Performance Optimization
Complex Debugging
```

The long-cycle Age data.

**Official technical information:**

[GLM-5.2: Built for Long-Horizon Tasks](https://z.ai/blog/glm-5.2)

> **The core contribution of the GM-5.2 can be condensed into: DSA is responsible for undercalculating Attention, IndexShare further makes Sparse Indexer less self-calculated.**

------

### 9.2.4 GM-5.3: no change in structure. Start Scale Post-training

GM-5.3 is a very separate node, as it differs from the traditional "publishing new models = changing Base Model".

The official state that:

> **GLM-5.3 uses the same Base Model as GLM-5.2.**

Therefore:

```text
GLM-5.2 Base Model
        │
        ├─ More Environment
        ├─ More Diverse Tasks
        └─ More Post-training Compute
        │
        ▼
     GLM-5.3
```

This means that the GLM-5.3 upgrades are mainly due to:

**Post-training Scaling**

Instead of:

```text
Model Parameters ↑
Or...
Pre-training Tokens ↑
```

Their ideas can be summarized as follows:

```text
Pre-training Scaling
        │
        ▼
Stronger. Base Model

        +

Post-training Scaling
        │
        ▼
More Environment
More Tasks
More RL Compute
        │
        ▼
Stronger. Agent
```

This is very important for the Age of Age.

Because Agent is increasingly dependent on:

```text
Environment Interaction
        +
Long-Horizon Trajectory
        +
Tool Use
        +
RL
```

It's not just Pre-training Data.

**Official technical information:**

[GLM-5.3: Frontier Coding with Emergent Cyber Capabilities](https://z.ai/blog/glm-5.3)

> **GLM-5.3 Centrality: The base is unchanged, and the capacity of Coding and Long-Horizon Agen is continuously enhanced through Scale Post-training.**

------

### 9.2.5 GM-5.3-Flash: From Sparse Attention to Sparse + Linear Hybrid

Issued on 26 August 2026 **GLM-5.3-Flash** It's the most important GLM of all.

It is not a simple GM-5.3 small-parameter version, but uses the new Base Model and redesigns Architecture and Training Recipe.

Model size:

```text
320B Total Parameters
       ↓
18B Active Parameters
```

Compare GLM-4.5 series:

```text
32B Active
   ↓
18B Active
```

A further reduction in the number of parameters actually calculated by each Token.

------

#### Sparse + Linear Hybrid Attention

The largest structural changes in the GLM-5.3-Flash are:

```text
DSA
 ↓
Sparse Attention
```

Further entry:

```text
Linear Attention
       +
Sparse Attention
       ↓
Hybrid Attention
```

Two Attention divisions are different.

Linear Attention:

```text
Historical Tokens
       ↓
State Modeling
       ↓
Compressed State
```

Responsible for:

> **Efficient recording**

Sparse Attention:

```text
Global Context
      ↓
Lightweight Indexer
      ↓
Relevant Tokens
```

Responsible for:

> **Exactly.**

So the whole Hybrid Architecture can be understood as:

```text
Long Context
     │
     ├───────────────┐
     ↓               ↓
Linear Attention   Sparse Attention
     │               │
  Efficiently. I'll find it.
     │               │
     └───────┬───────┘
             ↓
      Hybrid Attention
```

One sentence:

> **Linear Attention is responsible for "efficient recording" and Sparse Attention is responsible for "precision search".**

------

#### IndexPool: Indexer continues compression

GLM-5.3-Flash does not stop optimising Sparse Indexer.

GLM-5.2:

```text
IndexShare
   ↓
Multiple Layer
Share Indexer
```

GLM-5.3-Flash:

```text
IndexPool
   ↓
4 One. Cached Key Vectors
   ↓
Weighted Pooling
   ↓
1 One. Index Vector
```

Therefore, the data that Indexer needs to process is further reduced.

Two generations of technology can be understood as:

```text
IndexShare
"A few times less. Index"

       ↓

IndexPool
"Every time. Index Less data processing."
```

------

#### mHC: Optimization of cross-layer flow of information

GLM-5.3-Flash also introduced:

**mHC(Manifold-Constrained Hyper-Connections)**

Attention needs to be paid to:

> **mHC is not Attention.**

It belongs to Resicual / Cross-layer Architecture.

Traditionsformer:

```text
Layer
 ↓
Residual
 ↓
Next Layer
```

mHC uses a more flexible but binding combination of information streams between different layers.

It should therefore be placed at:

```text
Architecture
   │
   ├─ Attention
   │    └─ Sparse + Linear
   │
   └─ Cross-layer Connection
        └─ mHC
```

It's not written in:

```text
Sparse + Linear + mHC Attention
```

------

#### Native Multimodal

GLM-5.3-Flash is the first in the GLM-5 series:

**Native Multimodal Model**

Training data is approximately:

```text
30T Multimodal Tokens
```

It's not just about the change.

```text
GLM-5.3-Flash
      │
      ├─ Sparse + Linear Hybrid
      ├─ IndexPool
      ├─ mHC
      ├─ 320B / 18B Active
      └─ Native Multimodal
```

Official report, approximately lower than GLM-5.3 **3.0×**Average KV Cache Size is about down **4.4×**.

**Official technical information:**

[GLM-5.3-Flash: Frontier Intelligence, Flash Cost](https://z.ai/blog/glm-5.3-flash)

------

### 9.2.6 GLM Full Technical Timeline

```text
2025
│
├─ GLM-4.5
│   ├─ MoE
│   ├─ 355B / 32B Active
│   ├─ 128K Context
│   ├─ MTP
│   └─ slime
│       "Agentic RL Infra"
│
▼
2026.02
│
├─ GLM-5
│   ├─ 744B / 40B Active
│   ├─ 28.5T Pre-training Tokens
│   ├─ DSA
│   │   "Sparse Attention:Don't count."
│   └─ Async RL
│
▼
2026.06
│
├─ GLM-5.2
│   ├─ 1M Context
│   ├─ DSA + IndexShare
│   │   "4 Share one on the floor Indexer"
│   ├─ MTP
│   │   ├─ IndexShare
│   │   └─ KVShare
│   └─ Long-Horizon RL
│
▼
2026.08.14
│
├─ GLM-5.3
│   ├─ Same Base Model as GLM-5.2
│   ├─ More Environments
│   ├─ More Tasks
│   └─ More Post-training Compute
│
│   "The bottom seat is the same.Scale Post-training"
│
▼
2026.08.26
│
├─ GLM-5.3-Flash
│   ├─ 320B / 18B Active
│   ├─ Sparse + Linear Hybrid
│   │   "Efficient recording + Exactly."
│   ├─ IndexPool
│   ├─ mHC
│   ├─ Native Multimodal
│   └─ 30T Multimodal Pre-training
│
▼
1M Context + Multimodal + Agent
```

------

### 9.2.7 Core impact of the GM on the evolution of large model technologies

If not in the form of a version, it is recast as a technical contribution:

| Direction                          | Representation of technology                                | Core contributions                                           |
| ----------------------------- | --------------------------------------- | -------------------------------------------------- |
| **Model Capacity**            | MoE                                     | Expand the total parameter while controlling Active Parameters             |
| **Attention Optimization**    | DSA                                     | Dynamic selection is important Token, achieve "minus"                     |
| **Sparse Index Optimization** | IndexShare                              | Multi-layer reuse Index, Indexer itself is also "uncountable"               |
| **Hybrid Attention**          | Sparse + Linear                         | Linear Efficient Memory + Sparke Exact Search                  |
| **Index Optimization**        | IndexPool                               | Key Repression by Sparse Indexer          |
| **Cross-layer Architecture**  | mHC                                     | Improving the flow of information to deeper networks and Scaling                     |
| **Decode**                    | MTP + IndexShare + KVShare              | Upgrade Specializing Agreement Length        |
| **RL Infrastructure**         | slime                                   | Support large-scale Async Agent RL                          |
| **Agent Training**            | Long-Horizon RL / Post-training Scaling | Moving further from model |
| **Multimodal**                | Native Multimodal                       | Direct integration of visual abilities in GLM-5 Base Mode                |

Finally, you can compress the GLM route to:

```text
                          GLM
                           │
          ┌────────────────┼────────────────┐
          │                │                │
      Attention         Training          Agent
          │                │                │
          ▼                ▼                ▼
         DSA             slime         Agentic RL
       "Don't count."             │                │
          │                ▼                ▼
          ▼             Async RL      Long-Horizon RL
     IndexShare             │                │
   "I don't know. I don't know."            │                ▼
          │                 └────→ Post-training Scaling
          ▼
 Sparse + Linear
 "Efficient recording + Exactly."
          │
          ├─ IndexPool
          └─ mHC
```

> **The most memorable evolution of the GLM is not simply the larger the model, but the two routes that go along:**
>
> **Model side: DSA  ⁇ IndexShare  ⁇ Sparse + Linear Hybrid, moving the context from "minus" to "efficient recording + accurate search" ; training side: slime  ⁇ long-Horizon RL  ⁇ Post-training Scaling, pushing the Agent capacity from a single-time Post-training to a continuous increase in Environment, Task and RL Company.**

------------------------------------------------------------------------

## 9.3 Kimi

Kimi's technological evolution is unique, and it would be better to break it down into two separate routes:

```text
Kimi
 │
 ├─ Model Architecture
 │    ├─ MoBA
 │    ├─ MLA
 │    ├─ KDA
 │    ├─ Hybrid Attention
 │    └─ Stable LatentMoE
 │
 └─ Serving Infra
      └─ Mooncake
           └─ KVCache-centric Disaggregated Serving
```

Of which:

> **Model Architecture addresses "how the model itself can handle the context more efficiently".**

And:

> **Mooncake solves "how KV Cache and Prefill / Decode efficiently move after model deployment".**

The two must be separated from Mooncake, and cannot be placed in the evolutionary chain of the Actment Architecture.

The core technology backbone of Kimi can be summarized as:

| Main                    | Key technologies                                                   | Core impact                                                     |
| ----------------------- | ---------------------------------------------------------- | ------------------------------------------------------------ |
| **Attention / Context** | MoBA → MLA → KDA + MLA → KDA + Gated MLA                   | Go from Pick Block and Press KV Linear/Recurent + Full Attention Hybrid |
| **MoE / Capacity**      | MoE → Stable LatentMoE                                     | Expand from 1T MoE to 2.8T and improve training stability for megaMoE           |
| **Training**            | MuonClip                                                   | Improving stability of the large Muon Training                            |
| **Reasoning / Agent**   | Agentic Data Synthesis, Joint RL, Million-token Agentic RL | From Agency Post-training to Long-Horizon Agent             |
| **Serving Infra**       | Mooncake                                                   | KVCache-centric Serving + Prefill / Decode Disaggregation    |

Overall route:

```text
                         Kimi Technological evolution
                              │
         ┌────────────────────┼─────────────────────┐
         │                    │                     │
 Attention / Context      MoE / Capacity       Serving / Agent
         │                    │                     │
         ▼                    ▼                     ▼
       MoBA                 MoE                 Mooncake
   "Pick Block Look."             │              KVCache-centric
         │                    │                     │
         ▼                    ▼                     ▼
     Kimi K2 · 2025        1T / 32B Active     P/D Disaggregation
        MLA                    │
    "KV Save"                  │
         │                    │
         ├──── MuonClip ──────┘
         │
         ▼
   Kimi Linear · 2025
      KDA + MLA
"Efficient recording + Exactly."
         │
         ▼
     Kimi K3 · 2026
         │
         ├─ KDA
         ├─ Gated MLA
         ├─ Attention Residuals
         ├─ Stable LatentMoE
         ├─ 2.8T / 104B Active
         ├─ Native Vision
         └─ 1M Context
```

------

### 9.3.1 Mooncake: first solve the long context costs from Serving Infra

Kimi is a very representative technique in the long context, not a model Architecure, but 2024:

**Mooncake**

Mooncake is a Kimi ' s Serving Platform, whose core design is:

> **KVCache-centric Disaggregated Architecture**

Traditional Serving often places Prefill and Decode in the same GPU Worker:

```text
GPU Worker
   │
   ├─ Prefill
   └─ Decode
```

However, these two stages have different computational characteristics.

Prefill:

```text
Long Prompt
    ↓
A large number of parallel matrix calculations
    ↓
Compute Intensive
```

Decode:

```text
KV Cache
   ↓
PV Token Generate
   ↓
Memory / Bandwidth Intensive
```

Mooncake therefore splits the two:

```text
              Request
                 │
                 ▼
          Prefill Cluster
                 │
                 │ KV Cache
                 ▼
           KV Cache Pool
                 │
                 ▼
           Decode Cluster
```

This is:

**Prefill / Decode Disaggregation**

At the same time, Mooncake not only uses GPU HBM to store KV Cache, but also puts:

```text
GPU HBM
   +
CPU DRAM
   +
SSD
```

Organized in distributed KV Cache Storage.

So the core of Mooncake is not:

```text
Attention What do you mean?
```

It is:

```text
KV Cache
How?
How?
How?
How?
```

The paper reported on the real Kimi Workload that its structure allowed the system to handle more requests; this made Mooncake an important representative of the long context Serving/P-D Disaggregation route.

**Papers:**

[Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079)

> **Mooncake = Serving Infra, not Attention Architecture.**

------

### 9.3.2 MoBA: From Token Spark to Block Spark

In 2025, Kimi started trying on Model Architecture:

**MoBA(Mixture of Block Attention)**

Full Attention:

```text
Query
 ↓
All Historical Tokens
 ↓
Attention
```

MoBA first cuts the length of Context into Blocks:

```text
Context
 │
 ├─ Block 1
 ├─ Block 2
 ├─ Block 3
 ├─ Block 4
 └─ ...
```

And then according to Query:

```text
Query
  ↓
Block Routing
  ↓
Selection Relevant Blocks
  ↓
Attention
```

Therefore, it is not:

> Every Query does all Token do Attention.

It is:

> **First select the important Block, then calculate it only on these Blocks.**

It can be simply understood that:

```text
Full Attention
     ↓
All Token Look at this.

MoBA
     ↓
Pick first. Block
     ↓
It's important. Block
```

The evolutionary meaning of this is:

> **Sparse Attention moves further from a fixed window to Content-aware Dynamic Block Security.**

**Papers:**

[MoBA: Mixture of Block Attention for Long-Context LLMs](https://arxiv.org/abs/2502.13189)

One sentence:

> **MoBA: Instead of picking a single Token, it's "Selecting important Block Look."**

------

### 9.3.3 Kimi K2:1T MoE + MLA + MuonClip

Issued in 2025 **Kimi K2** is the important point where Kimi moves further from a long context model to a very large Agenic MoE.

The size of the model for K2 is as follows:

```text
1T Total Parameters
       ↓
32B Active Parameters
```

That means:

> **The total parameter reaches 1T, but each Token actually activates only about 32B parameters.**

The official paper clearly defines K2 as a Mixture-of-Experts Model.

------

#### MLA: Keep lowering KV Cache

The K2 Attention route uses MLA.

The core remains:

```text
Complete K / V
    ↓
Low-Rank Compression
    ↓
Latent KV
    ↓
Smaller. KV Cache
```

Therefore:

```text
MoBA
 │
 └─ Don't look. Block

MLA
 │
 └─ Save KV
```

While both are context-specific, the objectives of optimization differ.

------

#### Muonclip: Let Muon train in stabilization on a mega-model

K2 A more representative training innovation is:

**MuonClip**

Muon Optimizer has a high level of training in large models, token Efficacy, but as the size of the models expands, there are training stability issues such as the Attention Logit explosion.

Kimi K2 was therefore added on the basis of Muon:

**QK-Clip**

The core objective is to limit the abnormal growth of the Attention Logit caused by Query / Key.

It can be simply understood that:

```text
Muon
 │
 ├─ Token Efficiency High
 │
 └─ Large-scale training may be unstable.
          ↓
       QK-Clip
          ↓
      MuonClip
```

K2 Official report, based on Muon Clip, completed the appointment **15.5T Tokens** Pre-training and realization of Zero Los Spike.

Therefore:

> **The value of MuonClip is not a change in the model reasoning Architecure, but a solution to the super-MoE training process.**

------

#### From Foundation Model to Agency Model

K2's Post-training also has a clear bias towards Agent.

Its training includes:

```text
Large-scale Agentic Data Synthesis
              +
        Joint RL
              ↓
Real / Synthetic Environments
```

In other words, models are not just learning:

```text
Question → Answer
```

It's learning in the environment:

```text
Task
 ↓
Reasoning
 ↓
Tool Use
 ↓
Environment Feedback
 ↓
Continue
```

This is also known as K2:

**Open Agentic Intelligence**

Important reasons.

**Key papers:**

[Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534)

> **Kimi K2 can write three things down: one T MoE for large capacity, MLA for KV, Muon Clip for large-scale training stability.**

------

### 9.3.4 Kimi Linear: Moving further from Sparse Attention to Linear Attention

In October 2025, Kimi published:

**Kimi Linear**

This is a very critical shift in Kimi Attention's route.

It submits that:

**KDA(Kimi Delta Attention)**

KDA belongs to:

> **Linear / Recurrent Attention**

Instead of Sparse Attention.

------

#### Linear Attention?

MoBA / Sparse Attention

```text
History Token Existence of All
       ↓
But only a few of them.
```

That is:

> **All in. Don't look.**

Linear / Recurrent Attention takes a completely different approach:

```text
History Token
    ↓
Updates on an ongoing basis State
    ↓
Fixed Size Memory State
```

Namely:

> **Not all history KVs are saved as they are, but a compressed memory.**

So:

```text
Sparse Attention
 = All of it. Don't look at it.

Linear / Recurrent
 = I don't remember all of it.
```

------

#### KDA: further evolution of Gated DeltaNet

KDA of Kimi Linear is based on:

**Gated DeltaNet**

Up.

Gated DeltaNet:

```text
Input
  ↓
Gate
  ↓
Delta Rule
  ↓
State Update
```

And KDA further uses a more Fin-Grained Gating Mechanism to make the model more precise in its control:

```text
Which information to keep
What's the message?
Which ones? State Update
```

Therefore:

```text
Gated DeltaNet
       ↓
Finer-Grained Gating
       ↓
Kimi Delta Attention
```

Kimi Linear's paper clearly describes KDA as an extension of Gated DeltaNet.

------

#### Why not KDA, but KDA + MLA?

Linear Attention has a natural problem:

> **The compression of historical information is highly efficient, but Full Attention is still stronger for certain tasks that require accurate recollection of the original Token.**

So Kimi didn't completely abandon MLA.

It's about using:

```text
KDA
 │
 └─ Efficient long-term maintenance State
        +
MLA
 │
 └─ Accurate access complete Context
```

Finalization:

**KDA + MLA Hybrid Architecture**

It can be understood that:

```text
Long Context
      │
      ├─────────────┐
      ↓             ↓
     KDA           MLA
      │             │
  Efficient memory, accurate access.
      │             │
      └──────┬──────┘
             ↓
      Hybrid Attention
```

Kimi Linear uses Layer-wise Hybrid:

```text
KDA
KDA
KDA
MLA
 ↓
Repeat
```

The appointment:

```text
3 × KDA
+
1 × MLA
```

This design places Linear Attention in charge of most sequence modelling, while the periodic MLA Layer is used to provide a strong global Recall.

------

#### The experimental meaning of Kimi Linear

Kimi Linear paper, under the same Traying Recipe, Hybrid Architecure:

- Better than Full MLA Baseline in multiple assessments;
- KV Cache Up to around **75%**;
- Yes. **1M Context** Under the scene, Decode Throughput has reached its highest target. **6×**.

This means that the optimization of the Attention starts with:

```text
MHA
 ↓
GQA / MLA
"KV Save"
 ↓
Sparse Attention
"Don't look."
 ↓
Linear / Recurrent
"In another way."
```

Entering a new phase.

**Papers:**

[Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692)

> **Kimi Linear's most important impact: Linear Attention is no longer merely a theoretical O(N) alternative, but begins to enter Frontier LLM Architecture in the form of Hybrid.**

------

### 9.3.5 Kimi K3: Bring sequence, depth and width together

In July 2026, Kimi published:

**Kimi K3**

Official Report:

[Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653)

K3 Model scale further extended to:

```text
2.8T Total Parameters
        ↓
104B Active Parameters
```

And support:

```text
1M Context
+
Native Vision
```

K3 The official paper summed up its core Architecture Innovation as:

```text
KDA
+
Attention Residuals
+
Stable LatentMoE
```

And report the whole Scaling Efficacy up by about 2.5 x compared to K2.

------

#### Article 1: Sequence Direction - KDA

K3 continues Kimi Linear's KDA.

It is responsible for:

```text
Long Sequence
     ↓
Recurrent State
     ↓
Efficient Memory
```

That is:

> **Scaling Efficacy in the direction of Sequence Length.**

Therefore:

```text
Sequence Scaling
      ↓
     KDA
```

------

#### Article 2: Depth Directing - Actment Reports

Another problem arises when the depth of Transformer is increased:

> **How can the early Attention message continue to be transmitted efficiently after dozens or even hundreds of layers of information have changed?**

K3 Introduction:

**Attention Residuals**

The core idea is not only to let the tradition of Hidden States do the regular communication, but also to improve the transmission of the Act.

So it can be understood that:

```text
Traditional Transformer

Layer 1
 ↓
Layer 2
 ↓
Layer 3
 ↓
...
```

K3 emphasizes more:

```text
Attention Information
       │
       ├────────────┐
       ↓            ↓
    Layer N      Later Layers
```

Its objectives are:

> **Improves the flow of information on the Depth Demension.**

Therefore:

```text
Depth Scaling
     ↓
Attention Residuals
```

------

#### Article 3: Width / Capacity - Stable LatemoE

K3 is also further expanding MoE.

Size reached:

```text
2.8T Total
  ↓
104B Active
```

and owns:

```text
896 Routed Experts
```

Each Token activates it effectively **16 Routed Express**.

This route corresponds to:

```text
Width / Capacity Scaling
          ↓
   Stable LatentMoE
```

Its objectives are not only to:

```text
Experts More
```

And make sure:

```text
Routing Stability
Training Stability
Load Balance
```

Therefore, Stable LatenmoE is one of the key foundations of K3 from 1T MoE of K2 to Scale to 2.8T.

------

#### K3: Three dimensions in common, Scale

Together, these technologies understand K3 Architecure's core idea:

```text
                     Kimi K3
                        │
        ┌───────────────┼───────────────┐
        │               │               │
     Sequence          Depth          Width
        │               │               │
        ▼               ▼               ▼
       KDA        Attention Residuals Stable LatentMoE
        │               │               │
        ▼               ▼               ▼
   Long sequences of high-impact memories, trans-layered information streams, huge. MoE
```

That means:

> **K3 does not just continue to add parameters, but increases Scaling Efficacy in the same direction as Sequence, Depth, and Width.**

------

#### Native Vision + 1M Context

K3 is also adding Nature Vision Capital.

The model input capacity is thus further transformed into:

```text
Text
 +
Image
  ↓
Native Multimodal Model
```

At the same time, maintain:

```text
1M Context
```

This means that the context no longer serves only:

```text
Long Document
Long Code
```

Services may also be provided for:

```text
Multimodal Context
      +
Agent Trajectory
```

------

#### Million-token Agentic RL

K3's Post-training also further reinforced Agent.

In particular, the official report mentions:

**Million-token Agentic RL**

and adopted:

```text
Persistent Rollout State
        +
Persistent Sandbox State
```

Support for longer cycles of activity.

So the Agent route for Kimi can also be summarized as:

```text
Kimi K2
Agentic Data Synthesis
       +
Joint RL
       │
       ▼
Kimi K3
Million-token Agentic RL
       │
       ▼
Long-Horizon Agent
```

> **Here, 1M Context is not just "let the model read a longer book," but starts to serve the task trajectory of Agent for dozens, hundreds of steps and even longer.**

------

### 9.3.6 Kimi complete technical timeline

```text
2024
│
├─ Mooncake
│   ├─ KVCache-centric Serving
│   ├─ Prefill / Decode Disaggregation
│   └─ Distributed KV Cache
│
▼
2025.02
│
├─ MoBA
│   └─ Block Sparse Attention
│       "It's important. Block Look."
│
▼
2025.07
│
├─ Kimi K2
│   ├─ 1T / 32B Active
│   ├─ MoE
│   ├─ MLA
│   │   "KV Save"
│   ├─ MuonClip
│   │   "Stabilization training"
│   └─ Agentic Data + Joint RL
│
▼
2025.10
│
├─ Kimi Linear
│   ├─ KDA
│   │   "Linear / Recurrent Attention"
│   ├─ KDA + MLA
│   │   "Efficient recording + Exactly."
│   ├─ KV Cache ↓ up to 75%
│   └─ Decode Throughput ↑ up to 6× @ 1M
│
▼
2026.07
│
├─ Kimi K3
│   ├─ 2.8T / 104B Active
│   ├─ 896 Routed Experts
│   ├─ KDA
│   │   "Sequence Scaling"
│   ├─ Attention Residuals
│   │   "Depth Scaling"
│   ├─ Stable LatentMoE
│   │   "Width Scaling"
│   ├─ Native Vision
│   ├─ 1M Context
│   └─ Million-token Agentic RL
│
▼
Hybrid Attention + Multimodal + Long-Horizon Agent
```

------

### 9.3.7 Core impacts of Kimi on the evolution of large model technologies

If not, re-integrate along technical lines:

| Direction                             | Representation of technology                            | Core contributions                                            |
| -------------------------------- | ----------------------------------- | --------------------------------------------------- |
| **Sparse Attention**             | MoBA                                | Shift from Token Spark to Dynamic Block Security        |
| **KV Optimization**              | MLA                                 | Lower KV Cache through Late Compression               |
| **Linear / Recurrent Attention** | KDA                                 | Maintaining a long history efficiently with limited State                         |
| **Hybrid Attention**             | KDA + MLA / Gated MLA               | Linear Efficient Memory + Full Attention           |
| **Training Optimization**        | MuonClip                            | Increasing Mass Muon Training Stability                     |
| **MoE Scaling**                  | Stable LatentMoE                    | Continue to expand the model to 2.8T / 104B Active                 |
| **Depth Scaling**                | Attention Residuals                 | Attention Information Flow           |
| **Serving Infra**                | Mooncake                            | KVCache-centric Serving + P/D Disaggregation        |
| **Agent Training**               | Joint RL → Million-token Agentic RL | Enter Long-Horizon Age RL from Agency Post-training |
| **Multimodal**                   | Native Vision                       | Include Vision into 1M Context Frontier Model            |

The core technology route of Kimi could eventually be condensed into:

```text
                           Kimi
                            │
          ┌─────────────────┼──────────────────┐
          │                 │                  │
      Architecture        Training          Serving
          │                 │                  │
          ▼                 ▼                  ▼
         MoBA            MuonClip          Mooncake
       "Don't look."               │           KVCache-centric
          │                 │                  │
          ▼                 ▼                  ▼
         MLA          Agentic Joint RL     P/D Split
       "Save"               │
          │                 ▼
          ▼          Million-token Agentic RL
         KDA
     "Compress the memory."
          │
          ▼
   KDA + Gated MLA
   "Efficient recording + Exactly."
          │
          ▼
        Kimi K3
          │
          ├─ Attention Residuals
          ├─ Stable LatentMoE
          ├─ Native Vision
          └─ 1M Context
```

> **Kimi is the most reminiscent of two separate but well-targeted technical routes:**
>
> **The model side moves further from MoBA 's 'less looking', MLA 's 's 'missing' to KDA + MLA 's 'efficient memory + accurate search; the system side removes KV Cache, Prefil and Decode through Mooncake. To K3, these two routes ultimately serve 1M Context, Nature Multimediability and Long-Horizon Agen.**

------------------------------------------------------------------------

## 9.4 Qwen

Qwen's technological evolution can be summarized as four main lines:

| Main                     | Key technologies                                            | Core impact                                               |
| ------------------------ | --------------------------------------------------- | ------------------------------------------------------ |
| **Attention / Context**  | GQA → GDN + Gated Attention → GDN + QSA             | From KV Cache to Linear/Recurent + Sparse Hybrid |
| **MoE / Capacity**       | Dense + MoE → Ultra-Sparse MoE → N-gram Embedding   | Control the Active Parameters while continuing to expand model capacity        |
| **Training / Inference** | MTP, Muon, Scaling Law                              | Improved efficiency, stability and efficiency of training       |
| **Reasoning / Agent**    | Thinking / Non-thinking, Tool Use, Multimodal Agent | Moving from General Chat Model to Reassoning + Agency Model       |

If you look at Attention Agency, Qwen's route is clear:

```text
Qwen2
  │
  ▼
 GQA
"Share KV:Save"
  │
  ▼
Qwen3-Next
  │
  ├─ GDN
  │   "History compression fixed State"
  │
  └─ Gated Attention
      "Periodically global accurate access"
  │
  ▼
Qwen3.5 / 3.6 / 3.7 / 3.8
  │
  └─ Continuation GDN + Attention Hybrid
  │
  ▼
Qwen3.8-Flash-Next
  │
  ├─ GDN
  │   "Efficient recording"
  │
  └─ QSA
      "Exactly."
  │
  ▼
Linear / Recurrent + Sparse Hybrid
  │
  ▼
Qwen4 Architecture Preview
```

------

### 9.4.1 Qwen2: GQA, first resolve KV Cache

Qwen2 is the first important node to understand the evolution of Qwen Attention.

Qwen2 moves Attention further from traditional MHA:

**GQA(Grouped Query Attention)**

MHA:

```text
32 Q Heads
32 K Heads
32 V Heads
```

Each Query Head has its own K/ V.

GQA divides multiple Query Heads into groups sharing K / V:

```text
Multiple Q Heads
     │
     ▼
Share Group K / V
```

For example:

```text
Q1 ─┐
Q2 ─┤
Q3 ─┤──→ K1 / V1
Q4 ─┘

Q5 ─┐
Q6 ─┤
Q7 ─┤──→ K2 / V2
Q8 ─┘
```

The core issues it addresses are:

```text
KV Heads ↓
    ↓
KV Cache ↓
    ↓
Decode Memory ↓
```

So early Qwen Attention Optimization can be summarized as:

> **GQA: Share KV, so that there is little left.**

Here's what needs to be noted:

> **GQA is not the technology Qwen proposes, Qwen is the adopter.**

The significance of Qwen2 is that it integrates GQA into the Qwen Master Model structure, laying the foundation for a more radical KV / Attention Optimization.

------

### 9.4.2 Qwen2.5: Shifting emphasis from structural innovation to Data / Post-training / Long Context Scaling

Qwen2.5 Compared to Qwen2, no large-scale reconstruction like the back GDN.

The more important changes in this phase are:

```text
Pre-training Data Scaling
        +
Post-training Scaling
        +
Long Context
```

Qwen2.5 will provide high-quality Pre-training Corpus from around:

```text
7T Tokens
   ↓
18T Tokens
```

And use more than 1 million SFT data and multiple stages of Reinforcement Learning during Post-training.

This stage is therefore more appropriately understood as:

```text
Qwen2
 │
 └─ Architecture Foundation
      GQA

Qwen2.5
 │
 └─ Training Scaling
      ├─ More Data
      ├─ Better SFT
      ├─ Multi-stage RL
      └─ Long Context
```

Qwen2.5 was further developed:

**Qwen2.5-1M**

Adopted:

- Long-context Pre-training
- Progressive Pre-training
- Long Data Synthesis
- Multi-stage SFT
- Length Extrapolation
- Sparse Attention
- Chunked Prefill

and so on, expand the model to 1M.

The most important recognition here is:

> **Qwen2.5-1M has started to optimise Long Text from both Model Training and Inference Systems, instead of simply modifying the RoPE parameters.**

------

### 9.4.3 Qwen3:Thinking / Non-thinking + Dense / MoE

After entering Qwen3, Qwen's focus began to shift from traditional Construction Model to:

```text
General Capability
      +
Reasoning
      +
Efficiency
```

Two of the most obvious directions are:

### Dense + MoE

Qwen3 also provides:

```text
Dense Models
     +
MoE Models
```

In other words, it began to differentiate between size and deployment requirements.

MoE's basic idea:

```text
Token
  ↓
Router
  ↓
Part Experts
  ↓
Sparse Activation
```

The objectives continue to be:

> **Expand the Total Parameters while controlling the actual calculation of each Token.**

------

### Thinking / Non-thinking

Qwen3 Another very representative change is harmonization:

```text
Thinking Mode
      +
Non-thinking Mode
```

Thinking Mode:

```text
Question
   ↓
More Reasoning Compute
   ↓
Answer
```

Fits to complex mathematical, code and reasoning tasks.

Non-thinking Mode:

```text
Question
   ↓
Direct Response
```

More emphasis is placed on low delays.

So Qwen3 can be seen as:

> **The same Model also supports Fast Response with Reasoning Scaling.**

But the key node for a real change in Qwen's follow-up Architecure is the following:

**Qwen3-Next**

------

### 9.4.4 Qwen3-Next: From GQA to GDN + Gated Attention Hybrid

2025. **Qwen3-Next** Qwen Architecture is a very critical turn.

It no longer allows all Layer to adopt the traditional Full Attention.

It's about introducing:

**GDN(Gated DeltaNet)**

And form:

**GDN + Gated Attention Hybrid Architecture**

The basic structure can be understood as:

```text
Layer 1 → GDN
Layer 2 → GDN
Layer 3 → GDN
Layer 4 → Attention

Layer 5 → GDN
Layer 6 → GDN
Layer 7 → GDN
Layer 8 → Attention
...
```

This means that, roughly:

```text
3 × GDN
   +
1 × Global Attention
```

------

#### GDN: Not less, but a different way to remember.

Traditional:

```text
Historical Tokens
       ↓
Save KV
       ↓
Revisit if needed
```

The longer it lasts:

```text
Token ↑
  ↓
KV Cache ↑
```

GNN belongs to Linear / Recurent Architecture.

The idea is:

```text
Token 1
  ↓
State

Token 2
  ↓
Update State

Token 3
  ↓
Update State

...
```

History is being compressed:

```text
Fixed-size Recurrent State
```

Therefore:

```text
Traditional Attention
= The history. KV Keep it.

GDN
= Compressing history on a continuous basis State
```

One sentence:

> **GDN: Instead of looking at "a few" from history token, it's a different way to remember history.**

Special attention is required to:

> **GDN is not proposed by Qwen.**

Its original work is from NVIDIA Research:

[Gated Delta Networks](https://arxiv.org/abs/2412.06464)

Qwen followed up with the large-scale use of this architecture route for Frontier Model.

------

#### Full Attention?

Because Recurrent State, although efficient, has a natural problem:

> **When historical information is compressed, Recall may have less capacity than Full Attention for certain tasks that require precise access to the original Token.**

So Qwen didn't use pure GDN:

```text
Pure GDN
```

It's about using:

```text
GDN
 +
Global Attention
```

So:

```text
Long Context
     │
     ├──────────────┐
     ↓              ↓
    GDN       Global Attention
     │              │
 Efficient memory, accurate access.
     │              │
     └───────┬──────┘
             ↓
       Hybrid Attention
```

This is with Kimi Linear:

```text
KDA + MLA
```

In fact, there are very similar structural trends:

> **Linear / Recurrent is responsible for efficient recording, Full Attention is responsible for accurate searching.**

------

### 9.4.5 Ultra-Sparse MoE: Model capacity also begins to be "reduced"

Qwen3-Next further improved MoE Sparsity in addition to the Attention changes.

Representative model:

```text
Qwen3-Next-80B-A3B
```

That is:

```text
80B Total Parameters
       ↓
Approximately 3B Active Parameters
```

Compared to tradition MoE:

```text
Total Parameters ↑
But...
Active Parameters Still big.
```

Ultra-Sparse MoE stresses more:

```text
Total Parameters ↑↑
       +
Active Parameters ↓
```

The objectives are:

> **Model capacity continues to expand, but each Token actually passes through the network as little as possible.**

So you can see Qwen3-Next as two types of Spasity at the same time:

```text
Sequence Dimension
      │
      └─ GDN / Hybrid Attention

Parameter Dimension
      │
      └─ Ultra-Sparse MoE
```

One solution:

> Context's too long.

Another solution:

> Model's too big.

------

### 9.4.6 MTP: Further advancement of Decode Efficacy

Qwen3-Next was also introduced:

**MTP(Multi-Token Prediction)**

Next Token Protection:

```text
Current State
     ↓
Projections Token t+1
```

MTP:

```text
Current State
     ↓
t+1
t+2
t+3
...
```

The training will provide a wealth of Future-tokeen Production Signal.

The reasoning can be accompanied by:

```text
Speculative Decoding
```

Candidate Tokens:

```text
Draft
 ↓
Multiple Tokens
 ↓
Main Model Verify
 ↓
Accept more than one time Token
```

So this is similar to DeepSeek:

> **MTP crosses Training with Inference.**

------

### 9.4.7 Qwen3.5  ⁇  Qwen3.8: Hybrid Architecture becomes the main line

Qwen, the official post later stated:

Qwen3-Next introduced:

```text
GDN
 +
Gated Attention
```

It's not an experimental branch.

It was subsequently officially adopted:

```text
Qwen3.5
   ↓
Qwen3.6
   ↓
Qwen3.7
   ↓
Qwen3.8
```

So from the point of view of structural evolution:

```text
Qwen3-Next
```

It's like:

> **Next Generation**

Role.

This is very important for understanding Qwen 3.8-Flash-Next in 2026.

Because Qwen used the same way:

```text
Release first Next Architecture
       ↓
Community validation
       ↓
Next generation. Model Family
```

------

### 9.4.8 Qwen3.8-Flash-Next: GNN + QSA, Preview Qwen4 Architecure

On August 26, 2026, Qwen released:

**Qwen3.8-Flash-Next**

It is clearly defined by the official authorities as:

> **Qwen4 Architecture, Earthy Preview.**

It does not simply continue to add parameters, but goes from four directions at the same time:

```text
Attention
   +
Residual
   +
Embedding
   +
Optimization
```

The overall structure can be summarized as follows:

```text
Qwen3.8-Flash-Next
        │
        ├─ Attention
        │    └─ GDN + QSA
        │
        ├─ Residual
        │    └─ Gated Residual
        │
        ├─ Capacity
        │    ├─ Ultra-Sparse MoE
        │    └─ N-gram Embedding
        │
        └─ Optimization
             └─ Muon
```

------

### 9.4.9 QSA: Moving further from FullAttention to Micro-block Sparse Attention

In Qwen3-Next 's Hybrid Architecture:

```text
GDN
 +
Full / Global Attention
```

There is still a problem:

> **Global Attention is still expensive under 1M Context.**

So Qwen3.8-Flash-Next replaced the original Global Attention with:

**QSA(Qwen Sparse Attention)**

Therefore:

```text
GDN + Global Attention
          ↓
     GDN + QSA
```

------

#### QSA, what do you do?

Full Attention:

```text
Query
 ↓
1M Tokens
 ↓
Calculate All Attention
```

Token-level Sparse Attention:

```text
Query
 ↓
Indexer
 ↓
PV Token Score
 ↓
Top-K Tokens
 ↓
Attention
```

But when Context reaches 1M, it will be:

> **Indexer himself has become expensive.**

QSA therefore further adopts:

**Micro-block**

```text
1M Tokens
    ↓
_Other Organiser Micro-blocks
    ↓
Compressed Lightweight Indexer
    ↓
Block-level Importance
    ↓
Relevant Regions
    ↓
Sparse Attention
```

It can be understood that:

```text
Let's find the area first.
      ↓
Exact. Attention
```

Qwen, official, summed up this idea:

> **Retrieve Coarsely, Attend Precisely**

Therefore:

```text
DSA
 │
 └─ Token-level Retrieval

QSA
 │
 └─ Micro-block Retrieval
```

The core objectives are not only to:

```text
Attention Don't count.
```

It also includes:

```text
Indexer I'm not counting.
```

------

### 9.4.10 GNN + QSA: Efficient Note + Accurate Search

And that's one of the best things to remember about Qwen 3.8-Flash-Next.

GDN:

```text
Historical Context
       ↓
Fixed-size State
       ↓
Compressed Memory
```

Responsible for:

> **Efficient recording.**

QSA:

```text
Long Context
     ↓
Micro-block Indexer
     ↓
Relevant Context
```

Responsible for:

> **Just find out exactly.**

Together:

```text
                 Long Context
                      │
            ┌─────────┴─────────┐
            ↓                   ↓
           GDN                 QSA
            │                   │
       Compress History State       It's important. Context
            │                   │
          Efficiently. I'll find it.
            │                   │
            └─────────┬─────────┘
                      ↓
              Hybrid Attention
```

One sentence:

> **GNN for "Record", QSA for "Find."**

This and what we have seen before:

```text
Kimi:KDA + MLA
GLM :Linear + Sparse
Qwen:GDN + QSA
```

In essence, they point to the same Frontier Architecture trend:

> **Linear / Recurrent + Sparse / Global Attention Hybrid.**

------

### 9.4.11 Gated Resicual: Optimizing not only the sequence, but also the depth direction

The second important change for Qwen3.8-Flash-Next is:

**Gated Residual(GR)**

Traditionsformer:

```text
Layer 1
  ↓
Residual Stream
  ↓
Layer 2
  ↓
Residual Stream
  ↓
Layer 3
```

All Layer basically continues to read and write a Residual Stream.

As the model gets deeper:

> Early and important Feature may be constantly mixed with new information and diluted.

Gated Resicual expands the original Resicual Stream to:

```text
Residual
   │
   ├─ Branch 1
   ├─ Branch 2
   ├─ Branch 3
   └─ Branch 4
```

And by Dynamic Gate, it was decided:

```text
From what? Branch How much do you read?
        +
Which way? Branch How much?
```

It therefore optimizes:

> **Cross-layer Information Flow**

Instead of Attention per se.

This can be understood in the same larger technical context as the GM's mHC and Kimi's Attention Reports:

```text
Sequence Scaling
    ↓
Attention Optimization

Depth Scaling
    ↓
Cross-layer / Residual Optimization
```

------

### 9.4.12 N-gram Embeding: Expansion at low cost

Qwen3.8-Flash-Next, another very special technology:

**N-gram Embedding**

Token Embeding:

```text
Token
 ↓
Embedding Table
 ↓
Vector
```

N-gram Embeding will further use local Token Patterson:

```text
Token t-2
Token t-1
Token t
   ↓
N-gram Pattern
   ↓
Embedding Lookup
```

It essentially provides one:

> **Local Pattern Memory**

Qwen3.8-Flash-Next:

```text
Main Model
125B Parameters

       +

N-gram Embedding
51B Parameters
```

But because N-gram Embeding is mainly through:

```text
Lookup
```

Access, not every Token executes huge Martrix Multiplication, so it can:

> **Increase model capacity at lower additional cost.**

And these Embeding Parameters can:

```text
Host Memory
    ↓
Async Prefetch
    ↓
GPU
```

No need to be all permanently posted to GPU.

Therefore:

```text
More Capacity
      ≠
Increase in parity FLOPs
```

This represents another concept of Capability Scaling.

------

### 9.4.13 Muon: Architecure and Optimizer

Qwen3.8-Flash-Next also officially adopted:

**Muon Optimizer**

But it's not just replacing Adam W with Muon.

Qwen divides according to different Parameter types:

| Parameter Type                                       | Optimizer |
| ---------------------------------------------- | --------- |
| Attention / GDN / MoE Express 2D | **Muon**  |
| Embedding                                      | **AdamW** |
| MoE Router                                     | **AdamW** |
| Gated Residual Low-rank Parameters             | **AdamW** |

And for the new:

```text
Architecture
    +
Optimizer
```

Renumbering Scaling Law.

This means that the model is moving further from:

```text
Architecture Design
        +
Fixed Optimizer
```

Direction:

```text
Architecture
      ↕
Optimizer
      ↕
Scaling Law
```

That is:

> **Architecture / Optimization Co-design**

------

### 9.4.14 Qwen3.8-Flash-Next:125B Main / 6B Active

The parameter structure of Qwen3.8-Flash-Next also reflects Ultra-Sparse Scaling:

```text
Main Model
125B
 │
 └─ 6B Active / Token

+

N-gram Embedding
51B
```

That means:

```text
Large Capacity
     +
Very Low Active Parameters
     +
Lookup-based Extra Memory
```

The model also supports:

```text
262,144 Native Context
          ↓
        YaRN
          ↓
1,000,000 Tokens
```

So it finally combines several technical directions:

```text
Qwen3.8-Flash-Next
         │
         ├─ GDN
         │   "History compression"
         │
         ├─ QSA
         │   "Rare Search"
         │
         ├─ Gated Residual
         │   "Depth flow"
         │
         ├─ Ultra-Sparse MoE
         │   "Rare arguments"
         │
         ├─ N-gram Embedding
         │   "Low cost expansion"
         │
         ├─ Muon
         │   "Optimization Scaling"
         │
         └─ MTP
             "Decode Acceleration"
```

------

### 9.4.15 Qwen complete technical timeline

```text
2024
│
├─ Qwen2
│   └─ GQA
│       "Share KV:Save"
│
▼
2024
│
├─ Qwen2.5
│   ├─ 18T Pre-training Tokens
│   ├─ SFT + Multi-stage RL
│   └─ Long Context
│
▼
2025
│
├─ Qwen2.5-1M
│   ├─ Long-context Training
│   ├─ Sparse Attention
│   ├─ Chunked Prefill
│   └─ 1M Context
│
▼
2025
│
├─ Qwen3
│   ├─ Dense + MoE
│   ├─ Thinking
│   └─ Non-thinking
│
▼
2025.09
│
├─ Qwen3-Next
│   ├─ GDN
│   ├─ Gated Attention
│   ├─ Hybrid Architecture
│   ├─ Ultra-Sparse MoE
│   └─ MTP
│
▼
2026
│
├─ Qwen3.5
├─ Qwen3.6
├─ Qwen3.7
├─ Qwen3.8
│   └─ Continuation GDN + Attention Hybrid
│
▼
2026.08.26
│
├─ Qwen3.8-Flash-Next
│   │
│   ├─ GDN
│   │   "History compression fixed State"
│   │
│   ├─ QSA
│   │   "Micro-block Sparse Retrieval"
│   │
│   ├─ Gated Residual
│   │   "Cross-layer Information Flow"
│   │
│   ├─ N-gram Embedding
│   │   "Low cost Capacity Scaling"
│   │
│   ├─ Ultra-Sparse MoE
│   │
│   ├─ Muon
│   │   "Optimization Scaling"
│   │
│   ├─ MTP
│   │
│   └─ 262K Native → 1M YaRN
│
▼
Qwen4 Architecture Preview
```

------

### 9.4.16 Qwen ' s Core Impact on the Evolution of Large Model Technology

If not modelled on the model version, it is recast by technical contribution:

| Direction                             | Representation of technology                               | Core contributions                                                     |
| -------------------------------- | -------------------------------------- | ------------------------------------------------------------ |
| **KV Optimization**              | GQA                                    | Lower KV Cache by sharing KV Heads                              |
| **Linear / Recurrent Attention** | GDN                                    | Compress history continuously to fixed sizeRecurrent State                     |
| **Hybrid Attention**             | GDN + Gated Attention                  | Linear Efficient Memory + Global Attention                  |
| **Sparse Attention**             | QSA                                    | Micro-block Sparse Retrieval, while reducing Attention and Indexer costs |
| **Next-generation Hybrid**       | GDN + QSA                              | Enter Linear + Dense Hybrid         |
| **MoE Scaling**                  | Ultra-Sparse MoE                       | Expand Total Parameters while keeping Active Parameters very low        |
| **Capacity Scaling**             | N-gram Embedding                       | Expand model capacity with the Lookup Memoory at lower FLOPS                   |
| **Depth Scaling**                | Gated Residual                         | Improving Deep Web Cross-layer Information Flow                    |
| **Training Optimization**        | Muon                                   | Joint Architecure / Optimizer / Scaling Law Optimization              |
| **Decode Optimization**          | MTP                                    | Increase efficiency of Multi-tokeen Production and Spéculative Decoding     |
| **Long Context**                 | YaRN + Hybrid Architecture             | 262K NativeContext further extended to 1M                          |
| **Reasoning / Agent**            | Thinking + Tool Use + Multimodal Agent | Further access from Chat Model            |

You can eventually compress the structure of Qwen into:

```text
                         Qwen
                           │
          ┌────────────────┼────────────────┐
          │                │                │
      Attention         Capacity        Training
          │                │                │
          ▼                ▼                ▼
         GQA              MoE              MTP
       "Save"              │                │
          │                ▼                ▼
          ▼          Ultra-Sparse MoE      Muon
         GDN               │                │
     "Compress the memory."             ▼                ▼
          │          N-gram Embedding   Scaling Law
          ▼
 GDN + Gated Attention
"Efficient recording + Accurate access"
          │
          ▼
      GDN + QSA
"Efficient recording + Exactly."
          │
          ├─ Gated Residual
          ├─ 262K → 1M Context
          └─ Multimodal / Agent
          │
          ▼
 Qwen4 Architecture Preview
```

> **Qwen's most memorable technology mainline is the three-tier leap of Attention Architecture:**
>
> **GQA first solves how KV is missing; GDN solves how history can be written efficiently without relying on complete KV; and QSA finally solves "How can all Context find important information when accurate access is required"?**
>
> This led to the formation of:
>
> **GQA → GDN + Gated Attention → GDN + QSA**
>
> From **KV Optimization → Linear/Recurrent Hybrid → Linear + Sparse Hybrid**.

------------------------------------------------------------------------

## 9.5 As at 2026-08: 4 technical routes

| Vendor         | Attention / Context            | MoE / Capacity   | Training / Reasoning    | It's worth remembering.                              |
|--------------|--------------------------------|------------------|-------------------------|-----------------------------------------|
| **DeepSeek** | MLA, DSA                       | DeepSeekMoE      | FP8, MTP, GRPO, R1      | **Scale + Resson RL**         |
| **GLM**      | DSA, IndexShare, Sparse+Linear | MoE              | Long-Horizon / Async RL | **Sparse Index Optimization + Agent Training**  |
| **Kimi**     | MoBA, MLA, KDA+Gated MLA       | Stable LatentMoE | MuonClip / Agentic RL   | **Hybrid Attention + Mooncake Serving** |
| **Qwen**     | GQA, GDN, QSA                  | Ultra-Sparse MoE | MTP, Muon, Reasoning    | **Linear + Sparse Hybrid**              |

### 2024-2026 Head model

> Here's what I'm saying.**Trends in the structure of head models**, not the strict inventive timeline of Attention academic technology.

``` text
KV Optimization
GQA / MLA
    ↓
Dynamic Sparse
DSA / MoBA / QSA
    ↓
Linear / Recurrent
GDN / KDA
    ↓
Hybrid Attention
    ├─ Kimi:KDA + Gated MLA
    ├─ Qwen:GDN + QSA
    └─ GLM :Sparse + Linear
```

The core contradiction is:

``` text
Context It's getting longer.
      │
      ├─ KV We can't grow indefinitely.
      ├─ Attention I can't keep it. O(N²)
      └─ Exact Recall It's not gonna drop significantly.
              │
              ▼
        Hybrid Attention
       Efficient recording + Exactly.
```

# X. Concluding remarks

The entire technical route can be condensed into one sentence:

> **In order to become the "brain" of Agent, large models must learn first, then think and look far; they must be able to move in real systems, eventually with stable tools to mobilize, and be organized by Agent Runtime to act on a continuous basis.**

``` text
I'll learn. → Thinking. → Look away. → I understand. → I can run. → Callable → Agent
```

In which Training / Inference is no longer a fragmented chapter, it is two realization perspectives that cut across the evolution of capabilities. This relationship is particularly evident in the context: the model side is responsible for "seeing far" and the reasoning side is responsible for making the longer Context "sustainable, fast-calculating, and carrying".
