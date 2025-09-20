"""Application-level configuration helpers."""
from __future__ import annotations

from .settings import Settings, get_settings

settings: Settings = get_settings()

__all__ = ("Settings", "settings", "get_settings")
