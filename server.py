import json 
#python library module that shows file and paths as objects instead of strings
from pathlib import Path 
from mcp.server import MCPServer
#sends error messages when tool call fails
from mcp.server.mcpserver.exceptions import ToolError

#path to server.py
COACHES_DIR = Path(__file__).parent / "coaches"

mcp = MCPServer("coach-lens")

#read every coach profile into a dict keyed by id
#string (key) ids and dict (values) profiles
#not called by claude as a tool
def load_coaches() -> dict[str, dict]:
    coaches = {} #empty dict
    for path in sorted(COACHES_DIR.glob("*.json")): #finds every JSON file in folder
        coach = json.loads(path.read_text(encoding="utf-8")) #reads file as string, then turns it into a dict
        coaches[coach["id"]] = coach #stores the prpfile under its own id
    return coaches #returns the dict

#implementing tool execution (intial trial) not relevant anymore
#@mcp.tool()
#def hello(name:str) -> str:
    #"Say hello. To check that the server is connected."
    #return f"Hello, {name}. Coach lens is running."

#Lists coaches and return list of dicts
@mcp.tool()
def list_coaches() -> list[dict]:
    #tool description
    "List the available coaches with their id, name, and lens. Use an id with get_coach."
    return [
        {"id": coach["id"], "name": coach["name"], "lens": coach["lens"]}
        for coach in load_coaches().values()
    ]

#Gets one coach's full profile
@mcp.tool()
def get_coach(coach_id: str) -> dict:
    #tool description
    "Get one coach's full profile by id. Call list_coaches to see the valid ids."
    coaches = load_coaches() #loads profiles
    if coach_id not in coaches: #if coach is invalid, sends error
        raise ToolError(f"Unknown coach id '{coach_id}'. Valid ids: {', '.join(coaches)}")
    return coaches[coach_id]

#initialize and run server
if __name__ == "__main__":
    mcp.run(transport="stdio")
