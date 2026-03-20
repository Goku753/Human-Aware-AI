# -------------------------------
# 🧠 DECISION ENGINE (FINAL)
# -------------------------------


# -------------------------------
# 🎯 Action + Timing Logic
# -------------------------------
def decision_engine(state, intensity, stress, energy, time_of_day):

    conflict = False

    # 🔥 ACTION LOGIC
    if state in ["anxious", "overwhelmed"]:
        action = "box_breathing"
        timing = "now"

    elif state == "sad":
        action = "journaling"
        timing = "later_today"

    elif state in ["tired", "low"] or energy <= 2:
        action = "rest"
        timing = "now"

    elif state == "happy" and energy >= 3:
        action = "deep_work"
        timing = "now"

    elif state == "calm":
        action = "deep_work"
        timing = "now"

    elif state == "stressed":
        action = "pause"
        timing = "within_15_min"

    else:
        action = "light_planning"
        timing = "within_15_min"

    # 🔥 TIME OF DAY ADJUSTMENT
    if time_of_day == "night" and action == "deep_work":
        action = "light_planning"
        timing = "tomorrow_morning"

    # 🔥 CONFLICT DETECTION
    if stress >= 4 and energy <= 2:
        conflict = True

    return action, timing, conflict


# -------------------------------
# 💬 GUIDANCE (UI Display)
# -------------------------------
def generate_guidance(state):

    if state == "happy":
        return "You're feeling positive. Great time to focus and make progress."

    elif state == "sad":
        return "You're feeling low. Take things gently and care for yourself."

    elif state == "anxious":
        return "Your mind is busy. Try slowing your breathing to regain calm."

    elif state == "overwhelmed":
        return "You're handling a lot. Break things into smaller steps."

    elif state == "tired":
        return "Your energy is low. Take rest or a short break."

    elif state == "calm":
        return "You're in a peaceful state. Perfect time for deep work."

    elif state == "stressed":
        return "You're under pressure. Pause and reset before continuing."

    else:
        return "Take a moment to reset and move forward step by step."


# -------------------------------
# 💡 SUPPORTIVE MESSAGE (FIX ERROR)
# -------------------------------
# -------------------------------
# 💡 SUPPORTIVE MESSAGE (FIXED)
# -------------------------------
def generate_message(state, intensity, action):

    if state == "happy":
        return f"You're feeling great! This is a perfect time to engage in {action}."

    elif state == "sad":
        return f"It seems you're feeling low. Try {action} gently and take care of yourself."

    elif state == "anxious":
        return f"You seem anxious. {action} can help calm your mind right now."

    elif state == "overwhelmed":
        return f"You're feeling overwhelmed. Start with {action} to regain control."

    elif state == "tired":
        return f"You're low on energy. {action} will help you recharge."

    elif state == "calm":
        return f"You're in a calm state. {action} is a great next step."

    elif state == "stressed":
        return f"You're under stress. Try {action} to ease the pressure."

    else:
        return f"Take a small step forward with {action}."