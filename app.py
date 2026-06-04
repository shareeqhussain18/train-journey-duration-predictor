import streamlit as st
import pandas as pd
import joblib

model = joblib.load("train_journey_duration_model.pkl")

st.title("Train Journey Duration Predictor")

total_distance = st.number_input("Total Distance")
number_of_stops = st.number_input("Number of Stops", step=1)
total_halt_minutes = st.number_input("Total Halt Minutes")

avg_1a = st.number_input("Avg 1A")
avg_2a = st.number_input("Avg 2A")
avg_3a = st.number_input("Avg 3A")
avg_sl = st.number_input("Avg SL")
avg_distance_gap = st.number_input("Avg Distance Gap")

if st.button("Predict Duration"):

    data = pd.DataFrame({
        "Total_Distance": [total_distance],
        "Number_of_Stops": [number_of_stops],
        "Total_Halt_Minutes": [total_halt_minutes],
        "Avg_1A": [avg_1a],
        "Avg_2A": [avg_2a],
        "Avg_3A": [avg_3a],
        "Avg_SL": [avg_sl],
        "Avg_Distance_Gap": [avg_distance_gap]
    })

    prediction = model.predict(data)

    st.success(
        f"Predicted Journey Duration: {prediction[0]:.2f} minutes"
    )