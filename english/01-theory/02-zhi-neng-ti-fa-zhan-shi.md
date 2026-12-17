<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E5%8F%91%E5%B1%95%E5%8F%B2.md -->

# How agents evolved

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E5%8F%91%E5%B1%95%E5%8F%B2.md)

A rule can handle a fixed request. A planning system can search for a sequence of actions. A language model can also interpret a goal in the user's own words.

**Discuss**  How would each system handle a change of destination?

---

In order to understand in depth why modern intelligence forms today, and why its core design philosophy, this chapter will look back to history: from the classical age of artificial intelligence, looking at how the earliest "smart" is defined in the rules of logic and symbolism; then witnessing a major shift from a single, centralized smart model to a distributed, collaborative intelligent mind; and finally understanding how the "learning" paradigm radically changes the way in which agents acquire their abilities and inspires the modern intelligence that we see today.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-00.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.1 Elevators of AI agents</p>
</div>

As shown in figure 2.1,<strong>Each new paradigm emerged to address the core "pity points" or fundamental limitations of the previous generation.</strong> And the new solutions, while bringing about a leap in capabilities, have also introduced new "limitations" that were difficult to overcome at the time, and that has set the stage for the birth of the next generation of paradigms. Understanding this "problem-driven" iterative journey will help us to grasp more deeply the underlying causes and historical inevitability behind the technological choices of modern intelligence.

## 2.1 Early intelligence based on symbols and logic

The early exploration of artificial intelligence is influenced by the principles underlying mathematical logic and computer science. At that time, researchers generally held the belief that human intelligence, especially the ability to reason logic, could be captured and reproduced by formalized symbol systems. This core idea gave rise to the first important paradigm of artificial intelligence, Symbolicism, also known as "logical AI" or "traditional AI".

In the sense of symbolism, the core of intelligent behavior is the operation of symbols based on a set of clear rules. Thus, an agent can be considered a physical symbol system: it represents the outside world through internal symbols and plans its actions through logical reasoning. The intelligence of this age, whose "smart" is derived entirely from the designer's pre-coded knowledge base and reasoning rules, rather than from self-learning.

### 2.1.1 Physic symbol system hypothesis

Theories of the symbolic age were based on the fact that 1976<strong>Allen Newell.</strong>and<strong>Herbert A. Simon</strong>Joint submission<strong>Physical Symbol System Hypothesis, PSSH</strong><sup>[1]</sup>And these two Turing Prize winners, through this hypothesis, provide theoretical guidance and criteria for determining the achievement of universal artificial intelligence on computers.

The hypothesis consists of two core assertions:

1. <strong>Sufficiency assertion</strong>Any physical symbol system has sufficient means to produce universal intelligence behaviour.
2. <strong>The need for necessity.</strong>: Any system capable of displaying universal intelligence behaviour is by nature a physical symbol system.

Here, the physical symbol system refers to a system that can exist in the physical world, consisting of a distinct set of symbols and a series of processes that operate them, the components of which are shown in figure 2.2. These symbols can be combined into more complex structures (e.g., expressions), while the processes can create, modify, copy and destroy them.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-0.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.2 Composition of the physical symbol system</p>
</div>

In short, PSSH boldly declared:<strong>The essence of intelligence is the calculation and processing of symbols.</strong>

This hypothesis has far-reaching implications. It turns into a specific problem that can be engineered on computers by studying the vague and complex philosophical issues of human mind. It injects strong confidence into early artificial intelligence researchers that, as long as we find the right way to express knowledge and design effective reasoning algorithms, we can create robotic intelligence comparable to humans. The entire study of the symbolism era, from the expert system to automatic planning, is guided almost entirely by this hypothesis.

### 2.1.2 Expert system

In the direct effect of the physical symbol system fiction,<strong>Expert system (Expert System)</strong>The core goal of the expert system is to simulate the ability of human experts to solve problems in specific areas. By coding their knowledge and experience into computer programs, it enables them to give conclusions or recommendations that are even superior to those of human experts in facing similar problems.

A typical system of experts, typically consisting of several core components, such as a knowledge base, a reasoner, and a user interface, has a common structure, as shown in figure 2.3.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-1.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.3 Common architecture of the expert system</p>
</div>


This architecture clearly reflects the design philosophy that separates knowledge from reasoning and is an important feature of symbolism.

<strong>Knowledge base and reasoning machine</strong>

The "intellectual" of the expert system is derived mainly from its two core components: the knowledge base and the reasoning machine.

- <strong>Knowledge Base</strong>: This is the knowledge repository of the expert system for the knowledge and experience of experts in the field.<strong>Knowledge Representation</strong>It's the key to building the knowledge base. One of the most common ways to express knowledge in a specialist system is to:<strong>Generating Rules</strong>These rules link a particular situation (IF part, condition) to the corresponding conclusions or actions (THEN part, conclusion). A complex system of experts may contain hundreds of such rules, which together form a vast knowledge network.
- <strong>Inference Engineering</strong>The reasoning machine is the core computing engine of the expert system. It is a common procedure whose task is to find and apply rules in the knowledge base based on the facts provided by the user, thus drawing new conclusions.
  - <strong>Forward Chaining</strong>: From the known facts, the continuous matching of the IF part of the rule triggers the conclusion of the THEN part and adds the new conclusion to the repository until the end of the day the target is derived or there is no new rule to match. This is a "data-driven" reasoning.
  - <strong>Backward Chaining</strong>From a hypothetical target (e.g. "Does the patient have pneumonia") to find a rule that can deduce it, and then re-integrate the IF part of the rule as a new sub-target, until all the sub-targets are proven by the known facts. This is a "target-driven" reasoning.

<strong>Application case and analysis: MyCIN system</strong>

MYCIN is one of the most famous and influential expert systems in history, developed by Stanford University in the 1970s.<sup>[2]</sup>It is designed to assist physicians in the diagnosis of bacterial blood infections and in recommending appropriate antibiotic treatments.

- <strong>The rationale.</strong>SYCIN collects patients' symptoms, history and results of tests through interactive interaction with doctors. Its knowledge base contains about 600 "IF-THEN" rules, provided by medical experts. The reasonator works mainly in a reverse chain: from the highest point of view of "identifying the fungi," what evidence and conditions are required for reverse extrapolation, and then asks the doctor to obtain this information.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-2.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.4 MYCIN diagram of the reverse chain of reasoning process</p>
</div>

