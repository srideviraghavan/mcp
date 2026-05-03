"""OAuth helpers for the async Agents SDK."""

from __future__ import annotations

import time
from dataclasses import dataclass

import httpx

from .errors import OAuthError


@dataclass(slots=True)
class OAuthToken:
    """An OAuth token with expiration metadata."""

    access_token: str
    expires_at: float
    token_type: str = "Bearer"

    def is_expired(self, leeway_seconds: int = 30) -> bool:
        return time.time() >= (self.expires_at - leeway_seconds)


class OAuthClientCredentials:
    """Fetches and caches OAuth tokens using client credentials flow."""

    def __init__(
        self,
        token_url: str,
        client_id: str,
        client_secret: str,
        scope: str | None = None,
    ) -> None:
        self._token_url = token_url
        self._client_id = client_id
        self._client_secret = client_secret
        self._scope = scope
        self._token: OAuthToken | None = None

    async def get_access_token(self, http_client: httpx.AsyncClient) -> str:
        if self._token and not self._token.is_expired():
            return self._token.access_token

        data: dict[str, str] = {"grant_type": "client_credentials"}
        if self._scope:
            data["scope"] = self._scope

        response = await http_client.post(
            self._token_url,
            data=data,
            auth=(self._client_id, self._client_secret),
        )
        if response.status_code >= 400:
            raise OAuthError(
                f"Token request failed with status {response.status_code}: {response.text}"
            )

        payload = response.json()
        access_token = payload.get("access_token")
        expires_in = payload.get("expires_in", 3600)
        token_type = payload.get("token_type", "Bearer")

        if not access_token:
            raise OAuthError("Token response missing 'access_token'.")

        self._token = OAuthToken(
            access_token=access_token,
            expires_at=time.time() + float(expires_in),
            token_type=token_type,
        )
        return self._token.access_token
