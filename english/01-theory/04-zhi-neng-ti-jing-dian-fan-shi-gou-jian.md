<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/04_%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md -->

# Three ways to solve a task

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/04_%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md)

ReAct uses a tool result to choose the next action. Plan-and-Solve starts with a plan. Reflection reviews an attempt and suggests a change.

**Discuss**  Which method would you use if a train sold out halfway through a booking?

---

A modern agent, whose core ability is to connect the reasoning of large language models to the outside world. It can understand user intentions, dismantle complex missions, and ultimately achieve its goals by using a range of "tools" such as code interpretors, search engines, and API.

In order to better organize the process of "thinking" and "action" of agents, industry has developed a number of classic architecture paradigms. In this chapter, we will focus on the three most representative of them, and move from zero to zero:

- **ReAct (Reasoning and Acting):** A paradigm that closely combines "thinking" and "action" to allow agents to think and do as they please, to adjust dynamically.
- **Plan-and-Solve:** A paradigm of "rethinking back" is one in which agents generate a complete plan of action and are then strictly enforced.
- **Reflection:** A paradigm that empowers intelligent individuals to "reflect" and optimizes results through self-criticalness and revision.

After learning about this, you may ask why "repeated wheels" are being created with many excellent frameworks such as LangChain and LlamaIndex on the market? The answer is that, although mature frameworks have a significant advantage in engineering efficiency, direct use of highly abstract tools does not help us understand how the design mechanisms behind them work, or what benefits they can. Second, the process exposes the engineering challenges of the project. The framework addresses many issues, such as the resolution of model output formats, the re-testing of tools to fail, and the prevention of the death cycle of intelligence. Hand-in-hand addressing these issues is the most direct way to build the capacity for system design. Finally, and most importantly, mastering the design principles will enable you to truly transform from a framework's "user" to a "creater" of a smart application. When standard components fail to meet your complex needs, you will have the ability to customise depth and even to build a whole new body of intelligence from zero.

##  ReAct

When the LLM client is ready, we'll build the first, and the most classic, intelligent paradigm.<strong>ReAct (Reason + Act)</strong>.

