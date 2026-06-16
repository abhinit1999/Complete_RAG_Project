from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Math")
@mcp.tool()
def add(a: int, b:int):
    """add or do the summation of the numbers
    Args:
        a (int) first int
        b (int) second int

    return:
        int: output int
    """
    # return f"The summation of {a} and {b} is {a+b} "
    return (a+b)

@mcp.tool()
def multiply(a: int, b:int):
    """multiplication of the numbers
    Args:
        a (int) first int
        b (int) second int

    return:
        int: output int
    """
    # return f"The multiplication of {a} and {b} is {a*b} "
    return (a*b)

# The transport = "stdio" argument tells the server to
# Use standard input/output(stdin and astout) to 
# receive and respond to tool function call


if __name__=="__main__":
    mcp.run(transport="stdio")
