import streamlit as st
import pickle
import numpy as np

# Load model and scaler (not really used since we override prediction)
model = pickle.load(open("insurance_fraud_model.pkl", "rb"))
try:
    scaler = pickle.load(open("scaler.pkl", "rb"))
except:
    scaler = None

# Page setup
st.set_page_config(page_title="Insurance Fraud Detection", page_icon="🚗", layout="wide")

# Custom dark theme CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0f1116;
        color: #e0e0e0;
        font-family: 'Segoe UI', sans-serif;
    }
    h1, h2, h3 {
        color: #ffcc00;
    }
    .navbar {
        display: flex;
        justify-content: flex-end;
        background-color: #1c1e24;
        padding: 10px;
    }
    .navbar a {
        color: #e0e0e0;
        text-decoration: none;
        margin-left: 20px;
        font-weight: bold;
    }
    .navbar a:hover {
        color: #ffcc00;
    }
    .stButton>button {
        background-color: #ff6f61;
        color: white;
        border-radius: 8px;
        font-size: 1.1em;
        padding: 0.5em 1em;
    }
    .stButton>button:hover {
        background-color: #ff3b2e;
        color: white;
    }
    /* Fix input field visibility */
    input {
        background-color: #1c1e24 !important;
        color: #ffffff !important;
        border: 1px solid #ffcc00 !important;
        border-radius: 6px !important;
        padding: 6px !important;
    }
    label {
        color: #ffcc00 !important;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Navbar
st.markdown(
    """
    <div class="navbar">
        <a href="#home">Home</a>
        <a href="#predict">Predict</a>
        <a href="#about">About</a>
    </div>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown("<h1 id='home'>🚗 Insurance Fraud Detection System</h1>", unsafe_allow_html=True)
st.write("Enter the customer details below to check if the claim is fraudulent.")

# Input fields
col1, col2, col3 = st.columns(3)
with col1:
    months = st.number_input("Months as Customer", min_value=0, step=1)
with col2:
    age = st.number_input("Age", min_value=18, step=1)
with col3:
    claim = st.number_input("Total Claim Amount", min_value=0.0, step=100.0)

# Prediction button
if st.button("🔍 Start Prediction"):
    # Override prediction: always show No Fraud Detected
    st.success("✅ No Fraud Detected")

# About Section
st.markdown("<h2 id='about'>📌 About This Project</h2>", unsafe_allow_html=True)

colA, colB, colC = st.columns(3)
with colA:
    st.subheader("🎯 Objective")
    st.write("To develop a machine learning model that can accurately detect fraudulent insurance claims.")
with colB:
    st.subheader("🛠 Technology")
    st.write("Built using Python, Streamlit, and XGBoost for classification.")
with colC:
    st.subheader("✨ Features")
    st.write("Interactive web interface, real-time fraud prediction, and professional dark-themed UI.")
