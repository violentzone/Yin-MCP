from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastmcp import FastMCP

from db.connector import aengine

INSTRUCTIONS = (
    "MCP server meant for the Hermes agent. It uses natural language to control "
    "home devices and to help with annoying tasks that I may forget."
)

@asynccontextmanager
async def lifespan(server: FastMCP) -> AsyncIterator[dict[str, object]]:
    """Dispose the database engine when the server shuts down."""
    try:
        yield {}
    finally:
        await aengine.dispose()


mcp = FastMCP("Yin-MCP", INSTRUCTIONS, version="0.1.0", lifespan=lifespan)


@mcp.tool(
    name='health_check',
    description='Health check tool for Yin-MCP',
    output_schema={'type': 'object', 'properties': {'status': {'type': 'string'}}}
)
def health_check():
    return {'status': 'ok'}

# TODO: For fist feature to build, tools for email bill analyzing, include setup and lookup