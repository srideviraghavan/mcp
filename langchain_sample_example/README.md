## langchain_sample_example

### Install

```powershell
uv sync
```

### Configure model access

Set environment variables for LM Studio (OpenAI-compatible API):

```powershell
$env:OPENAI_BASE_URL = "http://127.0.0.1:1234/v1"
$env:OPENAI_MODEL = "qwen/qwen3.5-9b"
$env:OPENAI_API_KEY = "lm-studio"
```

Notes:
- `OPENAI_API_KEY` is required by the client library even for local LM Studio.
- If you do not set these variables, the sample defaults to the values above.

### Run the LangChain tool-calling client

```powershell
uv run langchain-sample-client
```

This client:
- starts the sibling MCP server command `uv run --directory ../sample_example sample-example`
- loads MCP tools through `langchain-mcp-adapters`
- asks the LLM to call the `greet` tool
- executes the tool call and prints the final answer
