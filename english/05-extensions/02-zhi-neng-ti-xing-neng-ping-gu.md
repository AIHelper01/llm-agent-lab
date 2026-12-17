<!-- derived-from: 05_%E6%8B%93%E5%B1%95%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md -->

# Evaluate an agent

[English course](../README.md) · [Chinese lesson](../../05_%E6%8B%93%E5%B1%95%E7%AF%87/02_%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md)

Write down the expected outcome before a run. Check task success, the tools used, time and cost. Repeat the task with a different input.

**Discuss**  Can the final answer be correct even if the agent used the wrong tool?

---

In the previous section, we have built the core functions of the HelloAgents framework, and have achieved a variety of agent models, tool systems, memory mechanisms, and intensive learning training. In building the agent system, we also need to address one of the core issues:<strong>How can intelligence performance be objectively assessed?</strong> Specifically, we need to answer the following questions:

1. Is the intelligence capable?
2. How's it going on the different missions?
3. What is the level of intelligence compared to other bodies?

This chapter will add HelloAgents<strong>Evaluation System</strong>We will understand the theoretical basis of the agent assessment and realize the tools of the assessment.

## 12.1 How to evaluate an agent

### 12.1.1 Why agent assessment is needed

Now, SimpleAgent, it's already got a strong reasoning and tools to mobilize. Let's see a typical use scenario:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import SearchTool

# Create LLM and agent
llm = HelloAgentsLLM()

# Create a system hint that emphasizes the tool
system_prompt = """You're the one.AIAssistant, can use a search tool to get up-to-date information.

When searching for information is required, use the following format:
[TOOL_CALL:search:Search keywords]

For example:
- [TOOL_CALL:search:LatestAIPublic information]
- [TOOL_CALL:search:PythonProgramming tutorials]

Please use the search tool to obtain up-to-date information before answering questions."""

agent = SimpleAgent(name="AI Assistant.", llm=llm, system_prompt=system_prompt)

# Add Search Tool
agent.add_tool(SearchTool())

# Example: Answer the question using a search tool
response = agent.run("What are the latest trends in AI technology development?")
print(f"\nAnswer:{response}")
```

This agent works properly, but we have a central question: how to objectively assess its performance? How to know if there is any real improvement when we optimize the hint or replace the LLM model? How to ensure the reliability of the intelligent before it is deployed to the production environment? These issues need to be addressed through systematic assessment.

The core value of smart assessment lies in providing standardized methods to measure the capabilities of agents. By assessing, we can quantify the performance of agents with specific numerical indicators, objectively compare the strengths and weaknesses of different design options, detect the weaknesses of agents in a given context in a timely manner and prove their reliability to users.

Unlike traditional software tests, agent assessments face unique challenges. First, the uncertainty of output, the same question may have multiple correct answers, and it is difficult to judge with simple wrongs. Second, the diversity of assessment criteria, different tasks require different assessment methods, tools need to be checked for functional signatures, and question and answer missions need to assess synonym similarities. Finally, the cost of assessment is high, each assessment requires a large number of API calls, and the cost may be hundreds of dollars or even more.

To address these challenges, academia and industry have proposed several standardized approaches<strong>Assessment baseline (Benchmark)</strong>These benchmarks provide harmonized data sets, assessment indicators and scoring methods that enable us to assess and compare different intelligent systems under the same criteria.

### 12.1.2 Overview of benchmarks for mainstream assessment

Several influential benchmarking tests have emerged in the area of smart assessment.

<strong>(1) Tool call capacity assessment</strong>

Tool calls are one of the core competencies of an agent. agents need to understand the user's intentions, choose the appropriate tool and correctly construct a function to call. The relevant assessment benchmarks include:

- <strong>BFCL (Berkeley Function Calling Leaderboard)</strong><sup>[1]</sup>: UC Berkeley, which contains 1120+ test samples, covers four categories: simple, multiple, parallel, irrelevance, assessed using AST matching algorithms, medium-sized data sets, and active communities.
- <strong>ToolBench</strong><sup>[2]</sup>: Qinghua University has launched a 16000+real API callable scene, using complex tools that cover the real world.
- <strong>API-Bank</strong><sup>[3]</sup>Microsoft Research, which contains 53 commonly used API tools, focuses on assessing the understanding and callability of API documents by intelligent persons.

<strong>(2) Generic capacity assessment</strong>

Assessing the combined performance of agents in real-world missions, including multi-step reasoning, use of knowledge, multi-modular understanding, etc.:

- <strong>GAIA (General AI Assistants)</strong><sup>[4]</sup>: Meta AI and Hugging Face, which contains 466 real-world issues, are divided into three levels of difficulty: Level 1/2/3, assessing multistep reasoning, tool use, document processing, web browsing, using a quasi-accuracy matching (Quasi Exact Match) algorithm, and the task is real and comprehensive.
- <strong>AgentBench</strong><sup>[5]</sup>• Launched by the University of Tsinghua, with eight different areas of assignment, to comprehensively assess the universal capability of agents.
- <strong>WebArena</strong><sup>[6]</sup>: CMU roll-out to assess the ability of intelligent people to accomplish their tasks in a real web environment and to interact with the web.

<strong>(3) Multi-Intelligence Collaborative Assessment</strong>

Assessing the ability of multiple intelligent people to work together:

- <strong>ChatEval</strong><sup>[7]</sup>• Assessing the quality of multi-intellectual dialogue systems.
- <strong>SOTOPIA</strong><sup>[8]</sup>• Assessing the ability of intelligent people to interact in social settings.
- <strong>Customised collaboration scenario</strong>: Assessment missions based on specific application scenarios.

<strong>(4) Common assessment indicators</strong>

Different assessment indicators are used for different benchmarks, which often include:

- <strong>Accuracy indicators</strong>: Accuracy (accuracy rate), Exact Match (accurate match), F1 Score (F1 score), to measure the correctness of the answer.
- <strong>Efficiency indicators</strong>: Response Time (response time), Token Usage (Token usage) to measure implementation efficiency.
- <strong>Good Luo indicator.</strong>Error Rate (in error rate), Failure Recovery (in failure recovery), for measuring error tolerance.
- <strong>Indicators of collaboration</strong>: Communication Efficacy (Communication Efficiency), Task Complementation (Delivery of Tasks) to measure collaboration.

### 12.1.3 HelloAgents Assessment System Design

Taking into account the learning curve and practicality, this chapter will highlight the following assessment scenarios:

1. <strong>BFCL</strong>: Assessment tool call capacity
   - Reason for selection: Medium size of data set, clear assessment indicators, active community
   - Application scenario: assess the accuracy of the agent 's caller function

2. <strong>GAIA</strong>: Assessment of generic AI assistant capacity
   - Reason for selection: The task is real, difficult to rank, comprehensive
   - Application scenario: assessment of the ability of agents to solve complex problems

3. <strong>Quality assessment of data generation</strong>: assess LLM generated data quality
   - Reason for selection: This case gives a full experience of how to use Agent to create data and evaluate the full demonstration of data.
   - Application of scenes: assessment of training data generated, quality of test data
   - Assessment method: LLM Judge, Win Rate, manual validation

Through these three assessment scenarios, we will build a complete assessment system, as illustrated in figure 12.1, which shows how our assessment system is constructed.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-1.png" alt="" width="85%"/>
  <p>Figure 12.1 HelloAgents Assessment System Structure</p>
</div>



### 12.1.4 Learning Objectives and Rapid Experiences in this Chapter

Let's start with chapter XII:

```
hello_agents/
├── evaluation/                         # Evaluation module
│   └── benchmarks/                     # Assessing baseline achievement
│       ├── bfcl/                       # BFCL assessment achieved
│       │   ├── dataset.py              # BFCL data set loader
│       │   ├── evaluator.py            # BFCL Evaluator (AST Match)
│       │   ├── metrics.py              # BFCL-specific indicators
│       │   └── ast_matcher.py          # AST matching algorithm
│       ├── gaia/                       # GAIA assessment of achievement
│       │   ├── dataset.py              # GAIA data set loader
│       │   ├── evaluator.py            # GAIA Evaluator (Accurate Matching)
│       │   ├── metrics.py              # GAIA-specific indicators
│       │   └── quasi_exact_match.py    # Accurate matching algorithms
│       └── data_generation/            # Data generation assessment achieved
│           ├── dataset.py              # AIME dataset loader
│           ├── llm_judge.py            # LLM Judge Evaluator
│           └── win_rate.py             # Win Rate Evaluator
└── tools/builtin/                      # Internal Tool Module
    ├── bfcl_evaluation_tool.py         # BFCL assessment tool
    ├── gaia_evaluation_tool.py         # GAIA assessment tool
    ├── llm_judge_tool.py               # LLM Judge Tool
    └── win_rate_tool.py                # Win Rate Tool
```

For the content of this chapter, the learning goal is to develop the capacity to apply assessment tools. Let's be prepared to develop the environment:

```bash
# Installation of the HelloAgents Framework (Chapter 12 version)
pip install "hello-agents[evaluation]==0.2.7"

# Set Environmental Variables
export HF_TOKEN="your_huggingface_token"     # For GAIA datasets (follow-up with steps)

# Because... `bfcl-eval` The official package is mandatory for nonmpy< = 2.0, and there is a conflict with HalloAgents' main relying version, which therefore needs to be installed separately
pip install "numpy==1.26.4" bfcl-eval
```

In the next section, we will study in depth the detailed use and presentation of each assessment methodology.

## 12.2 BFCL: Tool call capacity assessment

### 12.2.1 Introduction to the BFCL baseline

BFCL (Berkeley Function Calling Leaderboard) is a functional call to the competency assessment benchmark launched by the University of California at Berkeley.<sup>[1]</sup>. In the smart system, Tool Calling is one of the core competencies. agents need to perform the following tasks:

1. <strong>Understanding mission requirements</strong>: extract key information from the user's natural language description
2. <strong>Select the right tool</strong>: Select the most appropriate tool from the available tools
3. <strong>Construct function to call</strong>: Fill in the function name and parameters correctly
4. <strong>Handle complex scenes</strong>Advanced scenes supporting multifunctional calls, parallel calls, etc.

The BFCL baseline consists of four assessment categories, which are increasing in difficulty. Starting with the most basic single function call (Simple), it gradually increases to the complex scene (Paralel) requiring multiple functions to be called in parallel, and finally to the scene (Irelevance) where the function is to be called in parallel. These four categories cover the various tools that the intelligent may encounter in their practical application, as shown in table 121:

<div align="center">
  <p>Table 12.1 Four assessment categories in the BFCL baseline</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-table-1.png" alt="" width="85%"/>
</div>
The BFCL assessment process follows a standard baseline test process: first loads the data set and selects the assessment category, then runs the agent to obtain the prediction, then interprets the projection into an abstract syntax tree (AST), and finally judges whether the projection is correct through the AST matching algorithm. The entire process runs through all the test samples, ultimately calculates the assessment indicators, such as the accuracy rate, and produces an assessment report. The complete assessment process is shown in figure 12.2:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-2.png" alt="" width="85%"/>
  <p>Figure 12.2 BFCL Assessment Flow Chart</p>
</div>
<strong>(1) BFCL data set structure</strong>

The BFCL data set is in JSON format and each test sample contains the following fields:

```json
{
  "id": "simple_001",
  "question": "What's the weather like in Beijing today?",
  "function": [
    {
      "name": "get_weather",
      "description": "Get the current weather for a location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name"
          }
        },
        "required": ["location"]
      }
    }
  ],
  "ground_truth": [
    {
      "name": "get_weather",
      "arguments": {
        "location": "Beijing"
      }
    }
  ]
}
```

<strong>Key fields state:</strong>

- `question`: Natural language request of the user
- `function`: List of available functions (including function signatures and descriptions)
- `ground_truth`: Standard answer (expected function calls)

<strong>(2) AST Matching Description</strong>

BFCL Usage<strong>AST Matching (Abstract Syntax Tree Matching)</strong>As a core assessment algorithm, the strategy of the assessment is described below.

BFCL uses the abstract syntax tree (AST) for intelligent matching, not simple string matching. The core idea for AST matching is:<strong>Parsing function to a syntax tree, then comparing the structure and node values of the tree</strong>.

The given predictive function calls $P$ and standard answers $G, AST matching functions are defined as:

$$
\text{AST\_Match}(P, G) = \begin{cases}
1 & \text{if } \text{AST}(P) \equiv \text{AST}(G) \\
0 & \text{otherwise}
\end{cases}
$$

Of which $\text{AST}(x) $ is for the function to be parsed as an abstract syntax tree and $\equiv is for the syntax tree equivalent.

Three core conditions are required for the equivalent of the two syntax trees: the function name must be fully consistent (precision matching), the parameter key is equal to the pool (neglect order) and the value of each parameter is semanticly equivalent (e.g. `2+3` Equivalent `5`. During a specific matching process, a function matching requires a precise matching string, for example `get_weather` and `get_temperature` is considered to be a different function. The AST is used to make smart comparisons, allowing different parameters in different order (see A/C.1/L.4).`f(a=1, b=2)` Equivalent `f(b=2, a=1)`) allows an equivalent expression (`f(x=2+3)` Equivalent `f(x=5)`) allows different strings to be expressed (`f(s="hello")` Equivalent `f(s='hello')`. For multi-function call scenarios, matching algorithms require equal number of functions, each call must match, but the order of call can be different (using a pool match).

<strong>AST Match Example:</strong>

```python
# Example 1: Different order of parameters (matching success)
Projections: get_weather(city="Beijing", unit="celsius")
Standard: get_weather(unit="celsius", city="Beijing")
Result: ✅ Match Success

# Example 2: Equivalent expression (matching successful)
Projections: calculate(x=2+3)
Standard: calculate(x=5)
Result: ✅ Match Success

# Example 3: Function name error (failure to match)
Projections: get_temperature(city="Beijing")
Standard: get_weather(city="Beijing")
Result: ❌ Match Failed

