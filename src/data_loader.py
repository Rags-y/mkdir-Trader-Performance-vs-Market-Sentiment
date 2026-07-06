import pandas as pd

def load_data():
    print("Loading datasets...")

    sentiment = pd.read_csv("data/fear_greed_index.csv")
    trades = pd.read_csv("data/historical_data.csv")

    print("Datasets loaded successfully!")

    return sentiment, trades


