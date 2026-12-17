<!-- derived-from: 01_%E7%90%86%E8%AE%BA%E7%AF%87/01_%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md -->

# What is an AI agent?

[English course](../README.md) · [Chinese lesson](../../01_%E7%90%86%E8%AE%BA%E7%AF%87/01_%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md)

A chatbot can describe how to find a train. An agent with a schedule tool can look up departures. The tool result gives us a way to check its answer.

**Discuss**  Which part of the reply needs a live lookup?

---

Imagine you ask for a day trip. The agent needs a goal, a way to check local conditions and a way to report what it finds. Follow the arrows in the figure.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-0.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.1 An agent observes its environment, acts and checks the result.</p>
</div>

## How does an agent work?

Think about a delivery robot. Its **environment** includes the road, people and traffic lights. Its **sensors** report what is nearby. Its **actuators**, such as motors, let it move or stop. **Autonomy** means it can choose a next step within its rules.

A software agent follows a similar loop. It reads a request, calls an allowed tool and checks the result. If a route is blocked, it can look for another route. When it reaches the goal or needs help, it stops.


### 1.1.1 Traditional agents

Current<strong>Large Language Model (Large Language Model, LLM)</strong>Before the hot tide, the artificial intelligence pioneers had explored and constructed the concept of "smart" for decades. These are the paradigms that we now call "traditional intelligence," not a single static concept, but rather a clear evolution from simple to complex, from reactive to active learning.

The starting point for this evolution is the simplest structure.<strong>Reflecting agent (Simple ReflexAgent)</strong>. Their decision-making core consists of the "condition-action" rule, clearly designed by the engineer, as shown in Figure 1.2. This is the case with the classic thermostat: if the sensor senses a room temperature above the given value, the cooling system is activated.

This intelligence is entirely dependent on current sensory input, without memory or prediction. It is like a digital instinct, reliable and efficient, but therefore unable to cope with complex tasks that require understanding the context. Its limitations raise a key question: What do intelligence do if the state of the environment is not sufficient to provide the full basis for decision-making?

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-1.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.2 Logical chart of decision-making by simple reflector intelligence</p>
</div>

To answer that question, researchers introduced the concept of "state" and developed it.<strong>Model-based reflector intelligence (Model-Based ReflexAgent)</strong>. This kind of intelligence has an internal one.<strong>World Model</strong>For example, an auto-driving car that runs in a tunnel, even if the camera is temporarily undetected in front of the vehicle, will maintain its internal model for judging its existence, speed, and estimated location. This internal model gives the intelligent a primary "memory" that allows them to make their decisions no longer based on instant perception, but on a more coherent and complete world.

However, it is not enough to understand the world, and agents need to have clear goals. This contributes to this.<strong>Target-based agents (Goal-BasedAgent)</strong>Unlike the first two, its behavior is no longer passive reaction to the environment, but proactive and predictable choice of actions that can lead to a particular future. The question that such intelligents need to answer is, "What do I have to do to achieve this?" The classic example is the GPS navigation system: your goal is to reach the company, where agents plan for the best path by searching algorithms (such as A* algorithms). The core capabilities of such intelligents are reflected in the consideration and planning of the future.

To go further, the real world's goals are often not the same. We want not only to get to the company, but also the shortest time, the least fuel-efficient journey, and to avoid congestion.<strong>Utility-Based Intelligence</strong>And then it comes up. It gives every possible state of the world a useful value, a value that represents satisfaction. The core goal of intelligence is no longer simply to achieve a particular state, but to maximize the desired effect. It needs to answer a more complex question: "What behaviour brings me the most satisfactory result? " This architecture enables intelligents to learn to balance conflicting goals and to bring their decisions closer to human rational choices.

So, the core decision-making logic of the intelligent that we are discussing, whether rules, models, or utility functions, is still dependent on the a priori knowledge of human designers. What if the intelligent are able to learn independently, not by default, by interacting with the environment?

Here it is.<strong>Learning Intelligence (Learning Agent)</strong>♪ The core idea, and ♪<strong>Enhanced Learning (Reinforcement Learning, RL)</strong>A learning intelligence contains a performance component (i.e., the types of intelligence that we discussed earlier) and a learning component. Learning elements constantly modify the decision-making strategy for performance components by observing the results of their actions in the environment.

Imagine an AI that learns to play chess. It may start with a random fall, and when it finally wins the next game, the system will give it a positive reward. Through a lot of self-playing, learning elements will gradually discover which chess paths are more likely to lead to final victory. AlphaGo Zero is a landmark achievement of this idea.

From simple thermostats, to cars with internal models, to navigation that can chart the course, to decision makers who can weigh the benefits and the disadvantages, to learners who can evolve by experience. This evolutionary path shows the development of traditional artificial intelligence on the path to building machine intelligence. They provide a solid and necessary basis for our understanding today of a more cutting-edge paradigm of intelligence.

### 1.1.2 New paradigms driven by large language models

Here.<strong>GPT(Generative Pre-trained Transformer)</strong>The emergence of large language models is significantly changing the construction methods and abilities of agents. LLM intelligents driven by large language models, whose core decision-making mechanisms differ in nature from traditional ones, thus giving them a whole new set of characteristics.

This shift can be seen clearly in the comparison of the core engines, sources of knowledge, interactions, and so forth, as shown in table 1.1. In short, the ability of traditional agents is derived from the evident programming and knowledge-building of engineers, whose behaviour patterns are defined and border-bound, while LLM agents, through pre-training in big data, have acquired hidden world models and powerful emerging capacities that enable them to respond to complex tasks in a more flexible and common way.

<div align="center">
  <p>Table 1.1 Core comparison of traditional intelligence with LLM driven intelligence</p>
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-2.png" alt="Course illustration" width="90%"/>
</div>

This difference allows LLM agents to deal directly with high-level, vague, context-filled natural language commands. Let's use the example of a "smart travel assistant."

