<!-- derived-from: 03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9E%B6%E6%9E%84%E4%BC%98%E5%8C%96%E4%B9%8B%E8%B7%AF_PositionEncoding_Attention_MoE.md -->

# Position, attention and experts

[English course](../../README.md) · [Chinese lesson](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/%E5%A4%A7%E6%A8%A1%E5%9E%8B%E6%9E%B6%E6%9E%84%E4%BC%98%E5%8C%96%E4%B9%8B%E8%B7%AF_PositionEncoding_Attention_MoE.md)

Position information helps a model track word order. Attention links related tokens. A mixture of experts routes each token to selected parts of the network.

**Discuss**  Which mechanism helps distinguish “A follows B” from “B follows A”?

---

> Core perspectives: The core architecture of the modern large model is optimized, with three parallel main lines of focus being observed:
>
>-   **Position Encoding:Token"Where / How far can I look?"** ------
>     Resolves the problem of serial location information and long context extrapolation.
> -   **Attention:Token"Who? / How?"** - Resolution of KV
>     Cache, context and Attention calculates the cost.
> -   **MoE:Token"Who's gonna take it?"** ------
>     Address the problem of synchronized costing increases following the expansion of model capacity.

------------------------------------------------------------------------

# Transport Is All You Need

**Papers**

- Vaswani et al. (2017). *Attention Is All You Need*. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).

> **Thesis id:** arXiv:1706.03762\
> **Title of paper:** Attention Is All You Need\
> **Author:** Ashish Vaswani, Noam Shazeer, Niki Parmar, etc., 2017\
> **Published:** 12 June 2017 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)

**Core views**

Transformer. **Attention Replaces RNN with Volume**It does not solve the problem by "no longer need serial order" but by giving it to the location code, turning the dependency to attention, so that training can run parallel to the sequence dimensions.

![Figure 1: Transformer Encoder - Decoding Structure](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-1706.03762-v3.0-figure-1.png)

*Figure 1 (page 3 of the original paper): Encoder left and Decoder right. Embedding on both sides is added to the location code; Add & Norm; Decoder's first layer of attention is wrapped in Add & Norm. Source:[Original paper PDF](https://arxiv.org/pdf/1706.03762).*

**1. General structure: Encoder understands, Decoder generation**

- **Encoder (case 6 floor)**: Each layer executes multiple head self-attentation, residual connection plus LayerNom, location by location FFN, residual connection plus LayerNom. It allows every location in the source sentence to see all sources token.
- **Decoder (6th floor)**: one more encoder-decoder attation. First made self-attendance only to create prefixes, then decoder to Query, encoder to output to Key/Value to read source sentences, and finally token to predict the next token via FPN.
- **Output Layer**: decoder top liner project to the vocabulary, and then get the probability of conditions via softmax. The target sequence moves to one right during training.

**2. Cooperation Encoding: Inflecting a disorderly focus**

Attention itself is insensitive to input scheduling, so Transformer sets position vectors token embeding **Add elements by elements**:\(x_{pos}=\mathrm{Embed}(token) + PE(pos)\). The papers are coded with a fixed chord:

$$
PE_{(pos,2i)}=\sin\!\left(pos/10000^{2i/d_{model}}\right),\quad
PE_{(pos,2i+1)}=\cos\!\left(pos/10000^{2i/d_{model}}\right)
$$

- Spectrum/chivio forms sin/cos at different frequencies; low-dimensional, high-dimensional and slow, and position is coded as a continuous, multiscale phase.
- Cosine forms allow relative shifts to be expressed in linear relationships and naturally extrapolated to lengths not seen in training; studies are also experimenting with learning position vectors, with similar results, and the positive cosine is selected to facilitate extrapolation.
- Attention: It is.**Absolute location encoding**; later, RoPE, AliBi, etc., are in a follow-up context and are not the conclusions of this paper.

**3. Attention: let token read other token by content**

Each token's hidden state is projected in three linear scenarios (Q,K,V \). (QK ⁇ T\) Gives a similarity to who I care about, softmax becomes weight, then weighted sum \ (V ⁇ ):

$$
\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V
$$

Of which \\(M\) is optional; decoder's future position \\(-info\) so that the probability after softmax is 0.\(1/ \sqrt){d_k}\) Prevents excessive accumulation of dimensions, saturation of softmax and weakening of gradients.

![Figure 2: Focus and multi-focus](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-1706.03762-v3.0-figure-2.png)

*Figure 2 (Page 4 of the original paper): The left is MatMul  ⁇  Scale  ⁇  (optional Mask)  ⁇ Softmax  ⁇  multiplies with V; the right image shows each head project Q/K/V, parallel calculation, and back-to-back linear projection. Source:[Original paper PDF](https://arxiv.org/pdf/1706.03762).*

**Multi-Head Attention(MHA)**

Single head can only establish relationships in one projection space. MHA let \\h\) head calculates in parallel with independent projection:

$$
\mathrm{MHA}(Q,K,V)=\mathrm{Concat}(head_1,\ldots,head_h)W^O
$$

$$
head_i=\mathrm{Attention}(QW_i^Q,KW_i^K,VW_i^V)
$$

Thesis Transformer-Base uses \\d_{model}=512/,\(h=8\),\(d_k=d_v=64\). The total projection dimension remains approximately\d_d{model}) So many do not simply multiply the calculation by eight; it's the value of allowing different heads to study different relationships in parallel.

Three roles:

- **Encoder self-attention**: Q/K/V are all from the current level of encoder, the context of the two-way integration source sentence.
- **Masked decoder self-attention**:Q/K/V from the generation prefix; causal mask ensures self-regressiveness.
- **Cross-attention**: Q from decoder, K/V from encoder; to retrieve input information when conditions are generated.

**FFN: Knowledge change per location**

Focus on "how token communicates"; FFN solves "how non-linear processing of each token gets information." The paper uses the same parameters and applies two layers of MLP to each location independently:

$$
\mathrm{FFN}(x)=\max(0,xW_1+b_1)W_2+b_2
$$

Base configuration to \\(d_){model}=512\rightarrow d_{ff}=2048\rIt does not mix sequence positions, so it can be completely parallel; but expansion and compression provide most of the non-linear capacity outside of attention. Modern LLM often replaces ReLU with GELU/SwiGLU, but that's subsequent evolution.

**5. Other non-negligible components**

- **Residual + LayerNorm**\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x) \\). The difference retains the original expression and improves the dissemination of the deeper gradient; the original paper is post-norm, and many modern LLMs are replaced by pre-norm.
- **Embeding and weight sharing**: source embedding, target embedding and pre-softmax linear layer sharing weights; embedding by \(sqrt{d_){model}) Zoom.
- **Regular**: use dropout (Base 0) on the sum of sublayer output, embedding and location encoding; use label moving \\ (\epsilon=0.d).
- **Training Settings**: Adam + specific warmup learning rate schedule \\(lr=d_){model}^{-0.5}\min(step^{-0.5},step\cdot warmup^{-1.5}) warmup is 4000 steps; these are original thesis training formulations, not part of the mathematical definition of Transformer.
- **Complexity**: Full attention per layer of time/space (O(n ⁇ 2d)\) has the advantage of having any two token dependencies of 1 length; this is also a bottleneck to optimize the continued targeting of the subsequent long context.

**Proceeds**

- **Parallel training and shorter dependencies.** relative to RNN, the whole sequence can be calculated in parallel; any token pair can interact directly with a layer.
- **The quality and cost of machine translation.** Thesis was obtained in WMT14, English and German. **28.4 BLEU**2 BLEU higher than the best results at the time (including endble); English-French monograph obtained **41.8 BLEU**With 8 GPU training 3.5 days.
- **Modularization becomes the successor LLM base.** Project Encoding, MHA, FFN, CRS and Causal Mask are common interfaces for subsequent Transformer variants.
- **Boundary.** Original full attention (O(n2)\\\) Cost and KV cache growth is expensive in long context; encoder-decoder is suitable for translation, and today's mainstream LLM returns often only keep decoderback.







# GPT-1: The starting point for the modern mainstream model "pre-training + fit"

## Source

- Radford, Narasimhan, Salimans, Sutskever (2018). *Improving Language Understanding by Generative Pre-Training*. [OpenAI PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf?file=language_understanding_paper.pdf).

> **Models:** GPT (usually GPT-1)  **Modeler:** OpenAI\
> **Title of paper:** Improving Language Understanding by Generative Pre-Training\
> **Author:** Alec Radford, Karthik Narasimhan, Tim Salimans, Ilya Sutskever,2018\
> **Published:** 2018 (OpenAI preprint; no exact first release date provided in this document)\
> **Original language:** [OpenAI PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf?file=language_understanding_paper.pdf)

## Core views

The importance of this paper is not in the size of the model, but rather in the establishment of the training paradigm that is still being followed by today's mainstream LLM:**Pre-training in self-regressive language models on a large number of unmarked text, followed by the adaptation of the same model with a small number of mission data.** It converts the "single model for each NLP mission" to "a genericly generated language model + very few task layers".

![Figure 1: GPT-1 pre-training model and mission fit](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/OpenAI-GPT-1-2018-figure-1.png)

*Figure 1 (Page 4 of the original paper): 12 floors decoder-only Transformer, with a pre-training target of next-token predation; the right display of classification, content, similarity and multi-selection questions are converted to a single token sequence, followed by the same Transformer and linear header. Source:[Original paper PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf?file=language_understanding_paper.pdf).*

### 1. Generating pre-training: learning generic skills from original text

\(U=\s){u_1,\ldots,u_n\}) Up, GPT-1 maximizes self-return as follows:

$$
\mathcal{L}_1(U)=\sum_i\log P(u_i\mid u_{i-k},\ldots,u_{i-1};\Theta)
$$

This is the basic form of the next-token presentation today. Thesis uses **decoder-only Transformer**: Masked self-attendation ensures that each location can read only the left context; word embedding is added to the learning position and the next token is projected after Transformer block.

### 2. Oversight fine-tuning: retaining the backbone with light tasking only

For labeled samples \\(x,y)\, remove the last expression and connect the linear output layer:

$$
P(y\mid x)=\mathrm{softmax}(h_l^m W_y)
$$

The author also uses the language model target as a fine-tuning aid: \\mathcal{L}_3=\mathcal{L}_2+\lambda\mathcal{L}It's a hunch: learning mission labels without immediately forgetting language patterns from pre-training.

### 3. Uniform input format: early form of Prompt thought

The paper did not rewrite the network for each type of job, but instead sequenced the structured input:

- **Inherent**:`[start] premise [delimiter] hypothesis [extract]`;
- **Similarity**: Encoding the two sentences in both reverse and positive order and combining them;
- **Multiple selections**: Construct for each candidate `[context; question; delimiter; answer]`, split and normalized.

