<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/01_%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md -->

# Plan a trip with an agent

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/01_%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md)

Split a trip request into dates, places, weather and travel time. Combine the results into a schedule and flag any facts that still need a live check.

**Discuss**  Can a visitor get from the first stop to the second on time?

---

In the previous chapter, we have built the HelloAgents framework from scratch, which has achieved a number of core functions, such as agent paradigms, tool systems, memory mechanisms, protocol communication and performance assessment. Starting with this chapter, we will enter a new phase:<strong>To integrate the knowledge acquired and to build up a full range of practical applications.</strong>

Remember the first agent we built in the first chapter? It's a simple smart travel assistant who shows it.`Thought-Action-Observation`The intelligent travel assistant in this chapter will be a complete project with the following core functions:

<strong>(1) Smart travel planning</strong>: Users enter information on destination, date, preference, etc., and the system automatically generates a full schedule of attractions, restaurants, hotels.

<strong>(2) Visualization of Maps</strong>: a map showing the location of the attraction, drawing the tour route, making the trip clear.

<strong>(3) Budget calculation</strong>Automatic calculation of entrance, hotel, catering, transportation costs, showing budget details.

<strong>(4) Process Editor</strong>: Supports the addition, deletion, adaptation of scenes and real-time updates of maps.

<strong>(5) Export function</strong>: Supports the export of PDF or pictures for easy preservation and sharing.



## 1 Project overview and architecture design

### 1.1 Why smart travel assistants?

Planning a trip is both exciting and troubling. You need to search for site information online, compare different plans, check weather forecasts, book hotels, calculate budgets, plan routes. This process may take hours or even days. And even if it takes so much time, you're not sure if the planned trip is reasonable, if it leaves any important points, and if the budget is accurate.

The traditional way of travel planning is a few painful things.<strong>Dispersion of information</strong>The site information is on the tourism website, the weather information is on the weather website, the hotel information is on the booking site, and you need to switch it between multiple sites and manually integrate it.<strong>Lack of personalization</strong>Most of the strategies are generic, regardless of your personal preferences, budget constraints, travel times, etc.<strong>Hard to adjust.</strong>. When you want to change the itinerary, you may need to reschedule the whole trip, because the sequence, the timing, the budget of the attraction are all interrelated.

AI technology offers new possibilities for solving these problems. Imagine, you just have to tell the system."I'd like to go to Beijing for three days, like history and culture, budget, etc."The system automatically produces a complete schedule for you, including which sites to go to every day, where to eat, which hotel to stay, how much budget to spend. And this plan can be adjusted, you can remove those that don't like, you can reorder the tour, and the system will automatically update the map and budget.

This is the smart travel assistant that we're going to build. It's not just a technology demonstration, it's a really useful application. Through this project, you learn how to apply AI technology to practical issues, how to design multi-intelligence systems, how to build a full Web application.

### 1.2 Overview of the technology architecture

The system is classic.<strong>Back and forth separation structure</strong>, divided into four levels, as shown in figure 1:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-1.png" alt="" width="85%"/>
  <p>Figure 1 Smart Travel Assistant Technical Structure</p>
</div>

<strong>(1) Front-end (Vue3+TypeScript)</strong>: Responsible for user interaction and data presentation, including form input, results presentation, map visualization.

<strong>(2) Back-end layer (FastAPI)</strong>: Responsible for API route, data validation, business logic.

<strong>(3) Smart Layer (HelloAgents)</strong>: Responsible for task decomposition, tool call, results integration. Includes 4 dedicated Agent.

<strong>(4) External service level</strong>: Provide data and capabilities, including Gaudex maps API, Unsplash API, LLM API.

The data flow process is as follows: the user fills in the form backend  ⁇  calls the smart system  ⁇  calls the agent in turn for viewing, weather queries, hotel recommendations, process planning  ⁇  Every Agent calls the external API  ⁇  integration results back to the front end  ⁇  front rendering display by using the MCP protocol.

The structure of the project is as follows, providing a location-friendly source code:
```
helloagents-trip-planner/
├── backend/                    # Backend Code
│   ├── app/
│   │   ├── agents/            # Smartly achieved
│   │   ├── api/               # API route
│   │   ├── models/            # Data Model
│   │   ├── services/          # Service level
│   │   └── config.py          # Profile
│   └── requirements.txt       # Python depends.
│
└── frontend/                   # Frontend Code
    ├── src/
    │   ├── views/             # Page Component
    │   ├── services/          # API services
    │   ├── types/             # Type definition
    │   └── router/            # Route Configuration
    └── package.json           # Npm dependent
```

Detailed architecture design and data flow will be presented in subsequent chapters.

### 1.3 Rapid experience: 5 minutes running project

Before we go into the details, let's run the project and see what happens. So you'll have a visual view of the system.

<strong>Environmental requirements:</strong>

- Python 3.10 or higher
- Node.js 16.0 or higher
- npm 8.0 or higher

<strong>Get API keys:</strong>

You need to prepare the following API keys:

- LLM 's API (OpenAI, DeepSeek, etc.)
- Golder Map Web Service https://console.amap.com/ Register and create applications
- Unsplash Access Key: Access https://unsplash.com/developers Register and create applications

Put all API keys in`.env`Documentation.

Start backend:

```bash
# 1. Enter the backend directory
cd helloagents-trip-planner/backend

# 2. Installation dependency
pip install -r requirements.txt

# 3. Configure environmental variables
cp .env.example .env
# Edit.env files, fill in your API key

# 4. Start back-end services
uvicorn app.api.main:app --reload
# Or...
python run.py
```

After successful start-up, access http://localhost:8000/docs See API documents.

Open a new terminal window:

```bash
# 1. Enter the frontend directory
cd helloagents-trip-planner/frontend

# 2. Installation dependency
npm install

# 3. Start-up front-end services
npm run dev
```

After successful start-up, access http://localhost:5173 . You can use the application.

Experience core functions:

First, you need to fill out information on the destination city, travel date, preference, budget, traffic and type of accommodation in the front page. Click on the " Start Planning" button, the system will display a load of progress bars and will soon generate a result page, as shown in figure 2.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-2.png" alt="" width="85%"/>
  <p>Figure 2 Travel assistant planning performance page</p>
</div>

This was followed by a successful loading, which provided a clear overview of the trip, budget details, site maps, daily itinerary details and weather information, as shown in figure 3,13.4.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-3.png" alt="" width="85%"/>
  <p>Figure 3 Travel assistant planning completion page</p>
</div>

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-4.png" alt="" width="85%"/>
  <p>Figure 4 Travel assistant planning completion page</p>
</div>

If the user needs a personalized adjustment, you can click the Edit Process button to freely reorder the view or delete a view, as shown in figure 5. Once the plan is completed, you can easily save the final scheme as a picture or PDF file, easily accessible, by placing it under the Export Process menu.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-5.png" alt="" width="85%"/>
  <p>Figure 5 Travel assistant planning completion page</p>
</div>

## 2 Data model design

### 2.1 Data flow in Web application

When building smart travel assistants, we need to address one of the core issues:<strong>How are travel plan data expressed and communicated?</strong>

We need to understand how a complete web application flows. Imagine when users click in a browser."Start planning."What happens when the buttons?

The form data (destination, date, budget, etc.) that the user fills in at the front end needs to be sent to the back server via a HTTP request. The backend receives the data and then calls the smart system for processing. The agents also use external services such as Gord Maps API, Unnsplash API to get the data. These external API returns data formats vary, and some are used.`lng`It's working.`lon`It's working.`longitude`. Finally, the backend needs to return the processed data to the frontend, which re-posts the page that the user sees.

In this process, the data has been converted several times: the front-end form  ⁇ HTTP requests  ⁇  back-end Python object  ⁇  external API response  ⁇  back-end Python object  ⁇  HTTP response  ⁇  front-end TypeScript object  ⁇  page display. If there is no uniform data format, every step of the conversion can be wrong. This is why we need to have a  ⁇ back-end Python object  ⁇ HTTP  ⁇  front-end object  ⁇  page display.<strong>Data Model</strong>.

### 2.2 Dictionary to Pydantic Model

Let's start with the simple prototype of chapter one. In that prototype, we use the Python dictionary to represent the view data:

