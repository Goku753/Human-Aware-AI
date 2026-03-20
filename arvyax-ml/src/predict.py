import pandas as pd
import numpy as np

from train_model import train_state_model, train_intensity_model
from preprocess import load_data, basic_cleaning
from decision_engine import decision_engine


# -------------------------------
# 🧠 STRONG RULE ENGINE (FIXED)
# -------------------------------
def adjust_state_with_rules(text, predicted_state, stress, energy):

    text = str(text).lower()

    # 🔥 HIGH PRIORITY TEXT RULES
    if any(word in text for word in ["happy", "great", "excited", "good"]):
        return "happy"

    if any(word in text for word in ["sad", "down", "low"]):
        return "sad"

    if any(word in text for word in ["tired", "exhausted", "sleepy"]):
        return "tired"

    if any(word in text for word in ["anxious", "overthinking", "restless"]):
        return "anxious"

    if any(word in text for word in ["calm", "peaceful", "relaxed"]):
        return "calm"

    if any(word in text for word in ["overwhelmed", "too much", "can't handle"]):
        return "overwhelmed"

    # 🔥 METADATA RULES
    if stress >= 4:
        return "stressed"

    if energy <= 2:
        return "low"

    return predicted_state


# -------------------------------
# 🔮 MAIN PIPELINE
# -------------------------------
def predict():

    print("Training models...")

    state_model = train_state_model()
    intensity_model = train_intensity_model()

    # 🔥 FIX: unpack + clean
    test, _ = load_data("data/test.csv")
    test = basic_cleaning(test)

    state_preds = state_model.predict(test)
    intensity_preds = intensity_model.predict(test)
    state_probs = state_model.predict_proba(test)

    results = []

    for i in range(len(test)):

        raw_state = state_preds[i]
        intensity = int(intensity_preds[i])

        # 🔥 APPLY RULES
        state = adjust_state_with_rules(
            test.iloc[i]["journal_text"],
            raw_state,
            test.iloc[i]["stress_level"],
            test.iloc[i]["energy_level"]
        )

        # 📊 CONFIDENCE
        probs = state_probs[i]
        confidence = float(max(probs))

        entropy = -np.sum(probs * np.log(probs + 1e-9))
        uncertain_flag = 1 if confidence < 0.6 or entropy > 1.2 else 0

        # 🧠 DECISION ENGINE
        action, timing, conflict = decision_engine(
            state,
            intensity,
            test.iloc[i]["stress_level"],
            test.iloc[i]["energy_level"],
            test.iloc[i]["time_of_day"]
        )

        if conflict:
            uncertain_flag = 1

        results.append({
            "id": test.iloc[i]["id"],
            "predicted_state": state,
            "predicted_intensity": intensity,
            "confidence": round(confidence, 3),
            "uncertain_flag": uncertain_flag,
            "what_to_do": action,
            "when_to_do": timing
        })

    df = pd.DataFrame(results)
    df.to_csv("outputs/predictions.csv", index=False)

    print("✅ predictions.csv saved!")


if __name__ == "__main__":
    predict()