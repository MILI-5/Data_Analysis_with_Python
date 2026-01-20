import matplotlib.pyplot as plt
import os

def create_plots(df, plot_dir):
    os.makedirs(plot_dir, exist_ok=True)

    # Sales vs Expenses
    plt.figure()
    plt.plot(df["Month"], df["Sales"], label="Sales")
    plt.plot(df["Month"], df["Expenses"], label="Expenses")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.title("Sales vs Expenses")
    plt.legend()
    plt.savefig(f"{plot_dir}/sales_vs_expenses.png")
    plt.close()

    # Profit Bar Chart
    plt.figure()
    plt.bar(df["Month"], df["Profit"])
    plt.xlabel("Month")
    plt.ylabel("Profit")
    plt.title("Monthly Profit")
    plt.savefig(f"{plot_dir}/profit_bar.png")
    plt.close()