REACT is Reassoning + Acting, presented by Shunyu Yao et al., 2022, paper by["ReAct: Synergizing Reasoning and Acting in Language Models"](https://react-lm.github.io/)The core idea is to mimic the human solution.<strong>(Reasoning)</strong> and<strong>Action</strong> A visible combination forms a "think-action-observation" cycle.

Many of the Agent modules in frameworks such as LangChain, LlamaIndex and AgentScope can see the shadow of this paradigm.

It is intuitive: the model starts with one step in reasoning, gets feedback from the external environment, then goes with the next step, and alternately.

LLM itself is prone to a lack of real-time information and to hallucinations. React makes it a "step-by-step" step, and continues to judge each step according to the return of the tool.

![ReAct-LLM](https://oss.javaguide.cn/github/javaguide/ai/agent/ReAct-LLM.png)



###  Rect Workflow

Prior to the birth of React, the mainstream approach can be divided into two categories: one based on the "pure thinking" type, such as:<strong>Thinking Chain (Chain-of-Thought)</strong>It leads the model to complex logic, but it cannot interact with the outside world and is prone to factual illusions; the other is the "pure action" model, which directly outputs the actions to be implemented, but lacks planning and error correction capacity.

The trick of Rect is that it realizes that<strong>Thinking and acting are mutually reinforcing.</strong>. Think about guiding the actions, and the results of the actions are revised. To that end, the Rectangular model guides the model through a special prompting project, so that each step of its output follows a fixed trajectory:

- <strong>Thought (thinking):</strong> This is the "inner monologue" of a agent. It analyses the current situation, breaks down tasks, sets up plans for the next step, or reflects on the results of the previous step.
- <strong>Action:</strong> It's a specific action that the agents decide to take, usually calling an external tool, for example. `Search['Wigand's latest cell phone.']`.
- <strong>Observation (observation):</strong> This is execution.`Action`, e.g. a summary of the search results or the return value of the API.

The intelligent will repeat this. <strong>Thought -> Action -> Observation</strong> The cycle of adding new observations to the historical record, forming a growing context until it`Thought`It says that the final answer is found and the results are exported. The process creates a powerful synergy:<strong>The reasoning makes the action more purposeful, while the action provides a factual basis for the reasoning.</strong>

We can put this process in a formal way, as shown in figure 4.1. Specifically, at each time, the agent strategy (i.e., the big-language model $ \pi) will follow the initial question of $ q and the "action-watch" historical trajectory of all previous steps. $ (a_1, o_1), \\dots, (a_){t-1},o_{t-1}$, to generate current thinking $th_t$ and action $a_t$:

$$\left(th_t,a_t\right)=\pi\left(q,(a_1,o_1),\ldots,(a_{t-1},o_{t-1})\right)$$

Then the tool in the environment $T$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ will execute action and return a new observation.$o_t$$$:

$$o_t = T(a_t)$$

This cycle continues, adding a new $ (a_t, o_t) pair to history until the model judges the task in its thinking of $th_t.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-1.png" alt="ReActin the pattern“Think.-Action-Observation”Cyclical" width="90%"/>
  <p>Figure 4.1 "Thinking-action-observation" synergy cycle in the ReAct paradigm</p>
</div>

This mechanism applies in particular to the following scenarios:

- <strong>Tasks requiring external knowledge</strong>: e.g., searching for real-time information (weather, news, stock prices), knowledge in the search profession, etc.
- <strong>Tasks that need to be accurately calculated</strong>: Hand over the math problem to the calculator tool to avoid LLM computational errors.
- <strong>Tasks need to interact with API</strong>: e.g., operating a database, calling an API for a service to perform a specific function.







### React features, limitations and debugging techniques

By making a rect agent happen, we not only have a working process, but also have a deeper understanding of its inner mechanisms. Any technology paradigm has its flashpoints and points for improvement, and this section will summarize rect.

(1) Main features of Rect

1. <strong>High interpretability</strong>One of the greatest advantages of rect is transparency. `Thought` Chains, we can see clearly the "heart-to-heart journey" of an agent at every step – why it chooses this tool and what it intends to do next. This is essential to understanding, trust, and debug the behaviour of a agent.
2. <strong>Dynamic planning and correction capacity</strong>: Unlike the one-time formula for generating a complete plan, rect is "step, step." It is based on every step taken from the outside world `Observation` I'm here to make a dynamic adjustment. `Thought` and `Action`. If the results of the previous search are not ideal, it can amend the search word and try again in the next step.
3. <strong>Tool synergy capacity</strong>The React paradigm naturally combines the reasoning of large language models with the implementation capacity of external tools. LLM is responsible for organizing (planning and reasoning), and the tools for solving specific problems (search, calculation), working together, breaking down the inherent limitations of a single LLM in terms of timeliness of knowledge, accuracy of calculation, etc.

(2) The inherent limitations of React

1. <strong>Strong reliance on the LLM's own capabilities</strong>: The success of the Rect process is highly dependent on the bottom LLM combined capacity. If the LLM 's logical reasoning capability, command compliance capacity or formatting output capacity is insufficient, it is easy to be present `Thought` The link creates a false plan, or it's in... `Action` The chain generation does not comply with the instructions in the format, resulting in a disruption of the entire process.
2. <strong>Efficiency of implementation</strong>Each call is accompanied by network delay and costing. For complex tasks that require many steps, this chain of "think-action" can lead to higher total time and cost.
3. <strong>Vulnerability of hints</strong>: The stable operation of the entire mechanism is based on a well-designed template for hints. Any minor change in the template, or even word differences, may affect the behaviour of LLM. Moreover, not all models follow predefined formats on a continuous and stable basis, which increases uncertainty in their practical application.
4. <strong>Could be the best part of it.</strong>: Step-by-step decision-making models mean that the agent lacks a global, long-term planning. It can be driven by the immediate nature of the problem. `Observation` The choice of a seemingly correct but not optimal path in the long run, even in some cases caught in a "turn-in-the-field" cycle.

(3) Debugging techniques

When you build a rect agent that does not act as intended, you can debug it from the following:

- <strong>Check for complete hints</strong>: Prints the complete hint that is finally formatted and contains all historical records before every call to LLM. This is the most direct way to trace the LLM decision source.
- <strong>Analyse original output</strong>: When output resolution failed (e.g. regular expression does not match) `Action`) It is important to print the original, unprocessed text to which LLM returns. This helps you to judge whether LLM does not follow the format or whether your resolution logic is incorrect.
- <strong>Input and Output of Validation Tool</strong>: Checking out intelligence-generated `tool_input` Whether it is the desired format for the tool function, while ensuring that the tool returns `observation` Formats are understandable and processed by agents.
- <strong>Adjust the example in the hint (Few-shot Prompting)</strong>: If the model has been error-prone, one or two complete "Thought-Action-Observation" success stories can be added to the hint, and examples can guide the model to better follow your instructions.
- <strong>Try different models or parameters</strong>: replacement of a more capable model or adjustment `temperature` Parameters (usually set to zero to ensure certainty of output) sometimes provide a direct solution.

## Plan-and-Solve

Now, after we've mastered React, this reactionary, step-by-step agent paradigm, we're going to explore a very different but equally powerful approach.<strong>Plan-and-Solve</strong>. By definition, this paradigm clearly divides the mandate into two phases:<strong>Planning (Plan) before implementation (Solve)</strong>.

If Recact, like an experienced detective, adjusts its investigative direction at any time, based on a step-by-step reasoning of the site; then Plan-and-Solve, more like an architect, must draw a complete blueprint (Plan) before starting work, and then work strictly on it (Solve). In fact, the Agent model, which we now use in many of the big model tools, is integrated into this design model.

### Plan-and-Solve works

Plan-and-Solve Production by Lei Wang in 2023<sup>[2]</sup>Its core motivation is to address the problem of the ease of "de-orbiting" of the chain of thought in dealing with complex and multi-step issues.

Unlike React, which integrates thinking and action at every step, Plan-and-Solve decomposes the entire process into two core phases, as shown in figure 4.2:

1. <strong>Planning phase (Planning Phase)</strong>: First of all, the smart person receives the complete problem of the user. Its first task is not to solve the problem directly or to call on the tool, but rather to find out.<strong>Decompose the problem and develop a clear, step-by-step plan of action</strong>And it's actually a call product of a large language models.
2. <strong>Implementation Phase (Solving Case)</strong>: When a complete plan is obtained, the intelligence enters the implementation phase. It will<strong>Implementation on a case-by-case basis, in strict compliance with planned steps</strong>. Each step of implementation may be a separate LLM call or processing of the previous result until all the steps planned are completed and the answer is finally available.

This "first-in-first-in-first-in-first-out" strategy allows intelligence to maintain greater unity of purpose in dealing with complex tasks that require long-term planning and avoid losing direction in intermediate steps.

We can put this two-stage process in formal form. First, the planning model is $\pi_.\text{plan}$$P = (p_1, p_2, \dots, p_n):

$$
P = \pi_{\text{plan}}(q)
$$

Then, at the implementation stage, implement the model $\pi_ ⁇\text{solve}The planned steps will be completed on a case-by-case basis. For step $i, the solution $s_i will depend on the original problem $q, $P$ and the results of all previous steps (s_1, \dots, s_){i-1})$:

$$
s_i = \pi_{\text{solve}}(q, P, (s_1, \dots, s_{i-1}))
$$

The final answer is the outcome of the last step.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-2.png" alt="Plan-and-SolveA two-stage workflow of the paradigm" width="90%"/>
  <p>Figure 4.2 Two-stage workflows in Plan-and-Solve paradigm</p>
</div>

Plan-and-Solve applies particularly to complex tasks that are structurally strong and can be clearly decomposed, such as:

- <strong>Multistep Math Application</strong>: The calculation steps need to be listed and then solved one by one.
- <strong>Report writing that integrates multiple sources of information</strong>: The structure of the report (Introduction, data source A, data source B, summary) needs to be planned and then filled in one by one.
- <strong>Code Generation Task</strong>: The structure of functions, classes and modules needs to be designed and implemented on a case-by-case basis.

### Planning phase

In order to highlight the advantages of the Plan-and-Solve paradigm in structured reasoning tasks, we will not use the tool approach, but will do so through the design of hints.

Such tasks are characterized by the fact that the answers cannot be derived from a single query or calculation, and that questions must be broken down into a series of logical sub-steps, followed by a sequential solution. This happens to fulfil Plan-and-Solve's core ability to "plan first, then implement".

<strong>Our objective is to:</strong>"A fruit shop sells 15 apples on Monday. The number of apples sold on Tuesday is twice the number on Monday. The number sold on Wednesday is five fewer than on Tuesday. How many apples have been sold on these three days?"

This is not a particularly difficult question for a large-language model, but it contains a clear logical chain for reference. In some practical and logical difficulties, if the large model does not have a high quality of reasoning to be precise, it can be used to design its own Agent mission. Smart institutions need:

1. <strong>Planning phase</strong>: First, the problem is broken down into three separate calculation steps (the calculation of Tuesday sales, the calculation of Wednesday sales, and the calculation of total sales).
2. <strong>Implementation phase</strong>: The calculation is then carried out on a step-by-step basis, strictly as planned, and the results of each step are used as the next input to arrive at the sum.

The goal of the planning phase is to get the large-language model to receive the original problem and to output a clear, step-by-step plan of action. The plan must be structured so that our code can be easily deciphered and executed one by one. So the hints that we design need to be clear about the role and tasks of the model and give an example of the output format.

````python
PLANNER_PROMPT_TEMPLATE = """
You're a top man.AIPlanning specialists. Your task is to break up the complex issues raised by users into a plan of action consisting of a number of simple steps.
Please ensure that each step in the plan is an independent, implementable sub-mission, and that it follows a logical sequence.
Your output must be one.Pythonlist, each element is a string describing the subtask.

Problem: {question}

Please output your plan strictly according to the following format:,```pythonand```It's necessary as a prefix.:
```python
["Step 1", "Step 2", "Step 3", ...]
```
"""
````

This hint ensures the quality and stability of the output by:
- <strong>Role Settings</strong>: "top-level AI planning specialists", which stimulates the professional competence of the model.
- <strong>Synchronising folder</strong>: The objectives of "decomposed issues" are clearly defined.
- <strong>Format constraints</strong>: Forced to output a string in a Python list format, which greatly simplifys the resolution of the subsequent code, making it more stable and reliable than the interpretation of the natural language.

Next, we'll put this hint in a logical seal. `Planner` Classes, this class is also our planners.

```python
# Assuming that the HelloAgentsLLM class in llm_client.py is defined
# from llm_client import HelloAgentsLLM

class Planner:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def plan(self, question: str) -> list[str]:
        """
        A plan of action based on user questions.
        """
        prompt = PLANNER_PROMPT_TEMPLATE.format(question=question)

        # To generate the plan, we build a simple list of messages.
        messages = [{"role": "user", "content": prompt}]

        print("--- Generating plans ---")
        # Use current output to get the complete plan
        response_text = self.llm_client.think(messages=messages) or ""

        print(f"• Plan generated:\n{response_text}")

        # List string for parsing LLM output
        try:
            # Found it.```pythonand```Content between
            plan_str = response_text.split("```python")[1].split("```")[0].strip()
            # Run a string safely using ast.literal_eval and convert it to the Python list
            plan = ast.literal_eval(plan_str)
            return plan if isinstance(plan, list) else []
        except (ValueError, SyntaxError, IndexError) as e:
            print(f"⁇  Error while parsing plan: {e}")
            print(f"Original response: {response_text}")
            return []
        except Exception as e:
            print(f"An unknown error occurred while parsed the plan: {e}")
            return []
```

### Executor and Status Management

In Planner (`Planner`Once we have a clear blueprint for action, we need an implementer.`Executor`The implementer is responsible not only for using a large-language model to solve each sub-issue, but also for a key role:<strong>Status Management</strong>. It must document the results of each step of implementation and provide them as a context for subsequent steps to ensure a smooth flow of information throughout the mission chain

The implementer's hint is different from the planner. It's not about decomposition, it's about<strong>Focus on addressing this current step on the basis of the context where it already exists</strong>. Therefore, the message needs to contain the following key information:

- <strong>The original question.</strong>: Ensure that the model remains aware of the ultimate objective.
- <strong>Full plan</strong>: The model is informed of the location of the current step throughout the mission.
- <strong>Historical steps and results</strong>: Provide the work done so far as a direct input into the current steps.
- <strong>Current steps</strong>: Clarify which specific tasks the model needs to address now.

```python
EXECUTOR_PROMPT_TEMPLATE = """
You're the best.AIExecutive expert. Your task is to solve the problem in a step-by-step manner, in strict compliance with the given plan.
You will have before you the original questions, the complete plan, and the steps and results that have been achieved so far.
Please focus on the solution.“Current steps”,And only the final answer to that step, not any additional explanation or dialogue.

# Original question:
{question}

# Complete plan:
{plan}

# Historical steps and outcomes:
{history}

# Current steps:
{current_step}

Please output only for“Current steps”Answer:
"""
```

We'll execute the logical seal to `Executor` category. This category will circulate the calendar, call LLM and maintain a historical record (state).

```python
class Executor:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def execute(self, question: str, plan: list[str]) -> str:
        """
        The plan is to implement and resolve the problem gradually.
        """
        history = "" # String used to store historical steps and results

        print("\n- In the process of implementation -")

        for i, step in enumerate(plan):
            print(f"\n- >According to steps. {i+1}/{len(plan)}: {step}")

            prompt = EXECUTOR_PROMPT_TEMPLATE.format(
                question=question,
                plan=plan,
                history=history if history else "None", # If it's the first step, history is empty.
                current_step=step
            )

            messages = [{"role": "user", "content": prompt}]

            response_text = self.llm_client.think(messages=messages) or ""

            # Update history to prepare for next steps
            history += f"Steps {i+1}: {step}\nResults: {response_text}\n\n"

            print(f"Steps {i+1} Completed, result: {response_text}")

        # When the cycle ends, the last response is the final answer.
        final_answer = response_text
        return final_answer
```

Now we have separate plans. `Planner` and responsible for "implementation" `Executor`. The last step is to integrate the two components into a single agent `PlanAndSolveAgent` . We will create a major category `PlanAndSolveAgent`Its duties are very clear: to receive an LLM client, to initialize an internal planner and implementer, and to provide a simple `run` The way to start the whole process.

```python
class PlanAndSolveAgent:
    def __init__(self, llm_client):
        """
        Initialises the agent, while creating the example of the planner and implementer.
        """
        self.llm_client = llm_client
        self.planner = Planner(self.llm_client)
        self.executor = Executor(self.llm_client)

    def run(self, question: str):
        """
        Run the full process of the agent:Planning, then implementation.
        """
        print(f"\n- Start dealing with the problem -\nQuestion: {question}")

        # 1. Call planner generation plan
        plan = self.planner.plan(question)

        # Check if the plan was successfully generated
        if not plan:
            print("\n- Terminating of the mission - - \nNo effective action plan could be generated.")
            return

        # 2. Call the implementer implementation plan
        final_answer = self.executor.execute(question, plan)

        print(f"\n- Mission accomplished - -\nFinal answer: {final_answer}")
```

Here. `PlanAndSolveAgent` The category is designed to reflect the principle of "assembly better than inheritance". It does not contain complex logic in itself, but rather as a coordinator (Orchestra) that clearly calls on its internal components to perform its tasks.

### Run instance and analysis

The complete code also refers to the code repository attached to the book. `code` folder, here only the final results are shown.

````bash
--- Let's start with the problem. ---
Problem: A fruit shop sells on Monday.15An apple. The number of apples sold on Tuesday is twice that of Monday. The number sold on Wednesday is less than Tuesday.5One. How many apples have been sold these three days?
--- Generating plan ---
🧠 Calling xxxx Model...
✅ Large language model response successful.:
```python
["Calculate number of apples sold Monday: 15", "Calculate the number of apples sold on Tuesday: the number of Mondays x 2 = 15 = 2 = 30", "Calculate the number of apples sold on Wednesday: Tuesday - 5 = 30 - 5 = 25", "Calculated total sales for three days: Monday + Tuesday + Wednesday = 15 + 30 + 25 = 70"]
```
✅ Plan generated:
```python
["Calculate number of apples sold Monday: 15", "Calculate the number of apples sold on Tuesday: the number of Mondays x 2 = 15 = 2 = 30", "Calculate the number of apples sold on Wednesday: Tuesday - 5 = 30 - 5 = 25", "Calculated total sales for three days: Monday + Tuesday + Wednesday = 15 + 30 + 25 = 70"]
```

--- Under implementation ---

-> Steps under way 1/4: Counting the number of apples sold Monday.: 15One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
15
✅ Steps 1 Completed, results: 15

-> Steps under way 2/4: Count the apples sold on Tuesday.: Number of Mondays × 2 = 15 × 2 = 30One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
30
✅ Steps 2 Completed, results: 30

-> Steps under way 3/4: Count the apples sold on Wednesday.: Number of Tuesdays - 5 = 30 - 5 = 25One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
25
✅ Steps 3 Completed, results: 25

-> Steps under way 4/4: Calculating the total sales for three days: Monday. + Tuesday. + Wednesday. = 15 + 30 + 25 = 70One.
🧠 Calling xxxx Model...
✅ Large language model response successful.:
70
✅ Steps 4 Completed, results: 70

--- Mission accomplished. ---
Final answer.: 70
````

From the output log above, we can see clearly the work flow of the Plan-and-Solve paradigm:

1.  <strong>Planning phase</strong>: agent calls first `Planner`This structured plan provides the basis for subsequent implementation.
2.  <strong>Implementation phase</strong>: `Executor` It follows the resulting plan step by step. In each step, it takes historical results as its context, ensuring the correct transmission of information (e.g. step 2 correctly uses step 1 results "15", step 3 correctly uses step 2 results "30").
3.  <strong>Result</strong>: The whole process is logical, the steps are clear, and ultimately the agents have precisely arrived at the correct answer "70".

## Reflection

In the model that we have achieved, the work flow of agents ends once they have completed their mission. However, the initial answers that they generate, both in terms of the trajectory of their actions and the end result, may be fallacious or need to be improved. The core idea of the Reflection mechanism is precisely to introduce an idea for a agent.<strong>Post-hoc self-correction cycle</strong>It enables it to look at its work, to detect shortcomings and to optimize it in an iterative manner, like human beings.

### The core idea of the Reflection Mechanism

The inspiration for the Reflection mechanism comes from the learning process of humans: we do a proofreading of the first draft, and we do a math test. This idea is reflected in many studies, such as Shinn, Noah, the Reflexion Framework, which was developed in 2023.<sup>[3]</sup>. Its core workflow can be summarized as a simple three-step cycle:<strong>Implementation - > Reflection - > Optimization</strong>.

1. <strong>Execute</strong>First of all, agents try to accomplish their mission using methods we know about (e.g., Rect or Plan-and-Solve) and generate a preliminary solution or track of action. This can be considered a "preliminary".
2. <strong>Reflection</strong>Then the intelligent enters into a reflection phase. It calls for an example of a large-language model that is independent or with a special hint to play the role of a "judgor." This "judgor" looks at the "preliminary draft" that comes out of the first step and evaluates it from a variety of dimensions, such as:
   - <strong>Factual error</strong>: Is there something contrary to common sense or known facts?
   - <strong>Logical loopholes</strong>: Are there inconsistencies or contradictions in the reasoning process?
   - <strong>Efficiency issues</strong>: Is there a more direct and concise path to accomplish the task?
   - <strong>Can not open message</strong>: has some key constraints or aspects of the problem been ignored? According to the assessment, it will generate a structured section<strong>Feedback (feedback)</strong>, identifies specific problems and suggestions for improvement.
3. <strong>Refinement</strong>: Finally, the agents, using the first draft and the feedback as new contexts, have again called on the large language models, requiring it to amend the first draft based on the feedback content and to produce a better "revision".

As shown in figure 4.3, this cycle can be repeated several times until the reflection phase does not reveal new problems or reaches the pre-set limit of the number of iteratives. We can put this process of iterative optimization in a formal way. Assuming that $O_i is the output from the $i-$O_0 is the initial output, reflect on the model $o ⁇ pi ⁇\text{reflect}You'll generate feedback for $O_i. $F_i:
$$
F_i = \pi_{\text{reflect}}(\text{Task}, O_i)
$$
Next, optimise the model $\pi_ ⁇\text{refine}The new version of the output will be generated with the original task, the previous output and feedback{i+1}$:
$$
O_{i+1} = \pi_{\text{refine}}(\text{Task}, O_i, F_i)
$$



<div align="center">
<img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-3.png" alt="Reflectionof the mechanism(s)“Implementation-Reflections-Optimization”Italic loops" width="70%"/>
<p>Figure 4.3 Implementation - Reflection - Optimization of the iterative cycle in the Reflection Mechanism</p>
</div>



Compared to the first two models, the value of Reflection is:

- It provides an internal error loop for agents that no longer rely exclusively on feedback from external tools (React Organization) to correct higher-level logical and tactical errors.
- It transforms one-time mandate implementation into a continuous optimization process, significantly improving the ultimate success rate and the quality of answers to complex missions.
- It built a temporary for intelligence.<strong>"Short-term memory"</strong>The whole trajectories of "execution-reflect-optimization" have created a valuable track of experience, not only in terms of knowing the final answer, but also in terms of how you can evolve from the flawed first draft to the final version. And, to go further, this memory system can be, too.<strong>It's a model.</strong>Allowing agents to reflect on and amend outputs other than text (e.g. codes, images, etc.) lays the foundation for building stronger multimodular intelligence.

### Case setting and memory module design

In order to reflect the Reflection mechanism in the field, we will introduce memory management mechanisms, because reflection usually corresponds to the storage and extraction of information, and if the context is long enough, it is often a lot of redundancies that are brought in by "appraisers" to get all the information directly and then to reflect.<strong>Code Generation & Overtime</strong>.

The goal of this step is to: "Preparate a Python function to find all prime numbers (prime numbers) between 1 and n."

The mission is to test the excellent scenario of the Reflection mechanism:

1. <strong>There is a clear optimised path</strong>: The code initially generated by the large language models is likely to be a simple but inefficient regression.
2. <strong>Think clearly.</strong>: The question of "over time" or "over time" can be found through reflection.
3. <strong>Optimization of clear direction</strong>: Based on feedback, it can be optimized as an iterative version more efficiently or as a version of the MOU model.

The core of Reflection lies in an iterative system, which presupposes that it will remember previous attempts and feedback. Thus, a short-term memory module is essential for achieving the paradigm. This memory module will store the full trajectory of each implementation-reflection cycle.

```python
from typing import List, Dict, Any, Optional

class Memory:
    """
    A simple short-term memory module to store the action and reflection trajectory of agents.
    """

    def __init__(self):
        """
        Initializes an empty list to store all records.
        """
        self.records: List[Dict[str, Any]] = []

    def add_record(self, record_type: str, content: str):
        """
        Adds a new record to your memory.

        Parameters:
        - record_type (str): Type of record ('execution' or 'reflection').
        - content (str): Specific contents of the record (For example, generated code or reflection feedback).
        """
        record = {"type": record_type, "content": content}
        self.records.append(record)
        print(f"⁇  Memory updated, add a new '{record_type}' Record.")

    def get_trajectory(self) -> str:
        """
        Formats all memory records into a coherent string text for the construction of a hint.
        """
        trajectory_parts = []
        for record in self.records:
            if record['type'] == 'execution':
                trajectory_parts.append(f"--- Last round of attempts (codes)---\n{record['content']}")
            elif record['type'] == 'reflection':
                trajectory_parts.append(f"--- Reviewer feedback ---\n{record['content']}")

        return "\n\n".join(trajectory_parts)

    def get_last_execution(self) -> Optional[str]:
        """
        Obtained the latest implementation results (For example, the latest generation code).
        If not available, return None.
        """
        for record in reversed(self.records):
            if record['type'] == 'execution':
                return record['content']
        return None
```

Here. `Memory` The design of the class is relatively simple, and the main subject is:

- Use a list `records` To store every action and reflection in sequence.
- `add_record` The method is to add new entries to the memory.
- `get_trajectory` This approach is at the core, and it "sequenced" the memory trajectory into a text that can be inserted directly into subsequent hints, providing the complete context for reflection and optimization of the model.
- `get_last_execution` It will facilitate our access to the latest "preliminary draft" for reflection.



### Encoding of Reflecting agents

Got it. `Memory` Modules are the basis on which we can build now `ReflectionAgent` The core logic. The work flow of the entire agent will revolve around the implementation-reflect-optimization cycle that we discussed earlier, and will lead to different roles for the mega-linguistic model through well-designed hints.

(1) Phrasing design

Unlike the previous paradigm, the Reflection mechanism requires multiple roles of hints to work together.

1. <strong>Initial Execute Phrasing (Execution Prompt)</strong> : This is the introduction to the first attempt by an agent to solve the problem, the content is relatively direct and only requires the model to perform the assigned task.

```bash
INITIAL_PROMPT_TEMPLATE = """
You're a senior.PythonProgrammer. Please prepare a copy of the following request:Pythonfunction.
Your code must contain a full functional signature, document string and followPEP 8Code Code.

Request: {task}

Please directly output the code, without any additional explanation.
"""
```

2. <strong>Rethinking Tips</strong> : This hint is the soul of the Reflection mechanism. It shows that models act as "code reviewers", critically analyze the code generated in the previous round and provide specific, actionable feedback.

````bash
REFLECT_PROMPT_TEMPLATE = """
You're an extremely strict code reviewer and a senior algorithm engineer, with a great deal of demands on code performance.
Your mission is to review the following:PythonCode and focus on finding it.<strong>Algorithmic Efficiency</strong>Main bottlenecks.

# Original task:
{task}

# Code to be reviewed:
```python
{code}
```

Please analyse the time complexity of the code and think about whether there is one.<strong>It's better in algorithms.</strong>The solution is to significantly improve performance.
If so, please indicate clearly the deficiencies of the current algorithm and make concrete and feasible suggestions for improvements (e.g., use of sift instead of trial separation).
If the code is at the top of the algorithm, you can answer it.“No improvement required.”.

Please just output your feedback, and do not include any additional explanation.
"""
````

3. <strong>Optimizing hints (Refinement Prompt)</strong> : Upon receipt of feedback, the hint will guide the model to modify and optimize the original code based on the feedback content.

````bash

REFINE_PROMPT_TEMPLATE = """
You're a senior.PythonProgramr. You're optimizing your code based on feedback from a code review specialist.

# Original task:
{task}

# The code you tried last round:
{last_code_attempt}
Feedback from reviewers:
{feedback}

Please generate an optimized new version of the code based on feedback from the reviewers.
Your code must contain a full functional signature, document string and followPEP 8Code Code.
Please directly output the optimized code, without any additional explanation.
"""
````

(2) agent Encapsulation and Achievement

Now, we're going to have this verb logic and... `Memory` Module Integration to `ReflectionAgent` Category.

```python
# Assume llm_client.py and memory.py are defined
# from llm_client import HelloAgentsLLM
# from memory import Memory

class ReflectionAgent:
    def __init__(self, llm_client, max_iterations=3):
        self.llm_client = llm_client
        self.memory = Memory()
        self.max_iterations = max_iterations

    def run(self, task: str):
        print(f"\n- Start processing tasks - -\nMission: {task}")

        # - 1. Initial implementation -- -
        print("\n- Initial attempts are under way - -")
        initial_prompt = INITIAL_PROMPT_TEMPLATE.format(task=task)
        initial_code = self._get_llm_response(initial_prompt)
        self.memory.add_record("execution", initial_code)

        # -- 2. The iterative cycle: reflection and optimization ---
        for i in range(self.max_iterations):
            print(f"\n-- — paragraph {i+1}/{self.max_iterations} Rotation--")

            # Reflections
            print("\n- ♪ Rethinking... ♪")
            last_code = self.memory.get_last_execution()
            reflect_prompt = REFLECT_PROMPT_TEMPLATE.format(task=task, code=last_code)
            feedback = self._get_llm_response(reflect_prompt)
            self.memory.add_record("reflection", feedback)

            # b. Checking for cessation
            if "No improvement required." in feedback:
                print("\nRethinking that the code is no longer in need of improvement, the task is accomplished.")
                break

            # c. Optimization
            print("\n- ♪ It's perfecting... ♪")
            refine_prompt = REFINE_PROMPT_TEMPLATE.format(
                task=task,
                last_code_attempt=last_code,
                feedback=feedback
            )
            refined_code = self._get_llm_response(refine_prompt)
            self.memory.add_record("execution", refined_code)

        final_code = self.memory.get_last_execution()
        print(f"\n- Mission accomplished - -\nFinally generated code:\n```python\n{final_code}\n```")
        return final_code

    def _get_llm_response(self, prompt: str) -> str:
        """A support method to call LLM and get a full flow response."""
        messages = [{"role": "user", "content": prompt}]
        response_text = self.llm_client.think(messages=messages) or ""
        return response_text

```

### Run instance and analysis

Here is an example of an output.

````python
--- Start the task. ---
Mission: Preparation of onePythonfunction, find1Present.nAll the prime numbers between (prime numbers).

--- Initial attempt under way ---
🧠 Calling xxxxxx Model...
✅ Large language model response success:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'execution' Records.

--- I don't think so. 1/2 Rotation ---

-> Rethinking ongoing...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
Current code time complexity isO(n * sqrt(n)).Though for smaller ones,nValue, this realization is acceptable, but whennAt very large times, performance decreases significantly. The main bottleneck is that each number needs to be tested for decomposition, which leads to higher time costs.

It is recommended that Elatostani screening be used.Sieve of Eratosthenes),The time complexity of the algorithm isO(n log(log n)),The efficiency of the search for prime numbers can be significantly improved.

The improved code is as follows:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'reflection' Records.

-> Optimization under way...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
```python
def find_primes(n):
    ...
    return primes
```
📝 Memory updated. Add a new one 'execution' Records.

--- I don't think so. 2/2 Rotation ---

-> Rethinking ongoing...
🧠 Calling xxxxxx Model...
✅ Large language model response success:
Current code is used.EratosthenesSieve, time complex.O(n log log n),Space complexity isO(n).This algorithm is searching for1Present.nAll the prime numbers between them are already very efficient and normally do not need further optimization. However, in certain specific scenarios, the following improvements may be considered:

1. <strong>Sub-screeningSegmented Sieve)</strong>:Applicable tonVery large but limited memory.
2. <strong>Odd-number screening (in thousands of US dollars)Odd Number Sieve)</strong>:Except...2All prime numbers are odd. They can be initialized.`is_prime`The arrays are marked only with odd numbers, which can reduce space complexity by half, while reducing some unnecessary calculations.

However, these improvements are not necessary for most applications, as standardEratosthenesThe sifting is efficient enough. So, in general,<strong>No improvement required.</strong>.
📝 Memory updated. Add a new one 'reflection' Records.

✅ Rethinking that the code was no longer in need of improvement, the task was accomplished.

--- Mission accomplished. ---
Finally generated code:
```python
def find_primes(n):
    """
    Finds all prime numbers between 1 and n using the Sieve of Eratosthenes algorithm.

    :param n: The upper limit of the range to find prime numbers.
    :return: A list of all prime numbers between 1 and n.
    """
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1

    primes = [num for num in range(2, n + 1) if is_prime[num]]
    return primes
```
````

This is an example of how the Reflection mechanism drives agents to optimise depth:

1. <strong>Effective "critical" is a prerequisite for optimization.</strong>: In the first round of reflection, because of the use of the phrase "extremely strict" and "focusing on algorithm efficiency", the agents did not satisfy the functionally correct first-end code, but rather pointed out it precisely. `O(n * sqrt(n))` The time-complicated bottlenecks and recommendations for improvement at the algorithm level — the Elatostani sift — were presented.
2. <strong>Imbracing improvements</strong>: Intelligences successfully achieve more efficient screening at the optimization stage after receiving clear feedback to reduce the complexity of algorithms `O(n log log n)`The first meaningful self-oversight was completed.
3. <strong>Detachment and termination</strong>In the second round of reflection, intellectual decency has shown a deeper understanding of the efficient screening. It not only confirms the efficiency of current algorithms, but even refers to higher-level optimizations, such as sub-screening, but it has led to the correct judgement that "no improvement is required in general." This judgment triggers the conditions for termination, which reduces the process of optimization.

This case is a good example of a well-designed Reflection mechanism whose value lies not only in repairing errors, but also in making mistakes.<strong>Driver solution to upgrade the ladder in quality and efficiency</strong>This makes it one of the key technologies for building complex, high-quality intelligence.

### Cost-benefit analysis of the Reflection Mechanism

While the Reflection mechanism has done well in enhancing the quality of mission resolution, the acquisition of this capacity is not without cost. In practical application, we need to weigh the benefits and the corresponding costs.

(1) Main costs

1. <strong>Increased costs of modeling</strong>This is the most direct cost. For each round of iterative, at least two additional large-language models (one for reflection and one for optimization) are required. If there are multiple rounds of iterative, API calls costs and calculates resource consumption will multiply.

2. <strong>Significant increase in delays in mandate</strong>Reflecting is a serial process, and each round of optimization has to wait for the last round of reflection to be completed. This makes the total time-consuming task significantly longer and inappropriate for a scenario that demands a high degree of real time.

3. <strong>Intense project complexity to increase</strong>As our case shows, the success of Reflection depends to a large extent on high-quality, targeted hints. Designing and debugging effective hints at different stages, such as "implementation", "reflection", and "optimization", requires more development.

(2) Core proceeds

1. <strong>The leap in the quality of the solution</strong>The greatest gain is that it optimizes an initial "eligible" approach into a "excellent" final one. This is crucial in many key tasks, from functional correctness to performance efficiency, and from logic to logic.

2. <strong>Goodness and reliability.</strong>: Through internal self-correcting loops, intelligence can identify and repair possible logical loopholes, factual errors or inadequate handling of border situations in the initial programme, thus greatly improving the reliability of the final outcome.

In conclusion, the Reflection mechanism is a typical "cost for quality" strategy. It fits perfectly with those.<strong>The quality, accuracy and reliability of the end result are extremely high and the real-time performance of the mission is relatively relaxed</strong>The scene. For example:

- Generate key business codes or technical reports.
- Complex logic in scientific research.
- Decision support systems that require in-depth analysis and planning are needed.

Conversely, if the application scenario requires a quick response, or if a "generally correct" answer is sufficient, the use of a lighter react or Plan-and-Solve paradigm may be a more cost-effective option.

## Selective Guide

<strong>Review of the core knowledge points:</strong>

1. REACT: We have built a react intelligence that interacts with the outside world. Through the dynamic cycle of "thinking-action-observation," it successfully answers real-time questions that its own knowledge base cannot cover.<strong>Environmental adaptation</strong>and<strong>Dynamic error correction capability</strong>, making it the first option to handle exploratory tasks that require input from external tools.
2. Plan-and-Solve: We have achieved a Plan-and-Solve agent that is planned and implemented, and uses it to solve mathematical applications that require multi-step reasoning. It breaks complex tasks into clear steps and then executes them one by one.<strong>Structure</strong>and<strong>Stability</strong>, is particularly appropriate for dealing with the tasks of establishing logical paths and intensive internal reasoning.
3. Reflection (self-reflection and integrator): We have built a Reflection agent that is capable of self-optimizing. By introducing an iterative cycle of implementation-reflect-optimization, it has succeeded in optimizing a less efficient initial code solution to a higher-performance version of algorithms. Its core value is its ability to perform.<strong>Significant improvement in the quality of solutions</strong>, applicable to situations where the accuracy and reliability of the results are very high.

The three paradigms explored in this chapter represent three different strategies for intelligent solutions, as shown in table 4.1. In practical application, the choice of one depends on the core needs of the mission:

<div align="center">
<p>Table 4.1 Different policy for Agent Loop</p>
<img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/4-4.png" alt="" width="70%"/>
</div>

So we have the core technology to build a single intelligence. To transition knowledge and apply it more deeply, the next section will explore how different low-code platforms are used and how light-codes are built.







## References

[1] Yao S, Zhao J, Yu D, et al. React: Synergizing reasoning and acting in language models[C]//International Conference on Learning Representations (ICLR). 2023.

[2] Wang L, Xu W, Lan Y, et al. Plan-and-solve prompting: Improving zero-shot chain-of-thought reasoning by large language models[J]. arXiv preprint arXiv:2305.04091, 2023.

[3] Shinn N, Cassano F, Gopinath A, et al. Reflexion: Language agents with verbal reinforcement learning[J]. Advances in Neural Information Processing Systems, 2023, 36: 8634-8652.