- <strong>Uncertainty treatment</strong>: Medical diagnosis is full of uncertainty. An important innovation for MyCIN is the introduction of<strong>Trusty Factor, CF</strong>The concept, using one-to-one values to give credibility to a conclusion, allows the system to deal with uncertain, vague medical knowledge and give diagnostics with credibility assessments, which are closer to the real world than a simple Boolean logic.
- <strong>Achievements and Meanings</strong>In one assessment, the performance of MYCIN in the diagnosis of blood infection exceeds that of a non-specialist doctor, or even of an expert human being. Its success eloquently demonstrates the validity of the physical symbol system hypothesis: through careful intellectual engineering and symbolic reasoning, machines can indeed show extraordinary "agent" in highly complex areas of specialization. The MYCIN is not only a milestone in the history of expert system development, but also paves the way for subsequent commercialization of artificial intelligence in various vertical areas.

### 2.1.3 SHRDLU

If the specialist system shows the "deepness" of the symbol AI in the field of expertise, then by<strong>Terry Winograd</strong>SHRDLU Project developed in 1968-1970<sup>[3]</sup>As shown in figure 2.5, the SHRDLU is designed to build a complex intelligence that interacts with humans in a micro-environment of "building world" through natural languages. The SHRDLU is a three-dimensional virtual space of simulations, with different shapes, colours, and sizes, and a virtual mechanical arm that captures and moves them. Users give instructions or ask questions about SHRDLU in their own language, and SHRDLU carries out actions or text answers in the virtual world.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-3.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.5 SHRDLU's "building-world" interface</p>
</div>

SHRDLU attracted widespread attention at that time, mainly because it combined for the first time several separate artificial intelligence modules (e.g. language interpretation, planning, memory) into a unified system and made them work together:

