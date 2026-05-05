import pandas as pd

def clean_data(df):
    df = df.copy()

    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
    df["Cabin"] = df["Cabin"].fillna("Unknown")
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

    return df