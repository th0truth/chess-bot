from typing import Optional
import asyncio

from patchright.async_api import (
    Error as PlaywrightError,
    TimeoutError as PlaywrightTimeoutError
)


class ChessDriverConnectionError(Exception):
    @classmethod
    def from_exception(
        cls, exc: Exception, profile_dir: Optional[str] = None
    ):
        if isinstance(exc, asyncio.CancelledError):
            return cls(f"Connection cancelled: {exc}")

        if isinstance(exc, PlaywrightTimeoutError):
            return cls(f"Timed out launching browser: {exc}")
        
        if isinstance(exc, PlaywrightError):
            return cls(f"Browser/Playwright error during connect: {exc}")
        
        if isinstance(exc, (OSError, TypeError, ValueError)):
            return cls(f"Invalid configuration or profile path ({profile_dir}): {exc}")
        
        return cls(f"Failed to initialize ChessDriver connection: {exc}")
