"""Chargement, exploration et nettoyage des données étudiants."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "students.csv"


def load_data(path=DEFAULT_DATA_PATH):
    """Charger le jeu de données CSV."""
    return pd.read_csv(path)


def explore_data(data):
    """Afficher un aperçu et des informations descriptives."""
    print("\n--- Aperçu ---")
    print(data.head())
    print("\n--- Informations ---")
    data.info()
    print("\n--- Statistiques descriptives ---")
    print(data.describe())


def check_missing_values(data):
    """Retourner le nombre de valeurs manquantes par colonne."""
    return data.isnull().sum()


def clean_data(data):
    """Supprimer les lignes contenant au moins une valeur manquante."""
    return data.dropna().copy()


if __name__ == "__main__":
    dataset = load_data()
    explore_data(dataset)
    print("\n--- Valeurs manquantes ---")
    print(check_missing_values(dataset))
