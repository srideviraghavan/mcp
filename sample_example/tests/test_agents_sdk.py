from __future__ import annotations

import httpx
import pytest

from sample_example.agents_sdk.auth import OAuthClientCredentials
from sample_example.agents_sdk.client import AgentsSDKClient
from sample_example.agents_sdk.types import AgentRunRequest


@pytest.mark.asyncio
async def test_oauth_token_is_cached() -> None:
    call_count = 0

    async def handler(request: httpx.Request) -> httpx.Response:
        nonlocal call_count
        call_count += 1
        return httpx.Response(
            200,
            json={"access_token": "abc", "expires_in": 3600, "token_type": "Bearer"},
        )

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(transport=transport, base_url="https://auth.test") as client:
        oauth = OAuthClientCredentials(
            token_url="https://auth.test/oauth/token",
            client_id="id",
            client_secret="secret",
        )
        token_1 = await oauth.get_access_token(client)
        token_2 = await oauth.get_access_token(client)

    assert token_1 == "abc"
    assert token_2 == "abc"
    assert call_count == 1


@pytest.mark.asyncio
async def test_run_agent_sends_payload_and_auth_header() -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/oauth/token":
            return httpx.Response(200, json={"access_token": "xyz", "expires_in": 3600})

        assert request.headers["Authorization"] == "Bearer xyz"
        assert request.url.path == "/agents/runs"
        assert request.method == "POST"
        assert request.read() == b'{"agent_id":"agent-1","input":"hello","metadata":{"a":1}}'
        return httpx.Response(200, json={"id": "run-1", "status": "queued"})

    transport = httpx.MockTransport(handler)

    oauth = OAuthClientCredentials(
        token_url="https://api.test/oauth/token",
        client_id="id",
        client_secret="secret",
    )
    client = AgentsSDKClient(base_url="https://api.test", oauth=oauth)
    client._http_client = httpx.AsyncClient(transport=transport, base_url="https://api.test")

    response = await client.run_agent(
        AgentRunRequest(agent_id="agent-1", input="hello", metadata={"a": 1})
    )
    await client.close()

    assert response["id"] == "run-1"
