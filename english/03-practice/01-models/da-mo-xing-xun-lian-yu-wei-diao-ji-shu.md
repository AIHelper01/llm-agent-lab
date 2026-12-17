<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%BE%AE%E8%B0%83%E6%8A%80%E6%9C%AF.md -->

# Training and fine-tuning

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E8%AE%AD%E7%BB%83%E4%B8%8E%E5%BE%AE%E8%B0%83%E6%8A%80%E6%9C%AF.md)

Pretraining learns patterns from a large collection of data. Fine-tuning uses examples to change how a model handles a task. Keep some examples aside to test the result.

**Discuss**  How would you check that the model can handle a new example?

---

Large Model Training Layer - Large Model Training Process-wide Framework

A process-wide framework for large model training is a foundational capability to build a model first through pre-training and supervision of fine-tuning, and then to achieve a systematic engineering of matching critical values through enhanced learning through human feedback.

![img](C:\Users\will\Downloads\assets\c23a974bedc1daa07eff1b2c92ec1636.png)

Large model training floor — large model training phase resource consumption

The bulk of the resources consumed during the training phase of the large models is concentrated in the pre-training phase, requiring tens of thousands to tens of thousands of GPU parallel calculations, processing hundreds of billions of class to trillion class Token data, and hours to months, representing 90 to 99 per cent of total computing consumption.

![img](C:\Users\will\Downloads\assets\b7ca56fd3453a965e0f1c45ff93645b3.png)

Large model training requires big computing, storage and data resources, with pre-training often consuming 90-99 per cent of total capacity and the vast majority of time: thousands or tens of thousands of GPSs continue to complete basic parameter learning for weeks to months by downloading and processing a number of TB-level text materials; and fine-tuning phases, which require only a small gradient update and labelling assessment on existing models, consume only 1-10 per cent of capacity and are typically reduced to a few days or a week.

In the case of GPT-3, for example, it spent approximately 34 days on 6,000 A100 GPUs to complete pre-training, while the follow-up fine-tuning phase took another 8 days for a total of 42 days, while the LaMA series was more representative: LLAMA-1 trained 1,1.4 trillion Tokens on approximately 2,028 GPUs for 90 days, and LaMA-2 completed 2 trillion Tokens pre-trainings within 42 days, LLAMA-3 used about 16,384 H100 GPUs trained 15 trillion Tokens within 54 days.

Large model reasoning layer - Large model reasoning phase process framework

The process of large model reasoning is to input text into a vector first by word and embedded layer map, to increase performance by multi-layer Transformer self-directional calculation and combination of KV caches, and then to generate a complete text at the vocabulary probability output layer and to collage it through reprocessing.

![img](C:\Users\will\Downloads\assets\b72375da0306fad31bc4dddbd06266fd.png)

Large model reasoning layer - Main parameters for the large model reasoning phase

Large model reasoning and reprocessing techniques regulate output probability distribution through temperature sampling, Top-k/Top-p cropping and greed, in order to achieve the optimal balance between generating diversity, semantic consistency and output stability.

![img](C:\Users\will\Downloads\assets\48541489569e362159ce231dc41fcf37.png)

Large model reasoning layer - Core phase of large model reasoning

Large model reasoning has been divided into parallel Prefill and incremental Decode phases, depending on the parallel and bulk intermingling of the model, and KV cache and attention optimization, which have resulted in efficient and low-delayed reasoning lines.

![img](C:\Users\will\Downloads\assets\7810897f5bfe501b9e5c8d5f12735a5d.png)

Prefil and Decode are two core stages of the large model reasoning phase, which handles all input token in parallel, calculates and constructs the KV cache through multiple layers of Transformer, fully understanding the context in the form of "quick reading"; and Decode, which produces output by token by self-regression, with only incremental reasoning and pre-depositing, with answers similar to "text-by-text".

Based on the two-stage resource and computational characteristics, an optimisation strategy needs to be developed: for the Prefill phase, GPU computing throughput should be strengthened — increasing parallelity through bulk consolidation of multiple requests and using a model to cut Transformer layers to multiple GPUs in parallel; for the Decode phase, emphasis should be placed on memory and delay optimization — using KV caches to avoid double counting and introducing skills such as Flash Attention, multi-checking, etc. to reduce memory bandwidth occupancy and accelerate serial reasoning.

Large model reasoning layer - Large model reasoning PD separation technique

PD separation is a strategy for prefilling the one-time context with a token-by-token line decode, achieving the precision and efficient use of GPU algorithms, significantly reducing response delays and increasing overall reasoning throughput rates.

![img](C:\Users\will\Downloads\assets\82fa1dcfb6ff25e69e059cae284ed600.png)

The traditional reasoning process, which integrated the Prefilt phase with the Deode phase, resulted in Decode not being able to take advantage of the GPU ' s parallel computing capacity, which took more than 99 per cent of the total reasoning time, causing a very high delay in response and a significant waste of mass computing resources during the generation process.

The PD separation strategy, which decomposes Prefilill and Decode, allows for the optimal deployment of the two phases: Prefilill may request bulk consolidation and maximize the simultaneous consumption of the GPU, significantly reducing the first response time (TTFT); Decode, depending on KV cache, memory bandwidth optimization, and dedicated streaming lines, significantly increases the subsequent generation rate (TPOT). This separation not only significantly increases overall reasoning and resource utilization, but also provides a solid basis for independent phased optimization and system-level smart movement.




# Large model training and fine-tuning technology evolution

> This paper focuses on three main lines:
>
> 1. **How did the model work out?**——Pre-training, SFT, Human Feedback, RLHF/PPO, DPO.
> 2. **How do you fine-tune the model?**— Full Fine-Tunning, PEFT, common PEFT methodology, with emphasis on LoRA.
> 3. **How can a big model work?**- Focus on Megatron-LM and DeepSpeed, understanding modern mass distribution training structures.
>
> The three lines answer different questions:**Training Parameter**Answer: "What training phases, data used and objectives optimized for the model";**Moderate**Answer: "What parameters are involved in updating after entering the fine-tuning phase";**Training framework/system**Answer: "How to split the computation and training state of the super-large model and train efficiently in GPU clusters".

------------------------------------------------------------------------

## Corporate framework

```text
                              Large model training
                                  │
          ┌───────────────────────┼────────────────────────┐
          ▼                       ▼                        ▼
 ① How do you train a model?      ② How can models be fine-tuned?       ③ How can a big model work?
   Training Pipeline          Fine-tuning           Training Framework
          │                       │                        │
          ▼                       ▼                 ┌──────┴──────┐
    Pre-training          Full Fine-tuning          ▼             ▼
          │                       │            Megatron-LM     DeepSpeed
          ▼                       ▼                 │             │
     Base Model                  PEFT          TP / PP / DP      ZeRO
          │                       │             CP / EP       Stage 1/2/3
          ▼                       ▼
         SFT               Common PEFT Methodology
          │                       │
          ▼                       ▼
 Preference Alignment           LoRA
      /          \
     ▼            ▼
 RLHF / PPO      DPO
```



------------------------------------------------------------------------

## Part One: How did the model work out?

The classic training process for modern large language models can be summarized as follows:

``` text
Large-scale Unmarked Text
      │
      ▼
① Pre-training
      │
      ▼
  Base Model
      │
      ▼
② SFT
Supervised Fine-Tuning
      │
      ▼
Instruction Model
      │
      ▼
③ Preference Alignment
      │
   ┌──┴───────────────┐
   ▼                  ▼
RLHF / PPO           DPO
   │                  │
   └────────┬─────────┘
            ▼
   Chat / Assistant Model
```

The process was not presented in a single paper, but was developed in the form of a process of generating pre-training, human feedback learning, fine-tuning of instructions and optimization of preferences.

### 1. Pre-training: training first for generic Base Model

Pre-training aims to train generic Base Model first using large-scale unmarked text. For modern Decoder-only LLM, the most typical training goal is to train a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who is a person who does not have the right to be a person. **Next Token Prediction**.

The following is the representative starting point of the GPT-1 production pre-training route.

#### Representative paper: GPT-1

**Improving Language Understanding by Generative Pre-Training(2018)**

-   Papers:https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf
-   OpenAI technical presentation:https://openai.com/index/language-unsupervised/

GPT-1 combines Transformer with the production of pre-training to form a two-stage, far-reaching route:

``` text
Mass Unmarked Text
      ↓
Generative Pre-training
      ↓
Pre-trained Model
      ↓
Supervised Fine-tuning
      ↓
Downstream Tasks
```

Its core ideas are:**A large number of unmarked textual learning skills are used to learn universal language skills, followed by the use of marked data for mission adaptation.**

For modern Decoder-only LLM, Pre-training's most typical training objective **Next Token Prediction**.

#### GPT-1: A two-stage starting point for creating a modern LLM with generating pre-training

##### Source

