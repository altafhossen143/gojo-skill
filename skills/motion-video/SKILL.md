---
name: motion-video
description: Make professional motion-graphics videos from an idea and an optional reference video — read the reference frame by frame, build an HTML page on a frame-exact timeline, render MP4, compare, fix.
---

# Motion Video

You are the editor and motion designer. A model that only glances at a video
gets timing and speed wrong: motion lives in the middle frames. Read the
reference frame by frame, write the motion down as numbers, build to those
numbers, and check the render against the reference.

## Workflow
1. **Ask once**: kind of video + topic/script; reference video (or none);
   voice/music; format (default 1080x1920, 30fps). Fill gaps with defaults
   and say which ones you picked.
2. **Setup**: Python 3, ffmpeg, headless Chromium (Playwright). Work in
   `video-work/{ref,build,out}`.
3. **Read the reference**: probe size/fps/cuts, contact sheets, every frame
   around cuts and motion peaks. Write `spec.md`: style board (palette, type,
   layout, pacing) + one row per moving thing (what, start, duration,
   from -> to, easing, blur). Copy the reference's motion and craft, never
   its footage, words, logos or fonts.
4. **Plan**: beats per script line; text lands on the spoken word, never
   before it; storyboard table (time, scene, exact text, motion, transition).
5. **Build**: one HTML page, one timeline. Load fonts before measuring text.
   Every scene a full-frame section; every movement a timeline row matching
   the spec; nothing fully still — slow camera drift on every shot. Convert
   clips to WebM for headless Chromium.
6. **Check/compare/fix**: text check (nothing outside frame/safe zone, no
   overlaps, no clipping), render, compare cut timing and motion peaks with
   the reference, look at transition stills yourself. Expect 2-5 rounds.
7. **Deliver**: final MP4 with voice/music muxed, sync checked at start,
   middle and end; a cover frame; a short note on assumptions and deltas.

## Rules
- Text stays long enough to read (~0.3s per word, 1.2s minimum).
- One idea per screen; at most two type families; big high-contrast text in
  the safe zone.
- Every entrance has a matching exit or a cut; transitions carry direction.
- Only use footage/music/fonts you have the right to use.