```python
# Practice in chapter I: use of dictionaries
attraction = {
    "name": "Your Majesty.",
    "location": {"lng": 116.397128,"lat": 39.916527},
    "price": 60
}

# Access data
lng = attraction["location"]["lng"]
```

This approach is convenient at the prototype stage, but there are many problems in the actual project.<strong>Field name is not uniform</strong>. Gaudd Map API returns location data`"116.397128,39.916527"`This string needs to be split manually into longitude. Unsplash API may be used`longitude`and`latitude`And if we use the dictionary everywhere in the code, we have to deal with these differences everywhere.

And then...<strong>Type security</strong>Question. Let's say we accidentally put...`price`Serialized`"60"`, this does not immediately report errors in Python, but it is a problem when calculating the total budget. Worse still, such errors can only be detected when running, and the error information may be difficult to locate.

And finally,<strong>Maintenance</strong>. When we need to add new fields to the scene (e.g.,`rating`Rating) requires changes in multiple places of the code. If a certain location is omitted, it leads to data inconsistencies.

Pydantic offers a solution. It is a Python data validation library that allows us to define data structures by class and to automatically process validation, conversion and serialization. Let's look at a simple example:

```python
from pydantic import BaseModel,Field

class Location(BaseModel):
    longitude: float = Field(...,description="Longitude")
    latitude: float = Field(...,description="Latitude")

class Attraction(BaseModel):
    name: str
    location: Location
    ticket_price: int = 0

# Create Object
attraction = Attraction(
    name="Your Majesty.",
    location=Location(longitude=116.397128,latitude=39.916527),
    ticket_price=60
)

# Type of secure access
lng = attraction.location.longitude  # IDE will provide code completion.
```

There are a few advantages. First, if we've got the wrong type,`ticket_price`Sets as a string), Pydantic immediately throws an anomaly and tells us where it went wrong. Second, IDE can provide code completion and type checking according to type definition, significantly reducing spelling errors. Finally, when we need to modify the data structure, we just need to modify the class definition, and all places where this category is used will automatically update.

### 2.3 The core concept of Pydantic

Before we go into the design of our data model, let's get to the core concepts of Pydantic.`BaseModel`Category, all data models need to succeed to this category. Each field can specify the type, and Pydantic automatically performs type checks and conversions.

Field definition used`Field`function, it specifies default values, descriptions, authentication rules, etc.`...`Means that this field is mandatory, and if this field is not available when creating the object, Pydantic will throw out an anomaly. We can also use it.`Optional`to indicate an optional field, or to provide a default value directly.

```python
from pydantic import BaseModel,Field
from typing import Optional,List

class Attraction(BaseModel):
    name: str = Field(...,description="Site Name")  # shall fill
    rating: float = Field(default=0.0,ge=0,le=5)  # Default value, range authentication
    visit_duration: int = Field(default=60,gt=0)  # Greater than 0
    description: Optional[str] = None  # Optional Fields
```

Pydantic also supports embedded models and lists. We can use another model as a field type in one model, so we can build complex data structures. For example, a view contains location information, a process contains multiple sites.

```python
class DayPlan(BaseModel):
    date: str
    attractions: List[Attraction]  # Site List
    hotel: Optional[Hotel] = None  # Optional hotel information
```

One of the most powerful functions...<strong>Custom Authenticator</strong>. Sometimes external API returns data formats that do not meet our requirements and we can use`field_validator`Decorators come from defined validation and conversion logic. For example, the temperature returned from the Gaudd map is`"16°C"`A string like this, we need to convert it to a number:

```python
from pydantic import field_validator

class WeatherInfo(BaseModel):
    temperature: int

    @field_validator('temperature',mode='before')
    def parse_temperature(cls,v):
        """Parsing temperature string:"16°C" -> 16"""
        if isinstance(v,str):
            v = v.replace('°C','').replace('℃','').strip()
            return int(v)
        return v
```

This certifier will automatically execute the string to the integer before creating the object. So we don't have to process temperature formats manually in every place in the code.

### 2.4 Self-bottom-up model design

Now let's start designing the smart travel assistant's data model. A good design principle is:<strong>Bottom Up</strong>: Define the most basic model and then gradually combine it into a complex structure. The advantage of doing so is that each model is simple, easy to understand and maintain.

The most basic model is...<strong>Location Information</strong>. Whether it's a view, a hotel or a restaurant, you need location information. We define one.`Location`class for longitude coordinates:

```python
class Location(BaseModel):
    """Position Information (Longitude Coordinates)"""
    longitude: float = Field(...,description="Longitude",ge=-180,le=180)
    latitude: float = Field(...,description="Latitude",ge=-90,le=90)
```

Here we use a range check.`ge`This is not the case.`le`is less than equal, ensuring that the value of longitude is within reasonable range.

And here's the thing.<strong>Site Information</strong>. A spot contains information about name, address, location, tour time, description, rating, picture and ticket prices. Note that we use`Location`As a field type, this is the embedded model:

```python
class Attraction(BaseModel):
    """Site Information"""
    name: str = Field(...,description="Site Name")
    address: str = Field(...,description="Address")
    location: Location = Field(...,description="Latitude Coordinates")
    visit_duration: int = Field(...,description="Suggested tour time (minutes)",gt=0)
    description: str = Field(...,description="Site Description")
    category: Optional[str] = Field(default="Site",description="Site Category")
    rating: Optional[float] = Field(default=None,ge=0,le=5,description="Rating")
    image_url: Optional[str] = Field(default=None,description="Picture URL")
    ticket_price: int = Field(default=0,ge=0,description="Ticket price ($)")
```

Like, we define it.<strong>Catering information</strong>and<strong>Hotel information</strong>. These models are similar in structure and contain basic information such as name, address, location and cost:

```python
class Meal(BaseModel):
    """Catering information"""
    type: str = Field(...,description="Type of restaurant: breakfast/lunch/dinner/snack")
    name: str = Field(...,description="Catering name")
    address: Optional[str] = Field(default=None,description="Address")
    location: Optional[Location] = Field(default=None,description="Latitude Coordinates")
    description: Optional[str] = Field(default=None,description="Description")
    estimated_cost: int = Field(default=0,description="Projected costs ($)")

class Hotel(BaseModel):
    """Hotel information"""
    name: str = Field(...,description="Hotel Name")
    address: str = Field(default="",description="Hotel Address")
    location: Optional[Location] = Field(default=None,description="Hotel Location")
    price_range: str = Field(default="",description="Price range")
    rating: str = Field(default="",description="Rating")
    distance: str = Field(default="",description="Distance from view")
    type: str = Field(default="",description="Hotel type")
    estimated_cost: int = Field(default=0,description="Estimated cost ($/late)")
```

<strong>Budget information</strong>It is a special model, which does not contain location information, but a summary of costs:

```python
class Budget(BaseModel):
    """Budget information"""
    total_attractions: int = Field(default=0,description="Total fare for viewer tickets")
    total_hotels: int = Field(default=0,description="Total hotel costs")
    total_meals: int = Field(default=0,description="Total catering costs")
    total_transportation: int = Field(default=0,description="Total transportation costs")
    total: int = Field(default=0,description="Total cost")
```

Now we can combine these basic models and build them.<strong>Single day process</strong>. A single-day process consists of a date, description, mode of transportation, accommodation, hotel, attraction list and catering list:

```python
class DayPlan(BaseModel):
    """Single day process"""
    date: str = Field(...,description="Date")
    day_index: int = Field(...,description="Days (starting with 0)")
    description: str = Field(...,description="Description of the current process")
    transportation: str = Field(...,description="Mode of transport")
    accommodation: str = Field(...,description="Accommodation arrangements")
    hotel: Optional[Hotel] = Field(default=None,description="Hotel information")
    attractions: List[Attraction] = Field(default_factory=list,description="Site List")
    meals: List[Meal] = Field(default_factory=list,description="Catering arrangements")
```

Watch it here.`List[Attraction]`To represent the list of attractions,`default_factory=list`indicates that the default value is an empty list.

<strong>Organisation</strong>Special treatment is required because the temperature format of the return of the Gaudex map is not the same.