Prior to the appearance of LLM intelligence, planning travel usually means that users need to switch manually between a variety of specialized applications (e.g. weather, maps, booking websites) and that users themselves play the role of information integration and decision-making. A LLM agent can integrate the process. When receiving vague instructions such as "Planning a trip to the door", it works in ways that reflect the following:

- <strong>Planning and reasoning</strong>: The intelligent first breaks this high-level goal into a series of logical sub-tasks, such as:`[Confirming a travel preference.] -> [Query destination information] -> [Development of a draft schedule] -> [Reservation of ticketing accommodation]`. This is an inherent model-driven planning process.
- <strong>Use of tools</strong>In carrying out the planning, the intelligent identifies the information gaps and proactively calls for external tools to fill them. For example, it calls the weather query interface for real-time weather and, based on the information "forecasting rain", tends to recommend indoor activities in subsequent planning.
- <strong>Dynamic Amendments</strong>: During the interactive process, the agents perceive user feedback (e.g. "the hotel exceeds budget") as a new constraint and adjust subsequent actions accordingly, research and recommend options that meet the new requirements.<strong>Check out the weather, schedule, hotel booking.</strong>The process demonstrates its ability to modify its own behaviour according to context dynamics.

In short, we are moving from developing specialized automation tools to building autonomous problem-solving systems. The core is no longer code-writing, it is directing a common "brain" to planning, action and learning.

### 1.1.3 Types of agents

Following the review of the evolution of agents above, this section will classify them from three complementary dimensions.

(1)<strong>Classification based on internal decision-making structures</strong>

The first dimension of the classification is based on the complexity of the internal decision-making structure of an agent, a perspective systematically presented in Artificial Intelligence: A Modern Approach.<sup>[1]</sup>. As mentioned in section 1.1.1, the evolutionary path of traditional intelligence forms itself the most classic classification ladder, which encompasses the simplest of all.<strong>Reaction</strong>agents, to introduce internal models.<strong>Model</strong>agent, more forward-looking.<strong>Objective-based</strong>and<strong>Based on utility</strong>The agent. Besides,<strong>Learning ability</strong>It is a meta-capacity that gives all the above types of capability, enabling them to improve themselves through experience.

(2)<strong>Classification based on time and responsiveness</strong>

In addition to the complexity of the internal architecture, it can be classified from the time dimension of the decision-making process of the intelligent. This perspective focuses on whether the intelligent act immediately after receiving the information, or after careful planning and re-action. This reveals a core trade-off in the design of the intelligent: the pursuit of speed.<strong>Reaction</strong>And the pursuit of the best.<strong>Planning</strong>The balance is shown in figure 1.3.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-3.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.3. agent decision time versus quality</p>
</div>

- <strong>Reactive Intelligences</strong>

Such agents respond to environmental incentives almost instantaneously, with very little delay in decision-making. They usually follow a direct mapping from perception to action, without or with little planning for the future.<strong>Simple Reaction</strong>and<strong>Model-based</strong>All agents belong to this category.

The core advantage is that...<strong>Speed, low cost of computing.</strong>This is critical in a dynamic environment requiring rapid decision-making. For example, vehicle safety airbag systems must react within milliseconds of collision, and any delay can have serious consequences; similarly, high-frequency trading robots must rely on reactive decision-making to capture a short-lived market opportunity.

- <strong>Planted agents (Deliberative Agents)</strong>

In contrast to reactive intelligence, planning (or deliberative) intelligents have complex thinking and planning before they act. They do not react immediately to perception, but use their internal world models to systematically explore future possibilities and assess the consequences of different action sequences with a view to finding the best path to achieving their goals.<strong>Objective-based</strong>and<strong>Based on utility</strong>And the agents are typical planning agents.

Instead of looking at the immediate steps, he will anticipate the possible responses of his opponent and chart a few, if not ten, steps forward. This deliberate ability enables him to deal with complex tasks that require a long-term perspective, such as a business plan or a long-distance trip. Their strength lies in the strategic and far-sighted nature of decision-making. Yet, the other side of this advantage is the high time and costing. In a rapidly changing environment, when planning intelligence is thinking about it, the best time to act may well have passed.

- <strong>Mixed agents (Hybrid Agents)</strong>

The complex tasks of the real world often require both immediate responses and long-term planning. For example, the smart travel assistants we mentioned earlier need to be able to adjust the recommendations (reactive) based on immediate feedback from users (e.g., "the hotel is too expensive") and to plan a full travel programme (planning) for several days.

A classic hybrid structure is a stratification: the bottom is a rapid response module, dealing with emergencies and basic actions; the top is a careful planning module, which sets long-term goals. The modern LLM agent, however, shows a more flexible hybrid model. They usually operate in a "think-action-observation" cycle, so they conceivably integrate two models:

- <strong>Planning</strong> LLM analyses the current situation and plans the next logical course of action. This is a review process.
- <strong>Response & Observing</strong> : At the "action" and "observation" stages, intelligence interacts with external tools or environments and obtains immediate feedback. This is a response process.

In this way, agents break down an ambitious task that requires long-term planning into a series of micro-cycles of "planning-responses." This allows them both to be flexible in responding to immediate changes in the environment and to achieve complex long-term goals through coherent steps.

<strong>(3) Classification based on knowledge expression</strong>

This is a more fundamental dimension of classification, which explores the form of knowledge that agents use to make decisions, and what their "thinks" are in. The problem is at the heart of a debate that has lasted for more than half a century in the realm of artificial intelligence, and shapes two distinct AI cultures.

- <strong>Symbolic AI</strong>

Symbolism, often referred to as traditional artificial intelligence, is based on the belief that intelligence stems from the logical operation of symbols. The symbol here is a human-readable entity (e.g. words, concepts), which follows strict logical rules, as shown in figure 1.4 on the left. It is like a seamless librarian who has organized the world's knowledge into a clear repository of rules and a knowledge map.

