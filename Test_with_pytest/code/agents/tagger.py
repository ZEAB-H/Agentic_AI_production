from __future__ import annotations


def tag_text(text: str) -> list[str]:
    """Split *text* on whitespace into tokens."""
    return text.split()