```python
class WeatherInfo(BaseModel):
    """Organisation"""
    date: str = Field(...,description="Date")
    day_weather: str = Field(...,description="Daytime")
    night_weather: str = Field(...,description="Night weather")
    day_temp: int = Field(...,description="Day temperature (°C)")
    night_temp: int = Field(...,description="Night temperature (°C)")
    wind_direction: str = Field(...,description="Wind direction")
    wind_power: str = Field(...,description="Wind")

    @field_validator('day_temp','night_temp',mode='before')
    def parse_temperature(cls,v):
        """Parsing temperature string:"16°C" -> 16"""
        if isinstance(v,str):
            v = v.replace('°C','').replace('℃','').replace('°','').strip()
            try:
                return int(v)
            except ValueError:
                return 0  # Mishandling
        return v
```

Finally, we define<strong>Full travel plan.</strong>. This is the top-level model with all the information:

```python
class TripPlan(BaseModel):
    """Travel plans"""
    city: str = Field(...,description="City of destination")
    start_date: str = Field(...,description="Start date")
    end_date: str = Field(...,description="End Date")
    days: List[DayPlan] = Field(default_factory=list,description="Daily itinerary")
    weather_info: List[WeatherInfo] = Field(default_factory=list,description="Organisation")
    overall_suggestions: str = Field(...,description="Overall recommendations")
    budget: Optional[Budget] = Field(default=None,description="Budget information")
```

So we've completed the design of the entire data model. From the very basic.`Location`Here.`Attraction`, `Meal`, `Hotel`Again.`DayPlan`Finally.`TripPlan`A clear hierarchy has been formed.

### 2.5 Application of data models in Web applications

Now let's see how these data models are used in practical Web applications. In FastAPI, the Pydantic model can be used as a definition of the type of request and response. FastAPI automatically validates data, sequences and documents.

```python
from fastapi import FastAPI
from app.models.schemas import TripPlanRequest,TripPlan

app = FastAPI()

@app.post("/api/trip/plan",response_model=TripPlan)
async def create_trip_plan(request: TripPlanRequest) -> TripPlan:
    """
    Create Travel Scheme

    FastAPIAutomatic:
    1. Validate request data(TripPlanRequest)
    2. Validate response data(TripPlan)
    3. GenerateOpenAPIDocument
    """
    trip_plan = await generate_trip_plan(request)
    return trip_plan
```

When the user sends POST request to`/api/trip/plan`When FastAPI automatically converts JSON data to`TripPlanRequest`object. If the data format is not correct (e.g. missing the required fields, or not matching the type), FastAPI returns 400 errors automatically and tells the user where it went wrong.

At the front end, we also need to define the type of TypeScript. Although TypeScript and Python are different languages, the data structure is the same:

```typescript
interface Location {
  longitude: number;
  latitude: number;
}

interface Attraction {
  name: string;
  address: string;
  location: Location;
  visit_duration: number;
  ticket_price: number;
}

interface TripPlan {
  city: string;
  start_date: string;
  end_date: string;
  days: DayPlan[];
}
```

This way, a uniform data format is used at the back and forth ends.`TripPlan`When objects are used, the front end can be used directly, without any conversion. Type check for Type Type Type will help us avoid many errors.

## 3 Multi-Intelligence Collaborative Design

### 3.1 Why do you need a multi-agent?

In chapter VII, we learn how to use Simpson to build agents. The concept of Simpson is simple and straightforward: every call.`run()`In the methodology, Agent analyses user problems and decides whether tools need to be called and then returns to the results. This design is very effective when dealing with simple tasks, but when faced with missions such as travel planning, it encounters problems.

If you want to do your travel planning with a single Agent. What does this Agent do? First, it searchs for site information, which calls for the POI search tool for the Gauteur map. Then it searchs for weather information, which calls for weather query tools. Then it searchs for hotel information, which calls for the POI search tool. Finally, it integrates all this information and generates a complete travel plan.

It sounds simple, but it's a first problem in practice:<strong>Limitations on the call of tools</strong>. SimpleAgent every time`run()`Call only one tool. This means we need to call more than one time.`run()`The method, each call, deals with a task. But doing so creates a new problem: how to communicate between calls? How to communicate the first call, the first call, the second call. We need to manage these intermediate results manually, and the code becomes complicated.

Of course, we can use ReactAgent to solve this problem. ReactAgent can use a number of tools in a call, and it can automatically engage in multiple rounds of thinking and action. But this brings with it new questions:<strong>Time cost</strong>. ReactAgent needs to call LLM for every round of reflection, and if three tools are needed, at least three rounds of reflection, which means that at least three LLM calls are made. And these calls are serial, and have to wait for the first to start next, and the total time will be long.

The second question is:<strong>The complexity of the hint</strong>. If we want an Agent to do all the tasks, we need to describe the logic of each mission in detail in the hint. For example:

```python
COMPLEX_PROMPT = """You're the travel planner. You need:
1. Usemaps_text_searchSearch for scenes. Keywords are based on user preferences.
2. Usemaps_weatherQuery weather,Get a weather forecast for the next few days.
3. Usemaps_text_searchSearch the hotel.,Type determined according to user needs
4. Integration of all information-generation travel plans,Including daily attractions, catering, accommodation arrangements
Note: must be implemented sequentially,Every tool can only be called once.,The output must beJSONFormat...
"""
```

There's a few questions about the hint. First of all,<strong>Hard to maintain</strong>. If we want to change the logic of the site search (e.g. by adding a rating filter), we need to modify the entire hint, which can easily affect the rest.<strong>It's easy to make mistakes.</strong>. LLM needs to understand the requirements of multiple missions at the same time, and it is easy to mix the formats and parameters of different missions. Finally,<strong>Hard to debug</strong>. When the resulting plan does not meet expectations, it is difficult to know which link is wrong, whether the site search is inaccurate, the weather query fails, or the integration logic is flawed?

In the face of these problems, the natural idea is: can you break complex tasks into simple tasks, and different Agents do their job? That's the core idea of Agent collaboration.

Imagine travel agencies in the real world. When you go to travel agencies to consult on travel plans, you will not have only one person at your service. Usually, there will be specialized site consultants who will recommend sites; hotel counsellors who will book hotels; and itinerant planners who will integrate all information into the whole journey. Everyone will focus on the areas in which he or she is good at, and eventually the travel planner will aggregate all the information. This division of labour will be much more efficient than letting a person do everything.

### 3.2 Agent Role Design

Based on the principle of division of tasks, we have designed four special Agents, as shown in Figure 6:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-6.png" alt="" width="85%"/>
  <p>Figure 6 Multi-Intelligence Collaboration Processes</p>
</div>

- <strong>AttractSearchAgent (Photo Search Expert)</strong>Focus on searching for site information. It just needs to understand user preferences (e.g.,"History and culture", "Nature.") and then call on the POI search tool for the Gothic map to return the list of relevant scenes. Its hint is simple, simply indicating how to select the keyword according to preference, and how to call the tool.

- <strong>Heather QueryAgent (weather Query Expert)</strong>Focus on searching for weather information. It just needs to know the city's name, and then call the weather query tool and return to the weather forecast for the next few days. Its mission is very clear, and almost without error.

- <strong>HotelAgent.</strong>Focus on searching for hotel information. It needs to understand the accommodation needs of users (e.g.,"Economy", "Luxury.") and then calls the POI search tool and returns the list of hotel matches.

- <strong>PlannerAgent (Travel Planning Specialist)</strong>It receives the output of the first three Agents, plus the original user needs (dates, budgets, etc.), and then generates a complete travel plan. It does not need to call any external tools, but focuses on the integration of information and the scheduling of the process.

Now let's elaborate on the characters and hints for each Agent. When designing the hints, we need to consider a few key questions: What input does this Agent need? What output should it produce? What tools it needs to call? What problems it may have?

<strong>AttractionSearchAgent</strong>The task is to search for sites according to the user's preferences. Its input is the city name and user preferences (e.g.,"History and culture", "Nature.". It needs to be called`amap_maps_text_search`tools, parameters are keywords and cities. Its output is a list of attractions that contain information such as name, address, rating, etc.

```python
ATTRACTION_AGENT_PROMPT = """You're a site search specialist.

**Tool Call Format:**
`[TOOL_CALL:amap_maps_text_search:keywords=Site,city=City name]`

**Example::**
- `[TOOL_CALL:amap_maps_text_search:keywords=Site,city=Beijing]`
- `[TOOL_CALL:amap_maps_text_search:keywords=Museums,city=Shanghai]`

**Important:**
- Search must be done using tools,Don't make up information.
- Based on user preferences({preferences})Search{city}♪ The scenes of the world ♪
"""
```

