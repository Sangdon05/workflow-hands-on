import os

from dotenv import load_dotenv
from fastmcp import FastMCP

from tools import register_all_tools

load_dotenv()

mcp = FastMCP("CommonMCPServer")


if __name__ == "__main__":
    register_all_tools(mcp)

    port = int(os.getenv("MCP_PORT", "8001"))
    host = os.getenv("MCP_HOST", "0.0.0.0")

    mcp.run(transport="sse", host=host, port=port)
