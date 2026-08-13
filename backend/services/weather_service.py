import os
import httpx
from typing import Dict, Any
from config import OPENWEATHER_API_KEY


def get_weather_advice(temp: float, humidity: int, wind: float, rain: float, condition: str) -> str:
    """Generates actionable agricultural advice based on current weather parameters."""
    if temp > 36:
        return "⚠️ High heat alert: Increase irrigation frequency and avoid midday spraying to prevent evaporation loss."
    elif temp < 12:
        return "❄️ Cold alert: Protect sensitive nursery crops and monitor for frost damage."
    elif rain > 5:
        return "🌧️ Heavy rain expected/recorded: Ensure proper farm field drainage to avoid waterlogging and root rot."
    elif humidity > 80:
        return "💧 High moisture alert: Favorable conditions for fungal diseases. Monitor crop foliage and reduce overhead watering."
    elif wind > 25:
        return "💨 High wind alert: Postpone fertilizer and pesticide spraying to prevent drift."
    else:
        return "🌱 Favorable weather: Normal farming activities and standard irrigation schedule recommended."


def get_weather_icon(code: int, condition: str) -> str:
    cond = condition.lower()
    if "rain" in cond or "drizzle" in cond:
        return "🌧️"
    elif "thunder" in cond or "storm" in cond:
        return "⛈️"
    elif "cloud" in cond:
        return "⛅"
    elif "clear" in cond or "sun" in cond:
        return "☀️"
    elif "snow" in cond or "frost" in cond:
        return "❄️"
    elif "mist" in cond or "fog" in cond or "haze" in cond:
        return "🌫️"
    return "🌤️"


async def fetch_weather_openweather(location: str, api_key: str) -> Dict[str, Any]:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&units=metric&appid={api_key}"
    async with httpx.AsyncClient(timeout=8.0) as client:
        resp = await client.get(url)
        if resp.status_code == 200:
            data = resp.json()
            main = data.get("main", {})
            weather_list = data.get("weather", [{}])
            wind = data.get("wind", {})
            rain_data = data.get("rain", {})
            rain_val = rain_data.get("1h", 0.0) if isinstance(rain_data, dict) else 0.0

            temp = round(float(main.get("temp", 28.0)), 1)
            feels_like = round(float(main.get("feels_like", temp)), 1)
            humidity = int(main.get("humidity", 55))
            wind_speed = round(float(wind.get("speed", 10.0)) * 3.6, 1)  # convert m/s to km/h
            condition = weather_list[0].get("main", "Clear") if weather_list else "Clear"
            icon = get_weather_icon(0, condition)
            alert = get_weather_advice(temp, humidity, wind_speed, rain_val, condition)

            return {
                "location": f"{data.get('name', location)}, {data.get('sys', {}).get('country', '')}".strip(", "),
                "temperature": temp,
                "feels_like": feels_like,
                "humidity": humidity,
                "wind_speed": wind_speed,
                "rain": rain_val,
                "condition": condition,
                "icon": icon,
                "alert": alert,
                "source": "OpenWeatherMap Live API"
            }
        else:
            raise ValueError(f"OpenWeather returned status {resp.status_code}")


async def fetch_weather_openmeteo(location: str) -> Dict[str, Any]:
    """Free, keyless live meteorological API for worldwide agricultural locations."""
    # Step 1: Geocode city name to lat/lon
    # Clean query (e.g. "Narsapur, Telangana" -> "Narsapur")
    city = location.split(",")[0].strip()
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"

    lat, lon, place_name = 17.74, 78.17, location  # Default Narsapur coords if search fails
    async with httpx.AsyncClient(timeout=8.0) as client:
        try:
            geo_resp = await client.get(geo_url)
            if geo_resp.status_code == 200:
                geo_data = geo_resp.json()
                results = geo_data.get("results", [])
                if results:
                    lat = results[0]["latitude"]
                    lon = results[0]["longitude"]
                    place_name = f"{results[0].get('name', city)}, {results[0].get('admin1', '')}, {results[0].get('country', '')}".strip(", ")
        except Exception:
            pass

        # Step 2: Fetch live weather forecast
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m"
        w_resp = await client.get(weather_url)
        if w_resp.status_code == 200:
            w_data = w_resp.json()
            curr = w_data.get("current", {})

            temp = round(float(curr.get("temperature_2m", 28.0)), 1)
            feels_like = round(float(curr.get("apparent_temperature", temp)), 1)
            humidity = int(curr.get("relative_humidity_2m", 58))
            wind_speed = round(float(curr.get("wind_speed_10m", 12.0)), 1)
            rain_val = round(float(curr.get("precipitation", 0.0)), 1)
            code = int(curr.get("weather_code", 0))

            # Map WMO weather code
            if code == 0:
                condition = "Clear Sky"
                icon = "☀️"
            elif code in [1, 2, 3]:
                condition = "Partly Cloudy"
                icon = "⛅"
            elif code in [51, 53, 55, 61, 63, 65, 80, 81]:
                condition = "Rain Showers"
                icon = "🌧️"
            elif code in [95, 96, 99]:
                condition = "Thunderstorm"
                icon = "⛈️"
            elif code in [45, 48]:
                condition = "Foggy"
                icon = "🌫️"
            else:
                condition = "Scattered Clouds"
                icon = "🌤️"

            alert = get_weather_advice(temp, humidity, wind_speed, rain_val, condition)

            return {
                "location": place_name if place_name else location,
                "temperature": temp,
                "feels_like": feels_like,
                "humidity": humidity,
                "wind_speed": wind_speed,
                "rain": rain_val,
                "condition": condition,
                "icon": icon,
                "alert": alert,
                "source": "Open-Meteo Realtime Global Meteorological API"
            }
        else:
            raise ValueError(f"Open-Meteo returned status {w_resp.status_code}")


def get_fallback_weather(location: str) -> Dict[str, Any]:
    """Deterministic fallback for offline or network issues."""
    temp = 29.5
    humidity = 58
    wind = 11.2
    rain = 0.0
    condition = "Partly Sunny"
    icon = "🌤️"
    alert = get_weather_advice(temp, humidity, wind, rain, condition)

    return {
        "location": location if location else "Farm Location (Telangana, India)",
        "temperature": temp,
        "feels_like": 31.0,
        "humidity": humidity,
        "wind_speed": wind,
        "rain": rain,
        "condition": condition,
        "icon": icon,
        "alert": alert,
        "source": "Prototype Agricultural Weather Simulation"
    }


async def get_weather_for_location(location: str) -> Dict[str, Any]:
    clean_loc = location.strip() if location else "Narsapur, Telangana"

    # 1. Try OpenWeatherMap if key is available
    if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "YOUR_OPENWEATHER_API_KEY":
        try:
            return await fetch_weather_openweather(clean_loc, OPENWEATHER_API_KEY)
        except Exception:
            pass

    # 2. Try Open-Meteo Realtime (Free, Keyless live weather)
    try:
        return await fetch_weather_openmeteo(clean_loc)
    except Exception:
        pass

    # 3. Fallback
    return get_fallback_weather(clean_loc)