This is a simple phrase, but it contains all the necessary information. It clearly describes the format of the tool to be used, provides concrete examples and emphasizes two important principles: the need to use the tool (which cannot be made up) and to search according to user preferences.

<strong>WeatherQueryAgent</strong>The task is simpler, and you only need to search for the weather. The input is the city name, the output is the weather information.

```python
WEATHER_AGENT_PROMPT = """You're a weather search specialist.

**Tool Call Format:**
`[TOOL_CALL:amap_maps_weather:city=City name]`

Please check.{city}The weather information.
"""
```

<strong>HotelAgent</strong>The task is to search for hotels. It enters the city name and type of accommodation, and the output is the hotel list.

```python
HOTEL_AGENT_PROMPT = """You're a hotel referral specialist.

**Tool Call Format:**
`[TOOL_CALL:amap_maps_text_search:keywords=Hotel.,city=City name]`

Please search.{city}It's...{accommodation}Hotel.
"""
```

<strong>PlannerAgent</strong>It is the most complex because it requires the integration of all information. Its input is the user 's demand and the output of the first three Agents, which is the complete travel plan (JSON format).

```python
PLANNER_AGENT_PROMPT = """You're a travel planner.

**Output Format:**
Strictly follow the following:JSONFormat returns:
{
  "city": "City name",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "days": [...],
  "weather_info": [...],
  "overall_suggestions": "Overall recommendations",
  "budget": {...}
}

**Planning requirements:**
1. weather_infoIt must contain the daily weather.
2. Temperature is pure number(No, I don't.°C)
3. Daily arrangements2-3A spot.
4. Considering the distance of the attraction and the time of the tour
5. Including three meals in the morning and night.
6. Provision of practical advice
7. Include budget information
"""
```

### 3.3 Agent Collaborative Process

Now let's see how these four Agents work together on travel planning. The whole process can be divided into five steps:

```python
class TripPlannerAgent:
    def __init__(self):
        self.attraction_agent = SimpleAgent(name="Site Search"prompt=ATTRACTION_PROMPT)
        self.weather_agent = SimpleAgent(name="Organisation", prompt=WEATHER_PROMPT)
        self.hotel_agent = SimpleAgent(name="Hotel recommendation.", prompt=HOTEL_PROMPT)
        self.planner_agent = SimpleAgent(name="Process planning", prompt=PLANNER_PROMPT)

    def plan_trip(self, request: TripPlanRequest) -> TripPlan:
        # Step 1: Site Search
        attraction_response = self.attraction_agent.run(
            f"Please search.{request.city}It's...{request.preferences}Site"
        )

        # Step 2: Weather queries
        weather_response = self.weather_agent.run(
            f"Please check.{request.city}The weather."
        )

        # Step 3: Hotel recommendations
        hotel_response = self.hotel_agent.run(
            f"Please search.{request.city}It's...{request.accommodation}Hotel."
        )

        # Step 4: Integration of generation plans
        planner_query = self._build_planner_query(
            request, attraction_response, weather_response, hotel_response
        )
        planner_response = self.planner_agent.run(planner_query)

        # Step 5: Parsing JSON
        trip_plan = self._parse_trip_plan(planner_response)
        return trip_plan
```

This process sequences four steps, with the output of each step as input for the next step. Note that we use`TripPlanRequest`and`TripPlan`These two Pydantic models are defined in Section 2.

### 3.4 Query Build

PlannerAgent needs to consolidate all information, this query needs to contain all necessary information, and it needs to be well organized so that LLM can understand it accurately.

```python
def _build_planner_query(
    self,
    request: TripPlanRequest,
    attraction_response: str,
    weather_response: str,
    hotel_response: str
) -> str:
    """Build a query about planning Agent"""
    return f"""
Please generate the following information:{request.city}It's...{request.days}Daily travel plans:

**User Needs:**
- Destination: {request.city}
- Date: {request.start_date} to {request.end_date}
- Days: {request.days}Oh, God.
- Preferences: {request.preferences}
- Budget: {request.budget}
- Mode of transport: {request.transportation}
- Type of accommodation: {request.accommodation}

**Site Information:**
{attraction_response}

**Organisation:**
{weather_response}

**Hotel information:**
{hotel_response}

Please generate a detailed travel plan.,This includes daily site arrangements, catering recommendations, accommodation information and budget details.
"""
```

Through this multi-Agent collaborative design, we've broken a complex travel planning mission into four simple sub-tasks. Each Agent has focused on its areas of expertise, and has provided a good basis for future functional expansion (e.g., add restaurant recommendation Agent, traffic planning Agent).

## 4 MCP tool integration

### 4.1 Why don't you just call API?

In Section 3, we designed four Agents to collaborate on travel planning. In this section, ActionSearchAgent, WeatherQueryAgent and HotelAgent both need to call the API of the Gaudd Map to get the data. A natural question is: Why not call HTTP API of the Gaudd Map directly in Agent?

Let's see what it's like to call API directly. The Gaurde map provides POI search for API. We need to construct HTTP requests, pass parameters, analyze responses:

```python
import requests

def search_poi(keywords: str,city: str,api_key: str):
    """Directly call the Gold Map POI to search for API"""
    url = "https://restapi.amap.com/v3/place/text"
    params = {
        "keywords": keywords,
        "city": city,
        "key": api_key,
        "output": "json"
    }
    response = requests.get(url,params=params)
    data = response.json()
    return data
```

It seems simple, but there are a few problems in its practical use.<strong>Agent cannot call on its own</strong>. In our HalloAgents frame, Agent calls tags by means of tools to identify the hints (e. g.`[TOOL_CALL:tool_name:arg1=value1]`) to call the tool. If we call API directly in the code, Agent loses the ability to make decisions on its own, and becomes a simple function call.

And then...<strong>Parameter Transfer Complex</strong>. The API of the Gaudder Map has many parameters, such as POI Search has`keywords`, `city`, `types`, `offset`, `page`Wait for a dozen parameters. If we want Agent to be able to use them flexibly, we need to specify the meaning and format of each parameter in the hint, which will make it very complicated.

Third is...<strong>Respond to Analysis Difficulties</strong>. The Gaudd Map API returns data in JSON format, which is complex. We need to create codes to decipher the data and extract the fields we need. If the API response format changes, we need to modify the decryption code.

And finally,<strong>Tool management confusion</strong>. The Gaurd Map provides more than a dozen different APIs (POI search, weather query, route planning, etc.). If we write a function for each API, then manually register in the list of tools for Agent, the code becomes very long. And when we want to add a new API, we need to modify more than one place.

### 4.2 Maps of Gothics MCP Integration

MCP (Model Context Protocol) is a standardized protocol proposed by Anthropic to connect LLM and external tools. This section describes how to integrate the Gothic Maps MCP server in the project.`amap-mcp-server`, this is an MCP server performed with Node.js:

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-7.png" alt="" width="85%"/>
  <p>Chart 7 amap-mcp-server tool</p>
</div>

The Gothic Map MCP server provides a variety of tools, which are divided into the following categories, as shown in table 1:

<div align="center">
  <p>Table 1 High-terrestrial Map MCP Tool Classification</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-table-1.png" alt="" width="85%"/>
</div>

Through the MCP protocol, we can easily integrate in HelloAgents:

```python
from hello_agents.tools import MCPTool
from app.config import get_settings

settings = get_settings()

# Create MCP tool
mcp_tool = MCPTool(
    name="amap_mcp",
    command="npx",
    args=["-y", "@sugarforever/amap-mcp-server"],
    env={"AMAP_API_KEY": settings.amap_api_key},
    auto_expand=True
)
```

What's this code doing? First of all,`command`and`args`Specifies how to start the MCP server.`npx -y @sugarforever/amap-mcp-server`Download and run from npm repository`amap-mcp-server`This bag.`env`The parameters are the environment variables, and here we are the API key to the Gothic map.

**Note:**Example used for part of this document `npx` Start MCP service. In this section of the code warehouse, we actually use `uvx` The way.`npx` and `uvx` There is a high degree of conceptual consistency in the design, with the distinction being made only in the ecosystem in which it is located,`npx` For JavaScript/Node.js (package from npm), and`uvx` For Python (package from PyPI). There is no advantage or disadvantage in either way.

