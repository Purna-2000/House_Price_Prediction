import streamlit as st
import pandas as pd
import joblib

st.title("🏠 House Price Prediction")

# Load model
model = joblib.load("house_model.pkl")

# Inputs
area = st.number_input("Area (sq ft)", min_value=500, max_value=5000, value=1000)
bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=2)
bathrooms = st.number_input("Bathrooms", min_value=1, max_value=5, value=1)

# Predict
if st.button("Predict Price"):
    input_data = pd.DataFrame([{
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms
    }])

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated Price: ₹{int(prediction):,}")