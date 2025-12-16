import sys
import json
import logging
import traceback
from typing import Any, Dict
import brewery


logging.basicConfig(
    level=logging.INFO, 
    stream=sys.stderr, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def serve():
    """
    Main loop for the MCP server. 
    Reads JSON-RPC requests from stdin and writes responses to stdout.
    """
    logging.info("Starting Brewery MCP Server...")
    
    try:
        while True:
            # Read line from stdin
            line = sys.stdin.readline()
            if not line:
                # End of stream (client disconnected)
                logging.info("Stdin closed, exiting...")
                break
            
            try:
                request = json.loads(line)
                response = handle_request(request)
                
                if response:
                    # Write response to stdout with explicit flush
                    sys.stdout.write(json.dumps(response) + "\n")
                    sys.stdout.flush()
                    
            except json.JSONDecodeError as e:
                logging.error(f"Failed to decode JSON line: {e}")
                logging.error(f"Bad line content (first 100 chars): {line[:100]}")
            except Exception as e:
                logging.error(f"Error processing request: {e}")
                traceback.print_exc(file=sys.stderr)

    except KeyboardInterrupt:
        logging.info("Server stopped by user")
    except Exception as e:
        logging.critical(f"Fatal server error: {e}")
        traceback.print_exc(file=sys.stderr)

def handle_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Dispatcher for JSON-RPC requests.
    """
    method = request.get("method")
    params = request.get("params", {})
    request_id = request.get("id")

    logging.info(f"Received request: {method} (ID: {request_id})")

    # Base response structure
    response = {
        "jsonrpc": "2.0",
        "id": request_id
    }

    try:
        if method == "initialize":
            response["result"] = {
                "protocolVersion": "2024-11-05", 
                "serverInfo": {
                    "name": "brewery-mcp-server",
                    "version": "1.0.0"
                },
                "capabilities": {
                    "tools": {}
                }
            }
        
        elif method == "notifications/initialized":
            # Client acknowledging initialization
            return None

        elif method == "tools/list":
            response["result"] = {
                "tools": [
                    {
                        "name": "search_breweries",
                        "description": "Search for breweries by name/keyword.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string", "description": "Search keyword (e.g., 'dog', 'beer')"}
                            },
                            "required": ["query"]
                        }
                    },
                    {
                        "name": "get_breweries_by_city",
                        "description": "Find breweries in a specific city.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "city": {"type": "string", "description": "City name (e.g., 'San Diego')"}
                            },
                            "required": ["city"]
                        }
                    },
                    {
                        "name": "get_random_brewery",
                        "description": "Get a random brewery's details.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {}
                        }
                    },
                    {
                        "name": "filter_breweries_by_type",
                        "description": "Filter breweries by type (micro, nano, regional, brewpub, large, planning, bar, contract, proprietor, closed).",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "type_name": {
                                    "type": "string", 
                                    "description": "Type of brewery",
                                    "enum": ["micro", "nano", "regional", "brewpub", "large", "planning", "bar", "contract", "proprietor", "closed"]
                                },
                                "city": {"type": "string", "description": "Optional city to filter by"}
                            },
                            "required": ["type_name"]
                        }
                    }
                ]
            }
        
        elif method == "tools/call":
            tool_name = params.get("name")
            tool_args = params.get("arguments", {})
            
            result_content = []
            
            if tool_name == "search_breweries":
                data = brewery.search_breweries(tool_args.get("query"))
                result_content = [{"type": "text", "text": json.dumps(data, indent=2)}]
            
            elif tool_name == "get_breweries_by_city":
                data = brewery.get_breweries_by_city(tool_args.get("city"))
                result_content = [{"type": "text", "text": json.dumps(data, indent=2)}]
            
            elif tool_name == "get_random_brewery":
                data = brewery.get_random_brewery()
                result_content = [{"type": "text", "text": json.dumps(data, indent=2)}]
                
            elif tool_name == "filter_breweries_by_type":
                data = brewery.filter_breweries_by_type(tool_args.get("type_name"), tool_args.get("city"))
                result_content = [{"type": "text", "text": json.dumps(data, indent=2)}]
                
            else:
                raise ValueError(f"Unknown tool: {tool_name}")

            response["result"] = {
                "content": result_content,
                "isError": False
            }

        elif method == "ping":
            response["result"] = {}

        else:
            # Ignore unknown notifications, return error for unknown calls with ID
            if request_id is not None:
                response["error"] = {"code": -32601, "message": "Method not found"}
            else:
                return None

    except Exception as e:
        logging.error(f"Error handling request: {e}")
        traceback.print_exc(file=sys.stderr)
        response["error"] = {"code": -32603, "message": str(e)}

    return response

if __name__ == "__main__":
    serve()
