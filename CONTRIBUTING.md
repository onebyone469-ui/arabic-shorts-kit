# Contributing

Thanks for helping Arabic/English short-form creators.

## Ground rules

- Standard library only — no third-party dependencies.
- Python 3.9+ compatible, type hints on public functions.
- Every behavior change needs a test in `tests/` (unittest).
- Arabic and English are both first-class: if you add a marker phrase,
  limit, or message for one language, add the equivalent for the other
  where it makes sense.
- Platform limits/toggles must come from the platform's public upload
  flow; note where you verified them in your pull request.

## Workflow

1. Fork, branch, make your change.
2. Run the tests: `PYTHONPATH=src python3 -m unittest discover -s tests -v`
3. Update `CHANGELOG.md` under "Unreleased".
4. Open a pull request describing what changed and why.

Good first issues: new reloop/CTA marker phrases (especially Arabic
dialects), additional platforms, caption formats (WebVTT), and
word-timing from a real voiceover transcript.
