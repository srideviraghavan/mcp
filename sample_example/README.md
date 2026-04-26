## sample_example MCP demo

### Install

```powershell
uv sync
```

### Start the MCP server

```powershell
uv run sample-example
```

This starts a stdio MCP server with one tool:
- `greet(name: str) -> str`

### Run the sample client

```powershell
uv run sample-client
```

The client starts the server, calls `greet`, and prints the response payload.
