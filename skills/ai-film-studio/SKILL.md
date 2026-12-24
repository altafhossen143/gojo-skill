---
name: ai-film-studio
description: Tool map for a local AI film pipeline — editing, 3D, speech, music and GPU video models — with licence cautions and a better-option-first rule.
---

# AI Film Studio (tool map)

Rule: if a better option already exists in your stack, do not set up a new
tool — note the better option instead.

## Core, runs anywhere
- **ffmpeg** — edit/trim/convert/concat, burn subtitles, 9:16 crop, mux
  audio. Lossless trim = stream copy.
- **three.js** — directed code video, motion graphics, product spins.
- **HTML timeline + headless Chromium** — frame-exact motion graphics
  (see the motion-video skill).
- **Pillow + ffmpeg** — stylised 2D cartoon story rendering with per-character
  voices; honest limit: cartoon, not photoreal.

## Speech
- STT: faster-whisper (word timestamps + VAD) covers most needs; add a
  diarization tool only when speaker separation is required.
- TTS: pick per language; check Bangla/other-language support before
  committing. Voice cloning: fictional or your own voice only, never a real
  person's voice without permission.

## 3D / GPU (needs hardware or a GPU notebook)
- Blender headless (bpy scripting) for 3D scenes; low samples + denoiser on
  CPU, Eevee for drafts.
- Open video models (e.g. Wan) and ComfyUI need a gaming GPU or a cloud GPU
  notebook; mind weekly GPU quotas — one job at a time, tiny smoke test
  first, disconnect runtimes after jobs (idle burns quota).
- Music models: check weight licences before monetised use (some are
  non-commercial).

## Limits to state up front
- Coding routes = stylised cartoon/motion graphics, not photoreal AI video.
- AI clip generation has per-message and weekly limits; long videos are many
  short clips stitched, with continuity from the previous clip's last frame.
- Never buy credits or enter payment details without the owner's explicit
  approval.
