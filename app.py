import streamlit as st
import pickle
import numpy as np
import os
from dotenv import load_dotenv
from chatbot.chatbot_engine import get_chat_response

# ---------------- Load .env ---------------- #
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ---------------- Page Config ---------------- #
st.set_page_config(page_title="Diabetes & MediBot App", page_icon="🧬")

# ---------------- Sidebar Navigation ---------------- #
st.sidebar.title("🩺 Navigation")
page = st.sidebar.radio("Choose a page:", ["Diabetes Prediction", "MediBot"])

# ---------------- Load Model and Scaler ---------------- #
@st.cache_resource
def load_model_and_scaler():
    model = pickle.load(open("random_forest_diabetes_model.pkl", "rb"))
    scaler = pickle.load(open("standard_scaler.pkl", "rb"))
    return model, scaler

# ---------------- Diabetes Prediction Page ---------------- #
def diabetes_predictor_page(model, scaler):
    st.title("🩺 Diabetes Prediction")
    st.write("Enter your health details to check your diabetes risk:")

    pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, step=1)
    glucose = st.number_input("Glucose Level", min_value=0, max_value=300, step=1)
    blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, step=1)
    skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, step=1)
    insulin = st.number_input("Insulin", min_value=0, max_value=1000, step=1)
    bmi = st.number_input("BMI", min_value=0.0, max_value=80.0, step=0.1)
    diabetes_pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, step=0.01)
    age = st.number_input("Age", min_value=1, max_value=120, step=1)

    if st.button("Predict"):
        input_data = np.array([[pregnancies, glucose, blood_pressure, skin_thickness,
                                insulin, bmi, diabetes_pedigree, age]])
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled)[0][1]

        if prediction == 1:
            st.error(f"⚠️ High Risk: Likely to have diabetes. (Probability: {probability:.2f})")
        else:
            st.success(f"✅ Low Risk: Unlikely to have diabetes. (Probability: {probability:.2f})")

# ---------------- MediBot Chatbot Page ---------------- #
def chatbot_page():
    st.title("🧠 MediBot - Health Assistant")

    st.markdown("""
        <style>
        .chat-container {
            display: flex;
            flex-direction: column;
            gap: 12px;
            margin-top: 20px;
            font-family: sans-serif;
            color: white;
            max-height: 400px;
            overflow-y: auto;
            padding-right: 10px;
        }
        .user-message {
            align-self: flex-end;
            background-color: #007bff;
            color: white;
            padding: 10px 15px;
            border-radius: 16px 16px 0 16px;
            max-width: 75%;
            word-wrap: break-word;
        }
        .bot-message {
            align-self: flex-start;
            background-color: #444;
            color: white;
            padding: 10px 15px;
            border-radius: 16px 16px 16px 0;
            max-width: 75%;
            word-wrap: break-word;
        }
        </style>
    """, unsafe_allow_html=True)

    if not GEMINI_API_KEY:
        st.error("❌ Gemini API key not found. Please set it in your `.env` file.")
        return

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_input = st.text_input("💬 Ask MediBot about health or diabetes:")
    if user_input:
        st.session_state.chat_history.append(("user", user_input))
        with st.spinner("MediBot is thinking..."):
            bot_response = get_chat_response(user_input)
        st.session_state.chat_history.append(("bot", bot_response))

    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    for role, message in st.session_state.chat_history:
        css_class = "user-message" if role == "user" else "bot-message"
        st.markdown(f'<div class="{css_class}">{message}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- Page Controller ---------------- #
if page == "Diabetes Prediction":
    model, scaler = load_model_and_scaler()
    diabetes_predictor_page(model, scaler)
elif page == "MediBot":
    chatbot_page()
