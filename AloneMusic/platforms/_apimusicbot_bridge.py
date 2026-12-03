"""Bridge module integrating the ``apimusicbot`` library into AloneMusic."""

from __future__ import annotations

from typing import Any

from apimusicbot import Config, MusicBot


def get_music_bot() -> MusicBot:
    """Return a configured ``MusicBot`` instance with no API key required."""
    cfg = Config(api_key="", allow_local_ytdlp_fallback=False)
    return MusicBot(config=cfg)


async def resolve_track(query: str) -> dict[str, Any]:
    """Resolve track metadata via ``apimusicbot``."""
    async with get_music_bot() as bot:
        track = await bot.get_track(query)
        return {
            "title": track.title,
            "artist": track.artist,
            "platform": track.platform,
            "duration": track.duration,
            "url": track.url,
            "thumbnail": getattr(track, "thumbnail", None),
        }


async def resolve_stream_url(query: str, video: bool = False) -> str | None:
    """Resolve an audio or video stream URL via ``apimusicbot``."""
    async with get_music_bot() as bot:
        return await bot.get_stream_url(query, video=video)
