import streamlit as st
import joblib
import numpy as np

# Load model and scaler
model = joblib.load("insurance_fraud_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Insurance Fraud Detection System")

months = st.number_input("Months as Customer", min_value=0)
age = st.number_input("Age", min_value=18)
claim = st.number_input("Total Claim Amount", min_value=0)

if st.button("Predict Fraud"):

    # Create input with 140 features
    input_data = np.zeros((1,140))

    input_data[0][0] = months
    input_data[0][1] = age
    input_data[0][2] = claim

    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)

    if prediction[0] == 1:
        st.error("Fraud Detected ⚠")
    else:
        st.success("No Fraud ✔")
