"""
Python Script for Power BI (Matches 06th Sept: Python Script in Power BI)
Use in Power BI Desktop -> Get Data -> Python script OR Python Visual.
"""

import pandas as pd


def load_and_summarize(csv_path: str = "sales_dataset.csv") -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    summary = (
        df.groupby(["City", "Category"], as_index=False)
        .agg(
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
            Total_Quantity=("Quantity", "sum"),
            Orders=("Order_ID", "count"),
        )
        .sort_values("Total_Sales", ascending=False)
    )
    summary["Profit_Margin_Pct"] = (summary["Total_Profit"] / summary["Total_Sales"] * 100).round(2)
    return summary


if __name__ == "__main__":
    # When running standalone in VS Code to preview the Power BI summary table
    result = load_and_summarize("sales_dataset.csv")
    print(result.head(10).to_string(index=False))
