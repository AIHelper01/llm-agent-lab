"""Two weather tools for the Function Calling to MCP lesson."""
import os
from datetime import datetime, timezone

import requests
from mcp.server.fastmcp import FastMCP
from starlette.responses import JSONResponse

mcp = FastMCP("w-WeatherLab", host="0.0.0.0", port=8000)


def fetch(endpoint: str, location: str) -> dict:
    key = os.environ["OPENWEATHER_API_KEY"]
    url = f"https://api.openweathermap.org/data/2.5/{endpoint}"
    params = {"q": location, "appid": key, "units": "metric", "lang": "en"}
    try:
        response = requests.get(url, params=params, timeout=12)
        if response.status_code != 200:
            raise ValueError(f"OpenWeather HTTP {response.status_code}")
        return response.json()
    except requests.RequestException:
        raise RuntimeError("OpenWeather request failed") from None


def reading(item: dict) -> dict:
    return {
        "utc": datetime.fromtimestamp(item["dt"], timezone.utc).isoformat(),
        "temp_c": item["main"]["temp"],
        "sky": item["weather"][0]["description"],
    }


@mcp.tool()
def get_weather(location: str) -> dict:
    """Get current weather for a city, for example Beijing."""
    data = fetch("weather", location)
    return {"city": data["name"], "current": reading(data)}


@mcp.tool()
def get_forecast(location: str) -> dict:
    """Get the next three forecast times for a city, three hours apart."""
    data = fetch("forecast", location)
    return {"city": data["city"]["name"],
            "forecast": [reading(item) for item in data["list"][:3]]}


@mcp.custom_route("/health", methods=["GET"])
async def health(request):
    return JSONResponse({"ok": True})


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
