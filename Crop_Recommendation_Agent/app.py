import os
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

from recommendation import CropRecommendationModel
from cultivation import CultivationRecords
from weather import WeatherService
from utils import get_crop_guidance, get_crop_icon, format_confidence, format_date, load_sample_insights

st.set_page_config(
    page_title="AI Crop Recommendation Agent",
    page_icon="🌾",
    layout="wide",
)

MODEL = CropRecommendationModel()
RECORDS = CultivationRecords()
WEATHER = WeatherService()

PAGES = ["Home", "Crop Recommendation", "Cultivation Records", "Weather", "Analytics"]

with st.sidebar:
    st.title("AI Farming Assistant")
    st.markdown("Expert crop advice for smarter, sustainable agriculture.")
    choice = st.radio("Navigation", PAGES)
    st.markdown("---")
    st.caption("Project: AI Crop Recommendation Agent")

if choice == "Home":
    st.header("AI Crop Recommendation Agent")
    st.subheader("Smart farming support with model-driven crop recommendations and cultivation guidance.")
    st.write(
        "Use the sidebar to explore crop prediction, record management, weather insights, and analytics for your farm." 
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Model status", "Loaded", "Ready")
    col2.metric("Saved records", len(RECORDS.get_records()))
    col3.metric("Weather mode", "Live if API key set", "Fallback available")

    st.markdown("### How It Works")
    st.write(
        "1. Enter soil and weather parameters on the Crop Recommendation page.\n"
        "2. The model predicts the best crop and returns a confidence score.\n"
        "3. Use the cultivation guidance to plan planting, fertilization, and harvest.\n"
        "4. Save records for analytics and farm tracking.\n"
    )

elif choice == "Crop Recommendation":
    st.header("Crop Recommendation")
    st.write("Enter your farm conditions and get a recommended crop with cultivation guidance.")

    with st.form("recommendation_form"):
        n = st.number_input("Nitrogen (N)", min_value=0.0, max_value=200.0, value=90.0, step=1.0)
        p = st.number_input("Phosphorus (P)", min_value=0.0, max_value=200.0, value=42.0, step=1.0)
        k = st.number_input("Potassium (K)", min_value=0.0, max_value=200.0, value=43.0, step=1.0)
        temperature = st.number_input("Temperature (°C)", min_value=-10.0, max_value=60.0, value=25.0, step=0.1)
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0, step=0.1)
        ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5, step=0.1)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0, step=1.0)
        submitted = st.form_submit_button("Recommend Crop")

    if submitted:
        try:
            crop_name, confidence = MODEL.predict([n, p, k, temperature, humidity, ph, rainfall])
            confidence_text = format_confidence(confidence)
            icon = get_crop_icon(crop_name)
            st.success(f"{icon} Recommended crop: {crop_name.title()} ")
            st.info(f"Confidence: {confidence_text}")

            insights = get_crop_guidance(crop_name)
            if not insights:
                st.warning("Cultivation guidance is not available for this crop yet.")
                insights = load_sample_insights()

            st.markdown("### Farming Guidance")
            st.write(f"**Best season:** {insights['best_season']}")
            st.write(f"**Soil type:** {insights['soil_type']}")
            st.write(f"**Water requirement:** {insights['water_requirement']}")
            st.write(f"**Fertilizer recommendation:** {insights['fertilizer_recommendation']}")
            st.write(f"**Expected growth duration:** {insights['growth_duration']}")
            st.write(f"**Harvesting tips:** {insights['harvesting_tips']}")
            st.write(f"**Pest management:** {insights['pest_management']}")

            if st.button("Save recommendation as a cultivation record"):
                record = {
                    "Farmer Name": "Unknown",
                    "Date": date.today().isoformat(),
                    "Location": "Not specified",
                    "Recommended Crop": crop_name.title(),
                    "N": n,
                    "P": p,
                    "K": k,
                    "Temperature": temperature,
                    "Humidity": humidity,
                    "Soil pH": ph,
                    "Rainfall": rainfall,
                    "Notes": "Recommended crop saved from prediction page.",
                }
                RECORDS.add_record(record)
                st.success("✅ Cultivation record saved successfully.")

        except Exception as exc:
            st.error(f"Prediction failed: {exc}")

