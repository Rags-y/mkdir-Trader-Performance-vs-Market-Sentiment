import pandas as pd

def preprocess_data(sentiment, trades):

    sentiment["date"] = pd.to_datetime(
        sentiment["date"]
    )

    trades["date"] = pd.to_datetime(
        trades["Timestamp"],
        unit="ms"
    ).dt.date

    sentiment["date"] = sentiment["date"].dt.date

    merged = trades.merge(
        sentiment[["date","classification"]],
        on="date",
        how="left"
    )

    return merged