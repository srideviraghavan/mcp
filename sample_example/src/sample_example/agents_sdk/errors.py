"""Custom exceptions used by the Agents SDK."""

from __future__ import annotations


class AgentsSDKError(Exception):
    """Base class for all SDK errors."""


class OAuthError(AgentsSDKError):
    """Raised when OAuth token acquisition fails."""


class APIError(AgentsSDKError):
    """Raised when the API returns an error response."""

    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(f"API request failed with status {status_code}: {message}")
        self.status_code = status_code
        self.message = message
