# Gojo Skill

[![tests](https://github.com/altafhossen143/gojo-skill/actions/workflows/test.yml/badge.svg)](https://github.com/altafhossen143/gojo-skill/actions/workflows/test.yml)


**Gojo Skill** is an open-source pack of video-generation skills for AI coding
agents (Claude Code, Codex, Cursor, Antigravity and similar tools), plus a small
Python CLI that turns a script into a timed storyboard, captions and a
thumbnail plan.

It compiles, in one place, the best of a working short-form video workflow:
director-style code video, frame-exact motion graphics, stage-type kinetic
typography, thumbnail colour theory, an AI film-studio tool map, and content
commands for hooks/captions/reach.

## Why

AI agents can write rendering code, but without direction they produce flat,
boring video: still cameras, text over faces, scenes that never change.
Gojo Skill gives the agent the director's decisions up front — scene,
character, action, camera, light, sound — and hard quality rules that are
checked before a render is called done.

## What's inside

| Skill | What it does |
|---|---|
| `skills/director-style-code-video` | The 6 director decisions for code-made video; camera must move; scene change every 2-3s; continuity from previous frame |
| `skills/motion-video` | Frame-exact motion graphics: read a reference frame by frame, build an HTML timeline, render MP4, compare and fix |
| `skills/stage-type-motion` | Stage-set kinetic typography: one lit world per line, lead-in + big keyword, hero prop, whip/glitch transitions |
| `skills/thumbnail-color-theory` | Pick thumbnail colour by emotion/topic; one dominant colour; 3 words max; small-size readability test |
| `skills/ai-film-studio` | Tool map for a local AI film pipeline (ffmpeg, three.js, Blender, STT/TTS, GPU notebooks) with licence cautions |
| `skills/content-commands` | Hook, caption, reel-script and reach methods for short-form content |
| `skills/orbital` | Remix a Three.js 3D short: five flying CRT TVs, satellite slalom, transforming astronaut; screen text, timing, audio, MP4 export |

## Guides and styles

| File | What it is |
|---|---|
| `guides/animation-direction-checklist.md` | Movement + light + camera + sound decided before the first frame |
| `guides/realism-prompt-cheat-sheet.md` | Layered realism prompts: subject, camera, light, material, atmosphere, particles, grade |
| `guides/cpp-3d-styles-notes.md` | Setup notes for petergpt's cpp-3d-styles (MIT, upstream) |
| `styles/animation-style-gallery.md` | 37 animation looks, one index, same-scene redraw method |
| `styles/ten-animation-styles.md` | 10 style prompt lines for one scene |
| `styles/fifty-four-style-pack.md` | 59-style catalog with recipes and build routes (ideas credited, prompts recreated) |
| `styles/fifty-four-style-list.md` | The 59 styles as a quick list |

## Community skills (credited, not ours)

`community/claude-animation-skills/` vendors 16 animation style skills by
**Artem Novitckii** under his MIT licence, unchanged and credited — see
`CREDITS.md` for every third-party author, licence and upstream link.
Nothing third-party is rebranded as Gojo Skill work.

## CLI

```bash
pip install -e .
gojo-skill storyboard examples/story.txt --format 9:16
gojo-skill captions examples/story.txt -o story.srt
gojo-skill thumbnail --topic money
gojo-skill check examples/story.txt
```

- `storyboard` — split a script into beats with timing, camera and caption
  placement suggestions (JSON or Markdown).
- `captions` — generate an SRT file timed by reading speed (works with
  Bangla and English text).
- `thumbnail` — suggest a dominant colour + contrast text colour by topic.
- `check` — lint a script for video rules: hook in first line, scene length,
  caption length, one idea per beat.

## Use with an AI agent

Copy any `skills/<name>/SKILL.md` into your agent's skills folder, or point
the agent at this repo and ask it to follow the skill for your video.

## Examples

See `examples/story.txt` (a short Bangla story script) and
`examples/README.md`.

## Contributing

Issues and pull requests welcome. Keep skills generic: no personal data, no
secrets, no copyrighted assets. See `CONTRIBUTING.md`.

## Licence

MIT — see `LICENSE`. Third-party material keeps its own licences — see `CREDITS.md`.
