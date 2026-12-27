# Arabic Shorts Kit

A small, dependency-free Python toolkit for Arabic/English short-form
video creators (YouTube Shorts, TikTok, Instagram Reels, Facebook,
Snapchat Spotlight, Pinterest).

> **بالعربي:** أداة صغيرة بدون أي مكتبات خارجية لصنّاع الفيديوهات
> القصيرة بالعربي والإنجليزي: فحص بنية السكربت (هوك من أول فريم،
> نقاط تشويق كل ٨–١٠ ثواني، ودعوة أخيرة)، توليد توقيت ترجمة
> كاريوكي بصيغتي SRT وASS، وقوائم نشر جاهزة لكل منصة.

## What it does

1. **Script structure checker** — scores a script on the frame-0 hook
   (open on the problem, address the viewer), curiosity "reloops"
   every ~8–10 seconds (missing piece → escalation → method), and a
   compressed closing CTA. Works for English and Arabic scripts.
2. **Karaoke caption timing** — turns plain lines into timed `.srt`
   or `.ass` captions; ASS output carries per-word `\k` karaoke tags
   so each word highlights as it is spoken.
3. **Publish checklists** — per-platform Markdown checklists with the
   limits and toggles that bite in practice (Snapchat's 40/160
   character limits, TikTok's caption-edit window, Facebook profile
   privacy defaulting to Friends, AI-content disclosure, one copy per
   platform, and more).

## Install

Requires Python 3.9+. No third-party dependencies.

```bash
git clone https://github.com/onebyone469-ui/arabic-shorts-kit.git
cd arabic-shorts-kit
pip install .
```

Or run it straight from a checkout without installing:

```bash
PYTHONPATH=src python3 -m arabic_shorts_kit.cli --help
```

## Usage

Check a script (one spoken line per text line):

```bash
arabic-shorts-kit check examples/script-en.txt
arabic-shorts-kit check examples/script-ar.txt --target 35
```

Generate captions (duration = your voiceover length in seconds;
omit it to estimate from word count):

```bash
arabic-shorts-kit captions examples/script-en.txt --duration 36 --out captions.srt
arabic-shorts-kit captions examples/script-ar.txt --duration 36 --format ass --out captions.ass
```

Print a publish checklist:

```bash
arabic-shorts-kit checklist youtube --title "What If Your House Had No Doors?!"
arabic-shorts-kit checklist all
```

Use it as a library:

```python
from arabic_shorts_kit import check_script, to_srt, publish_checklist

report = check_script(open("script.txt", encoding="utf-8").read())
print(report.score, report.issues)
print(to_srt(["You wake up!", "Your house has no doors."], total_seconds=6))
print(publish_checklist("snapchat"))
```

## How the checker scores

- **Hook (30 pts):** first line addresses the viewer ("You…" / "أنت…",
  "تخيل…"), asks a sharp question, or exclaims — and lands fast.
- **Reloops (up to 30 pts):** marker phrases such as "But nobody tells
  you…", "But that's not even the craziest part", "Here's exactly how
  it works" (and Arabic equivalents) should appear every ~8–10s with
  no retention gap over ~13s.
- **CTA (20 pts):** last two lines ask for comments/suggestions and
  like/share/subscribe (or Arabic equivalents).
- **Length:** estimated narration time vs. your target (default 40s).

It is a lint, not a judge: a high score means the structure is sound,
not that the idea is good.

## Development

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are tracked in
[CHANGELOG.md](CHANGELOG.md).

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Wesam Shammaa.
