import os
from config import DATA_PATH, OUTPUT_DIR, PLOT_DIR
from data_cleaning import clean_data
from eda import perform_eda
from visualizations import create_plots
from insights import generate_insights

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Data cleaning
    df = clean_data(DATA_PATH)

    # EDA
    summary, correlation = perform_eda(df)

    # Visualizations
    create_plots(df, PLOT_DIR)

    # Insights
    generate_insights(
        df,
        summary,
        correlation,
        f"{OUTPUT_DIR}/insights.txt"
    )

    print("Analysis completed successfully!")

if __name__ == "__main__":
    main()
