from mcp.server.fastmcp import FastMCP

mcp = FastMCP("sample-example")


@mcp.tool()
def greet(name: str) -> str:
    """Return a greeting for a provided name."""
    return f"Hello, {name}! This response came from the MCP sample tool."


def run() -> None:
    """Start the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    run()
