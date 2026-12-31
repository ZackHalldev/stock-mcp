from mcp.server import MCPServer

mcp = MCPServer("stock-mcp")


@mcp.tool()
def get_quote(symbol: str) -> str:
    """Get the current stock quote for a ticker symbol."""
    return f"{symbol.upper()}: $123.45 (fake)"


if __name__ == "__main__":
    mcp.run()