import requests
from urllib.parse import quote_plus

def is_good_walk_weather(temp_f, desc, wind_mph, humidity):
    d = desc.lower()
    if "rain" in d or any(w in d for w in ("snow","sleet","freezing","thunder","storm","blizzard","hail")):
        return "Not great for a walk (wet/unsafe conditions)."
    if temp_f < 40: return "Too cold for a comfortable walk."
    if temp_f > 90: return "Too hot for a comfortable walk."
    if wind_mph > 25: return "Very windy; probably skip the walk."
    if 45 <= temp_f <= 85 and wind_mph <= 15 and humidity <= 85:
        return "Looks good for a walk!"
    return "Meh—could go either way; use your judgment."

city = input("City (e.g., Lakeville, MN): ").strip() or "Lakeville, MN"
url = f"https://wttr.in/{quote_plus(city)}?format=j1"
try:
    data = requests.get(url, timeout=10).json()
    cur = data["current_condition"][0]
    temp_f = int(cur.get("temp_F") or cur.get("FeelsLikeF"))
    temp_c = int(cur.get("temp_C") or cur.get("FeelsLikeC"))
    humidity = int(cur.get("humidity", 0))
    wind_mph = int(cur.get("windspeedMiles", 0))
    desc = cur.get("weatherDesc", [{"value":"Unknown"}])[0]["value"]
    feels = int(cur.get("FeelsLikeF", temp_f))
    print("\n=== Current Weather ===")
    print(f"City: {city}")
    print(f"Conditions: {desc}")
    print(f"Temperature: {temp_f}°F ({temp_c}°C) — feels like {feels}°F")
    print(f"Humidity: {humidity}%")
    print(f"Wind: {wind_mph} mph")
    print("\nRecommendation:", is_good_walk_weather(temp_f, desc, wind_mph, humidity))
except Exception as e:
    print("Problem getting weather:", e)

