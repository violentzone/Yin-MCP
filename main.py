from fastmcp import FastMCP

INSTRUCTIONS = (
    "MCP server meant for the Hermes agent. It uses natural language to control "
    "home devices and to help with annoying tasks that I may forget."
)

mcp = FastMCP("Yin-MCP", INSTRUCTIONS, version="0.5.0")
