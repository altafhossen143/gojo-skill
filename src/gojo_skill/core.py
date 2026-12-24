"""Core helpers: script beats, timing, captions, thumbnail colours, checks."""
from __future__ import annotations

import re

WORDS_PER_SECOND = 2.6  # normal narration pace; cut words, never speed the voice
MIN_BEAT_SECONDS = 1.6
MAX_BEAT_SECONDS = 3.5

THUMBNAIL_COLOURS = {
    "energy": ("#FF7A00", "Orange", "tutorial, fun, energy"),
    "tutorial": ("#FF7A00", "Orange", "tutorial, fun, energy"),
    "beauty": ("#FF4CBB", "Pink", "beauty, entertainment"),
    "entertainment": ("#FF4CBB", "Pink", "beauty, entertainment"),
    "money": ("#00B140", "Green", "money, finance, success"),
    "finance": ("#00B140", "Green", "money, finance, success"),
    "danger": ("#E1251B", "Red", "danger, warning, shock, urgency"),
    "warning": ("#E1251B", "Red", "danger, warning, shock, urgency"),
    "tech": ("#E2E2E2", "White", "clean, tech review, minimal"),
    "luxury": ("#0D0D0D", "Black", "luxury, mystery, horror, premium"),
    "horror": ("#0D0D0D", "Black", "luxury, mystery, horror, premium"),
    "challenge": ("#FFD400", "Yellow", "challenge, attention, comedy"),
    "comedy": ("#FFD400", "Yellow", "challenge, attention, comedy"),
    "trust": ("#1E6FFF", "Blue", "trust, education, business, calm"),
    "education": ("#1E6FFF", "Blue", "trust, education, business, calm"),
    "news": ("#8A8F98", "Grey", "serious, interview, neutral"),
    "gaming": ("#7B2FF7", "Purple", "gaming, magic, creative"),
    "magic": ("#7B2FF7", "Purple", "gaming, magic, creative"),
}

CAMERA_MOVES = ["slow dolly-in", "orbit left", "tracking pan", "low-angle push",
                "crane up", "side move following action", "slow zoom with drift"]


def split_beats(script: str) -> list[str]:
    """One beat per non-empty line; long lines split on sentence ends."""
    beats: list[str] = []
    for line in script.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = re.split(r"(?<=[.!?।])\s+", line)
        beats.extend(p.strip() for p in parts if p.strip())
    return beats


def beat_seconds(text: str) -> float:
    words = max(1, len(text.split()))
    return round(min(MAX_BEAT_SECONDS, max(MIN_BEAT_SECONDS, words / WORDS_PER_SECOND)), 2)


def storyboard(script: str, fmt: str = "9:16") -> list[dict]:
    beats, t = [], 0.0
    for i, text in enumerate(split_beats(script)):
        dur = beat_seconds(text)
        beats.append({
            "index": i + 1, "start": round(t, 2), "end": round(t + dur, 2),
            "duration": dur, "text": text, "format": fmt,
            "camera": CAMERA_MOVES[i % len(CAMERA_MOVES)],
            "caption": "bold pop text in empty frame space, never over subject",
            "continuity": "start from previous scene last frame" if i else "hook frame: subject + question",
        })
        t += dur
    return beats


def _srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def captions_srt(script: str) -> str:
    out = []
    for b in storyboard(script):
        out.append(f"{b['index']}\n{_srt_time(b['start'])} --> {_srt_time(b['end'])}\n{b['text']}\n")
    return "\n".join(out)


def thumbnail(topic: str) -> dict:
    key = topic.strip().lower()
    hex_code, name, use = THUMBNAIL_COLOURS.get(key, ("#FF7A00", "Orange", "energy, tutorial, fun"))
    text_colour = "#0D0D0D" if name in ("Yellow", "White") else "#FFFFFF"
    return {"topic": key, "dominant": hex_code, "colour": name, "use_for": use,
            "text_colour": text_colour,
            "rules": ["one dominant colour", "face big, emotion clear",
                      "3 words max", "test readability at small size"]}


def check_script(script: str) -> list[str]:
    problems, beats = [], split_beats(script)
    if not beats:
        return ["script is empty"]
    if len(beats[0].split()) > 12:
        problems.append("first line is long: hook must land in the first 2 seconds")
    for i, b in enumerate(beats, 1):
        if len(b.split()) > 18:
            problems.append(f"beat {i} is long ({len(b.split())} words): split it, scene change every 2-3s")
        if len(b) > 90:
            problems.append(f"beat {i} caption too long to read: shorten")
    if len(beats) < 3:
        problems.append("very few beats: a short video still needs scene changes")
    return problems