It's not today's in-text learning, but it shows a very influential principle later:**Displays the task as a text sequence, which is processed by the Unified Language Model.**

### 4. Relationship to today ' s mainstream LLM

| GPT-1 (this paper)                               | The continuation of the modern mainstream LLM                                    |
| ------------------------------------------- | ------------------------------------------------------ |
| decoder-only, causal LM                     | Still the backbone of self-regressive models like GPT, Llama, Qwen, etc.            |
| No supervisory pre-training.                   | Develop as pretraining  ⁇  SFT  ⁇  optimisation/RLHF post-training links  |
| Harmonize Sequenced Inputs                              | Development of text interfaces to prompt, chat template, tool calling  |
| 12 Layers, 768 Hidden, 12 Heads, approximately 117 million parameters | Largely expanded size, data, context and post-training approach, but the basic direction remains unchanged |

A distinction is needed: RLHF, command fine-tuning, Transformer scaling law, MoE, context and tool callers are not presented in this paper; they continue to develop in the context of the "Universible Generable Pre-Training Models for Migration" paradigm.

## Proceeds

- **Validation of the generic pre-training model is preferable to the dedicated mission model.** Of the 12 missions studied, 9 were updating the best results at the time; summary reports show absolute increases of 8.9 percentage points, 5.7 percentage points and 1.5 percentage points, respectively, for the Stories Cloze, RACE and MultiNLI.
- **Substantially reducing the structural costs of mission migration.** The same backbone reduces mission-specific network design by sequencing input and light linear head covering four types of tasks.
- **Establish a follow-up route.** The zero-shot of GPT-2/3 and in-content learning, command fine-tuning and alignment training all rely on the basic idea of "first obtaining a strong generation afore-time, then text/training signal adaptation".
- **Boundary.** GPT-1 continues to rely mainly on the monitored fine-tuning of each target mission, with models and pre-training data much smaller than contemporary LLM; it is the original point of the paradigm and is not equivalent to today ' s complete chat model training programme.

-

# Scaling Laws for Neal Language Models: training in megamodels of gill planning

## Source

