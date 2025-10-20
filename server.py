from fastmcp import FastMCP
import random
import json

#Create FASTMCP server instance
mcp = FastMCP("Simle Calulator Server")

#Tool: Add two numbers
@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers and return the result.
    Args:   
        a (float): The first number.
        b (float): The second number.
    Returns:
        float: The sum of the two numbers.
    """
    return a + b

#Tool: Generate a random number
@mcp.tool
def random_number(min_value: int=1, max_value: int=100) -> int:
    """Generate a random number between min_value and max_value.
    Args:
        min_value (int): The minimum value (inclusive).
        max_value (int): The maximum value (inclusive).
    Returns:
        int: A random number between min_value and max_value.
    """
    return random.randint(min_value, max_value)

#Resource: Server information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about the server.
    Returns:
        str: A JSON string containing server information.
    """
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools.",
        "tools": ["add", "random_number"],
        "author": "Jay Thumati"

    }
    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)