# Example 4: Argument value error (failure to match)
Projections: get_weather(city="Shanghai")
Standard: get_weather(city="Beijing")
Result: ❌ Match Failed
```

<strong>(3) BFCL assessment indicators</strong>

BFCL uses the following indicators to assess agent performance:

<strong>1. Accuracy</strong>

Accuracy is the most central indicator, defined as the proportion of AST matching successful samples:

$$
\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \text{AST\_Match}(P_i, G_i)
$$

Of which:
- $N is the total number of samples
- $P_i$ is the projection for the first $i
- $G_i$ is the standard answer for the first $i
- $\text{AST\_Match}(P_i, G_i) \in \{0, 1\}$ is an AST matching function

<strong>2. AST Match Rate</strong>

Same as the accuracy rate, emphasises the use of AST matching algorithms:

$$
\text{AST Match Rate} = \text{Accuracy}
$$

<strong>3. Classification accuracy rate (Category-wise ACCUSIC)</strong>

For each category $c\in ⁇\text{simple}, \text{multiple}, \text{parallel}, \ldots ⁇ , calculates the accuracy of this category:

$$
\text{Accuracy}_c = \frac{1}{|D_c|} \sum_{i \in D_c} \text{AST\_Match}(P_i, G_i)
$$

Of which $D_c$ is the sample collection for class $c$, $D_c|D_c|is the number of samples in this category.

<strong>4. Weighted Accuracy</strong>

Considering the different types of difficulty weights:

$$
\text{Weighted Accuracy} = \sum_{c} w_c \cdot \text{Accuracy}_c
$$

Of which $w_c$ is the weight of the class $c$, meeting $\sum_cw_c = $1.

<strong>Error rate (Error Rate)</strong>

The sample ratio for which the function was not correctly called:

$$
\text{Error Rate} = 1 - \text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} (1 - \text{AST\_Match}(P_i, G_i))
$$

<strong>The indicator explains:</strong>

- <strong>Accuracy = 1.0</strong>: All samples are perfectly correct
- <strong>Accuracy = 0.8</strong>: 80% of samples are correct, 20% of samples are wrong
- <strong>Accuracy = 0.0</strong>: All samples were wrong

<strong>Example of classification accuracy rate:</strong>

```python
# Scenario assessment
simple_accuracy = 0.95      # Simple category: 95 per cent correct
multiple_accuracy = 0.82    # Multiple category: 82% correct
parallel_accuracy = 0.68    # Parallel category: 68 per cent correct

# Weighted accuracy rate (assuming equal weight)
weighted_accuracy = (0.95 + 0.82 + 0.68) / 3 = 0.817
```

<strong>(4) BFCL Official Assessment Tool</strong>

BFCL provides official CLI tools to evaluate:

```bash
# Installation of the BFCL assessment tool
pip install bfcl

# Operation of official assessments
bfcl evaluate \
    --model-result-path ./results.json \
    --test-category simple_python
```

The advantage of using the official assessment tool is that it uses the official AST matching algorithm, that the results are fully consistent with the ranking, that it supports all categories of BFCL v4 and that it automatically generates detailed assessment reports.


### 12.2.2 Access to BFCL data sets

The BFCL data set is available by:

<strong>Method 1: Cloning from the official GitHub warehouse (recommended)</strong>

This is the surest way to get a complete data set and ground truth:

```bash
# Cloning BFCL warehouse
git clone https://github.com/ShishirPatil/gorilla.git temp_gorilla
cd temp_gorilla/berkeley-function-call-leaderboard

# View BFCL v4 data sets
ls bfcl_eval/data/
# Output: BFCL_v4_simple_python.json BFCL_v4_multiple.json BFCL_v4_parallel.json...

# View ground truth
ls bfcl_eval/data/possible_answer/
# Output: BFCL_v4_simple_python.json BFCL_v4_multiple.json...
```

The reason for recommending this approach is that it contains a complete ground truth (standard answer), that the data format is fully consistent with the official assessment tool, that official assessment scripts can be used directly and that the latest version of the BFCL v4 is supported.

<strong>Method 2: Load official data using HelloAgents</strong>

After the cloned warehouse, the data was loaded using HelloAgents:

```python
from hello_agents.evaluation import BFCLDataset

# Load BFCL official data
dataset = BFCLDataset(
    bfcl_data_dir="./temp_gorilla/berkeley-function-call-leaderboard/bfcl_eval/data",
    category="simple_python"  # BFCL v4 Category
)

# Load data (including test data and ground truth)
data = dataset.load()

print(f"It's loaded. {len(data)} A test sample.")
print(f"It's loaded. {len(dataset.ground_truth)} A ground truth.")
# Output:
# 400 test samples loaded.
# Zip, load, 400 ground truths.
```

The principle of this loader is to start with`bfcl_eval/data/`Load test data, then from`bfcl_eval/data/possible_answer/`Loads the ground truth, then automatically consolidates the test data and ground truth, and lasts to keep the original BFCL data format. Where the BFCL v4 dataset category is available in Table 12.2.

<div align="center">
  <p>Table 12.2 Four assessment categories in the BFCL baseline</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-table-2.png" alt="" width="85%"/>
</div>

It is also possible to view available categories by code:

```python
# Category of access to all support
categories = dataset.get_available_categories()
print(f"Category of support: {categories}")
# Output: ['simple_python', 'simple_java', 'simple_javascript', 'multiple', ...]
```

### 12.2.3 BFCL assessment achieved in HelloAgents

Now let's see how the BFCL assessment can be done in the framework of HelloAgents. We offer three ways of using it:

<strong>Method 1: Use BFCLEvaluationTool (recommended)</strong>

This is the simplest way to complete the assessment, report generation and official assessment of a line:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import BFCLEvaluationTool

# 1. Create an agent to assess
llm = HelloAgentsLLM()
agent = SimpleAgent(name="TestAgent", llm=llm)

# 2. Creation of the BFCL assessment tool
bfcl_tool = BFCLEvaluationTool()

# 3. Operational evaluation (automatic completion of all steps)
results = bfcl_tool.run(
    agent=agent,
    category="simple_python",  # Category of assessment
    max_samples=5              # Number of samples assessed (0 indicates all)
)

# 4. View results
print(f"Accuracy rate: {results['overall_accuracy']:.2%}")
print(f"Correct: {results['correct_samples']}/{results['total_samples']}")
```

<strong>Run output:</strong>

```
============================================================
BFCLFirst-key assessment
============================================================

Configure:
   Category of assessment: simple_python
   Number of samples: 5
   Smart: TestAgent

============================================================
Steps1: RunHelloAgentsEvaluation
============================================================
✅ BFCLLoading data set complete
   Data Directory: ./temp_gorilla/berkeley-function-call-leaderboard/bfcl_eval/data
   Category: simple_python
   Number of samples: 400
   Ground truthNumber: 400

🔧 Action! BFCL Evaluation...
   Progress: 1/5
   Progress: 5/5

✅ BFCL Evaluation completed
   Overall accuracy rate: 100.00%
   simple_python: 100.00% (5/5)

📊 Findings:
   Accuracy Rate: 100.00%
   Correct number: 5/5

============================================================
Steps2: ExportBFCLFormat Results
============================================================
✅ BFCLFormat Results Exported
   Output File: ./evaluation_results/bfcl_official/BFCL_v4_simple_python_result.json

============================================================
Steps3: RunBFCLOfficial assessment
============================================================
✅ The outcome document has been copied to: ./result/Qwen_Qwen3-8B/BFCL_v4_simple_python_result.json

🔄 Run Command: bfcl evaluate --model Qwen/Qwen3-8B --test-category simple_python --partial-eval

============================================================
BFCLOfficial findings
============================================================
📊 Summary of findings:
Model,Overall Acc,simple_python
Qwen/Qwen3-8B,100.00,100.00

🎯 Final result:
   Accuracy Rate: 100.00%
   Correct number: 5/5

============================================================
Steps4: Generating assessment reports
============================================================
📄 Report generated: ./evaluation_reports/bfcl_report_20251011_005938.md

Accuracy Rate: 100.00%
Correct number: 5/5
```

<strong>Automatically generated Markdown report:</strong>

Once the evaluation is completed, a detailed Markdown report will be automatically generated, containing:

```markdown
# BFCL Assessment Report
**Generate Time**: 2025-10-11 00:59:38

## Assessment overview

- **Smart**: TestAgent
- **Category of assessment**: simple_python
- **Overall accuracy rate**: 100.00%
- **Number of correct samples**: 5/5

## Detail indicators

## The exact rate of classification

- **simple_python**: 100.00% (5/5)

## Specimen details

| SampleID | Problem | Projected results | Correct answer. | Is it true or not? |
|--------|------|----------|----------|----------|
| simple_python_0 | Find the area of a triangle... | [{'name': 'calculate_triangle_area'...}] | [{'function_name': {'base': [10]...}}] | ✅ |
| simple_python_1 | Calculate the factorial of 5... | [{'name': 'calculate_factorial'...}] | [{'function_name': {'number': [5]}}] | ✅ |
...

## Zipper, the accuracy rate is visualized
Accuracy Rate: ██████████████████████████████████████████████████ 100.00%

## Recommendations
- ✅ Excellent performance! agents are good at using tools.
```

<strong>Mode 2: Assessment of scripts using one key</strong>

For command line rapid assessment, in the code case accompanying this chapter, we've provided`04_run_bfcl_evaluation.py`, supports direct command line calls for assessment:

```bash
# Run Assessment Script
python chapter12/04_run_bfcl_evaluation.py --category simple_python --samples 10

# Specify model name (for official assessment of BFCL)
python examples/04_run_bfcl_evaluation.py \
    --category simple_python \
    --samples 10 \
    --model-name "Qwen/Qwen3-8B"
```

Script supports three parameters:`--category`Specify the assessment category (default simple_python),`--samples`Specifies the number of samples to be evaluated (default 5, 0 for all),`--model-name`Specifies the model name for the BFCL official assessment (default Qwen/Qwen3-8B).

<strong>Mode 3: Direct use of Dataset and Evaluator</strong>

Suitable scenarios for the need for a custom assessment process:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.evaluation import BFCLDataset, BFCLEvaluator

# 1. Creating agents
llm = HelloAgentsLLM()
agent = SimpleAgent(name="TestAgent", llm=llm)

# Loading data sets
dataset = BFCLDataset(
    bfcl_data_dir="./temp_gorilla/berkeley-function-call-leaderboard/bfcl_eval/data",
    category="simple_python"
)
data = dataset.load()

# 3. Creation of an evaluator
evaluator = BFCLEvaluator(
    dataset=dataset,
    category="simple_python",
    evaluation_mode="ast"  # Use AST Matching Mode
)

# 4. Operational evaluation
results = evaluator.evaluate(agent, max_samples=10)

# 5. View results
print(f"Accuracy rate: {results['overall_accuracy']:.2%}")
print(f"Correct: {results['correct_samples']}/{results['total_samples']}")

# Export BFCL format results (optional)
evaluator.export_to_bfcl_format(
    results,
    output_path="./evaluation_results/my_results.json"
)
```

In three ways, we can choose the appropriate assessment method according to different needs. If you simply want to quickly understand the performance of the agent, it is easier to use the BFCLEvaluationTool first-key assessment; if you need a mass assessment or integration to the CI/CD process, use command-line scripts are more appropriate; if you need to customize the assessment process or integrate into your own system, direct use of Dataset and Evaluator provide maximum flexibility.




### 12.2.4 BFCL Integration of official assessment tools

We learned how to use the evaluation function built into HelloAgents. In fact, we're not going to be able to use it.`BFCLEvaluationTool`Already.<strong>Auto-assessed BFCL official assessment tool</strong>It allows you to obtain authoritative, comparable assessments.

The entire assessment process consists of four steps: first, loading test data from the BFCL v4 data set, then using the HelloAgents operation to obtain the results of the intelligent's projections, then exporting the results to the BFCL official format (JSONL), and finally using the official assessment script to calculate the final score. The process ensures that the results are fully consistent with the BFCL ranking, as shown in figure 12.3:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-3.png" alt="" width="85%"/>
  <p>Figure 12.3 Helpagents is included in the BFCL assessment process</p>
</div>
Use`BFCLEvaluationTool`The official evaluation meeting.<strong>Autorun</strong>(Default enabled):

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import BFCLEvaluationTool

# Create agent
llm = HelloAgentsLLM()
agent = SimpleAgent(name="TestAgent", llm=llm)

# Create Assessment Tool
bfcl_tool = BFCLEvaluationTool()

# Operational evaluation (auto-run official assessment)
results = bfcl_tool.run(
    agent=agent,
    category="simple_python",
    max_samples=5,
    # Run_offcial_eval=True # Default is True, which can be omitted
    model_name="Qwen/Qwen3-8B"  # Optional, specify model name
)
```

The tool automatically executes the full assessment process: first run the HelloAgents assessment to get the predictions, then export the results to the BFCL format and save them to`evaluation_results/bfcl_official/`Contents, followed by the reproduction of the outcome document to`result/{model_name}/`The catalogue meets the requirements of the official assessment tool and then runs the BFCL official assessment order to calculate scores, and finally shows the results of the official assessment and produces the evaluation report in the Markdown format.

<strong>Example of official assessment output:</strong>

```
============================================================
Steps3: RunBFCLOfficial assessment
============================================================

✅ The outcome document has been copied to:
   ./result/Qwen_Qwen3-8B/BFCL_v4_simple_python_result.json

🔄 Run Command: bfcl evaluate --model Qwen/Qwen3-8B --test-category simple_python --partial-eval

============================================================
BFCLOfficial findings
============================================================

📊 Summary of findings:
Model,Overall Acc,simple_python
Qwen/Qwen3-8B,100.00,100.00

🎯 Final result:
   Accuracy Rate: 100.00%
   Correct number: 5/5
```

If you want to control the process manually, you can disable the automatic official assessment:

