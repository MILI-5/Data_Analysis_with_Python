def perform_eda(df):
    summary = df.describe()
    correlation = df[["Sales", "Expenses", "Profit"]].corr()
    return summary, correlation
