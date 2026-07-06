# Trader Performance vs Market Sentiment Analysis

## Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance on the Hyperliquid trading platform. The objective is to determine whether market sentiment influences trading behavior, profitability, and trading strategies.

---

## Objectives

- Clean and preprocess two datasets
- Merge trader data with market sentiment
- Perform exploratory data analysis (EDA)
- Analyze trader profitability under different market sentiments
- Identify trading behavior patterns
- Generate actionable trading recommendations

---

## Datasets

### 1. Bitcoin Fear & Greed Index

Contains daily market sentiment values.

Columns include:

- Date
- Classification (Fear, Greed, Neutral, Extreme Greed)

### 2. Hyperliquid Historical Trader Data

Contains historical trading activity.

Important columns:

- Account
- Coin
- Execution Price
- Size USD
- Side
- Closed PnL
- Fee
- Timestamp

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## Project Structure

```
Trader-Performance-vs-Market-Sentiment/

├── data/
├── notebooks/
├── outputs/
├── reports/
├── src/
├── run_analysis.py
├── requirements.txt
├── README.md
```

---

## Methodology

1. Data Loading
2. Data Cleaning
3. Timestamp Conversion
4. Dataset Merging
5. Feature Engineering
6. Exploratory Data Analysis
7. Trader Performance Analysis
8. Strategy Recommendation

---

## Key Insights

- Trader profitability varies across market sentiment conditions.
- Greed periods generally show higher average profits.
- Fear periods contain the highest number of trades.
- Trade size changes with market sentiment.
- Different trader groups behave differently under different market conditions.

---

## Outputs

The project generates:

- Clean merged dataset
- Summary statistics
- Trader summary
- Charts
- Final notebook

---

## How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python run_analysis.py
```

Or open

```
notebooks/Final_Analysis.ipynb
```

and click **Run All**.

---

## Author

Raghav Kumar