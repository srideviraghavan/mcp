"""Demo entrypoint for the async Agents SDK."""

from __future__ import annotations

import asyncio
import os

from .auth import OAuthClientCredentials
from .client import AgentsSDKClient
from .types import AgentRunRequest


async def _main() -> None:
    base_url = os.environ["AGENTS_API_BASE_URL"]
    token_url = os.environ["AGENTS_OAUTH_TOKEN_URL"]
    client_id = os.environ["AGENTS_OAUTH_CLIENT_ID"]
    client_secret = os.environ["AGENTS_OAUTH_CLIENT_SECRET"]
    scope = os.getenv("AGENTS_OAUTH_SCOPE")
    demo_agent_id = os.getenv("AGENTS_DEMO_AGENT_ID", "example-agent")

    oauth = OAuthClientCredentials(
        token_url=token_url,
        client_id=client_id,
        client_secret=client_secret,
        scope=scope,
    )

    async with AgentsSDKClient(base_url=base_url, oauth=oauth) as client:
        response = await client.run_agent(
            AgentRunRequest(
                agent_id=demo_agent_id,
                input="Hello from async SDK demo",
                metadata={"source": "sample-agents-sdk-demo"},
            )
        )
        print(response)


def run() -> None:
    asyncio.run(_main())


if __name__ == "__main__":
    run()
