import pandas as pd
import sys, os

# garante que o projeto é encontrado
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.cleaning import clean_data


def test_age_no_null():
    df = pd.DataFrame({
        "Age": [None, 20],
        "Embarked": ["S", None],
        "Cabin": [None, "C123"],
        "Sex": ["male", "female"],
        "Fare": [100, 200]
    })

    df_clean = clean_data(df)
    assert df_clean["Age"].isnull().sum() == 0


def test_sex_encoding():
    df = pd.DataFrame({
        "Age": [20],
        "Embarked": ["S"],
        "Cabin": [None],
        "Sex": ["male"],
        "Fare": [100]
    })

    df_clean = clean_data(df)
    assert df_clean["Sex"].iloc[0] == 0


def test_cabin_filled():
    df = pd.DataFrame({
        "Age": [20],
        "Embarked": ["S"],
        "Cabin": [None],
        "Sex": ["female"],
        "Fare": [100]
    })

    df_clean = clean_data(df)
    assert df_clean["Cabin"].iloc[0] == "Unknown"