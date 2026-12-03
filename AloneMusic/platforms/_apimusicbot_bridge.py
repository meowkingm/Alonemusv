"""Bridge module integrating the ``apimusicbot`` library into AloneMusic."""

from __future__ import annotations

from typing import Any

from apimusicbot import MusicBot


def get_music_bot() -> MusicBot:
    """Return a configured ``MusicBot`` instance."""
    return MusicBot()


async def resolve_track(query: str) -> dict[str, Any]:
    """Resolve track metadata via ``apimusicbot``."""
    async with get_music_bot() as bot:
        results = await bot.search(query, limit=1)
        if not results:
            raise ValueError(f"No results found for: {query}")
        track = results[0]
        return {
            "title": track.title,
            "artist": getattr(track, "channel", None) or "Unknown",
            "platform": track.platform,
            "duration": track.duration,
            "url": track.url,
            "thumbnail": track.thumbnail,
        }


async def download_track(query: str, video: bool = False) -> str:
    """Download audio or video via ``apimusicbot`` and return the file path."""
    async with get_music_bot() as bot:
        res = await bot.download(query, video=video)
        return str(res.path)
