import os
from langchain_core.tools import Tool
from langchain_community.utilities import OpenWeatherMapAPIWrapper

os.environ["OPENWEATHERMAP_API_KEY"] = "2d0568088fb83542f6ce76fdbd5d489b"

def get_weather(location):
    weather = OpenWeatherMapAPIWrapper()
    weather_data = weather.run(location)
    return weather_data

weather = Tool(
    name="Weather",
    func= get_weather,
    description="Fetches real-time weather information for a given location."
)
