# Yin-MCP

An MCP server for the Hermes agent, built with [FastMCP](https://gofastmcp.com). The goal is to control home devices in natural language and get help with annoying tasks that are easy to forget.

> **Status: early skeleton.** The server starts, but it has no tools, prompts or resources yet.

## Requirements

- Python 3.13 or later (`.python-version` selects 3.14 for local development)
- [uv](https://docs.astral.sh/uv/)

## Setup

```shell
git clone https://github.com/violentzone/Yin-MCP.git
cd Yin-MCP
uv sync
```

## Usage

Run the server over stdio:

```shell
uv run fastmcp run main.py
```

Inspect it during development:

```shell
uv run fastmcp inspect main.py          # name, version and component counts
uv run fastmcp list main.py             # list tools (currently none)
uv run fastmcp dev inspector main.py    # open the MCP Inspector
```

### Connect an MCP client

For clients that use the common `mcpServers` JSON format, replace the path with your own checkout:

```json
{
  "mcpServers": {
    "yin-mcp": {
      "command": "uv",
      "args": ["--directory", "/path/to/Yin-MCP", "run", "fastmcp", "run", "main.py"]
    }
  }
}
```

## Project layout

| Path | Purpose |
| --- | --- |
| `main.py` | Defines the FastMCP server (`mcp`) |
| `pyproject.toml`, `uv.lock` | Project metadata and locked dependencies |
| `AGENTS.md` | Conventions and commands for coding agents |
| `CLAUDE.md` | Claude Code entry point; imports `AGENTS.md` |

## Roadmap

- [ ] Home device control
- [ ] Reminders and help with easily forgotten tasks