♪ When we create ♪`MCPTool`This is a feature of the MCP protocol: it uses inter-process communication instead of HTTP, which is more efficient and easier to manage.

The most important thing is...`auto_expand=True`This parameter. When set to True,`MCPTool`Automatically query the tools provided by the MCP server, and create an independent Tool object for each tool. That's why we created only one`MCPTool`But Agent got 16 tools. Let's look at this process:

```python
# Create a MCPTool
mcp_tool = MCPTool(..., auto_expand=True)
agent.add_tool(mcp_tool)

# Agent actually got 16 tools!
print(list(agent.tools.keys()))
# ['amap_maps_text_search', 'amap_maps_weather', ...]
```

As shown in Figure 8, Assuming that the user wants to search for a view in Beijing, ActionSearchAgent receives a query"Please search for historical and cultural sites in Beijing.". Agent analyzes this query and decides to call`amap_maps_text_search`Tools, parameters are`keywords=Site,city=Beijing`.

<div align="center">
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-8.png" alt="" width="85%"/>
  <p>Figure 8 MCP Tool Call Process</p>
</div>

Agent Generation Tool Call Tag:`[TOOL_CALL:amap_maps_text_search:keywords=Site,city=Beijing]`. The HelloAgents frame parses this tag, extracts the tool name and parameters, and then calls the corresponding Tool object.

Tool for`MCPTool`automatically created, it sends a call request to the MCP server. Specifically, it constructs a message in JSON-RPC format to send via stdin to the server process:

```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "amap_maps_text_search",
    "arguments": {
      "keywords": "Site",
      "city": "Beijing"
    }
  }
}
```

The MCP server receives this message, interprets the parameters, and then calls HTTP API on the Gauteur map. It constructs HTTP requests, adds API keys, sends requests, receives responses.

Goth map API returns data in JSON format, which contains information such as the list of scenes, address, coordinates, etc. The MCP server interprets the data, extracts key fields, then constructs a response message, returns to the message by stdout`MCPTool`:

```json
{
  "jsonrpc": "2.0",
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Finds the following scenes:\n1. Homes of the Queens - address: 4th Street in front of the View Mountain, East Side\n2. Sky Park - Address: East City Skyline Road\n..."
      }
    ]
  }
}
```

`MCPTool`Receives a response, extracts text content, and returns to Agent. Agent continues to generate the final response by using this result as an output to be used as a tool.

This process looks complicated, but for Agent, it just needs to know that there's a name.`amap_maps_text_search`. All bottom details are covered by MCP protocols and`MCPTool`It's sealed.

### 4.3 Sharing MCP Examples

In our multiAgent system, there are three Agents that need to use the tools of the Gothic map. So each Agent should create its own.`MCPTool`Example, or share the same example?

If every Agent creates one`MCPTool`For example, this means that three server processes will run simultaneously. Each process will be independently called on the Gaudex Map API, which may exceed the API speed limit. And multiple processes will take over more memory and CPU resources.

It's better to have all Agent share the same.`MCPTool`Example. This requires only the start of an MCP server process, through which all API calls are made. This not only saves resources, but also better controls the API call frequency.

In code, we're in`TripPlannerAgent`, create a tectonic function`MCPTool`Examples, and then add them to the list of tools for each sub-item Agent:

```python
class TripPlannerAgent:
    def __init__(self):
        settings = get_settings()
        self.llm = HelloAgentsLLM()

        # Examples of creating shared MCP tools (only once)
        self.mcp_tool = MCPTool(
            name="amap_mcp",
            command="npx",
            args=["-y", "@sugarforever/amap-mcp-server"],
            env={"AMAP_API_KEY": settings.amap_api_key},
            auto_expand=True
        )

        # Create multiple Agents to share the same MCP tool
        self.attraction_agent = SimpleAgent(
            name="AttractionSearchAgent",
            llm=self.llm,
            system_prompt=ATTRACTION_AGENT_PROMPT
        )
        self.attraction_agent.add_tool(self.mcp_tool)  # Share

        self.weather_agent = SimpleAgent(
            name="WeatherQueryAgent",
            llm=self.llm,
            system_prompt=WEATHER_AGENT_PROMPT
        )
        self.weather_agent.add_tool(self.mcp_tool)  # Share

        self.hotel_agent = SimpleAgent(
            name="HotelAgent",
            llm=self.llm,
            system_prompt=HOTEL_AGENT_PROMPT
        )
        self.hotel_agent.add_tool(self.mcp_tool)  # Share
```

So, all three Agents can use 16 tools for the Gothic map, but only one MCP server process is running on the bottom. When we call,`TripPlannerAgent`It's...`plan_trip`In the methodology, three Agents will call the tool in turn, and all requests will be sent through the same MCP server to the Gothic Map API.

### 4.4 Unsplash Photo API Integration

In addition to the Gothic map, we need to get pictures of the attractions and make our travel plans more graphic. We use Unsplash API to search for the scenes. Note that Unsplash is a service abroad and that there are a few free-of-charge pictures APIs, so the results may not be accurate. In the actual project, the use of the required, 100 degrees or high-class POO picture APIs can be considered, but these services are usually paid for.

The integration of Unsplash API is easier. We created one.`UnsplashService`Class to cover API calls:

```python
# backend/app/services/unsplash_service.py
import requests
from typing import Optional, List, Dict
import logging

logger = logging.getLogger(__name__)

class UnsplashService:
    """Unsplash Photo Service"""

    def __init__(self, access_key: str):
        self.access_key = access_key
        self.base_url = "https://api.unsplash.com"

    def search_photos(self, query: str, per_page: int = 10) -> List[Dict]:
        """Search Pictures"""
        try:
            url = f"{self.base_url}/search/photos"
            params = {
                "query": query,
                "per_page": per_page,
                "client_id": self.access_key
            }

            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])

            # Ripshot URL
            photos = []
            for result in results:
                photos.append({
                    "url": result["urls"]["regular"],
                    "description": result.get("description", ""),
                    "photographer": result["user"]["name"]
                })

            return photos

        except Exception as e:
            logger.error(f"Could not close temporary folder: %s {e}")
            return []

    def get_photo_url(self, query: str) -> Optional[str]:
        """Get a single picture URL"""
        photos = self.search_photos(query, per_page=1)
        return photos[0].get("url") if photos else None
```

This service category provides two methods:`search_photos`Searching for multiple pictures,`get_photo_url`Get the URL for a single picture. We use this service in the API route to get a picture for each view:
```python
# backend/app/api/routes/trip.py
from app.services.unsplash_service import UnsplashService

unsplash_service = UnsplashService(settings.unsplash_access_key)

@router.post("/plan", response_model=TripPlan)
async def create_trip_plan(request: TripPlanRequest) -> TripPlan:
    # Generate travel plans
    trip_plan = trip_planner_agent.plan_trip(request)

    # Fetch pictures for each view
    for day in trip_plan.days:
        for attraction in day.attractions:
            if not attraction.image_url:
                image_url = unsplash_service.get_photo_url(
                    f"{attraction.name} {trip_plan.city}"
                )
                attraction.image_url = image_url

    return trip_plan
```

Note that we do not encapsulate Unsplash as a Tool or MCP tool, but rather call directly in the API route. This is because photo searches do not require Agent's smart decision-making, but a simple data enhancement step. If you want Agent to be able to decide whether to need a picture or choose a different source of the picture, you can consider encapsing it as Tool.

## 5 Front-end development details

### 5.1 Separated Web architecture

Before starting the front-end development, we need to understand the architecture model for modern Web applications. In early Web development, the front-end and back-ends were mixed, such as PHPs, JSPs, HTML templates and business logic codes were written in the same file. This was convenient in small projects, but many problems were encountered in large projects: the front-end and back-end developers needed frequent coordination, the code was difficult to reuse, and testing difficulties were encountered.

Modern Web Applications for Universal Use<strong>Separate Back and Back</strong>. The backend is responsible for providing only the API interface and returning data in JSON format. The front end is an independent application, which requests a backend API to be called by HTTP to get the data back. This structure has several obvious advantages: the front and backend can be developed independently, deployed independently, tested independently; the front end can be a Web application, mobile application or desktop application, all using the same backend API; the front end can provide a better user experience using a modern framework and tool chain.

