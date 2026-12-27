"""Karaoke caption timing generator: plain lines -> SRT / ASS.

Timing is distributed across lines in proportion to word count, which
is a good first pass before fine-tuning against the actual voiceover.
ASS output uses ``{\\kNN}`` karaoke tags per word so players/editors
that support ASS karaoke highlight each word as it is spoken.
"""

from __future__ import annotations

from .checker import estimate_duration


def caption_timings(lines: list[str], total_seconds: float | None = None):
    """Return [(start, end, line), ...] covering ``total_seconds``.

    If ``total_seconds`` is omitted it is estimated from word count.
    Blank lines are ignored.
    """
    clean = [ln.strip() for ln in lines if ln and ln.strip()]
    if not clean:
        return []
    weights = [max(1, len(ln.split())) for ln in clean]
    total = total_seconds if total_seconds is not None else estimate_duration(" ".join(clean))
    if total <= 0:
        raise ValueError("total_seconds must be positive")
    weight_sum = sum(weights)
    timings = []
    cursor = 0.0
    for line, weight in zip(clean, weights):
        span = total * weight / weight_sum
        timings.append((cursor, cursor + span, line))
        cursor += span
    # Pin the final end exactly to the requested total (float drift).
    start, _, line = timings[-1]
    timings[-1] = (start, total, line)
    return timings


def _srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _ass_time(seconds: float) -> str:
    cs = int(round(seconds * 100))
    h, cs = divmod(cs, 360_000)
    m, cs = divmod(cs, 6_000)
    s, cs = divmod(cs, 100)
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


def to_srt(lines: list[str], total_seconds: float | None = None) -> str:
    blocks = []
    for i, (start, end, line) in enumerate(caption_timings(lines, total_seconds), 1):
        blocks.append(f"{i}\n{_srt_time(start)} --> {_srt_time(end)}\n{line}")
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def to_ass(lines: list[str], total_seconds: float | None = None) -> str:
    header = (
        "[Script Info]\n"
        "Title: Arabic Shorts Kit karaoke captions\n"
        "ScriptType: v4.00+\n"
        "PlayResX: 720\n"
        "PlayResY: 1280\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
        "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
        "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: Default,Arial,54,&H0000FFFF,&H00FFFFFF,&H00000000,&H64000000,"
        "-1,0,0,0,100,100,0,0,1,4,0,2,40,40,120,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    events = []
    for start, end, line in caption_timings(lines, total_seconds):
        words = line.split()
        span_cs = max(1, int(round((end - start) * 100)))
        per_word = max(1, span_cs // max(1, len(words)))
        karaoke = "".join(f"{{\\k{per_word}}}{word} " for word in words).strip()
        events.append(
            f"Dialogue: 0,{_ass_time(start)},{_ass_time(end)},Default,,0,0,0,,{karaoke}"
        )
    return header + "\n".join(events) + ("\n" if events else "")
