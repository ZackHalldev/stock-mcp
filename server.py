import os
from datetime import date, datetime, timedelta

import requests
from dotenv import load_dotenv
from mcp.server import MCPServer

load_dotenv()

mcp = MCPServer("stock-mcp")


def finnhub(path, params):
    response = requests.get(
        f"https://finnhub.io/api/v1/{path}",
        params=params,
        headers={"X-Finnhub-Token": os.environ["FINNHUB_API_KEY"]},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def get_quote(symbol: str) -> dict:
    """Get the latest price and today's percent change for a US-listed stock."""
    symbol = symbol.upper()
    data = finnhub("quote", {"symbol": symbol})
    if not data.get("c"):
        return {"error": f"No quote found for {symbol}"}
    return {
        "symbol": symbol,
        "price": data["c"],
        "change_pct": data["dp"],
        "as_of": datetime.fromtimestamp(data["t"]).astimezone().isoformat(),
    }


@mcp.tool()
def get_news(symbol: str) -> dict:
    """Get up to 5 recent headlines about a US-listed company from the last 2 days."""
    symbol = symbol.upper()
    today = date.today()
    articles = finnhub("company-news", {
        "symbol": symbol,
        "from": (today - timedelta(days=2)).isoformat(),
        "to": today.isoformat(),
    })
    articles.sort(key=lambda a: a["datetime"], reverse=True)
    return {
        "symbol": symbol,
        "articles": [{"headline": a["headline"], "source": a["source"]} for a in articles[:5]],
    }


if __name__ == "__main__":
    mcp.run()