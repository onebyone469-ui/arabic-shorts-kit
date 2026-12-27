"""Arabic Shorts Kit: dependency-free tools for short-form creators."""

from .checker import ScriptReport, check_script, estimate_duration
from .captions import caption_timings, to_ass, to_srt
from .checklist import PLATFORMS, publish_checklist

__version__ = "0.1.0"
__all__ = [
    "ScriptReport",
    "check_script",
    "estimate_duration",
    "caption_timings",
    "to_ass",
    "to_srt",
    "PLATFORMS",
    "publish_checklist",
    "__version__",
]
