"""Per-platform publish checklists for short-form video.

Limits and toggles below reflect the platforms' public upload flows at
the time of writing; always confirm in the app, since platforms change
these without notice.
"""

from __future__ import annotations

_COMMON = (
    "Preview approved by the channel owner before publishing",
    "One copy only on this platform (check for duplicates first)",
    "Vertical 9:16, hook visible in frame 0, captions readable on mute",
    "AI-generated content disclosure enabled where the platform offers it",
    "Comments enabled; reply to genuine comments, pin the best question",
)

PLATFORMS: dict[str, tuple[str, ...]] = {
    "youtube": (
        "Title under 100 characters with a clear hook and #shorts",
        "Description: one-line hook, playlist link, links page, hashtags",
        "Tags: core topic tags plus 3-5 specific ones",
        "Add to the series playlist",
        "Audience: not made for kids (unless it truly is)",
        "Custom thumbnail/cover frame checked at small size",
    ),
    "tiktok": (
        "Caption under 2200 characters; hashtags at the end",
        "AI-generated content label turned on",
        "Visibility: Everyone; comments allowed",
        "Cover frame chosen (captions/covers editable once a day, first 7 days)",
        "Pin a comment question (app only; not available on web)",
    ),
    "instagram": (
        "Reel cover image uploaded (1080x1350 crop-safe)",
        "Caption: hook first line, then hashtags; links page in bio",
        "AI label disclosed if the platform asks",
        "Share to story after posting",
    ),
    "facebook": (
        "Post on the Page AND check profile privacy is Public, not Friends",
        "Caption with hook + hashtags; playlist/links page reference",
        "Cover frame checked; comments on",
    ),
    "snapchat": (
        "Spotlight headline <= 40 characters",
        "Description <= 160 characters, proofread (cannot edit after posting)",
        "Use a light file if a large MP4 fails to attach in the web uploader",
    ),
    "pinterest": (
        "Pin title with the hook; description with hashtags and video link",
        "Saved to the series board; check the board for duplicate pins",
    ),
}


def publish_checklist(platform: str, title: str | None = None) -> str:
    """Render a Markdown checklist for one platform (or ``all``)."""
    key = platform.strip().lower()
    if key == "all":
        return "\n\n".join(publish_checklist(name, title) for name in PLATFORMS)
    if key not in PLATFORMS:
        known = ", ".join(sorted(PLATFORMS))
        raise ValueError(f"Unknown platform {platform!r}. Known: {known}, all")
    heading = f"## Publish checklist — {key.capitalize()}"
    if title:
        heading += f": {title}"
    items = [*_COMMON, *PLATFORMS[key]]
    return heading + "\n\n" + "\n".join(f"- [ ] {item}" for item in items) + "\n"
