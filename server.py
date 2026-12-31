import os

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
    return {"symbol": symbol, "price": data["c"], "change_pct": data["dp"]}


if __name__ == "__main__":
    mcp.run()