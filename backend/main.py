from datetime import datetime
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

# Load envirnoment variables (API-Key)
load_dotenv()
OW_API = os.getenv("OW_API")
URL = "https://api.openweathermap.org/data/2.5/forecast"

# Initialize FastAPI App
app = FastAPI()

# Enable CORS so the browser allows requests from our frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize GET 127.0.0.1/weather/{city} <= 5 day Weather Forecast JSON
@app.get("/weather/{city}")
def get_weather(city: str):

    print(f"[INFO] Weather GET request received for city: '{city}'")

    # OpenWeatherAPI Request with Parameters
    params = {
        "q": city,
        "appid": OW_API,
        "units": "metric",
        "lang": "de",
    }
    response = requests.get(URL, params=params)
    response.raise_for_status()
    weather = response.json()

    city_name = weather["city"]["name"] # Get the right city name in german (f. e. writed in english -> answer in german Cologne->Köln)
    forecast_list = weather["list"] # Putting the forecast list from the response into a local variable

    five_days = [] # A list to collect weather forecasts for current and the next 4 day(s)

    for entry in forecast_list:
        # Collect only 12PM Weather Entries
        if "12:00:00" in entry["dt_txt"]:
            day_data = build_response(entry)
            five_days.append(day_data)

    print(f"[INFO] Successfully built {len(five_days)} forecast days for '{city_name}'.")

    return {city_name: five_days}

# Build our response from OpenWeathers response x_x
def build_response(payload: dict) -> dict:
  main = payload["main"]
  weather = payload["weather"][0]
  # Returning a nice JSON
  return {
      "date": datetime.fromtimestamp(payload["dt"]).strftime("%d.%m.%Y"),
      "condition": {
          "type": get_weather_condition(weather["id"]),
          "description": weather["description"],
      },
      "temperature": {
          "current": round(main["temp"], 1),
          "max": round(main["temp_max"], 1),
          "min": round(main["temp_min"], 1),
          "feels_like": round(main["feels_like"], 1),
      },
      "humidity": main["humidity"],
      "wind_speed": payload["wind"]["speed"],
      "rain_probability": round(payload.get("pop", 0) * 100),
  }

# Gets the weather type or kind from the weather id
def get_weather_condition(weather_id: int) -> str:
  if 200 <= weather_id <= 232: return "Gewitter" # see https://openweathermap.org/api/weather-conditions#Weather-Condition-Codes-2
  elif 300 <= weather_id <= 321: return "Nieselregen"
  elif 500 <= weather_id <= 531: return "Regen"
  elif 600 <= weather_id <= 622: return "Schnee"
  elif 701 <= weather_id <= 771: return "Nebel"
  elif weather_id == 781: return "Tornado"
  elif weather_id == 800: return "Klarer Himmel"
  elif 801 <= weather_id <= 804: return "Bewölkt"
  else: return "Unbekannt"