"""Entraînement et évaluation d'un modèle de prédiction."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "students.csv"
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_PATH = MODEL_DIR / "student_success_model.joblib"

FEATURES = [
    "average_grade",
    "attendance_rate",
    "absences",
    "assignments_completed",
]
TARGET = "success"


def train():
    data = pd.read_csv(DATA_PATH).dropna()
    X = data[FEATURES]
    y = data[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100, random_state=42, class_weight="balanced"
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    print("Accuracy :", round(accuracy_score(y_test, predictions), 3))
    print("\nMatrice de confusion :")
    print(confusion_matrix(y_test, predictions))
    print("\nRapport de classification :")
    print(classification_report(y_test, predictions, zero_division=0))

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\nModèle enregistré dans : {MODEL_PATH}")
    return model


if __name__ == "__main__":
    train()
