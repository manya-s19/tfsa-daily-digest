import requests
import os

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_stock_news(ticker):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": ticker,
        "sortBy": "publishedAt",
        "pageSize": 3,
        "apiKey": NEWS_API_KEY
    }
    res = requests.get(url, params=params).json()
    return [a["title"] for a in res.get("articles", [])]
