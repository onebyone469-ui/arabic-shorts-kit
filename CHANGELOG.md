# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-27

### Added

- Script structure checker (frame-0 hook, ~8-10s curiosity reloops,
  closing CTA) for English and Arabic scripts, with a 0-100 score.
- Karaoke caption timing generator: plain lines to SRT and ASS
  (per-word `\k` tags), proportional to word count.
- Per-platform publish checklists (YouTube, TikTok, Instagram,
  Facebook, Snapchat, Pinterest) as Markdown.
- CLI with `check`, `captions`, and `checklist` subcommands.
- English and Arabic example scripts; unittest suite.
