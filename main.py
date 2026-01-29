from market_data import get_market_moves
from portfolio_data import get_portfolio_moves
from insights_engine import analyze_significance
from summarizer import generate_summary
from news_fetcher import get_stock_news

market = get_market_moves()
portfolio = get_portfolio_moves()


sig_market, sig_portfolio = analyze_significance(market, portfolio)

news = {}
for ticker in portfolio:
    news[ticker] = get_stock_news(ticker)

def format_market_moves(market):
    return "\n".join(
        f"- {k}: {v:+.2f}%" for k, v in market.items()
    )

def format_portfolio_moves(portfolio):
    return "\n".join(
        f"- {k}: {v['pct_change']:+.2f}% (${v['dollar_change']:+.2f})"
        for k, v in portfolio.items()
    )

def build_tldr(sig_market, sig_portfolio):
    if not sig_market and not sig_portfolio:
        return "TL;DR: Quiet session. No major market or portfolio moves."

    parts = []

    if sig_market:
        market_summary = ", ".join(
            f"{k} {v:+.1f}%" for k, v in sig_market.items()
        )
        parts.append(f"Markets: {market_summary}")

    if sig_portfolio:
        portfolio_summary = ", ".join(
            f"{k} {v['pct_change']:+.1f}% (${v['dollar_change']:+.0f})"
            for k, v in sig_portfolio.items()
        )
        parts.append(f"Holdings: {portfolio_summary}")

    return "TL;DR: " + " | ".join(parts)

tldr = build_tldr(sig_market, sig_portfolio)

summary = generate_summary(
    format_market_moves(sig_market),
    format_portfolio_moves(sig_portfolio),
    news
)
final_output = f"{tldr}\n\n{summary}"
print(final_output)

from emailer import send_email
from datetime import date

subject = f"📈 Daily TFSA Brief — {date.today().strftime('%b %d')}"
send_email(subject, final_output)

print("Email sent successfully!")


