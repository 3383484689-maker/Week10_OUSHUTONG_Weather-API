# 🌤️ Weather API Explorer (Safe Version)
# Data source: OpenWeatherMap API
# Author: Your Name

import streamlit as st
import requests

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Weather Explorer", layout="centered")
st.title("🌤️ Weather Explorer (Open API)")
st.markdown("Get **real-time weather** data using the [OpenWeatherMap](https://openweathermap.org/api).")
st.caption("Type a city name in English (e.g., Seoul, Tokyo, Paris)")

# -------------------- USER INPUT --------------------
city = st.text_input("🏙️ Enter city name", "Seoul")

API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"  # 🔑 Replace with your real key!
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# -------------------- FUNCTION --------------------
def get_weather(city):
   if not city.strip():
       return None
   params = {
       "q": city.strip(),
       "appid": API_KEY if API_KEY != "YOUR_OPENWEATHERMAP_API_KEY" else "b6907d289e10d714a6e88b30761fae22",
       "units": "metric",
       "lang": "en"
   }
   try:
       r = requests.get(BASE_URL, params=params, timeout=10)
       if r.status_code != 200:
           return None
       data = r.json()
       if "main" not in data or "weather" not in data:
           return None
       return data
   except Exception:
       return None

# -------------------- DISPLAY --------------------
if st.button("🔍 Check Weather"):
   with st.spinner("Loading weather data..."):
       data = get_weather(city)
       if not data:
           st.error("⚠️ Unable to fetch weather data. Check your city name or API key.")
       else:
           name = data.get("name", "Unknown")
           temp = data.get("main", {}).get("temp", "N/A")
           humidity = data.get("main", {}).get("humidity", "N/A")
           desc = data.get("weather", [{}])[0].get("description", "").title()
           wind = data.get("wind", {}).get("speed", "N/A")

           st.success(f"📍 {name}")
           col1, col2 = st.columns(2)
           with col1:
               st.metric("🌡️ Temperature (°C)", f"{temp} °C")
               st.metric("💧 Humidity (%)", f"{humidity}%")
           with col2:
               st.metric("🌬️ Wind Speed (m/s)", f"{wind}")
               st.metric("☁️ Condition", desc)
           st.write("---")
           st.caption("Data source: OpenWeatherMap API")

# -------------------- FOOTER --------------------
st.write("---")
st.caption("Made with ❤️ using Streamlit • Powered by OpenWeatherMap")