- <strong>Natural language understanding</strong>: SHRDLU can interpret complex and ambiguous English sentences. It understands not only direct orders (e.g. `Pick up a big red block.`It also addresses more complex directives, such as:
  - It's a decomposition:`Find a block which is taller than the one you are holding and put it into the box.` In this command, the system needs to understand. `the one you are holding` It refers to the object that is currently being taken from the arm of the machine.
  - Context: Users can say `Grasp the pyramid.`, and then ask again `What does the box contain?`, the system is able to respond to the context.
- <strong>Planning and action</strong>: After understanding the instructions, SHRDLU is able to plan, on its own, a series of actions necessary to accomplish the task. For example, if the instructions are "to put the blue blocks on the red ones," and there is already another green building blocks on the red ones, the system will plan the sequence of actions "to move the green blocks away, then put the blue ones up".
- <strong>Memory and question and answer questions</strong>The user can ask questions about the environment and his/her own behaviour.
  - Ask for the state of the world:`Is there a large block behind a pyramid?`
  - Ask about behavior history:`Did you touch any pyramid before you put the green one on the little cube?`
  - Ask about motive:`Why did you pick up the red block?` SHRDLU can answer:`BECAUSE YOU ASKED ME TO.`

The historical status and impact of SHRDLU has been felt in three main areas:

- <strong>A model of comprehensive intelligence</strong>Before SHRDLU, AI studies focused mostly on a single function. For the first time, it integrated several AI modules, such as language understanding, reasoning planning and operational memory, into a unified system, with the close-ring design of the Sensory-Think-Action, which laid the foundation for modern intelligence research.
- <strong>Universalization of microworld research methods</strong>: Its success has demonstrated the feasibility of exploring and validating the fundamentals of complex intelligence in a simplified and well-defined environment, an approach that profoundly influences subsequent studies of robotics and AI planning.
- <strong>The optimism and reflections that have been generated</strong>: The success of SHRDLU has inspired early optimistic expectations about AGI, but its ability is strictly limited to the build-up world. This limitation has led to long-standing thinking in AI about the difference between "signal processing" and "real understanding" and revealed deep challenges to universal intelligence.

### 2.1.4 Fundamental challenges to symbolism

Despite the achievements of the early projects, since the 1980s, symbolism AI has faced fundamental difficulties inherent in its methodology as it moves from a "microworld" to an open, complex reality. These difficulties can be grouped into two main categories:

<strong>(1) Common knowledge and knowledge acquisition bottlenecks</strong>

The "smart" of a symbolist intelligence depends entirely on the quality and completeness of its knowledge base. However, how to build a knowledge base that supports the real world's interaction has proved to be an extremely difficult task, mainly in two ways:

- <strong>Knowledge Acquisition Bottleneck (Knowledge Action Bottleneck)</strong>The knowledge of the expert system needs to be built by human experts and knowledge engineers through a cumbersome process of interviewing, refining and coding. This process is costly, lengthy and difficult to scale. More importantly, much of the knowledge of human experts is implicit, intuitive, and difficult to articulate as "IF-THEN" rules.
- <strong>Common-sense Problem</strong>: Human behaviour relies on a vast common sense background (e.g. "Water is wet", "Lands cannot be pushed"), but the symbol system is unknown unless it is clearly coded. Building a well-developed knowledge base for a broad, vague common sense remains a major challenge to date, with Project Cyc.<sup>[4]</sup>After decades of effort, its results and applications remain very limited.

<strong>(2) Framework issues and systemic vulnerabilities</strong>

In addition to the challenges at the intellectual level, symbolism faces a logical dilemma in dealing with a dynamically changing world.

- <strong>Framework issue (Frame Production)</strong>: In a dynamic world, it is a logical challenge to determine what is not changed efficiently after an action is implemented by a agent<sup>[5]</sup>It's not possible to calculate for every move to make a clear statement of all the unchanging states, while human beings can ignore unrelated changes without any effort.
- <strong>System vulnerability (Brittlerness)</strong>: The symbol system relies entirely on predefined rules, leading to very "vulnerable" behaviour. Once there are any minor changes or new situations outside the rules, the system may fail completely and not be as flexible as humans. The success of SHRDLU is precisely because it operates in a closed world with well-regulated rules, with the real world filled with exceptions.

## 2.2 Build rules-based chat robots

After looking at the theoretical challenges of symbolism, this section will see how rules-based systems work through a specific programming exercise. We will try to recreate a very influential early chat robot in artificial intelligence history, ELIZA.

### 2.2.1 ELIZA design ideas

ELIZA is a computer scientist at MIT.<strong>Joseph Weizenbaum</strong>A computer program issued in 1966.<sup>[6]</sup>ELIZA is not a single program, but a framework that can implement different "scripts." Among them, the most widely known and successful script is DOCTOR, which imitates a non-directive therapist from Rogers.

ELIZA works in an extremely clever way: it never answers questions or provides information positively, but rather by identifying the key words that are entered by the user, then by applying a predefined set of conversion rules, turning the user's statement into an open question. For example, when the user says, "I feel sorry for my boyfriend", ELIZA may recognize the keyword "I feel sorry for" and apply the rule to generate a response: "Why are you sad for your boyfriend?"

Weisebaum's design was not designed to create an agent that truly "understands" human emotions, but rather to prove that, through simple-word conversion techniques, machines can create a false image of "smart" and "complementary" without understanding the content of dialogue. However, to his surprise, many people who interacted with ELIZA, including his secretary, have emotional dependency on it and are convinced that it can understand itself.

The practice objective of this section is to reproduce the core mechanism of ELIZA in order to understand in depth the strengths and fundamental limitations of this rule-driven approach.

### 2.2.2 Mode matching and text replacement

ELIZA's algorithmal process is based on<strong>Pattern Matching and Text Substitution</strong>This can be clearly broken down into the following four steps:

1. <strong>Keyword recognition and sorting:</strong>Rule library for each keyword (e.g. `mother`, `dreamed`, `depressed`) sets a priority. When you enter a number of keywords, the program selects the rules corresponding to the highest-priority keyword.
2. <strong>Disaggregation rules:</strong>When keywords are found, the program uses a wildcard (`*`) The decomposition rule to capture the rest of the sentence.
   1. <strong>Example of rules</strong>: `* my *`
   2. <strong>User Input</strong>: `"My mother is afraid of me"`
   3. <strong>Capture Results</strong>: `["", "mother is afraid of me"]`
3. <strong>Reorganization rules:</strong>From a set of reorganization rules linked to the decomposition rule, the procedure selects one to generate a response (usually random selection to increase diversity) and uses selectively the content captured in the previous step.
   1. <strong>Example of rules</strong>: `"Tell me more about your family."`
   2. <strong>Generate Output</strong>: `"Tell me more about your family."`
4. <strong>Substitute conversion:</strong>Before reorganization, the proceedings are simply transposed (e.g. `I` → `you`, `my` → `your`) to maintain coherence in the dialogue.

The entire workflow can be expressed in a simple pseudo-coded line of thought:

```Python
FUNCTION generate_response(user_input):
    // 1. Enter user to split words
    words = SPLIT(user_input)

    // 2. Finding the highest-priority keyword rule
    best_rule = FIND_BEST_RULE(words)
    IF best_rule is NULL:
        RETURN a_generic_response() // For example::"Please go on."

    // 3. Use the rule to break down user input
    decomposed_parts = DECOMPOSE(user_input, best_rule.decomposition_pattern)
    IF decomposition_failed:
        RETURN a_generic_response()

    // 4. Convert the decomposed part
    transformed_parts = TRANSFORM_PRONOUNS(decomposed_parts)

    // 5. Use of reorganization rules to generate responses
    response = REASSEMBLE(transformed_parts, best_rule.reassembly_patterns)

    RETURN response
```

Through this mechanism, ELIZA has successfully simplified the complex issue of understanding natural languages into an operational, rule-based model matching game.

### 2.2.3 Realization of the core logic

Now, we turn the technical principles described in the previous section into a simple, operational Python function. The code below achieves a mini-edited ELIZA, which contains a fraction of the rules, but is sufficient to demonstrate its core working mechanisms.

```Python
import re
import random

# Defines the Rule Library: Mode (Regular Expression) - > Response Template List
rules = {
    r'I need (.*)': [
        "Why do you need {0}?",
        "Would it really help you to get {0}?",
        "Are you sure you need {0}?"
    ],
    r'Why don\'t you (.*)\?': [
        "Do you really think I don't {0}?",
        "Perhaps eventually I will {0}.",
        "Do you really want me to {0}?"
    ],
    r'Why can\'t I (.*)\?': [
        "Do you think you should be able to {0}?",
        "If you could {0}, what would you do?",
        "I don't know -- why can't you {0}?"
    ],
    r'I am (.*)': [
        "Did you come to me because you are {0}?",
        "How long have you been {0}?",
        "How do you feel about being {0}?"
    ],
    r'.* mother .*': [
        "Tell me more about your mother.",
        "What was your relationship with your mother like?",
        "How do you feel about your mother?"
    ],
    r'.* father .*': [
        "Tell me more about your father.",
        "How did your father make you feel?",
        "What has your father taught you?"
    ],
    r'.*': [
        "Please tell me more.",
        "Let's change focus a bit... Tell me about your family.",
        "Can you elaborate on that?"
    ]
}

# Definition of pronunciation rules
pronoun_swap = {
    "i": "you", "you": "i", "me": "you", "my": "your",
    "am": "are", "are": "am", "was": "were", "i'd": "you would",
    "i've": "you have", "i'll": "you will", "yours": "mine",
    "mine": "yours"
}

def swap_pronouns(phrase):
    """
    First of all, do the proxies in the input phrase./Second person conversion
    """
    words = phrase.lower().split()
    swapped_words = [pronoun_swap.get(word, word) for word in words]
    return " ".join(swapped_words)

def respond(user_input):
    """
    Generate responses from the rule library
    """
    for pattern, responses in rules.items():
        match = re.search(pattern, user_input, re.IGNORECASE)
        if match:
            # Capture Matched Parts
            captured_group = match.group(1) if match.groups() else ''
            # Make pronoun conversion
            swapped_group = swap_pronouns(captured_group)
            # Randomly select and format one from the template
            response = random.choice(responses).format(swapped_group)
            return response
    # If no particular rule matches, use the last wildcard rule
    return random.choice(rules[r'.*'])

# Main Chat Cycle
if __name__ == '__main__':
    print("Therapist: Hello! How can I help you today?")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Therapist: Goodbye. It was nice talking to you.")
            break
        response = respond(user_input)
        print(f"Therapist: {response}")

>>>
Therapist: Hello! How can I help you today?
You: I am feeling sad today.
Therapist: How long have you been feeling sad today?
You: I need some help with my project.
Therapist: Are you sure you need some help with your project?
You: My mother is not happy with my work.
Therapist: Tell me more about your mother.
You: quit
Therapist: Goodbye. It was nice talking to you.
```

Through the programming practices described above, we can draw a visual summary of the fundamental limitations of the rule-driven system, which are the right ones. `2.1.4` This is a direct confirmation of the symbolicist theoretical challenge:

- <strong>Lack of semantic understanding</strong>: The system does not understand the term. For example, face "I am" <strong>not</strong> "Happy" input, it still matches mechanically. `I am (.*)` The rule also generates semantic responses because it does not understand the role of the negative word "not".
- <strong>No context memory</strong>: System is<strong>Statusless</strong>, each response is based only on the current single sentence and cannot have a consistent multi-cycle dialogue.
- <strong>Extension of the rules</strong>An attempt to add more rules would result in an explosive increase in the size of the rules bank, and conflict between rules and priority management would become extremely complex and ultimately make the system difficult to maintain.

However, despite these obvious shortcomings, ELIZA was famous at the time. "<strong>ELIZA Effect</strong>Many users believe that it understands itself. This vision of intelligence is largely rooted in its clever dialogue strategy (e.g., playing passive questioners, using open templates) and in the emotional projection of human nature.

ELIZA's practice clearly reveals the core contradiction of the symbolicist approach: the system's appearance of intelligent performance depends entirely on the designer's pre-coding rules. However, in the face of the infinite possibilities of real world languages, this incalculable approach is bound to be unextensible. The system has no real understanding, but only implements symbolic operations, which are the root cause of its vulnerability.

## 2.3 Marvin Minsky's Mental Society

The exploration of symbolism and the practice of ELIZA point to a problem: a single, centralized reasoning engine built by pre-set rules seems difficult to reach. No matter how large the system is, the system is always rigid and fragile in the face of the ambiguity, complexity, and immeasurable changes in the real world. This dilemma has prompted some of the best thinkers to reflect on the bottom of artificial intelligence.<strong>Marvin Minsky.</strong>Instead of continuing to try to add more rules to the single core of reasoning, it was in his.<strong>The Society of Mind</strong><sup>[7]</sup> A revolutionary question was raised in the book:"What magical trick makes us intelligent? The trick is that there is no trick. The power of intelligence stems from our vast diversity, not from any single, perfect principle."

### 2.3.1 Reflections on a single corporate smart model

In the 1970s and 1980s, the limits of symbolism became increasingly apparent. Expert systems, although successful in highly vertical areas, were unable to have a child-like common sense; HRDRU, while able to perform in a closed world, could not understand anything outside the world; and ELIZA, while imitating dialogue, knew nothing about its content. All of these systems follow a top-down design: a fully-informed central processor that deals with information and makes decisions based on a unified set of logical rules.

In the face of this widespread failure, Minsky began to raise a number of fundamental questions:

- <strong>What is "understanding"?</strong> When we say that we understand a story, is it a single ability? Or is it actually the result of the concerted work of dozens of different intellectual processes, such as visualization, logical reasoning, emotional resonance, common sense of social relations, etc.?
- <strong>What's common sense?</strong> Is common sense a vast knowledge base that contains millions of logical rules (such as the attempt of Project Cyc) or is it a distributed network that is interwoven by numerous concrete experiences and simple rules?
- <strong>How should intelligence be built?</strong> Should we continue to pursue a perfect, unified logical system, or should we recognize that intelligence itself is "imperfect" and consists of simple parts whose many functions vary and even conflict with one another?

These problems point directly to the core disadvantages of a single corporate smart model. The model attempts to solve all problems with a unified representation and reasoning mechanism, but it is far from what we see as the way natural intelligence (especially human intelligence) works. Minsky believes that the imposition of diversified mental activity into a rigid logical framework is the root cause of stagnation in early artificial intelligence research.

It was on the basis of such reflection that Minsky put forward a subversive vision, which he no longer viewed as a pyramid-like hierarchy, but rather as a flat "society" full of interaction and collaboration.

### 2.3.2 agent as a collaborator

In the theoretical framework of Minski, the definition of smart is different from that of modern intelligence, which we discussed in chapter I. Here the intelligent is an extremely simple, specialized mental process, which is self-intentional. For example, one who identifies lines.`LINE-FINDER`agent, or a holder.`GRASP`agent.

These simple agents are organized to become more powerful.<strong>Agency</strong>One agency is a team of working agents to do a more complex job. For example, one is responsible for building blocks.`BUILD`Agency, probably by`SEE`, `FIND`, `GET`, `PUT`There are multiple substrates of intelligence or institutions. They interact with each other through decentrized activation and inhibition signals to create dynamic control streams.

<strong>Emergence</strong>It's the key to understanding mental-social theory. Complex, purposeful intelligence behavior is not planned for by a high-level agent, but is generated spontaneously from the local interaction between a large number of simple, low-level agents.

Let's take the classic "building the tower" mission as an example of the process, as shown in figure 2.6. When a high-level target appears, it activates a name.`BUILD-TOWER`High-level bodies.

1. `BUILD-TOWER`The agency doesn't know how to execute specific physical actions. Its only function is to activate its subordinates, for example.`BUILDER`.
2. `BUILDER`The structure is also simple, and it may contain only one cyclical logic: activate as long as the tower is not finished.`ADD-BLOCK`Institutions.
3. `ADD-BLOCK`The agency is responsible for coordinating more specific sub-tasks, and it will activate in sequence.`FIND-BLOCK`, `GET-BLOCK`and`PUT-ON-TOP`These three sub-agencies.
4. Each sub-organism is made up of a much lower agent.`GET-BLOCK`The agency will activate the visual system.`SEE-SHAPE`Intelligence, motion system.`REACH`and`GRASP`agent.

In the process, no agent or agency has a global plan for the entire mission.`GRASP`It's only responsible for gripping. It doesn't know what tower is.`BUILDER`It's only responsible for the cycle, and it doesn't know how to control the arm. Yet, when a society of countless "intentional" intelligent beings interacts through simple activating and inhibiting rules, a seemingly highly intelligent act of building a building tower emerges naturally.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-4.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.6 Flowing mechanisms for building the building towers in the "mental society"</p>
</div>

### 2.3.3 Theoretical inspiration for multi-intelligence systems

The most profound effect of mental-social theory is that it's...<strong>Distributional Artificial Intelligence, DAI</strong>And later.<strong>Multi-Intelligence System (Multi-Agent System, MAS)</strong>It provides an important conceptual basis. It leads researchers to think:

<strong>If a mental intelligence emerges through the collaboration of a large number of simple agents, can a stronger "group intelligence" also emerge through collaboration between a number of independent, physically separated computing entities (computers, robots)?</strong>

This question was raised directly by shifting the focus of the study from "How to build a single, fully capable agent" to "How to design an efficient, collaborative group of agents." Specifically, the mental society directly inspired research on multi-smart systems in the following areas:

- <strong>To Centralize Control</strong>The central point of the theory is the absence of a central controller. This idea has been fully inherited by the MAS field, which has been one of the core research topics of the MAS, as well as the design of coordination mechanisms and task allocation strategies without a central node.
- <strong>Emerging Computation</strong>: Solutions to complex problems can be spontaneous from simple local interactive rules. This inspires a large number of algorithms in MAS based on emerging ideas, such as ant algorithms, particle-group optimization, etc., to address complex optimization and search problems.
- <strong>Agent Sociality</strong>The theory of Minski emphasizes interaction (activation, inhibition) between agents. The MAS field expands further by systematically studying the communication languages (e.g. ACL), interactive protocols (e.g. contractual networks), consultation strategies, trust models and even organizational structures, so as to create a real computing society.

It can be said that Minsky's theory of "sensey society" provides an important analytical framework for AI researchers to understand the inner structure of "group intelligence." It provides later researchers with a whole new perspective on the complex system of independent, autonomous, socially capable computing intelligence, thus officially opening the way for multi-intelligence system research.

## 2.4 Evolution of the learning paradigm and modern intelligence

The philosophy of "sensey societies" discussed earlier points the way, at the philosophical level, to group intelligence and decentrized collaboration, but the path to its realization is unclear. At the same time, the fundamental challenges revealed by symbolism in responding to the complexity of the real world also suggest that it is impossible to build truly good intelligence by pre-coding rules alone.

Together, these two clues point to a question: if intelligence cannot be fully designed, can it be learned?

This question opens the age of "learning" of artificial intelligence. Its core objective is no longer to encode knowledge manually, but to build systems that automatically capture knowledge and capacity from experience and data. This section will trace the evolution of this paradigm: from the learning base laid down by the Connectivityism to the interactive learning that reinforces learning to the modern intelligence that today is driven by large language models.

### 2.4.1 From symbol to link

In a direct response to the limitations of symbolism,<strong>Connexionism</strong>Re-emergence in the 1980s. Unlike the design philosophy of symbolism, which is top-down and relies on clear logical rules, interconnectivity is a bottom-up approach inspired by imitation of the nervous network structure of the biobrain.<sup>[8]</sup>Its core ideas can be summarized as follows:

1. <strong>Distribution of knowledge</strong>: Knowledge is stored not in a knowledge base in the form of a clear symbol or rule, but in the form of connecting weights, in a distributed manner between a large number of simple processing units (i.e. artificial neurons). The network's mode of connection itself constitutes knowledge.
2. <strong>Simple Processing Unit</strong>: Each neurons performs only very simple calculations, such as receiving weighted inputs from other neurons, processing them through an active function, and then output the results to the next neurons.
3. <strong>Adjusting weights through learning</strong>: The system's intelligence does not come from complex programs pre-prepared by the designer, but from a "learning" process. The system automatically and invertically adjusts the weight of the connection between neurons based on a learning algorithm (e.g., reverse transmission algorithm) by reaching out to a large number of samples, thus bringing the entire network's output closer to the desired target.

Under this paradigm, intelligence is no longer a passive rule-enforcement logicr, but an adaptive system that can optimize itself through experience. As figure 2.7 shows, this represents a fundamental shift in the idea of building the core of intelligence. Symbolism tries to encode human knowledge to machines, while Connectivity tries to create machines that can learn as much as humans.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-5.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.7 Symmetricism versus Convergence Paradigm</p>
</div>

The rise of entanglementism, especially deep learning, in the twenty-first century, has given agents a strong sense and model recognition capacity to understand the world directly from raw data (e.g. images, voices, text), which is inconceivable in symbolic times. However, how agents can learn to make optimal sequenced decisions in dynamic interactions with the environment needs to be complemented by another learning paradigm.

### 2.4.2 Smart institutions based on enhanced learning

Convergence solves the problem of perception (e.g., "What's in this picture?"), but the more central task of agents is to make decisions (e.g., "What should I do in this case?").<strong>Enhanced Learning (Reinforcement Learning, RL)</strong>It is the learning paradigm that focuses on the issue of sequencing and decision-making. It does not focus on learning directly from the static data that are indicated, but on how to maximize its long-term benefits through direct interaction between agents and the environment.

In the case of AlphaGo, the core self-reciprocation learning process is a classic manifestation of enhanced learning.<sup>[9]</sup>In this process, AlphaGo (intellectual) determines the position (action) of the next game by observing the current layout (environmental state) of the board. After a game is over, it receives a clear signal from the result of the victory: winning is winning in the right direction and losing in the negative. Through these millions of self-matchings, AlphaGo constantly adjusts its internal strategy and learns to choose which action to take in the game, which is most likely to lead to a final victory. The process is entirely autonomous and does not depend on direct guidance from the human chess spectrum.

This learning mechanism, which optimizes its own behaviour by interacting with the environment and by responding to feedback signals, is the core framework for strengthening learning. We will then break down its basic components and working models in detail.

The framework for enhanced learning can be described by several core elements:

- <strong>Agent</strong>Learners and decision makers. In the example of AlphaGo, it is its decision-making process.
- <strong>Environment</strong>: Everything outside is the object with which the intelligent interacts. For AlphaGo, it is the rules of the game and the opponent.
- <strong>& State</strong>: A specific description of the environment at a given time is the basis for making decisions about the agent. For example, the current position of all pieces on the board.
- <strong>Action</strong>: agents can do according to their current state. For example, drop a child at a legitimate location on a board.
- <strong>Reward, Reward</strong>: The environment, after an action by an agent, gives feedback to a marker signal to an agent to evaluate the good or bad of the action in a given state. For example, after a game of chess, victory is rewarded with +1 and failure is rewarded with one.

Based on the above-mentioned core elements, the SLB continues to evolve in a "Sension-Action-Learning" closed circle, with its working pattern as shown in figure 2.8.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-6.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.8 Core interactive cycles of enhanced learning</p>
</div>

The specific steps of this cycle are as follows:

1. At the time step t, agents observe the current state of the environment $S_{t}$.
2. Based on state $S_{t}The agent is based on inside.<strong>Policy, Selenium</strong>Select an action $A_{t}And implement it. The strategy is essentially a mapping from state to action that defines the behaviour of a agent.
3. Environment received action $A_{t}After that, it will be moved to a new state{t+1}$.
4. At the same time, the environment will feed back to a real-time reward for intelligence.{t+1}$.
5. agent uses this feedback (new state $S_{t+1}$R_and reward $R_{t+1}This update is learning.

The learning goal of agents is not to maximize an instant reward for a particular time step, but to maximize it from the moment to the future.<strong>Cumulative Reward</strong>It's also called<strong>Return</strong>This means that smart people need to have a vision, sometimes at the expense of current instant rewards (e.g., the "discard" strategy in chess). By constantly exploring, gathering feedback and optimizing strategies in these cycles, agents can eventually learn to make autonomous decisions and plan for the long term in complex dynamic environments.

### 2.4.3 Pre-training based on large-scale data

Intensive learning empowers intelligent people to learn about decision-making strategies from interactions, but it usually requires big, task-specific, interactive data, leading to a lack of a priori knowledge at the outset of learning and a need to build an understanding of the mission from scratch. Whether symbolism attempts to encode manually or the background knowledge that humans rely on in decision-making, it is missing in the RL intelligence. How do intelligent people get a broad understanding of the world before they start learning about specific tasks?<strong>Natural Language Processing (Natural Language Processing, NLP)</strong>The core of the field emerges on the basis of large-scale data.<strong>Pre-training</strong>.

<strong>From task-specific to generic model</strong>

Before the pre-training paradigm emerged, the traditional natural language-processing model was usually independently trained from scratch on a single-specific task (e.g. emotional analysis, machine translation) on a small and medium-sized data set specifically marked. The model leads to several problems: the model's narrow knowledge base, its difficulty in making the knowledge learned from one mission more extensive to another, and the need for each new task to cost a lot of manpower to mark the data. The introduction of pre-training and fine-tuning (Pre-training, Fine-twining) paradigms completely changed the situation. The core idea was divided into two steps:

1. <strong>Pre-training stage</strong>: first in a common language library containing Internet-level big text data, by<strong>Self-supervised learning (Self-supervised Learning)</strong>The goal of this phase is not to perform any particular task, but to learn the laws, grammatical structure, factual knowledge and context logic inherent in the language itself. The most common objective is to "predict the next word".
2. <strong>Modified phase</strong>: Upon completion of pre-training, the model has learned a wealth of knowledge related to the data set. Then, for a given downstream mission, it is necessary to fine-tune the model using a small amount of the task's label data to adapt it to the corresponding task.

As shown in figure 2.9, this complete process of pre-training and fine-tuning is visualized: the generic text data are developed through self-supervised learning to form a basic model, followed by fine-tuning through mission-specific data and eventually adaptation to downstream tasks.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-7.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.9 "Pre-training - fine-tuning" model diagram</p>
</div>

<strong>The birth and emergence of large language models</strong>

Through pre-training on trillion-level text, the neuronet weight of the large language model has actually built a highly compressed and hidden model of world knowledge. It solves the most difficult "knowledge acquisition bottlenecks" of the symbolic age in a completely new way. And even more amazingly, when the size of models (parameters, data, calculations) cross a certain threshold, they begin to show untrained and unexpectedly untrained.<strong>Emergent Abilities</strong>For example:

- <strong>Context learning (In-content Learning)</strong>: no adjustments to model weights, provided only in input<strong>Several examples (Few-shot)</strong>Even.<strong>Zero-shot</strong>, the model can understand and accomplish new tasks.
- <strong>Chain-of-Thought reasoning</strong>: By leading the model to output a step-by-step reasoning process before answering complex questions, its accuracy in terms of logical, arithmetical and common sense reasoning tasks can be significantly enhanced.

The emergence of these capabilities marks the end of LLM as a mere linguistic model, which has evolved into a component that combines the roles of a vast knowledge base and a universal reasoning engine.

So, in the history of agent development, several key technological puzzles have taken place: symbolism provides the framework for logical reasoning, connectingism and enhanced learning provide the capacity for learning and decision-making, while large language models provide the world's unprecedented pre-trained knowledge and common reasoning. In the next section, we will see how these technologies are integrated into the design of modern intelligence.

### 2.4.4 agents based on large-linguistic models

With the rapid development of large-scale language model technology, LLM-centred intelligence has become a new paradigm in the realm of artificial intelligence. It not only understands and generates human languages, but more importantly, is able to sense, plan, make decisions and perform tasks autonomously through interaction with the environment.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-8.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.10 LLM driven core component architecture for agents</p>
</div>

As noted in chapter I, the interaction of intelligence and the environment can be abstracted into a core cycle. LLM-driven intelligence accomplishes its mission through a continuous, iterative, closed-ring process that works in multiple modules. The process follows the structure shown in figure 2.10, with the following concrete steps:

1. <strong>Perception</strong> : Process started<strong>Perception Module</strong>. It's coming from the sensor.<strong>External Environment</strong> Receive original input, form<strong>Observation</strong>. These observations (e.g. user commands, API returns data or changes in environmental status) are the starting point for smart decision-making and are then transmitted to the reflection stage.
2. <strong>Think</strong> : This is the cognitive core of the intelligent, the corresponding figure.<strong>Planning module (Planning Module)</strong> and<strong>large language model (LLM)</strong> And that's what you do.
   - <strong>Planning and fragmentation</strong>First, the planning module receives observational information and conducts advanced strategy development.<strong>Reflection</strong> and<strong>Self-critical (Self-criticism)</strong> Mechanisms such as those that divide macro-goals into more concrete and implementable steps.
   - <strong>Logic and decision-making</strong>: subsequently, as the centre<strong>LLM</strong> Receives instructions from the planning module and shares with<strong>Memory module</strong> Interact to integrate historical information. LLM takes an in-depth reasoning and ultimately decides the specifics of the next course of action, usually as one<strong>Tool Call (Tool Call)</strong>.
3. <strong>Action</strong> : Upon completion of the decision-making process, the action phase will be completed by<strong>Execution Module</strong> is responsible. The LLM-generated tool call command is sent to the execution module. The module parses the command from<strong>Toolbox (Tool Use)</strong> Select and call appropriate tools (e.g. code implementer, search engine, API, etc.) to interact with the environment or to perform tasks. The actual interaction with the environment is intelligence.<strong>Action</strong>.
4. <strong>Observation</strong> and cycle: Actions change the state of the environment and produce results.
   - The tool returns one after it is executed<strong>Tool Results (Tool Resault)</strong> LLM, which constitutes a direct feedback on the effects of action. At the same time, the actions of agents have changed the environment, creating a whole new one.<strong>State of Environment</strong>.
   - The tool results together with the new state of the environment constitute a whole new round.<strong>Observation</strong>. This new observation will be captured again by the sensory module, while the LLM will be based on the results of the operation<strong>Update memory (Memory Update)</strong>So you can start the next round of "Sensitization-Think-Action".

This modularized synergetic mechanism and the continuous iterative cycle constitute the core workflow of LLM-driven intelligence to solve complex problems.



### 2.4.5 Overview of key nodes in agent development

The history of artificial intelligence is not a straight one-way street, but a journey of more than half a century of interwoven, competitive, and integrated core intellectuals. Understanding this journey helps us to see the deep roots of the current paradigm of intelligent architecture.

Three major trends have dominated the research paradigm over time:

1. <strong>Symbolism</strong> _Other Organiser<strong>Herbert A. Simon</strong> , <strong>Marvin Minsky.</strong> The pioneers, who believe that the core of intelligence lies in the operation and logic of symbols, have inspired SHRDLU, knowledge-driven expert systems that understand natural language directives, and "deep blue" computers that have achieved great success in the chess field.
2. <strong>Connexionism</strong> : It is inspired by simulation of the brain's neural network. Though early development is limited, it is.<strong>Jeffrey Hinton.</strong> The reverse transmission algorithm, driven by researchers, provides the basis for the recovery of the nervous network. Ultimately, with the advent of the age of deep learning, this idea is now being mainstreamed through models such as congested neural networks, Transformer, etc.
3. <strong>Behaviorism</strong> It emphasizes the best strategy for learning by interacting with the environment and by testing the wrongs. Modernizing it is a strengthened learning process. From early TD-Gammon to AlphaGo, who combines with deep learning and beats the top human chess player, this genre empowers agents to learn complex decision-making behaviour from experience.

The mega-linguistic model, represented by the GPT series, is itself the product of connectingism, but it has become the core "brain" for implementing symbolic reasoning, tools for mobilizing and planning decisions, forming a modern intellectual architecture for a combination of neuro-signals. To look at this development landscape in a systematic way, figure 2.11 below provides a clear overview of the key theories, projects and events in the history of artificial intelligence development from the 1950s to the present, providing the reader with a clear overview of the whole picture of the chapter's knowledge.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-9.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.11 Smart development evolution time line (incomplete version)</p>
</div>

Thanks to breakthroughs in mega-linguistic models, the smart technology stacks are more dynamic and diverse than ever before. Figure 2.12 shows a typical technology warehouse overview of the current AIAgent field, covering all aspects from bottom models to upper levels of application.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/2-figures/1757246501849-10.png" alt="Course illustration" width="90%"/>
  <p>Figure 2.12 AI Agent Technology Stack Overview</p>
</div>

The technology warehouse was released by Letta in November 2024.<sup>[10]</sup>It has stratification and classification of tools, platforms and services related to AI intelligents, providing us with a valuable reference for understanding current market patterns and technological choices.

## 2.5 Summary of this chapter

This chapter reviews the historical context of intelligent development and explores the process from birth to evolution of its core ideas, covering several key paradigm revolutions in the field of artificial intelligence:

- <strong>The Exploration and Limitation of Symbolism</strong>From the classical age of artificial intelligence, this chapter describes how the early agents represented by the expert system tried to simulate intelligence through "knowledge + reasoning." By building a rules-based chat robot, we are deeply aware of the boundaries of this paradigm and the fundamental challenges it faces.
- <strong>The bud of distributed intelligence.</strong>This revolutionary idea reveals that complex whole-of-the-art intelligence can emerge from the interaction of simple local units, providing important philosophical inspiration for subsequent multi-intellectual system research.
- <strong>Learning the evolution of paradigms</strong>It has witnessed a fundamental change in the way intelligence acquires capacity. It has ranged from the ability of connectivity to the ability of intelligent people to sense the world, to enhanced learning to make the best decisions in their interactions with the environment, to a large language model based on large-scale pre-training in data (LLLM), which has provided unprecedented world knowledge and universal reasoning.
- <strong>The birth of modern intelligence.</strong>Finally, we analyse the LLM-driven agent. By analysing its core components (models, memories, planning, tools, etc.) and working principles, we understand how the technological ideas of history have integrated technology into the architecture of modern Agent.

Through this chapter, we not only understand where modern intelligence is coming from, as described in chapter I, but also create a macro-perception framework for the evolution of intelligent technology. It can be seen that the development of agents is not a simple technological trajectories, but rather an intellectual change in how to define "agents", acquire "knowledge" and make "decisions".

Since the core of modern intelligence is a large-language model, a deeper understanding of its underlying principles is essential. The next chapter will focus on the larger-language model itself, exploring its underlying concepts and laying a solid foundation for subsequent advanced applications in multi-intellectual systems.



## Exercises

> <strong>Hint</strong>: Some of the following exercises have no standard answers aimed at helping learners to build a systematic understanding of the history of agent development and to develop them"It's the way it is."Technological insight.

1. Physics System Hypothetical<sup>[1]</sup>It's the cornerstone of the theory of the symbolic age.

   - That's a lie."Sufficiency assertion"and"The need for necessity."What's the difference?
   - In conjunction with this chapter, indicate the problems encountered by the symbolist intelligence in practice with regard to this hypothesis."Sufficiency"A challenge?
   - Is a large-language model driven agent compatible with the physical symbol system hypothesis?

2. Expert system MyCIN<sup>[2]</sup>Consider that there are significant successes in the field of medical diagnosis, but this has not been applied on a large scale in clinical practice.

   > <strong>Hint</strong>: can be analysed from a variety of perspectives, including technical, ethical, legal, user acceptance, etc.

   - Except for those mentioned in this chapter"Knowledge acquisition bottlenecks"and"Vulnerability"What other factors may impede the application of specialist systems in high-risk areas such as health?
   - How do you design a system to overcome the limitations of MyCin if you're going to design a medical diagnostic intelligence?
   - In which vertical areas, the rules-based system of experts is still a better option than in-depth learning? Please give examples.

3. In section 2.2, we have a simplified version of the ELIZA chat robot.

   > <strong>Hint</strong>: This is a practical exercise that proposes the actual preparation of codes

   - Adding 3-5 new rules to ELIZA to enable it to deal with more diverse settings for dialogue (e.g., talking about work, learning, hobbies, etc.)
   - Make a simple one."Context Memory"Function: ELIZA will be able to remember the key information (e.g., name, age, occupation) that users have mentioned during the dialogue and will be quoted in the follow-up dialogue
   - For ELIZA and[ChatGPT](https://chatgpt.com/), list the essential differences in at least three dimensions
   - Why is the rule-based approach to open-area dialogue encountered?"Combining explosions"Problems and difficulties in extending maintenance? Can mathematical methods be used to illustrate them?

4. Marvin Minski is here."Mental society"Theory<sup>[7]</sup>A revolutionary view was put forward: intelligence stems from the collaboration of a large number of simple agents, not from a single perfect system.

   - Figure 2.6"Build the building tower.", in the case of `GRASP` What happens to the system when intelligence suddenly fails? What are the advantages and disadvantages of this decentrized architecture?
   - Will"Mental society"Theory and some current multi-intellectual systems (e.g.,[CAMEL-Workforce](https://docs.camel-ai.org/key_modules/workforce), [MetaGPT](https://github.com/FoundationAgents/MetaGPT), [CrewAI](https://github.com/crewAIInc/crewAI)What are the linkages and differences between them?
   - Marvin Minski thinks that intelligence can be"Unintentional."The simple process, but now the large language models and agents tend to have a strong reasoning capability. Does that mean that?"Mental society"Theories no longer apply in the age of large language models?

5. Intensive learning and supervised learning are two different learning paradigms.

   - Using AlphaGo as an example of the enhanced learning process"Wrong learning."How the mechanism works
   - Why is enhanced learning particularly suited to the issue of sequenced decision-making? What is the difference between it and the nature of monitoring learning in terms of data needs?
   - Now we need to train an intelligent person who can play Super Mario. What data are needed to monitor learning and enhance learning, respectively? What is more appropriate for this task?
   - What is the key role of enhanced learning in the training of large language models?

6. Pre-training - fine-tuning the paradigm is an important breakthrough in modern artificial intelligence.

   - Why did you say pre-training settled the symbolism era?"Knowledge acquisition bottlenecks"Question. What are the essential differences in how they are expressed in knowledge?
   - The majority of the knowledge of pre-training models is derived from Internet data, and what are the problems that this may pose? How can the above be mitigated?
   - Do you think..."Pre-training -- fine-tuning"Is the paradigm likely to be replaced by a new paradigm, or will it persist?

7. Let's say you're designing one."Smart Code Review Assistant", it automatically reviews code submission (Pull Request), outlines the logic of code achievement, checks code quality, identifies potential BUGs, and makes suggestions for improvement.

   - If the system had been designed in the 1980s in the era of symbolism, how would it be achieved? What difficulties would it encounter?
   - How would you achieve this if you had an age of deep learning (around 2015) without a large language models?
   - How do you design the architecture of this agent in the current age of mega-linguistic models and agents? What modules should it contain (Ref. 2.10)?
   - Compared to these three times, it shows how the evolution of intelligent technology has made this task..."It's almost impossible."And become"It's possible."



## References

[1] NEWELL A, SIMON H A. Computer science as empirical inquiry: symbols and search[J]. Communications of the ACM, 1976, 19(3): 113-126.

[2] BUCHANAN B G, SHORTLIFFE E H, ed. Rule-based expert systems: the MYCIN experiments of the Stanford Heuristic Programming Project[M]. Reading, Mass.: Addison-Wesley, 1984.

[3] WINOGRAD T. Understanding natural language[M]. New York: Academic Press, 1972.

[4] LENAT D B, GUHA R V. Cyc: a midterm report[J]. AI magazine, 1990, 11(3): 32.

[5] MCCARTHY J, HAYES P J. Some philosophical problems from the standpoint of artificial intelligence[C]//MELTZER B, MICHIE D, ed. Machine intelligence 4. Edinburgh: Edinburgh University Press, 1969: 463-502.

[6] WEIZENBAUM J. ELIZA: a computer program for the study of natural language communication between man and machine[J]. Communications of the ACM, 1966, 9(1): 36-45.

[7] MINSKY M. The society of mind[M]. New York: Simon & Schuster, 1986.

[8] RUMELHART D E, MCCLELLAND J L, PDP RESEARCH GROUP. Parallel distributed processing: explorations in the microstructure of cognition[M]. Cambridge, MA: MIT Press, 1986.

[9] SILVER D, HUANG A, MADDISON C J, ed. Mastering the game of Go with deep neural networks and tree search[J]. Nature, 2016, 529(7587): 484-489.

[10] LETTA. The AI agents stack[EB/OL]. (2024-11) [2025-09-07]. https://www.letta.com/blog/ai-agents-stack.
