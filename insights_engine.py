def analyze_significance(market_moves, portfolio_moves):
    significant_market = {
        k: v for k, v in market_moves.items() if abs(v) >= 1
    }

    significant_portfolio = {
        k: v for k, v in portfolio_moves.items() if abs(v["pct_change"]) >= 2
    }

    return significant_market, significant_portfolio
