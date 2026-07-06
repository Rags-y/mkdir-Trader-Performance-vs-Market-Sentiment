from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.feature_engineering import create_features
from src.analysis import run_analysis

def main():

    sentiment, trades = load_data()

    merged = preprocess_data(sentiment, trades)

    merged = create_features(merged)

    run_analysis(merged)

if __name__ == "__main__":
    main()