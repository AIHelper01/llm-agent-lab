<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/03_%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80.md -->

# How language models work

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/03_%E5%A4%A7%E8%AF%AD%E8%A8%80%E6%A8%A1%E5%9E%8B%E5%9F%BA%E7%A1%80.md)

A tokenizer splits text into tokens. The model uses the tokens it has seen to predict what can come next. A fluent answer can still contain an error.

**Discuss**  How could we check a train time that the model gives us?

---

The first two chapters, which describe the definition and history of the development of agents, will focus entirely on the larger language model itself to answer a key question: How does modern intelligence work? We will build a solid foundation for understanding how LLM can gain a strong intellectual reserve and reasoning capacity, starting from the basic definition of the language model.

## 3.1 Language models and Transformer architecture

### 3.1.1 From N-gram to RNN

<strong>Language Model (Language Model, LM)</strong> The fundamental task is to calculate the probability of a word sequence (i.e. a sentence). A good language model can tell us what sentence is smooth and natural. In a multi-intelligent system, language models are the basis for intelligence to understand human instructions and generate responses. This section will review the evolution of the paradigm from classical statistical methods to modern deep learning models, and lay a solid foundation for understanding the subsequent Transformer architecture.

<strong>(1) Statistical language model and N-gram thinking</strong>

The core idea is that the probability of a sentence is equal to the probability of each word appearing in the sentence. For a sentence consisting of $w_1,w_2,\cdots,w_m$, the probability of P(S) can be expressed as:

$$P(S)=P(w_1,w_2,…,w_m)=P(w_1)⋅P(w_2∣w_1)⋅P(w_3∣w_1,w_2)⋯P(w_m∣w_1,…,w_{m−1})$$

This formula is called the chain of probabilities. However, it is almost impossible to calculate it directly because it is like $P (w_m ⁇ w_1,\cdots,w_){m−1}The probability of such conditions is too difficult to estimate from the language library, the word series $w_1,\cdots, w_{m−1}It may never appear in training data.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-0.png" alt="Course illustration" width="90%"/>
  <p>Figure 3.1 Malkov scenario</p>
</div>

To solve this problem, the researchers introduced it.<strong>Markov Assumption</strong> The core idea is that we do not have to go back to the entire history of a word, and we can almost assume that the probability of a word being a word only relates to the limited number of words ahead of it, as shown in figure 3.1. The language model that we call it, based on this hypothesis. <strong>N-gram model</strong>Here. "N" This is the size of the context window that we're considering. Let's look at the most common examples to understand the concept:

- <strong>Bigram (when N=2)</strong> : This is the simplest case, and we assume that the appearance of a word relates only to one word before it. Therefore, the probability of complex conditions in the chain law is $P (w_i ⁇ w_1,\cdots,w_).{i−1}) can be approximated to be easier to calculate:

$$P(w_{i}∣w_{1},…,w_{i−1})≈P(w_{i}∣w_{i−1})$$

- <strong>Trigram (when N=3)</strong> : Similarly, we assume that the appearance of a word relates only to the two words before it:

$$P(w_i∣w_1,…,w_{i−1})≈P(w_i∣w_{i−2},w_{i−1})$$

These odds can be done in large language libraries.<strong>Max. Estimation (MLE)</strong> Calculate. This term sounds complicated, but it's very intuitive: most likely, we see the most in the data. For example, for the Bigram model, we want to calculate the word $w_{i−1}$, the next word is the probability of $w_i$ $P (w_i ⁇ w_){i−1}$. Based on the maximum semblance estimate, this probability can be estimated by simple count:

$$P(w_i∣w_{i−1})=\frac{Count(w_{i−1},w_i)}{Count(w_{i−1})}$$

Here. `Count()` function means "counting":

- $Count(w_{i−1},w_i) $: indicates the word pair{i−1},w_i) $ the total number of consecutive occurrences in the language library.
- $Count(w_{i−1}$: denotes a single word $w_{i−1}The total number of occurrences in the language library.

The meaning of the formula is that we use "words to $Count."{i−1},w_i) $ appears number of times divided by "$Count(w_)"{i−1}$ the total number of times you appear as $P (w_i ⁇ w_){i−1}) A similar estimate.

In order to make this process more concrete, let's do a manual calculation. Assuming we have a mini-speech library that contains only two sentences:`datawhale agent learns`, `datawhale agent works`. Our goal is to estimate sentences using the Bigram (N=2) model `datawhale agent learns` Probability. Based on Bigram's assumption, we look at two consecutive words each time (i.e. one word pair).

<strong>Step 1: Calculating the probability of the first word</strong> That's... `datawhale` Number of times that appear divided by the total number of words.`datawhale` There were two times, and the total number of words was 6.

$$P(\text{datawhale}) = \frac{\text{In general terms"datawhale"Number}}{\text{Number of words in the overall text}} = \frac{2}{6} \approx 0.333$$

<strong>Step 2: Calculating the probability of conditions</strong> That's the right word. `datawhale agent` Number of occurrences divided by `datawhale` Total number of occurrences.`datawhale agent` It's been two times.`datawhale` There's been two times.

$$P(\text{agent}|\text{datawhale}) =  \frac{\text{Count}(\text{datawhale agent})}{\text{Count}(\text{datawhale})} =  \frac{2}{2} = 1$$

<strong>Step 3: Calculating the probability of conditions</strong> That's right. `agent learns` Number of occurrences divided by `agent` Total number of occurrences.`agent learns` There was one time.`agent` There's been two times.

$$P(\text{learns}|\text{agent}) =  \frac{\text{Count(agent learns)}}{\text{Count(agent)}} =  \frac{1}{2} = 0.5$$

<strong>Finally, multiplication of probability</strong> So the probabilities for the entire sentence are:

$$P(\text{datawhale agent learns}) \approx  P(\text{datawhale}) \cdot  P(\text{agent}|\text{datawhale}) \cdot  P(\text{learns}|\text{agent}) \approx  0.333 \cdot 1 \cdot 0.5 \approx 0.167$$

```Python
import collections

# Example language library, consistent with the language library in the previous programme presentations
corpus = "datawhale agent learns datawhale agent works"
tokens = corpus.split()
total_tokens = len(tokens)

# --- Step 1: Calculating P (datawhale) ---
count_datawhale = tokens.count('datawhale')
p_datawhale = count_datawhale / total_tokens
print(f"Step one: P (datawhale) = {count_datawhale}/{total_tokens} = {p_datawhale:.3f}")

# --- Step 2: Calculating P(agent)|datawhale) ---
# Calculating bigrams for next steps
bigrams = zip(tokens, tokens[1:])
bigram_counts = collections.Counter(bigrams)
count_datawhale_agent = bigram_counts[('datawhale', 'agent')]
# Count_datawhale has been calculated in the first step
p_agent_given_datawhale = count_datawhale_agent / count_datawhale
print(f"Step 2: P(agent)|datawhale) = {count_datawhale_agent}/{count_datawhale} = {p_agent_given_datawhale:.3f}")

# --- Third step: Calculating P(learns)|agent) ---
count_agent_learns = bigram_counts[('agent', 'learns')]
count_agent = tokens.count('agent')
p_learns_given_agent = count_agent_learns / count_agent
print(f"Step 3: P(learns)|agent) = {count_agent_learns}/{count_agent} = {p_learns_given_agent:.3f}")

# - Finally: multiplication of probability --
p_sentence = p_datawhale * p_agent_given_datawhale * p_learns_given_agent
print(f"Last: P ('datawhale anent eyes') {p_datawhale:.3f} * {p_agent_given_datawhale:.3f} * {p_learns_given_agent:.3f} = {p_sentence:.3f}")

>>>
Step one.: P(datawhale) = 2/6 = 0.333
Step two.: P(agent|datawhale) = 2/2 = 1.000
Step three.: P(learns|agent) = 1/2 = 0.500
Finally.: P('datawhale agent learns') ≈ 0.333 * 1.000 * 0.500 = 0.167
```

The N-gram model, although simple and effective, has two fatal defects:

1. <strong>Data scarcity (Sparsity)</strong> : If a word sequence is never present in a language library, the probability estimate is 0, which is clearly unreasonable. Although it can be mitigated by smoothing (Smoothing) technology, it cannot be eradicated.
2. <strong>Low capacity for generalization:</strong>Models do not understand semantic similarities between words and words. For example, even if they are seen in the language library many times `agent learns`And it can't be transposed to semantic terms. When we calculate, `robot learns` , if `robot` The word never appeared, or... `robot learns` This combination never happens, and the probability that the model calculates is zero. The model does not understand. `agent` and `robot` Semantic similarity.

