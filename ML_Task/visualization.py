
# visualization.py

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_dataset(file_path):
    """
    Load dataset using Pandas
    """
    return pd.read_csv(file_path)


def create_graph_folder():
    """
    Create graphs folder if it does not exist
    """
    folder = os.path.join(os.path.dirname(__file__), "graphs")

    if not os.path.exists(folder):
        os.makedirs(folder)

    return folder


def bar_chart(df, folder):
    """
    Create Bar Chart
    """

    plt.figure(figsize=(8,5))

    sns.barplot(x="Month", y="Sales", data=df)

    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales")

    plt.tight_layout()

    plt.savefig(os.path.join(folder, "bar_chart.png"))

    plt.close()


def line_chart(df, folder):
    """
    Create Line Chart
    """

    plt.figure(figsize=(8,5))

    plt.plot(
        df["Month"],
        df["Profit"],
        marker="o",
        linewidth=2
    )

    plt.title("Monthly Profit")

    plt.xlabel("Month")

    plt.ylabel("Profit")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(os.path.join(folder, "line_chart.png"))

    plt.close()


def pie_chart(df, folder):
    """
    Create Pie Chart
    """

    plt.figure(figsize=(7,7))

    plt.pie(
        df["Sales"],
        labels=df["Month"],
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Sales Distribution")

    plt.tight_layout()

    plt.savefig(os.path.join(folder, "pie_chart.png"))

    plt.close()