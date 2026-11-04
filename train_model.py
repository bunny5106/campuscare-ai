from pathlib import Path

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "model"

DATA_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)

data = [
    ("Water pipe burst in classroom", "Water", "High"),
    ("Water leaking from ceiling", "Water", "High"),
    ("No drinking water available", "Water", "High"),
    ("Small water tap leak", "Water", "Medium"),
    ("Broken classroom fan", "Electrical", "Medium"),
    ("Electrical sparks from switchboard", "Electrical", "High"),
    ("Power failure in laboratory", "Electrical", "High"),
    ("One tube light not working", "Electrical", "Low"),
    ("WiFi not working in computer lab", "Network", "Medium"),
    ("Internet completely down in college", "Network", "High"),
    ("Slow internet in library", "Network", "Low"),
    ("Projector not working before lecture", "Equipment", "Medium"),
    ("Broken laboratory computer", "Equipment", "Medium"),
    ("Fire alarm not working", "Safety", "High"),
    ("Smoke coming from electrical room", "Safety", "High"),
    ("Broken classroom chair", "Furniture", "Low"),
    ("Damaged desk in classroom", "Furniture", "Low"),
    ("Broken window glass", "Safety", "High"),
    ("Classroom air conditioner not working", "Electrical", "Medium"),
    ("Garbage overflowing near cafeteria", "Cleaning", "Medium"),
    ("Dirty washroom requiring cleaning", "Cleaning", "Medium"),
    ("Broken washroom door", "Furniture", "Low"),
    ("Water flooding near electrical room", "Water", "High"),
    ("Emergency exit blocked by furniture", "Safety", "High"),
    ("Broken computer keyboard", "Equipment", "Low"),
    ("Classroom projector has no display", "Equipment", "Medium"),
    ("Water supply stopped in hostel", "Water", "High"),
    ("Minor internet issue in classroom", "Network", "Low"),
    ("Damaged electrical wire", "Electrical", "High"),
    ("Classroom needs cleaning", "Cleaning", "Low"),
]

df = pd.DataFrame(
    data,
    columns=["description", "category", "priority"]
)

df.to_csv(DATA_DIR / "complaints.csv", index=False)

X_train, X_test, y_train, y_test = train_test_split(
    df["description"],
    df["priority"],
    test_size=0.25,
    random_state=42,
    stratify=df["priority"]
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)
print("Training accuracy:", model.score(X_train, y_train))
print("Test accuracy:", model.score(X_test, y_test))

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model accuracy:", round(accuracy, 3))
print(classification_report(y_test, predictions))


joblib.dump(model, MODEL_DIR / "priority_model.pkl")

print("Model saved successfully.")