<strong>(2) Neuronet language model and word embedding</strong>

The fundamental flaw of the N-gram model is that it treats the word as an isolated, discrete symbol. To overcome this problem, researchers turn to the neural network and propose an idea: a continuous vector. Bengio et al., 2003<strong>Feedforward Neural Network Language Model</strong> It's a milestone in this area.<sup>[1]</sup>.

Its core ideas can be divided into two steps:

1. <strong>Build a semantic space</strong>: create a high-dimensional continuous vector space, and then map each word in the vocabulary to a point in that space. This point (i.e. vector) is known as<strong>Word Embedding</strong> or word vectors. In this space, semanticly similar words, they are also similar to the direction of the corresponding vectors in space. For example,`agent` and `robot` The vector will be very close, and... `agent` and `apple` The vector will be far away.
2. <strong>Learn mapping from context to next word</strong>: A function is taught by using the powerful assembly capability of the neural network. The function is entered by the word vector of the first $n−$1. The output is the probability distribution that appears after each word in the vocabulary in the current context.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-1.png" alt="Course illustration" width="90%"/>
  <p>Figure 3.2 Queue of the structure of the Neuronet Language Model</p>
</div>

As shown in figure 3.2, in this architecture, words are embedded automatically in the training of models. To accomplish the task of predicting the next word, models constantly adjust the vector position of each word, ultimately enabling these vectors to have a rich semantic information. Once we convert words into vectors, we can measure their relationships with mathematical tools.<strong>Cosine Similiarity</strong> , it measures their similarity by calculating the cosine of two vector angles.

$$\text{similarity}(\vec{a}, \vec{b}) = \cos(\theta) = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}| |\vec{b}|}$$

The meaning of this formula is:

- If the two vectors are identical, the angle is 0° and the cosine is 1 and is fully relevant.
- If the two vectors are in a positive direction, the angle is 90° and the cosine is 0, which means nothing.
- If the two vectors are completely opposite, the angle is 180° and the cosine is 1 and indicates a total negative correlation.

In this way, word vectors capture not only simple relationships such as "symmetrical" but also more complex analogies.

A famous example of semantic relationships captured by word vectors: `vector('King') - vector('Man') + vector('Woman')` The result of this vector operation, in vector space, `vector('Queen')` This is like a semantic shift: from the point of the king, we subtract the vector of the male, plus the vector of the female, and eventually reach the position of the queen. This proves that words are embedded in abstract concepts such as "gender" and "chamber".

```Python
import numpy as np

# Assuming we've learned a simple two-dimensional vector.
embeddings = {
    "king": np.array([0.9, 0.8]),
    "queen": np.array([0.9, 0.2]),
    "man": np.array([0.7, 0.9]),
    "woman": np.array([0.7, 0.3])
}

def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm_product = np.linalg.norm(vec1) * np.linalg.norm(vec2)
    return dot_product / norm_product

# king - man + woman
result_vec = embeddings["king"] - embeddings["man"] + embeddings["woman"]

# Calculate the result vectors and "queen" Similarity
sim = cosine_similarity(result_vec, embeddings["queen"])

print(f"king - man + woman's result vector: {result_vec}")
print(f"The result is similar to 'queen ': {sim:.4f}")

>>>
king - man + woman Result vector: [0.9 0.2]
The result and 'queen' Similarity: 1.0000
```

The N-gram model has successfully addressed the problem of the generalization of the N-gram model by embedding words. However, it still has a N-gram-like limit: the context window is fixed. It can only take into account a fixed number of aforewords, which creates an ambush for a circular neural network that can handle any long sequence.

<strong>(3) Circulatory Neural Network (RNN) and Longer Memory Network (LSTM)</strong>

The neuronet language model of the previous section, although it introduces words embedded to solve the problem of generalization, is, like the N-gram model, a context window of fixed size. To predict the next word, it can only see the first n-1 word, and then the early history information is discarded. This clearly does not fit the way we humans understand the language. To break the limit of the fixed window, we have to go to the next word.<strong>Cyclical Neural Network, RNN</strong> The core idea that comes with it is very intuitive: to add "memory" to the network.<sup>[2]</sup>.

As shown in Figure 3.3, RNN design introduced one<strong>Hide Status (hidden state)</strong> Vector, we can interpret it as short-term memory of the network. Every step of the sequence, the network reads the current input word and combines it with the memory of the last moment (i.e. the hidden state of the last time step) and generates a new memory (i.e. the hidden state of the current time step) to the next moment. This cycle goes back, allowing the information to be sent back in the sequence.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-2.png" alt="Course illustration" width="90%"/>
  <p>Figure 3.3 RNN Structured Chart</p>
</div>

