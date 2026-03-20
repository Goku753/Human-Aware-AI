import streamlit as st
import pandas as pd

from train_model import train_state_model, train_intensity_model
from preprocess import basic_cleaning
from decision_engine import decision_engine, generate_guidance, generate_message
from predict import adjust_state_with_rules


# -------------------------------
# 🧠 Load Models (cache)
# -------------------------------
@st.cache_resource
def load_models():
    state_model = train_state_model()
    intensity_model = train_intensity_model()
    return state_model, intensity_model


state_model, intensity_model = load_models()


# -------------------------------
# 🎨 UI
# -------------------------------
st.set_page_config(page_title="Human-Aware Decision System", layout="wide")

st.title("🧠 Human-Aware Decision System")
st.markdown("Understand emotions → Guide better actions")


# -------------------------------
# 📝 Input
# -------------------------------
user_text = st.text_area("✍️ Write your thoughts")

col1, col2 = st.columns(2)

with col1:
    stress = st.slider("Stress Level", 1, 5, 3)
    energy = st.slider("Energy Level", 1, 5, 3)

with col2:
    sleep = st.slider("Sleep Hours", 0, 10, 6)
    duration = st.slider("Session Duration (min)", 1, 60, 10)

time_of_day = st.selectbox("Time of Day", ["morning", "afternoon", "evening", "night"])
previous_mood = st.selectbox("Previous Day Mood", ["happy", "sad", "neutral"])
ambience = st.selectbox("Ambience", ["forest", "rain", "ocean", "mountain", "cafe"])


# -------------------------------
# 🚀 Predict Button
# -------------------------------
if st.button("🚀 Analyze Your State"):

    if user_text.strip() == "":
        st.warning("Please write something first.")
    else:

        # -------------------------------
        # 📦 Create Input DataFrame
        # -------------------------------
        input_df = pd.DataFrame([{
            "journal_text": user_text,
            "ambience_type": ambience,
            "duration_min": duration,
            "sleep_hours": sleep,
            "energy_level": energy,
            "stress_level": stress,
            "time_of_day": time_of_day,
            "previous_day_mood": previous_mood
        }])

        input_df = basic_cleaning(input_df)

        # -------------------------------
        # 🧠 Model Prediction
        # -------------------------------
        raw_state = state_model.predict(input_df)[0]
        intensity = int(intensity_model.predict(input_df)[0])
        probs = state_model.predict_proba(input_df)[0]

        # -------------------------------
        # 🔥 RULE FIX (IMPORTANT)
        # -------------------------------
        state = adjust_state_with_rules(
            user_text,
            raw_state,
            stress,
            energy
        )

        # -------------------------------
        # 📊 Confidence
        # -------------------------------
        confidence = float(max(probs))
        uncertain_flag = 1 if confidence < 0.6 else 0

        # -------------------------------
        # 🧠 Decision Engine
        # -------------------------------
        action, timing, conflict = decision_engine(
            state,
            intensity,
            stress,
            energy,
            time_of_day
        )

        if conflict:
            uncertain_flag = 1

        # -------------------------------
        # 💬 Messages
        # -------------------------------
        guidance = generate_guidance(state)
        message = generate_message(state, intensity, action)

        # -------------------------------
        # 📊 UI OUTPUT
        # -------------------------------
        st.subheader("📊 Results")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"**Emotional State:** {state}")
            st.markdown(f"**Intensity:** {intensity}")

        with col2:
            st.markdown(f"**Confidence:** {round(confidence, 2)}")
            st.markdown(f"**Recommended Action:** {action}")

        st.subheader("⏱ When to Act")
        st.info(timing)

        st.subheader("💬 Guidance")
        st.success(guidance)

        st.subheader("🧠 Support Message")
        st.info(message)

        st.subheader("🧠 Why this recommendation?")
        st.write(f"- Stress Level: {stress}")
        st.write(f"- Energy Level: {energy}")
        st.write(f"- Detected State: {state}")
        st.write(f"- Intensity: {intensity}")
        st.write(f"👉 Based on these signals, the system selected **{action}**.")

        if uncertain_flag:
            st.warning("⚠️ The system is uncertain due to weak or conflicting signals.")