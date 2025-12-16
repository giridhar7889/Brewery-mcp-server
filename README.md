# Open Brewery MCP Server 

A Model Context Protocol (MCP) server that connects your AI assistant to the [Open Brewery DB](https://www.openbrewerydb.org/). This allows your assistant to search for breweries, find places by city, discover random breweries, and filter by type (micro, brewpub, etc.).

##  Project Structure

```
brewery-mcp/
├── src/
│   ├── server.py       # The MCP server entry point (handles JSON-RPC over stdio)
│   └── brewery.py      # Service layer interacting with Open Brewery DB API
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

##  Setup & Installation

### Prerequisites
- Python 3.9+
- `pip`

### 1. Install Dependencies
```bash
cd brewery-mcp
pip install -r requirements.txt
```

### 2. Run the Server
The server uses `stdio` for communication, meaning it is designed to be run directly by an MCP client (like Claude Desktop). 

To test it manually or run it:
```bash
python src/server.py
```
(It will wait for JSON input on stdin. You can type manual JSON-RPC commands to test.)

### 3. Configure in Claude Desktop
Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "brewery": {
      "command": "python",
      "args": ["/absolute/path/to/brewery-mcp/src/server.py"]
    }
  }
}
```

##  Why this Server?

I chose **Open Brewery DB** because it perfectly represents the value of MCP:
1.  **Exploration**: It transforms a static database into an interactive discovery tool. Instead of just "searching," you can ask "Find me a microbrewery in San Diego" or "Plan a brewery tour in Austin."
2.  **Simplicity**: It requires no authentication keys, making it easy to share and run immediately.
3.  **Real-world Utility**: It helps users find local businesses and plan social outings, providing tangible value beyond abstract data processing.

##  Demo & Capabilities

### Capabilities (Tools)
- `search_breweries(query)`: Search by name (e.g., "Stone Brewing").
- `get_breweries_by_city(city)`: List all breweries in a city.
- `get_random_brewery()`: Returns a random discovery.
- `filter_breweries_by_type(type_name, city)`: Narrow down by specific types like "micro", "brewpub", or "regional".

### Demo Video -https://www.loom.com/share/f650892ab62247a2a54ff2803afdc27e
### Example Prompt

**User:** 
> "I'm planning a trip to Portland. Can you find me some microbreweries there? Also, show me a random brewery just for fun."

**MCP Client (Behind the scenes):**
1. Calls `filter_breweries_by_type(type_name="micro", city="Portland")`.
2. Calls `get_random_brewery()`.

**Response:**
> "Here are some microbreweries in Portland:
> 1. **Away Days Brewing Co.** - 1516 SE 10th Ave
> 2. **Baerlic Brewing Co** - 2235 SE 11th Ave
> ...
>
> And for your random discovery: **Yellow Springs Brewery** in Yellow Springs, Ohio! It's a microbrewery with a website at yellowspringsbrewery.com."

---


