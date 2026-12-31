# stock-mcp

An MCP server that gives Claude live stock quotes and news. Ask Claude "how is NVDA doing and why?" and it calls my Python code to find out.

I'm a business student building my AI skills. I'd been using connectors other people made and wanted to build my own. The tools come from [tiny-agent](https://github.com/ZackHalldev/tiny-agent), where I wrote the agent loop by hand. Here, Claude Desktop runs the loop and my server provides the tools.

![Claude using stock-mcp](docs/example.png)

## How it works

1. Claude Desktop starts `server.py` when it opens.
2. The server tells Claude which tools it has and what they do.
3. When a question needs stock data, Claude picks a tool and calls it.
4. The server gets the data from Finnhub and sends it back.

## Tools

- `get_quote`: the latest price, today's percent change, and the time of the quote.
- `get_news`: up to 5 headlines about a company from the last 2 days.

## Run it

You need Windows, Python 3.11+, Claude Desktop, and a Finnhub API key.

```
git clone https://github.com/ZackHalldev/stock-mcp.git
cd stock-mcp
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your `FINNHUB_API_KEY`.

Quit Claude Desktop, then add this to `claude_desktop_config.json` with your own paths:

```json
"mcpServers": {
  "stock-mcp": {
    "command": "C:\\path\\to\\stock-mcp\\.venv\\Scripts\\python.exe",
    "args": ["C:\\path\\to\\stock-mcp\\server.py"]
  }
}
```

On my machine, that file was in `%LOCALAPPDATA%\Claude-Data\claude_pzs8sxrjxfjjc\`, not the `%APPDATA%\Claude` folder most guides mention.

Open Claude Desktop again and check that `stock-mcp` says "running" under Settings > Developer.

## Limitations

- The news is often off-topic. Asked about NVDA, it returned headlines about Visa and Akamai.
- `get_news` only returns headlines, so it often can't explain a move. In the screenshot, the quote came from stock-mcp and the reasons came from Claude's own web search.