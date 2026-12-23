from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Stock Data Server", host="127.0.0.1", port=8000)


@mcp.tool()
def get_stock_price(ticker: str) -> str:
    """
    Get the current stock price for a ticker symbol.
    Use this when asked about stock prices.

    Args:
        ticker: Stock ticker symbol (e.g., AAPL, MSFT, NVDA)
    """
    # Mock data — in production, call a real API like Yahoo Finance
    prices = {
        "AAPL": {"price": 195.50, "change": "+1.2%", "volume": "45M"},
        "MSFT": {"price": 420.00, "change": "+0.8%", "volume": "22M"},
        "NVDA": {"price": 875.00, "change": "+3.5%", "volume": "55M"},
        "GOOGL": {"price": 175.20, "change": "-0.3%", "volume": "18M"},
        "TSLA": {"price": 245.80, "change": "+2.1%", "volume": "80M"},
    }

    data = prices.get(ticker.upper())
    if data:
        return f"""
Stock: {ticker.upper()}
Price: ${data['price']}
Change: {data['change']}
Volume: {data['volume']}
"""
    return f"No data available for {ticker}"


@mcp.tool()
def get_sector_overview(sector: str) -> str:
    """
    Get an overview of a market sector's performance.

    Args:
        sector: Market sector (e.g., technology, healthcare, energy)
    """
    sectors = {
        "technology": {"trend": "Bullish", "pe": 28.5, "top": "NVDA, AAPL, MSFT"},
        "healthcare": {"trend": "Neutral", "pe": 22.1, "top": "LLY, UNH, JNJ"},
        "energy": {"trend": "Bearish", "pe": 12.3, "top": "XOM, NEE, FSLR"},
    }

    data = sectors.get(sector.lower())
    if data:
        return f"""
Sector: {sector.upper()}
Trend: {data['trend']}
P/E Ratio: {data['pe']}
Top Stocks: {data['top']}
"""
    return f"No data for sector: {sector}"


@mcp.tool()
def calculate_portfolio(holdings: str) -> str:
    """
    Calculate the total value of a stock portfolio.

    Args:
        holdings: Comma-separated holdings in format 'TICKER:SHARES' 
                  (e.g., 'AAPL:10,MSFT:5,NVDA:3')
    """
    prices = {"AAPL": 195.50, "MSFT": 420.00, "NVDA": 875.00,
              "GOOGL": 175.20, "TSLA": 245.80}

    total = 0
    breakdown = []

    for holding in holdings.split(","):
        parts = holding.strip().split(":")
        if len(parts) != 2:
            continue
        ticker, shares = parts[0].strip().upper(), int(parts[1].strip())
        price = prices.get(ticker, 0)
        value = price * shares
        total += value
        breakdown.append(
            f"  {ticker}: {shares} shares × ${price} = ${value:,.2f}")

    result = "Portfolio Breakdown:\n" + "\n".join(breakdown)
    result += f"\n\nTotal Value: ${total:,.2f}"
    return result


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