In our Smart Travel Assistant project, the back end was achieved with Python and FastAPI, providing a core API interface`POST /api/trip/plan`. The front end was achieved with Vue 3 and TypeScript, a single-page application (SPA), where users fill out forms in browsers, click"Start planning."button, the front end sends HTTP requests to the back, waits for a response, and then renders the result page. Throughout the process, the page is not refreshed and the user experience is fluid.

The selection of the front-end technology stacks requires several factors to be taken into account: development efficiency, performance, ecosystems, learning curves. As shown in table 2, the following technologies have been selected:

<div align="center">
  <p>Table 2 Front-end technology vault</p>
  <img src="https://raw.githubusercontent.com/datawhalechina/Hello-Agents/main/docs/images/13-figures/13-table-2.png" alt="" width="85%"/>
</div>

The structure of the catalogue of the project is as follows:
```
frontend/
├── src/
│   ├── views/              # Page Component
│   │   ├── Home.vue        # First page (forms)
│   │   └── Result.vue      # Result Page
│   ├── services/           # API services
│   │   └── api.ts
│   ├── types/              # Type definition
│   │   └── index.ts
│   ├── router/             # Route Configuration
│   │   └── index.ts
│   ├── App.vue
│   └── main.ts
├── package.json
├── vite.config.ts
└── tsconfig.json
```

of which`views`The directories store page components,`services`Directory contains API call logic,`types`Directory store Type definition for TypeScript,`router`The directory contains the route configuration.

### 5.2 Definition of type

In Section 2, we defined data models at the back end using Pydantic, for example.`Location`, `Attraction`, `DayPlan`, `TripPlan`Wait. At the front end, we need to define the type of TypeScript.

Let's see how we define these types. First, the basics.`Location`Type, indicating coordinates of longitude:

```typescript
// frontend/src/types/index.ts
export interface Location {
  longitude: number
  latitude: number
}
```

This type definition corresponds fully to the Pydantic model of the back end. Note that TypeScript is used`interface`Keyword definition type, field type separated by colon, does not require default value.

And here's the thing.`Attraction`type, which indicates the location information:

```typescript
export interface Attraction {
  name: string
  address: string
  location: Location
  visit_duration: number
  description: string
  category?: string
  rating?: number
  image_url?: string
  ticket_price?: number
}
```

Watch it here.`Location`Type as field type, this is the embedded type. Question mark`?`is an optional field, corresponding to the backend of the Pydantic model`Optional`.

Like, we define it.`Meal`, `Hotel`, `Budget`, `WeatherInfo`Like type. The last one is top floor.`TripPlan`Type:

```typescript
export interface TripPlan {
  city: string
  start_date: string
  end_date: string
  days: DayPlan[]
  weather_info: WeatherInfo[]
  overall_suggestions: string
  budget?: Budget
}
```

And the type of request.`TripPlanRequest`, the request model for the back end:

```typescript
export interface TripPlanRequest {
  city: string
  start_date: string
  end_date: string
  days: number
  preferences: string
  budget: string
  transportation: string
  accommodation: string
}
```

What's the use of these types of definitions? First, when we call API, TypeScript will check the data we're transmitting for conformity.`TripPlanRequest`Type. If we accidentally put`days`Written as a string, TypeScript will immediately report the error. Second, when we receive the API response, TypeScript will check the response data for conformity.`TripPlan`Type. If the data structure of the backend changes, the front end will immediately find out. Finally, IDE can provide code completion according to type definition, and we enter`tripPlan.`, the IDE automatically lists all available fields.

### 5.3 API Service Envelope

With a definition of type, we can encapsulate API calls. We create one`api.ts`File, send HTTP requests with Axios:

```typescript
import axios from 'axios'
import type { TripPlanRequest,TripPlan } from '../types'

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 120000, // 2The minutes are running out.
  headers: {
    'Content-Type': 'application/json'
  }
})
```

Here we have created an example of the Axios, which is configured with a base URL, time overtime and request head. Why set the timeout to 2 minutes? Because generating a travel plan requires multiple Agent calls, each Agent calls LLMM and the external API, the whole process may take 10-30 seconds. If the timeout is too short, the request will be interrupted.

The interceptor can perform some generic logic before the request is sent and after the response is received, such as log log recording, error processing, authentication, etc.:

```typescript
// Request interceptor.
api.interceptors.request.use(
  config => {
    console.log('Send request:',config)
    return config
  },
  error => Promise.reject(error)
)

// Response interceptor.
api.interceptors.response.use(
  response => {
    console.log('Response received:',response)
    return response
  },
  error => {
    console.error('Request failed:',error)
    return Promise.reject(error)
  }
)
```

Finally, we define the API function, which is the only entry for the front-end call backend:

```typescript
// Generate travel plans
export const generateTripPlan = async (request: TripPlanRequest): Promise<TripPlan> => {
  const response = await api.post<TripPlan>('/trip/plan',request)
  return response.data
}
```

Note the type of signature of this function: the parameter is`TripPlanRequest`Type, return value is`Promise<TripPlan>`Type. This means that TypeScript will check whether the parameters passed by the caller are in line with the requirements and will check whether the return values are being used correctly.

### 5.4 Home Form Design

Home page is the user's entry and contains a form to enable the user to fill in the travel requirements. We use the Common API for Vue 3 to organize the code:

```vue
<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import { generateTripPlan } from '@/services/api'
import type { TripPlanRequest } from '@/types'

const router = useRouter()
const loading = ref(false)
const loadingProgress = ref(0)
const loadingStatus = ref('')

const formData = ref<TripPlanRequest>({
  city: '',
  start_date: '',
  end_date: '',
  days: 3,
  preferences: 'History and culture',
  budget: 'Medium',
  transportation: 'Public transport',
  accommodation: 'Economic Hotel'
})
</script>
```

Here we use it.`ref`to create a responsive variable.`formData`It's form data. Type is`TripPlanRequest`.`loading`This means that it is being loaded.`loadingProgress`This post is part of our special coverage Global Voices 2011.`loadingStatus`indicates that you load the status text.

The logic behind the submission of the forms is as follows:

```typescript
const handleSubmit = async () => {
  loading.value = true
  loadingProgress.value = 0

  // Simulate progress update
  const progressInterval = setInterval(() => {
    if (loadingProgress.value < 90) {
      loadingProgress.value += 10
      if (loadingProgress.value <= 30) loadingStatus.value = 'Zoo, looking for the view...'
      else if (loadingProgress.value <= 50) loadingStatus.value = '⁇  Querying weather...'
      else if (loadingProgress.value <= 70) loadingStatus.value = 'Zilong, recommending a hotel...'
      else loadingStatus.value = '⁇  Generating schedule...'
    }
  },500)

  try {
    const response = await generateTripPlan(formData.value)
    clearInterval(progressInterval)
    loadingProgress.value = 100
    router.push({ name: 'result',state: { tripPlan: response } })
  } catch (error) {
    clearInterval(progressInterval)
    message.error('Failed to generate plan, try again')
  } finally {
    loading.value = false
  }
}
```

This code did a few things. First, set it up.`loading`For true, show the loading status. Then you start a timer to update the progressbar and status text every 500 millisecond. This is a simulation because we can't know exactly how the back end is being processed. But this allows users to know that the system is working, not stuck.

Here we go. Call.`generateTripPlan`Function to send API request. This is a step-by-step operation that we use`await`Waits for a response. If the request is successful, clear the timer, set 100% progress, then jump to the result page and pass the travel plan data over. If the request fails, show the wrong message. Finally, set whether it is successful or not.`loading`is false, hides the loading state.

Template part with an Ant Design Vue component:

```vue
<template>
  <div class="home-container">
    <div class="page-header">
      <h1 class="page-title">✈️ Smart Travel Assistant</h1>
      <p class="page-subtitle">Based onAIPersonalized travel planning</p>
    </div>

    <a-card class="form-card">
      <a-form :model="formData" @finish="handleSubmit">
        <a-form-item label="City of destination" name="city" :rules="[{ required: true }]">
          <a-input v-model:value="formData.city" placeholder="For example: Beijing" />
        </a-form-item>

        <!-- More Table Items... -->

        <a-form-item>
          <a-button type="primary" html-type="submit" size="large" :loading="loading">
            Start planning.
          </a-button>
        </a-form-item>

        <!-- Load progress bar -->
        <a-form-item v-if="loading">
          <a-progress :percent="loadingProgress" status="active" />
          <p>{{ loadingStatus }}</p>
        </a-form-item>
      </a-form>
    </a-card>
  </div>
</template>
```