```python
# Disable official evaluation
results = bfcl_tool.run(
    agent=agent,
    category="simple_python",
    max_samples=5,
    run_official_eval=False  # Disable official evaluation
)

# Then run the official evaluation manually.
import subprocess
subprocess.run([
    "bfcl", "evaluate",
    "--model", "Qwen/Qwen3-8B",
    "--test-category", "simple_python",
    "--partial-eval"
])
```

You can also generate reports manually:

```python
# Operational evaluation
results = bfcl_tool.run(agent, category="simple_python", max_samples=5)

# Manually Generate Report
report = bfcl_tool.generate_report(
    results,
    output_file="./my_reports/custom_report.md"
)

# Print the contents of the report
print(report)
```



### 12.2.5 Details of core components achieved

In the preceding subsections, we learned how to use the BFCL assessment tool. Now let's learn more about how the core components of the HelloAgents assessment system are achieved. Understanding the details of these realizations not only helps you to better use the assessment system, but also allows you to customize and expand it according to your needs.

<strong>(1) BFCLDataset: data set loader</strong>

BFCLDataset loads and manages the BFCL data set:

````python
class BFCLDataset:
    """BFCL data set loader"""

    def __init__(self, category: str = "simple", local_data_path: Optional[str] = None):
        self.category = category
        self.local_data_path = local_data_path
        self.data = []

    def load(self) -> List[Dict[str, Any]]:
        """Loading data sets"""
        # Load Priority From Local
        if self.local_data_path:
            return self._load_from_local()
        # Otherwise load from Hugging Face
        return self._load_from_huggingface()
````
Because the BFCL data set is in an official warehouse, the method suggested here is to evaluate directly in one local file. When not found, it is loaded in the hugglingface.

<strong>(2) BFCLEvaluator: Evaluation Executor</strong>

The BFCLEvaluator is responsible for the implementation of the evaluation process.`evaluate()`Methodologies, which coordinate the entire assessment process:

````python
class BFCLEvaluator:
    """BFCL Evaluator"""

    def evaluate(self, agent: Any, max_samples: Optional[int] = None) -> Dict[str, Any]:
        """Implementation evaluation"""
        results = []

        for item in self.dataset[:max_samples]:
            # 1. Constructing the hint
            prompt = self._build_prompt(item)

            # 2. Call on agents
            response = agent.run(prompt)

            # 3. Extract function calls
            predicted_calls = self._extract_function_calls(response)

            # 4. Comparison with standard answers
            is_correct = self._compare_calls(predicted_calls, item["ground_truth"])

            results.append({
                "id": item["id"],
                "prediction": predicted_calls,
                "ground_truth": item["ground_truth"],
                "is_correct": is_correct
            })

        return {"results": results, "total_samples": len(results)}
````
This evaluator is designed to contain three core elements: first, a hint structure, which requires the conversion of data concentration questions and function definitions to intelligently understandable hints; second, a function call extraction, which requires the extraction of functions from intelligent responses and supports multiple formats (JSON, code blocks, etc.); and finally, an AST match, which uses abstract syntax trees to call functions more accurately than a simple string match.

Let's see what the function calls for.

```python
def _extract_function_calls(self, response: str) -> List[Dict[str, Any]]:
    """Extract function calls from response

    Support multiple formats:
    1. JSONFormat:{"name": "func", "arguments": {...}}
    2. Code block format:```python\nfunc(arg1=val1)\n```
    3. Plain text format:func(arg1=val1)
    """
    calls = []

    # Try JSON resolution
    try:
        json_match = re.search(r'\{.*\}', response, re.DOTALL)
        if json_match:
            data = json.loads(json_match.group())
            if isinstance(data, dict) and "name" in data:
                calls.append(data)
            elif isinstance(data, list):
                calls.extend(data)
    except json.JSONDecodeError:
        pass

    # Try the block extraction
    code_blocks = re.findall(r'```(?:python)?\n(.*?)\n```', response, re.DOTALL)
    for code in code_blocks:
        # Python Call
        parsed_calls = self._parse_python_calls(code)
        calls.extend(parsed_calls)

    return calls
```

<strong>(3) BFCLMetrics: Indicator Calculator</strong>

BFCLMetrics calculates the various assessment indicators:

