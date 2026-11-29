"""Exemple d'utilisation du modèle entraîné."""
from pathlib import Path
import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "models" / "student_success_model.joblib"


def predict_student(average_grade, attendance_rate, absences, assignments_completed):
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Modèle introuvable. Exécutez d'abord : python -m src.train"
        )

    model = joblib.load(MODEL_PATH)
    student = pd.DataFrame([{
        "average_grade": average_grade,
        "attendance_rate": attendance_rate,
        "absences": absences,
        "assignments_completed": assignments_completed,
    }])

    prediction = int(model.predict(student)[0])
    probabilities = model.predict_proba(student)[0]
    return prediction, probabilities


if __name__ == "__main__":
    # Exemple fictif : moyenne 13/20, présence 85 %, 4 absences, 8 travaux réalisés.
    result, probabilities = predict_student(13.0, 85, 4, 8)
    label = "Réussite (classe 1)" if result == 1 else "Non-réussite (classe 0)"
    print("Prédiction :", label)
    print("Probabilités par classe [0, 1] :", probabilities)
    print("Attention : résultat pédagogique sur données synthétiques.")