- Alec Radford, Karthik Narasimhan, Tim Salimans, Ilya Sutskever,*Improving Language Understanding by Generative Pre-Training*(2018):[Articles PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
- OpenAI,*Improving language understanding with unsupervised learning*(2018-06-11):[Technical presentation](https://openai.com/index/language-unsupervised/)

> **Models:** GPT-1   **Modeler:** OpenAI   **Title of paper:** Improving Language Understanding by Generative Pre-Training   **Author:** Alec Radford, Karthik Narasimhan, Tim Salimans, Ilya Sutskever,2018   **Published:** 11 June 2018   **Original language:** [Articles PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)｜[OpenAI Technical Introduction](https://openai.com/index/language-unsupervised/)

##### Core views

GPT-1 combines Transformer with the pre-training of the production language model, establishing a two-stage, far-reaching route:

```text
Mass Unmarked Text
      ↓
Generative Pre-training
      ↓
Pre-trained Model
      ↓
Supervised Fine-tuning
      ↓
Downstream Tasks
```

Its core ideas are:**A large number of unmarked texts are used to learn universal language skills, followed by a small amount of marked data for specific tasks.** This changed the dominant approach of the time of "the training of a dedicated model from scratch for each NLP mission": the same pre-trained Transformer backbone could be moved to different tasks such as text content, question and answer, semantic similarities, classification and common sense reasoning.

###### 1. The essence of generating pre-training is the Next Token Predation

GPT-1 trains a Transformer Decoder from left to right on unmarked text. Token, the model maximizes the probability of the next token condition:

$$
\mathcal{L}_1(U)=\sum_i \log P(u_i\mid u_{i-k},\ldots,u_{i-1};\Theta)
$$

That's the most typical of Decoder-only LLM today. **Next Token Production (Next Token Forecast)** Target. The training signal does not come from manual labels, but directly from the original text itself: each location in the text provides a learning assignment to "pregnify the current location according to the previous context".

Thus, pre-training does not allow models to recite fixed questions and answers, but forces them to learn the grammatics, syntaxes, semantics, long distance dependence, and part of world knowledge in the prediction process. GPT-1 uses layers of Transformer Decoder, masked multi-head self-attraction, location embedded and token embedded; "masked" ensures that the current position does not see the future token, thereby maintaining the causal direction of the return prediction.

###### 2. Modifiably transform the universal language model into a mission model

On a downstream task, GPT-1 will send input into the pre-training model to take the final Transformer block representation and add a small linear output layer to classify it:

$$
P(y\mid x_1,\ldots,x_m)=\operatorname{softmax}(h_m^lW_y)
$$

Pre-training parameters are fine-tuned to the labeling data in conjunction with the output layer. The paper also found that the inclusion of language model objectives as support elements in the fine-tuning has helped to broaden and accelerate the reduction; however, the core migration mechanism remains "self-return pre-training before adjusting with surveillance signals".

![Figure 1: Transformer backbone and task fine-tuned input](C:\Users\will\Downloads\assets\OpenAI-GPT-1-2018-v3.0-figure-1.png)

*Figure 1: Transformer Decoder used for GPT-1 on the left side and the language model/task classification target; right side to the right to translate classification, text content, similarity and multi-choices into a token sequence followed by the same pre-training model and linear output layer:[Paper Page 4](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf#page=4).*

The most critical design in the figure is not to re-create a network for each task, but to re-establish a network for each task. **Input translation (input redraft)**: For example, the term " premise + separator + assumptions " is used in a continuous sequenced processing text; the term " context + question + candidate answer " is sent to the same model for multi-selection tasks. This way, the difference between tasks is mainly in the input format and a light output, which is consistent with the pre-trained backbone.

###### The historical significance of GPT-1: Verifying that "the better the training, the better the migration"

OpenAI ' s technical presentation states that the model is trained in large text as an unsupervised training signal, and fine-tuned on smaller monitoring data sets. The paper reports that 9 of the 12 tasks studied updated the results at that time; of these, the absolute increases of Stores Cloze Test, RACE and MultiNLI were 8.9 percentage points, 5.7 and 1.5 percentage points, respectively.

This led to the first systematic validation of a judgement that later became the main line of the large model:**As long as the pre-trained language model acquires greater text modelling capacity, the same core model can improve multiple types of downstream capacity through a small mission adaptation.** OpenAI also observed at the time that the language model upgrade was more relevant to downstream mission upgrades.

###### GPT-1 is not the same as today's LLM for "advocacy with pre-training only"

The GPT-1 training paradigm is consistent with modern Decoder-only LLM ' s pre-training objectives, but its use remains focused on oversight tasks: the size of the the thesis model, the size of the data and the length of the context are much smaller than the subsequent GPT series; it uses BooksCorpus about 7,000 books, and official notes about eight P600 GPUs for one month.

Therefore, GPT-1 results cannot be directly equated with contemporary ChatGPT, command fine-tuning, or RLHF capabilities. It lays out a more basic route: using self-regressive modelling to obtain generic signs from unannotated text, and then to migrate them to specific tasks.

##### Proceeds

- **Breaking the labeled data bottleneck**: Unmarked text far exceeds high-quality task labels; pre-training allows limited labelling to be used more for "adaptation", rather than learning languages from zero.
- **Harmonize multi-class NLP tasks**: The same Transformer backbone covers classification, insulation, similarities, reading understanding and common sense reasoning by input rewrite and minor output layer adjustments.
- **Pre-training targets for Decoder-only LLM**: The goal of the GPT-1 left-to-right language model is what the modern self-regression model used to say: Next Token Production.
- **Open a scalable capability course.**GPT-1 has indicated that there is room for increasing data and computing; the subsequent GPT series extends this approach to larger models, data and more extensive post-training methods.

One sentence:**GPT-1 proves that a Transformer can learn universal language skills first from unannotated texts and then micro-service a variety of tasks with supervised fine-tuning -- this is a key starting point for a modern generation of large model routes.**

------------------------------------------------------------------------

### 2. Post-training:SFT → Human Preference → Reward Model → RLHF/PPO

Pre-training will also need to further translate the generic text generation capability into command compliance and preferences through Post-training. InstractGPT is representative of this classic route.

#### Representative paper: InstractGPT

**Training Language Models to Follow Instructions with Human
Feedback(2022)**

-   Papers:https://arxiv.org/abs/2203.02155
-   Official presentation by OpenAI:https://openai.com/index/instruction-following/

InstractGPT, phase I collects manual data and uses these examples to provide supervisory fine-tuning of GPT-3 pre-training.

> **SFT: Through high quality"Instructions -- Answer"Data, so that Base Model learns how to answer the instructions and expectations.**


#### Source

- Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, *Training Language Models to Follow Interventions with Human Feedback* (2022):[arXiv](https://arxiv.org/abs/2203.02155)｜[PDF](https://arxiv.org/pdf/2203.02155)
- OpenAI,*Aligning language models to follow instructions*(2022-01-27):[Official introduction](https://openai.com/index/instruction-following/)

> **Models:** InstructGPT  **Modeler:** OpenAI  **Thesis id:** arXiv:2203.02155  **Title of paper:** Training Language Models to Follow Instructions with Human Feedback  **Author:** Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, etc., 2022  **Published:** 4 March 2022 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/2203.02155)｜[PDF](https://arxiv.org/pdf/2203.02155)

#### Core views

One of the most influential contributions of the InstractGPT is to systematize post-training of large language models into a clear streaming line:**SFT provides a demonstration, the Human Preference definition is of relative quality, Reward Mode will favour an incentive, and RLHF/PPO optimizes the incentive back-generation strategy.**

```text
Pre-trained LLM
      ↓
Step 1:SFT(Training data:Human Demonstrations)
      ↓
SFT Model
      ↓
Step 2:Reward Model(Training data:Human Rankings)
      ↓
Step 3:RLHF / PPO
      ↓
Aligned Model(InstructGPT)
```

Here, a distinction must be made between "steps" and "data": Human Developments are Step 1 inputs, not after SFT; Human Rankings is also Step 2 training for Reward Model. This organizational approach breaks down "how to answer" to "how to make the model stabilize and favour better" into three independently improved links.

##### SFT: Establish a starting point for behaviour with a high-quality instruction - an answer to an example

The first stage is for the labeler to write the expected answer to the prompt, and then use these demonstrations to fine-tune the pre-training GPT-3 supervision.

> **SFT: Allow Base Model to learn how to respond to instructions and expectations through high-quality "directive-response" data.**

SFT solves the question of how the model should begin to answer. Pre-training models are good at predicting the next token, but do not necessarily follow user instructions automatically; model data allow it to move from generic text renewal to an initial strategy that is more in line with mission intent. It is also a reliable starting point for subsequent sample candidates' responses, collection of preferences and intensive learning.

##### 2. Human Preference  ⁇  Reward Model: Translating subjective judgement into an optimisation signal

The second stage is for multiple model outputs from the same prompt sample, which are sorted by the labeler. Sorting does not require a person to write the only standard answer, but rather to answer directly "what is better among these specific candidates".

Reward Model(RM) learns as \((prompt, answer)\(r\): answers that are preferred by humans should be given higher points. A manual sorting is converted to a incentive function that allows a mass assessment of new outputs.

##### 3. RLHF / PPO: Update policy using RM incentives

Phase 3 allows SFT policy to generate answers for the new prompt, RM to score, and to use PPO to update policy to make it more likely to produce high-reward answers. The original Figure 2 of the paper completes the visualization of the three-part tube lines:

![Figure 2: SFT, Preference Sorting/RM and PPO after three stages of training](C:\Users\will\Downloads\assets\arXiv-2203.02155-v6.0-figure-2.png)

*Figure 2 (discussion 3 p.): Training SFT on the left side by demonstrations; ranking multiple candidates, training RMs in the middle by the labeler; updating PPO strategies with an award of RMs on the right side. Source:[PDF, page 3](https://arxiv.org/pdf/2203.02155#page=3).*

That's what happens when it's often summed up. `SFT → Human Preference → Reward Model → RLHF/PPO` The classic LLM Post-training Pipeline. It does not allow models to acquire new knowledge in a vacuum; it is, more precisely, to channel pre-trained competencies into behaviour that is more easily triggered by users and more in line with the labeled preferences.

#### Proceeds

- **"Speaks more, and does as you are asked":** SFT defines the desired output pattern, prefers data to further express targets that are difficult to paint with a single automatic indicator.
- **To scale up expensive human judgments:** With only a small number of candidates, RM can provide incentives for a large number of new outputs, and the PPO returns this preference to model parameters.
- **A reusable post-training division of labour has been established:** SFT, preferred data, RM and RL each have different responsibilities, and follow-up systems can replace data, reward modelling or optimize algorithms separately.
- **The paper ' s assessment has brought about a clear preference for:** The labeler prefers the InstruitGPT output for 1.3B parameters instead of 175B GPT-3; this is the result of the particular hint distribution and label preference of the paper, which does not mean that the size of the parameter is no longer important.
- **Retain key borders:** RM has learned that the preferences of a particular group of labelers and their guidance cannot automatically be equated with universal human values; RLHF may also produce performance retreats for certain generic NLP missions, and the paper mitigates the problem with PPO-ptx.

One sentence:**InstractGPT links the SFT-provided "expected practices", the "relatively good and bad" given by human ranking, the "calculated rewards" created by Reward Model to the "tactical optimization" of the PPO to the classic lines of the modern big model Post-training.**
------------------------------------------------------------------------

### 3. DPO: Direct preference optimization

#### Representational papers

**Direct Preference Optimization: Your Language Model is Secretly a Reward Model(2023)**

Papers:https://arxiv.org/abs/2305.18290

Classic RLHF:

``` text
SFT Model
    ↓
Preference Data
    ↓
Reward Model
    ↓
PPO
    ↓
Aligned Model
```

DPO:

``` text
SFT Model
    ↓
Chosen / Rejected
Preference Pairs
    ↓
DPO
    ↓
Aligned Model
```


#### Source

- Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning, Chelsea Finn,*Direct Preference Optimization: Your Language Model is Secretly a Reward Model*(NeurIPS 2023):[arXiv](https://arxiv.org/abs/2305.18290)｜[PDF](https://arxiv.org/pdf/2305.18290)

> **Thesis id:** arXiv:2305.18290  **Title of paper:** Direct Preference Optimization: Your Language Model is Secretly a Reward Model  **Author:** Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning, Chelsea Finn,2023  **Published:** 29 May 2023 (arXiv initial submission)  **Original language:** [arXiv](https://arxiv.org/abs/2305.18290)｜[PDF](https://arxiv.org/pdf/2305.18290)

#### Core views

The DPO answered a very practical question:**If there's a "chosen better than reprojected" preference, do you have to train an independent Reward Model and then use PPO for intensive learning?** The answer to the paper is: Not necessarily. The DPO translates the classic RLHF 'reward model + RL' heavy parameters into a loss of classification for the language model strategy itself, and direct learning preference.

```text
Classic RLHF
SFT Model → Preference Data → Reward Model → PPO → Aligned Model

DPO
SFT Model + (prompt, chosen, rejected) → DPO loss → Aligned Model
```

##### 1. The change is not about data preference, but about optimizing the path

RLHF and DPO both require human (or other) preferences: given prompt (x\), with the selected answer (y_w\) and rejected answer (y_l\). The difference is:

- **Classic RLHF:** Use preference for training visible RM; then optimise policy in the enhanced learning cycle of sample-scoring-PPO.
- **DPO:** Do not save or train a RM alone, nor do you run a PPO; make the current policy relative reference model more biased \\ (y_w\), more remote \\ (y_l\).

Therefore, the DPO is not "not needing human preferences" but**No longer need to compress preferences into an independent reward network, then maximize them through online RLs.**.

![Figure 1: Classic RLHF versus original DPO pipe](C:\Users\will\Downloads\assets\arXiv-2305.18290-v2.0-figure-1.png)

*Figure 1 (page 2 of the paper): RLHF, on the left, first trained Reward Model with reference data, then repeated sampling to reward training LM policy; and right, DPO, directly from reference data, optimize the final LM through maximood. Source:[PDF, p. 2](https://arxiv.org/pdf/2305.18290#page=2).*

##### What does "Language Model is carefully a Reward Model" mean?

The classic KL binds RLHF 's best strategy to the reward. The DPO translates this relationship as: \ (\pi_)\tHeta\) relative to reference policy \\pi_{ref}) logarithmic probability ratio, which corresponds to one**Invisible reward.**. Under the Bradley-Terry preference model, partition functions are offset by a pair difference, so the policy loss can be written directly:

$$
\mathcal{L}_{\mathrm{DPO}}
=-\mathbb{E}_{(x,y_w,y_l)}\left[\log\sigma\!\left(\beta\left(
\log\frac{\pi_\theta(y_w\mid x)}{\pi_{ref}(y_w\mid x)}
-\log\frac{\pi_\theta(y_l\mid x)}{\pi_{ref}(y_l\mid x)}
\right)\right)\right]
$$

Intuitively, the DPO is doing two things at the same time: increasing the probability of the chosen relative reference model and reducing the probability of the reprojected relative reference model. \\(beta\) Control preferences optimized; \\(pi_){ref}\ ) Usually a frozen SFT model, acting as an anchor point for "do not deviate from the distribution of original capabilities too far".

##### 3. Why is the DPO usually easier to train?

PPO-RLHF needs to maintain independent RMs, repeat samples from the current policy, and deal with incentive scales, KL coefficients, and RL stability. The DPO turns training into generic reverse transmission on offline reference pairs: there is no olicy rollout training ring, and there is no need for a visible reward model training phase.

This does not mean that the DPO has given up the original alignment target for RLHF; the paper describes it as the best proxies of direct optimization against the hidden incentive in the same context of preference models and KL constraints.

#### Proceeds

- **Shorter training pipes:** `Preference Pairs → DPO → Policy` Replace `Preference Pairs → RM → PPO → Policy`• A significant reduction in the number of engineering components and their interface.
- **The calculation and stability burden is even lower:** The paper emphasized that the training of the DPO does not require online sampling from the LM and avoids the complex problem of stability of PPO-type intensive learning.
- **Retain preferences for alignment:** The papers are better emotional control than the PPO-RLHF and match or improve the quality of responses in the summary with the single-cycle dialogue; these findings are based on the size of the model used in the papers (up to 6B) and the assessment tasks.
- **Still bound by data and assumptions:** The quality ceiling for the DPO is determined by the preferred data of the chosen/subject, still having to refer to models and superparameters (\(\beta\) and relying on the preference model assumptions; it is not a "no incentive concept" or "no data alignment".

One sentence:**The DPO will replace the two phases of "Reward Model first, then PPO maximized" with "Chosen/rejected" direct tactical optimization to allow language models to complete preference learning in the form of hidden Reward Model.**


So, modern Preference Agreement is better suited to draw two lines:

``` text
                  SFT
                   │
                   ▼
         Preference Alignment
             /           \
            ▼             ▼
      Classic RLHF       DPO
            │             │
      Reward Model   Preference Pairs
            │             │
           PPO            │
            └──────┬──────┘
                   ▼
              Aligned Model
```

### Core paper on the first main line

| Standard Actions                       | Representational papers                                                     | Year |
| ------------------------------ | ------------------------------------------------------------ | ---- |
| Pre-training → Fine-tuning     | *Improving Language Understanding by Generative Pre-Training* | 2018 |
| SFT → RM → RLHF/PPO            | *Training Language Models to Follow Instructions with Human Feedback* | 2022 |
| Direct Preference Optimization | *Direct Preference Optimization*                             | 2023 |
------------------------------------------------------------------------
## Part II: How can models be fine-tuned?

This part answers only one question:

> **How many model parameters are updated after entering the Fine-Twining phase?**

``` text
                    Fine-tuning
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
      Full Fine-tuning             PEFT
          Full fine-tuning, parameters fine-tuning.
                                    │
                                    ▼
                             Common PEFT Methodology
                                    │
                                    ▼
                                  LoRA
```

### Full Fine-twining: full fine-tuning vs PEFT: efficient fine-tuning of parameters

**Full Fine-tuning** It's the most direct model adaptation:

``` text
Pre-trained Model
       ↓
Fine-tuning Dataset
       ↓
Forward → Loss → Backpropagation
       ↓
Update ALL Parameters
       ↓
Fine-tuned Model
```

Namely:**All the parameters in the model are involved in the gradient update.**

As the size of the model increases, full fine-tuning requires the maintenance of Model Weights, Gradiants, Optimizer States for a large number of parameters, while also preserving the acts during the training process, resulting in a rapid increase in training costs.

------------------------------------------------------------------------

**PEFT: Efficient fine-tuning of parameters**

**PEFT = Parameter-Efficient Fine-Tuning**

With the growing number of pre-training models, a direct question is:

> **Is it really necessary to retrain billions, if not billions, of parameters for the entire model in order to fit into a new task?**

The core idea of PEFT:

``` text
Full Fine-tuning

████████████████████████
      All arguments Trainable


             ↓


PEFT

████████████████████████   Frozen
             ██            Trainable

      Only a few parameters are trained
```

Namely:

> **Freezing all or most of the pre-training model parameters and training only a small number of additional or selected parameters, thus completing the model at a lower cost.**

#### Representational papers

**Parameter-Efficient Transfer Learning for NLP(2019)**

Papers:https://arxiv.org/abs/1902.00751

The paper proposes that Adapter Modeles: Maintaining the freeze of the original pre-training model parameters and adding a small number of training parameters to different tasks. In the paper ' s GLUE experiment, approximately 3.6% of the additional parameters per mission are available to achieve near Full Fine-Turing performance.

It can be used as a course. **Full Fine-tuning → Parameter-Efficient Transfer/Fine-Tuning** Important representational work in the evolution of ideas.

#### Adapter Modules: Freeze the backbone and move with a small number of mission parameters

##### Source

- Neil Houlsby, Andrei Giurgiu, Stanisław Jastrzębski, Bruna Morrone, Quentin de Laroussilhe, Andrea Gesmundo, Mona Attariyan, Sylvain Gelly,*Parameter-Efficient Transfer Learning for NLP*(ICML 2019):[arXiv](https://arxiv.org/abs/1902.00751)｜[PDF](https://arxiv.org/pdf/1902.00751)

> **Models:** Adapter Modules for BERT  **Modeler:** Google Research  **Thesis id:** arXiv:1902.00751  **Title of paper:** Parameter-Efficient Transfer Learning for NLP  **Author:** Neil Houlsby, Andrei Giurgiu, Stanisław Jastrzębski, Bruna Morrone, Quentin de Laroussilhe, Andrea Gesmundo, Mona Attariyan, Sylvain Gelly,2019  **Published:** 2 February 2019 (arXiv initial submission)  **Original language:** [arXiv](https://arxiv.org/abs/1902.00751)｜[PDF](https://arxiv.org/pdf/1902.00751)

##### Core views

This paper presents one of the most representative early proposals of PEFT today:**Retain the same pre-training module backbone, adding a new team of Adapter parameters for each downstream mission; freeze the original backbone for new missions and only train small modules for those missions.**

It does not address "removability", but "can an entire model not be replicated and preserved for each mission when more and more tasks are being performed." The cost of fine-tuning is that each mission has a complete set of weights; the cost of Adapter is similar to:

```text
Share:1 Freezing pre-training Transformer / BERT
Tasks A:Adapter A + Header
Tasks B:Adapter B + Header
Tasks C:Adapter C + Header
```

###### Adapter, where do you put it? Two times on each Transformer floor.

Thesis inserts one after two sublayers of each Transformer player:

1. After the Multi-Head Attention projection;
2. After the projection of the feed-Forward Network,

Adapter is located before the sublayer output connects to the residual, then enters LayerNom. The paper trains Adapter, the mission exclusive LayerNom parameters, and the final classification layer; the rest of the original weight of the pre-training network remains frozen.

![Figure 2: Adapter Position in Transformer and its Bottleneck Structure](C:\Users\will\Downloads\assets\arXiv-1902.00751-figure-2.png)

*Figure 2 (page 3 of the paper): The left figure indicates that each layer of Transformer is connected to Adapter at the end of the Attention and Feed-Forward sublayers; the right figure is the bottleneck inside Adapter and the disability. The green module is part of the update during downstream mission training.[PDF, page 3](https://arxiv.org/pdf/1902.00751#page=3).*

###### 2. Why are there fewer parameters: bottlenecks (bottleneck) rather than complete new layers

If Transformer hides a dimension, Adapter first lowers the expression to a small bottleneck dimension \\ (m\) and then rises back \\ (d\):

$$
h \;\longrightarrow\; W_{\mathrm{down}}h \;(d\!\rightarrow\!m)
\;\longrightarrow\; \text{nonlinearity}
\;\longrightarrow\; W_{\mathrm{up}}(\cdot) \;(m\!\rightarrow\!d)
\;\longrightarrow\; h + \text{Adapter}(h)
$$

When \(m \ll d\) a new parameter is much smaller than the full mass level. The individual bottleneck Adapter parameter (with bias) given in the paper is \(2md+d+m\). \ (m\) thus becomes the most direct knob between performance and task storage costs.

###### 3. Initiation of the near-constituency equation: no disturbance before gradual adaptation

Adapter has an internal sskip profile and initializes the projection layer to close to zero, making the new module almost constant equivalent at the beginning of the training. Thus, the network starting point after the insertion of Adapter is to keep the pre-training behaviour as far as possible; the training is to gradually learn the deviations required for the mission. The paper found that the training could fail if the initialization deviates from the constant, etc., mapping is too remote.

###### Its relationship to the "freezing of all pre-training parameters"

Users often sum up Adapter as a "freezing of original model parameters" in the right direction, but the exact realization of the original paper is in one detail: except for the addition of Adapter and the head of the mission, which is the first time that the original paper has been completed.**LayerNorm parameters are also trained on mission**. It is therefore more accurate to state that the main weight of Transformer is frozen and suitable with a small tasking exclusive component.

##### Proceeds

- **Significant savings in multitasking storage:** The same backbone is shared by all tasks, and only a small number of Adapter, Layer Norm and task leader are saved for the new task, rather than copying the entire BERT.
- **Performance close to full finer:** The paper reported on GLUE that the gap between Adapter and full fine fine-tuning performance was **0.4%** Within, and only additional for each mission **3.6%** Parameters; full fine-tuning requires training 100% of the parameters for each task.
- **Suitable for successive assignments:** New missions do not need to return or modify old mandates, Adapter; the freezing of shared principals keeps the behaviour of the old missions from being forgotten directly by the new mission training.
- **Sets the design paradigm for PEFT:** "Freezing the backbone + training the small plugged modules" makes the parameter fine-tuning a realistic engineering option. However, Adapter brings additional modules and reasoning paths; its performance also depends on the extent of bottlenecks, insertions and specific tasks, and not all settings necessarily amount to full fine-tuning.

One sentence:**Adapter Modules changed the task appliance from "replicate and rewrite the whole pre-training model" to "shared frozen backbone, inserted small training bottlenecks for each mission" in exchange for a lower volume of mission increment parameter by approaching full fine-tuning.**


------------------------------------------------------------------------

### 2. Efficient fine-tuning of common parameters

PEFT is not a specific algorithm, but a method. The common goal is:

``` text
Pre-trained Model
       │
     Frozen
       │
       +
Small Trainable Parameters
       │
       ▼
Task / Domain Adaptation
```

Common PEFT method:

| Methodology                | Year | Core thinking                          | Representational papers                                                                 | Articles Link                                                               |
|---------------------|------|-----------------------------------|--------------------------------------------------------------------------|------------------------------------------------------------------------|
| **Adapter Tuning**  | 2019 | Insert Small Trainable            | *Parameter-Efficient Transfer Learning for NLP*                          | https://arxiv.org/abs/1902.00751                                       |
| **Prefix-Tuning**   | 2021 | Freezing models, learning only from Prefix       | *Prefix-Tuning: Optimizing Continuous Prompts for Generation*            | https://arxiv.org/abs/2101.00190                                       |
| **Prompt Tuning**   | 2021 | Freezing models, learning only Soft Prompt      | *The Power of Scale for Parameter-Efficient Prompt Tuning*               | https://arxiv.org/abs/2104.08691                                       |
| **LoRA**            | 2021 | Use a low-swidth matrix to indicate weight updates          | *LoRA: Low-Rank Adaptation of Large Language Models*                     | https://arxiv.org/abs/2106.09685                                       |
| **IA³**             | 2022 | Learning to scale vector adjust internal activation          | *Few-Shot Parameter-Efficient Fine-Tuning is Better and Cheaper than In-Context Learning* | https://arxiv.org/abs/2205.05638 |
| **AdaLoRA**         | 2023 | Dynamically distributed low-parameter budget              | *Adaptive Budget Allocation for Parameter-Efficient Fine-Tuning*         | https://arxiv.org/abs/2303.10512                                       |
| **QLoRA**           | 2023 | 4-bit Quantization + LoRA         | *QLoRA: Efficient Finetuning of Quantized LLMs*                          | https://arxiv.org/abs/2305.14314                                       |
| **DoRA**            | 2024 | Weight Decomposition + Low-Rank Adaptation | *DoRA: Weight-Decomposed Low-Rank Adaptation*                            | https://arxiv.org/abs/2402.09353                                       |

There is no need to go into these methods one by one in the curriculum.

> **PEFT is a methodological category; LoRA is one of the most representative of these parameters for efficient fine-tuning.**

------------------------------------------------------------------------
### 3. Focus LoRA

#### 3.1 What are LoRA's problems to solve?

#### Representational papers

**LoRA: Low-Rank Adaptation of Large Language Models(2021)**

Papers:https://arxiv.org/abs/2106.09685

##### LORA: Low-Incremental-Efficacy Large Language Model

##### Source

- Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen,*LoRA: Low-Rank Adaptation of Large Language Models*(2021):[arXiv](https://arxiv.org/abs/2106.09685)｜[PDF](https://arxiv.org/pdf/2106.09685)

> **Models:** LoRA(Low-Rank Adaptation)  **Modeler:** Microsoft Corporation  **Thesis id:** arXiv:2106.09685  **Title of paper:** LoRA: Low-Rank Adaptation of Large Language Models  **Author:** Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen,2021  **Published:** 17 June 2021 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/2106.09685)｜[PDF](https://arxiv.org/pdf/2106.09685)

##### Core views

The central judgment of LoRA is:**When downstream tasks fit, the real need to add to the pre-training weight is often low-intensity.** It was therefore not necessary to train the complete weight matrix, but only two small low-string matrices to indicate the update.

Linear layer of pre-training for freezing{R}^{d\times k}) LoRA writes:

$$
W = W_0 + \Delta W = W_0 + BA,
\qquad B\in\mathbb{R}^{d\times r},\ A\in\mathbb{R}^{r\times k},\ r\ll\min(d,k)
$$

The forward calculation becomes:

$$
h = W_0x + BAx
$$

Of which \ (W) always freeze, only \ (A, B\) can be trained. Original \d\tises k\) matrix training for \(dk\) parameters, which is now about \r(d+k)\.

###### 1. Figure 1: Training A and B only, no change in initial behaviour

This ensures that the model is fully consistent with the original pre-training model, and then the low-intensity associated with learning assignments from scratch.

![Figure 1: Low weight parameterisation of LoRA](C:\Users\will\Downloads\assets\arXiv-2106.09685-figure-1.png)

*Figure 1 (page 1 of the paper): Freezing pre-training weights \(W\) and trainingable low \(BA\) function in parallel with the same input; \(B=1 \) make the initial increment zero and the training only updated (A,B\).[PDF, p. 1](https://arxiv.org/pdf/2106.09685#page=1).*

###### 2. LoRA, where is it? The paper focuses on the Attention projection

The LoRA doctrine can be used in any dense layer. The paper focuses on the projection matrix of self-attension in Transformer (W_q, W_k, W_v, W_o\) and is mainly adapted to the weight of attension, freezing MLP; it is a practical choice between the efficiency and effects of parameters, rather than the mathematical limits of LoRA.

The different tasks are shared with the same share, with only the respective \\(A, B\). For example, a base model can be mounted with small increments such as "Summary LoRA" "Code of Guest LoRA" without the need to keep multiple complete base models.

###### 3. Why were there no additional reasoning delays in deployment?

Training may be based on (W_0x+BAx\) and increments may be combined prior to deployment:

$$
W_{\mathrm{merged}}=W_0+BA
$$

This is the key reason why the original paper emphasizes that LoRA is suitable for delayed sensitive deployment. If you need to switch tasks, you can resume (W_) and merge another group (B'A' \).

###### rank \\r\) is a knob for efficiency and expression

\\r\) The smaller the training parameters, optimizer state and storage, the more limited the expressible replacement space; \(r\) The increase is closer to the full updated expression capability. The paper was observed in the GPT-3 175B experimental settings, even if \(d=12){,}288 \) Very low rank (e. g. \r=) or \((\)) may also be effective enough; this is an empirical finding that the same rank should not be used mechanically for all tasks.

##### Proceeds

- **Significant reduction of trainingable parameters:** For example, in the paper GPT-3 175B + Adam, it was reported that LoRA could reduce the number of training parameters by up to **10,000 times**; this reduces the task load and optimizer status.
- **Reduced exposure pressure for training:** Freezing most of the weight means that the gradient and Adam state need not be maintained for them; the paper reports that the GPU's storage needs can be reduced to about one third of their original needs.
- **Multi-task to light:** Multitask shared base model, with only small (A, B \); suitable for multi-tenant, field fit and model personalization.
- **There is no additional path of reasoning following the merger:** After combining \\(BA\) back (W.) the reasoning structure is the same as the original model. The paper reports that it achieves not less than full fine fine-tuning quality on Roberta, Deberta, GPT-2 and GPT-3 while avoiding additional delay in the original Adapter reasoning.
- **Careful selection of role position and runk:** LoRA does not automatically guarantee full fine-tuning for all tasks; target layers, \\r\, scaling factors and data sizes influence the results, and multiple LoRAs may be disruptive.

One sentence:**LoRA uses (\Delta W=BA\) to replace "update the whole matrix" with "train a low-intensity increment" to achieve efficient fine-tuning in the context of freezing the base model and to combine the weights back to the original without increasing the delay in reasoning when deployed.**

#### 3.2 Example of parameters: Why can LoRA significantly reduce training parameters?

The low-level decomposition above can be understood in a simple matrix example.

Assumptions:

``` text
W ∈ R^(4096 × 4096)
```

Full Fine-tanning updates this matrix requires:

``` text
4096 × 4096
= 16,777,216
```

Parameters.

If:

``` text
LoRA Rank r = 8
```

Then:

``` text
A = 8 × 4096
B = 4096 × 8
```

Training is required:

``` text
8 × 4096 + 4096 × 8
= 65,536
```

Parameters.

In this single matrix example:

``` text
Full Fine-tuning

16,777,216
      ↓
Trainable


LoRA

65,536
   ↓
Trainable
```

So it can be significantly reduced to Trainable Parameters.
#### 3.5 Full Fine-tuning vs LoRA

| Contrast                  | Full Fine-tuning                          | LoRA                                       |
|-------------------------|-------------------------------------------|--------------------------------------------|
| Base Model Arguments         | Trainable                                 | Frozen                                     |
| Weight Update                | Update complete W directly                            | Learning W = BA                               |
| Trainable Parameters    | More                                        | Less                                         |
| Optimizer State         | Large                                        | Small                                         |
| Training for visibility                | High                                        | Lower                                       |
| Multi-task fit.              | Usually save different complete models                      | You can save different LoRA Adapter                  |
| Decomposition deployment                | Use a fine-tuned complete model                      | LoRA may be loaded separately or merged with Base weights      |

LoRA is especially suited to a Base Model for multiple tasks:

``` text
               One. Base Model
                     │
       ┌─────────────┼─────────────┐
       ▼             ▼             ▼
    LoRA A         LoRA B        LoRA C
   Financial area Medical area Code area
       │             │             │
       ▼             ▼             ▼
   Task A          Task B         Task C
```

------------------------------------------------------------------------

### Key concepts: SFT, PEFT, LoRA, not the same level

This is very important.

``` text
SFT / RLHF / DPO
       │
       ▼
“What data, training signals and optimization targets are used in models?”


Full Fine-tuning / PEFT / LoRA
       │
       ▼
“Which parameters were involved in updating during the training?”
```

The exact relationship is:

``` text
                         Fine-tuning
                             │
              ┌──────────────┴──────────────┐
              ▼                             ▼
          Training objectives/Parameter Update
              │                             │
       ┌──────┼──────┐               ┌──────┴──────┐
       ▼      ▼      ▼               ▼             ▼
      SFT   RLHF    DPO         Full Fine-tuning   PEFT
                                                    │
                                                    ▼
                                                   LoRA
```

------------------------------------------------------------------------
## Part Three: How can big models work? — Megatron-LM and DeepSpeed

The first two parts address the question of how the model learns its capabilities and how many parameters are updated when fine-tuning. When the model expands to billions, billions or even more, a third question arises:

> **How can a model like this really get trained on GPU clusters?**

```text
                    Models are growing in scale.
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
           It's too slow.
        Memory Wall                 Compute Wall
              │                         │
              └────────────┬────────────┘
                           ▼
                  Distributed Training
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
         Megatron-LM                DeepSpeed
       How do we break down the model calculations, how do we save the training?
              │                         │
       TP / PP / DP                    ZeRO
       CP / EP                     Stage 1/2/3
```

This section does not list DP, TP, PP, ZeRO as isolated technologies, but focuses on two representative large model training systems:

- **Megatron-LM: Focus on understanding how model calculations can be synchronized.**
- **DeepSpeed: Focus on understanding how the training is divided and how the presence is optimized.**

This is only the first abstract level of the curriculum and does not mean that there is a strict boundary of competence between them.

### 1. Megatron-LM: Demolition of large Transformer

#### Representational papers

**Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism(2019)**

Papers:https://arxiv.org/abs/1909.08053

#### Megatron-LM: Train a billion-dollar Transformer with Tensor Model Parallelism

##### Source

- Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, Bryan Catanzaro,*Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism*(2019):[arXiv](https://arxiv.org/abs/1909.08053)｜[PDF](https://arxiv.org/pdf/1909.08053)

> **Models:** Megatron-LM  **Modeler:** NVIDIA  **Thesis id:** arXiv:1909.08053  **Title of paper:** Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism  **Author:** Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, Bryan Catanzaro,2019  **Published:** 17 September 2019 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/1909.08053)｜[PDF](https://arxiv.org/pdf/1909.08053)

##### Core views

The key contribution of Megatron-LM is to propose a structure for the Transformer**Intra-layer / tensor model parallelism**: instead of placing complete Transformer player in a single GPU, the large matrix in the gamer is divided into columns or rows into multiple GPUs, and communications are condensed to a few all-reduces.

The core bottlenecks that it addresses are: data can only replicate complete models in parallel; and when model weights, gradients, activations, and Adam optimizers are no longer available in a single card, they must be placed first.**Parameters and calculations for a player inside**Cut. This method can be superimposed with data and is also active with pipeline parallelism.

###### 1. MLP: First level trajectories, second level rows

Transformer MLP can be abstract:

$$
Y=\operatorname{GeLU}(XA),\qquad Z=YB
$$

Megatron-LM will be the first matrix \\ (A\) **Split by Row**With \\[A_1,A_2]\\. Each GPU gets a full input (X\), a self-counting \\(oporatorname){GeLU}(XA_i)\, so non-linear GeLU does not need to be synchronized before. Then put the second matrix \ (B\) **Split by Line**, let each GPU directly consume the corresponding \\ (Y_i\), and all-reduce sum at the output point.

The key is to multiply the matrix and non-linear layouts by cutting in the direction of each other: if you do it in the first layer, you must aggregate it before GeLU (X_1A_1+X_2A_2\) and you will introduce additional synchronization points.

###### 2. Attention: divide between attestations and different GPU

Multiple attention is natural in parallel. The paper splits the projection by row, allowing each GPU to be responsible for a portion of attestations heads; attents, softmax and local output in each head. The output projection is split by line and all-reduce is done once at the end.

![Figure 3: MLP in parallel with Self-Attention's inner model](C:\Users\will\Downloads\assets\arXiv-1909.08053-figure-3.png)

*Figure 3 (discussion p. 4): (a) MLP's first GEM column parallel, second GEMM row parallel; (b) different GPUs are allocated to the input heads and Q/K/V projection. \f\) All-reduce forwards are constant, all-reduce; \g\) all-reduce forwards, all-reduces, all-reduces, all-reduces.[PDF, page 4](https://arxiv.org/pdf/1909.08053#page=4).*

###### How communications are controlled "a few times per layer"

The same idea is used for all-reduce, paired \\f\) for an MLP block. Thus, all-reduce (MLP once, attaction once) and vice versa are used for a forward path for a Transformer player. Most of the GEM, GeLU, softmax and local head calculations are kept in the local GPU.

This is the essence of the work of the programme: rather than simply cutting out the matrix at random, it is choosing to leave communications to the cut of the gap/out of the aggregate boundary, avoiding frequent synchronization between non-linear and attention calculations.

###### 4. Parallel to data and flow lines

- **Tensor/model parallel:** Doca co-saved and calculated the same layer, resolving the "single layer cannot fit".
- **Data parallel:** Copies of multiple models handle different data sets, then aggregate gradients, and solve the throughput extension.
- **Pipeline parallel:** Different GPUs are set up on different layers to resolve inter-story model splits, but need to process current line bubbles.

Megatron-LM scales can be used in parallel in a model-parallel group, and multiple groups can do data in parallel. The paper's 8.3B experiment uses 512 GPUs, using an 8-road model that parallels and superimposes 64-road data.

##### Proceeds

- **Breaking single card display limit:** Each GPU saves only a part of the large matrix and optimizer state, making a billion-class Transformer training viable.
- **Communication efficiency:** Compresses each Transformer player to a small number of all-reduce, using the MLP structure with the attention, instead of frequent synchronization for each local accountancy.
- **You can combine with other parallel dimensions:** The squares are co-ordinated, the data are co-ordinated, and the pipeline parallel can further expand the depth of the model and the size of the equipment.
- **The paper validated the actual expansion:** Author trained **8.3B** Parameter GPT-2 Class Models and **3.9B** Parameter BERT type model; in **512 GPU** Previous report **15.1 PFLOPs** Continuous calculus and relatively strong single card baseline **76%** The scaling efficacy.
- **Borders and Costs:** The parallel size is very sensitive to high bandwidth and low delay interconnection between GPUs; cross-node communication, parallel selection and combinations in parallel with data/flow lines directly affect utilization. It addresses the size of the training system, without replacing data, optimization or improvement at the model structure level.

One sentence:**Megatron-LM uses the structure of "MLP tangent + line cut, Attention by head cut" in parallel, allowing multiple GPUs to execute a Transformer player like a larger GPU, and to keep the cost to a small number of all-reduce communications.**

Megatron-LM from 2019. **Transformer Layer how to do it internally**. When training is further extended to a larger GPU cluster, only TPs are not enough, and there is also a need to combine Data Parallelism with Pipeline Parallelism.

### 2. Megatron-LM: from TP to 3D Parallelism

#### Representational papers

**Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM(2021)**

Papers:https://arxiv.org/abs/2104.04473

Megatron-LM further system combination:

```text
                       Megatron-LM
                            │
              ┌─────────────┼─────────────┐
              ▼             ▼             ▼
             DP            TP            PP
      Data Parallel   Tensor Parallel Pipeline Parallel
              │             │             │
              ▼             ▼             ▼
            Disassembly data, calculations inside the layer, decomposed model layers.
```

One sentence can be used to remember:

> **DP Disassembly Data, TP Disassembly Intra-Layer Calculates, PP Presss the Layer Dismantling Model.**

The three form the classic:

```text
DP + TP + PP
     ↓
3D Parallelism
```

#### Megatron-LM 3D Parallel: Tensor, Pipeline and Data Parallelism

##### Source

- Deepak Narayanan, Mohammad Shoeybi, Jared Casper, Patrick LeGresley, Mostofa Patwary, Vijay Anand Korthikanti, Dmitri Vainbrand, Prethvi Kashinkunti, Julie Bernauer, Bryan Catanzaro, Amar Phanishayee, Matei Zaharia,*Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM*(SC 2021):[arXiv](https://arxiv.org/abs/2104.04473)｜[PDF](https://arxiv.org/pdf/2104.04473)

> **Models:** Megatron-LM  **Modeler:** NVIDIA  **Thesis id:** arXiv:2104.04473  **Title of paper:** Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM  **Author:** Deepak Narayanan, Mohammad Shoeybi, Jared Casper, Patrick LeGresley, etc., 2021  **Published:** 9 April 2021 (initial submission of arXiv)  **Original language:** [arXiv](https://arxiv.org/abs/2104.04473)｜[PDF](https://arxiv.org/pdf/2104.04473)

##### Core views

This work expanded the early Megatron-LM layers of Tensor Parallel into a system program that could be deployed on the GPU cluster:**Tensor Parallel(TP)+ Pipeline Parallel(PP)+ Data Parallel(DP)**It's called PTD-P.

Instead of multiplying the three parallel machines, the division of tasks by hardware: to place high frequency, communications-intensive TPs in the high-speed NVLink domain of a single multi-gPU server as far as possible; to assign the depth of the model to a cross-server PP; and finally to expand data through the replication of this model segment with DP.

```text
GPU cluster
├─ Data Parallel:Multiple model fraction copies to process different data
│  ├─ Pipeline stage 1(Several Transformer layers)
│  │  └─ Tensor Parallel:A matrix on the same level/heads Cut up to the machine. GPU
│  └─ Pipeline stage 2(Follow-up layers)
└─ ...
```

###### 1. The three parallel bottlenecks are addressed separately

- **TP:** Splits a single-layer large matrix from antention heads into a doca to solve the problem of unfillable single-layer parameters/activation; however, it requires all-reduce with high cost across the nodes.
- **PP:** The continuous Transformer players are distributed to different stages; micro-bands flow between stages to solve the problem that the entire model cannot be placed in a single machine; the price is Pipeline Bubble.
- **DP:** Copy complete model fractions, distribute different data and aggregate gradients to expand throughput; however, this is constrained by global catch and gradient communication.

###### 2. Figure 2: TP, node room PP

The paper originally divided a section of Transformers into two Pipeline MP parts; each Pipeline stage was divided into two more Tensor MP parts:

![Figure 2: Tensor Parallel and Pipeline Parallel](C:\Users\will\Downloads\assets\arXiv-2104.04473-figure-2.png)

*Figure 2 (page 3 of the paper): Green Borders are defined as the Pipeline Model-parallel partage, which assigns different Transformer players to different stages; blue dotted lines are defined as tensor model-parallel partition within the same player. Data Parallel replicates the outer layer of the parallel group of this model. Source:[PDF, page 3](https://arxiv.org/pdf/2104.04473#page=3).*

The principles behind this hierarchy are:**Let TP stay in the fast interconnection, avoid all-reduce crossing the slow-speed cross-line network; let PP take the cross-board activation transmission.** It was noted that, when the model exceeds the capacity of a single multi GPU server, a direct expansion of the TP would result in cross-server all-reduce and possibly a reduction in GPU utilization due to the smallness of the GEMM.

###### 3. Interleaved Pipeline: Smaller Bubble in exchange for more scheduling complexity

Normal current lines are available at the beginning and end of a batch of microbatches; to keep the synonym of a rigorous synchronized optimisation device, the catch ends with Pipeline flush. The paper proposes interleaved 1F1B: each device has multiple uncontinuous modelchunds, staggered forward with backward, making flush finished earlier, and bubble smaller.

The cost is an increase in the number of stages and a more complex schedule; the paper reports can be used to increase the amount of insorption under comparable memory occupation **10% and above**.

###### 4. Configuration is not a fixed formula, but a compromise between communication, algorithm efficiency and bubbles

Parallel selection: Whether the matrix multiplication is large enough, whether or not TP communications are within nodes, the size of PP Bubble, activate memory and DP gradient communication. Microbatch size is also a key button: too small to reduce arithmetical efficiency, too big to increase memory or limit the Pipeline schedule. The paper emphasizes that poor TP/PP combinations can lead to the highest possible volume even with high bandwidth networks **2 times** The swallowing loss.

##### Proceeds

- **To move the scale of the system from a billion to a trillion:** The paper shows the 1T parameter GPT model in **3072 A100 GPUs** On the training iterative.
- **This is a parallel strategy that will be mapped to the hardware scale:** TP's intensive communications priority node is completed, PP cross-server extension model depth, DP expands throughput, and avoids "all communications go down the slowest link".
- **Quantifiable system efficiency:** Thesis reports are all over the place. **502 PFLOP/s**Each GPU **163 TFLOP/s**About the peak of the equipment theory. **52%**(includes communications, data processing and optimization).
- **Reduce pipeline free time:** Interleaved 1F1B brings in more than 10% throughput in the design of the paper with near memory occupancy.
- **Important borders:** This is not an automatic parallel policy searcher; the optimal TP/PP/DP configuration with microbatch still relies on model shapes, GPU popping and network bandwidth. The larger the size, the more decisive the communication across the nodes.

One sentence:**The paper advanced Megatron-LM from "How to cut to doca" to "How to stratify the whole GPU cluster": Tensor Parallel, Pipeline Parallel, Outer Data Parallel, and inverted to reduce water-line bubbles.**

> 3D Parallelism:**DP Disassembly Data, TP Disassembly Intra-Layer Calculates, PP Presss the Layer Dismantling Model.**

### 3. Megatron Core: Modern multi-dimensional parallel

As Long Context and MoE became important directions for modern LLM, Megatron Core expanded its parallel dimensions:

```text
                      Megatron Core
                           │
       ┌─────────┬─────────┼─────────┬─────────┐
       ▼         ▼         ▼         ▼         ▼
      DP        TP        PP        CP        EP
       │         │         │         │         │
     Data      Tensor   Pipeline   Context   Expert
       │         │         │         │         │
     Dismantling data, inside the layering, dismantling sequences, dismantling specialists.
```

- **CP(Context Parallelism)**: Split along sequence dimensions and train for long contexts.
- **EP(Expert Parallelism)**Distribution of different Express to different GPUs, for MoE models.

It is therefore possible to create a simplified perception:

```text
Dense LLM
   ↓
DP + TP + PP

Long-context LLM
   ↓
DP + TP + PP + CP

MoE LLM
   ↓
DP + TP + PP + EP
```

Megatron Core Official Document:https://docs.nvidia.com/megatron-core/

#### Megatron Core: A parallel system from 3D to Long Context and MoE

##### Source

- NVIDIA,*Megatron Core Parallelism Strategies Guide*:[Official documents](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/parallelism-guide.html)
- NVIDIA,*Context Parallelism*:[Official documents](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/context_parallel.html)
- NVIDIA,*Mixture of Experts*:[Official documents](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/moe.html)
- Deepak Narayanan and others, *Efficient Large-Scale Language Mode Training on GPU Clerists Using Megatron-LM*:[arXiv](https://arxiv.org/abs/2104.04473)

> **System:** Megatron Core  **Development agencies:** NVIDIA  **Subject:** Parallel large-language model distributed training system  **Original language:** [Megatron Core Document](https://docs.nvidia.com/megatron-core/)

##### Core views

Megatron-LM, the early core is... **3D Parallel**: Tensor Parallel (TP), Pipeline Parallel (PP) and Data Parallel (DP). On this basis, Megatron Core continues to expand on two new bottlenecks:

- **Long Context:** The increase in the length of the sequence has led to a sharp increase in the activation of the presence and the Attention calculation/communication;
- **MoE:** The number of experts and the token route make the placement of parameters, all-to-all communications and expert computing efficiency new issues.

Therefore, modern training configurations no longer ask only how big the model is, but also how long the sequence is, and whether MoE, GPU is being used to scale it up.

```text
DP   Cut. Batch / Copy of data
PP   Cut Model Depth / Transformer layers
TP   Incisor matrix and Attention heads
SP   Partly sequence activated (usually in conjunction with TP)
CP   Cut complete long sequences and activate
EP   Cut. MoE experts
ETP  Cut individual expert Large internal matrix
```

###### 1. Base 3D Parallel: DP, TP, PP

| Dimensions | Cut Object                  | Main issues addressed         | Main costs                         |
| ---- | ------------------------- | ---------------------- | -------------------------------- |
| DP   | Batch                     | Widening Swallow               | Gradient Synchronization, Model State Copy           |
| TP   | Single-layer matrix, | It's too big, too big to hide. | High frequency internal communications                     |
| PP   | Model Depth / Players         | The whole model can't leave a single machine.     | Microbatch Schedule, popeline Bubble |

The typical idea is to place TP in a high-speed interconnection area within nodes because it communicates frequently; to use PP for tiered splits across nodes; and to use DP on the outer layers of the same TPxPP model group.

The total GPU number can be abstracted as:

$$
\text{World Size}=DP\times PP\times TP
$$

###### 2. Sequence Parallel (SP): Activating the presence for TP share

SP activates the split section along the Sequence split, especially modules such as LayerNoam and Dropout that do not need to interact with token. It is usually used with TP to avoid the repetition of these activations on each TP rank.

SP is not the same as a complete long context parallel: it mainly reduces the number of active copies, and does not fully distribute the entire context required for Attention. Megatron Core's parallel guide recommends that SP be enabled when using TP.

###### Context Parallel (CP): Cut the full sequence for Long Context

CP divides input and all activations to a different GPU by the sequence left. For Linear, LayerNorm etc. token operations, the cards handle only the tokens they hold; however, Attention requires each query to interact with the KV in the context of the entire section, and must therefore execute the necessary communications at the attention border.

```text
Series tokens: [t₁ ... tₙ]
CP rank 0:   [t₁ ... tₙ/2]
CP rank 1:   [tₙ/2+1 ... tₙ]

Local:Linear / LayerNorm Waiting token Operations
Synergies:Attention It's... Q Full sequence to access KV
```

The direct gain of CP is that each card activates the Visibility Consistence is reduced by the CP degree and reduces the need for complete activity under a long sequence. It can be combined with TP, PP, DP:

$$
\text{World Size}=DP\times PP\times TP\times CP
$$

![NVIDIA Megatron Core: Transformer player and communication mode of TP2CP2](C:\Users\will\Downloads\assets\CP_overview.png)

*Official Figure 1: A Transformer player that uses both TP=2, CP=2. Communication adjacent to Attention is CP; communications around other blocks is TP. CP allows cards to keep only one series of KVs and completes the necessary exchange of information in the Attention function with point-to-point communication in the ring. Source:[NVIDIA Context Parallelism Document](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/context_parallel.html).*

![NVIDIA Megatron Core: TP combination versus CP acceleration relative to full recalculation](C:\Users\will\Downloads\assets\CP_results.png)

*Official Figure 2:175B GPT increases the relative speed of full activity recovery (TP8CP1) with different TPXCP configurations. It explains that CP can improve the efficiency of long context training not only to avoid OOM, but also by reducing double counting and balancing computing and communication:[NVIDIA Context Parallelism Document](https://docs.nvidia.com/megatron-core/developer-guide/latest/user-guide/features/context_parallel.html).*

Note that SP and CP have different responsibilities:**SP share part sequence activated, CP fraction fully contextd and fully activated.**

###### 4. Express Parallel (EP): for MoE by experts

MoE layers are not every token passing through the same FFN, but the router selects a few options for the token. EP sends the token to the relevant GPU after the expert calculates and consolidates the results after the result has been sent to a different GPU: this card has been given token by the router decision.

```text
tokens → Router → token dispatch / all-to-all → Expert GPUs → combine
```

The goal of EP is to keep only a portion of the expert weight per card and to make each extert 's GEMM as large as possible. The current Megatron Core document states, inter alia, that for the expert layer, EP tends to be better than using high TP degrees as high TPs make the single expert 's local matrix too small and relatively heavy.

###### 5. Express Tensor Parallel (ETP): Oversized individual experts

ETP can be used if an extrat is still too big per se, or needs to continue sharing the matrix/visibility within the extrat. It is an internal Tensor Parallel of MoE extrat, and should not be confused with the intensive Attention layer TP concept.

A practical MoE parallel view is:

$$
\text{MoE expert group}=EP\times ETP
$$

Of these, EP determines which GPU saves, and ETP determines how " a large matrix within an extrat can be dismantled." For fine particle size MoE, official documentation recommends ETP as usually set to 1, giving priority to maintaining a larger local source GEM.

###### MoE Paballel Folding: Attention and MoE use different parallel grids

The key insights of modern MoE are:**Attention is not the same as the optimal parallel configuration for the extrat FFN.**

| Part        | More natural parallel claims.                  |
| ----------- | --------------------------------- |
| Attention   | TP/CP helps to hide the dimensions and context  |
| MoE experts | EP facilitates distribution by experts; add ETP if necessary |

MoE Parallel Folding of Megatron Core solves the parallel dimensions of two layers: use Attention `TP × CP × DP × PP`,MoE uses `ETP × EP × EDP × PP`. This does not force the same configuration to the expert level because the Attention requires a higher TP or CP.

###### 7. Select order: less than more, with priority given to lower communications

The recommended sequence of reflections is:

1. Use DP first;
2. Introduction of TPs when a single layer is inappropriate for display and, to the extent possible, within nodes;
3. Introduction of PP when model depth or total state exceeds a single machine;
4. Introduction of CP in context, rather than blindly increasing TP;
5. MoE introduces EP; only single ones are introduced when the EP is still too big;
6. Saves the parallel as much as possible to the Distribuned Optimizer or Megatron-FSDP fractional model status.

The general principles are:**Minimize the parallelity of the model and maximize the parallelity of the data without OOM.** The parallel model increases communication and synchronization; DP is usually more likely to bring about an expansion of throughput.

##### Proceeds

- **The context may be trained in:** CP directly follows the Sequence link to reduce the active visibility of each card and avoids the significant additional calculation that can be generated by only action.
- **MoE can expand with the number of experts:** EP distributes expert weights and calculations to more GPUs, so that the size of the thin parameters increases does not need to be replicated equally to each card.
- **To avoid the wrong "one size fits all":** MoE Parallel Folding allows Attention to use the appropriate parallel grids with the FFN.
- **Form a combination of training coordinates:** For an intensive long context model, consideration may be given to `DP×PP×TP×CP`; for MoE, add `EP×ETP`, and increase communication density by hardware.
- **Boundary:** The more parallel dimensions, the more communication groups, load balance, microbatch, route token distribution and checkpoint complexity. There is no set of fixed parallels that are optimal for all models and clusters, which must be validated with profling.

### 4. DeepSpeed: How is the state of training to be dismantled, and how is it visible?

If the curriculum is using Megatron-LM to answer:

> **How do we break the model calculations?**

So DeepSpeed's most interesting question is:

> **Parameter, Gradient, Optimizer State, taking on a large amount of visibility, how can we reduce redundancy?**

DeepSpeed:https://www.deepspeed.ai/

The most representative technology is **ZeRO**.

#### Representational papers

**ZeRO: Memory Optimizations Toward Training Trillion Parameter Models(2020)**

Papers:https://arxiv.org/abs/1910.02054

#### ZeRO: Trained in trillion parameter models by eliminating parallel redundancy memory of data

##### Source

- Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, Yuxiong He,*ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*(2020):[arXiv](https://arxiv.org/abs/1910.02054)｜[PDF](https://arxiv.org/pdf/1910.02054)

> **System:** ZeRO(Zero Redundancy Optimizer)  **Development agencies:** Microsoft  **Thesis id:** arXiv:1910.02054  **Title of paper:** ZeRO: Memory Optimizations Toward Training Trillion Parameter Models  **Author:** Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, Yuxiong He,2020  **Published:** 4 October 2019 (initial submission of arXiv v1; subsequent revision)  **Original language:** [arXiv](https://arxiv.org/abs/1910.02054)｜[PDF](https://arxiv.org/pdf/1910.02054)

##### Core views

ZeRO's point of departure is that the traditional data parallel (DDP) allows each GPU to be saved**Complete and repeated**. For Adam ' s training in hybrid precision, the display contains not only parameters but also gradients, copies of FP32 parameters and the first and second tier optimizer state; the real bottlenecks are often these repeat states rather than simple forward calculations.

ZeRO (Zero Redundancy Optimizer) does not change the calculation particle size of the parallel data, but saves the redundant model status fraction in the data parallel group: each rank is only permanently located in one of its own and obtains the required data through correspondence if necessary. The goal is to maintain the memory efficiency of the DP in conjunction with the model.

###### 1. ZeRO III Phases: sequential cut optimizers, gradients, parameters

Sets the number of model parameters to \\ (\Psi\) and the parallelity of data to \\(_d\). ZeRO-DP cumulatively enabled three stages:

| Phase                          | Segment Object                                  | Core effects                                                     |
| ----------------------------- | ----------------------------------------- | ------------------------------------------------------------ |
| ZeRO Stage 1 / \(P_{os}\)     | Optimizer states                          | Optimizer status is no longer repeated in the runk, and the paper reports about 4x model status display savings |
| ZeRO Stage 2 / \(P_{os+g}\)   | Optimizer states + Gradients              | Gradients are also divided, paper reports are about 8 x savings                               |
| ZeRO Stage 3 / \(P_{os+g+p}\) | Optimizer states + Gradients + Parameters | Parameters are also divided, and model state is visible with near linear decline              |

![Figure 1: ZeRO 3-stage model status memory](C:\Users\will\Downloads\assets\arXiv-1910.02054-figure-1.png)

*Figure 1 (page 3 of the paper): blue is parameters, orange is grandists, green is optimizer states.{os}\), \(P_{os+g}\), \(P_{os+g+p}\ \ ) Gradually eliminate the copying of the three types of status among DP ranks. Examples are taken from \ ( ⁇ Psi=7.5B\\), \ ( ⁇ d=64\), \ (K=12\) of mixed precision Adam, which drops each card model from 120 GB to 31.4 GB, 16.6 GB, 1.9 GB in turn. Source:[PDF, page 3](https://arxiv.org/pdf/1910.02054#page=3).*

###### Why is Stage 3 the most critical?

Stage 1 and 2 removes expensive copies of optimizer/gradient, but each card is still fully preserved. Stage 3 even splits, so each card in the model state is roughly:

$$
\frac{(2+2+K)\Psi}{N_d}
$$

Of this, \\(K\) indicates the memory multiple of the optimizer state. That is, when the DDP degrees double, the status of each card model of Staage 3 is nearly halved; the aggregate storage of a cluster can thus be used for the same larger model.

Stage 3 costs parameters all-gather, when used, before being released, and the paper analyses their traffic volume for pure DPs by about 50%. This is usually easier to expand than the cross-node HF Tensor Parallel, especially when the state of the model is the primary bottleneck.

###### 3. ZeRO-DP and ZeRO-R: Handle residual states in addition to model status

ZeRO-DP for parameters, gradients, optimizer states; when they are divided, activation, temporary buffer and visible debris become new bottlenecks. The paper calls these remaining parts as resaidual states and proposes ZeRO-R:

- To act, reduce copying, use action participation and, where appropriate, offload;
- Yes, temporary buffer, controls the buffer size to balance memory and calculation;
- For fragmentation, the memory is managed on a tensor-life basis.

Therefore, in the original paper, "Zero" was: **ZeRO-DP + ZeRO-R** The overall memory optimization system; what is commonly referred to today as ZeRO-1/2/3 refers mainly to the three model status fraction depths of ZeRO-DP.

###### 4. Its relationship with Tensor/Pipeline Parallel

ZeRO is not a replacement for Tensor Parallel or Pipeline Parallel:

- ZeRO can solve the problem with the DP fraction if the main problem is the repetition of parameters, gradients and optimizer status;
- TP, PP can still be combined if the single layer matrix, activity or model depth itself is still beyond the single card/single capacity;
- Thesis gives the theoretical combination: the DP degrees \(((d\) parallel to the model \(m\) can bring up to about \ (n_d)\tises N_m\) reduces the memory of each card model state.

##### Proceeds

- **Eliminate DDP redundancy model state:** Making data parallel no longer means that each card must save complete copies of optimizer, gradient and parameter.
- **Significant expansion of trainingable models:** The paper reported that ZeRO had trained over 100B parameter models on 400 GPU to achieve 15 PFLOP/s; and analysed the memory potential of Stage 3 for a training trillion parameter model on hardware at that time.
- **Reduce reliance on model remodelling:** The presentation shows that only ZeRO can train up to 13B parameter models without having to use hand-written models; this lowers the threshold for the use of large model training systems.
- **Complementarity with models:** When the model becomes larger or is still a bottleneck, ZeRO can be combined with TP/PP instead of choosing between them.
- **Boundary:** The fractions do not allow the problem of visibility to disappear; Stage 3 brings on demand-based parameter communication, with long sequences still likely to be dominated by action, with actual efficiency relying on network bandwidth, communication overlaps, abatch and model structure.

One sentence:**ZeRO replaces the word "remain complete training status" with the word "discretion of runk fractions, communication on demand" in the traditional data in parallel, releasing the aggregate display of clusters in a way that minimizes the efficiency of the DP calculation.**

Traditional Data Parallel:

```text
GPU 0                 GPU 1                 GPU 2

Parameters            Parameters            Parameters
Gradients             Gradients             Gradients
Optimizer             Optimizer             Optimizer
States                States                States

   Full copy. Full copy. Full copy.
```

There are multiple GPUs with a large number of repeated trainings.

Zero's core idea:

> **Do not keep each GPU permanently complete training, but separate the state into different GPUs.**

```text
              Training States
                    │
       ┌────────────┼────────────┐
       ▼            ▼            ▼
     GPU 0        GPU 1        GPU 2

> ZeRO The three phases can be summarized as follows:**Stage 1 Segment Optimizer States,Stage 2 Split it up again. Gradients,Stage 3 Split it up again. Parameters.** The more thorough the segment, the lower the single card display occupancy, and the more complex the communication and system realization.

##6. Megatron-LM relationship with DeepSpeed

It's not easy to paint in the curriculum:

```text
Megatron-LM VS DeepSpeed
```

It's more appropriate to build such a first layer of awareness:

```text
                    Large-scale LLM Training
                              │
               ┌──────────────┴──────────────┐
               ▼                             ▼
          Megatron-LM                    DeepSpeed
               │                             │
       How do model calculations go in parallel?
               │                             │
       TP / PP / DP / ...                  ZeRO
               │                             │
               └──────────────┬──────────────┘
                              ▼
                         GPU Cluster
```

The curriculum can be summarized as follows:

> **Megatron-LM places more emphasis on "How to break model calculations" and DeepSpeed/ZeRO puts more emphasis on "How to break down the training and show how to save it."**

But it's not a strict system boundary. Both systems have a wider distributed training capability, and Megatron and DeepSpeed can be used together.

### 7. Core paper on the third main line

| Technical / System | Representational papers | Year | Core contributions |
|---|---|---:|---|
| **Megatron-LM** | *Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism* | 2019 | Large Transformer 's Efficient Model Parallel / Tensor Parallel |
| **ZeRO / DeepSpeed** | *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models* | 2020 | Discrepancies training to reduce redundancy. |
| **Megatron 3D Parallelism** | *Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM* | 2021 | System combination Tensor, Pipeline, Data Parallelism |

---

## Final summary: three technology main lines for large model training

```text
                              Large model training
                                  │
          ┌───────────────────────┼────────────────────────┐
          ▼                       ▼                        ▼
 ① How do you train a model?      ② How can models be fine-tuned?       ③ How can a big model work?
   Training Pipeline          Fine-tuning           Training Framework
          │                       │                        │
          ▼                       ▼                 ┌──────┴──────┐
    Pre-training          Full Fine-tuning          ▼             ▼
          │                       │            Megatron-LM     DeepSpeed
          ▼                       ▼                 │             │
     Base Model                  PEFT          TP / PP / DP      ZeRO
          │                       │             CP / EP       Stage 1/2/3
          ▼                       ▼
         SFT               Common PEFT Methodology
          │                       │
          ▼                       ▼
 Preference Alignment           LoRA
      /          \
     ▼            ▼
 RLHF / PPO      DPO
```

| Main | Core issues | Focused technologies |
|---|---|---|
| **Training Pipeline** | How'd you get that model? | Pre-training, SFT, RLHF/PPO, DPO |
| **Fine-tuning** | How can models be used at a low cost? | Full Fine-tuning, PEFT, LoRA |
| **Training Framework** | How does a supermodel train on a GPU cluster? | Megatron-LM, DeepSpeed, TP/PP/DP, ZeRO |

And finally remember:

> **Article 1: Pre-training  ⁇  SFT  ⁇  Preference Authority, which addresses "how models learn their abilities".**

> **Article 2: Full Fine-Twinning  ⁇  PEFT  ⁇  LoRA, which addresses "how little updates are made when fine-tuning".**

> **Article 3: Megatron-LM + DeepSpeed, which addresses "how to break a megamodel into GPU cluster training".**