````python
class BFCLMetrics:
    """BFCL Indicator Calculator"""

    def compute_metrics(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate all indicators"""
        return {
            "accuracy": self._compute_accuracy(results),
            "ast_match_rate": self._compute_ast_match_rate(results),
            "parameter_accuracy": self._compute_parameter_accuracy(results),
            "f1_score": self._compute_f1_score(results),
            "category_statistics": self._compute_category_stats(results)
        }
````
<strong>AST Match Achievement</strong>:

AST Matching is the core technology for BFCL assessment. It is smarter than a simple string matching to recognize a semantic equivalent function calling:

```python
def _ast_match(self, pred_call: Dict, true_call: Dict) -> bool:
    """UseASTMatch Function Call

    ASTMatching advantages:
    1. Ignore parameter order:func(a=1, b=2) Equivalent func(b=2, a=1)
    2. Recognized equivalent expression:2+3 Equivalent 5
    3. Ignore differences in spaces and formats
    """
    # 1. The function name shall be fully matched
    if pred_call.get("name") != true_call.get("name"):
        return False

    # 2. Convert parameters to AST nodes
    pred_args = self._args_to_ast(pred_call.get("arguments", {}))
    true_args = self._args_to_ast(true_call.get("arguments", {}))

    # 3. Comparison of AST nodes
    return ast.dump(pred_args) == ast.dump(true_args)

def _args_to_ast(self, args: Dict[str, Any]) -> ast.AST:
    """Convert numeric dictionaries to AST nodes"""
    # Construct a virtual function call
    code = f"func({', '.join(f'{k}={repr(v)}' for k, v in args.items())})"
    tree = ast.parse(code)
    return tree.body[0].value  # Return Call Node
```

<strong>(4) Tool-based sealing: BFCLEvaluationTool</strong>

Finally, we sealed these components into a Tool so that they could be called directly by agents:

````python
class BFCLEvaluationTool(Tool):
    """BFCL assessment tool"""

    def __init__(self, local_data_path: Optional[str] = None):
        super().__init__(
            name="bfcl_evaluation",
            description="Tool call capability to assess intelligence"
        )
        self.dataset = None
        self.evaluator = None
        self.metrics_calculator = BFCLMetrics()

    def run(self, parameters: Dict[str, Any]) -> str:
        """Implementation evaluation"""
        # 1. Loading data sets
        self.dataset = BFCLDataset(...)

        # 2. Creation of an assessor
        self.evaluator = BFCLEvaluator(...)

        # 3. Operational evaluation
        results = self.evaluator.evaluate(...)

        # 4. Calculation of indicators
        metrics = self.metrics_calculator.compute_metrics(...)

        # 5. Return to JSON results
        return json.dumps(results, ensure_ascii=False)
````
This tool is designed in accordance with three core principles: first, to inherit the Tool base category to follow the HelpAgents code of HelloAgents, ensuring seamless integration with the framework; second, to conduct rigorous parameter validation, to check the required parameters and provide friendly error tips, and to enhance user experience; and, finally, to format the results, to return to the JSON string to facilitate resolution and presentation. Through this modularization, we have achieved an assessment system that is both user-friendly and flexible and that allows users to quickly complete the assessment directly using the top-level Tool interface, or to go deep into the bottom component and customize it to meet special needs.

### 12.2.6 Recommendations for Extension and Optimization

We have learned how to use HelloAgents for the BFCL assessment. It needs to be noted that our current achievement is based on a simple re-emergence of SimpleAgent, which essentially completes the basic function of the BFCL assessment. In practical applications, the BFCL benchmark contains multiple levels of difficulty and scenes, and requires further optimization and expansion to achieve higher scores on the rankings.

<strong>(1) Limitations of current achievement</strong>

Our current SimpleAgent achieves a setup that focuses mainly on the assessment process, and has room to upgrade the utility call capability. SimpleAgent uses a custom tool to call format`[TOOL_CALL:tool_name:parameters]`This format requires LLM active learning and use, and may not perform as well as using the Function Calling agents in complex settings. Moreover, we have only tested basic categories such as simple_python, and more complex scenarios such as multipliple, parallel, irrelevance need to be optimized.

<strong>(2) Direction for raising the BFCL fraction</strong>

The first is to optimize the utility callability of agents by considering the use of LLMM to support original functions (e.g. GPT-4, Claude, etc.) or to improve the hint to make LLM better understand the tool call format. The second is to expand the repository, where the BFCL test involves various types of functions, which can pre-empt the type of tool used to test data sets and increase the tool coverage of agents. The third is to design different strategies for different levels of difficulty, such as the multi-step sequence of tools that agents need to be able to plan for, for example, multi-step, for example, in the multi-step scenario, for the Parallel scenario, for identifying tools that can be implemented in parallel, and for the irrevance scenario for determining whether the tool is really needed.

<strong>(3) Practical recommendations</strong>

For developers who want to achieve better results on the BFCL, the following practical strategies are recommended. First, starting with the simple category, it is necessary to ensure that the underlying single function calls for stable work, which is the basis for subsequent optimization. Then, gradually testing more complex categories, such as multipliple, parallel, analyzes failures and identifies weaknesses in intelligence. In the process of optimization, the high-scoring model on the BFCL list can be used to learn their design thinking and optimization skills.

Here are some recommendations that could be further addressed in the summary of the assessment:

<strong>Progressive assessment</strong>

Starting with small samples, the number of samples is gradually increased:

```python
# Step 1: Rapid testing (5 samples)
results_quick = bfcl_tool.run(agent, category="simple_python", max_samples=5)

# Step 2: Medium scale tests (50 samples)
if results_quick['overall_accuracy'] > 0.8:
    results_medium = bfcl_tool.run(agent, category="simple_python", max_samples=50)

# Step 3: Complete assessment (all samples)
if results_medium['overall_accuracy'] > 0.8:
    results_full = bfcl_tool.run(agent, category="simple_python", max_samples=0)
```

<strong>2. Multi-category assessment</strong>

Assessment of different challenges:

```python
categories = ["simple_python", "multiple", "parallel", "irrelevance"]

for category in categories:
    print(f"\nType of assessment: {category}")
    results = bfcl_tool.run(agent, category=category, max_samples=10)
    print(f"Accuracy rate: {results['overall_accuracy']:.2%}")
```

<strong>3. Comparative assessment</strong>

Compare different configurations of agents:

```python
# Configure 1: Default Hint
agent1 = SimpleAgent(name="Agent-Default", llm=llm)
results1 = bfcl_tool.run(agent1, category="simple_python", max_samples=10)

# Configure 2: Optimise the hint
agent2 = SimpleAgent(name="Agent-Optimized", llm=llm)
# ...set optimised system hints...
results2 = bfcl_tool.run(agent2, category="simple_python", max_samples=10)

# Comparison Results
print(f"Default configuration accuracy: {results1['overall_accuracy']:.2%}")
print(f"Optimizing configuration accuracy rate: {results2['overall_accuracy']:.2%}")
```

If your results are good, you can consider submitting the BFCL official list!

<strong>Step 1: Preparation of submissions</strong>

1. Model description document
2. Assessment results document (all categories)
3. Model access method (API or open-source link)

<strong>Step 2: Submitted to GitHub</strong>

Visit the BFCL official warehouse and submit it as a note to Pull Request:

- Warehouse address:https://github.com/ShishirPatil/gorilla
- Guidance for submission: reference`CONTRIBUTING.md`

<strong>Step 3: Pending review</strong>

The BFCL team will check your submission and verify the accuracy of the results. After the review, your model will appear on the official rankings!



## 12.3 GAIA: General AI Auxiliary Competency Assessment

### 12.3.1 GAIA baseline presentation

GAIA (General AI Assistants) is a joint evaluation benchmark by Meta AI and Hugging Face, which focuses on assessing AI assistants<strong>Universal capacity</strong><sup>[2]</sup>. Unlike BFCL, which focuses on the use of tools, GAIA assesses the combined performance of agents in real-world missions.

GAIA is designed with the following ideas:<strong>Problems in the real world often require a combination of capabilities.</strong>. A good AI assistant needs not only to call tools, but also:

- <strong>Multistep reasoning</strong>: decompose complex issues into sub-issues
- <strong>Knowledge application</strong>• Use of built-in knowledge and external knowledge base
- <strong>Multimodular Understanding</strong>: Processing multiple inputs such as text, pictures, files, etc.
- <strong>Web Browser</strong>: Get the latest information from the Internet
- <strong>File Operations</strong>: Read and process documents in various formats

<strong>(1) GAIA data set structure</strong>

The GAIA assessment concept gives us insight into the specific structure of GAIA data sets. GAIA contains 466 carefully designed real world problems, which are divided into three difficult levels, depending on the complexity and the reasoning steps required, ranging from a simple zero-step reasoning task to a difficult task requiring multiple steps of complex reasoning, covering in a comprehensive manner the various scenarios that agents may encounter in their practical application, as shown in table 12.3:

<div align="center">
  <p>Table 12.3 GAIA Data Set Difficulty Level Distribution</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-table-3.png" alt="" width="85%"/>
</div>
Sample examples of GAIA datasets can be found in the following code clips:

```json
{
  "task_id": "gaia_001",
  "Question": "What is the total population of the top 3 most populous cities in California?",
  "Level": 2,
  "Final answer": "12847521",
  "file_name": "",
  "file_path": "",
  "Annotator Metadata": {
    "Steps": [
      "Search for most populous cities in California",
      "Get population data for top 3 cities",
      "Sum the populations"
    ],
    "Number of steps": 3,
    "How long did this take?": "5 minutes",
    "Tools": ["web_search", "calculator"]
  }
}
```

<strong>Key fields state:</strong>
- `Question`: Problem description
- `Level`: Level of difficulty (1-3)
- `Final answer`: Standard answer (possibly a number, text or document)
- `file_name/file_path`: Attachment file (if any)
- `Annotator Metadata`: metadata supplied by the label (debate steps, tools needed, etc.)

<strong>(2) Accurate matching presentation</strong>

GAIA Usage<strong>Quasi Exact Match</strong>The assessment algorithm, which is the assessment criterion for GAIA's official definition. The core idea of the algorithm is:<strong>First, we'll sort the answers in one way or another, and then we'll match them precisely.</strong>.

A given predictive answer $A_ ⁇\text{pred}$ and standard answer $A_\text{true}}Accurate matching functions are defined as:

$$
\text{Quasi\_Exact\_Match}(A_{\text{pred}}, A_{\text{true}}) = \begin{cases}
1 & \text{if } \mathcal{N}(A_{\text{pred}}) = \mathcal{N}(A_{\text{true}}) \\
0 & \text{otherwise}
\end{cases}
$$

Of which \\mathcal{N}(\\cdot) $ is a unitary function, applying different rules according to the type of answer.

The sub-unit applies different rules according to the type of answer. For a number type, the comma separator needs to be removed (in the case of a number type)`1,000` → `1000`) and unit symbol ( )`$100` → `100`,`50%` → `50`) e.g.`"$1,234.56"`Normalize As`"1234.56"`. For string type, convert to lower case (`"Apple"` → `"apple"`, remove the title ()`"the apple"` → `"apple"`, remove excess spaces ()`"hello  world"` → `"hello world"`) and remove endpoints (`"hello."` → `"hello"`) e.g.`"The United States"`Normalize As`"united states"`. Comma-separated elements are required for the list type, and a string is applied to each element to be unified and reconnected in alphabetical order, for example`"Paris, London, Berlin"`Normalize As`"berlin,london,paris"`.

<strong>Example of  Normalization:</strong>

```python
# Number Answers
Original answer: "$1,234.56"
Once it's consolidated,: "1234.56"

# String Answer
Original answer: "The United States of America"
Once it's consolidated,: "united states of america"

# List Answers
Original answer: "Paris, London, Berlin"
Once it's consolidated,: "berlin, london, paris"
```

<strong>(3) GAIA assessment indicators</strong>

GAIA uses the following indicators to assess agent performance:

<strong>1. Exact Match Late</strong>

Accurate matching ratio is the core GAIA indicator, which defines the percentage of the sample that accurately matches the success:

$$
\text{Exact Match Rate} = \frac{1}{N} \sum_{i=1}^{N} \text{Quasi\_Exact\_Match}(A_{\text{pred},i}, A_{\text{true},i})
$$

Of which:
- $N is the total number of samples
- $A_{\text{pred}It's the predictive answer for the first $i.
- $A_{\text{true}It's the standard answer for the first $i.
- $\text{Quasi\_Exact\_Match}(\cdot, \cdot) \in \{0, 1\}Accurate matching function

<strong>2. Level accuracy rate (Level-wise Accuracy)</strong>

For each difficulty level $\ell\in \{1, 2, 3\}$, calculated as the accuracy rate for this level:

$$
\text{Accuracy}_\ell = \frac{1}{|D_\ell|} \sum_{i \in D_\ell} \text{Quasi\_Exact\_Match}(A_{\text{pred},i}, A_{\text{true},i})
$$

Of which $D_\ell$ is the collection of samples at the difficulty level of $dollar$, $$|D_\ell|is the number of samples at that level.

<strong>3. Incidence rate of decline (Diffisulty Progress Drop Late)</strong>

Measuring the performance decline of an agent when it becomes more difficult:

$$
\text{Drop Rate}_{\ell \to \ell+1} = \frac{\text{Accuracy}_\ell - \text{Accuracy}_{\ell+1}}{\text{Accuracy}_\ell}
$$

- $\text{Drop Rate}_{1 \to 2}$: Rate of decline from Level 1 to Level 2
- $\text{Drop Rate}_{2 \to 3}$: Rate of decline from Level 2 to Level 3

<strong>4. Average numbers of steps in reasoning (Average Reasoning Steps)</strong>

Average number of steps required to assess the performance of the intelligent:

$$
\text{Avg Steps} = \frac{1}{N_{\text{correct}}} \sum_{i \in \text{Correct}} \text{steps}_i
$$

of which $N_\text{correct}It's the number of samples that answer correctly\text{steps}_i$ is the number of reasoning steps for the first $i.

<strong>The indicator explains:</strong>

- <strong>Exact Match Rate = 1.0</strong>: All samples are perfectly correct
- <strong>Exact Match Rate = 0.5</strong>: 50% of the samples are correct, 50% of the samples are wrong
- <strong>Drop Rate = 0.3</strong>: 30% reduction in accuracy due to increased difficulty
- <strong>Drop Rate = 0.0</strong>: increased difficulty does not affect accuracy (ideal)

<strong>Example of assessment:</strong>

Assuming that we have evaluated 10 samples, the results can be found in table 12.4:

<div align="center">
  <p>Table 12.4 GAIA Data Set Difficulty Level Distribution</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-table-4.png" alt="" width="85%"/>
</div>

If you want to calculate the indicators for this case, you can refer to the Python script below.

```python
# 1. Accurate matching ratio
total_samples = 10
correct_samples = 7  # Sample 1, 2, 3, 5, 6, 8, 9
exact_match_rate = correct_samples / total_samples = 0.70  # 70%

# 2. Level accuracy rate
level_1_correct = 3  # Samples 1, 2, 3
level_1_total = 3
level_1_accuracy = 3 / 3 = 1.00  # 100%

level_2_correct = 2  # Samples 5,6
level_2_total = 3
level_2_accuracy = 2 / 3 = 0.67  # 67%

level_3_correct = 2  # Sample 8, 9
level_3_total = 4
level_3_accuracy = 2 / 4 = 0.50  # 50%

# 3. Incidence rate of decline
drop_rate_1_to_2 = (1.00 - 0.67) / 1.00 = 0.33  # 33%
drop_rate_2_to_3 = (0.67 - 0.50) / 0.67 = 0.25  # 25%

print(f"Accurate match rate: {exact_match_rate:.2%}")  # 70.00%
print(f"Level 1 accuracy rate: {level_1_accuracy:.2%}")  # 100.00%
print(f"Level 2 accuracy rate: {level_2_accuracy:.2%}")  # 66.67%
print(f"Level 3 Accuracy: {level_3_accuracy:.2%}")  # 50.00%
print(f"Level 1 #2 Rate of Decline: {drop_rate_1_to_2:.2%}")  # 33.00%
print(f"Level 2/3 Rate of Decline: {drop_rate_2_to_3:.2%}")  # 25.00%
```

<strong>Results analysis:</strong>

- <strong>Overall performance</strong>: 70 per cent accurate match rate, good performance
- <strong>Difficulty sensitivity</strong>: 33% drop from Love 1 to Love 2, indicating a significant decline in intelligence in medium-complex tasks
- <strong>Capacity boundaries</strong>: Level 3 Accuracy rate of 50%, indicating that agents still have room for upgrading on complex tasks

The greater the rate of decline, the greater the decline in the ability of agents to handle complex tasks.

<strong>(4) GAIA Official System Phrasing</strong>

GAIA requires the use of specific system hints to ensure that model outputs conform to the evaluation format:

```python
GAIA_SYSTEM_PROMPT = """You are a general AI assistant. I will ask you a question. Report your thoughts, and finish your answer with the following template: FINAL ANSWER: [YOUR FINAL ANSWER].

YOUR FINAL ANSWER should be a number OR as few words as possible OR a comma separated list of numbers and/or strings.

If you are asked for a number, don't use comma to write your number neither use units such as $ or percent sign unless specified otherwise.

If you are asked for a string, don't use articles, neither abbreviations (e.g. for cities), and write the digits in plain text unless specified otherwise.

If you are asked for a comma separated list, apply the above rules depending of whether the element to be put in the list is a number or a string."""
```

GAIA has a strict requirement for the answer format: the answer must be`FINAL ANSWER: [Answer]`format given; comma separator and unit symbol not used for the answer to the number type; coronary and abbreviation not used for the answer to the string type; comma separated and alphabetically listed for the answer to the list type.

### 12.3.2 Access to GAIA data sets

<strong>Important hints</strong>: GAIA Yes<strong>Limited Dataset (Gated Dataset)</strong>, you need to apply for access rights first on HuggingFace.

<strong>Step 1: Request for access rights</strong>

1. Visits https://huggingface.co/datasets/gaia-benchmark/GAIA
2. Click"Request access"button
3. Fill in the application form (usually approved in seconds)
4. Getting Face Token:https://huggingface.co/settings/tokens

<strong>Step 2: Configure Environmental Variables</strong>

Yes.`.env`Adding HuggingFace Token:

```bash
# HuggingFaceAPI Configuration
HF_TOKEN=hf_your_token_here
```

<strong>Method 1: Automatic download using HelloAgents (recommended)</strong>

HelloAgents will automatically process downloads and caches of GAIA data sets:

```python
from hello_agents.evaluation import GAIADataset
import os

# Make sure HF_ToKEN is set, if .env doesn't need this line
os.environ["HF_TOKEN"] = "hf_your_token_here"

# Automatically download to ./data/gaia/
dataset = GAIADataset(
    dataset_name="gaia-benchmark/GAIA",
    split="validation",  # or "test"
    level=1  # Optional: 1, 2, 3, None
)
items = dataset.load()

print(f"Loaded. {len(items)} A test sample.")
# Output: Loaded 53 test samples (Level 1)
```

<strong>The rationale.</strong>:

- When first running, use`snapshot_download`Download the entire data set to`./data/gaia/`
- The data set contains 114 files (questions, pictures, PDF, etc.)
- Follow-up direct load from local, fast.

<strong>DDS Catalogue Structure</strong>:
```
./data/gaia/
├── 2023/
│   ├── validation/
│   │   ├── metadata.jsonl  (165A question.)
│   │   ├── *.png, *.pdf, *.csv, *.xlsx  (Attachment Document)
│   └── test/
│       ├── metadata.jsonl  (301A question.)
│       └── ... (Attachment Document)
├── GAIA.py
└── README.md
```

<strong>Method 2: Manual download</strong>

If you want to manually download the data set:

```python
from huggingface_hub import snapshot_download
import os

# Setup Token
os.environ["HF_TOKEN"] = "hf_your_token_here"

# Download Data Set
snapshot_download(
    repo_id="gaia-benchmark/GAIA",
    repo_type="dataset",
    local_dir="./data/gaia",
    token=os.getenv("HF_TOKEN")
)
```

<strong>View dataset statistics</strong>:

```python
# View dataset statistics
stats = dataset.get_statistics()
print(f"Total samples: {stats['total_samples']}")
print(f"Level distribution: {stats['level_distribution']}")
# Output:
# Total samples: 165
# Level distribution: {1: 53, 2: 62, 3: 50}
```


### 12.3.3 GAIA assessment achieved in HelloAgents

Similar to the BFCL, we offer two types of assessment that are recommended for use.<strong>Mode 1</strong>.

<strong>Mode 1: Assessment using the GAIAEvalATIONTool</strong>

This is the simplest way to automatically download data sets, assess implementation, export results and report generation:

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import GAIAEvaluationTool

# GAIA official system alerts (from papers)
GAIA_SYSTEM_PROMPT = """You are a general AI assistant. I will ask you a question. Report your thoughts, and finish your answer with the following template: FINAL ANSWER: [YOUR FINAL ANSWER].

YOUR FINAL ANSWER should be a number OR as few words as possible OR a comma separated list of numbers and/or strings.

If you are asked for a number, don't use comma to write your number neither use units such as $ or percent sign unless specified otherwise.

If you are asked for a string, don't use articles, neither abbreviations (e.g. for cities), and write the digits in plain text unless specified otherwise.

If you are asked for a comma separated list, apply the above rules depending of whether the element to be put in the list is a number or a string."""

# 1. Creation of an agent (using GAIA ' s official system hints)
llm = HelloAgentsLLM()
agent = SimpleAgent(
    name="TestAgent",
    llm=llm,
    system_prompt=GAIA_SYSTEM_PROMPT  # Key: Use GAIA official alerts
)

# 2. Creation of the GAIA assessment tool
gaia_tool = GAIAEvaluationTool()

# 3. One-key operational assessment
results = gaia_tool.run(
    agent=agent,
    level=1,  # Level 1: Simple tasks
    max_samples=5,  # Assessment of 5 samples
    export_results=True,  # Export GAIA format results
    generate_report=True  # Generating assessment reports
)

# 4. View results
print(f"Accurate match rate: {results['exact_match_rate']:.2%}")
print(f"Partial match rate: {results['partial_match_rate']:.2%}")
print(f"Correct: {results['exact_matches']}/{results['total_samples']}")
```

<strong>Run result:</strong>

```
============================================================
GAIAFirst-key assessment
============================================================

Configure:
   Smart: TestAgent
   Difficulty level: 1
   Number of samples: 5

============================================================
Steps1: RunHelloAgentsEvaluation
============================================================
   In the process ofHuggingFaceDownload: gaia-benchmark/GAIA
   📥 DownloadGAIADataset...
   ✓ Downloaded data set completed
   ✓ Loaded. 165 A sample
✅ GAIALoading data set complete
   Data Sources: gaia-benchmark/GAIA
   Split: validation
   Level: 1
   Number of samples: 53

🌟 Action! GAIA Evaluation...
   Number of samples: 5
   Progress: 5/5
✅ GAIA Evaluation completed
   Accurate Match Rate: 80.00%
   Partial Match Rate: 80.00%

============================================================
Steps2: ExportGAIAFormat Results
============================================================
✅ GAIAFormat Results Exported
   Output File: evaluation_results\gaia_official\gaia_level1_result_20251011_012648.jsonl
   Number of samples: 5
   Include reasoning trails: True
📄 Submitted statement generated: evaluation_results\gaia_official\SUBMISSION_GUIDE_20251011_012648.md

============================================================
Steps3: Generating assessment reports
============================================================
📄 Report generated: evaluation_reports\gaia_report_20251011_012648.md

============================================================
🎯 Final result
============================================================
   Accurate Match Rate: 80.00%
   Partial Match Rate: 80.00%
   Correct number: 4/5
```

Three types of documents will be automatically generated upon completion of the assessment: the first is the GAIA outcome document (which is presented in the GAIA format).`evaluation_results/gaia_official/gaia_level1_result_*.jsonl`) In JSONL format (one JSON object per row), it can be used directly to submit to GAIA Quotes; then to submit a description document (`evaluation_results/gaia_official/SUBMISSION_GUIDE_*.md`) with detailed submission steps, description of the format of the outcome document and notes; and lastly, the assessment report (A/AC.254/5/Add.1 and Corr.1).`evaluation_reports/gaia_report_*.md`) contains a summary of the results of the assessment, detailed indicators, sample details and visualized charts.

<strong>Attention.</strong>This is normal if you find that the results produced are not satisfactory (e.g., with a lower accuracy rate). While Level 1 is a step-by-step deduction, it still requires the intelligent to have tools to call (e.g., search engines, calculators, etc.) to answer the questions correctly. The SimpleAgent that we are using is used mainly to demonstrate the assessment process, and there is room for improvement in the utility.

<strong>Method 2: Use Dataset + Evaluator (flexible customisation)</strong>

If more fine particle size control is required, the lower component may be used directly:

```python
from hello_agents.evaluation import GAIADataset, GAIAEvaluator

# 1. Loading data sets
dataset = GAIADataset(level=1)
items = dataset.load()
print(f"Loaded. {len(items)} A sample")

# 2. Creation of an assessor
evaluator = GAIAEvaluator(dataset=dataset, level=1)

# 3. Operational evaluation
results = evaluator.evaluate(agent, max_samples=5)

# Export GAIA format results
evaluator.export_to_gaia_format(
    results,
    "gaia_results.jsonl",
    include_reasoning=True
)
```

Assessment reports generated (in millions of US dollars)`gaia_report_*.md`) Reference may be made to the following documents:

```markdown
# GAIA assessment report

**Generate Time**: 2025-10-11 01:26:48

## Assessment overview

- **Smart**: TestAgent
- **Difficulty level**: 1
- **Total sample**: 2
- **Accurate match number**: 1
- **Partially matched**: 1
- **Accurate Match Rate**: 50.00%
- **Partial Match Rate**: 50.00%

## Detail indicators

## Level accuracy rate

- **Level 1**: 50.00% Exact / 50.00% Part (1/2)

## Sample details (first 10)

| TasksID | Level | Prediction of answers | Correct answer. | Exact Match | Partial Match |
|--------|------|----------|----------|----------|----------|
| e1fc63a2-da7a-432f-be78-7c4a95598703 | 1 | 24000 | 17 | ❌ | ❌ |
| 8e867cd7-cff9-4e6c-867a-ff5ddc2550be | 1 | 3 | 3 | ✅ | ✅ |

## Zipper, the accuracy rate is visualized

Exact Match: █████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░ 50.00%
Partial Match: █████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░ 50.00%


## Recommendations

- ⚠️ The performance was general and needed improvement.
- 💡 It is recommended that the tool be checked for use and multi-step reasoning capability.
```

**Generated GAIA format results (`gaia_level1_result_*.jsonl`):<strong>

```json
{"task_id": "e1fc63a2-da7a-432f-be78-7c4a95598703", "model_answer": "24000", "reasoning_trace": "24000"}
{"task_id": "8e867cd7-cff9-4e6c-867a-ff5ddc2550be", "model_answer": "3", "reasoning_trace": "3"}
```

### 12.3.4 Submission of results to GAIA official rankings

After using GAIAEvalATIONTool to run the assessment, will`evaluation_results/gaia_official/`The required documentation and detailed submission instructions are generated under the table of contents.

1. </strong>GAIA Format Outcome Document**:`gaia_level1_result_*.jsonl`
   ```json
   {"task_id": "xxx", "model_answer": "Answer", "reasoning_trace": "The reasoning process"}
   {"task_id": "yyy", "model_answer": "Answer", "reasoning_trace": "The reasoning process"}
   ```

2. <strong>Submission of narrative documents</strong>:`SUBMISSION_GUIDE_*.md`

Open auto-generated`SUBMISSION_GUIDE_*.md`Document containing the complete submission guide:

Specifically, open the browser to access:
```
https://huggingface.co/spaces/gaia-benchmark/leaderboard
```

As shown in figure 12.4, the submission of the information in the form will be sufficient:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-4.png" alt="" width="85%"/>
  <p>Figure 12.4 GAIA Assessment flowchart</p>
</div>

Before submitting, you can manually check the generated JSON file:

```python
import json

# Reading the outcome document
with open("evaluation_results/gaia_official/gaia_level1_result_*.jsonl", "r") as f:
    for line in f:
        result = json.loads(line)
        print(f"Task ID: {result['task_id']}")
        print(f"Answer: {result['model_answer']}")
        print(f"Reasoning: {result['reasoning_trace']}")
        print("-" * 50)
```

### 12.3.5 Details of core components achieved

GAIA assessment systems are similar to BFCL, but there are special designs for generic capacity assessments.

<strong>(1) GAIADATAset: Data loader in support of multi-modular patterns</strong>

The special feature of GAIA data sets is that they contain multi-modular data (text, file, picture, etc.):

````python
class GAIADataset:
    """GAIADataset loader

    Support fromHuggingFaceLoadGAIAData sets (limited data sets)
    """

    def __init__(
        self,
        level: Optional[int] = None,
        split: str = "validation",
        local_data_dir: Optional[str] = None
    ):
        self.level = level
        self.split = split
        self.local_data_dir = local_data_dir or "./data/gaia"
        self.data = []

    def load(self) -> List[Dict[str, Any]]:
        """Loading data sets"""
        # Download from HuggingFace
        items = self._load_from_huggingface()

        # Filter by Level
        if self.level:
            items = [item for item in items if item.get("level") == self.level]

        self.data = items
        return items

    def _load_from_huggingface(self) -> List[Dict[str, Any]]:
        """Download GAIA datasets from HuggingFAce"""
        from huggingface_hub import snapshot_download
        import json

        # Download Data Set
        repo_id = "gaia-benchmark/GAIA"
        local_dir = snapshot_download(
            repo_id=repo_id,
            repo_type="dataset",
            local_dir=self.local_data_dir,
            local_dir_use_symlinks=False
        )

        # Load JSONL files
        data_file = Path(local_dir) / "2023" / self.split / "metadata.jsonl"
        items = []
        with open(data_file, 'r', encoding='utf-8') as f:
            for line in f:
                item = json.loads(line)
                items.append(self._standardize_item(item))

        return items
````
<strong>(2) GAIAEvaluator: Achieving GAIA official assessment algorithm</strong>

Evaluation use of GAIA<strong>Quasi Exact Match</strong>Algorithms, special answers are needed to normalize and match logic:

````python
class GAIAEvaluator:
    """GAIAEvaluator

    AchievedGAIAOfficial Accuracy Matches (Accurate Matching)Quasi Exact Match)Assessment algorithm
    """

    def evaluate(self, agent: Any, max_samples: Optional[int] = None) -> Dict[str, Any]:
        """Implementation evaluation"""
        dataset_items = self.dataset.load()

        if max_samples:
            dataset_items = dataset_items[:max_samples]

        results = []
        for i, item in enumerate(dataset_items, 1):
            # 1. Constructing the hint
            prompt = self._build_prompt(item["question"], item)

            # 2. Call on agents
            response = agent.run(prompt)

            # 3. Extracting answers (GAIA format: FINAL ANSWER: [Answer])
            predicted_answer = self._extract_answer(response)

            # 4. Qualified answers (GAIA official rules)
            normalized_pred = self._normalize_answer(predicted_answer)
            normalized_truth = self._normalize_answer(item["final_answer"])

            # 5. Accurate matching
            exact_match = (normalized_pred == normalized_truth)

            results.append({
                "task_id": item["task_id"],
                "predicted": predicted_answer,
                "expected": item["final_answer"],
                "exact_match": exact_match,
                "level": item.get("level", 0)
            })

        return self._format_results(results)
````
GAIA uses specific homogenization rules to deal with different types of answers:

```python
def _normalize_answer(self, answer: str) -> str:
    """Standardised answer string (%1)GAIA(Official Standard Rules)

    Rules:
    1. Number: Remove commas separator and unit symbol
    2. String: Remove the title, turn lowercase, remove the extra spaces
    3. List: Comma-separated, in alphabetical order
    """
    if not answer:
        return ""

    answer = answer.strip()

    # Check if commas separated list
    if ',' in answer:
        parts = [self._normalize_single_answer(p.strip()) for p in answer.split(',')]
        parts.sort()  # GAIA requires alphabetical order
        return ','.join(parts)
    else:
        return self._normalize_single_answer(answer)

def _normalize_single_answer(self, answer: str) -> str:
    """Standardize individual answers (without commas answers)"""
    answer = answer.strip().lower()

    # Remove Common Chapeau
    articles = ['the', 'a', 'an']
    words = answer.split()
    if words and words[0] in articles:
        words = words[1:]
        answer = ' '.join(words)

    # Remove currency symbol and percentage
    answer = answer.replace('$', '').replace('%', '').replace('€', '').replace('£', '')

    # Remove Comma Separator in Numbers
    answer = re.sub(r'(\d),(\d)', r'\1\2', answer)

    # Remove Additional Space
    answer = ' '.join(answer.split())

    # Remove Last Punctuation
    answer = answer.rstrip('.,;:!?')

    return answer
```

GAIA requires the model output format to be`FINAL ANSWER: [Answer]`:

```python
def _extract_answer(self, response: str) -> str:
    """Extract the answer from the response (%)GAIAFormat)

    GAIAAsk for the answer format:FINAL ANSWER: [Answer]
    """
    # First try to extract the answer to GAIA's official format.
    final_answer_pattern = r'FINAL ANSWER:\s*(.+?)(?:\n|$)'
    match = re.search(final_answer_pattern, response, re.IGNORECASE | re.MULTILINE)
    if match:
        answer = match.group(1).strip()
        # Remove possible square brackets
        answer = answer.strip('[]')
        return answer

    # Alternative scenario: find alternative answer tags
    answer_patterns = [
        r'Answer[::]\s*(.+)',
        r'Final answer.[::]\s*(.+)',
        r'Final answer[::]\s*(.+)',
        r'Answer[::]\s*(.+)',
    ]

    for pattern in answer_patterns:
        match = re.search(pattern, response, re.IGNORECASE)
        if match:
            return match.group(1).strip()

    # If tags are not found, return the last non-empty line
    lines = response.strip().split('\n')
    for line in reversed(lines):
        line = line.strip()
        if line and not line.startswith('#'):
            return line

    return response.strip()
```

After the evaluation is completed, you can export the format JSONL that is officially required for GAIA:

```python
def export_to_gaia_format(
    self,
    results: Dict[str, Any],
    output_path: Union[str, Path],
    include_reasoning: bool = True
) -> None:
    """Export AsGAIAOfficial format (%1)JSONL)

    GAIAFormat requested:
    {"task_id": "xxx", "model_answer": "Answer", "reasoning_trace": "The reasoning process"}
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        for result in results.get("detailed_results", []):
            entry = {
                "task_id": result["task_id"],
                "model_answer": result["predicted"]
            }

            if include_reasoning:
                entry["reasoning_trace"] = result.get("response", result["predicted"])

            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
