# cpp-3d-styles — setup notes

Upstream: https://github.com/petergpt/cpp-3d-styles by petergpt, MIT.
630 six-second styles, each = film + recipe + C++ source. This repo does
not vendor it — clone it from upstream and keep its licence.

## What works (verified 2026-12-29)

- No clang++ needed: g++ 13.3 works as a drop-in:
  `mkdir -p /tmp/bin && ln -sf /usr/bin/g++ /tmp/bin/clang++`, then prefix
  `PATH=/tmp/bin:$PATH` for the repo scripts.
- Find/show/extract: `python3 styles.py find "moonlit village night"`,
  `python3 styles.py show 36`, `python3 styles.py extract 36 /tmp/study-36`
- Preview frame: `PATH=/tmp/bin:$PATH bash run.sh --preview 54`
  -> `src/08/scratch/c-054.png` (1024x576), about 23s including compile.
- Full 6s sample: `PATH=/tmp/bin:$PATH bash run.sh` -> `clips/08c.mp4`
  (1024x576, 24fps, h264, 13.7 MB), about 2m37s single-threaded.
- Style #36 "Moonlit mezzotint": eerie silver-blue night, lamp halos, grain.
- Upstream `render.py` is 16:9 landscape only (width divisible by 32,
  height = width*9/16), 24fps, frames 0..143. For vertical or longer shots,
  write a custom C++ file with `main(width,height,first,count)` writing raw
  rgb24 to stdout.

## Vertical story version (technique)

- Own C++ SDF raymarcher in the repo's code-to-video technique, vertical
  scenes per narration line.
- Build: `g++ -O3 -march=native -ffast-math -std=c++20 -pthread scene.cpp -o scene`
- Render raw frames piped to ffmpeg, upscale lanczos to 1080x1920, 24fps,
  captions burned in empty space, narration muxed last.
