<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/helloagents-trip-planner/README.md -->

# Run the HelloAgents trip planner

[English course](../../../README.md) · [Chinese lesson](../../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/07_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-%E6%A1%88%E4%BE%8B/helloagents-trip-planner/README.md)

Trace one request from the user interface to the backend. Check the response before you inspect how the page displays it.

**Discuss**  If the map is empty, did the backend return any locations?

---

Smart Travel Planning Assistant, based on the HelloAgents Framework, integrated the Gothic Map MCP service, providing personalized travel plan generation.

## Functional characteristics

- 🤖 **AI-driven travel planning**: SimpleAgent based on the HelloAgent framework, smartly generating detailed multi-day journeys
- 🗺️ **Gaudd Map Integration**: Access to the Gothic Map Service through MCP protocol to support site search, route planning, weather queries
- 🧠 **Smart Tool Call**: Agent automatically calls the Gothic Map MCP tool to obtain real-time POI, route and weather information
- 🎨 **Modern Frontend**Vue3 + TypeScript + Vite, Responsive Design, Fluent User Experience
- 📱 **Full function**: recommended time for accommodation, transportation, catering and site tours

## • Technology inn

### Backend
- **Frame**: HelloAgents (based on Simpson)
- **API**: FastAPI
- **MCP tool**: Map-mcp-server (Golder Map)
- **LLM**: Support multiple LLM providers (OpenAI, DeepSeek, etc.)

### Frontend
- **Frame**: Vue 3 + TypeScript
- **Build Tool**: Vite
- **UI Component Library**: Ant Design Vue
- **Map services**: JavaScript API
- **HTTP Client**: Axios

## Project structure

```
helloagents-trip-planner/
├── backend/                    # Backend Services
│   ├── app/
│   │   ├── agents/            # Agent achieved
│   │   │   └── trip_planner_agent.py
│   │   ├── api/               # FastAPI route
│   │   │   ├── main.py
│   │   │   └── routes/
│   │   │       ├── trip.py
│   │   │       └── map.py
│   │   ├── services/          # Service level
│   │   │   ├── amap_service.py
│   │   │   └── llm_service.py
│   │   ├── models/            # Data Model
│   │   │   └── schemas.py
│   │   └── config.py          # Configuration Management
│   ├── requirements.txt
│   ├── .env.example
│   └── .gitignore
├── frontend/                   # Apply Frontend
│   ├── src/
│   │   ├── components/        # Vue Component
│   │   ├── services/          # API services
│   │   ├── types/             # Type of TypeScript
│   │   └── views/             # Page View
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Zoo, start fast.

### Preconditions

- Python 3.10+
- Node.js 16+
- Gaude Map API Key (Web Service API and Web End (JS API))
- LLM API Key (OpenAI/DeepSeek etc.)

### Backend Installation

1. Enter Backend Directory
```bash
cd backend
```

2. Create virtual environments
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Installation Dependence
```bash
pip install -r requirements.txt
```

4. Configure Environment Variables
```bash
cp .env.example .env
# Edit.env files, fill in your API key
```

5. Start backend service
```bash
uvicorn app.api.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Install

1. Enter frontend directory
```bash
cd frontend
```

2. Installation Dependence
```bash
npm install
```

3. Configure Environment Variables
```bash
# Create.env files, fill in Gauteur maps Web API Key and Web-end JS API Key
cp .env.example .env
```

4. Start development server
```bash
npm run dev
```

5. Open Browser Access `http://localhost:5173`

## • Guidelines for the use of

1. On the first page, fill in the travel information:
   - City of destination
   - Travel dates and days
   - Traffic preferences
   - Accommodation preferences
   - Travel style label

2. Click"Generate travel plans"button

3. The system will:
   - Call HelloAgentsAgent to generate a preliminary plan
   - Agent automatically calls the Gothic Map MCP tool to search for sites
   - Agent's Access to Weather Information and Route Planning
   - Integration of all information generation complete process

4. View results:
   - Detailed daily itinerary
   - Site information and map tags
   - Route planning
   - Weather forecast
   - Catering recommendations

## Core achievement

### HelloAgents Agent Integration

```python
from hello_agents import SimpleAgent, HelloAgentsLLM
from hello_agents.tools import MCPTool

# MCP tool to create Gaudd maps
amap_tool = MCPTool(
    name="amap",
    server_command=["uvx", "amap-mcp-server"],
    env={"AMAP_MAPS_API_KEY": "your_api_key"},
    auto_expand=True
)

# Create Travel Planning
agent = SimpleAgent(
    name="Travel Planning Assistant",
    llm=HelloAgentsLLM(),
    system_prompt="You're a professional travel planning assistant..."
)

# Add Tool
agent.add_tool(amap_tool)
```

### MCP Tool Call

Agent can automatically call the following high-terrestrial map MCP tool:
- `maps_text_search`: Search for Viewpoint POI
- `maps_weather`: Query weather
- `maps_direction_walking_by_address`: Walking route planning
- `maps_direction_driving_by_address`: Route planning
- `maps_direction_transit_integrated_by_address`: Public transport route planning

## ⁇ API Document

Access after backend service startup `http://localhost:8000/docs` Views the full API document.

Main end:
- `POST /api/trip/plan` - Generate travel plans
- `GET /api/map/poi` - Search POI.
- `GET /api/map/weather` - Query the weather.
- `POST /api/map/route` - Planning the route.

## • Contribution guide

Welcome to Pull Request or Issue!

## Open source protocol

CC BY-NC-SA 4.0

## Acknowledgement

- [HelloAgents](https://github.com/datawhalechina/Hello-Agents) - agent course.
- [HelloAgents Framework](https://github.com/jjyaoao/HelloAgents) - Smart frame.
- [Gaudd Map Open Platform](https://lbs.amap.com/) - Map service.
- [amap-mcp-server](https://github.com/sugarforever/amap-mcp-server) - MCP server for Gaudd maps

---

**HelloAgents Smart Travel Assistant** - Make the travel plan simple and smart.
