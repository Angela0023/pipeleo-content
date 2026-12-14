# Pipeleo Content

The Pipeleo content hub (https://pipeleo-content.pages.dev) plus everything needed to make Pipeleo videos.

- `docs/PIPELEO.md`: brand and company facts, allowed claims, tone, colours.
- `docs/CONTENT_PLAYBOOK.md`: all rules for scripts, titles, tags, descriptions, video style, production steps and publishing.
- `production/`: the video engine (Python + cairo + Kokoro TTS + ffmpeg), scripts, compositions and the logo.
- `index.html`, `library.json`, `media/`, `functions/`: the hub site (Cloudflare Pages).

To make new content, start with the playbook. `/docs`, `/production` and this README are blocked on the public site by `functions/_middleware.js`.
