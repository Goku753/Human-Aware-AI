import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer


# -------------------------------
# 📂 Load Data
# -------------------------------
def load_data(path):
    df = pd.read_csv(path)
    return df, None   # return tuple (important)


# -------------------------------
# 🧹 Cleaning
# -------------------------------
def basic_cleaning(df):

    df = df.copy()

    # Text
    df["journal_text"] = df["journal_text"].fillna("")

    # Categorical
    cat_cols = ["ambience_type", "time_of_day", "previous_day_mood"]
    for col in cat_cols:
        df[col] = df[col].fillna("unknown")

    # Numeric
    num_cols = ["duration_min", "sleep_hours", "energy_level", "stress_level"]
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    return df


# -------------------------------
# 🧠 Preprocessor
# -------------------------------
def build_preprocessor():

    text_feature = "journal_text"

    categorical_features = [
        "ambience_type",
        "time_of_day",
        "previous_day_mood"
    ]

    numeric_features = [
        "duration_min",
        "sleep_hours",
        "energy_level",
        "stress_level"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("text", TfidfVectorizer(max_features=300), text_feature),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
            ("num", "passthrough", numeric_features)
        ]
    )

    return preprocessor