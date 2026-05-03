"""Async Python SDK client for Agents APIs using OAuth."""

from __future__ import annotations

from typing import Any

import httpx

from .auth import OAuthClientCredentials
from .errors import APIError
from .types import AgentRunRequest


class AgentsSDKClient:
    """Async-only SDK client for calling Agents APIs."""

    def __init__(
        self,
        base_url: str,
        oauth: OAuthClientCredentials,
        *,
        timeout_seconds: float = 30.0,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._oauth = oauth
        self._http_client = httpx.AsyncClient(timeout=timeout_seconds)

    async def close(self) -> None:
        await self._http_client.aclose()

    async def __aenter__(self) -> "AgentsSDKClient":
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        await self.close()

    async def _authorized_headers(self) -> dict[str, str]:
        token = await self._oauth.get_access_token(self._http_client)
        return {"Authorization": f"Bearer {token}"}

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> Any:
        url = f"{self._base_url}/{path.lstrip('/')}"
        headers = await self._authorized_headers()
        response = await self._http_client.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=json_body,
        )

        if response.status_code >= 400:
            raise APIError(response.status_code, response.text)

        if not response.content:
            return None

        content_type = response.headers.get("content-type", "")
        if "application/json" in content_type:
            return response.json()
        return response.text

    async def run_agent(self, request: AgentRunRequest) -> Any:
        """Start an agent run."""
        payload: dict[str, Any] = {
            "agent_id": request.agent_id,
            "input": request.input,
            "metadata": request.metadata,
        }
        return await self._request("POST", "/agents/runs", json_body=payload)

    async def get_run(self, run_id: str) -> Any:
        """Get agent run status or result."""
        return await self._request("GET", f"/agents/runs/{run_id}")

    async def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Generic GET for endpoints not yet wrapped by SDK helpers."""
        return await self._request("GET", path, params=params)

    async def post(self, path: str, json_body: dict[str, Any] | None = None) -> Any:
        """Generic POST for endpoints not yet wrapped by SDK helpers."""
        return await self._request("POST", path, json_body=json_body)
