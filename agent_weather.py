"""Live weather for the course cities when no OpenWeather key is configured."""
import requests

CITIES = {
    "beijing": (39.90, 116.40), "xian": (34.34, 108.94),
    "hangzhou": (30.27, 120.15), "nanchang": (28.68, 115.86),
    "tianjin": (39.12, 117.20), "shijiazhuang": (38.04, 114.51),
    "shanghai": (31.23, 121.47), "shenzhen": (22.54, 114.06),
    "guangzhou": (23.13, 113.26),
}


def course_weather(city):
    """Get current conditions from Open-Meteo for a city in the exercises."""
    key = city.split(",")[0].lower().strip().replace("'", "").replace(" ", "")
    if key not in CITIES:
        return {"city": city, "error": "Use an English city name from the course list."}
    lat, lon = CITIES[key]
    try:
        response = requests.get("https://api.open-meteo.com/v1/forecast", params={
            "latitude": lat, "longitude": lon,
            "current": "temperature_2m,weather_code", "timezone": "Asia/Shanghai",
        }, timeout=10)
        response.raise_for_status()
        data = response.json()
        return {"city": city, "source": "Open-Meteo", "timezone": data["timezone"],
                "units": data["current_units"], "current": data["current"]}
    except (requests.RequestException, ValueError, KeyError):
        return {"city": city, "error": "No weather data available."}
