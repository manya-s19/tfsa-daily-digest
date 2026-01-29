import yfinance as yf

MARKET_INDEXES = {
    "S&P 500": "^GSPC",
    "Nasdaq": "^IXIC",
    "TSX": "^GSPTSE"
}

def get_market_moves():
    data = {}
    for name, ticker in MARKET_INDEXES.items():
        hist = yf.download(ticker, period="2d", progress=False)
        prev = hist["Close"].iloc[-2].item()
        curr = hist["Close"].iloc[-1].item()
        pct = ((curr - prev) / prev) * 100

        data[name] = round(pct, 2)

    return data

if __name__ == "__main__":
    print(get_market_moves())
