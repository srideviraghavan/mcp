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

## Async Agents SDK (OAuth)

This repo also includes an async-only Python SDK scaffold at `sample_example.agents_sdk`.

### Configure environment

```powershell
$env:AGENTS_API_BASE_URL="https://api.example.com"
$env:AGENTS_OAUTH_TOKEN_URL="https://auth.example.com/oauth/token"
$env:AGENTS_OAUTH_CLIENT_ID="your-client-id"
$env:AGENTS_OAUTH_CLIENT_SECRET="your-client-secret"
$env:AGENTS_OAUTH_SCOPE="agents.read agents.write"
$env:AGENTS_DEMO_AGENT_ID="example-agent"
```

### Run the SDK demo

```powershell
uv run sample-agents-sdk-demo
```

### Use from code

```python
from sample_example.agents_sdk import AgentRunRequest, AgentsSDKClient, OAuthClientCredentials

oauth = OAuthClientCredentials(
    token_url="https://auth.example.com/oauth/token",
    client_id="client-id",
    client_secret="client-secret",
    scope="agents.read agents.write",
)

async with AgentsSDKClient(base_url="https://api.example.com", oauth=oauth) as sdk:
    response = await sdk.run_agent(
        AgentRunRequest(agent_id="example-agent", input="hello", metadata={})
    )
    print(response)
```
