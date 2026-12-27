"""Command-line interface: check / captions / checklist."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .captions import to_ass, to_srt
from .checker import check_script
from .checklist import PLATFORMS, publish_checklist


def _read_lines(path: str | None) -> list[str]:
    text = Path(path).read_text(encoding="utf-8") if path else sys.stdin.read()
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="arabic-shorts-kit",
        description="Script checks, karaoke captions, and publish checklists "
        "for Arabic/English short-form creators.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Check a script's hook/reloops/CTA structure")
    p_check.add_argument("file", nargs="?", help="Script text file (default: stdin)")
    p_check.add_argument("--target", type=float, default=40.0, help="Target seconds (default 40)")

    p_cap = sub.add_parser("captions", help="Generate SRT/ASS karaoke captions from plain lines")
    p_cap.add_argument("file", nargs="?", help="One caption line per text line (default: stdin)")
    p_cap.add_argument("--format", choices=("srt", "ass"), default="srt")
    p_cap.add_argument("--duration", type=float, default=None,
                       help="Total voiceover seconds (default: estimate from words)")
    p_cap.add_argument("--out", help="Write to this file instead of stdout")

    p_list = sub.add_parser("checklist", help="Print a per-platform publish checklist")
    p_list.add_argument("platform", choices=(*sorted(PLATFORMS), "all"))
    p_list.add_argument("--title", help="Video title to put in the heading")

    args = parser.parse_args(argv)

    if args.command == "check":
        text = "\n".join(_read_lines(args.file))
        report = check_script(text, target_seconds=args.target)
        print(report.summary())
        return 0 if report.score >= 60 else 1

    if args.command == "captions":
        lines = _read_lines(args.file)
        if not lines:
            print("No caption lines given.", file=sys.stderr)
            return 2
        render = to_srt if args.format == "srt" else to_ass
        output = render(lines, total_seconds=args.duration)
        if args.out:
            Path(args.out).write_text(output, encoding="utf-8")
            print(f"Wrote {args.out} ({len(lines)} lines, {args.format.upper()})")
        else:
            sys.stdout.write(output)
        return 0

    if args.command == "checklist":
        sys.stdout.write(publish_checklist(args.platform, title=args.title))
        return 0

    return 2  # pragma: no cover - argparse enforces a subcommand


if __name__ == "__main__":
    raise SystemExit(main())