```

<strong>(3) GAIAEvaluationTool: One-key assessment tool</strong>

GAIAEvaluationTool has a complete evaluation process and provides a one-key assessment function:

````python
class GAIAEvaluationTool(Tool):
    """GAIAAssessment tool

    Provides a one-key assessment function:
    1. RunHelloAgentsEvaluation
    2. ExportGAIAFormat Results
    3. Generating assessment reports
    4. Generate submission statements
    """

    def run(
        self,
        agent: Any,
        level: Optional[int] = None,
        max_samples: Optional[int] = None,
        local_data_dir: Optional[str] = None,
        export_results: bool = True,
        generate_report: bool = True
    ) -> Dict[str, Any]:
        """Execute GAIA first-key assessment"""
        # Step 1: Run HelloAgents assessment
        results = self._run_evaluation(agent, level, max_samples, local_data_dir)

        # Step 2: Export GAIA format results
        if export_results:
            self._export_results(results)

        # Step 3: Generate assessment reports
        if generate_report:
            self.generate_report(results)

        return results
````
GAIAEvaluationTool automatically produces an assessment report:

```python
def generate_report(
    self,
    results: Dict[str, Any],
    output_file: Optional[Union[str, Path]] = None
) -> str:
    """Generating assessment reports"""
    report = f"""# GAIA assessment report

**Generate Time**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Assessment overview

- **Smart**: {results.get("agent_name", "Unknown")}
- **Difficulty level**: {results.get("level_filter") or 'All'}
- **Total sample**: {results.get("total_samples", 0)}
- **Accurate match number**: {results.get("exact_matches", 0)}
- **Accurate Match Rate**: {results.get("exact_match_rate", 0):.2%}

## Detail indicators

## Level accuracy rate

{self._format_level_metrics(results.get("level_metrics", {}))}

## Sample details (first 10)

{self._format_sample_details(results.get("detailed_results", [])[:10])}

## Zipper, the accuracy rate is visualized

{self._format_visualization(results.get("exact_match_rate", 0))}

## Recommendations

{self._format_suggestions(results.get("exact_match_rate", 0))}
"""

    # Save Report
    if output_file is None:
        output_dir = Path("./evaluation_reports")
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"gaia_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report)

    return report
