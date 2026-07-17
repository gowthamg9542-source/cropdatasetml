import os
import random
import requests


class WeatherService:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, location="New Delhi"):
        if self.api_key:
            weather = self._fetch_openweather(location)
            if weather:
                return weather
        return self._simulate_weather(location)

    def _fetch_openweather(self, location):
        try:
            response = requests.get(
                self.base_url,
                params={
                    "q": location,
                    "appid": self.api_key,
                    "units": "metric",
                },
                timeout=10,
            )
            data = response.json()
            if response.status_code != 200:
                return None
            return {
                "location": f"{data['name']}, {data['sys']['country']}",
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "source": "OpenWeatherMap",
            }
        except Exception:
            return None

    def _simulate_weather(self, location):
        sample_conditions = [
            (26, 70, "partly cloudy"),
            (22, 85, "light rain"),
            (30, 45, "sunny"),
            (18, 90, "foggy"),
        ]
        temp, humidity, description = random.choice(sample_conditions)
        return {
            "location": location,
            "temperature": temp,
            "humidity": humidity,
            "description": description,
            "source": "Simulated data",
        }
