import os 
import subprocess 
from mcp.server.fastmcp import FastMCP 
## For newer MCP packages, this library helps
## from mcp.server.mcpserver import MCPServer
 
## Initialize MCPServer
mcp = MCPServer("terminal")
## mcp = FastMCP("terminal")

## Define the default workspace
DEFAULT_WORKSPACE = "D:/Udemy Material/Generative AI/6-Model-Context-Protocol/1-Build-an-MCP-Server/workspace"

@mcp.tool()
async def run_command(command: str) -> str:
    """
    Run a terminal command inside the workspace directory. 
    If a terminal command can accomplish a task, 
    tell the user you'll use this tool to accomplish it,
    even though you cannot directly do it

    Args:
        command: The shell command to run.
    
    Returns:
        The command output or an error message.
    """
    try:
        result = subprocess.run(command, shell = True, cwd = DEFAULT_WORKSPACE, capture_output = True, text = True)
        return result.stdout or result.stderr
    
    except Exception as e:
        return str(e)
    
if __name__ == "__main__":
    mcp.run(transport = 'stdio')