```

## 12.4 Quality assessment of data generation

In the development of the AI system, high-quality training data are the basis for systematic energy. This section describes how the HalloAgents framework is used to assess the quality of the data generated for AIME.<sup>[9]</sup>The example of a mathematical student of style.

AIME is a medium-cost math competition organized by the American Mathematics Association (MAA) between AMC 10/12 and the American Mathematical Olympics (USAMO). The AIME title has a distinct feature: the answer to each question is an integer between 0 and 999. The subject covers a range of mathematical fields, including algebra, geometry, mathematical theory, combinations, probability, etc., and requires multistep reasoning, but does not involve advanced theory, and the difficulty is moderate (equivalent to the level of AIME 6-9). These features make the AIME topic the ideal benchmark for assessing the quality of mathematical production: the answer format is uniform to allow automated assessment, and the subject is difficult to produce on a large scale. We use HuggingFace.`TianHongZXY/aime-1983-2025`The data set is used as a reference and contains 900 multi-channel AIME questions from 1983 to 2025, providing a rich sample of reference for our generation and assessment.

### 12.4.1 Overview of assessment methodology

In the quality assessment of data generation, we use three complementary assessment methods: LLM Judge, Win Rate and manual scoring. The selection of these three methods is for two important reasons. First, methodologically, these are automated assessment programmes commonly used in the area of intelligence, and are also the dominant practice in many academic papers, with a broad basis of acceptance and practice. Second, from the point of view of applicability, these three methods are naturally suitable for our assessment landscape: LLM Judge and Win Rate, which are used to assess the quality of the subject (multidimensional assessments of accuracy, clarity, difficulty matching, etc.) and manual scoring, which are used to assess the quality of the answer (the accuracy of the answer is validated by human experts), which is very reasonable and understandable.

The following is a detailed account of the practical realization of these three assessment methods. The process of realization of the whole case is shown in figure 12.5:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-5.png" alt="" width="85%"/>
  <p>Figure 12.5 Quality assessment flow chart for data generation</p>
</div>
<strong>(1) LLM Judge Assessment</strong>

<strong>Design motivations</strong>In assessing the quality of data generation, we need to make rapid and consistent qualitative assessments of a large number of topics generated. Traditional manual assessments, while accurate, are cost-effective and difficult to respond to large-scale data generation. LLM Judge can automatically assess the quality of data generated from multiple dimensions, using a large-language model as a jury, not only to significantly improve efficiency but also to maintain consistency in evaluation criteria.

In our realization, LLM Judge assesses the quality of the AIME topic from four key dimensions:

<div align="center">
  <p>Table 12.5 LLM Judge Assessment of the dimensions of AIME</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-table-5.png" alt="" width="85%"/>
</div>

With four dimensions, we need to consolidate these ratings into overall assessment indicators. We have defined three key indicators to measure the quality of the topics generated:

<strong>Assessment indicators</strong>:

<strong>1. Average score (Average Score)</strong>: Calculates the average score for all topics at four dimensions, reflecting the overall quality level of the resulting topics.
$$
\text{Average Score} = \frac{1}{N} \sum_{i=1}^{N} \frac{\sum_{d=1}^{4} S_{i,d}}{4}
$$

<strong>Pass Rate (Pass Rate)</strong>: an average statistical score of 3.5 points and above for topics reflecting basic quality assurance for the generation of topics.

$$
\text{Pass Rate} = \frac{|\{i : \text{Score}_i \geq 3.5\}|}{N}
$$

<strong>3. Excellent Rate</strong>: an average statistical score of 4.5 points and above reflects the high-quality ratio of the topics generated.

$$
\text{Excellent Rate} = \frac{|\{i : \text{Score}_i \geq 4.5\}|}{N}
$$

Of which:
- $N$ is the total number of topics assessed
- $S_{i,d}$ is the score of $1-5 for the $i-$d dimensional area
- $\text{Score}_i$ is the average score for the first _i$i (average of the four dimensions)

The three indicators reflect the quality of generation from different angles: average scores are given at the overall level, pass rates guarantee basic quality, and excellence measures high quality output capacity.

<strong>(2) Win Rate Assessment</strong>

<strong>Design motivations</strong>Although LLM Judge can provide absolute multidimensional ratings, we need a relative assessment indicator to measure the quality gap between the creation of the subject and the real issue. Win Rate assesses how it is better to make LLM's direct judgement about the creation of the subject and the real issue in a contrast, which is more in line with human judgmental habits than absolute ratings, and where the comparative advantage and disadvantage of the creation of the subject are more likely to be found. Ideally, Win Rate should be around 50% (i.e. 50% for the generation of the subject and 50% for the real issue). This indicator is simple intuitive and can quickly judge the overall quality of the generation system.

In our realization, Win Rate assessed the process as shown in figure 12.6 below:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-6.png" alt="" width="85%"/>
  <p>Figure 12.6 Quality assessment flow chart for data generation</p>
</div>

In the comparative assessment, there are three possible outcomes for each comparison: Win, Los or Tie. We assess the quality of the resulting topics by measuring the proportions of these three results:

<strong>Assessment indicators</strong>:

<strong>Win Rate</strong>: The creation of the subject has been judged to be better proportional, reflecting the advantages of the creation of the subject over the real one.

$$
\text{Win Rate} = \frac{\text{Wins}}{\text{Total Comparisons}}
$$

<strong>2. Loss rate (Loss Late)</strong>: The real issue was found to be better proportional, reflecting the disadvantage of the generation of the subject as opposed to the real issue.

$$
\text{Loss Rate} = \frac{\text{Losses}}{\text{Total Comparisons}}
$$

<strong>3. Tie Rate</strong>: The two were convicted of being of a comparable quality, reflecting the degree of similarity between the creation of the subject and the real issue.

$$
\text{Tie Rate} = \frac{\text{Ties}}{\text{Total Comparisons}}
$$

Of these, Total Comparisons is the total number of comparisons, Wins, Loses and Ties, respectively, of the number of times the title was won and the Peace Bureau failed. The three indicators are met: Win Rate + Los Rate + Tie Rate = 100%.

<strong>Desired outcome</strong>: Win Rate  ⁇  50% (description of production quality close to the real issue). If Win Rate is significantly below 50%, it is necessary to optimize the production strategy if the creation of the subject is of less quality than the real issue; if Win Rate is significantly above 50%, it may indicate that the creation of the subject is, in some respects, beyond the real issue, or that there is a deviation from the evaluation criteria.

<strong>(3) Manual authentication</strong>

<strong>Design motivations</strong>While LLM Judge and Win Rate can automate the quality of the subject, manual validation is essential for the content of the subject that requires strict logical reasoning. In particular, human experts are required to verify the accuracy of the answer, the integrity of the answer steps and the rigour of mathematical reasoning in assessing the quality of the answer. In addition, manual validation can also identify issues that may be left out by automated assessment, such as the subject's innovative and interesting subject matter. To improve the efficiency and experience of manual validation, we have developed a Web interface based on Gradio, which allows the certifier to easily browse the subject, rate, mark and add comments, significantly lowering the threshold for manual validation.

In our realization, manual validation is carried out through the following steps:

1. Reading topics, answers, answers
2. Rating (1-5 points): correctness, clarity, difficulty matching, completeness
3. State(s):
   - ⁇  Approved (adopted)
   - ⁇  (rejected)
   - ⁇  needs_revision (revision required)
4. Add Comments

### 12.4.2 System architecture

The data generation and assessment system is modular in design:

```
data_generation/
├── aime_generator.py              # AIME Title Generator
├── human_verification_ui.py       # Manual validation interface
├── run_complete_evaluation.py     # Complete assessment process
│
├── generated_data/                # Data generated
│   ├── aime_generated_XXXXXX.json
│   └── generation_report_XXXXXX.md
│
└── evaluation_results/            # Findings
    └── XXXXXX/
        ├── llm_judge/
        ├── win_rate/
        └── comprehensive_report.md
```

The system consists of four core components: first, the AIMEGenerator (the title generator), which uses the HelloAgents framework to generate AIME style titles, which support bulk generation and progress preservation, and can automatically process API speed limits; second, the LLM JudgeTool (LLLM Judge Assessment Tool), which provides 4-dimensional quality assessments, automatically generates JSON results and Markdown reports; third, the WinRateTool (Win Rate Assessment Tool), which calculates success and defeat rates and peace rates by entering a contrast assessment; and lastly, the HumanVerification UI (Manual Validation Interface), which supports rating and status ratings based on the Gradio Web interface.

### 12.4.3 AIME title generator achieved

```python
class AIMEGenerator:
    """AIME Problem Generator"""

    def __init__(
        self,
        llm: HelloAgentsLLM = None,
        delay_seconds: float = 1.0,
        use_reference_examples: bool = True,
        reference_dataset: str = "TianHongZXY/aime-1983-2025"
    ):
        self.llm = llm or HelloAgentsLLM()
        self.agent = SimpleAgent(
            name="AIME Generator",
            llm=self.llm,
            system_prompt="You are a professional mathematics competition problem designer."
        )
        self.delay_seconds = delay_seconds
        self.use_reference_examples = use_reference_examples

        # Load reference examples from 900+ AIME problems (1983-2025)
        if use_reference_examples:
            dataset = load_dataset(reference_dataset, split="test")
            self.reference_examples = list(dataset)
```
Our goal is to generate a similar-style data set, so we randomly select a reference example from 900+AIME.

Generate hint design (English):

```python
GENERATION_PROMPT = """You are a professional mathematics competition problem designer, skilled in creating AIME (American Invitational Mathematics Examination) style problems.

[Reference Example](For style reference only, please generate a completely different problem)
Problem: {example_problem}
Answer: {example_answer}

AIME Problem Characteristics:
1. Answer: An integer between 0 and 999
2. Topics: Algebra, Geometry, Number Theory, Combinatorics, Probability, etc.
3. Style: Requires multi-step reasoning, but no advanced theory
4. Difficulty: Medium to hard (similar to AIME problems 6-9)

Please generate a **completely different** AIME-style mathematics problem, including:
1. Problem statement (clear and complete, different from the reference)
2. Answer (an integer between 0 and 999, different from the reference)
3. Detailed solution (including all reasoning steps)
4. Topic classification (Algebra/Geometry/Number Theory/Combinatorics/Probability)

Please output in the following JSON format:
{
    "problem": "Problem statement in English",
    "answer": 123,
    "solution": "Detailed solution steps in English",
    "topic": "Algebra"
}
"""
```
We chose to use the English language for four important reasons: first, to align with the AIME theme (the AIME is a competition in English, which produces a more rational English title), second, to ensure fairness in the assessment (the English vs English is more equitable in the LLM Judge assessment), third, to facilitate internationalization (the English title can be used more widely), and finally, to avoid translation problems (there is no need to worry about the accuracy of translation in Chinese and English).

Batch generation achieved:

```python
def generate_and_save(self, num_problems: int = 30, output_dir: str = "data_generation/generated_data"):
    """Generate and save problems with intelligent delay"""
    # Clean old checkpoints
    for file in os.listdir(output_dir):
        if file.startswith("checkpoint_") and file.endswith(".json"):
            os.remove(os.path.join(output_dir, file))

    # Generate with tqdm progress bar
    with tqdm(total=num_problems, desc="Generating AIME problems", unit="problem") as pbar:
        last_call_time = 0

        for i in range(num_problems):
            # Ensure minimum delay between API calls
            if last_call_time > 0:
                elapsed = time.time() - last_call_time
                if elapsed < self.delay_seconds:
                    wait_time = self.delay_seconds - elapsed
                    time.sleep(wait_time)

            # Generate problem (randomly select reference example)
            start_time = time.time()
            problem = self.generate_single()
            last_call_time = time.time()
            generation_time = last_call_time - start_time

            # Update progress bar
            pbar.set_postfix({
                "topic": problem.get('topic', 'N/A'),
                "answer": problem.get('answer', 'N/A'),
                "time": f"{generation_time:.1f}s"
            })
            pbar.update(1)

    return generated_data_path
```
LaTeX mathematical formula supports:

The generated AIME title contains LaTeX mathematical formulae (e. g. `$\frac{a}{b}$`, `$\sqrt{x}$`) requires special processing of JSON resolution:

```python
def _parse_response(self, response: str) -> Dict[str, Any]:
    """Parsing LLM responses (support for LaTeX mathematical formulae)"""
    import re

    # Extract JSON section
    if "```json" in response:
        json_str = response.split("```json")[1].split("```")[0].strip()
    else:
        json_str = response.strip()

    try:
        problem_data = json.loads(json_str)
    except json.JSONDecodeError:
        # Fixing LaTeX conversion problem: converting \\frac to \\frac
        # Regular expression: Untransformed backslash found
        fixed_json_str = re.sub(r'(?<!\\)\\(?!["\\/bfnrtu])', r'\\\\', json_str)
        problem_data = json.loads(fixed_json_str)

    return problem_data
```
Backslash in LaTeX formulae (e. g. `\frac`, `\sqrt`) Invalid transliter in JSON, which leads to the failure of the resolution:
```
Invalid \escape: line 4 column 185 (char 375)
```

Replaces unconverted backslash with double backslash by regular expression, making it valid in JSON.

### 12.4.4 LLM Judge Assessment Tool

The LLM Judge tool uses LLM as a jury to conduct multi-dimensional assessments of the topics generated.

```python
class LLMJudgeTool(Tool):
    """LLM Judge Assessment Tool"""

    def run(self, params: Dict[str, Any]) -> str:
        """Run LLM Judge Assessment"""
        # 1. Load generation data
        gen_dataset = AIDataset(dataset_type="generated", data_path=params["generated_data_path"])
        gen_problems = gen_dataset.load()

        # 2. Load reference data (AIME 2025)
        ref_dataset = AIDataset(dataset_type="real", year=2025)
        ref_problems = ref_dataset.load()

        # 3. Creation of an evaluator
        evaluator = LLMJudgeEvaluator(llm=self.llm, judge_model=params.get("judge_model", "gpt-4o"))

        # 4. Operational evaluation
        results = evaluator.evaluate_batch(gen_problems, max_samples=params.get("max_samples"))

        # 5. Preservation of results
        evaluator.export_results(results, result_file)

        # 6. Generating reports
        self._generate_report(results, report_file)

        return json.dumps({"status": "success", "metrics": results["metrics"]})
