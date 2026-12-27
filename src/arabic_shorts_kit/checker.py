"""Script structure checker for short-form videos (Arabic + English).

The rules encoded here come from practical retention guidance for
30-45 second vertical videos:

* Frame 0 opens on the problem/hook -- no calm setup. The first line
  should address the viewer ("You ..." / "أنت ...") or pose a sharp
  question/exclamation, and stay short enough to land in ~3 seconds.
* Curiosity "reloops" every ~8-10 seconds: a missing piece, an
  escalation, or a method reveal that re-opens the loop before the
  viewer can swipe away.
* A compressed call to action at the end: suggest the next idea in the
  comments, like, share, subscribe/follow.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# Average narration pace for energetic short-form voiceover.
WORDS_PER_SECOND = 2.6

RELOOP_MARKERS = (
    # English
    "but nobody tells you",
    "but that's not even",
    "but that is not even",
    "here's exactly how",
    "here is exactly how",
    "but wait",
    "the crazy part",
    "the craziest part",
    # Arabic
    "بس ما حدا بيقلك",
    "بس الأغرب",
    "بس الاغرب",
    "وهيك بالضبط",
    "وهذا كيف",
    "استنى",
    "الجزء المجنون",
)

CTA_MARKERS = (
    "comment",
    "subscribe",
    "follow",
    "share",
    "like",
    "suggest",
    "what should",
    "اكتب بالتعليقات",
    "التعليقات",
    "اشترك",
    "تابع",
    "شارك",
    "اقترح",
)

HOOK_STARTERS = ("you ", "you'", "what if", "imagine", "أنت", "انت", "تخيل", "شو لو", "ماذا لو")


def _words(text: str) -> list[str]:
    return re.findall(r"[^\s]+", text)


def estimate_duration(text: str, words_per_second: float = WORDS_PER_SECOND) -> float:
    """Estimate spoken duration in seconds for a block of text."""
    if words_per_second <= 0:
        raise ValueError("words_per_second must be positive")
    return len(_words(text)) / words_per_second


@dataclass
class ScriptReport:
    lines: int
    words: int
    estimated_seconds: float
    hook_ok: bool
    reloop_seconds: list[float] = field(default_factory=list)
    cta_ok: bool = False
    issues: list[str] = field(default_factory=list)
    score: int = 0

    def summary(self) -> str:
        reloops = ", ".join(f"{s:.0f}s" for s in self.reloop_seconds) or "none"
        out = [
            f"Lines: {self.lines}  Words: {self.words}  "
            f"Estimated duration: {self.estimated_seconds:.1f}s",
            f"Frame-0 hook: {'OK' if self.hook_ok else 'WEAK'}",
            f"Reloops at: {reloops}",
            f"Closing CTA: {'OK' if self.cta_ok else 'MISSING'}",
            f"Score: {self.score}/100",
        ]
        if self.issues:
            out.append("Issues:")
            out.extend(f"  - {issue}" for issue in self.issues)
        return "\n".join(out)


def _is_hook(line: str) -> bool:
    low = line.strip().lower()
    if not low:
        return False
    if low.startswith(HOOK_STARTERS):
        return True
    if ("?" in line or "؟" in line or "!" in line) and len(_words(line)) <= 12:
        return True
    return False


def check_script(text: str, target_seconds: float = 40.0) -> ScriptReport:
    """Check a script (one spoken line per text line) and score it."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return ScriptReport(0, 0, 0.0, False, [], False, ["Script is empty."], 0)

    issues: list[str] = []
    total_words = sum(len(_words(ln)) for ln in lines)
    total_seconds = total_words / WORDS_PER_SECOND

    hook_ok = _is_hook(lines[0])
    if not hook_ok:
        issues.append(
            "Frame-0 hook is weak: open on the problem, address the viewer "
            "('You ...' / 'أنت ...') or ask a sharp question in line 1."
        )
    if len(_words(lines[0])) > 14:
        issues.append("First line is long; the hook should land within ~3 seconds.")

    # Walk the timeline, recording where reloop markers land.
    reloop_seconds: list[float] = []
    elapsed = 0.0
    for ln in lines:
        low = ln.lower()
        if any(marker in low for marker in RELOOP_MARKERS):
            reloop_seconds.append(elapsed)
        elapsed += len(_words(ln)) / WORDS_PER_SECOND

    expected_reloops = max(0, int(total_seconds // 10) - 1) if total_seconds > 15 else 0
    if total_seconds > 15 and len(reloop_seconds) < expected_reloops:
        issues.append(
            f"Only {len(reloop_seconds)} reloop(s) in {total_seconds:.0f}s; "
            "aim for one curiosity reloop every ~8-10 seconds "
            "(missing piece -> escalation -> method)."
        )
    # Gaps between hook, reloops, and the end should not exceed ~12s.
    anchors = [0.0, *reloop_seconds, total_seconds]
    for start, end in zip(anchors, anchors[1:]):
        if end - start > 13:
            issues.append(
                f"Retention gap {start:.0f}s-{end:.0f}s with no reloop; "
                "viewers are likely to swipe away here."
            )

    tail = " ".join(lines[-2:]).lower()
    cta_ok = any(marker in tail for marker in CTA_MARKERS)
    if not cta_ok:
        issues.append(
            "No closing CTA in the last two lines: ask viewers to suggest "
            "the next idea in the comments and to like/share/subscribe."
        )

    if total_seconds > target_seconds + 10:
        issues.append(
            f"Estimated {total_seconds:.0f}s is well over the {target_seconds:.0f}s target; tighten lines."
        )
    elif total_seconds < 15:
        issues.append(f"Estimated {total_seconds:.0f}s is very short; the idea may feel thin.")

    score = 100
    if not hook_ok:
        score -= 30
    if not cta_ok:
        score -= 20
    score -= min(30, 10 * max(0, expected_reloops - len(reloop_seconds)))
    score -= 5 * sum(1 for i in issues if i.startswith("Retention gap"))
    if total_seconds > target_seconds + 10 or total_seconds < 15:
        score -= 10
    score = max(0, min(100, score))

    return ScriptReport(
        lines=len(lines),
        words=total_words,
        estimated_seconds=total_seconds,
        hook_ok=hook_ok,
        reloop_seconds=reloop_seconds,
        cta_ok=cta_ok,
        issues=issues,
        score=score,
    )
