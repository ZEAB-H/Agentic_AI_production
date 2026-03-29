from __future__ import annotations


def load_data(raw: str) -> list[str]:
    """Return non-empty stripped lines from *raw*."""
    return [line.strip() for line in raw.splitlines() if line.strip()]