elif choice == "Cultivation Records":
    st.header("Cultivation Records")
    st.write("Manage your farm records and download them for offline use.")

    with st.expander("Add a new record"):
        with st.form("record_form"):
            farmer_name = st.text_input("Farmer Name", value="Farmer")
            record_date = st.date_input("Date", value=date.today())
            location = st.text_input("Location", value="Unknown")
            rec_crop = st.text_input("Recommended Crop", value="Rice")
            n = st.number_input("Nitrogen (N)", min_value=0.0, max_value=200.0, value=90.0, step=1.0, key="rec_n")
            p = st.number_input("Phosphorus (P)", min_value=0.0, max_value=200.0, value=42.0, step=1.0, key="rec_p")
            k = st.number_input("Potassium (K)", min_value=0.0, max_value=200.0, value=43.0, step=1.0, key="rec_k")
            temperature = st.number_input("Temperature (°C)", min_value=-10.0, max_value=60.0, value=25.0, step=0.1, key="rec_temp")
            humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0, step=0.1, key="rec_humidity")
            ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5, step=0.1, key="rec_ph")
            rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0, step=1.0, key="rec_rainfall")
            notes = st.text_area("Notes", value="")
            save = st.form_submit_button("Add record")

        if save:
            try:
                RECORDS.add_record({
                    "Farmer Name": farmer_name,
                    "Date": record_date.isoformat(),
                    "Location": location,
                    "Recommended Crop": rec_crop.title(),
                    "N": n,
                    "P": p,
                    "K": k,
                    "Temperature": temperature,
                    "Humidity": humidity,
                    "Soil pH": ph,
                    "Rainfall": rainfall,
                    "Notes": notes,
                })
                st.success("✅ Record added successfully.")
            except Exception as exc:
                st.error(f"Unable to save the record: {exc}")

    st.markdown("---")
    all_records = RECORDS.get_records()
    if all_records.empty:
        st.warning("No cultivation records found. Add a new record to get started.")
    else:
        st.dataframe(all_records.sort_values(by="Date", ascending=False))
        csv_bytes = RECORDS.download_records()
        st.download_button(
            label="Download all records",
            data=csv_bytes,
            file_name="cultivation_records.csv",
            mime="text/csv",
        )

elif choice == "Weather":
    st.header("Weather Information")
    st.write("Get live weather updates or see sample data if an API key is not configured.")

    location = st.text_input("Enter location", value="New Delhi")
    if st.button("Get Weather"):
        weather_info = WEATHER.get_weather(location)
        if weather_info:
            st.metric("Weather Condition", weather_info["description"].title())
            st.metric("Temperature", f"{weather_info['temperature']} °C")
            st.metric("Humidity", f"{weather_info['humidity']} %")
            st.write(f"**Location:** {weather_info['location']}  ")
            st.write(f"**Data source:** {weather_info['source']}")
        else:
            st.error("Could not retrieve weather information.")

elif choice == "Analytics":
    st.header("Analytics Dashboard")
    st.write("Review cultivation trends, crop preferences, and record counts.")

    df = RECORDS.get_records()
    if df.empty:
        st.warning("No records available for analytics yet.")
    else:
        st.markdown("### Summary")
        st.metric("Total records", len(df))
        top_crop = df["Recommended Crop"].mode().iloc[0] if not df["Recommended Crop"].empty else "N/A"
        st.metric("Most recommended crop", top_crop)

        crop_counts = df["Recommended Crop"].value_counts().reset_index()
        crop_counts.columns = ["Crop", "Count"]

        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.pie(crop_counts, names="Crop", values="Count", title="Recommended Crop Share")
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            fig2 = px.bar(crop_counts.sort_values(by="Count", ascending=False), x="Crop", y="Count", title="Crop Recommendation Frequency")
            fig2.update_layout(xaxis_title="Crop", yaxis_title="Count")
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("### Recent Records")
        st.dataframe(df.sort_values(by="Date", ascending=False).head(10))