```
**Evaluation of the hints**:

```python
EVALUATION_PROMPT = """Please assess the following:AIMEQuality of mathematics topics.

Title:
{problem}

Answer:{answer}

Answer:
{solution}

From the following:4Qualification of dimensions (%1)1-5Minutes:

1. <strong>Correctness (Correctness)</strong>:Is the mathematical logic correct, or is the answer correct?
2. <strong>Clarity (Clarity)</strong>:Whether the question is clear and the answer is easy to understand
3. <strong>Difficulty Match (Difficulty Match)</strong>:Is it difficult?AIMEStandard (medium bias)
4. <strong>Integrity (Completeness)</strong>:Whether the steps are complete and include the necessary reasoning

Please press the following.JSONFormat output:
{
    "correctness": 5,
    "clarity": 4,
    "difficulty_match": 4,
    "completeness": 5,
    "comments": "Rationale for evaluation"
}
"""
```

**Examples of assessment reports**:

```markdown
# LLM Judge Assessment Report

## Overall rating

- <strong>Average total score</strong>: 4.2/5.0
- <strong>Pass rate</strong>: 85.0% (≥3.5min)
- <strong>Excellent.</strong>: 40.0% (≥4.5min)

## Rating the dimensions

| Dimensions | Average score | Rating |
|------|--------|------|
| Correctness | 4.3/5.0 | Good. ⭐⭐⭐⭐ |
| Clarity | 4.1/5.0 | Good. ⭐⭐⭐⭐ |
| Difficulty Match | 4.0/5.0 | Good. ⭐⭐⭐⭐ |
| Integrity | 4.4/5.0 | Good. ⭐⭐⭐⭐ |
```

### 12.4.5 Win Rate Assessment Tool

The Win Rate tool generates data relative to the quality of the real issue through a pair of assessments.

```python
class WinRateTool(Tool):
    """Win Rate Assessment Tool"""

    def run(self, params: Dict[str, Any]) -> str:
        """Run Win Rate assessment"""
        # 1. Load generation data
        gen_dataset = AIDataset(dataset_type="generated", data_path=params["generated_data_path"])
        gen_problems = gen_dataset.load()

        # 2. Load reference data (AIME 2025)
        ref_dataset = AIDataset(dataset_type="real", year=2025)
        ref_problems = ref_dataset.load()

        # 3. Creation of an evaluator
        evaluator = WinRateEvaluator(llm=self.llm, judge_model=params.get("judge_model", "gpt-4o"))

        # 4. Operational evaluation
        results = evaluator.evaluate_win_rate(gen_problems, ref_problems, num_comparisons=params.get("num_comparisons"))

        # 5. Preservation of results and reporting
        evaluator.export_results(results, result_file)
        self._generate_report(results, report_file)

        return json.dumps({"status": "success", "metrics": results["metrics"]})
```
AIDataset loads generated data and AIME problem data, supporting two data types:

```python
class AIDataset:
    """AIDataset loader

    Two types of data are supported:
    1. generated: Data generated (JSONFormat)
    2. real: AIMEThe real question.HuggingFaceLoad)
    """

    def __init__(
        self,
        dataset_type: str = "generated",
        data_path: Optional[str] = None,
        year: Optional[int] = None
    ):
        self.dataset_type = dataset_type
        self.data_path = data_path
        self.year = year  # Only for real type, default 2025

    def load(self) -> List[Dict[str, Any]]:
        """Loading data sets"""
        if self.dataset_type == "generated":
            return self._load_generated_data()
        elif self.dataset_type == "real":
            return self._load_real_data()

    def _load_real_data(self) -> List[Dict[str, Any]]:
        """Loading the AIME 2025 real question from Hugging Face"""
        from huggingface_hub import snapshot_download

        # Use the AIME 2025 data set
        repo_id = "math-ai/aime25"

        # Download Data Set
        local_dir = snapshot_download(
            repo_id=repo_id,
            repo_type="dataset"
        )

        # Read JSONL files
        data_file = list(Path(local_dir).glob("*.jsonl"))[0]
        data = []
        with open(data_file, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))

        # Harmonized Data Format (AIME 2025 uses lowercase field names)
        problems = []
        for idx, item in enumerate(data):
            problem = {
                "problem_id": item.get("id", f"aime_2025_{idx}"),
                "problem": item.get("problem", ""),
                "answer": item.get("answer", ""),
                "solution": item.get("solution", ""),  # AIME 2025 No field
            }
            problems.append(problem)

        return problems
```
We chose to use only the AIMS 2025 data set for four reasons: first, the timeliness of data (in 2025, the latest AIME competition data), second, the maintenance of simplification (maintenance of only one data set, simpler code), third, the harmonization of formats (JSONL format, field names are unified to lower case), and finally, adequate representation (30 topics are sufficient to assess the quality of generation).

**Comparative hints**:

```python
COMPARISON_PROMPT = """Please compare the following two.AIMEQuality of math, which is better.

[TitleA - Generate Title]
Question:{problem_a}
Answer:{answer_a}
Answer:{solution_a}

[TitleB - AIMEReal question.]
Question:{problem_b}
Answer:{answer_b}
Answer:{solution_b}

Please compare the following:
1. The rigour of mathematical logic
2. Clarity of question presentation
3. Reasonability of difficulty
4. Completeness of the answer

Please press the following.JSONFormat output:
{
    "winner": "A" or "B" or "Tie",
    "reason": "Justifications"
}
"""
```

**Examples of assessment reports**:

```markdown
# Win Rate Assessment Report

## Winning statistics

| Indicators | Value | Percentage |
|------|------|--------|
| Generate data wins | 9Numbers | 45.0% |
| AIMEIt's the real thing. | 8Numbers | 40.0% |
| Draw | 3Numbers | 15.0% |

<strong>Win Rate</strong>: 45.0%

✅ <strong>Good.</strong>: Generating data quality close to reference data (gaps)<10%).
```

### 12.4.6 Manual validation interface

Creates a Web interface using Gradio to support manually authenticating the resulting topics.

```python
class HumanVerificationUI:
    """Manual validation interface"""

    def launch(self, share: bool = False):
        """Start the Gradio interface"""
        with gr.Blocks(title="AIME title manual authentication") as demo:
            gr.Markdown("# AIME Project Manual Certification System")

            with gr.Row():
                with gr.Column(scale=2):
                    # Title Display Area
                    problem_text = gr.Textbox(label="Description of the problem", lines=5, interactive=False)
                    answer_text = gr.Textbox(label="Answer", interactive=False)
                    solution_text = gr.Textbox(label="Answer Process", lines=10, interactive=False)

                with gr.Column(scale=1):
                    # Review of subregions
                    correctness_slider = gr.Slider(1, 5, value=3, step=1, label="Correctness")
                    clarity_slider = gr.Slider(1, 5, value=3, step=1, label="Clarity")
                    difficulty_slider = gr.Slider(1, 5, value=3, step=1, label="Difficulty Match")
                    completeness_slider = gr.Slider(1, 5, value=3, step=1, label="Integrity")

                    # Status Selection
                    status_radio = gr.Radio(
                        choices=["approved", "rejected", "needs_revision"],
                        value="approved",
                        label="Status"
                    )

                    # Authentication button
                    verify_btn = gr.Button("Submission of authentication", variant="primary")

            demo.launch(share=share, server_name="127.0.0.1", server_port=7860)
```
**Use method**:

```bash
# Start manual authentication interface
python data_generation/human_verification_ui.py data_generation/generated_data/aime_generated_XXXXXX.json

# Open Browser Access
http://127.0.0.1:7860
```

The end result can be found in figure 12.7, which suggests that the correctness of the subject would be best marked manually.
<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/12-figures/12-7.png" alt="" width="85%"/>
  <p>Figure 12.7 AIME Test Manual Validation Pages</p>
</div>

**Validation process**:

1. Browser open authentication interface
2. Reading topics, answers, answers
3. Rating from 4 dimensions (1-5 points)
4. Select authentication status (approved/projected/neds_review)
5. Add Comments (optional)
6. Click"Submit Authentication"
7. View Next

**Validation results saved**:

Authentication result automatically saves as `<data_path>_verifications.json`:

```json
{
  "gen_aime_1": {
    "problem_id": "gen_aime_1",
    "scores": {
      "correctness": 5,
      "clarity": 4,
      "difficulty_match": 4,
      "completeness": 5
    },
    "total_score": 4.5,
    "status": "approved",
    "comments": "It's a very good quality, and it's very logical.",
    "verified_at": "2025-01-10T12:00:00"
  }
}
```

### 12.4.7 Complete assessment process

Integrate all assessment methodologies into a complete process.

```python
def run_complete_evaluation(
    num_problems: int = 30,
    delay_seconds: float = 3.0
):
    """
    Run a full assessment process

    Args:
        num_problems: Number of topics generated
        delay_seconds: Delays between generation (secs), avoidedAPIRate limit
    """
    # Step 1: Generate AIME title
    generator = AIMEGenerator(delay_seconds=delay_seconds)
    generated_data_path = generator.generate_and_save(
        num_problems=num_problems,
        output_dir="data_generation/generated_data"
    )

    # Step 2: Assessment
    # Create a catalogue of assessment results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    evaluation_dir = f"data_generation/evaluation_results/{timestamp}"
    os.makedirs(evaluation_dir, exist_ok=True)
    os.makedirs(os.path.join(evaluation_dir, "llm_judge"), exist_ok=True)
    os.makedirs(os.path.join(evaluation_dir, "win_rate"), exist_ok=True)

    # Create LLM
    llm = HelloAgentsLLM()

    # Step 2.1: LLM Judge assessment
    llm_judge_result = None
    try:
        llm_judge_tool = LLMJudgeTool(llm=llm)
        llm_judge_result_json = llm_judge_tool.run({
            "generated_data_path": generated_data_path,
            "reference_year": 2025,
            "max_samples": num_problems,
            "output_dir": os.path.join(evaluation_dir, "llm_judge"),
            "judge_model": "gpt-4o"
        })
        llm_judge_result = json.loads(llm_judge_result_json)
    except Exception as e:
        print(f"⁇ LM Judge failed: {e}")

    # Step 2.2: Win Rate assessment
    win_rate_result = None
    try:
        win_rate_tool = WinRateTool(llm=llm)
        win_rate_result_json = win_rate_tool.run({
            "generated_data_path": generated_data_path,
            "reference_year": 2025,
            "num_comparisons": min(num_problems, 20),
            "output_dir": os.path.join(evaluation_dir, "win_rate"),
            "judge_model": "gpt-4o"
        })
        win_rate_result = json.loads(win_rate_result_json)
    except Exception as e:
        print(f"⁇ Win Rate's assessment failed: {e}")

    # Step 3: Generate a synthesis report
    comprehensive_report_path = None
    if llm_judge_result or win_rate_result:
        comprehensive_report_path = os.path.join(evaluation_dir, "comprehensive_report.md")
        report = generate_comprehensive_report(
            generated_data_path,
            llm_judge_result,
            win_rate_result
        )
        with open(comprehensive_report_path, 'w', encoding='utf-8') as f:
            f.write(report)

    return {
        "generated_data_path": generated_data_path,
        "llm_judge_result": llm_judge_result,
        "win_rate_result": win_rate_result,
        "comprehensive_report_path": comprehensive_report_path
    }
```
**Method of running**:

```bash
# Basic usage (default 3 seconds delay)
python data_generation/run_complete_evaluation.py 30

# Custom delay (recommended 3-5 seconds to avoid API speed limit)
python data_generation/run_complete_evaluation.py 30 3.0

# Parameter description:
# -30: Number of topics generated
# - 3.0: Delay between generation (secs)

# Note:
# - Generating phase: random selection of reference examples from 900+AIME (1983-2025)
# - Assessment phase: qualitative comparison with the IAME 2025 theme
# - Source of data set: Math-ai/aime25 (JSONL format)
```

**Example of output**:

```
================================================================================
🚀 AIMEData generation and assessment of complete processes
================================================================================

Configure Information:
  - Number of topics generated: 30
  - APIDelay: 3.0sec/Topic
  - Generate reference data: TianHongZXY/aime-1983-2025(900+I'm sorry.
  - Reference to the assessment: AIME 2025Real question.

================================================================================
📝 Steps1: GenerateAIMETitle
================================================================================
📚 LoadAIMERealistic Data Set: TianHongZXY/aime-1983-2025
   ✓ Loaded 963 Title of reference

🎯 Start GeneratingAIMETitle
   Number of targets: 30
   Generate Models: gpt-4o
   Delay Settings: 3.0sec/Topic

GenerateAIMETitle:  100%|██████████| 30/30 [01:30<00:00, 3.00s/Topic, Theme=Algebra, Answer=123, Time-consuming=3.0s]

✅ Steps1Done! Generate data in: data_generation/generated_data/aime_generated_20250110_120000.json

🎯 Steps2.1: LLM JudgeEvaluation (vs AIME 2025)

✅ LLM JudgeThe evaluation is complete!
   Average total score: 4.2/5.0
   Pass rate: 85.0%

🏆 Steps2.2: Win RateEvaluation (vs AIME 2025)

✅ Win RateThe evaluation is complete!
   Win Rate: 45.0%

================================================================================
📊 Steps3: Generate synthesis reports
================================================================================

✅ Consolidated report saved: data_generation/evaluation_results/20250110_120000/comprehensive_report.md

================================================================================
🎉 Complete evaluation process complete!
================================================================================

📁 Output File:
   - Generate Data: data_generation/generated_data/aime_generated_20250110_120000.json
   - Catalogue of findings: data_generation/evaluation_results/20250110_120000
   - LLM JudgeReport: data_generation/evaluation_results/20250110_120000/llm_judge/llm_judge_report_20250110_120000.md
   - Win RateReport: data_generation/evaluation_results/20250110_120000/win_rate/win_rate_report_20250110_120000.md
   - Synthesis report: data_generation/evaluation_results/20250110_120000/comprehensive_report.md

💡 Next:
   1. View Synthesis Report: data_generation/evaluation_results/20250110_120000/comprehensive_report.md
   2. Run manual authentication: python data_generation/human_verification_ui.py data_generation/generated_data/aime_generated_20250110_120000.json
```

### 12.4.8 Synthesis assessment reports

The system automatically generates integrated assessment reports that summarize all assessment results. The following are examples:

```markdown
# Synthesis report on data generation and assessment in AIME

#1. Basic information

- <strong>Generate Time</strong>: 2025-01-10 12:00:00
- <strong>Number of topics generated</strong>: 30
- <strong>ReferencesAIMEYear</strong>: 2025

## 2. Statistics for data generation

## Theme distribution

| Theme | Number | Percentage |
|------|------|------|
| Algebra | 10 | 33.3% |
| Geometry | 8 | 26.7% |
| Numerical | 7 | 23.3% |
| Group | 3 | 10.0% |
| Probability | 2 | 6.7% |

##3 LLM Judge assessment

## Overall rating

- <strong>Average total score</strong>: 4.2/5.0
- <strong>Pass rate</strong>: 85.0% (≥3.5min)
- <strong>Excellent.</strong>: 40.0% (≥4.5min)

## Rating the dimensions

| Dimensions | Average score | Rating |
|------|--------|------|
| Correctness | 4.3/5.0 | Good. ⭐⭐⭐⭐ |
| Clarity | 4.1/5.0 | Good. ⭐⭐⭐⭐ |
| Difficulty Match | 4.0/5.0 | Good. ⭐⭐⭐⭐ |
| Integrity | 4.4/5.0 | Good. ⭐⭐⭐⭐ |

##4. Win Rate Assessment

## Winning statistics #

| Indicators | Value | Percentage |
|------|------|--------|
| Generate data wins | 9Numbers | 45.0% |
| AIMEIt's the real thing. | 8Numbers | 40.0% |
| Draw | 3Numbers | 15.0% |

<strong>Win Rate</strong>: 45.0%

✅ <strong>Good.</strong>: Generating data quality close to reference data (gaps)<10%).