Its main advantages lie in transparency and interpretability. Because its decision-making process can be traced back to its full potential, which is crucial in areas of high risk such as finance, health care, etc. Its "Achilles" is, however, fragile: it relies on a well-developed system of rules, but in a world of vague and exceptional realities, any new situation that is not covered can lead to systemic failure, which is called a "knowledge acquisition bottleneck".

- <strong>Sub-symbolic AI</strong>

Subsignedism, or connectivityism, provides a very different picture. Here, knowledge is not a dominant rule, but is hidden in a complex network of large numbers of neurons, a statistical model learned from big data. Neural networks and in-depth learning represent it.

As shown in the middle of figure 1.4, if symbolism AI is a librarian, sub symbolism AI is like a child in a dental language. He does not know cats by learning the rule that "cats have four legs, hairy hairs, barks," but, after looking at thousands of pictures of cats, the nervous network in the brain can recognize the visual pattern of the concept of "cats." The strength of this approach lies in its pattern recognition capacity and its stasis of noise data. It can easily handle unstructured data such as images, sound, and so on, which seems to be an extremely difficult task for AI.

However, this powerful intuitive ability is accompanied by opacity. Sub-signalism is often seen as a system that is not transparent.<strong>Black Box (Black Box)</strong>It can identify the cat in the picture at an alarming rate of accuracy, but if you ask it, "Why do you think it is a cat?" it may not be able to give a logical explanation. Moreover, it underperforms a purely logical task of reasoning, sometimes creating a seemingly reasonable but factual error.

- <strong>Neuro-Symbolic AI</strong>

For a long time, symbolism and subsymmetricism have developed as parallel lines. To overcome the limitations of these two paradigms, a "big reconciliation" concept has emerged, namely, neurosymmetric AI, also known as neurosymmetry. Its goal is to integrate the advantages of the two paradigms, creating a hybrid intelligence that can learn from data like a nervous network and reason as a symbol system. It seeks to bridge the gap between perception and perception, intuition and reason.<sup>[2]</sup>, as shown in figure 1.4:

- <strong>System 1</strong>It's a fast, intuitive, parallel mode of thinking, similar to sub-intellectual AI's powerful mode of recognition.
- <strong>System 2</strong>It is a slow, structured and logical process of careful thinking, just like symbolism AI.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-4.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.4 Model knowledge table on symbolism, sub-indicativeism and neural symbolism</p>
</div>

The intelligence of human beings is derived from the synergy of the two systems. Likewise, a truly good AI needs both. A large-language model-driven intelligence is an excellent example of neuronymicism. Its inner core is a vast neural network that enables model recognition and language generation. However, when it works, it generates a series of structured intermediate steps, such as ideas, plans or API calls, which are clear, operational symbols. In this way, it achieves a preliminary integration of perception and cognition, intuition and reason.



## 1.2 How the parts work together

### 1.2.1 Definition of the mission environment

To understand the operation of a agent, we have to understand where it is.<strong>Mission environment</strong>. In the area of artificial intelligence, usually used<strong>PEAS Model</strong>To describe exactly a mission environment, i.e. to analyse it.<strong>Performance, Environment, Executors and Sensors</strong> Take the example of the smart travel assistant mentioned above, the following table 1.2 shows how the PEAS model is used to regulate the environment in which it operates.

<div align="center">
  <p>Table 1.2 PEAS Description of Smart Travel Assistant</p>
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-6.png" alt="Course illustration" width="90%"/>
</div>


In practice, the digital environment in which LLM intelligents are located presents a number of complex characteristics that directly affect the design of the intelligent.

First of all, the environment is usually...<strong>Partially observable</strong>. For example, the travel assistant cannot get all real-time seating information from all the airlines once in a flight search. It can only see part of the API return data by calling the flight booking, which requires agents to have the ability to remember (remember the route already checked) and explore (tries different dates of searching).

Second, the results of the operation are not always certain. Depending on the predictability of the results, the environment can be divided into<strong>Determination</strong>and<strong>Random</strong>The travel assistant's mission environment is typical of random environments. When it searchs for fares, the prices of tickets and the number of extra tickets returned by two adjacent calls may vary, requiring intelligence to have the ability to handle uncertainty, monitor change and make timely decisions.

In addition, there may be other actors in the environment, resulting in<strong>Multi-Agent</strong> Environment. For travel assistants, booking behaviour by other users, other automated scripts, and even the Division's dynamic pricing system, are other "agents" in the environment. Their actions (e.g., booking the last special ticket) directly change the state of the travel assistant's environment, which places higher demands on the rapid response and strategy choices of the agents.

And finally, almost all of the missions are in the middle of the day.<strong>Sequence</strong>and<strong>Dynamics</strong>"Sequencing" means that current actions affect the future; "dynamic" means that the environment itself may change in the decision-making of a agent. This requires that the "sensor-think-action-observation" cycle of an agent must be able to adapt quickly and flexibly to a changing world.

### 1.2.2 Mechanisms for operation of agents

After defining the mission environment in which an intelligent person lives, we explore the operational mechanisms of its core. The intelligent is not a one-time task, but rather an interactive process with the environment through a continuous cycle, which is known as the core mechanism. <strong>Smart Loop</strong>. As shown in figure 1.5, the cycle describes the dynamic interactions between agents and the environment and forms the basis for their autonomous behaviour.

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-5.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.5 Basic cycles of intelligent interactions with the environment</p>
</div>

This cycle consists mainly of the following interrelated phases:

1. <strong>Perception</strong>: This is the starting point of the cycle. agents receive input information from the environment through their sensors (e.g. API listening ports, user input interfaces).<strong>Observation</strong>This could be either an initial instruction from the user or feedback on changes in the state of the environment resulting from the previous action.
2. <strong>Think</strong>This is usually an internal reasoning process driven by a large-language model for LLM intelligence. As the graph shows, the "thinking" phase can be further broken down into two key elements:
   - <strong>Planning</strong>: agents update the understanding of the mission and the environment based on current observations and their internal memory, and develop or adjust an action plan. This may involve decomposing complex objectives into a more specific set of sub-tasks.
   - <strong>Tool Selection (Tool Security)</strong>: Under the current plan, the agents select the tools that are best suited to implement the next step from the reservoirs available to them and determine the specific parameters needed to access the tool.
3. <strong>Action</strong>Once the decision has been made, the intelligent implements specific actions through its implementers. This is usually manifested in the call for a selected tool (e.g. code interpreter, search engine API), which influences the environment with the intention of changing the state of the environment.

Action is not the end of the cycle. The actions of agents cause<strong>Environment</strong> It's...<strong>State Change</strong>And then the environment becomes a new one.<strong>Observation</strong> This new observation will be captured in the next cycle by the sensory system of the agent, which will form a continuous "sensitization-think-action-observation" closed loop. It is by repeating this cycle that the agent will gradually advance the mission from its initial state to its target state.

### 1.2.3 Awareness and action of agents

In engineering practice, in order for LLM to drive this cycle effectively, we need a clear set of things.<strong>Interaction Protocol</strong> To regulate information exchange between them and the environment.

Within the framework of many modern intelligents, this agreement is reflected in a structured definition of each output of an agent. The output of an agent is no longer a single natural language response, but a text that follows a particular format, which clearly demonstrates its internal reasoning and final decision-making.

This structure usually consists of two core components:

- <strong>Thought</strong>This is a "showshot" of the internal decision-making of an agent. It describes how it analyses the current situation in natural languages, reviews the observations of the previous step, undertakes self-reflection and decomposes the problem, and ultimately plans the next concrete action.
- <strong>Action</strong>: This is a thinking-based, decision-making operation for the environment, usually in the form of a function call.

For example, an agent planning travel may generate the following formatted outputs:

```Bash
Thought: Users want to know the weather in Beijing. I need to call the weather query.
Action: get_weather("Beijing")
```

Here.`Action`Fields form instructions to the outside world. An external one.<strong>Parser (Parser)</strong> We'll capture this command and call it.`get_weather`function.

After the operation is carried out, the environment returns to a result.`get_weather`The function may return a JSON object that contains detailed weather data. However, the original machine-readable data (e.g. JSON) usually contain LLM redundant information that does not require attention and the format does not correspond to its natural language handling habits.

Thus, an important function of the sensor system is to act as a sensor: to process the original output and encapsulate it into a simple, clear natural language text, i.e. observation.

```Bash
Observation: The weather in Beijing is clear. Temperature.25C-Category, Breeze.
```

This part.`Observation`Text will be fed back to the agent as the main input for the next cycle for a new round`Thought`and`Action`.

In conclusion, through this rigorous cycle of thought, action, and operation, LLM intelligents have been able to effectively combine internal linguistic reasoning with the real information and tool-operability of the external environment.

## 1.3 Build your first agent

In the preceding subsections, we learned the mission environment of the intelligent, the core operating mechanisms, and... `Thought-Action-Observation` Interactive paradigms. While theoretical knowledge is important, the best way to learn is to do it hand-in-hand. In this section, we will lead you to a few lines of simple Python code to build a working smart travel assistant from scratch. This process will follow the theoretical cycle we have just learned, so that you can visualize how an agent is "thinking" and interacting with external "tools". Let's start.

In this case, our goal is to build a smart travel assistant who can handle step-by-step tasks."Please check the weather in Beijing today and then recommend a suitable tourist destination."In order to do this, the agent must demonstrate a clear logical planning capability. It needs to call the weather query tool first, and use the observations obtained as a basis for the next step. In the next cycle, it then calls the point-recommended tool and makes a final recommendation.

### 1.3.1 Preparatory work

