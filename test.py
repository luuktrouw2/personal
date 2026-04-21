
import streamlit as st
import requests
import pandas as pd

st.title("🇳🇱 Netherlands Weather Forecast Dashboard")

locations = {
    "Amsterdam": (52.37, 4.90),
    "Rotterdam": (51.92, 4.48),
    "Utrecht": (52.09, 5.12),
    "Eindhoven": (51.44, 5.48),
    "Groningen": (53.22, 6.57),
    "Maastricht": (50.85, 5.69),
    "Zwolle": (52.52, 6.08),
    "Den Haag": (52.07, 4.30)
}

city = st.selectbox("Select a city:", locations.keys())

coords = locations[city]

url = f"https://api.open-meteo.com/v1/forecast?latitude={coords[0]}&longitude={coords[1]}&hourly=temperature_2m,precipitation,windspeed_10m,cloudcover&forecast_days=2&timezone=Europe%2FAmsterdam"

res = requests.get(url)
data = res.json()

df = pd.DataFrame({
    "time": data["hourly"]["time"],
    "temperature": data["hourly"]["temperature_2m"],
    "rain": data["hourly"]["precipitation"],
    "wind": data["hourly"]["windspeed_10m"],
})

df["time"] = pd.to_datetime(df["time"])

st.line_chart(df.set_index("time")[["temperature","wind","rain"]])

st.dataframe(df)
