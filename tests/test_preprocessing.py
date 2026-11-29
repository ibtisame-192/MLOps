"""Tests simples du module de prétraitement."""
import pandas as pd
from src.preprocessing import check_missing_values, clean_data


def test_check_missing_values():
    data = pd.DataFrame({
        "average_grade": [12.0, None],
        "attendance_rate": [90, 70],
    })
    result = check_missing_values(data)
    assert result["average_grade"] == 1
    assert result["attendance_rate"] == 0


def test_clean_data():
    data = pd.DataFrame({
        "average_grade": [12.0, None, 15.0],
        "attendance_rate": [90, 70, 95],
    })
    cleaned = clean_data(data)
    assert len(cleaned) == 2
    assert cleaned.isnull().sum().sum() == 0