To access the network API from the Python program, we need an HTTP library.`requests`It is the most popular and easy-to-use option in the Python community.`tavily-python`A strong AI search API client to get real-time web search results, can[Network of officials](https://www.tavily.com/)Get API after registration.`openai`OpenAI officially provides Python SDK for large language model services such as GPT. Please install them by the following command:

```bash
pip install requests tavily-python openai
```

(1) Directive template

The key to driving real LLM is<strong>Prompt Engineering</strong>. We need to design a "command template" that tells LLM what role it should play, what tools it should have, and how it can be formatted for thinking and action. It's our agent's "notice book" that will be used as a tool to help shape the process.`system_prompt`Pass it to LLM.

```
AGENT_SYSTEM_PROMPT = """
You're a smart travel assistant. Your job is to analyze user requests and solve problems one by one with the tools available.

# Available tools:
- `get_weather(city: str)`: Query for real-time weather in a given city.
- `get_attraction(city: str, weather: str)`: Recommended tourist attractions based on urban and weather searches.

# Output format requirements:
You have to follow the following format for each response, including a pair.ThoughtandAction:

Thought: [Your thinking and your next plan.]
Action: [The specific actions you're about to implement.]

ActionThe format must be either:
1. Caller:function_name(arg_name="arg_value")
2. End of mission:Finish[Final answer.]

# Important tip:
- Only one pair at a time.Thought-Action
- ActionIt has to be in the same line. Don't change the line.
- When sufficient information is collected to answer user questions, it must be used Action: Finish[Final answer.] Format End

Please, let's go!
"""
```

(2) Tool 1: Query for real weather

We'll use the free weather query service. `wttr.in`, it returns the selected city's weather data in JSON format. The following is the code for achieving the tool:

```python
import requests

def get_weather(city: str) -> str:
    """
    By Call wttr.in API Ask for real weather information.
    """
    # API Endpoint, we request data in JSON format.
    url = f"https://wttr.in/{city}?format=j1"

    try:
        # Launch Network Request
        response = requests.get(url)
        # Check if the response status code is 200 (successful)
        response.raise_for_status()
        # Parsing returned JSON data
        data = response.json()

        # Extract from current weather conditions
        current_condition = data['current_condition'][0]
        weather_desc = current_condition['weatherDesc'][0]['value']
        temp_c = current_condition['temp_C']

        # Formatting to natural language return
        return f"{city}Current weather:{weather_desc}Temperature{temp_c}degrees Celsius"

    except requests.exceptions.RequestException as e:
        # Process network error
        return f"Error: Network problems encountered while searching for weather - {e}"
    except (KeyError, IndexError) as e:
        # Processing data parsing error
        return f"Error: Failed to decipher weather data, possibly the city name is invalid - {e}"
```

(3) Tool 2: Search and recommend tourist attractions

We'll define a new tool. `get_attraction`It will search for suitable sites on the Internet, depending on urban and weather conditions:

```python
import os
from tavily import TavilyClient

def get_attraction(city: str, weather: str) -> str:
    """
    By city and weather, useTavily Search APISearch and return the optimised site recommendation.
    """
    # 1. Reading API keys from environmental variables
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return "Error: No TAVILY_API_KEY environment variable configured."

    # 2. Initialization of the Tavily client
    tavily = TavilyClient(api_key=api_key)

    # 3. Constructing an accurate query
    query = f"'{city}Yes.{weather}'The most worthwhile tourist attractions in the weather, and the reasons for it."

    try:
        # 4. Call API, include_answer=True returns a comprehensive response
        response = tavily.search(query=query, search_depth="basic", include_answer=True)

        # 5. The results of Tawily ' s return are clean enough to be used directly.
        # response['answer'] It's a summary answer based on all the results of the search.
        if response.get("answer"):
            return response["answer"]

        # If no comprehensive answer is available, format the original result
        formatted_results = []
        for result in response.get("results", []):
            formatted_results.append(f"- {result['title']}: {result['content']}")

        if not formatted_results:
             return "I'm sorry, I didn't find the relevant tourist attractions."

        return "According to the search, the following information was found for you:\n" + "\n".join(formatted_results)

    except Exception as e:
        return f"Error: A problem occurred while performing the Tavily search - {e}"
```

Finally, we put all the utility functions in a dictionary for the main loop call:

```python
# Put all utility functions into a dictionary to facilitate subsequent calls
available_tools = {
    "get_weather": get_weather,
    "get_attraction": get_attraction,
}
```



### 1.3.2 Access to large language models

Currently, many LLM service providers (including OpenAI, Azure, and many open-source model service frameworks such as Ollama, vLLM, etc.) are following interfaces similar to OpenAI API. This standardization is extremely convenient for developers. agents have their own decision-making capabilities from LLM. We will achieve a common client. `OpenAICompatibleClient`, it connects to any LLM service that is compatible with OpenAI interface specifications.

```python
from openai import OpenAI

class OpenAICompatibleClient:
    """
    One for calling any compatibilityOpenAIInterface.LLMService client.
    """
    def __init__(self, model: str, api_key: str, base_url: str):
        self.model = model
        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def generate(self, prompt: str, system_prompt: str) -> str:
        """Call LLM API to generate a response."""
        print("Calling Big Language Model...")
        try:
            messages = [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': prompt}
            ]
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=False
            )
            answer = response.choices[0].message.content
            print("Large-language models responded successfully.")
            return answer
        except Exception as e:
            print(f"An error occurred calling LLM API: {e}")
            return "Error: Error calling Language Model Service."
```

To be practical, you need to provide three messages:`API_KEY`, `BASE_URL` and `MODEL_ID`, the value depends on the service provider you use (e. g. OpenAI official, Azure or Ollama local model) and if there is no access for the time being, reference is made [Environmental Configuration](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra07-%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE.md).

### 1.3.3 Implementation of the cycle of action

The main cycle below will integrate all components and make decisions via the formatted Prompt driver LLM.

```python
import re

# --- 1. Configure LLM client ---
# Please replace this with the corresponding vouchers and addresses according to the services you use.
API_KEY = "YOUR_API_KEY"
BASE_URL = "YOUR_BASE_URL"
MODEL_ID = "YOUR_MODEL_ID"
TAVILY_API_KEY="YOUR_Tavily_KEY"
os.environ['TAVILY_API_KEY'] = "YOUR_TAVILY_API_KEY"

llm = OpenAICompatibleClient(
    model=MODEL_ID,
    api_key=API_KEY,
    base_url=BASE_URL
)

# 2. Initialization ---
user_prompt = "Please check the weather in Beijing today and then recommend a suitable tourist destination."
prompt_history = [f"User request: {user_prompt}"]

print(f"User input: {user_prompt}\n" + "="*40)

# --- 3. Run the main cycle ---
for i in range(5): # Set maximum cycle times
    print(f"--- Cycle {i+1} ---\n")

    # 3.1. Build Prompt
    full_prompt = "\n".join(prompt_history)

    # 3.2. Calling LLM for reflection
    llm_output = llm.generate(full_prompt, system_prompt=AGENT_SYSTEM_PROMPT)
    # Models may export extra Thugt-Action, need to be cut
    match = re.search(r'(Thought:.*?Action:.*?)(?=\n\s*(?:Thought:|Action:|Observation:)|\Z)', llm_output, re.DOTALL)
    if match:
        truncated = match.group(1).strip()
        if truncated != llm_output.strip():
            llm_output = truncated
            print("Thought-action cut-off")
    print(f"Model output:\n{llm_output}\n")
    prompt_history.append(llm_output)

    # 3.3. Analysis and implementation of actions
    action_match = re.search(r"Action: (.*)", llm_output, re.DOTALL)
    if not action_match:
        observation = "Error: Could not parse to the Action field. Please ensure that your response strictly follows the format of 'Thought:...action:'."
        observation_str = f"Observation: {observation}"
        print(f"{observation_str}\n" + "="*40)
        prompt_history.append(observation_str)
        continue
    action_str = action_match.group(1).strip()

    if action_str.startswith("Finish"):
        final_answer = re.match(r"Finish\[(.*)\]", action_str).group(1)
        print(f"Mission accomplished, final answer: {final_answer}")
        break

    tool_name = re.search(r"(\w+)\(", action_str).group(1)
    args_str = re.search(r"\((.*)\)", action_str).group(1)
    kwargs = dict(re.findall(r'(\w+)="([^"]*)"', args_str))

    if tool_name in available_tools:
        observation = available_tools[tool_name](%2A%2Akwargs)
    else:
        observation = f"Error: Undefined Tools '{tool_name}'"

    # 3.4. Recording of observations
    observation_str = f"Observation: {observation}"
    print(f"{observation_str}\n" + "="*40)
    prompt_history.append(observation_str)
```

Through these steps, we have built a complete, real LLM-driven intelligence. The core of this is a combination of "tools" and "tip projects," which is the essence of the design of the current mainstream agent framework (LangChain, LlamaIndex, etc.).

### 1.3.4 Operational case analysis

The following output presents a complete picture of a successful agent implementation process. By analysing this three-round cycle, we can see clearly the core ability of smart people to solve problems.

```bash
User Input: Please check the weather in Beijing today and then recommend a suitable tourist destination.
========================================
--- Loop 1 ---

Calling Big Language Model...
Large-language models responded successfully.
Model Output:
Thought: The weather situation in Beijing today needs to be captured first, followed by the recommendations of tourist attractions based on weather conditions.
Action: get_weather(city="Beijing")

Observation: The current weather in Beijing:Sunny,Tempest26degrees Celsius
========================================
--- Loop 2 ---

Calling Big Language Model...
Large-language models responded successfully.
Model Output:
Thought: It is now known that today's weather in Beijing is clear and warm, and it is possible to recommend a suitable tourist destination on the basis of this information.
Action: get_attraction(city="Beijing", weather="Sunny")

Observation: Beijing's most worthwhile tourist attractions in the clear sky are Zhuan and Parks, because of their beautiful lake view and ancient architecture. The other recommendation is the Great Wall, because of its spectacular landscape and historical significance.
========================================
--- Loop 3 ---

Calling Big Language Model...
Large-language models responded successfully.
Model Output:
Thought: Two site proposals for a clear-sky tour have been obtained and are now available for satisfactory responses from users.
Action: Finish[The weather in Beijing is clear today. Temperature.26degree Celsius, which is very suitable for traveling. I recommend you to visit the beautiful lake view and the ancient architecture, or to the Wall to experience its spectacular landscape and deep historical significance. I hope you have a pleasant journey!]

Mission accomplished, final answer.: The weather in Beijing is clear today. Temperature.26degree Celsius, which is very suitable for traveling. I recommend you to visit the beautiful lake view and the ancient architecture, or to the Wall to experience its spectacular landscape and deep historical significance. I hope you have a pleasant journey!
```

This simple travel assistant case, it's focused on the basis of`Thought-Action-Observation`The four basic capabilities of a model agent: task decomposition, tool call, context understanding, and synthesis of results. It is through the continuous iterativeity of this cycle that the agent has been able to translate a vague user intent into a series of concrete, implementable steps leading to a goal.

## 1.4 Collaborative models for intelligent application

In the previous section, we had in-depth understanding of the internal cycle of operation by building an agent with our own hands. But in the broader context of application, our role is increasingly becoming that of a user and a collaborator. Based on the role and degree of autonomy of the intelligent in the mission, the mode of collaboration is divided into two main types: one as an efficient tool, deeply integrated into our workstream, and the other as an autonomous collaborator, working with other agents to achieve complex goals.

### 1.4.1 agent as a tool for developers

In this model, intelligents are deeply integrated into the workstream of developers as a powerful aid. It enhances, rather than replaces, the role of developers, allowing them to focus more on creative core work by automating cumbersome and repetitive tasks. This human-induced approach greatly increases the efficiency and quality of software development.

Currently, there are many excellent AI programming aids in the market, which, while improving development efficiency, focus on pathways and functionality:

- <strong>GitHubCopilot</strong>As one of the most influential products in this field, Copilot was developed jointly by GitHub and OpenAI. It is in depth integrated into mainstream editors such as Vital Studio Code, known for its powerful code of automatic completion. When the code is prepared, Copilot can provide advice on line sizes and even the entire function block in real time. In recent years, it has also expanded its ability to program in dialogue through Copilot Chat to allow developers to solve programming problems through chats in the editor.
- <strong>Claude Code</strong>: Claude Code is an AI programming assistant developed by Anthropic to help developers perform code tasks efficiently in terminals through natural language commands. It can understand the complete code library structure, perform code editing, testing and debugging operations, and support the full process development from description to code. Claude Code also provides a non-interactive mode for CI, pre-committee hoooks, build scripts and other automated scenes, providing developers with a powerful command-line programming experience.
- <strong>Trae</strong>: As an emerging AI programming tool, Trae focuses on providing intelligent code generation and optimization services to developers. It provides developers with precise code advice and automated re-engineering options through the In-depth Learning Technology Analysis Code model. Trae features its lightweight design and rapid response capabilities, especially for scenarios that require frequent iterative and fast prototype development.
- <strong>Cursor</strong>: Unlike the above-mentioned tools, which are mainly used as plugins or sets of successful performances, Cursor has chosen a more integrated path, which is itself an AI-based code editor. It does not add AI functionality to the current editor, but uses AI interactively at the beginning of the design. In addition to top-level code generation and chat skills, it places more emphasis on enabling AI to understand the context of the entire repository, thereby achieving deeper questions, re-constructing and debugging.

There are, of course, many outstanding tools that are not listed, but they collectively point to a clear trend: AI is deeply integrated into the entire life cycle of software development and is deeply reshaping the efficiency boundaries and development paradigm of software engineering by building efficient human and work streams.

### 1.4.2 agent as an autonomous collaborator

Unlike being a tool to assist humans, the second interactive model increases the automation of intelligence to a completely new level of autonomous collaborators. Under this model, we are no longer hand-in-hand guides AI to complete every step, but entrusts it with a high-level goal. The agent, like a true project member, is independent in planning, reasoning, implementation and reflection, until the final delivery of results. This shift from an assistant to a collaborator has brought LLM intelligence deeper into the public eye. It marks an evolution of our relationship with AI from "command-enforcement" to "objective-trust". agents are no longer passive tools, but active target pursuers.

At present, the idea of such autonomous collaboration is a great deal of good framework and product, ranging from the early baby AGI, AutoGPT, to the more sophisticated frameworks of Crewai, AutoGen, MetaGPT, LangGraph, which are now contributing to rapid development in this area. While they vary widely, their architecture can be broadly summarized in several main directions:

1. <strong>Unintelligent auto-cycle</strong>: It's an early paradigm, like: <strong>AgentGPT</strong> The core of this is a universal intelligence that keeps self-indicating and iterative to achieve an open high-level goal through the closed circle of "thinking-planning-implementation-reflection".
2. <strong>Multi-Intelligence Collaboration</strong>This is the most mainstream approach to finding solutions to complex problems by modelling the human team's collaborative model. It can be broken down into different models: <strong>Role-playing dialogue</strong>: e.g. <strong>CAMEL</strong> The framework allows two agents (e.g. "programmers" and "product managers") to fulfil their tasks in a structured dialogue by establishing clear roles and communication agreements. <strong>Organised workflows</strong>: e.g. <strong>MetaGPT</strong> and <strong>CrewAI</strong>They simulate a well-defined "virtual team" (e.g. a software company or advisory group). Each agent has a pre-defined function and workflow (SOP), working in a hierarchical or sequenced manner to produce high-quality and complex results (e.g. a complete code library or research report).<strong>AutoGen</strong> and <strong>AgentScope</strong> It provides a more flexible mode of dialogue, allowing developers to customize complex interactive networks between agents.
3. <strong>Advanced flow control structure</strong>: e.g. <strong>LangGraph</strong> The framework, for example, focuses more on providing a stronger bottom engineering base for intelligence. It models the implementation process of intelligence into a state map (Slate Graph) that allows for more flexible and reliable implementation of complex processes such as cycle, branching, backtracking and manual intervention.

These different architecture paradigms together drive autonomous agents from theoretical ideas to broader practical applications, enabling them to respond to increasingly complex real-world tasks. In our follow-up chapters, differences and advantages between different types of frameworks are also felt.

### 1.4.3 Difference between WorkFlow and Agent

After understanding the two models of intelligence as a "tool" and a "collaborator", we need to discuss the differences between Workflow and Agent, although they are all aimed at automating the mission, but their underlying logic, core features and applicable scenes are quite different.

In short,<strong>Workflow is to keep AI on track, and Agent is to give AI freedom to achieve its goals.</strong>

<div align="center">
  <img src="../../01_%E7%90%86%E8%AE%BA%E7%AF%87/images/1757242319667-18.png" alt="Course illustration" width="90%"/>
  <p>Figure 1.6 Difference between WorkFlow and Agent</p>
</div>

As shown in figure 1.6, workflow is a traditional automated paradigm, with the core:<strong>Predefined and structured organization of a range of tasks or steps</strong>It is a precise, static flow chart, specifying the conditions and sequence of operations to be carried out. A typical case is the procedure for processing the reimbursement of expenses by an enterprise. If the amount is less than $500, it is approved directly by the department manager - > If the amount is more than $500, it is approved by the department manager and then transferred to the finance director - > After approval, the Ministry of Finance is informed of the action.

Unlike the work stream, an agent based on a large language model is a<strong>Autonomous, goal-oriented systems</strong>It's not just about implementing predefined instructions, it's about being able to understand the environment, reason, plan, and act dynamically to achieve the ultimate goal. LLM plays the role of the brain. A typical example is the smart travel assistant we wrote in section 1.3. When we give it a new directive, for example:<strong>"Hello, may I have a look at today's weather in Beijing and then recommend a suitable tourist attraction according to the weather."</strong> Its handling has demonstrated its full autonomy:

1. <strong>Planning and tool call:</strong> Agent starts by breaking down the mission into two steps: one for the weather; two for the weather-recommended view. It then selects and calls the "weather-Query API" and uses "Beijing" as a parameter.
2. <strong>Delineation and decision-making:</strong> API returns with a "close, breeze." Agent's LLM brain reasoned on this message: "The clear sky is suitable for outdoor activity." Then, in this judgement, it selects the outdoor sites of Beijing, such as the palace, the palace, the park, the park, etc., in its knowledge base or through the search engine.
3. <strong>Generate results:</strong> Finally, Agent will synthesize the information and give a complete, human answer: "The weather in Beijing today is clear, the breeze is perfect for outdoors. For your recommendation, you can go to Lake Kunming and enjoy the forest view of the beautiful royal home."

In the process, none of them were written dead.`ifWeather=Sunshine then "Recommendants and gardens."`And if the weather is Rain Day, Agent will be able to reason and recommend indoor sites such as the National Museum, the Capital Museum, etc.<strong>This capacity for dynamic reasoning and decision-making based on real-time information is precisely the core value of Agent.</strong>



## 1.5 Summary of this chapter

In this chapter, we have embarked on a first-rate journey to explore intelligence. Our journey begins with the most basic questions:

- <strong>What's a big-language model driven agent?</strong> We first defined it, understanding that modern intelligence is a capable entity. It is no longer just a script for the implementation of pre-set procedures, but a decision maker who can deduce and use the tools on his own.
- <strong>How does an agent work?</strong> We have explored in depth the operational mechanisms for the interaction of intelligence and the environment. We have learned that this constant closed loop is the basis for intelligence to process information, make decisions, influence the environment and adjust its behaviour in response to feedback.
- <strong>How do you build an agent?</strong> This is the core of this chapter. We've built a full, real LLM-driven agent, using the example of the Smart Travel Assistant.
- <strong>What are the dominant application paradigms for intelligence?</strong> Finally, we have put our vision into a broader field of application. We have explored two dominant modes of intelligent interaction: the "developer tool" for enhancing human workflows, represented by GitHub Copilot and Cursor, and the "auto-collaborator" for achieving high-level goals independently, represented by the frameworks of Crewai, MetaGPT and AgentScop.

Through this chapter, we have developed a basic cognitive framework for intelligence. So how has it evolved from the original concept to the present? In the next chapter, we will explore the history of intelligence development, and a journey to trace its origins is about to begin!



## Exercises

> <strong>Hint</strong>Some of the following exercises do not have standard answers, but focus on building the capacity of learners to think critically and practice the intelligent system.

1. Please analyze the following four. `case` Medium<strong>Subject</strong>Whether or not they belong to an agent and, if so, to what type of agent (which can be analysed from multiple taxonomic dimensions), with justification:

   `case A`:<strong>It's a supercomputer that matches the structure of von Neumann.</strong>A peak of up to 2 EFlop per second

   `case B`:<strong>Tesla Autopilot.</strong>When travelling on the highway, a barrier was suddenly detected in front of the highway, requiring a decision on brakes or diversions at milliseconds.

   `case C`:<strong>AlphaGo</strong>When playing with human players, we need to assess the current situation and plan for the best strategies for the next few dozen steps.

   `case D`:<strong>ChatGPT plays smart customer service.</strong>In handling user complaints, there is a need to query order information, analyse the cause of the problem, provide solutions and appease user sentiment

2. Let's say you need one."Smart fitness coach."Design the mission environment. This agent can:
   - Monitoring of physiological data, such as heart rate, motor strength, etc., by wearable devices
   - Adapting training programmes to the user ' s fitness targets (fat reduction/fever/scaling) dynamically
   - Provide real-time voice guidance and action corrections during user movement
   - Evaluate the effectiveness of the training and give dietary advice

   Use the PEAS model to describe the mission environment of this agent in its entirety and to analyse the characteristics of the environment (e.g., partial observation, randomity, dynamicity, etc.).

3. An electrician company is considering two options for dealing with claims for repayment after sale:

   Option A`Workflow`): Design a fixed set of processes such as:

   A.1 For general goods and within 7 days, amount `< 100RMB` (a) Automatically;`100-500RMB `(a) Be subject to client review;`>500RMB` Competent approval is required; special commodities (e.g., targeted products) are refused refunds

   A.2 Goods over seven days, regardless of amount, may only be examined by a client or by a competent authority;

   Option B`Agent`: develop an agent system that understands refund policies, analyses users ' historical behaviour, assesses commodity status and decides whether or not to approve refunds.

   Please analyse:
   - What are the advantages and disadvantages of each of the two options?
   - In what circumstances? `Workflow` More appropriate? Under what circumstances? `Agent` More advantage? If you're in charge of the electric company, what would you prefer?
   - Is there a formula C that combines both options to achieve the desired short-lived effect?

