# main.py

import os

from visualization import (
    load_dataset,
    create_graph_folder,
    bar_chart,
    line_chart,
    pie_chart
)


def main():

    current_folder = os.path.dirname(os.path.abspath(__file__))

    file = os.path.join(current_folder, "sample_dataset.csv")

    df = load_dataset(file)

    folder = create_graph_folder()

    bar_chart(df, folder)

    line_chart(df, folder)

    pie_chart(df, folder)

    print("===================================")
    print("Data Visualization Completed")
    print("===================================")

    print("\nGraphs saved in:")

    print(folder)

    print("\nInsights")

    print("-------------------------")

    print("• Sales increase almost every month.")

    print("• Profit also increases with sales.")

    print("• June has the highest sales.")

    print("• January has the lowest sales.")


if __name__ == "__main__":
    main()