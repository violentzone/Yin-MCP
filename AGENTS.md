# AGENTS.md

Shared instructions for all coding agents working in this repository. `CLAUDE.md` imports this file, so make shared changes here.

## Project state

Yin-MCP is a Python MCP server for the Hermes agent, built on [FastMCP](https://gofastmcp.com) 4.x. `main.py` defines the server as `mcp`, but it has **no tools, prompts or resources yet**, and there are no tests. Update this file when the first tool lands.

The version is set in both `pyproject.toml` and `main.py`; keep them in sync.

## Commands

Use `uv` for everything; never `pip` or `conda`.

```shell
uv sync                  # create/update .venv from uv.lock
uv add <package>         # add a dependency (updates pyproject.toml and uv.lock)
```

Run and inspect the server. Use the `fastmcp` CLI: `main.py` has no `mcp.run()` call, so `uv run python main.py` exits without serving.

```shell
uv run fastmcp run main.py                       # run the server
uv run fastmcp list main.py --input-schema       # list tools with their schemas
uv run fastmcp call main.py <tool> key=value     # call one tool
uv run fastmcp dev inspector main.py             # open the MCP Inspector
```

The CLI looks for a module-level object named `mcp`, `server` or `app`; for any other name use `main.py:<name>`.

No linter or type checker is configured. `pytest` is the chosen test framework but is not installed yet: run `uv add --dev pytest` before writing the first test, then:

```shell
uv run pytest
uv run pytest tests/test_file.py::test_name      # single test
```

## FastMCP notes

- The installed version is 4.x. Many online examples target 2.x or 3.x, so check the API against `.venv/Lib/site-packages/fastmcp` (Windows path) when unsure.
- A tool's type hints become its input schema and its docstring becomes the description the client model reads. Both are part of the public interface.
- With the stdio transport, stdout carries the protocol. Send logs to stderr and never `print()` from server code.
- Test tools in memory, without a subprocess or network:

```python
async with Client(mcp) as client:
    result = await client.call_tool("add", {"a": 1, "b": 2})
    assert result.data == 3
```

## Conventions

- Python 3.13 is the minimum (`requires-python`); local development uses 3.14 (`.python-version`). Don't use 3.14-only features.
- Type hints everywhere; dataclasses rather than dicts for structured data; f-strings only.
- Functions under 30 lines; Google-style docstrings on public functions.
- Tests use `pytest` with fixtures, never `unittest`. Mark slow tests with `@pytest.mark.slow`.
- Paths and API keys come from environment variables or config files.
- Conventional commits: `feat:`, `fix:`, `chore:`, `refactor:`.

For FastMCP, start from https://gofastmcp.com/llms.txt. Check the installed FastMCP version, then read the relevant pages before writing code.