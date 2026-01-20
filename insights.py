def generate_insights(df, summary, correlation, output_path):
    best_month = df.loc[df["Profit"].idxmax(), "Month"]
    worst_month = df.loc[df["Profit"].idxmin(), "Month"]

    insights = f"""
Business Insights Report
------------------------
Best Performing Month: {best_month}
Worst Performing Month: {worst_month}

Average Sales: {summary.loc['mean', 'Sales']}
Average Profit: {summary.loc['mean', 'Profit']}

Correlation Between Sales & Profit:
{correlation.loc['Sales', 'Profit']}
"""

    with open(output_path, "w") as f:
        f.write(insights)