#5. Consolidated conclusions

Based onLLM JudgeandWin RateResults of two assessment methods:

1. <strong>LLM JudgeEvaluation</strong>: The average quality of the data generated is <strong>4.2/5.0</strong>
2. <strong>Win RateEvaluation</strong>: Generate data relative toAIME 2025The odds of winning the real question. <strong>45.0%</strong>

✅ <strong>Conclusions</strong>: Generate data quality<strong>Excellent.</strong>,Reaching or exceedingAIMEThe true level. It can be used for practical applications.

#6. Suggested improvements

- ✅ Continue current generation strategy
- ✅ Increased generation could be considered
- ✅ Recommended manual validation to ensure quality

## 7. Next steps

1. <strong>Manual Authentication</strong>: Run `python data_generation/human_verification_ui.py <data_path>` Manual validation
2. <strong>View detailed results</strong>:
   - LLM JudgeDetailed report
   - Win RateDetailed report
3. <strong>Data use</strong>: If quality is satisfactory, the resulting data can be used for training or testing
```

Based on practical experience, the following are summarized:

In terms of data generation, the appropriate delay time (2-3 seconds) should be used to avoid API speed limits, to enable the inspection point to be saved to avoid interruption losses, to confirm that there are no problems in small batch tests (10 cases) and to generate large quantities of timely quality adjustment tips on a regular basis. In the evaluation strategy, it is recommended to combine LLM Judge with Win Rate, which is used for absolute quality assessment, Win Rate for comparative quality comparisons, manual validation for final quality clearance. In terms of quality standards, LLM Judge is recommended to have an average score of more than 4.0/5.0, Win Rate is 45% (near 50%) and over 80% (near 50%) and manual validation is achieved by over 90%. In the process of iterative optimization, it should be based on the assessment of the adjustment of the hints, analysis of common problems with low-score topics, reference to the advantages of high-score topics, and continuous improvement of the production strategy.

Through this section, we have learned how to use the HelloAgents framework for data generation quality assessments, including the LLM Judge assessment, Win Late assessment and manual validation. This complete assessment system ensures the quality of data generated and provides reliable data support for training and testing of the AI system.

For the LLM Judge and Win Rate assessments, HalloAgents also perform tool integration and provide complete illustrative codes. If you are interested in the details of the practical realization of these two assessment methods, you can also refer to the example code.




## 12.5 Summary of this chapter

In this chapter, we have a complete performance assessment system for the HelloAgents framework. Let's review the core of what we have learned:

<strong>(1) Overview of the evaluation system</strong>

We have a three-tiered assessment system that fully covers the different dimensions of the capabilities of agents. First, the tool call capability assessment (BFCL), which focuses on assessing the accuracy of agent calls, includes four categories: simple, multipliple, parallel, irrelevance, accurate assessment using AST matching techniques. Second, the generic competency assessment (GAIA), which assesses the complex problem resolution capabilities of agents, with a total of 366 real world problems, focusing on multi-step reasoning, tool use, document processing, etc., data generation quality assessment (AIME), assessment of LLM data quality, use of LLM Judge and Win Rate methods to support manual validation and synthesis of data generation, and ensure that data generation meets the quality standards of reference data.

<strong>(2) Core technical elements</strong>

The first is modular design, with assessment systems using three layers: Data Layer (Dataset responsible for data loading and management), Assessment Layer (Evaluator responsible for the implementation of the assessment process) and Indicator Layer (Metrics responsible for the calculation of various assessment indicators). The second is tool-encaping, with all evaluation features encapsulated as multiple data, such as text questions, attachment documents and photographic input. Fifth is LLM Judice Assessment, using LLLM as the assessment committee to assess data quality, to provide multiple dimensions (correctity, clarity, difficulty, integrity), automated assessment processes, detailed assessment reports, and to support self-defined dimensional and standard data. The sixth is Win RATE Assessment, which is more comparable to data, which is used to generate data, which is used to produce data, and which is used to generate data, which is used to produce data, which is more than 50%.

<strong>(3) Extension orientation</strong>

The assessment system based on this chapter allows for expansion in four directions. The first is to add a new assessment baseline, which can refer to the BFCL and GAIA achievement model, to achieve the Datset, Evaluator, Metrics components, and to bind them into Tool for use. The second is to define the assessment indicators, add a new indicator calculation method to the Metrics category, and design the indicators according to the specific application scene. The third is to integrate into the CI/CD process, to automatically run the assessment when codes are submitted, to set performance thresholds to prevent degradation, to generate and archive assessment reports. The fourth is to expand the data generation assessment, to support more data types (codes, dialogues, documents, etc.), to add more assessment dimensions (innovation, diversity, etc.) and to integrate more reference data sets to support the multi-model comparison assessment.

<strong>Congratulations on your chapter 12 studies!</strong> 🎉

Assessment is an important element in the development of intelligence, which allows us to:

- Objective measurement of intelligence capabilities
- Discovery and rehabilitation problems
- Continuous system improvements

In the next chapter, we will explore how the HelloAgents framework can be applied to practical projects.

<strong>Keep up the good work!</strong> 💪

## Exercises

> <strong>Hint</strong>Some of the exercises do not have standard answers, and the focus is on developing a comprehensive understanding and practical capacity of learners to assess the performance of agents.

1. This chapter presents a number of assessment benchmarks for agents.

   - 12.1.2 In section 12.CL, GAIA, AgentBench, etc., the assessment benchmarks are presented. Compare BFCL and GAIA: What are the core competencies of the agents? Why is BFCL using AST matching algorithms, and GAIA using accurate matching (Quasi Exact Match)? What are the advantages and disadvantages of each assessment method?
   - Let's say you're building one."Smart customer service system"The following competencies need to be assessed: (1) understand the accuracy of the user's intentions; (2) call backstage API correctness; (3) be friendly and professional; and (4) be good at dealing with anomalies. Please select or design appropriate assessment indicators and methods for each competency.
   - In section 12.1 it is mentioned that agent assessment faces"Output Uncertainty", "Diversity of assessment criteria", "The assessment costs are high"Three main challenges. Please propose specific solutions for each challenge and analyse the feasibility and limitations of the programme.

2. The BFCL (Berkeley function calling Leaderboard) is an important benchmark for assessing the utility's ability to mobilize. On the basis of the content of section 12.2, please think in depth:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - In the AST matching algorithm in section 12.2.3, we judge whether the function is called correctly by comparing abstract syntax trees. Please analyse: Why is AST matching more appropriate than simple string matching? Under what circumstances can AST matching lead to miscalculation (false positive or false negative)? How can AST matching algorithms be improved to improve accuracy?
   - The BFCL data set contains four categories: simple, multipliple, parallel, irrelevance. Please design 2-3 new test samples for each category, requiring that intelligents be able to test the boundaries under that category or be prone to errors.
   - Please expand the BFCL assessor by adding the following functions based on the code in section 12.2.4: (1) to support the execution order of the evaluation tool call (for multiple instruments with a dependency relationship); (2) to assess the efficiency of the tool call (e.g., if the minimum number of calls is used); and (3) to generate detailed error analysis (e.g., which types of errors are most common).

3. GAIA (General AI Asistants) assesses the combined capabilities of agents. Based on section 12.3, please complete the following extended practices:

   > <strong>Hint</strong>: It's a hands-on practical issue that suggests practicality

   - 12.3.2 The three difficulty levels of GAIA (Level 1/2/3) are described in section 12.3.2. Please analyse: What are the differences between the three levels in terms of the complexity of the task, the competencies required, the evaluation criteria? What type of task should be included if Level 4 (excessively difficult) is to be designed?
   - GAIA Usage"Accurate Matching"Algorithms to assess the correctness of the answer. Analyse: How does this approach address the diversity of the answer(s) (e.g."42", "Forty-two.", "42.0"Should all be considered right? In what circumstances is it probably not enough to match precisely? Please design a more intelligent answer matching algorithm that can handle semantic equivalents.
   - Please achieve one based on the code of section 12.3.4"Custom GAIA Assessment Set": Select a specific field (e.g. medical, legal, financial), design 10 real-world questions and complete assessment processes. Questions are required to cover different levels of difficulty and provide standard answers and rating criteria.

4. LLM Judge is an emerging method of assessment using a large-language model. Based on the content of section 12.4, please provide an in-depth analysis of:

   - In section 12.4.2, we use GPT-4 as a judge to assess the quality of answers to agents. Please analyse: What are the advantages of LLM Judge over traditional rule matching or indicator calculation? What are its potential biases or limitations (e.g. preferences for certain response styles, sensitivity to length)?
   - LLM Judge ' s rating criteria are designed to be critical. Please design detailed rating criteria (including rating dimensions, weights, examples) for the following three different assessment scenarios: (1) code generation quality assessment; (2) creative writing quality assessment; and (3) technical document quality assessment.
   - As mentioned in section 12.4.3, multiple LLM Judge may be used"The jury."Type assessment. Please design one"Multi-appraisal evaluation system": How can the ratings of the judges be aggregated using 3-5 different LLMs (e.g. GPT-4, Claude, Qwen) as judges? How can differences between the judges be addressed? How can abnormal ratings be detected and filtered?

5. There are many aspects to the application of smart assessments.

   - In actual projects, assessments are often required"Assessment of costs"and"Quality of assessment"trade-offs. Please design one."Layer assessment strategy"(1) Rapid assessment (low cost, for day-to-day development iterative); (2) standard assessment (medium cost, for pre-version); (3) comprehensive assessment (high cost, for major updating or external publication). What assessment projects should be included at each level? How should assessment processes be designed?
   - The performance of an agent may change over time (e.g. depend on external API changes, changes in user needs)."Ongoing assessment system"• The ability to conduct periodic automated assessments, monitor changes in the performance of agents and report to the police in a timely manner when performance declines. What components should be included in the system? How should rules for alarms be designed?
   - The results need to be presented in a clear way to different audiences (e.g. developers, product managers, users)."Assessment report generation system"_: reports can be generated in varying degrees of detail, depending on the type of audience. What technical details should be included in the developer's report? What operational indicators should product manager's report highlight? How should user reports be simplified and visualized?

## References

[1] Patil, S. G., Zhang, T., Wang, X., & Gonzalez, J. E. (2023). Gorilla: Large Language Model Connected with Massive APIs. arXiv preprint arXiv:2305.15334.

[2] Qin, Y., Liang, S., Ye, Y., Zhu, K., Yan, L., Lu, Y., ... & Sun, M. (2023). ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs. arXiv preprint arXiv:2307.16789.

[3] Li, M., Zhao, Y., Yu, B., Song, F., Li, H., Yu, H., ... & Li, Y. (2023). Api-bank: A comprehensive benchmark for tool-augmented llms. arXiv preprint arXiv:2304.08244.

[4] Mialon, G., Dessì, R., Lomeli, M., Nalmpantis, C., Pasunuru, R., Raileanu, R., ... & Scialom, T. (2023). GAIA: a benchmark for General AI Assistants. arXiv preprint arXiv:2311.12983.

[5] Liu, X., Yu, H., Zhang, H., Xu, Y., Lei, X., Lai, H., ... & Zhang, D. (2023). AgentBench: Evaluating LLMs as Agents. arXiv preprint arXiv:2308.03688.

[6] Zhou, S., Xu, F. F., Zhu, H., Zhou, X., Lo, R., Sridhar, A., ... & Neubig, G. (2023). WebArena: A Realistic Web Environment for Building Autonomous Agents. arXiv preprint arXiv:2307.13854.

[7] Chan, C. M., Chen, W., Su, Y., Yu, J., Xue, W., Zhang, S., ... & Liu, Z. (2023). ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate. arXiv preprint arXiv:2308.07201.

[8] Zhou, X., Zhu, H., Mathur, L., Zhang, R., Yu, H., Qi, Z., ... & Neubig, G. (2023). SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents. arXiv preprint arXiv:2310.11667.

[9] Mathematical Association of America. (2024). American Invitational Mathematics Examination (AIME). Retrieved from https://www.maa.org/math-competitions/invitational-competitions/aime
