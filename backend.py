import requests
from pathlib import Path

WMO_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}

IMAGE_DIR = Path("images")
IMAGE_DICT = {img.stem: f"images\\{img.name}" for img in IMAGE_DIR.glob("*.jpeg")}


def get_data(place, day_to_forecast):
    # Fixed endpoint for the Forecast API
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {"name": place, "count": 1, "language": "en", "format": "json"}
    geo_response = requests.get(geo_url, params=geo_params)
    location_data = geo_response.json()
    lat = location_data["results"][0]["latitude"]
    lon = location_data["results"][0]["longitude"]
    name = location_data["results"][0]["name"]
    # location_data["results"][0] ---> "latitude", "longitude"
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "timezone": "auto",
        "forecast_days": day_to_forecast,
        "hourly": ["temperature_2m", "weather_code"],
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data, name


get_data(day_to_forecast=1, place="Nth")
