import pandas as pd

def run_analysis(df):

    print("=" * 70)
    print("TRADER PERFORMANCE VS MARKET SENTIMENT ANALYSIS")
    print("=" * 70)

    print(f"\nDataset Shape: {df.shape}")

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nSentiment Distribution")
    print(df["classification"].value_counts())

    print("\nAverage Closed PnL by Sentiment")
    print(
        df.groupby("classification")["Closed PnL"]
        .agg(["count", "mean", "median", "sum"])
        .round(2)
    )

    print("\nAverage Trade Size")
    print(
        df.groupby("classification")["Size USD"]
        .mean()
        .round(2)
    )



    print("\nAverage Trading Fee")
    print(
        df.groupby("classification")["Fee"]
        .mean()
        .round(4)
    )

    print("\nTop 10 Most Profitable Traders")

    top_traders = (
        df.groupby("Account")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(top_traders)

    print("\nAnalysis Completed Successfully!")