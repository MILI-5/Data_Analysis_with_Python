import pandas as pd

def clean_data(file_path):
    df = pd.read_csv(file_path)

    # Check missing values
    if df.isnull().sum().any():
        df = df.dropna()

    # Ensure numeric columns
    df["Sales"] = pd.to_numeric(df["Sales"])
    df["Expenses"] = pd.to_numeric(df["Expenses"])

    # Create Profit column
    df["Profit"] = df["Sales"] - df["Expenses"]

    return df