However, standard RNN has a serious problem in practice:<strong>Long-term dependency (Long-term Dependency Problem)</strong> . In the course of training, the model needs to adjust the weight of the deep network by a reverse dissemination algorithm based on the error of the output end. For RNN, the length of the sequence is the depth of the network. When the sequence is long, the gradient is multiplied multiple times from the back forward, which leads to a rapid shift of gradient values to zero (see also the PN).<strong>Gradients gone.</strong>) or become very large (<strong>Gradient explosion</strong>. The disappearance of the gradient prevents the model from effectively learning about the effects of early sequence information on later output, i.e., the difficulty of capturing long distance dependency.

In order to address the issue of long-term dependency,<strong>Long Short-Term Memory, LSTM</strong> It was designed.<sup>[3]</sup>LSTM is a special RNN whose core innovation is introduced.<strong>Cell State</strong> And a fine set.<strong>Gating Mechanism</strong> The cell state can be seen as an independent information route that allows the information to be transmitted more smoothly over time. The door control mechanism is made up of a few small neural networks that can learn how to pass information selectively, thus controlling the increase and removal of information in the cell state. These doors include:

- <strong>Forget Gate</strong>: to decide what information to discard from the cell state of the previous moment.
- <strong>Enter door (Input Gate)</strong>: Determines which new information is currently entered into the cell state.
- <strong>Output door (Output Gate)</strong>: determine which information is to be exported to hidden status according to the current cell state.

### 3.1.2 Transformer Structure Parsing

In the previous section, we saw that RNN and LSTM were able to process sequence data by introducing a circular structure, which in part addressed the problem of capturing long-distance dependency. However, the way in which the cycle was calculated also created new bottlenecks: it had to process data in sequence. The t-step calculation had to wait until the t-1 step was completed. This meant that RNN could not do large-scale parallel calculations and was inefficient in handling long series, which greatly limited the growth of model size and speed of training.<sup>[4]</sup>It completely abandons the cycle structure and depends on a name.<strong>Attention</strong> The mechanism is to capture the dependency relationships within the sequence, thus achieving a true parallel calculation.

<strong>(1) Encoder-Decode Corporate Structure</strong>

The original Transformer model was designed for the translation of the end-to-end task machine. As shown in Figure 3.4, it follows a classic at the macro level.<strong>Encoder-Decoder</strong> Structure.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-3.png" alt="Course illustration" width="50%"/>
  <p>Figure 3.4 Transformer overall structure</p>
</div>


We can understand this structure as a clearly divided team:

1. <strong>Encoder</strong> : Mission"<strong>Understood.</strong>. It reads all the input characters (the concept is presented in section 3.2.2) and ultimately produces a vector expression for each term that contains context-based information.
2. <strong>Decoder</strong> : Mission"<strong>Generate</strong>"Target sentence. It produces the next word by referring to the text that it has already generated and by "advising" the codifier's understanding.

In order to truly understand Transformer's work, there is no better way to achieve it than by hand. In this section, we will use a "topdown" approach: first, we will build a complete Transformer code frame that defines all the categories and methods that are needed. Then, like a puzzle, we will achieve the specific functions of each of these categories.

```Python
import torch
import torch.nn as nn
import math

# --- placeholder module, to be achieved in subsequent subsections ---

class PositionalEncoding(nn.Module):
    """
    Location Encoding Module
    """
    def forward(self, x):
        pass

class MultiHeadAttention(nn.Module):
    """
    Multi-heading mechanism module
    """
    def forward(self, query, key, value, mask):
        pass

class PositionWiseFeedForward(nn.Module):
    """
    Pre-position feed network module
    """
    def forward(self, x):
        pass

# --- Encoder Core Layer ---

class EncoderLayer(nn.Module):
    def __init__(self, d_model, num_heads, d_ff, dropout):
        super(EncoderLayer, self).__init__()
        self.self_attn = MultiHeadAttention() # To be achieved
        self.feed_forward = PositionWiseFeedForward() # To be achieved
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x, mask):
        # Disable connections and stratums will be explained in detail in section 3.1.2.4
        # 1. Multiple attention
        attn_output = self.self_attn(x, x, x, mask)
        x = self.norm1(x + self.dropout(attn_output))

        # 2. Front feeder network
        ff_output = self.feed_forward(x)
        x = self.norm2(x + self.dropout(ff_output))

        return x

# --- decoder core--

class DecoderLayer(nn.Module):
    def __init__(self, d_model, num_heads, d_ff, dropout):
        super(DecoderLayer, self).__init__()
        self.self_attn = MultiHeadAttention() # To be achieved
        self.cross_attn = MultiHeadAttention() # To be achieved
        self.feed_forward = PositionWiseFeedForward() # To be achieved
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.norm3 = nn.LayerNorm(d_model)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x, encoder_output, src_mask, tgt_mask):
        # 1. The mask is too much of a focus (to itself)
        attn_output = self.self_attn(x, x, x, tgt_mask)
        x = self.norm1(x + self.dropout(attn_output))

        # 2. Cross-focus (output to encoder)
        cross_attn_output = self.cross_attn(x, encoder_output, encoder_output, src_mask)
        x = self.norm2(x + self.dropout(cross_attn_output))

        # 3. Front feeder network
        ff_output = self.feed_forward(x)
        x = self.norm3(x + self.dropout(ff_output))

        return x
```

<strong>(2) From the point of view to the point of attention</strong>

Now, we fill the most critical of the skeletons, the attention mechanisms.

Imagine us reading this sentence: "The occasion lies because <strong>it</strong> When we read it, it's intelligent. "<strong>it</strong>" At times, to understand what it means, our brains are not conscious of focusing more attention on the front. "agent" The word on it.<strong>Attention (Self-Attention)</strong> The mechanism is a mathematical model of the phenomenon. It allows models to balance all other words in the sentence and assign different "focuss of attention" to those words when dealing with each word in the sequence. The higher the weight of the word, the more relevant it is to the current term, the greater the information should be in the expression of the current word.

In order to achieve the above process, the self-care mechanism has introduced three learning roles for each of the word vectors entered:

- <strong>Query, Query</strong>: On behalf of the current word, it is proactively "searching" other words to obtain information.
- <strong>Key, K</strong>: Represents the Queryable Characters " Label " or " Index " in the sentence.
- <strong>Value (Value, V)</strong>: "Content" or "information" carried by the symbol itself.

All three vectors are derived from the original word embedded vector multiplied by three different, learningable matrix weights ($W ⁇ Q, W ⁇ K, W ⁇ V). The whole calculation can be divided into the following steps, and we can imagine it as an efficient opening test:

- Prepares the `questions' and `information': For each word in the sentence, the weight matrix generates its $Q, K, V$ vector.
- Calculates a correlation score: to calculate the new expression of the word $A, use the $A Q for the word $A, and add a point to the $K for all words in the sentence (including $A for itself). This score reflects the importance of other words for the understanding of the word $A.
- Stable & Normalization: All fractions to be divided by a scaling factor of $\sqrt{d_{k}}$($d_{k}$ is the dimension of the $K vector) to prevent the ladder from being small, and then converts the fractions to the sum weight of 1 in the Softmax function, i.e. the process of integration.
- Weight sum: Multiply the weights obtained in the previous step by the corresponding V.A. vector for each word, and then add all the results. The final vector is the new expression after the word A.A. consolidates the context information in the global context.

This process can be summarized in a simple formula:

$$\text{Attention}(Q,K,V)=\text{softmax}\left(\frac{QK^{T}}{\sqrt{d_{k}}}\right)V$$

If only one of the above-mentioned focus calculations (i.e., single head) is performed, the model may learn to focus on only one type of connection. For example, dealing with "it" At times, it may be only about the dominant language. But the relationship in the language is complex, and we hope that the model will focus on multiple relationships (e.g., the relationship between the responsible, the relationship between the current and the subordinate). The multiple attention mechanisms will emerge. Its idea is simple: to divide the work into groups, to do it separately, and to merge.

It divides the original Q, K, V vector into a h of dimensions (h is the number of heads), each of which is calculated independently and single-headed. This is like allowing h of the different "experts" to look at the sentence from a different angle, and each of the experts can capture a different characteristic relationship. Finally, the h expert's "opportunity" (i.e. an output vector) is combined, and the final output is consolidated by a linear transformation.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-4.png" alt="Course illustration" width="50%"/>
  <p>Figure 3.5 Multi-focus mechanisms</p>
</div>


As shown in figure 3.5, this design allows the model to focus on information from different locations and different expression subspaces, which greatly enhances the model ' s ability to express itself. The following is a simple achievement of multiple attention that can be consulted.

```Python
class MultiHeadAttention(nn.Module):
    """
    Multi-heading mechanism module
    """
    def __init__(self, d_model, num_heads):
        super(MultiHeadAttention, self).__init__()
        assert d_model % num_heads == 0, "d_model must be able to be severed by num_heads"

        self.d_model = d_model
        self.num_heads = num_heads
        self.d_k = d_model // num_heads

        # Define linear transformation layers for Q, K, V and output
        self.W_q = nn.Linear(d_model, d_model)
        self.W_k = nn.Linear(d_model, d_model)
        self.W_v = nn.Linear(d_model, d_model)
        self.W_o = nn.Linear(d_model, d_model)

    def scaled_dot_product_attention(self, Q, K, V, mask=None):
        # 1. Calculation of attention score (QK ⁇ T)
        attn_scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(self.d_k)

        # 2. Application of mask (if available)
        if mask is not None:
            # Sets the mask position to zero as a very small negative number so that the softmax approaches zero
            attn_scores = attn_scores.masked_fill(mask == 0, -1e9)

        # 3. Calculation of attention weights (Softmax)
        attn_probs = torch.softmax(attn_scores, dim=-1)

        # 4. Weighted sum (weight * V)
        output = torch.matmul(attn_probs, V)
        return output

    def split_heads(self, x):
        # Enter the shape of x from (batch_size, seq_length, d_model)
        # Convert to (batch_size, num_heads, seq_length, d_k)
        batch_size, seq_length, d_model = x.size()
        return x.view(batch_size, seq_length, self.num_heads, self.d_k).transpose(1, 2)

    def combine_heads(self, x):
        # Enter the shape of x from (batch_size, num_heads, seq_length, d_k)
        # Change back (batch_size, seq_langth, d_model)
        batch_size, num_heads, seq_length, d_k = x.size()
        return x.transpose(1, 2).contiguous().view(batch_size, seq_length, self.d_model)

    def forward(self, Q, K, V, mask=None):
        # Linear transformation of Q, K, V
        Q = self.split_heads(self.W_q(Q))
        K = self.split_heads(self.W_k(K))
        V = self.split_heads(self.W_v(V))

        # 2. Calculated scaling-up of attention
        attn_output = self.scaled_dot_product_attention(Q, K, V, mask)

        # 3. Merge multiple outputs and effect linear transformations
        output = self.W_o(self.combine_heads(attn_output))
        return output
```

<strong>(3) Ex-Nurural Network</strong>

In every Encoder and Decoder layer, there's one that follows after the multi-directional layer.<strong>Post-wise Feed-Forward Network, FFN</strong> . If the attention level function is to "discrete" information from the whole sequence, then the role of the front feed network is to extract higher-level features from these aggregated information.

The key to this name is "location by location." It means that this front feed network will stand alone in every word vector in the sequence. In other words, for a length, it's a word vector. `seq_len` The sequence, this FPN, will actually be called. `seq_len` The important thing is that all positions share the same set of network weights. This design both preserves the ability to independently process each location and significantly reduces the number of parameters of the model. The network is very simple and consists of two linear variations and a reLU activation function:

$$\mathrm{FFN}(x)=\max\left(0, xW_{1}+b_{1}\right) W_{2}+b_{2}$$

Of which $x$x is the output of the Attention Layer. $W_1,b_1,W_2,b_2 is the learning parameter. Usually, the output dimension of the first linear layer is the output dimension of the `d_ff` It's much greater than the dimension you're entering. `d_model`(e.g. `d_ff = 4 * d_model`) After reLU activation, removable through the second linear layer `d_model` Dimensions. This model of "expanding and narrowing" is considered to help model learning more rich characterizations.

In our PyTorch skeleton, we can use the following codes to achieve this module:

```Python
class PositionWiseFeedForward(nn.Module):
    """
    Pre-position feed network module
    """
    def __init__(self, d_model, d_ff, dropout=0.1):
        super(PositionWiseFeedForward, self).__init__()
        self.linear1 = nn.Linear(d_model, d_ff)
        self.dropout = nn.Dropout(dropout)
        self.linear2 = nn.Linear(d_ff, d_model)
        self.relu = nn.ReLU()

    def forward(self, x):
        # x Shape: (batch_size, seq_len, d_model)
        x = self.linear1(x)
        x = self.relu(x)
        x = self.dropout(x)
        x = self.linear2(x)
        # Final output shape: (batch_size, seq_len, d_model)
        return x
```

<strong>(4) Disable connection and stratumization</strong>

All submodules (e.g. multi-heading and front feed networks) in each of Transformer's encoders and decoder layers are all one `Add & Norm` Operate the package. This combination is designed to ensure that Transformer stabilizes training.

This operation consists of two components:

- <strong>Disable Connection (Add)</strong>: input of sub-module for this operation `x` Add directly to the output of the submodule `Sublayer(x)` Up. This structure solves the deep neural network.<strong>Gradients disappeared (Vanishing Gradients)</strong> Problem. The gradient can be transmitted directly forward through the submodule when it is disseminated in reverse, thus ensuring that the model is effectively trained even if the number of network layers is deep. Its formula can be expressed as $:\text{Output} = x + \text{Sublayer}(x)$.
- <strong>Normalization of Layers (norm)</strong>: The operation consolidates all the features of a single sample with an average value of 0 and a variance of 1. This solves the problem of modeling.<strong>Internal Covariate Shift</strong> Problems in maintaining a stable distribution of inputs for each layer, thereby accelerating the consolidation of models and improving the stability of training.

<strong>3.1.2.5 Location code</strong>

Transformer, as we already know, is centred on a self-care mechanism, which captures dependency by calculating the relationship between any two words in the sequence. However, this calculation has an inherent problem: it does not contain any information about the word sequence or location. For self-direction, the two sequences are fully equal, because it only cares about the relationship between the words and ignores their sequencing. To solve this problem, Transformer introduced the sequence.<strong>Location Encoding (Positive Encoding)</strong> .

The core idea for the location code is to add an additional "location vector" to enter the vector of each word in the sequence, which can represent the information of its absolute and relative location. This position vector is not derived from learning, but is calculated directly by a fixed mathematical formula. This way, even if two characters (for example, both are called) `agent` The semen) are identical, but because they have different positions in the sentence, the vectors that they eventually enter into the Transformer model are unique by adding different location codes. The location codes presented in the original paper are created using the sine and cosine functions, and the formula is as follows:

