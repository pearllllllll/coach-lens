from mcp.server import MCPServer

mcp = MCPServer("coach-lens")

#implementing tool execution
@mcp.tool()
def hello(name:str) -> str:
    "Say hello. To check that the server is connected."
    return f"Hello, {name}. Coach lens is running."

#initialize and run server
if __name__ == "__main__":
    mcp.run(transport="stdio")