4. On the basis of the smart travel assistant in section 1.3, please consider how the following features could be added (can only describe the design thinking, or can further attempt to achieve the code):

   > <strong>Hint</strong>: Thinking about how to change `Thought-Action-Observation` Cycles to achieve these functions.

   - Add one"Memory"Functions, so that smart people remember user preferences (e.g. historical and cultural sites, budget ranges, etc.)
   - When recommended spot tickets are sold out, agents can automatically recommend options.
   - If the user rejects 3 recommendations, the agents can reflect and adjust the recommended policy.

5. Kaniman's."System 1"(Quick Intuitive) and"System 2"(Slow-speed reasoning) Theory<sup>[2]</sup>A good analogy is provided for neuronymic AI. Please first think about a specific in situ application of a agent, and then describe the scene:

   > <strong>Hint</strong>Medical diagnostic assistants, legal advice robots, financial wind control systems, etc. are common applications

   - Which tasks should be carried out"System 1"Handle it?
   - Which tasks should be carried out"System 2"Handle it?
   - How do the two systems work together to achieve the ultimate goal?

6. The following questions are analysed:
   - Why do agents or intelligent systems sometimes come into being?"I'm hallucinating."(Generating information that seems reasonable but actually wrong)
   - In Section 1.3 cases, we set the maximum number of cycles five. Without this restriction, what problems might intelligence get into?
   - How to assess a agent."Smart"Level? Is it sufficient to use only the indicators of accuracy?




## References

[1] RUSSELL S, NORVIG P. Artificial Intelligence: A Modern Approach[M]. 4th ed. London: Pearson, 2020.

[2] KAHNEMAN D. Thinking, Fast and Slow[M]. New York: Farrar, Straus and Giroux, 2011.

---

## • Discussion and communication

Problems with learning this chapter? Want to talk to other learners?

**⁇  Go to the GitHub Discussions discussion area:**
- [• Thematic discussions and questions and answers](https://github.com/datawhalechina/Hello-Agents/discussions)
- Here you can:
  - Questions and questions on the subject
  - ♪ To share your ideas ♪
  - :: Exchange of experiences with other learners
  - :: Access to community support and feedback

**⁇  Hint:** There is a comment section at the bottom of each page, which can be discussed directly on the page!

---