$$PE_{(pos,2i)}=\sin\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right),$$

$$PE_{(pos,2i+1)}=\cos\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

Of which:

- $pos is the position of the word in the sequence (e.g. $0, $1, $2...)
- $i$is an index of dimensions in the position vector (from $0 to $d_{)\text{model}}/2$)
- $d_{\text{model}It's the dimension of the word embedded vector.

Now, let's make it happen. `PositionalEncoding` The module and the final part of our Transformer skeleton code.

```Python
class PositionalEncoding(nn.Module):
    """
    Adds a location encoding to the word embedded in the sequence.
    """
    def __init__(self, d_model: int, dropout: float = 0.1, max_len: int = 5000):
        super().__init__()
        self.dropout = nn.Dropout(p=dropout)

        # Create a long enough position encoder matrix
        position = torch.arange(max_len).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2) * (-math.log(10000.0) / d_model))

        # size of pe (optional encoding) (max_len, d_model)
        pe = torch.zeros(max_len, d_model)

        # Use even dimension sin, odd dimension cos
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)

        # Register Pe as a buffer so it will not be considered a model parameter, but will move with the model (e.g. to (device))
        self.register_buffer('pe', pe.unsqueeze(0))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x.size(1) is the current input length of the sequence
        # Add Location Encoding to Input Vector
        x = x + self.pe[:, :x.size(1)]
        return self.dropout(x)
```

This subsection is designed primarily to help understand the macro structure of Transformer and the details of the operation of each module within it. Because it complements the knowledge systems of large models in intelligent learning, it does not go further. So we have built a solid framework for understanding modern large language models. In the next section, we will look at the Decoder-Only architecture, and see how it evolved from Transformer's thinking.

### 3.1.3 Decoder-Only Architecture

In the previous section, we built a complete Transformer model, which can work on many end-to-end scenarios. But when the mission is converted to a generic model that talks to people, creates, and is the brain of an agent, perhaps we do not need that complex structure.

Transformer's design philosophy is "understanding, generate." The encoder is responsible for in-depth understanding of the entire sentence entered, creating a context memory that contains global information, and then the decoding device is based on that memory to generate translation. But OpenAI is developing it. <strong>GPT (Generative Pre-trained Transformer)</strong> And then, a simpler idea came up.<sup>[5]</sup>:<strong>The core task of language is to predict the most probable next term.</strong>

Whether it answers a question, writes a story, or generates a code, it is essentially a text sequence that adds the most logical word by word. Based on this idea, GPT makes a bold simplification:<strong>It has completely abandoned the encoder and only maintains the understanding part.</strong> That's it. <strong>Decoder-Only</strong> The structure's coming from.

The working model of the Decoder-Only architecture is known as<strong>Autogressive</strong> It sounds like a very professional term, which actually describes a very simple process:

1. A starting text for the model (e.g., "Datawhale Agent is").
2. The model predicts the next most likely term (e.g. "a").
3. The model adds the word "a" that it has just generated to the end of the input text and creates a new input ("Dataawhale Agent is a").
4. The model is based on this new input and again predicts the next word (e.g. "powerful").
5. Repeats the process continuously until a complete sentence is produced or the condition for cessation is reached.

The model is like a game of text-triggers, and it keeps recalling what it has written, and then thinking about what to write in the next word.

You might ask, "When training is done, the model usually gets the full text once in a while, so how does it guarantee learning predictions?" `t+1` What if you don't look at the back of a word?

The answer is...<strong>Masked Self-Attention</strong> . In the Decoder-Only architecture, this mechanism becomes critical. It works very well:

At the training stage, while a text can be sent to the model in parallel, the model will apply a "cause mask" before the Softmax is unified after the attention mechanism calculates the attention score matrix (i.e., each word score for all other words). This mask will replace the scores of all words that follow the current position with a very large negative. When this matrix with an inexhaustible number passes through the Softmax function, the probability of these positions becomes zero. As a result, the model is mathematically prevented from looking at the information behind it when calculating the expression of any position.

At the generation stage, it is more straightforward: future words have not been generated, and the model can only enter what has been generated as context and predict the next word step by step. The mask ensures that the learning approach is consistent with the self-repeat use at the time of generation, thus allowing the model to rely only on information prior to its current location.

<strong>Advantages of the Decoder-Only Architecture</strong>

This seemingly simple structure, which has brought great success, has the advantage of:

- <strong>Harmonization of training objectives</strong>: The only task of the model is to "predict the next word", a simple objective that is well suited for pre-training on big, unmarked text data.
- <strong>Simple structure, easy to expand.</strong>: Fewer components mean that it is easier to scale up. Today's mega-models like GPT-4, Llama, with hundreds of billions or even trillion of parameters, are based on this simple architecture.
- <strong>Naturally suited to generate tasks</strong>The working model of its own return is perfectly compatible with all the tasks generated (dialogue, writing, code generation, etc.), which is the central reason why it can be the basis for building a universal intelligence.

In sum, the Decoder-Only architecture, which evolved from the Transformer decoder, has opened the era of large language models in which we live today through the simple paradigm of "predict the next word."

## 3.2 Interaction with large language models

### 3.2.1 Tip Project

If we compare the large language models to a very powerful brain, then...<strong>Tip (Prompt)</strong> That's the language that we communicate with the brain. That's how engineering works, and that's how to design precise tips that will guide models to produce the responses that we want to output. A well-designed hint for building intelligence can make a coordinated division of labour between intelligence.


<strong>(1) Model sampling parameters</strong>

When you're using a big model, you'll always see the same thing.`Temperature`The essence of such configurable parameters is to adapt the model's sampling strategy for "probability distribution" so that the output matches the specific scene needs and the right parameters can enhance the performance of Agent in a given scenario.

The traditional probability distribution is calculated by the Softmax formula: $p_i = \\frac{e ⁇{z_i}}{\sum_{j=1}^k e^{z_j}The essence of the sampling parameters is to "reposition" or "cut" distributions according to different strategies, thereby changing the next token of the large model output.

`Temperature`Temperature is the key parameter for controlling model output "randomity" and "certainty". The rationale is to introduce a temperature factor of $T\gt0 and rephrase Softmax to $p_i ⁇{(T)} = \frac{e^{z_i / T}}{\sum_{j=1}^k e^{z_j / T}}$.

When T changes hours, the distribution is " steeper" and the high-probability item weight is further amplified to produce more "conservative" and more repetitive text. When T becomes larger, the distribution is "more flat" and the low-probability item weight increases, creating more "diverse" but potentially inconsistent content.

- The output of low temperatures (0 \\leqslant$Temperature $ \lt $0.3) is more "precision, certainty". Applicable scenarios: Factual tasks: e.g. questions and answers, data calculations, code generation; Rigorous scenarios: interpretation of legal texts, technical writing, academic conceptual interpretation.

- Medium temperature (0.3 \leqslant$Temperature $ \lt $0.7): Output "Equal, Nature". Applicable scenario: Daily conversation: e.g., passenger service interaction, chat robots; Regular creation: e.g. mail writing, product writing, simple story creation.

- High temperature ($0.7  ⁇ leqslant$$\lt2): Output "Innovation, Dispersion." Application of scenery: Creative tasks: e.g. poetry creation, science fiction conception, advertising slogan brainstorm, art inspiration;

`Top-k `: the rationale is to make all tokens in the order of probability from high to low, and tokens of the k top ranking form the "Countbook", followed by "Classification" of the k token's probability of filtering out: $ \\hat{p}_i = \frac{p_i}{\sum_{j \in \text{Can not open message}} p_j}$

- Distinction from and connection with temperature sampling: The temperature sample adjusts the probability distribution (sliding or steep) of all tokens by temperature T and does not change the number of candidates tokens (which is still taken into account in all N). Top-k sample limits the number of candidates to tokens (only k high probability token) by k values and then samples them from them. When k=1 output is fully determined, degradation is "growth sampling".

`Top-p `: the rationale is to rank all tokens in order of probability from high to low, starting with the first token in the order, progressively adding the probability until cumulative and first reaching or exceeding the threshold p: $\sum_{i \in S} p_{(i)} \\geq p$, at which point all the tokens included in the cumulative process form the "nuclear pool", which is eventually consolidated.

- Distinction from and connection with Top-k: Top-p is dynamically adapted to the "long tail" characteristics of different distributions, compared to Top-k, which has fixed cut-off sizes, and is better adapted to extreme situations where the probability is unevenly distributed.


In text generation, when the Top-p, Top-k and temperature coefficients are set simultaneously, the parameters work in a layered filter, with the order of priority being: Temperature Adjustment Top-k ⁇ Top-p. Temperature Adjustment of the steepness of the overall distribution, Top-k retains the highest probability of the k candidate first, and Top-p selects the minimum sum of the cumulative probability of mp from the Top-k result as the final set of candidates. However, it is usually possible to select Top-k and Top-p by selecting one of the two candidates, and if set simultaneously.
Note that if temperature is set to 0, Top-k and Top-p will become irrelevant, because the most likely Token will be the next Token; if Top-k is set to 1 the temperature and Top-p will become irrelevant, because only one Token will be the next Token by Top-k standard.



<strong>(2) Zero samples, single samples and small sample tips</strong>

Based on the number of examples we give models (Exemplar), the tips can be divided into three types. To better understand them, let us use an emotional classification mission as an example of the goal of the model to judge the emotional colour of a text (e.g. positive, negative or neutral).

<strong>Zero sample tips (Zero-shot production)</strong> This means that we don't give any examples of models, and we just let them do their job in accordance with the instructions. This is thanks to the model's powerful panoramic ability to pre-trained in big data.

Case: We give direct instructions to the model to perform emotional classification tasks.

```Python
Text:DatawhaleIt's...AI AgentClasses are great!
Emotion.:Heads
```

<strong>Single sample hint (One-shot production)</strong> We provide the model with a complete example of the format of the mission and the desired output style.

Case: Let's give the model a full "question-the-answer" against a model and then ask our new questions.

```Python
Text:This restaurant's too slow to serve.
Emotion.:Negative

Text:DatawhaleIt's...AI AgentClasses are great!
Emotion.:
```

Models are modelled on the given illustrative format to complete the second paragraph of the text with " Positive " .

<strong>Few sample tips (Few-shot Prompting)</strong> We offer several examples that allow the model to understand more accurately the details, boundaries and nuances of the mission, thereby achieving better performance.

Case: We provide several examples that cover different situations, so that the model has a more comprehensive understanding of the mission.

```Python
Text:This restaurant's too slow to serve.
Emotion.:Negative

Text:The film's flat.
Emotion.:Neutral

Text:DatawhaleIt's...AI AgentClasses are great!
Emotion.:
```

The model combines all the examples and more accurately categorizes the last sentence of emotion as "positive".

<strong>(3) Impact of Directives on Optimization</strong>

Early GPT models (e.g. GPT-3) are mainly "text completion" models, which are good at continuing on the basis of the previous text but do not necessarily understand and implement human instructions well.

<strong>Directive Tunning</strong> It's a fine-tuning technique that uses a large amount of data in command-response formats to further train the pre-training model. After the instruction is refined, the model better understands and follows the instructions of the user. `ChatGPT`, `DeepSeek`, `Qwen`It is a model of its model family that has been fine-tuned by its instructions.

- <strong>A hint for the text completion model (you need to use a few samples to suggest what the Church model is doing):</strong>

```Plain
This is a procedure for the translation of English into Chinese.
English:Hello
Chinese:Hello.
English:How are you?
Chinese:
```

- <strong>A hint to the " Directive to Optimize" model (you can direct the instruction):</strong>

```Plain
Please translate English into Chinese.:
How are you?
```

The appearance of a command-hot has greatly simplified the way we interact with models, making direct, clear and natural language instructions possible.

<strong>(4) Basic tip techniques</strong>

<strong>Role Playing (Role-playing)</strong> By giving the model a specific role, we can direct its response style, tone and knowledge range to make its output more responsive to the needs of the particular scene.

```Plain
# Cases
You're a senior now.PythonProgramming specialist. Explain.PythonMediumGIL(What's the global interpreter lock) to make a beginner understand.
```

<strong>Example context (In-content Example)</strong> This is consistent with the idea of a few sample tips, which are very effective in handling our requests, especially when dealing with complex formats or tasks of a particular style, by providing clear examples of input outputs.

```Plain
# Cases
I need you to extract the product name and user sentiment from the product review.JSONFormat the output.

Comments:This one.“Stardust.”The laptop's screens are amazing, but I don't like the keyboard feeling.
Output:{"product_name": "Stardust laptop.", "sentiment": "Mixed"}

Comments:I just bought it.“Sound”The earphones are good, and the re-launching is beyond my expectations!
Output:
```

<strong>(5) The thought chain</strong>

For complex questions that require logical reasoning, computation or multistep thinking, it is often the case that the answer to the model is wrong to give it directly.<strong>Thinking Chain (Chain-of-Thought, COT)</strong> It is a powerful prompting technique that enhances the model's reasoning on complex tasks by leading the model to "think one by one".

The key to achieving the CTT is to insert a simple introductory phrase into the hint, such as "Please think progressively" or "Let's think step by step".

```Plain
# A thought chain hint.
A basketball team in a season.80We won the game.60%.In the next season, they fight.15It's a game. We won.12Play. What's the total win for the two seasons?
Please think and answer one step at a time.

>>>
(The model may be output)
All right, let's do it step by step.
Step one.:Counting the number of winnings in the first season.
80Field. * 60% = 48The field.
Step two.:The total number of games and the total number of victories for the two seasons are calculated.
Total number of competitions = 80 + 15 = 95The field.
Total number of victories = 48 + 12 = 60The field.
Step three.:Calculates the total success rate.
Total odds. = (Total number of victories / Total number of competitions) * 100% = (60 / 95) * 100% ≈ 63.16%.
So, the overall odds for the two seasons are about.63.16%.
```

By demonstrating its reasoning in a visible way, the model not only makes it easier to arrive at the right answer, but also makes it more credible and easier for us to examine and correct it.

### 3.2.2 Text subwords

We know that the computer can only understand numbers in essence. Therefore, before feeding a large-language model, it must be converted into a digital format that the model can handle. This process of converting text series into digital series is called<strong>Subtitles (Tokenization)</strong> .<strong>Terminator (Tokenizer)</strong> The function is to define a set of rules that cut the original text into one of the smallest units that we call<strong>Character (Token)</strong> .

<strong>3.2.2.1 Why do you need a semiword?</strong>

Early natural language processing tasks may use simple verbs:

- <strong>Word-based</strong> : Splits the sentence into words directly using spaces or punctual symbols. This method is intuitive, but it also faces challenges:
  - Phrase explosions and unlogged words: The amount of vocabulary in a language is huge, and if each word is a stand-alone word, the vocabulary becomes difficult to manage. Worse still, the model will not be able to handle any words that have not appeared in the vocabulary (e.g. "DatawhaleAgent"), which we call "unlogged words" (out-of-text-Vocabulary, OOV).
  - The missing synonym link: The model is difficult to capture the syntax relationship between words that are similar. For example,"look", "looks" and "looking" Three completely different characters are considered, although they have a common core meaning. Similarly, the low frequency words in training data are difficult to learn fully from models because of the small number of times they appear.
- <strong>Word by Character (Character-based)</strong> : Cut text into individual characters. This method is very small (e.g. letters, numbers and points), and there is no OOV problem. Its disadvantage is that most individual characters do not have a separate semantic meaning, and models need to devote more effort to learning how to combine characters into meaningful words, leading to inefficient learning.

Modern large language models are commonly used to balance word size and semantic expression<strong>Subword Tokenization</strong> Algorithm. Its core idea is that it will be common words (e.g., "agent") retain as complete words, and will not be common (e.g.) "Tokenization") Splits into several meaningful sub-words (e.g.) "Token" and "ization". This controls the size of the vocabulary and allows the model to understand and generate new words by combining subwords.

<strong>3.2.2.2 Byte-to-coding algorithms</strong>

Byte-Pair Encoding, BPE is one of the most dominant subword algorithms<sup>[6]</sup>The GPT series model uses this algorithm. Its core idea is very simple, and it can be understood as a "growing" merger:

1. <strong>Initialize</strong>: Initializes the vocabulary for all basic characters that have appeared in the language library.
2. <strong>Inverted Merge</strong>: On the language library, measure the frequency of the occurrence of all adjacent word pairs, find the highest pair, merge them into a new word and add a vocabulary.
3. <strong>Repeat</strong>: Repeat step 2 until the word size reaches the predefined threshold.

<strong>Case presentation:</strong> Suppose our mini-speech library is... `{"hug": 1, "pug": 1, "pun": 1, "bun": 1}`. The BPE training process can be described in Table 3.1 below:

<div align="center">
  <p>Table 3.1 BPE Algorithms Consolidation Process Example</p>
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757249275674-5.png" alt="Course illustration" width="90%"/>
</div>

After the training, the vocabulary reached 10, and we got a new dictional rule. Now, for a word we've never seen before, "bug", the syllable will be searched first. "bug" Whether in the vocabulary, not found; then find "bu", not found; final search "b" and "ug"We found it all, and we cut it down. `['b', 'ug']`.

Here's a simple Python code to simulate the process:

```Python
import re, collections

def get_stats(vocab):
    """Statistical character to frequency"""
    pairs = collections.defaultdict(int)
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols)-1):
            pairs[symbols[i],symbols[i+1]] += freq
    return pairs

def merge_vocab(pair, v_in):
    """Merge word pairs"""
    v_out = {}
    bigram = re.escape(' '.join(pair))
    p = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    for word in v_in:
        w_out = p.sub(''.join(pair), word)
        v_out[w_out] = v_in[word]
    return v_out

# Prepare the language library, add it at the end of each word.</w>Shows the end and cuts the good characters
vocab = {'h u g </w>': 1, 'p u g </w>': 1, 'p u n </w>': 1, 'b u n </w>': 1}
num_merges = 4 # Set Number of Mergers

for i in range(num_merges):
    pairs = get_stats(vocab)
    if not pairs:
        break
    best = max(pairs, key=pairs.get)
    vocab = merge_vocab(best, vocab)
    print(f"I don't think so.{i+1}Submerging: {best} -> {''.join(best)}")
    print(f"New vocabulary (parts): {list(vocab.keys())}")
    print("-" * 20)

>>>
I don't think so.1Submerging: ('u', 'g') -> ug
New vocabulary (parts): ['h ug </w>', 'p ug </w>', 'p u n </w>', 'b u n </w>']
--------------------
I don't think so.2Submerging: ('ug', '</w>') -> ug</w>
New vocabulary (parts): ['h ug</w>', 'p ug</w>', 'p u n </w>', 'b u n </w>']
--------------------
I don't think so.3Submerging: ('u', 'n') -> un
New vocabulary (parts): ['h ug</w>', 'p ug</w>', 'p un </w>', 'b un </w>']
--------------------
I don't think so.4Submerging: ('un', '</w>') -> un</w>
New vocabulary (parts): ['h ug</w>', 'p ug</w>', 'p un</w>', 'b un</w>']
--------------------
```

This code clearly illustrates how BPE algorithms are building and expanding the vocabulary over time through an iterative combination of the most high-frequency adjacent word pairs.

Many of the algorithms that follow are optimized on the basis of BPE. Of these, Google developed WordPiece and SetencePiece, the two most influential.

- <strong>WordPiece</strong>Algorithms used in Google BERT models<sup>[7]</sup>. It's very similar to BPE, but the criterion for combining words is not "highest frequency," but "extremely increasing the probability of a language model for a language library." In simple terms, it gives priority to combining the largest word pairs that increase the "conformity" of the entire language library.
- <strong>SentencePiece</strong>An open phrase tool for Google<sup>[8]</sup>, the Llama series model uses this algorithm. Its greatest feature is that spaces are also treated as a normal character (usually underlined). `_` This makes the syllable and decodering process completely reversible and does not depend on a particular language (e.g. it does not need to know that the Chinese language does not use spaces).

<strong>3.2.2.3 Meaning of the terminograph for the developer</strong>

Understanding the details of the syllable algorithm is not an end, but, as the developer of an agent, understanding the actual effects of the syllable is important, which directly relates to the performance, cost and stability of the syllable:

- <strong>Context Window Limit</strong>: the context window of the model (e.g. 8K, 128K) is the <strong>Token Number</strong>Calculates, not the number of characters or words. In the same paragraph, the number of Tokens may vary significantly in different languages (e.g., Chinese English) or in different syllables. The precise management of input lengths and avoidance of contextual limitations is the basis for the construction of long-term memory intelligence.
- <strong>API cost</strong>: Most models API are billed by Token numbers. Understanding how your text will be divided is a crucial step in estimating and controlling the operation costs of agents.
- <strong>The model's performance is abnormal.</strong>: Sometimes the strange expression of the model is rooted in the symmetry. For example, the model may be very good at computing. `2 + 2`, but for `2+2`(There is no space) Errors may occur, as the latter may be seen by the syllable as an independent, unusual term. Similarly, a word may be cut into a completely different Token sequence because of different initial sizes, thus affecting the model's understanding. When designing the hint and reconciliation model output, consideration of these "traps" can help to improve the elasticity of agents.

### 3.2.3 Calls for open source large language models

In the first chapter of this book, we interact with the large language models to drive our intelligence. It is a fast, easy way, but not the only way. For many scenes that need to deal with sensitive data, wish to run offline, or want to keep the costs in perspective, it is essential to deploy large language models directly locally.

<strong>Hugging Face Transformers</strong> It's a powerful open-source bank that provides standardized interfaces to load and use tens of thousands of pre-training models. We'll use it to complete this exercise.

<strong>Configure Environment and Selection Models</strong>In order to enable most readers to operate smoothly on their PCs, we have chosen a small but powerful model:`Qwen/Qwen1.5-0.5B-Chat`It's an open-source dialogue model with approximately 500 million parameters, small, highly performing, well suited to entry-level learning and local deployment.

First of all, make sure you have the necessary library in place:

```Plain
pip install transformers torch
```

Yes. `transformers` In the library, we usually use `AutoModelForCausalLM` and `AutoTokenizer` These two categories automatically load the weights and syllables that match the model. The following code automatically downloads the model file and the symmetry that will be required from Hugh Face Hub, which may take some time, depending on your network speed.

```Python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Specify Model ID
model_id = "Qwen/Qwen1.5-0.5B-Chat"

# Set up the device, give priority to GPU
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Loads the terminator
tokenizer = AutoTokenizer.from_pretrained(model_id)

# Load the model and move it to the specified device
model = AutoModelForCausalLM.from_pretrained(model_id).to(device)

print("Models and syllables loaded!")
```

Let's create a dialogue hint. The Qwen1.5-Chat model follows a specific dialogue template. Then you can use the last load `tokenizer` Converts text tips to a number of IDs (i.e. Token IDs) that the model can understand.

```Python
# Prepare dialogue input
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello, please introduce yourself."}
]

# Format input using a template for the phraser
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)

# Encoding Input Text
model_inputs = tokenizer([text], return_tensors="pt").to(device)

print("Enter text after encoded:")
print(model_inputs)

>>>
{'input_ids': tensor([[151644, 8948, 198, 2610, 525, 264,  10950, 17847, 13,151645, 198, 151644, 872, 198, 108386, 37945, 100157, 107828,1773, 151645, 198, 151644, 77091, 198]], device='cuda:0'), 'attention_mask': tensor([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]],
       device='cuda:0')}
```

We can call the model now. `generate()` The method is to generate answers. The model will output a series of Token IDs, which represents its answers.

And finally, we need to use the syllable. `decode()` The way to translate these numbers into text that humans can read.

```Python
# Use model to generate answers
# max_new_tokens controls how many new Tokens can be generated by models at most
generated_ids = model.generate(
    model_inputs.input_ids,
    max_new_tokens=512
)

# Token ID to generate cutout input
# So we decode only the new parts of the model.
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

# Token ID generated by decoding
response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

print("\nModel answer:")
print(response)

>>>
My name is Thong Yi, and it's a pre-trained language model developed by Aliyun, which answers questions, creates words, and expresses opinions, and writes codes. My main function is to introduce them in a variety of fields.
For assistance, including but not limited to::Language understanding, text generation, machine translation, question-and-answer system, etc. Can I help you?
```

When you run all the codes, you'll see on your local computer the model-generated introduction to the Qwen model. Congratulations, you've successfully deployed and run an open-source large-language model locally!

### 3.2.4 Model selection

In the previous section, we had successfully run a small open-source language model locally. Naturally, this raised a question of critical importance to agent developers: how should we choose the most appropriate model for a given task in the context of the hundreds of models now being put together?

Selecting a language model is not simply a "maximum, strongest" pursuit, but a decision-making process that balances performance, cost, speed and deployment. This section will first combo the key considerations of the model selection and then combo the current mainstream closed-source and open-source models.

As large-language model technologies are developing at a high rate, new models, new versions and versions are emerging at a very rapid pace. This section is written in such a way as to provide an overview and selection of current mainstream models, but to draw attention to the fact that the specific model versions and performance data mentioned in the text may change over time and list only some of the work that is incomplete. We focus more on the core technical characteristics, trends and universal selection principles in agent development.

<strong>3.2.4.1 Key considerations for model selection</strong>

When selecting a large-language model for your agent, an integrated assessment can be made from the following dimensions:

- <strong>Performance and capability</strong>This is the core consideration. Different models are good at different tasks, either longer than logical reasoning and code generation, or more than creative writing or multilingual translation. You can assess the combined capabilities of models by reference to some open benchmark tests (e.g. LMSys Chatbot Arena Leaderboard).
- <strong>Cost</strong>For closed-source models, the costs are mainly reflected in the API call costs, usually based on Token numbers. For open-source models, the costs are reflected in the hardware (GPU, memory) and mobility required for local deployment. The selection needs to be based on the expected usage and budget of the application.
- <strong>Speed (delayed)</strong>: For agents that require real time interaction (e.g., passenger uniforms, games, NPC), the speed at which models respond is critical. Some lightweight or optimized models (e.g. GPT-3.5 Turbo, Claude 3.5 Sonet) perform better in terms of delay.
- <strong>Context Window</strong>: The maximum number of Tokens that the model can process once. For agents that need to understand long files, analyse code libraries or maintain long-term conversation memories, a model with a larger context window (e.g. 128 K Token or higher) is necessary.
- <strong>Deployment pattern</strong>The API is used in the simplest way, but data need to be sent to third parties and limited to service provider terms. Local deployment ensures data privacy and maximum self-control, but requires more technology and hardware.
- <strong>Ecology and tool chain</strong>The prevalence of a model also determines the maturity of its surrounding ecology. Mainstream models usually have a wealth of community support, curricula, pre-training models, fine-tuning tools and compatible development frameworks (e.g. LangChain, LlamaIndex, Hugging Face Transports), which can greatly accelerate the development process and reduce the difficulty of development. Selecting a model with active communities and improved tool chains can make solutions and resources easier to find in case of problems.
- <strong>fine-tuning and customization</strong>: The fine-tuning capacity of the model is critical for agents that need to process data in a given area or perform a specific task. Some models provide easy fine-tuning interfaces and tools that allow developers to customize the model using their data sets, thereby significantly improving the performance and accuracy of the model in a given scene. Open source models usually provide greater flexibility in this regard.
- <strong>Safety and ethics</strong>The potential security risks and ethical issues are also becoming more prominent as large language models are widely used. Models need to be selected taking into account their manifestations in terms of bias, toxicity, hallucinations, and input from service providers or open-source communities in the safe and responsible AI of models. Models are not negligible considerations for applications that are accessible to the public or involve sensitive information.

<strong>3.2.4.2 Overview of closed-source models</strong>

The closed-source model usually represents the front line of current AI technology and provides a stable, easy-to-use API service, which is the preferred option for building high performance intelligence.

1. <strong>OpenAI GPT Series</strong>The latest GPT-5 upgrades multi-modular capabilities and general intelligence to new heights, capable of seamless processing of text, audio and image input and generating corresponding outputs, and significantly increasing response speed and naturality, especially in real-time voice conversations.
2. <strong>Google Gemini Series</strong>Gemini Ultra is its most powerful model for highly complex tasks; Gemini Pro applies to a wide range of missions, providing high performance and efficiency; Gemini Nano optimizes equipment end-to-end deployment. The latest Gemini 2.5 models, such as Gemini 2.5 Pro and Gemini 2.5 Flash, further enhance the reasoning capacity and the inner window, especially Gemini 2.5 Flash, apply to scenes requiring rapid response at a faster rate of reasoning and cost-effectiveness.
3. <strong>Anthropic Claude Series</strong>The Claude 3 series includes Claude 3 Opus (the smartest, most efficient), Claude 3 Sonnet (the balance between performance and speed) and Claude 3 Haiku (the fastest and compact model, which is applicable to near real-time interaction). The latest Claude 4 series model, such as Claude 4 Opus, has made significant progress in common intelligence, complex reasoning and code generation, further enhancing its ability to handle long-term and multi-state tasks.
4. <strong>Mainstream models in the country</strong>China has developed a number of competitive closed-source models in the field of large-language models, represented by the words of ERNIE Bot, Hunyuan, Pangu-α, SparkDesk and Moonshot AI, which have a natural advantage in Chinese processing and are deeply empowered with indigenous industries.

<strong>3.2.4.3 Overview of open source models</strong>

Open-source models provide the highest degree of flexibility, transparency and autonomy for developers, and create a prosperous community ecology. They allow developers to deploy locally, customize fine-tuning, and have complete model control.

- <strong>Meta Llama Series</strong>The Llama series, launched by Meta, is an important milestone in the open-source large language model. The series, with its excellent integrated capabilities, open licensing agreements and strong community support, serves as the basis for many derivative projects and studies. The Llama 4 series, published in April 2025, is the first model of Meta to use a hybrid expert (MoE) structure that significantly enhances computing efficiency by only activation of the components of the model needed to handle a given task. The series contains three clearly located models: Lama 4 Scout, which supports 10 million token's context window, is designed for long file analysis and mobile deployment. The Llama 4 Maverick focuses on multimodular capabilities, which are excellent in terms of coding, complex reasoning and multilingual support.
- <strong>Mistral AI Series</strong>: The Mistral AI, from France, is well known for its "small-size, high-performance" model. Its latest model, Mistral Media 3.1, was published in August 2025, with a significant increase in accuracy and response speed in tasks such as code generation, STEM reasoning and cross-cutting questions and answers. The benchmark test is better than Claude Sonet 3.7 and Llama 4 Maverick's equivalent. It has original multi-modular capabilities to process both image and text blending and internalize "speeching" layers to help enterprises achieve brand-compliant outputs.
- <strong>Open-source domestic forces</strong>The country's producers and scientific institutions are also actively embracing the open source, such as Ali Baba.<strong>Qwen</strong> Serial and Tsinghua University in collaboration with AI <strong>ChatGLM</strong> They provide a strong Chinese language capacity and build active communities around themselves.

For intelligent developers, closed-source models provide easy access to open-boxing, while open-source models give us the freedom to customize what we want. Understanding the characteristics and representative models of these two major camps is the first step in making smart technology choices for our agent projects.

## 3.3 Zooming rules and limitations of large language models

The LLMs have made remarkable progress in recent years, with their growing boundaries of competence and applications becoming richer. Behind these achievements, however, is a profound understanding of the relationship between the size of the model, the volume of data and the computing resources, that is,<strong>Scaling Laws</strong>At the same time, as an emerging technology, LLMs face many challenges and constraints. This section will explore these core concepts in depth, with the aim of helping readers to understand the boundaries of LLMs' capabilities in a comprehensive way, thereby avoiding the risks of building agents.

### 3.3.1 Zooming rules

<strong>Scaling Laws</strong>It reveals a predictable relationship between model performance and model parameters, training data, and computing resources. This discovery provides theoretical guidance for the continued development of large language models, setting out the underlying logic that increased resource input can systematically enhance model performance.

The study found that under the logarithmic- logarithmic coordinate system, the performance of the model (usually measured by loss of Los) was smooth with the three factors of parameter, data and calculation.<sup>[9]</sup>In short, as long as we add these three elements on a continuous and proportional basis, the model's performance will be increased predictably and smoothly, without obvious bottlenecks. This finding provides clear guidance for the design and training of the large model: to maximize the size of the model and the amount of training data, resources permitting.

Early studies focused more on increasing the number of model parameters, but DeepMind made important amendments to the "Chinchilla Law" proposed in 2022.<sup>[10]</sup>. The law states that in order to achieve optimal performance, under a given calculation budget,<strong>Best match between model parameters and training data</strong>Specifically, the optimal model should be smaller than previously widely thought, but much more data is needed for training. For example, a 70 billion-billion-parameter Chinchilla model, which is trained four times more than GPT-3 (17.5 billion-parameter) is more effective than the latter. This finding corrects one-sided perceptions of "the bigger the better", emphasizes the importance of data efficiency and guides the design of many more efficient models, such as the Llama series.

The most surprising product of the scaling rule is the "emergence of capabilities." The emergence of capabilities is the sudden display of entirely new capabilities that are completely non-existent or underperforming in small models, for example, when the size of the model reaches a certain threshold.<strong>Chain-of-Thought</strong> , <strong>Command Following (Instract Following)</strong> This phenomenon suggests that mega-linguistic models are more than simply memories and restatements, and that they may develop some deeper abstract and reasoning in the learning process. For agent developers, the emergence of capabilities means that the choice of a sufficiently large-scale model is a prerequisite for complex autonomous decision-making and planning.

### 3.3.2 Model hallucinations

<strong>Model hallucination</strong>Usually, the content generated by a large-language model conflicts with objective facts, user input, or context information, or creates non-existent facts, entities, or events. The essence of the illusion is that the model is produced with excessive confidence that the information has been "created" rather than accurately retrieved or reasoned.<sup>[11]</sup>For example:

- <strong>Factual hallucinogenics</strong> : Models generate information that is not consistent with the reality of the world.
- <strong>Faithful illusions</strong> : In tasks such as text digests, translations, etc., the resulting content does not faithfully reflect the meaning of the source text.
- <strong>Introspective hallucinations</strong> : The material generated by the model directly contradicts the input information.

The illusion is the result of a combination of multiple factors. First, training data may contain information that is wrong or contradictory. Second, the self-regression mechanism of the model determines that it only predicts the next most likely term, without an built-in fact-verification module. Finally, in the face of a task that requires complex reasoning, the model may make mistakes in the logical chain, thus "collating" the wrong conclusion. For example, a tourism plan Agent may recommend a location that does not exist in reality, or book a wrong flight number.

In addition, large language models face challenges such as insufficient timeliness of knowledge and biases in training data. The capability of large language models is derived from their training data. This means that the knowledge they have is the latest material in their training data collection. The models will not be able to understand or respond correctly to events, emerging concepts or the latest facts after that date. At the same time, training data often include prejudices and stereotypes in human society. When models learn about these data, they inevitably incorporate and reflect those prejudices.<sup>[12]</sup>.

In order to improve the reliability of large language models, researchers and developers are actively exploring a variety of methods for detecting and mitigating hallucinations:

1. <strong>Data level</strong>: Through quality data cleansing, introduction of factual knowledge and enhanced learning and human feedback (RLHF)<sup>[13]</sup>And reduce hallucinations from the source.
2. <strong>Model level</strong>: Explore new model structures, or allow models to express their uncertainty about the generated content.
3. <strong>ELECTRONIC AND PRODUCTION LEVEL</strong>:
   1. <strong>Retrieving enhanced generation (Retrieving General, RAG)</strong> <sup>[14]</sup>: This is one of the current effective ways of mitigating hallucinations. The RAG system guides models to generate fact-based answers by retrieving relevant information from an external knowledge base (e.g., document databases, web pages) before generation.
   2. <strong>Multistep reasoning and authentication</strong>: Lead the model to multistep reasoning and conduct self-checking or external validation at each step.
   3. <strong>Introduction of external tools</strong>: Allow models to call external tools (e.g. search engines, calculators, code interpreters) to obtain real-time information or to make accurate calculations.

Although the problem of illusions cannot be completely eliminated in the short term, the above-mentioned strategies can significantly reduce their frequency and impact and increase the reliability and usefulness of large language models in their practical application.

## 3.4 Summary of this chapter

This chapter presents the basic knowledge needed to build an agent, focusing on the larger language model (LLM) that is its core component. Starting with the early development of the language model, the content describes the Transformer structure in detail and describes the ways in which it interacts with LLM. Finally, the chapter provides an overview of the current mainstream model's ecology, development patterns and its inherent limitations.

<strong>Review of the core knowledge points:</strong>

- <strong>Model evolution and core architecture</strong>This chapter goes back from the statistical language model (N-gram) to the neuronet model (RNN, LSTM), to the Transformer architecture that lays the foundation for a modern LLM. Through the code "top-down", it dismantles the core components of Transformer and explains the critical role of the self-care mechanism in parallel computing and capturing long-distance dependence.
- <strong>Interaction with models</strong>This chapter describes two core links that interact with LLM: Prompt Engineering, which guides model behaviour, and Text Subwords (Tokenization), which is the basis for understanding model input processing. Through local deployment and operation of open-source model practices, theoretical knowledge is applied in practice.
- <strong>Model ecology and selection</strong>: This chapter systematically combes the key elements to be weighed in selecting models for agents and provides an overview of the characteristics and positioning of closed-source models represented by OpenAI GPT, Google Gemini and open-source models represented by Llama and Mistral.
- <strong>Rules and limits</strong>This chapter examines the scaling-up rules that drive LLM capacity enhancement and describes the rationale behind it. At the same time, it analyses the inherent limitations of models such as the illusion of fact, the outdated knowledge, which are essential for building reliable, good intelligence.

<strong>Base from LLM to build agent:</strong>

The LLM base of this chapter is primarily designed to help you better understand the birth of large models and the process of development, and contains some reflections on the design of agents. For example, how to design effective hints to guide Agent's planning and decision-making, how to select suitable models according to mission needs, and how to include validation mechanisms in Agent's workstream to circumvent the illusion of models, the solutions are based on this chapter. We are now ready to move from theory to practice. In the next chapter, we will start exploring the model construction of agents, applying the knowledge learned in this chapter to actual intelligent design.
