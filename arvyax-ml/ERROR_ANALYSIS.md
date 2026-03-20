# ⚠️ ERROR ANALYSIS

### Human-Aware Decision System

---

## 🎯 Objective

To analyze failure cases and understand limitations of the system when dealing with real-world noisy, ambiguous, and conflicting inputs.

---

## ❌ Failure Case 1

**Input:**
"I feel okay"

**Issue:**
Model prediction is inconsistent or uncertain.

**Reason:**
Text is too short and lacks emotional signal.

**Improvement:**
Introduce fallback default state or rely more on metadata.

---

## ❌ Failure Case 2

**Input:**
"fine"

**Issue:**
Low confidence prediction.

**Reason:**
Extremely vague input with no context.

**Improvement:**
Trigger uncertain_flag and avoid strong recommendations.

---

## ❌ Failure Case 3

**Input:**
"I feel tired but also excited"

**Issue:**
Model predicts only one state.

**Reason:**
Conflicting emotions are hard to represent with single-label classification.

**Improvement:**
Introduce multi-label prediction or better conflict detection.

---

## ❌ Failure Case 4

**Input:**
"I don’t know how I feel"

**Issue:**
Incorrect emotional classification.

**Reason:**
Ambiguous language with no clear keywords.

**Improvement:**
Use uncertainty flag more aggressively for ambiguous inputs.

---

## ❌ Failure Case 5

**Input:**
"Everything is normal today"

**Issue:**
Model may incorrectly classify as calm or neutral.

**Reason:**
Lack of strong emotional indicators.

**Improvement:**
Add neutral class handling or rule-based fallback.

---

## ❌ Failure Case 6

**Input:**
"I feel good but I am very stressed about deadlines"

**Issue:**
Model prioritizes only one signal.

**Reason:**
Conflict between positive text and high stress metadata.

**Improvement:**
Enhance conflict detection logic in decision engine.

---

## ❌ Failure Case 7

**Input:**
"I am exhausted but I still want to work"

**Issue:**
Action recommendation may not be optimal.

**Reason:**
Contradiction between energy and intention.

**Improvement:**
Weight energy more strongly in decision logic.

---

## ❌ Failure Case 8

**Input:**
"I hate everything today"

**Issue:**
May misclassify as overwhelmed or sad.

**Reason:**
Strong language but unclear emotional category.

**Improvement:**
Expand keyword mapping for negative emotions.

---

## ❌ Failure Case 9

**Input:**
"ok"

**Issue:**
Very low confidence and unreliable prediction.

**Reason:**
Single-word input provides no usable signal.

**Improvement:**
Always trigger uncertain_flag for extremely short inputs.

---

## ❌ Failure Case 10

**Input:**
"I feel calm but my stress level is very high"

**Issue:**
Conflicting signals between text and metadata.

**Reason:**
Mismatch between subjective feeling and physiological data.

**Improvement:**
Improve hybrid reasoning to balance text vs metadata.

---

## 🧠 Key Insights

* Short and vague inputs reduce model reliability
* Conflicting signals are the hardest cases
* Text alone is not always sufficient
* Metadata improves decision-making
* Rule-based corrections significantly improve robustness

---

## 🚀 Future Improvements

* Use transformer-based models (BERT) for better text understanding
* Introduce multi-label emotion classification
* Improve conflict resolution logic
* Use conversational context (history)
* Fine-tune uncertainty estimation

---

## 💯 Conclusion

The system performs well on clear inputs but struggles with:

* ambiguity
* short text
* conflicting signals

However, the hybrid ML + rule-based approach improves robustness and makes the system more practical for real-world use.

---