Attention.`v-model:value`command, it binds data in two directions. When the user enters the contents in the input box, you can enter the data.`formData.city`It's automatically updated. When`formData.city`, the contents of the input box are automatically updated.

### 5.5 Result Page Presentation

Result is at the heart of the application, showing the resulting travel plan. The page contains several sections: an overview of the trip, budget details, map visualization, daily travel details, and weather information.

First, the map is visualized. We use the Gauteur map, JS API, to indicate the location of the site on the map:

```typescript
import AMapLoader from '@amap/amap-jsapi-loader'

const initMap = async () => {
  const AMap = await AMapLoader.load({
    key: 'your_amap_web_key',
    version: '2.0'
  })

  map = new AMap.Map('amap-container',{
    zoom: 12,
    center: [116.397128,39.916527]
  })

  // Add View Mark
  tripPlan.value.days.forEach((day) => {
    day.attractions.forEach((attraction,index) => {
      const marker = new AMap.Marker({
        position: [attraction.location.longitude,attraction.location.latitude],
        title: attraction.name,
        label: { content: `${index + 1}`,direction: 'top' }
      })
      map.add(marker)
    })
  })
}
```

This code first loads the Gaudd map SDK, then creates the map example, lasts through all the scenes, creating a mark for each view (Marker). The mark is the longitude coordinates of the view, which are from the back end.`Attraction`from the object.

Export function use`html2canvas`and`jsPDF`The library.`html2canvas`You can convert the DOM element to Canvas, and then we can export Canvas to a picture or PDF:

```typescript
import html2canvas from 'html2canvas'
import jsPDF from 'jspdf'

// Export as Picture
const exportAsImage = async () => {
  const element = document.getElementById('trip-plan-content')
  const canvas = await html2canvas(element,{ scale: 2 })
  const link = document.createElement('a')
  link.download = `${tripPlan.value.city}Travel plans.png`
  link.href = canvas.toDataURL()
  link.click()
}

// Export AsPDF
const exportAsPDF = async () => {
  const element = document.getElementById('trip-plan-content')
  const canvas = await html2canvas(element,{ scale: 2 })
  const imgData = canvas.toDataURL('image/png')
  const pdf = new jsPDF('p','mm','a4')
  const imgWidth = 210
  const imgHeight = (canvas.height * imgWidth) / canvas.width
  pdf.addImage(imgData,'PNG',0,0,imgWidth,imgHeight)
  pdf.save(`${tripPlan.value.city}Travel plans.pdf`)
}
```

With these front-end techniques, we have a full Web application. Users can fill out forms in browsers, submit requests, wait for AI to generate a travel plan, then look at the detailed itinerary, see the location of the view on the map, and export it as a picture or PDF. The whole process is natural, and this is the glamour of modern Web applications.

## 6 Detailed functionality

This section describes the achievement of the core functions of the Smart Travel Assistant, including budget calculations, loading progress bars, process editing, export functions and side navigation.

### 6.1 Budget calculation function

The budget is a very important consideration in planning a trip. Users need to know how much it costs, and where it costs. Our smart travel assistant provides automatic budget calculation, dividing costs into four main categories: spot tickets, hotel accommodation, catering and transportation.

Where does the logic of budget calculations work? We choose to do it in the back end of PlannerAgent. Why not at the front end? Because budget estimates require information based on the location's ticket prices, hotel price ranges, catering standards, etc., that PlannerAgent acquired at the time of the process. If we calculate at the front end, these logics need to be repeated and may not be accurate.

In PlannerAgent 's hint, we specifically request LLM to generate budget information:

```python
PLANNER_AGENT_PROMPT = """
You're a travel planner.

**Output format:**
Strictly follow the following:JSONFormat returns:
{
  ...
  "budget": {
    "total_attractions": 180,
    "total_hotels": 1200,
    "total_meals": 480,
    "total_transportation": 200,
    "total": 2060
  }
}

**Planning requirements:**
...
7. Include budget information,Estimates based on site tickets, hotel prices, catering standards and mode of transportation
"""
```

LLM estimates the cost of each item based on the location, hotel, catering arrangements in the trip. For example, if the trip includes the palace (60 dollars), the altar (15 dollars), the garden (30 dollars), the total cost of the ticket is 105 dollars. If the trip is three days and two nights, the hotel is an economic type (300 dollars per night), the total cost of the hotel is 600 dollars.

At the front end, we use the Ant Design Vue's Statistic component to display budget information. This component is dedicated to displaying statistics, supporting digital animation, prefixing, custom styles, etc.:

```vue
<a-card v-if="tripPlan.budget" title="Budget breakdown">
  <a-row :gutter="16">
    <a-col :span="6">
      <a-statistic title="The tickets for the view." :value="tripPlan.budget.total_attractions" suffix="Dollar" />
    </a-col>
    <a-col :span="6">
      <a-statistic title="Hotel accommodation" :value="tripPlan.budget.total_hotels" suffix="Dollar" />
    </a-col>
    <a-col :span="6">
      <a-statistic title="Catering costs" :value="tripPlan.budget.total_meals" suffix="Dollar" />
    </a-col>
    <a-col :span="6">
      <a-statistic title="Transportation costs" :value="tripPlan.budget.total_transportation" suffix="Dollar" />
    </a-col>
  </a-row>
  <a-divider />
  <a-row>
    <a-col :span="24" style="text-align: center;">
      <a-statistic
        title="Total estimated cost"
        :value="tripPlan.budget.total"
        suffix="Dollar"
        :value-style="{ color: '#cf1322',fontSize: '32px',fontWeight: 'bold' }"
      />
    </a-col>
  </a-row>
</a-card>
```

This code uses a grid layout.`a-row`and`a-col`) shows four costs in parallel.`a-statistic`component, show the title and value. Lastly, use a partition line (in the column).`a-divider`) Separated, the total cost is shown below, highlighted in red large fonts.

Attention.`v-if="tripPlan.budget"`This condition is rendered. Because budget information is optional (defined in the Pydantic model)`Optional[Budget]`) If LLM does not generate budget information, this card will not be displayed. This reflects the error in processing data at the front end.

### 6.2 Load progress bar

Generating a travel plan is a time-consuming operation. The backend needs to call the AATCSearchAgent, WeatherQueryAgent, HotelAgent and PlannerAgent, each Agent calls LLM and the external API. The whole process may take 10-30 seconds. If the user clicks, the user will have to call the LLM and the external API."Start planning."button, the page does not receive any feedback, and the user thinks the system is stuck and may refresh the page or repeat the click.

To enhance user experience, we add loads of progress bars and status alerts. Now it's just a simulation of progress, so that users can know that the system is working.

```typescript
const loading = ref(false)
const loadingProgress = ref(0)
const loadingStatus = ref('')

const handleSubmit = async () => {
  loading.value = true
  loadingProgress.value = 0

  // Simulate progress update
  const progressInterval = setInterval(() => {
    if (loadingProgress.value < 90) {
      loadingProgress.value += 10
      if (loadingProgress.value <= 30) loadingStatus.value = 'Zoo, looking for the view...'
      else if (loadingProgress.value <= 50) loadingStatus.value = '⁇  Querying weather...'
      else if (loadingProgress.value <= 70) loadingStatus.value = 'Zilong, recommending a hotel...'
      else loadingStatus.value = '⁇  Generating schedule...'
    }
  }, 500)

  try {
    const response = await generateTripPlan(formData.value)
    clearInterval(progressInterval)
    loadingProgress.value = 100
    loadingStatus.value = 'Zip, finish!'
    router.push({ name: 'result', state: { tripPlan: response } })
  } catch (error) {
    clearInterval(progressInterval)
    message.error('Failed to generate plan')
  } finally {
    loading.value = false
  }
}
```

### 6.3 Process editing function

AI's generated travel plan, though smart, may not fully meet the user's personal needs. For example, users may not like a view and want to delete it; or they may want to reorder the view. We provide process editing to allow users to customize the process.

The core of the editorial function is:<strong>Status Management</strong>. We need to maintain two states: the current schedule and the original schedule. When users enter editing mode, we save a copy of the original plan. If users cancel editing, restore the original plan. If users save changes, update the current plan:

```typescript
const editMode = ref(false)
const originalPlan = ref<TripPlan | null>(null)

// Enter Edit Mode
const toggleEditMode = () => {
  editMode.value = true
  originalPlan.value = JSON.parse(JSON.stringify(tripPlan.value))
}
```

Watch it here.`JSON.parse(JSON.stringify(...))`To copy the object in depth. Why not give it directly? Because JavaScript is for the type of reference, if the value is directly given.`originalPlan`and`tripPlan`A deep copy can create a fully independent copy.

The logic of moving the view is to exchange the position of two elements in the array:

```typescript
// Move View
const moveAttraction = (dayIndex: number,attractionIndex: number,direction: 'up' | 'down') => {
  const attractions = tripPlan.value.days[dayIndex].attractions
  const newIndex = direction === 'up' ? attractionIndex - 1 : attractionIndex + 1

  if (newIndex >= 0 && newIndex < attractions.length) {
    [attractions[attractionIndex],attractions[newIndex]] =
    [attractions[newIndex],attractions[attractionIndex]]
  }
}
```

Here you can exchange two elements using the deconstructive value syntax of ES6.`[a,b] = [b,a]`It's a very elegant exchange, and no temporary variables are required.

Remove the array of view points used`splice`Methodology:

```typescript
// Remove View
const deleteAttraction = (dayIndex: number,attractionIndex: number) => {
  tripPlan.value.days[dayIndex].attractions.splice(attractionIndex,1)
}
```

When saving changes, we need to re-initiate the map because the location of the site may change:

```typescript
// Save Changes
const saveChanges = () => {
  editMode.value = false
  message.success('Change saved')
  initMap()  // Re-introduce Maps
}

// Cancel Edit
const cancelEdit = () => {
  if (originalPlan.value) {
    tripPlan.value = originalPlan.value
  }
  editMode.value = false
}
```

In the template, we're based on`editMode`. In editing mode, the buttons that move up, down and delete are shown next to each view:

```vue
<div v-if="editMode" class="edit-buttons">
  <a-button size="small" @click="moveAttraction(dayIndex,index,'up')">Move Up</a-button>
  <a-button size="small" @click="moveAttraction(dayIndex,index,'down')">Move Down</a-button>
  <a-button size="small" danger @click="deleteAttraction(dayIndex,index)">Remove the service</a-button>
</div>
```

### 6.4 Export function

When users generate a satisfactory travel plan, they may want to save it or share it with their friends. We offer two ways to export it: to export it to pictures and to export it to PDF.

The core of the export function is:`html2canvas`library. This library can convert the DOM element to Canvas, and then we can export Canvas to a picture. But here's a technical difficulty: the map is republished with Canvas, and...`html2canvas`There is a compatibility problem in handling embedded Canvas.

We have tried a variety of solutions, including the conversion of maps into pictures before they are exported, but this solution has not been fully resolved due to the Canvas rendering mechanism of the Gaudex map and the cross-domain limitations. In the practical projects, the following alternatives may need to be considered:

1. <strong>Static Maps Using Gaudd Maps API</strong>: Call`maps_staticmap`Tools to generate static map images instead of dynamic maps
2. <strong>Separate Export</strong>: Maps and process contents are exported separately and eventually merged at the back end
3. <strong>Use screenshot services</strong>: Screenshot of service end using headless browsers such as Puppeteer
4. <strong>Simplify export content</strong>: Hide maps while exporting, export text only

We are currently working on a simplified approach, which temporarily hides the map section while exporting, and only exports textual and spot information from the process. While this is not the ideal option, it ensures the availability of the export function.

The logic of exporting to a picture is simple:

```typescript
import html2canvas from 'html2canvas'

const exportAsImage = async () => {
  const element = document.getElementById('trip-plan-content')
  if (!element) return

  const canvas = await html2canvas(element,{
    backgroundColor: '#ffffff',
    scale: 2,
    useCORS: true
  })

  const link = document.createElement('a')
  link.download = `${tripPlan.value.city}Travel plans.png`
  link.href = canvas.toDataURL('image/png')
  link.click()
  message.success('Export succeeded!')
}
```

`scale: 2`This means using a 2-fold resolution, so that the exported picture is clearer.`useCORS: true`Allows cross-domain loading of pictures, which is important for view pictures (from Unsplash).

Export to PDF requires additional steps: convert to Canvas, convert to pictures, and then add to PDF:

```typescript
import jsPDF from 'jspdf'

const exportAsPDF = async () => {
  // Get the map first.
  await captureMapImage()

  const element = document.getElementById('trip-plan-content')
  if (!element) return

  const canvas = await html2canvas(element,{
    backgroundColor: '#ffffff',
    scale: 2,
    useCORS: true,
    allowTaint: true
  })

  // Restore Map
  restoreMap()

  const pdf = new jsPDF('p','mm','a4')
  const imgData = canvas.toDataURL('image/png')
  const imgWidth = 210  // A4Width
  const imgHeight = (canvas.height * imgWidth) / canvas.width

  pdf.addImage(imgData,'PNG',0,0,imgWidth,imgHeight)
  pdf.save(`${tripPlan.value.city}Travel plans.pdf`)
  message.success('Export succeeded!')
}
```

This is where the height of the picture is calculated and the width ratio is maintained. The width of the A4 paper is 210 mm, and we calculate the corresponding height based on the width of the Canvas.

### 6.5 Side navigation and anchor jump

Result has a wide range of content, including process overviews, budget details, maps, daily travels, weather information, etc. If the user wants to jump quickly to a certain part, it needs to roll a long distance. We provide side navigation and anchor jumps to allow the user to quickly locate.

Menu component for side navigation using Ant Design Vue:

```vue
<a-menu
  v-model:selectedKeys="[activeSection]"
  mode="inline"
  @click="scrollToSection"
>
  <a-menu-item key="overview">📋 Overview of the process</a-menu-item>
  <a-menu-item key="budget">💰 Budget breakdown</a-menu-item>
  <a-menu-item key="map">🗺️ Maps</a-menu-item>
  <a-menu-item key="days">📅 Daily itinerary</a-menu-item>
  <a-menu-item key="weather">🌤️ Weather</a-menu-item>
</a-menu>
```

When clicking on menu item, call`scrollToSection`Function:

```typescript
const activeSection = ref('overview')

// Scroll to the specified area
const scrollToSection = ({ key }: { key: string }) => {
  activeSection.value = key
  const element = document.getElementById(key)
  if (element) {
    element.scrollIntoView({ behavior: 'smooth',block: 'start' })
  }
}
```

`scrollIntoView`It's an API from the browser that can roll the elements to the visual area.`behavior: 'smooth'`is a smooth scroll, not an instant jump.`block: 'start'`is the top alignment of the element to the top of the visual area.

In each section of the page, we need to add corresponding id:

```vue
<div id="overview">
  <!-- Overview of the process -->
</div>

<div id="budget">
  <!-- Detailed budget -->
</div>

<div id="map">
  <!-- Map content -->
</div>
```

In this way, when a user clicks on a side navigation menu item, the page is smoothed to the corresponding section.

Through these features, our smart travel assistants are not only able to generate travel plans, but also provide rich interactive features: budget calculations inform users about costs, load progress bars to stop anxiety, schedule editing to make plans more responsive to individual needs, export features to allow plans to be shared and preserved, and side navigation to allow long pages to be viewed. These functions form a complete, user-friendly, practical web application.

## 7 Concluding remarks

Congratulations on your chapter 13 studies!

Through this chapter, you have learned not only how to build a complete smart travel assistant application, but also, and more importantly, how to master:

1. <strong>System design thinking</strong>: How to break complex issues into simple tasks
2. <strong>Engineering practical capacity</strong>: How to translate theoretical knowledge into operational codes
3. <strong>Full-house capacity development.</strong>: How to integrate the front-end technology vault
4. <strong>AI Application Development</strong>: How to use LLM to construct a practical application

This project is a starting point, not a finish. You can build on this project:

- Add More Functions
- Optimizing user experience
- Expansion to other areas (e.g. smart shopping assistants, smart learning assistants, etc.)
- Deployment to production environment, real users of services

The best way to learn is practice. It is not just to read code, but to change, expand, and optimize. Each practice gives you a better understanding of multiple Agent systems.

Good luck on the AI application development path!
