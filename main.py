from fastmcp import FastMCP

INSTRUCTIONS = (
    "MCP server meant for the Hermes agent. It uses natural language to control "
    "home devices and to help with annoying tasks that I may forget."
)

mcp = FastMCP("Yin-MCP", INSTRUCTIONS, version="0.1.0")


@mcp.tool(
    name='health_check',
    description='Health check tool for Yin-MCP',
    output_schema={'type': 'object', 'properties': {'status': 'string'}}
)
def health_check():
    return {'status': 'ok'}

# TODO: For fist feature to build, tools for email bill analyzing, include setup and lookup