from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from preprocess import load_data, build_preprocessor, basic_cleaning


def train_state_model():

    train, _ = load_data("data/train.csv")

    # 🔥 FIX: clean data
    train = basic_cleaning(train)

    X = train.drop(columns=["emotional_state", "intensity"])
    y = train["emotional_state"]

    model = Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(X, y)

    print("✅ State model trained successfully!")
    return model


def train_intensity_model():

    train, _ = load_data("data/train.csv")

    # 🔥 FIX: clean data
    train = basic_cleaning(train)

    X = train.drop(columns=["emotional_state", "intensity"])
    y = train["intensity"]

    model = Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(X, y)

    print("✅ Intensity model trained successfully!")
    return model