- Kaplan et al. (2020). *Scaling Laws for Neural Language Models*. [arXiv:2001.08361](https://arxiv.org/abs/2001.08361).

> **Thesis id:** arXiv:2001.08361\
> **Title of paper:** Scaling Laws for Neural Language Models\
> **Author:** Jared Kaplan, Sam McCandlich, Tom Henighan, Tom B. Brown, and others, 2020\
> **Published:** 23 January 2020 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2001.08361)｜[PDF](https://arxiv.org/pdf/2001.08361)

## Core views

The change in this paper is that the empirical question of whether a model is worth continuing to grow is translated into a quantitative relationship that can be extrapolated. The author measures cross-breath loss on the Transformer language model. \ (L\) and**Non embedding arguments** The relationship between \\(N), the number of training token\(D\), the amount of training calculated\(C\) found that they are smooth at a very broad scale.

### 1. Three foundations Scaling Law: N, D, C can predict loss

When the remaining resources are not a bottleneck, the paper proposes a similarity:

$$
L(N)\propto N^{-0.076},\qquad L(D)\propto D^{-0.095},\qquad L(C_{min})\propto C_{min}^{-0.050}
$$

The key here is "fully qualified": only one of the models, data or calculators is added, while the other two are not sufficient, the gains are cut off by bottlenecks.

![Figure 1: The law of arithmetic, the size of the data set and the number of parameters](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2001.08361-v2.0-figure-1.png)

*Figure 1 (page 3 of the original paper): Left-to-right shows a steady decline in the los with the increase in compute, dataset size, parameters; the near line below the logarithmic coordinates is the direct evidence of the aphrodisiac.[Original paper PDF](https://arxiv.org/pdf/2001.08361).*

- **N scaling**: a larger model can be reduced to a loss and a more sample efficacy.
- **D scaling**: More token has steady benefits, but if the model is too small, the data will not be fully used.
- **C scaling**Under a fixed training budget, the key is not blindly increased training steps, but rather the sharing of N with the amount of training.

### 2. Weak model shapes: prioritize total non-embedding parameters

The author changes the FFN width scale, width ratio, and size head dimension under a fixed \(\) and finds that the loss changes only in a small range; for example, a very wide range of changes can result in only small loss differences. The paper says that "the architecture is never important", but rather that it is in the context of its experiments with the Transformer family and rational areas.**The total size is a first-order variable with greater shape detail.**.

![Figure 5: Small impact of model shapes in fixed parameters](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2001.08361-v2.0-figure-5.png)

*Figure 5 (original paper, p. 8): FNN scale, width aspect ratio and head dimension, roses are usually only a few percentage points when they change on a wide scale.[Original paper PDF](https://arxiv.org/pdf/2001.08361).*

### Data bottlenecks and alignment: N and D have to be expanded together

The paper suggested two independent sources of error: limited model capacity and limited data. The constant amplification model would enter the proposed/data-limited area when fixed data volumes were in place; to remain close to optimal, the amount should increase significantly with the size of the model. The paper concluded that when the model was approximately eight times, the data would need to be approximately five times larger to avoid obvious data bottlenecks.

This is why "more parameters" cannot be discussed in isolation from the number of training tokens. Declines in losses, generalizations, and the adequacy of training are three different but mutually binding issues.

### 4. Compute-efficient training: fixed budgets are selected at the highest size and stopped early

The original conclusion of the paper is that under a fixed calculation budget, there is a computer-efficient frontier. The better strategy is training than training a small model to its full extent.**Larger models, less data used, stopped before harvest**; as a result of a larger model having fewer and more efficient sampling steps required to achieve the same performance.

![Figure 12: Best Model Size under Fixed Calculator](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2001.08361-v2.0-figure-12.png)

*Figure 12 (original paper 15): The left figure shows that deviation from optimal model size increases the calculus required; the right figure shows that smaller models require more training steps, while larger models require fewer stepps.[Original paper PDF](https://arxiv.org/pdf/2001.08361).*

The author's proposed copute-optimal relationship is about:

$$
N(C_{min})\propto C_{min}^{0.73},\qquad S_{min}(C_{min})\propto C_{min}^{0.03}
$$

That is, the additional calculus should be invested primarily in model size; the optimal training step is growing very slowly. This conclusion corresponds to the specific data, models and training set in this paper and cannot be applied to all training formulations without testing.

![Figure 14: Optimal allocation of resources with budgetary changes](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2001.08361-v2.0-figure-14.png)

*Figure 14 (original paper 16): The left figure shows the best model size rising rapidly with the calculation budget; the right figure shows the most refined step growth at a very slow pace.[Original paper PDF](https://arxiv.org/pdf/2001.08361).*

### 5. How to understand Chinchilla correctly

**Chinchilla (Hoffmann et al., 2022) is a follow-up and not a conclusion.** It produces a more "data-full" compute-optimal ratio under different experimental settings, and amends the practical recommendation in the Kaplan paper that training should be stopped significantly and early. The common denominator is that the best training must be combined in determining parameters, token and calculations; the difference is that the specific index and matching is affected by the scope of the experiment, the training budget and the duplication of data.

## Proceeds

- **Pre-training is predictable.** Use a small sweep to combine (L(N,D,C)\) and then estimate the target for big training, the ross and resource requirements, to reduce the risk of error in large-scale training.
- **There is a common language for resource allocation.** Parameters, Tokens, and Compute become the three-dollar coordinates for planning pre-training, rather than only comparing the size of the parameters.
- **This is why the scale is working.** The scalding is still smooth across several orders of magnitude, indicating that the scaling models, data and calculations are not purely random engineering bets.
- **Important borders.** This paper measures a language model, cross-entropy, which does not directly introduce all downstream capabilities, reasoning abilities or safety, which are also scaled down strictly by the same index; structure, data quality, optimizers and rating distributions also change specific curves.

-



# Transformer 's 3 Core Optimized Main Thread Overview

### Core Optimizing Main Line

``` text
                         Modern LLM
                             │
       ┌─────────────────────┼─────────────────────┐
       │                     │                     │
       ▼                     ▼                     ▼
Position Encoding         Attention             FFN / MoE
   "Where?"               "Look who's here."               "Who's counting?"
       │                     │                     │
      RoPE                  MHA                 Dense FFN
       │                     │                     │
   RoPE Scaling       ┌──────┴──────┐       ┌──────┴──────┐
       │              │             │       │             │
      YaRN        DeepSeek         Qwen  DeepSeek        Qwen
       │              │             │       │             │
 Partial / mRoPE     MLA           GQA   DeepSeekMoE      MoE
       │              │             │       │             │
       │             DSA           GDN      │             │
       │              │             │       │             │
       │          CSA / HCA        QSA      │             │
       ▼              ▼             ▼       ▼             ▼
    Look away, don't exist/Less counting. Linear./Rare multiple parameters/Less activated  Sparse Experts
```

------------------------------------------------------------------------------------------
| Structure component              | Questions answered               | Representation of technology                        | Main objectives           |
| --------------------- | ------------------------ | ------------------------------- | ------------------ |
| **Position Encoding** | Where's Token, how far away? | RoPE, YaRN, Partial RoPE, mRoPE | **Look away.**         |
| **Attention**         | Token, who should I look at? What do you think? | MHA, GQA, MLA, DSA, GDN, QSA    | **We're missing it. We're missing it.**     |
| **FFN / MoE**         | Token, what parameters do you have to deal with?   | Dense FFN, MoE, DeepSeekMoE     | **Multiple Parameters, Less Activated** |

There are three words to remember:

> **Profile Encoding: Where / See how far**\
> **Attention: Look who / How**\
> **MoE: Who counts?**

------------------------------------------------------------------------

# Part I: Development Encoding Technology Evolution

## I. Why does Transformer need a location code?

The Attention itself does not know the order of Token, and therefore additional order and relative distance information is required.

Original Transformer **Sinusoidal Positional Encoding**:

``` text
Token Embedding
      +
Position Encoding
      │
      ▼
Transformer
```

**Papers**

-   Vaswani et al., **Attention Is All You Need**\ https://arxiv.org/abs/1706.03762

**Thesis reads:**

> **Vendor:**Google Brain / Google Research\
> **Thesis id:** arXiv:1706.03762\
> **Title of paper:** Attention Is All You Need\
> **Author:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, etc., 2017\
> **Published:** 12 June 2017 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)

**Core views**

Attention is naturally insensitive to input token: exchange two tokens without location characteristics, and attention cannot be distinguished. Transformer therefore enters embedding on encoder and decoder**Element-by-Element Location Encoded (PE)**"What is the content" and "where is it?"

- **The original paper was coded with a fixed sine/cosine.** Right Location `pos` Indexes to dimensions `i`:

  `PE(pos, 2i) = sin(pos / 10000^(2i/d_model))`\
  `PE(pos, 2i+1) = cos(pos / 10000^(2i/d_model))`.

- **Different dimensions correspond to different frequencies.** The HF dimensions distinguish between adjacent locations, with low frequency dimensions representing a change in position at a longer scale; the total dimensions together give a continuous absolute position.

- **The relative position can be expressed by linear relationships.** The motivation for the paper is: to impose arbitrary deviations `k`,`PE(pos+k)` _Other Organiser `PE(pos)` , which allows attention to be studied in relation to relative distance.

- **Fixed PE has a similar effect to learning PE.** The author also tested the results of the test, which were similar to the sine code; the sine code was selected because it theoretically could be extrapolated to the length of the sequence not seen during the training.

![Figure 1: Position code for Transformer adds the position indicated in input](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-1706.03762-v2.0-figure-1.png)

* Location code added to the bottom of Encoder / Decoder, input embedding; it is not an independent session module, but is part of the sequence expression.*

**Proceeds**:

- **Let's focus on the whole world to understand the sequence.** It is not necessary for RNN to be gradually retrogressed or for CNN to be partly condensed, and it is possible to distinguish between different orders such as "dog bite" and "human bite dog".
- **Support for parallel training.** PE is added to all token embedding at once without time-step-dependent; Transformer can still calculate the whole sequence in parallel.
- **With an extra long drive.** The fixed function does not have the maximum position limit of the learning table, and therefore automatically covers a longer position than is the case for the learning table; the actual effects are still subject to training data, attention calculation and task distribution.
- **The follow-up approach complements the evolution.** Subsequent programmes such as RoPE, AlaiBi, relative location bias, etc., are not the conclusions of this paper; they are mainly designed to further improve the thrust and relative location signals from the long context.



## ROPE: Rotating absolute positions to relative position signals in attention

Modern LLM, massive turn. **RoPE(Rotary Position Embedding)**. RoPE injects position information by rotation in Query / Key space:

``` text
Q ──→ Rotary Transform(position)
K ──→ Rotary Transform(position)
             │
             ▼
       Attention Score
     Can not open message
```

**Papers**

-   Su et al. (2021). *RoFormer: Enhanced Transformer with Rotary Position Embedding*. [arXiv:2104.09864](https://arxiv.org/abs/2104.09864).



> **Thesis id:** arXiv:2104.09864\
> **Title of paper:** RoFormer: Enhanced Transformer with Rotary Position Embedding\
> **Author:** Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu,2021\
> **Published:** 20 April 2021 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2104.09864)｜[PDF](https://arxiv.org/pdf/2104.09864)

**Core views**

RoPE does not add position vectors directly to token embedding, but imposes a two-dimensional rotation to each of Query, Key and each of the channels that are located. The Attention points are thus based only on location.**Relatively ill position**.

- **Two-dimensional channel pairs is a twilight rotation.** Yes. `i` Right channel. `(x_2i, x_2i+1)`Location `m` Angle `mθ_i` Rotation:
  `R(mθ_i) = [[cos(mθ_i), -sin(mθ_i)], [sin(mθ_i), cos(mθ_i)]]`.
- **Rotate only the queens and kings.** Calculate before it is calculated, it will `q_m` ♪ Turn into ♪ `R_m q_m`, will `k_n` ♪ Turn into ♪ `R_n k_n`;thus the internal equivalent is `q_m^T R_(n-m) k_n`, position information by margin `n-m` Enter attention score.
- **Multi-frequency encoded distance.** Different paths are used differently. `θ_i`, multi-scale frequency similar to the sine position code; distinguishable phase relationships can be formed from close and remote distances.
- **Location takes effect at the Attention Calculator.** Compared to absolute PE, which pollutes token, then learns its own position relationship from a subsequent layer, RoPE matches the relative distance with the QK, so it suits the core operation of "who should care about whom" for your attention.

![Figure 1: relative position rotation mechanism for RoPE](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2104.09864-v2.0-figure-1.png)

*Situation-related rotation maps the absolute position to the 2D channel of Q/K; the internal volume of the two positions can be converted into a relatively shifting rotation.*

**Proceeds**

- **The relative distance is naturally taken into account.** This provides a clear mathematical structure for sequencing and distance modelling without the need to design additional relative position tables or bias items.
- **Achieving lightness.** The RoPE does not change the focus backbone matrix multiplication, only reorders the elements with the sin/ cos grouping on Q/K, so it is directly embedded in the regular Transformer.
- **Structural basis for long push.** It is a defined function, not limited by the length of the learning position table; however, the effects of the actual long context are still influenced by the length of the training, frequency base and model size.
- **The subsequent context technology is complementary.** The NTK scaling, YaRN, RoPE plug-in, etc., are subsequent modifications of the super-train length and cannot be considered as validated conclusions from the original paper.

------------------------------------------------------------------------

## III. YARN: A context window for an efficient extension of the large language models

When the length of the training does not match the length of the deployment, a problem arises with regard to the subject of training:

``` text
Training:
0 ─────────────────── 32K

Deployment:
0 ───────────────────────────────────── 128K / 1M
```

So there's RoPE Scaling. YaRN is one of the ways:

``` text
RoPE
 │
 ▼
RoPE Scaling
 │
 ▼
YaRN
 │
 ▼
Long Context
```

**Papers**

-   Peng, B. et al. *YaRN: Efficient Context Window Extension of Large Language Models*, arXiv:2309.00071,2023.[arXiv Summary Page](https://arxiv.org/abs/2309.00071)｜[PDF](https://arxiv.org/pdf/2309.00071)



> **Thesis id:** arXiv:2309.00071\
> **Title of paper:** YaRN: Efficient Context Window Extension of Large Language Models\
> **Author:** Bowen Peng, Jeffrey Quesnelle, Honglu Fan, Enrico Shippole,2023\
> **Published:** 31 August 2023 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2309.00071)｜[PDF](https://arxiv.org/pdf/2309.00071)

**Core views**

- **Problem: The "location scale" of the RoPE model will cross the border.** Model pre-training only shows a series of lengths \\(L\); when the context is pulled directly to (L'\), the phase mode of RoPE 's rotational position code (RoPE) falls outside the training distribution and the long text capability is significantly degraded.
- **YaRN's claim is not that all the dimensions of the position should be scaled up without discrimination.** It consolidates the existing position plug-in (PI) and NTK-aware plugins into a line and proposes **NTK-by-parts**: Division of wavelengths according to the RPE dimensions. Short wavelengths are maintained to maintain local relative positions; long wavelengths are inserted to fit longer global positions; the middle area is smoothed.
- **And it's in line with the concentration temperature scaling.** The paper referred to this combination as YaRN, which made the distribution of attention more stable after the extension of length; the core was to address both "how the frequency of location changes" and "how the attention score calibrates".

![Figure 1: Methodological relational chart from RoPE to YaRN](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2309.00071-figure-1.png)

*YaRN's methodal connection. The RoPE receives YARN through two lines of information, namely, Project International and NTK-aware, which are sent to NTK-by-Parts, which are processed in dimensions; and, finally, insert the reference text type Scaling.*

**Proceeds**

- **(c) Expansion of training in more provincial contexts.** Thesis reported that YaRN required approximately less training token to achieve the same effect than the previous method **10 times**There's about a few training steps. **2.5 times**;in less than the original pre-training data approximation **0.1%** These are the results of the papers set out in its LLAMA and other experiments.
- **It makes the long context more operational.** It translates the high-cost issue of "teaching a long window model" into relatively light-weight RoPE parameter adjustments and minor fine-tuning of a small number of long text, providing common thinking for the engineering practice of subsequent long context models.
- **Supporting a certain degree of non-division extension.** It was also suggested that Dynamic-YaRN: the dynamic scaling of reasoning could extend the context window to more than twice the original without fine-tuning; however, the actual length of available time still depended on model, task and long text assessments.
- **Boundary: Longer is not equal to free calculation.** YaRN is mitigated by an extrapolation of location codes and training efficiency; the presence and calculation of standard full attention will continue to grow rapidly with the length of the sequence, and thus often need to be matched with efficient attention, KV Cache or a thin/scattered mechanism.

------------------------------------------------------------------------

## DeepSeek: RoPE and MLA co-design

The MLA of DeepSeek-V2/V3 cannot be understood completely out of the location code. The MLA indicates a low compression of content while retaining position relations with the decorated RoPE branch:

``` text
                 Hidden State
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
      Content Part             Position Part
          │                       │
 Low-Rank Compression             RoPE
          │                       │
          ▼                       ▼
      Latent KV              Positional Key
          │                       │
          └───────────┬───────────┘
                      ▼
                     MLA
```

The core is:

> **The content indicates responsibility for compression and the location branch is responsible for retaining relative location information.**

### Papers

-   **DeepSeek-V2**\ https://arxiv.org/abs/2405.04434
-   **DeepSeek-V3 Technical Report**\ https://arxiv.org/abs/2412.19437

------------------------------------------------------------------------

## V. Qwen: RoPE  ⁇ YARN  ⁇  mROPE / Partial RoPE

The location code route for Qwen can be summarized as:

``` text
RoPE
 │
 ├────────→ RoPE Scaling
 ▼
YaRN
 │
 ├────────→ Long Context
 ▼
Partial RoPE
 │
 ├────────→ Part dimension shoulder rotation location code
 ▼
mRoPE
 │
 └────────→ Text / Image / Video Multimodular Position Modelling
```

### mRoPE

Use of the Qwen-VL series **Multimodal Rotary Position Embedding**, split a multi-modular position into time and spatial dimensions:

``` text
                 mRoPE
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
    Temporal     Height       Width
```

To enable text, pictures and videos to enter a unified location modelling system.

### Information

-   **Qwen2-VL Technical Report**\ https://arxiv.org/abs/2409.12191
-   **Qwen3 Blog**\ https://qwenlm.github.io/blog/qwen3/
-   **Qwen3 Technical Report**\ https://arxiv.org/abs/2505.09388

**Papers**

- Qwen Team et al. (2025). *Qwen3 Technical Report*. [arXiv:2505.09388](https://arxiv.org/abs/2505.09388).



Qwen3 and mROPE: Keep the RoPE relative distance advantage for multi-dimensional position

> **Models:** Qwen3  **Modeler:** Qwen / Ali Baba Group\
> **Thesis id:** arXiv:2505.09388\
> **Title of paper:** Qwen3 Technical Report\
> **Author:** An Yang, Afeng Li, Basong Yang, Binyuan Hui, etc., 2025\
> **Published:** 14 May 2025 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2505.09388)｜[PDF](https://arxiv.org/pdf/2505.09388)

**Core views**

mRoPE (Multitimodal Rotary Cooperation Embeding) aims to extend the RPE from a single-text sequence position to a multi-dimensional position: text token primarily follows a one-dimensional sequence number; image / video token can encode the coordinates of time, height, width, etc., at the same time. It gives attention to relative position signals on different axes.

- **The basic algorithm is still RoPE.** Q/K rotates on the two-dimensional channel; unlike normal RoPE, mRoPE allocates the route group to multiple axes, rather than using single position id.
- **Distribution of coordinates by quartile.** Text token uses a one-dimensional position; visual token uses time and space coordinates. In mixed input, position ID is constructed to enable the model to recognize both the text order and the relative relationship between the image grid and the video frame.
- **The relative position is still expressed by the rotation differential.** The QK phase differential for each axis should be the relative deviation on the axis, so the model can learn such relationships as " one frame next to the other " .
- **It's part of model design.** mRoPE is not an additional module to be added to the reasoning, but a code code for generating Q/K; needs to be configured in line with visual tokenization, serialization and context policy.

**Proceeds**

- **Harmonize text and visual sequences.** The same Transformer concentration handles text, image and video token without crushing 2D / 3D space relations into any one-dimensional sequence.
- **More suitable for a multi-modular long context.** Relative coordinate relationships are continuously provided by the rotation structure, which supports matching across token, across the Patch, and across the frame.
- **Keeps the RoPE's realization advantage.** Q/K rotations can be efficiently achieved and combined with conventional attention kelnels, without relying on a large, visible list of locations.
- **Boundary: The long context is not automatically resolved.** The actual extrapolation of mROPE depends on the training range, frequency configuration, visual token number and context extension strategy; the different axes achieved will have a direct impact on the position-id rules.

------------------------------------------------------------------------

# Part II: Attention technology evolution

## Common starting point: Attention Is All You Need: Multi-Focal Attention (MHA)

MHA (Multi-Head Attention) from Transformer:

``` text
Q1 ───────────→ K1 / V1
Q2 ───────────→ K2 / V2
Q3 ───────────→ K3 / V3
...
Qn ───────────→ Kn / Vn
```

**Papers**

- Vaswani, A. et al. *Attention Is All You Need*, arXiv:1706.03762,2017.[arXiv Summary Page](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)



> **Thesis id:** arXiv:1706.03762\
> **Title of paper:** Attention Is All You Need\
> **Author:** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin,2017\
> **Published:** 12 June 2017 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/1706.03762)｜[PDF](https://arxiv.org/pdf/1706.03762)

**Core views**

- **There's a focus first.** Query \\ (Q ⁇ ), keep \\ (K\), value \\ (V\) calculated as:
  $$
  \operatorname{Attention}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
  $$
  \(QK^\top\) Gives a fraction of "The current token should look at which token"; softmax turns it into a weight; weights to (V\) weight the sum. divided by (\sqrt){d_k}) can inhibit the softmax saturation caused by excessive accumulation of high-dimensional points.

- **MHA Key: Create multi-group projection for the same group of inputs, with parallel attention.** No. (i) Head is not a direct share of raw (Q,K,V\), but project to its own subspace:
  $$
  \operatorname{head}_i=\operatorname{Attention}(QW_i^Q,KW_i^K,VW_i^V)
  $$
  The output of all the heads is spelled and then re-enacted by a linear projection:
  $$
  \operatorname{MultiHead}(Q,K,V)=\operatorname{Concat}(\operatorname{head}_1,\ldots,\operatorname{head}_h)W^O
  $$

- **The meaning of "multiple" is a variety of perspectives of concern.** Different heads can be divided in different expression subspaces, different location relationships; the weighted average of individual heads may mix multiple relationships, while multiple heads are modelled separately and then integrated.

- **The configuration of the original paper.** Transformer base uses headers, \d_(h=8\){model}=512/\, each head \(d_k=d_v=64\). Because each dimension is reduced to the total dimension \(1/h\), the total calculated amount is roughly the same as the individual full dimension attention.

- **The mask is a necessary condition for the code decoder MHA.** In self-regression generation, set the attention score for the future position to 0, and avoid the following token view.

![Figure 2: Focus and multi-focus](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-1706.03762-figure-2.png)

* Shows how a focus is exported by a matrix multiplication, zooming, optional mask and softmax on the left; shows multiple independent linear projectors running in parallel with the focus head, and then Concat is integrated through a linear layer.*

**Proceeds**

- **It is more expressive than merely "broadening."** Multiple heads allow the model to retain different types of relying signals at the same time, avoiding a concentration distribution that covers the full semantic, syntax and locational relationship; this is the main design motive for MHA compared to one-sided attention.
- **It applies to three focus points.** The same MHA module can be used for encoders self-attention, decoding and encoder-cross-attention, except that \\(Q,K,V\) does not come from the same source as if the mask was applied.
- **Balancing parallels with costs.** Each token's attention to all locations can be calculated in parallel by a matrix multiplication; the original paper brought multiple total costings closer to one-dimensional attention by lowering the monodimensional dimension.
- **Borders: The attention matrix continues to grow again with length.** MHA has improved the division of labour, but the standard is still in need of full attention.\tises n') associated with the visible and calculated pressure of a long sequence that has not been removed by the MHA itself.



As Context grew:

``` text
Context Length ↑
       │
       ├────────→ KV Cache ↑
       └────────→ Attention Compute ↑
```

So, attention, optimisation is about two core issues:

1.  **KV, can you save it?**
2.  **Attention can you count less?**

------------------------------------------------------------------------

## II. DeepSeek Attention

### DeepSeek:MHA → MLA → DSA → CSA/HCA

``` text
MHA
 │
 │ Complete KV
 ▼
MLA
 │
 │ Compression KV
 ▼
DSA
 │
 │ Choose Important History Token
 ▼
CSA + HCA
 │
 │ Compression
 │ + Sparse / Dense
 ▼
Hybrid Attention
```

#### DeepSeek-V2: MLA(Multi-head Latent Attention)

``` text
MHA:
K / V ───────────────→ KV Cache

MLA:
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

**Papers / Items**

-   **DeepSeek-V2**\ https://arxiv.org/abs/2405.04434
-   DeepSeek-V2 Official Project \ https://github.com/deepseek-ai/DeepSeek-V2



**DeepSeek-V2: KV Cache compression around MLA**

> **Thesis id:** arXiv:2405.04434\
> **Title of paper:** DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model\
> **Author:** DeepSeek-AI, Aixin Liu, Bei Feng, Bin Wang and others, 2024\
> **Published:** 7 May 2024 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2405.04434)｜[PDF](https://arxiv.org/pdf/2405.04434)

**Core views**

- **MLA (Multi-head Late Attention) addresses KV Cache, not attention itself.** K/V of history token is read at every step of the regression generation; standard MHA is the complete K/V cache of each layer, each head, and visible occupancy and bandwidth reading in the context becomes a reasoning bottleneck.
- **Core action: Compress K/V to a low-dimensional center.** For each history token, MLA does not cache all head \\(K,V\) but project first to share KV \\(c_t ⁇ ){KV}\ , only the last is saved in the reasoning; attention needs to be calculated before the key/value components are obtained from the top projection.
- **Why do you call it "latent attention"?** Cache object changes from a "Face Head multiple K/V grid" to a low-integral variable that carries its main information. If\(d_c\) is the total dimension of a lotent dimension, much smaller than the total dimensions of all head K/V, the size of the cache is reduced by a dimension.
- **Rope can't be directly and lowly absorbed.** The rotation of the position will make the projection matrix relevant to the location, preventing the consolidation of the projectile before the reasoning, as is the normal low-strength breakdown. MLA thus decompositions the RPE part: the content-related K/V is compressed with the content, and the smaller RPE key/query branch is calculated and cached separately, thus preserving position modelling.
- **MLA is not the same as MoE.** MLA reduces the KV bandwidth and display of reasoning; DeepSeekMoE in the first half of the chart is the FPN thinning used to reduce the active calculation of each token. Together, they constitute the efficiency design of DeepSeek-V2, but this document focuses on MLA.

![Figure 2: MLA and Cache Object in DeepSeek-V2](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2405.04434-figure-2.png)

*Figure 2 (original paper 5 p.): The second part is MLA. The shadowed mark is the contents that were cached during the reasoning: \ (c_t ⁇ ){KV}\ \ \ \ \ possible RoPE key; they replace the complete K/V cache of each head in the standard MHA. The first half of DeepSeekMoE indicates another efficiency route for the model. The source:[Articles PDF](https://arxiv.org/pdf/2405.04434#page=5).*

**Proceeds**

- **Large compression long context KV Cache.** Paper relative to DeepSeek 67B Report KV Cache Decrease **93.3%**. This directly releases the visibility and reduces the data transfer required to read history at each step.
- **Raises the generation of swallowing.** In the same comparison, maximum generation throughput up to **5.76 times**; this corresponds to KV Cache 's reduction because the decoder phase is often limited by memory bandwidth rather than pure arithmetic.
- **Avoids a single path compromise for MQA/GQA.** MQA/GQA may reduce head KV expression capacity by sharing KV head compression caches; MLA is converted to combined compression KV in continuous space, and the paper reports that it maintains a strong performance while achieving CV compression.
- **Boundaries: Proceeds depend on low dimensions and realization.** Latet loses information at a small scale and reduces compression gains at a large scale; at the same time, MLA does not eliminate all calculations of the increase in standard attention with the length of the sequence, and the ROPE decoupling branch still needs to be saved. 93.3% of the paper is compared to 5.76% of the specific model, hardware and the resulting comparison.

------------------------------------------------------------------------

#### DeepSeek-V3.2:DSA(DeepSeek Sparse Attention)

The DSA (DeepSeek Sparse Act) further addresses the long context at costing, filtering first, and then actuarial context:

``` text
                   Query
                     │
                     ▼
              Lightning Indexer
                     │
              Relevance Score
                     │
                     ▼
          Important Historical Tokens
                     │
                     ▼
              Sparse Attention
```

Thus, it can be noted that:

> **MLA = saved**\
> **DSA = undercount**

**Papers**

- DeepSeek-AI et al. (2025). *DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models*. [arXiv:2512.02556](https://arxiv.org/abs/2512.02556).



> **Models:** DeepSeek-V3.2  **Modeler:** DeepSeek-AI\
> **Thesis id:** arXiv:2512.02556\
> **Title of paper:** DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models\
> **Author:** DeepSeek-AI, Aixin Liu, Axue Mei, etc., 2025\
> **Published:** 2 December 2025 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2512.02556)｜[PDF](https://arxiv.org/pdf/2512.02556)

**Core views**

The DSA (DeepSeek Sparse Attention) is formally adopted in DeepSeek-V3.2. Its core is not to allow each query to do its full attention with all history, but to:**A few of the most relevant KVs from the long history are selected with a light indexer, which allows for precise attention.**

- **Lightning Indexer: fast scores for history token.** Calculate index fractions for query token (h_t) and history (h_s){t,s}It uses a small amount of head, which can be achieved by FP8 in order to judge "who should look" at a cost far below the primary attention.
- **Top-k Select: Press token instead of a fixed block.** Each query independently selects the highest KV entry, so you can hit the key information directly from a distance; not just the nearest position, as the slide window does.
- **In MLA, land in MQA mode.** The selected MLA field KV is shared between multiple query heads of a query token that meets the requirement of efficient Kernel for sharing KV; the main focus is only on the selected entries.
- **Impersonate a dense focus, then switch it away.** Trains to freeze the main model, allowing indexer to keep a close focus distribution with KL dispersion; then toop-k and combine training. The thin phase of the paper selects each query **2048** KV token.

![Figure 2: DSA Structure in MLA](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2512.02556-figure-2.png)

*The green path is DSA. Lightning Indexer scores candidate history token, Top-k Selector selects a small number of KV entries and then sends them to Multi-Query Attention core module.*

**Proceeds**

- **The focus of attention has changed from (O(L ⁇ 2) to (O(Lk)).** (L) For serial length, (k \ll L) is the selected number of tokens per query. Indexer still has (O(L ⁇ 2) level, but the author points out that its calculations are far lower than the original MLA ' s primary attention and therefore the cost of the context to the end longer has decreased significantly.
- **The reduction in the cost of reasoning under the length of 128K is significant.** The paper in the chart of the H800 cluster estimated at $2/GPU hours, prefilling costs for 128K positions were approximately **$0.70/million token** Down to **0.23**Decode the contract. **2.2** Down to **0.27**About. **3×** and **8×** . The figure is influenced by hardware, realization and cost assumptions.
- **Maintaining context capability.** The authors report that the DSA version does not observe substantial degradation in short, long context tasks compared to DeepSeek-V3.1-Terminus; it is 4 points higher in AA-LCR3 reasoning. This conclusion is derived from the assessments and settings listed in the paper, and is not equivalent to the absence of any of the tasks.
- **Budgets for training and deployment are set aside for longer contexts.** When calculations no longer treat all history token equally, there is greater scope for long sequence reasoning, service costs and the ability of post-training to calculate.

------------------------------------------------------------------------

#### DeepSeek-V4: CSA + HCA mixed attention: CSA search, HCA extreme compression

DeepSeek-V4 further develops Hybrid Attention:

``` text
                   DeepSeek-V4
                        │
                Hybrid Attention
                        │
           ┌────────────┴────────────┐
           ▼                         ▼
          CSA                       HCA
 Compressed Sparse          Heavily Compressed
    Attention                  Attention
       │                          │
Sequence Compression      Heavy Compression
       +                          +
      DSA                  Dense Attention
```

The route evolved from simple KV Compression to:

``` text
KV / Sequence Compression
        +
Sparse Attention
        +
Dense Attention
        +
Hybrid Architecture
```

**Papers**

- DeepSeek-AI et al. (2026). *DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence*. [arXiv:2606.19348](https://arxiv.org/abs/2606.19348).



> **Models:** DeepSeek-V4-Pro / DeepSeek-V4-Flash  **Modeler:** DeepSeek-AI\
> **Thesis id:** arXiv:2606.19348\
> **Title of paper:** DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence\
> **Author:** DeepSeek-AI, Anyi Xu, Bangcai Lin, etc., 2026\
> **Published:** 26 April 2026 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2606.19348)｜[PDF](https://arxiv.org/pdf/2606.19348)

**Core views**

DeepSeek-V4's mixed attention isn't running both at the same level, but at the same time.**Intersperse CSA with HCA (Healthy Compressed Action)**The former retains a remote search capability related to content, while the latter provides a low-cost, long-range summary with more radical compression.

- **CSA = compressed + thin search.** Press every (m) token KV into one entry, then use Lightning Indexer and top-k elector to select the most relevant KV from the compressed entry, and finally make Shared-KV MQA.
- **Slides back local details.** CSA will collide the selected remote compression KV with a group of original slide windows KV so that the model can retrieve information from a distance and does not depend on the size of the particle close to the token because of the compression loss.
- **HCA = heavier compression layer.** HCA also goes ahead token-level company, but combines each (m'>>m) token into a KV entry; it**No more DSA top-k thin selection**, instead you use a very small amount of KV compression to make MQA and to close a slide window KV to maintain local details. The m'=128 in V4-Pro is much larger than the m =4 of CSA.
- **It's a layer of complementarity, not a choice.** V4 Intersects between CSA and HCA: CSA handles "what remote content should be looked at" and HCA provides "low-cost overview of long-term history". CSA in V4-Pro configuration (m=4), top-k=1024, HCA (m'=128) and uses 128-tokeen slider branch.

![Figure 3: CSA compression, selection and local windows](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2606.19348-figure-3.png)

*Figure 3 (original paper, p. 9): CSA first compresses KV token; Lightning Indexer scores the compression entry, Top-k Seller selects remote KV; while keeping the slide window KV and putting it together and sending it to Shared Key-Value MQA. Source:[Articles PDF](https://arxiv.org/pdf/2606.19348#page=9).*

![Figure 4: Extreme KV compression of HCA](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2606.19348-figure-4.png)

*Figure 4 (Page 11 of the original paper): HCA presses a long section of KV token into a small number of Heavily Compressed KV Entries without going through indexer/top-k; these rough global particle size memories are collided with Sliding Windows KV Entries and then enter Shared Key-Value MQA.[Articles PDF](https://arxiv.org/pdf/2606.19348#page=11).*

**Proceeds**

- **Millions of context token decode significantly lighter.** Under 1M subject, paper report DeepSeek-V4-Pro compared DeepSeek-V3.2 to just **27%** The list of token references to FLOPs, KV Cache **10%**;appointment **3.7×** Lower Calculating **9.5×** Smaller KV Cache.
- **Let millions of token become conventional.** The CSA "compression before top-k" avoids focusing on the entire history, while HCA reduces the cost of keeping information on a long-term basis; together, they push the extra-long context from an occasional large task to a sustainable service scenario.
- **The size and efficiency of the model can be combined.** DeepSeek-V4-Pro is 1.6T total parameter, 49B activated, V4-Flash is 284B total parameter, 13B activated; both support 1M const and complete post-training after 32T+token pre-training.
- **Boundary: Compression is the choice of information and not the non-destructive storage.** CSA mitigates the loss of information by thinning search and local slide windows, and HCA is used for more crude long-term memory; the final expression is the degree of detail required to rely on compression rates, top-k, inter-layer matching and tasks.

------------------------------------------------------------------------

## III. Qwen Attention

### Qwen:MHA → GQA → GDN → QSA

``` text
MHA
 │
 ▼
GQA
 │
 │ KV Sharing
 ▼
GDN
 │
 │ Linear / Recurrent
 ▼
QSA
 │
 │ Sparse Attention
 ▼
GDN + QSA
 │
 ▼
Hybrid Attention
```

#### GQA: Query from MHA checkpoint training group Transformer

``` text
MHA:

Q1 → K1 V1
Q2 → K2 V2
Q3 → K3 V3

GQA:

Q1 ─┐
Q2 ─┼──→ K1 V1
Q3 ─┘
```

Nature:

> **Multiple Query Head shares KV Head, thus reducing the bandwidth pressure on KV Cache and Decode memory.**

**Articles / Official information**

-   **GQA**\
    https://arxiv.org/abs/2305.13245
-   **Qwen3 Blog**\
    https://qwenlm.github.io/blog/qwen3/
-   **Qwen3 Technical Report**\
    https://arxiv.org/abs/2505.09388

**Papers**

- Ainslie, J. et al. *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*, arXiv:2305.13245,2023.[arXiv Summary Page](https://arxiv.org/abs/2305.13245)｜[PDF](https://arxiv.org/pdf/2305.13245)



> **Thesis id:** arXiv:2305.13245\
> **Title of paper:** GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints\
> **Author:** Joshua Ainslie, James Lee-Thorp, Michiel de Jong, Yury Zemlyanskiy, Federico Lebrón, Sumit Sanghai,2023\
> **Published:** 22 May 2023 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2305.13245)｜[PDF](https://arxiv.org/pdf/2305.13245)

**Core views**

- **GQA is the continuum between MHA and MQA.** \(H\) has a query head, \(G\\) KV head: (G=H\) is the MHA of each independent KV; (G=L) is the MQA of all query heads sharing the same KV group; ( ⁇ G<H\) shares a group of query heads \(K,V\), or GQA.
- **The core value is proportionally reduced KV Cache.** MHA needs to save KV for head(); GQA only saves group\((G\) so KV Cache 's volume and related reading and writing volume is about MHA at the time of deduction. It mitigates the visible bandwidth bottlenecks of the self-regressive decode, not changes the basic calculation of full attention.
- **Another methodological contribution is "uptraining".** No start-up training required: first, the K/V projection matrix of the same group of former MHA checkpoint is digitized and is shared with K/V of GQA/MQA; then continue training a small section of the original pre-training formulation to adapt the model to the new structure. The paper reports on the amount calculated using the original pre-training. **5%**.
- **Why don't you just pick MQA?** MQA presses all KVs into a group, which is fast, but reduces model capacity more significantly. GQA retains multiple groups of KVs for most of the mass with a small extra bandwidth, so it can select \\(G\).

![Figure 2: KV sharing between MHA, GQA and MQA](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2305.13245-figure-2.png)

*Figure 2 (original paper p. 2): each query head on the left MHA has a separate K/V; all query heads on the right MQA share a K/V; and the middle GQA groupes by query head, shares a group K/V.[Articles PDF](https://arxiv.org/pdf/2305.13245#page=2).*

**Proceeds**

- **Quality close to MHA, speed close to MQA.** In the author 's T5-XXL experiment, the MHA-XXL reasoning time is **1.51 s/s sample**;MQA-XXL is **0.24 s**;GQA-8-XXL as **0.28 s**. The average cross-task results of the paper show that GQA-8 performance is close to MHA-XXL and at a speed close to MQA.
- **Available for reuse with high-quality checkpoint.** Only 5% of the original pre-training calculator is required to continue training after the average has been digitized, avoiding re-training a MQA/GQA model from the outset for reasoning efficiency. The paper also found that average values are better than a head or random initial KV sharing.
- **Provides a softer deployment button for large models.** The addition of \\(G\) increases the KV 's capacity but sacrifices part of the speed; the paper is \(G=8\) as a favourable compromise under its T5-XXL setting.
- **Boundary: Limited scope and assessment of experiments.** The paper mainly uses GQA on encoder-decoder T5 for decoder self-attention and cross-attention, and is not used in parallel calculations; the author also makes it clear that automatic indicators of long series quality are incomplete when compared to XXL GQA, which is trained from scratch.

------------------------------------------------------------------------

#### Qwen3-Next: Gated Delta: Door-controlled Delta Rule to improve linear attention memory

GDN (Gated DeltaNet) belongs to the Linear/Recurent Token Mixing route:

``` text
Token t
   │
   ▼
State Update
   │
   ▼
Historical State
   │
   ▼
Token t+1
```

Qwen uses Hybrid design:

``` text
GDN
 │
GDN
 │
GDN
 │
Attention
```

Namely:

> **A large number of low-cost Linear/Recurrent layers + a small number of strong Attention layers.**

**Papers**

-   Yang, Kautz, Hatamizadeh (2024). *Gated Delta Networks: Improving Mamba2 with Delta Rule*. [arXiv:2412.06464](https://arxiv.org/abs/2412.06464).



> **Thesis id:** arXiv:2412.06464\
> **Title of paper:** Gated Delta Networks: Improving Mamba2 with Delta Rule\
> **Author:** Songlin Yang, Jan Kautz, Ali Hatamizadeh,2024\
> **Published:** 9 December 2024 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2412.06464)｜[PDF](https://arxiv.org/pdf/2412.06464)

**Core views**

Gated DeltaNet combines the advantages of two linear sequence models: the doorman is responsible for rapidly forgotten irrelevant states, delta rule is responsible for the precise amendment of the given key-value connection. The goal is to improve the retrieval and context capability of pure linear attention in fixed-size cycle states.

![Figure 1: Gated DeltaNet mixed architecture and block design](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2412.06464-figure-1.png)

*Figure 1 (page 7 of the original paper): Left, medium H1/H2 is a mixture of two stacks; right is a single block. Its input is linear layer formation q, k, v and door control coefficients α, β; the middle Gated Delta Rule is up to date, and SWA fills up local attention.[Original paper PDF](https://arxiv.org/pdf/2412.06464).*

- **Delta rule is "corrected writing."** It's not just a new state. `k v^T`, and is updated based on the current Key prediction error to reduce the interference between old and new memories.
- **Door control is "total forget".** Learnable decay controls the retention ratio of the existing status so that the model can quickly clear the history that is no longer relevant.
- **The two complement each other.** Only door control is very good at forgetting old connections but it is difficult to replace them precisely; only delta update is accurate but lacks efficient, global memory clean-up.
- **Support for hardware-friendly parallel training.** The paper gives parallel algorithms and explores structures mixed with Sliding Windows Act or Mamba2 floors.

**Proceeds**

- **Improved retrieval and context.** The paper paper, Gated DeltaNet, had a better overall view of language modelling, common sense reasoning, in-content retrieving, length extrapolation and context understanding than Mamba2 and DeltaNet.
- **Maintaining linear state size.** The reasoning is transmitted by a state of regression, and does not require the whole history of KV to be kept as close as full attention and is therefore suitable for a long sequence of memory constraints.
- **It can be integrated into hybrid models.** A small slide window is used to fill in local visual searches or to combine with the Mamba2 layer, allowing a trade-off between quality and training efficiency.
- **Boundary: Limited condition is not a global search.** Although delta rule upgrades associated memory, a fixed dimension may still be a bottleneck in complex long-range retrieval; specific benefits depend on the state dimension, training assignments and kernel.

------------------------------------------------------------------------

#### Qwen3.8-Flash-Next: Mixed Long Context Structure for GDN + QSA

The QSA (Qwen Space Attention) uses light Indexer to select important contexts in the Micro-block particle size:

``` text
                    Query
                      │
                      ▼
            Compressed Indexer
                      │
                      ▼
            Context Micro-blocks
                      │
               Relevance Score
                      │
                      ▼
             Important Blocks
                      │
                      ▼
               Sparse Attention
```

Overall:

``` text
GDN
 │
GDN
 │
GDN
 │
QSA
```

**Official information / technical report**

-   **Qwen3.8-Flash-Next Blog**\
    https://qwen.ai/blog?id=qwen3.8-flash-next
-   Official items \
    https://github.com/QwenLM/Qwen3.8-Flash-Next
-   **On the Design of Qwen3.8-Next Architecture**\
    https://arxiv.org/abs/2608.30320

**Papers**

- Qiu et al. (2026). *On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability*. [arXiv:2608.30320](https://arxiv.org/abs/2608.30320).



> **Models:** Qwen3.8-Flash-Next  **Modeler:** Ali Baba Group Qwen Team\
> **Thesis id:** arXiv:2608.30320\
> **Title of paper:** On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability\
> **Author:** Zihan Qiu, Zekun Wang, Xiao Li, Yanpeng Li and others, 2026\
> **Published:** 31 August 2026 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2608.30320)｜[PDF](https://arxiv.org/pdf/2608.30320)｜[Official Blog](https://qwen.ai/blog?id=qwen3.8-flash-next)｜[Official projects](https://github.com/QwenLM/Qwen3.8-Flash-Next)

**Core views**

Qwen3.8-Flash-Next's token mixing is no longer a matter of full attention:**One cycle per 4 layers, 3 floors Gated DeltaNet (GDN) + 1 floor Qwen Sparse Attention (QSA)**The former compresses history with a fixed-sized state of regression, while the latter provides global access to key contexts in a thinly swirling manner; the two divides and avoids the full cost of attention to each layer of the long sequence.

![Figure 1: mixed structure of GDN with QSA in Qwen3.8-Flash-Next](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2608.30320-figure-1.png)

*Figure 1 (page 2 of the original paper): On the left, insert 1 QSA player after 3 GDN players; on the right, spread both. GDN updates the hidden state with Gated DeltaNet, QSA uses Qwen Sparse Attention; both of them expand through GR Read/Write reading and writing source:[Original paper PDF](https://arxiv.org/pdf/2608.30320).*

- **GNN: Long history at low cost.** Gated DeltaNet puts history into a fixed-sized cycle; door control is forgotten, delta rule writes Key-value connections in the form of "predict error correction". It carries the mix of sequences on most layers, so decode does not follow the linear growth of the length of the context. KV Cache.
- **QSA: Leave a small number of layers to global, selective reading.** QSA first rates the micro-block particle size with a light compression indexer, then calculates only the attention of the important piece. It supplements a visible, long-range search that is not reliably handled by pure regression.
- **The key is not "GDN" or "QSA" but a layer of synergy.** GNN addresses the "widespread, low memory" backbone calculation; QSA addresses the "where to look" path and detailed access. The paper replaces the original full-focus layer with QSA during the readed pre-training phase.
- **GR is a common interface between the two.** Each sublayer is read from the extended residual stream by element door and writes back several branches; this allows for thin attention, regression and MoE to be combined in the same block.

**Proceeds**

- **Context-based efficiency.** Thesis report, in the context of 1M token, QSA kennel level prefill faster than dense attention **7.6×**Decode, come on. **4.9×**; whose compressed index reduces the index cost from \\(n ⁇ )\(O(n ⁇ 2/r)\.
- **Less activates the calculation.** The main model is 125B parameter, active 6B parameter per token, and 51B n-gram embedding table can be placed outside accelerator; the paper says that compared to the 397B-A17B former generation, 8 of the 14 pre-training benchmarks lead, with the remaining remaining at a maximum of 2.6 minutes behind, using approximately **1/3** Activate Parameters,**1/3** Training token **1/9** Trained FLOPS.
- **The engineering reasoning is more reasonable.** GNN's fixed regression reduces memory traffic in decode, while QSA concentrates expensive global attitudinal attitudinal steps; this is suitable for prefill/decode optimization in the hyper-long context.
- **Boundary.** The quality of QSA depends on the ability of the compressed index to recall key blocks, and the memory of GDN is limited in size; therefore, the design is not "no attention at all", but rather compensates for the blind spot of the regression with cyclical and thin access.

------------------------------------------------------------------------

# Part III: MoE technology evolution

## What's MoE optimising?

MoE (Mixture of Experts) is mainly optimized by Transformer **FFN / MLP**, not Attention.

Dense FFN:

``` text
Token
  │
  ▼
Dense FFN
  │
All FFN Parameter Participation
  ▼
Output
```

MoE:

``` text
                    Token
                      │
                      ▼
                    Router
                      │
             ┌────────┼────────┐
             ▼        ▼        ▼
          Expert 1 Expert 2 ... Expert N
             ▲                   ▲
             └────── Top-K ──────┘
```

Core values:

> **Allows the total size of the model parameters to be partially decoupled from the amount of parameters actually calculated by each Token participant.**

``` text
Total Parameters ≠ Active Parameters
```

That is:

> **Multiparameters, less active.**

------------------------------------------------------------------------

**MoE's classic evolution**

``` text
Dense FFN
    │
    ▼
Sparsely-Gated MoE
    │
    ▼
GShard
    │
    ▼
Switch Transformer
    │
    ├───────────────┐
    ▼               ▼
DeepSeekMoE       Qwen MoE
```

**Representational papers**

-   **Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer**\
    https://arxiv.org/abs/1701.06538
-   **GShard**\
    https://arxiv.org/abs/2006.16668
-   **Switch Transformers**\
    https://arxiv.org/abs/2101.03961



### Rare door control MoE: starting point for condition calculation

**Papers**

- Shazeer et al. (2017).Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer. [arXiv:1701.06538](https://arxiv.org/abs/1701.06538).

> **Thesis id:** arXiv:1701.06538\
> **Title of paper:** Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer\
> **Author:** Noam Shazeer, Azalia Mirhoseini, Krzysztof Mazarz, etc., 2017\
> **Published:** 23 January 2017 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/1701.06538)｜[PDF](https://arxiv.org/pdf/1701.06538)

**Core views**

The core of MoE is to replace a dense FNN with a number of independent experts (E_i\) and tote-\(k\) with a learningable gram: \ (y=sum_i\mathrm){TopK}}g_i(x)E_i(x)\. As a result, the capacity of the parameters increases with the number of experts, while the calculation of individual samples is determined mainly by the few experts activated.

![Figure 1: MoE player](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-1701.06538-v2.0-figure-1.png)

*Figure 1 (original paper p. 2): Gate points each input to the expert, calculated by the selected expert only, and output weighted by door. Source:[Original paper PDF](https://arxiv.org/pdf/1701.06538).*

- **The additional experts were conditioned capacity rather than the full volume of FLOPS per token.**
- **The challenge is by road.** The author introduced top-k Gate and load balance assistive losses to avoid the prolonged crowding of a few experts and the idleness of other experts.

**Proceeds**

- The paper reports can be used by thousands of experts to reach **137B** Parameters, and lower costing in language modelling and machine translation above the then strong baseline.
- The core effect of this is to establish the basic paradigm of MoE today:**Rare route + Specialist Parallel + Load Balance**.
- Boundaries: Specialist routers introduce all-to-all communications, capacity spills and training instability; the total amount of parameters is not equal to the actual calculation or quality of each token.



### GShard: Extend MoE to 1,000 devices training

**Papers**

- Lepikhin et al. (2020). [arXiv:2006.16668](https://arxiv.org/abs/2006.16668).



> **Thesis id:** arXiv:2006.16668\
> **Title of paper:** GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding\
> **Author:** Dmitry Lepikhin, Hyoukjoong Lee, Yuanzhong Xu and others, 2020\
> **Published:** 30 June 2020 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2006.16668)｜[PDF](https://arxiv.org/pdf/2006.16668)

**Core views**

GShard's contribution is not just tomp-2 MoE inserted in Transformer, it's more about putting experts on the floor. **dispatch / combine** . The general attention, disability, etc. are replicated in the equipment, the expert FFN cross-equipment; token is sent to the selected expert by all-to-all to calculate and then aggregate.

![Figure 3: MoE Transformer cross-equipment segment](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2006.16668-figure-3.png)

* The middle graph replaces the FFN with MoE; the right graph shows the specialist's distribution on multiple devices, and token maintains the copying through all-to-all dispatch/ cobine instead of the expert layer.*

- **Model code decoupled with parallel strategy.** Expressing the cleavage intent by light comment, the compiler produces MPMD/SPMD execution and cross-equipment communication.
- **MoE's system meaning is clear.** The expansion of the number of experts is not a uni-layered change, but a mapping of the model capacity as an expert parallelism that can be expanded.

**Proceeds**

- Thesis trained more than that. **600B** Transformer, in **2048 TPU v3, 4 days** Training completed internally.
- For 100 languages translated into English, the paper reported that the model was better than the previous methodology; training costs increased less than linear when the model was expanded.
- Borders: all-to-all communications, token distribution and fragmentation strategies still limit actual ingestion; GShard addresses "how to expand" and does not automatically guarantee the quality of route.

### Switch Transformer: Every token only one expert

**Papers**

- Fedus, Zoph, Shazeer (2021). [arXiv:2101.03961](https://arxiv.org/abs/2101.03961).

> **Thesis id:** arXiv:2101.03961\
> **Title of paper:** Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity\
> **Author:** William Fedus, Barret Zoph, Noam Shazeer,2021\
> **Published:** 11 January 2021 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2101.03961)｜[PDF](https://arxiv.org/pdf/2101.03961)

**Core views**

Switch Transformer simplifys the classic MoE top-(k\) route to **top-1**: each token will be sent to only one expert with the highest score, output \(y=p_){i^*}(x)E_{i^*}(x)\) It replaces the multi-expert weight with a single expert calculation, reducing communication and computing, while retaining the capacity of the condition parameters.

![Figure 2: Single expert route for Switch FFN](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2101.03961-v2.0-figure-2.png)

*Figure 2 (Page 5 of the original paper): two tokens are selected by router for a FFN extrat; Switch FFN replaces Transformer 's dense FNN. Source:[Original paper PDF](https://arxiv.org/pdf/2101.03961).*

- **Simplification is an engineering contribution.** Top-1 avoids copying token to multiple experts, significantly reducing the cross-equipment dispatch/compine pressure.
- **However, training is still needed to stabilize.** The paper was accompanied by strategies such as load balance, capacity factor, selective precision and initialization of experts to make bfleaut16 large-scale thinning training viable.

**Proceeds**

- Thesis reported highest under the same computing resources **7×** Pre-training acceleration; trillion parameter models relative T5-XXL report **4×** Speed up.
- In the 101 language settings of mT5-Base, the paper reports an all-language gain, and 91% of the language benefits from a faster increase than 4x.
- Boundary: Top-1 makes route decision-making more critical; if experts are unequally loaded or insufficiently equipped, token is discarded/degraded, and quality and throughput are affected.

------------------------------------------------------------------------

## DeepSeekMoE: Upgrading specialization with fine particle size experts and shared specialists

DeepSeekMoE emphasizes Express Specialization.

**Fine-grained Expert Segmentation**

``` text
Large Expert
      │
      ▼
E1 E2 E3 E4 E5 E6 E7 E8 ...
```

**Shared Expert Isolation**

``` text
                     Token
                       │
             ┌─────────┴─────────┐
             ▼                   ▼
      Shared Experts          Router
                                 │
                         ┌───────┼───────┐
                         ▼       ▼       ▼
                        E1      E7      E12
```

Shared Express is responsible for more generic capabilities, and Routed Express is more likely to become professionalized.

Typical features of DeepSeek-V3:

``` text
671B Total Parameters
        ↓
37B Activated / Token
```

##

**Papers**

- Dai et al. (2024). *DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models*. [arXiv:2401.06066](https://arxiv.org/abs/2401.06066).

> **Models:** DeepSeekMoE  **Modeler:** DeepSeek\
> **Thesis id:** arXiv:2401.06066\
> **Title of paper:** DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models\
> **Author:** Damai Dai, Chengqi Deng, Chenggang Zhao and others, 2024\
> **Published:** 11 January 2024 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2401.06066)｜[PDF](https://arxiv.org/pdf/2401.06066)

**Core views**

The paper argues that the core issue of traditional top-\(K\) MoE is not "not enough experts", but that expert knowledge is mixed and different routers repeat common knowledge. DeepSeekMoE uses two designs to enhance expertise:**Scratching specialist.**and**Sharing experts in isolation**.

![Figure 2: Two structural changes to DeepSeekMoE](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2401.06066-v2.0-figure-2.png)

*Figure 2 (Page 5 of the original paper): (a) traditional top-2; (b) cutting each expert to a larger and smaller number, while increasing the number of actives to keep the parameters and calculations essentially unchanged; (c) additionally fixing some of the experts to be all shared experts activated by token. Source:[Original paper PDF](https://arxiv.org/pdf/2401.06066).*

- **Fine particle size expert cut-off: the combination is more flexible than the individual "big expert".** Tossing the original \\(m) experts into small experts, with the top-\(k\) changed to top-\(mK\); the middle dimension of each small expert is reduced to the original \\(1/m\), so single token totals almost unchanged, but combines more specialized modules.
- **Shared experts are segregated: common knowledge is removed from the path-by-ground experts.** Fixed \ (K_s\) share items, all tokens pass through them; the rest of them focus more on differentiated content and reduce duplicate storage across specialists.
- **The target is higher effective capacity.** The overall parameters and activation calculations can be the same, but different tokens have larger combinations of experts and routers are no longer covered by generic models.

**Proceeds**

- **(c) Proof of greater parameter efficiency on a small scale.** Paper report DeepSeekMoE 2B achieves the comparable performance of GShard 2.9B, whose expert parameters are approximately the same as those of the former. **1.5×**; 2B is also close to the performance upper boundary of the dense model of the total parameter.
- **16B calculates/capability trade-offs.** DeepSeekMoE 16B **40%** The calculations are comparable to DeepSeek 7B and LLAMA2 7B.
- **Larger early results.** Thesis report 145B is comparable to DeepSeek 67B, used **28.5%**(In part set at 18.2 per cent of the calculation; this is the paper ' s own proliminary result and should be considered as the conclusion of the experiment at that time.
- **Boundary.** The fine particle cleavage increases the routing pressure with extert-parallel; sharing experts, activation experts and load balance still need to be adjusted with hardware and tasks.

------------------------------------------------------------------------

## Qwen MoE

### Qwen3 MoE: fine particle size expert and 128/8 diluted activation

Typical Qwen3 MoE:

| Model            | Total Parameters | Activated Parameters |
| --------------- | ---------------- | -------------------- |
| Qwen3-30B-A3B   | 30B              | 3B                   |
| Qwen3-235B-A22B | 235B             | 22B                  |

For example:

``` text
Qwen3-235B-A22B

235B Total
     │
     ▼
128 Experts
     │
     ▼
Router
     │
     ▼
8 Experts Activated
     │
     ▼
≈ 22B Active Parameters
```

**Official information**

-   Qwen3 Blog https://qwenlm.github.io/blog/qwen3/
-   Qwen3 Technical Report https://arxiv.org/abs/2505.09388

**Papers**

- Yang et al. (2025). *Qwen3 Technical Report*. [arXiv:2505.09388](https://arxiv.org/abs/2505.09388).

> **Models:** Qwen3 MoE  **Modeler:** Ali Baba Group Qwen Team\
> **Thesis id:** arXiv:2505.09388\
> **Title of paper:** Qwen3 Technical Report\
> **Author:** An Yang, Afeng Li, Basong Yang, etc., 2025\
> **Published:** 14 May 2025 (arXiv initial submission)\
> **Original language:** [arXiv](https://arxiv.org/abs/2505.09388)｜[PDF](https://arxiv.org/pdf/2505.09388)

**Core views**

Two MoE base models for Qwen3 follow the Qwen2.5-MoE backbone and use DeepSeekMoE**Scratching specialist.**A total of 128 experts, but only 8 are activated per token. The report makes it clear that Qwen3-MoE does not set a share of experts, but instead encourages specialization of experts with global-batch-load-blancing los.

![Table 2: Qwen3 MoE model structure](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2505.09388-v2.0-table-2.png)

*Table 2 (original paper p. 3): Qwen3-30B-A3B and Qwen3-235B-A22B are 128 master experts, 8 activated per token; A3B/A22B of the model is the activated parameter quantity:[Original paper PDF](https://arxiv.org/pdf/2505.09388).*

- **128/8 Routes.** Only about 6.25% of the experts in the thin FFN are called to decompose the total parameter capacity with each token calculation.
- **The fine particle size combination.** Smaller experts can be combined more flexibly to alleviate the problem of individual experts sharing a large amount of different knowledge at the same time.
- **global batch load balance.** When experts are not shared, the whole of the battling is used to regulate the utilization of experts by statistical means, to avoid the collapse of experts and to encourage division of labour.

## Proceeds

- **Large capacity, low activation calculation.** The flag MoE for the total parameter is activated by 22B per token; 30B-A3B is activated by only about 3B.
- **Quality/efficiency findings of the report.** Under the same pre-training data, the Qwen3 MoE base model uses approximately dense base models. **1/5** Activation parameters are comparable; the report also states that 235B-A22B is better than multiple open source baselines in most of the baselines.
- **Boundary.** Low activation parameters do not represent no communication and route cost; actual ingestion continues to depend on parallel experts, load distribution and deloyment kelnel.

------------------------------------------------------------------------

### Qwen3.8-Flash-Next:GDN + QSA + MoE

The latest public architecture combines GDN, QSA and MoE in the same Backbone:

``` text
12 × (
     3 × (Gated DeltaNet → MoE)
     →
     1 × (Qwen Sparse Attention → MoE)
)
```

Therefore:

``` text
             Qwen3.8-Flash-Next
                     │
        ┌────────────┴────────────┐
        │                         │
    Token Mixing                 FFN
        │                         │
   GDN + QSA                     MoE
        │                         │
 Linear + Sparse            Sparse Experts
```

> **Token Interactivity begins to dilute, and parameter calculations also begin to dilute.**

**Papers**

- Qwen Team (2026). [arXiv:2608.30320](https://arxiv.org/abs/2608.30320).
- Qwen Team (2025). [Qwen3 Technical Report, arXiv:2505.09388](https://arxiv.org/abs/2505.09388).

> **Models:** Qwen3.8-Flash-Next  **Modeler:** Ali Baba Group Qwen Team\
> **Thesis id:** arXiv:2608.30320\
> **Title of paper:** On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability\
> **Author:** Zihan Qiu, Zekun Wang, Xiao Li etc., 2026\
> **Published:** 31 August 2026 (initial submission of arXiv)\
> **Original language:** [arXiv](https://arxiv.org/abs/2608.30320)｜[PDF](https://arxiv.org/pdf/2608.30320)

## Core views

Qwen3.8-Flash-Next is still thin MoE, but its design focus has been expanded from "128 Select 8 fine particle size experts" in Qwen3 to a more integrated capacity/cost formulation: MoE provides the condition for the calculation of the primary load, GDN+QSA reduces token mixing costs, and 51B n-gram embedding tables are added to the accelerator.

![Figure 1: Qwen3.8-Flash-Next General Structure](../../../03_%E5%AE%9E%E8%B7%B5%E7%AF%87/01_%E6%A8%A1%E5%9E%8B%E7%AF%87/assets/arXiv-2608.30320-v2.0-figure-1.png)

*MoE is located on the QSA/GDN block of the FFN feeder; the figure also shows that the model allocates capacity and efficiency issues to MoE, GDDN/QSA, GR and n-gram embedding.*

| Dimensions         | Qwen3 MoE(2505.09388)                                      | Qwen3.8-Flash-Next(2608.30320)                             |
| ------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| Rare Expert Configuration | 128 General expert, 8 activated per token                               | The report gives 125B total parameters, 6B activated per token; no total number of experts/ number of token experts disclosed in the paper |
| Size of representation     | 30B-A3B, 235B-A22B                                           | 125B backbone +51B external n-gram table                               |
| Expert strategy     | fine particle size specialist slicing; no sharer; global-batch load barancing | Still using MoE Router (in AdamW training); paper focused on overall architecture/stability, without claiming to replace Qwen3 expert route model |
| Main efficiency levers | Drill Activated Lower FPN Calculator                                        | Rare MoE + GDN fixed status + QSA thin context access + external embedding |

- **Do not see them simply as "more experts".** The Qwen3 report is publicly available on the 128/8 route configuration; Qwen3.8 is publicly available on the total/activated parameters and the whole stack efficiency results, without giving a corresponding extent count, which cannot be used to reverse the details of the route.
- **Qwen 3.8 is new to system synergy.** MoE no longer has a single extension: n-gram tables hardly add to each token backbone FLOPs, GDN/QSA lowers the long context token mixing costs.

## Proceeds

- **Activate the calculation drop.** Qwen3-235B-A22B activates 22B per token; Qwen3.8-Flash-Next is active with 6B parameters and has 125B backbone parameters and 51B external embedding capacity. Different calibres do not allow for direct horizontal equivalence of the total parameters.
- **Relative end-to-end efficiency for the previous generation.** Qwen3.8 Paper reports compared to 397B-A17B for the former generation, use **1/3** Activate Parameters,**1/3** Training token **1/9** Trained FLOPS and out of 14 pre-training benchmarks, 8 lead and the rest lags by 2.6 points.
- **Boundary.** This is a structured comparison, not a rigorous control experiment with the same training data, size and evaluation set by the two reports; the original text does not support the causal conclusion for MoE route itself.

------------------------------------------------------------------------

# Part Four: DeepSeek Final Comparison with Qwen

## Three technology main lines

| Dimensions                   | DeepSeek                                   | Qwen                                 | Issues addressed                     |
|------------------------|--------------------------------------------|--------------------------------------|--------------------------------|
| **Position Encoding Base**       | RoPE / Decoupled<br>RoPE                   | RoPE                                 | Where's Token?                   |
| **Long context position extension**   | With MLA /<br>Training of trainers in the long context               | YaRN etc.                              | Look away.                         |
| **Multimodular Positions**         | ---                                        | mRoPE                                | Image/Video Time Space Location              |
| **Attention Start**     | MHA                                        | MHA                                  | Token-to-Token<br>Interaction  |
| **KV Optimization**            | MLA                                        | GQA                                  | Save                           |
| **Core approach**           | KV compression                                    | KV Sharing                              | KV Cache                       |
| **Long Context Optimization**    | DSA                                        | GDN                                  | Don't count.                           |
| **Sparse Attention**   | DSA / CSA                                  | QSA                                  | Don't look at history.                   |
| **Hybrid**             | CSA + HCA                                  | GDN + QSA                            | Efficiency + Capacity                    |
| **FFN Optimization**           | DeepSeekMoE                                | MoE                                  | Sparse Activation              |
| **Expert Policy**        | Fine-grained +<br>Shared/Routed            | Routed Experts                       | Parameter specialization                     |
| **Overall trends**           | Compression +<br>Sparse                    | Linear/Recurrent +<br>Sparse         | Efficient LLM                  |

# Part V: Understanding modern LLM with three issues

## Cooperation Encoding: Where am I?

``` text
Position Encoding
      │
      ▼
RoPE
      │
      ▼
RoPE Scaling / YaRN
      │
      ▼
Long Context
```

> **Let the model know where Token is and extend the position coordinate system to a longer context.**

------------------------------------------------------------------------

## Attention: Who should I look at?

``` text
MHA
 ↓
GQA / MLA
 ↓
DSA / GDN
 ↓
QSA / CSA
 ↓
Hybrid Attention
```

> **Do not require all Tokens to be available at the same cost to each other.**

------------------------------------------------------------------------

## MoE: Who should do this?

``` text
Dense FFN
    ↓
MoE
    ↓
Router
    ↓
Top-K Experts
```

> **All parameters are no longer required to be included in each Token calculation.**

------------------------------------------------------------------------

# Part VI: Final trends - Long Context + Sparse Everything

``` text
                    Modern Efficient LLM
                             │
          ┌──────────────────┼──────────────────┐
          ▼                  ▼                  ▼
      Long Context       Sparse Context      Sparse Parameters
          │                  │                  │
   RoPE / YaRN          DSA / QSA / CSA          MoE
          │                  │                  │
          ▼                  ▼                  ▼
        Look away, look less, count less.
```

This can be summarized as follows:

> **Decision Encoding"How far can the coordinates extend?";**\
> **Attention Decision"Who does it look to in the context?";**\
> **MoE Decision"Who's going to calculate all these parameters in the model?".**

### DeepSeek

``` text
Position:
RoPE / Decoupled RoPE

Attention:
MHA → MLA → DSA → CSA/HCA

FFN:
Dense → DeepSeekMoE

Ultimately:
Long Context
+
Compression
+
Sparse Attention
+
Sparse Experts
```

### Qwen

``` text
Position:
RoPE → YaRN / Partial RoPE / mRoPE

Attention:
MHA → GQA → GDN → QSA

FFN:
Dense → MoE

Ultimately:
Long Context
+
Linear / Recurrent
+
Sparse Attention
+
Sparse Experts
```

------------------------------------------------------------------------

# Part VII: Index of core papers and technical information

## Position Encoding

1.  **Attention Is All You Need**\
    https://arxiv.org/abs/1706.03762

2.  **RoFormer: Enhanced Transformer with Rotary Position Embedding**\
    https://arxiv.org/abs/2104.09864

3.  **YaRN: Efficient Context Window Extension of Large Language
    Models**\
    https://arxiv.org/abs/2309.00071

4.  **Qwen2-VL Technical Report(mRoPE)**\
    https://arxiv.org/abs/2409.12191

## Attention

5.  **GQA**\
    https://arxiv.org/abs/2305.13245

6.  **DeepSeek-V2(MLA)**\
    https://arxiv.org/abs/2405.04434

7.  **DeepSeek-V3 Technical Report**\
    https://arxiv.org/abs/2412.19437

8.  **Gated Delta Networks**\
    https://arxiv.org/abs/2412.06464

9.  **Qwen3 Technical Report**\
    https://arxiv.org/abs/2505.09388

10. **Qwen3.8-Next Architecture**\
    https://arxiv.org/abs/2608.30320

## MoE

11. **Sparsely-Gated Mixture-of-Experts**\
    https://arxiv.org/abs/1701.06538

12. **GShard**\
    https://arxiv.org/abs/2006.16668

13. **Switch Transformers**\
    https://arxiv.org/abs/2101.03961

14. **DeepSeekMoE**\
    https://arxiv.org/abs/2401.06066

## DeepSeek Official Information

15. **DeepSeek-V3.2 / Sparse Attention**\
    https://deepseek.com/news/v3-2-exp/

16. **DeepSeek-V4 Preview**\
    https://deepseek.com/news/v4-preview/

17. **DeepSeek Transparency Center**\
    https://www.deepseek.com/en/transparency/

18. **DeepSeek-V4 Model Card**\
    https://fe-static.deepseek.com/chat/transparency/deepseek-V4-model-card-EN.pdf

## Qwen Official Information

19. **Qwen3 Blog**\
    https://qwenlm.github.io/blog/qwen3/

20. **Qwen3.8-Flash-Next Blog**\
    https://qwen.ai/blog?id=qwen3.8-flash-next

21. **Qwen3.8-Flash-Next GitHub**\
    https://github.com/QwenLM/Qwen3.8-Flash-Next
