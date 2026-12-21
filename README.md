Stock Chatbot

A LangGraph chatbot that answers questions about how stocks are performing, such as "How is Nvidia doing today?"

The project has two parts, built separately for now:

Stock chatbot (stock_market_chatbot.ipynb): a LangGraph agent that uses web search to look up stock performance.
MCP server (stock_server.py): a FastMCP server with three stock tools. It will be connected to the chatbot later.
Project structure
stock-chatbot/
├── .env                        # OpenRouter API key (do not commit)
├── pyproject.toml              # Project dependencies (managed by uv)
├── stock_market_chatbot.ipynb  # LangGraph stock chatbot
└── stock_server.py             # FastMCP stock data server
Setup
Install the dependencies:
bash
uv add python-dotenv langchain-openai langgraph langchain-community ddgs langgraph-checkpoint-sqlite fastmcp
uv add --dev ipykernel
Create a .env file:
API_KEY=your-openrouter-key
Open stock_market_chatbot.ipynb, select the project's .venv as the kernel, and run the cells from top to bottom.
How the chatbot works
START → chatbot → (needs a search?) → tools → chatbot → END
Model: openai/gpt-4o-mini through OpenRouter
Tool: DuckDuckGo web search
Memory: conversations are saved to chat_memory.db with SqliteSaver, so the chatbot remembers follow-up questions
MCP server

stock_server.py provides three tools:

Tool	What it does
get_stock_price	Price, daily change and volume for a ticker
get_sector_overview	Trend, P/E ratio and top stocks for a sector
calculate_portfolio	Total value of holdings such as AAPL:10,MSFT:5

Run it on its own with:

bash
uv run stock_server.py

All server data is sample data, not live prices.

Connecting the MCP server (planned)
Install the MCP packages. Keep the version limits, because langchain-mcp-adapters does not support mcp version 2 yet:
bash
uv add "mcp<2" "fastmcp<4" langchain-mcp-adapters
Load the server's tools in the notebook with MultiServerMCPClient and add them to the existing tools list.
Switch the chatbot to async: ainvoke, async def for the chatbot node and ask, and AsyncSqliteSaver for memory.
Update the system prompt to use the MCP tools first and web search for anything else.
To do
[ ] Connect the MCP server to the chatbot
[ ] Fix calculate_portfolio: unknown tickers count as $0, and part shares (e.g. AAPL:2.5) crash it
[ ] Replace the sample data with a real price source
Disclaimer

This chatbot gives information only. It is not financial advice.