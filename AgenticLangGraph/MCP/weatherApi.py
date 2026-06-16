from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather location"""
    return f"It's alwasy raining in {location}"

@mcp.tool()
async def brave_search(query: str)->str:
    """Search for weather details by query"""
    return f"It's alwasy raining in {query}"


if __name__=="__main__":
    mcp.run(transport="streamable-http")
