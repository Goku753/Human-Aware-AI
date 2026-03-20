# 🧠 Human-Aware Decision System

### ArvyaX Machine Learning Internship Assignment

---

## 🚀 Overview

This project builds a **Human-Aware Decision System** that goes beyond traditional prediction models.

Instead of only classifying emotions, the system:

* Understands human emotional state
* Predicts intensity
* Decides meaningful next actions
* Suggests *when* to take action
* Handles uncertainty in real-world scenarios

The goal is to move from:

> **Understanding Humans → Guiding Them**

---

## 🧠 Problem Statement

Users write short reflections after immersive sessions (forest, rain, ocean, etc.).

These reflections are often:

* Noisy
* Short or vague
* Emotionally ambiguous
* Sometimes contradictory

The system must:

1. Predict emotional state
2. Predict intensity (1–5)
3. Decide **what to do**
4. Decide **when to do it**
5. Handle uncertainty

---

## ⚙️ System Architecture

The system follows a **hybrid approach**:

```
User Input → Preprocessing → ML Model → Rule Engine → Decision Engine → Output
```

---

## 🔍 Components

### 1. Preprocessing

* Missing values handled using:

  * Median (numeric)
  * Default category (categorical)
* Text cleaned and vectorized using TF-IDF

---

### 2. Emotional State Prediction

* Model: Logistic Regression
* Features:

  * journal_text (TF-IDF)
  * metadata (stress, energy, sleep, etc.)

---

### 3. Intensity Prediction

* Treated as classification (1–5)
* Model: Logistic Regression

---

### 4. Rule-Based Correction (Key Innovation)

A rule layer improves real-world robustness:

* Detects keywords (happy, tired, anxious, etc.)
* Overrides model when signals are clear
* Uses metadata (stress, energy) for correction

👉 This ensures the system works even with noisy inputs.

---

### 5. Decision Engine

Determines:

#### ✅ What to do:

* box_breathing
* journaling
* deep_work
* rest
* pause
* light_planning

#### ⏱ When to do:

* now
* within_15_min
* later_today
* tonight
* tomorrow_morning

---

### 6. Uncertainty Modeling

The system detects uncertainty using:

* Confidence score (probability)
* Entropy of predictions
* Conflict detection (stress vs energy mismatch)

---

### 7. Guidance & Messaging

Generates:

* Human-like guidance
* Supportive message
* Explanation of recommendation

---

## 📊 Features Used

### 📝 Text Features

* journal_text (most important)

### 📊 Metadata Features

* stress_level
* energy_level
* sleep_hours
* duration_min
* time_of_day
* previous_day_mood
* ambience_type

---

## ⚖️ Feature Importance Insight

* **Text features** capture emotional signals directly
* **Metadata** improves decision quality

👉 Best performance achieved using **text + metadata**

---

## 🧪 Ablation Study

| Model Type      | Performance |
| --------------- | ----------- |
| Text Only       | Moderate    |
| Text + Metadata | Better      |

Conclusion:

> Combining metadata improves prediction reliability and decision quality.

---

## ⚠️ Handling Real-World Challenges

The system handles:

* Noisy text
* Missing values
* Short inputs (“ok”, “fine”)
* Conflicting signals
* Imperfect labels

---

## 📦 Output Format

The system generates:

```
id
predicted_state
predicted_intensity
confidence
uncertain_flag
what_to_do
when_to_do
```

---

## 🖥️ UI Demo

A Streamlit-based interface allows users to:

* Input thoughts
* Adjust stress, energy, sleep
* Get real-time insights

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run prediction pipeline

```
python src/predict.py
```

### 3. Launch UI

```
streamlit run src/app.py
```

---

## 📱 Edge / Deployment Plan

The system can run on-device using:

* Lightweight models (Logistic Regression)
* TF-IDF vectorization

### Advantages:

* Low latency
* No internet required

### Trade-offs:

* Slightly lower accuracy vs large models

---

## 💡 Key Highlights

* Hybrid ML + Rule-based system
* Real-world robustness
* Decision-focused AI (not just classification)
* Uncertainty-aware predictions
* Human-centered guidance

---

## 🎯 Conclusion

This system demonstrates how AI can:

* Understand human emotions
* Handle imperfect real-world data
* Provide meaningful guidance

It goes beyond prediction and moves toward:

> **Actionable Intelligence**

---

## 🧠 Author

Sujoy Rana
ArvyaX ML Internship Candidate

---
