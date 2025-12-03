# weather_fetch.py
import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()  # optional: read .env
API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    raise RuntimeError("Set OPENWEATHER_API_KEY environment variable")

BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"

def fetch_forecast_for_city(city_name, units="metric"):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": units
    }
    r = requests.get(BASE_URL, params=params)
    r.raise_for_status()
    return r.json()

def parse_forecast(json_data):
    records = []
    city = json_data.get("city", {}).get("name", "")
    for item in json_data["list"]:
        dt = datetime.fromtimestamp(item["dt"])
        temp = item["main"]["temp"]
        feels_like = item["main"]["feels_like"]
        humidity = item["main"]["humidity"]
        weather = item["weather"][0]["main"]
        desc = item["weather"][0]["description"]
        wind_speed = item["wind"]["speed"]
        records.append({
            "city": city,
            "dt": dt,
            "temp": temp,
            "feels_like": feels_like,
            "humidity": humidity,
            "weather": weather,
            "description": desc,
            "wind_speed": wind_speed
        })
    df = pd.DataFrame(records)
    return df

if __name__ == "__main__":
    cities = ["Indore,IN", "Mumbai,IN", "Delhi,IN"]  # change/add as needed
    all_dfs = []
    for c in cities:
        print("Fetching:", c)
        data = fetch_forecast_for_city(c)
        df = parse_forecast(data)
        all_dfs.append(df)
    full = pd.concat(all_dfs, ignore_index=True)
    full.to_csv("weather_forecast.csv", index=False)
    print("Saved weather_forecast.csv — rows:", len(full))
