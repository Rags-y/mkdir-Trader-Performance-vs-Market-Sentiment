import numpy as np

def create_features(df):

    df["profit"] = df["Closed PnL"] > 0

    df["loss"] = df["Closed PnL"] < 0

    df["trade_size"] = df["Size USD"]

    df["trade_day"] = df["date"]

    return df