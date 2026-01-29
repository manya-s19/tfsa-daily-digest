import json
import yfinance as yf
import os

def load_portfolio():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    portfolio_path = os.path.join(base_dir, "portfolio.json")
    with open("portfolio.json") as f:
        return json.load(f)

def get_portfolio_moves():
    portfolio = load_portfolio()
    tickers = list(portfolio.keys())

    prices = yf.download(tickers, period="2d", progress=False)["Close"]

    results = {}

    for ticker in tickers:
        prev = prices[ticker].iloc[-2].item()
        curr = prices[ticker].iloc[-1].item()
        pct = ((curr - prev) / prev) * 100
        dollar = (curr - prev) * portfolio[ticker]

        results[ticker] = {
            "pct_change": round(pct, 2),
            "dollar_change": round(dollar, 2)
        }

    return results

if __name__ == "__main__":
    print(get_portfolio_moves())
