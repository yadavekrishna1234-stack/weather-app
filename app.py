import requests
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Weather App", page_icon="🌤️")
st.title("🌤️ Weather App")

city = st.text_input("Enter a city", "Chennai")

if city:
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
    ).json()

    if "results" not in geo:
        st.error("City not found.")
    else:
        place = geo["results"][0]
        st.subheader(f"{place['name']}, {place.get('country', '')}")

        data = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "daily": "temperature_2m_max,temperature_2m_min",
                "timezone": "auto",
            },
        ).json()

        current = data["current"]
        col1, col2, col3 = st.columns(3)
        col1.metric("Temperature", f"{current['temperature_2m']} °C")
        col2.metric("Humidity", f"{current['relative_humidity_2m']} %")
        col3.metric("Wind", f"{current['wind_speed_10m']} km/h")

        st.write("### 7-Day Forecast")
        daily = pd.DataFrame(
            {
                "Max °C": data["daily"]["temperature_2m_max"],
                "Min °C": data["daily"]["temperature_2m_min"],
            },
            index=data["daily"]["time"],
        )
        st.line_chart(daily)