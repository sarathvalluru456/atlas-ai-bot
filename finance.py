import yfinance as yf

def market_brief():
    tickers = {
        "NIFTY 50": "^NSEI",
        "SENSEX": "^BSESN",
        "NASDAQ": "^IXIC"
    }

    lines = []

    for name, symbol in tickers.items():
        data = yf.Ticker(symbol).history(period="2d")

        if len(data) >= 2:
            last = data["Close"].iloc[-1]
            prev = data["Close"].iloc[-2]
            change = ((last - prev) / prev) * 100
            lines.append(f"• {name}: {last:.2f} ({change:+.2f}%)")

    return "📊 Market Brief\n\n" + "\n".join(lines)


def stock_price(symbol):
    ticker = yf.Ticker(symbol)
    data = ticker.history(period="2d")

    if len(data) == 0:
        return f"Could not fetch data for {symbol}"

    last = data["Close"].iloc[-1]
    return f"📈 {symbol.upper()} latest close: {last:.2f}"