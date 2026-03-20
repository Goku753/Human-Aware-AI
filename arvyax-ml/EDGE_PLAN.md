# 📱 EDGE DEPLOYMENT PLAN

### Human-Aware Decision System

---

## 🎯 Objective

To design a system that can run efficiently on **edge devices (mobile/on-device)** with low latency, minimal resources, and offline capability.

---

## ⚙️ Current System Overview

The system consists of:

* TF-IDF based text processing
* Logistic Regression models
* Rule-based decision engine
* Lightweight inference pipeline

---

## 📦 Model Characteristics

| Component           | Type                | Size       |
| ------------------- | ------------------- | ---------- |
| TF-IDF Vectorizer   | Sparse matrix model | Small      |
| Logistic Regression | Linear model        | Very small |
| Decision Engine     | Rule-based          | Negligible |

👉 Total system size is estimated to be **< 20 MB**

---

## ⚡ Latency

* Prediction time: **< 100 ms**
* Suitable for real-time applications
* Instant feedback for users

---

## 📱 Edge Deployment Strategy

### Option 1: On-Device Execution (Recommended)

* Convert model pipeline to ONNX
* Run using ONNX Runtime Mobile
* Fully offline operation

---

### Option 2: Embedded Python Runtime

* Use lightweight Python environment (e.g., Pyodide, Chaquopy)
* Run preprocessing + model locally

---

### Option 3: Hybrid Approach

* Run decision engine locally
* Use API only for heavy computation (optional)

---

## 🧠 Decision Engine on Edge

The decision engine is:

* Rule-based
* Lightweight
* Instant execution

👉 No additional compute required

---

## 💬 Message Generation

* Template-based system
* No heavy NLP model required
* Very fast and efficient

---

## 🛡️ Handling Edge Constraints

### 1. Limited Compute Power

* Use linear models (Logistic Regression)
* Avoid deep learning models

---

### 2. Battery Efficiency

* No continuous background processing
* Only triggered on user input

---

### 3. Offline Capability

* Entire system works without internet
* No external API dependency

---

### 4. Memory Constraints

* Compact models
* Sparse TF-IDF representation

---

## ⚖️ Trade-offs

| Factor     | Choice   |
| ---------- | -------- |
| Accuracy   | Moderate |
| Speed      | High     |
| Model Size | Small    |
| Complexity | Low      |

---

## 🚀 Future Improvements

* Use **DistilBERT (quantized)** for better text understanding
* Replace TF-IDF with **embedding-based features**
* Use **TensorFlow Lite / Core ML** for mobile deployment
* Add caching for repeated inputs
* Optimize preprocessing pipeline

---

## 🎯 Conclusion

The system is:

* Lightweight
* Fast
* Offline-capable
* Easily deployable on mobile devices

It successfully balances:

> **Performance + Efficiency + Real-world usability**

making it suitable for mental wellness applications on edge devices.

---
