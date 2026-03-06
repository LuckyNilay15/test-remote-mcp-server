from fastmcp import FastMCP
import random

# Create an MCP server
mcp = FastMCP("Basic Remote MCP Server")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool()
def random_number(min_val: int, max_val: int) -> int:
    """Generate a random number in the given range [min_val, max_val]."""
    return random.randint(min_val, max_val)

@mcp.resource("echo://{message}")
def echo_resource(message: str) -> str:
    """A basic MCP resource that echoes back a message."""
    return f"Resource received: {message}"

if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http", host="0.0.0.0", port=8000)

