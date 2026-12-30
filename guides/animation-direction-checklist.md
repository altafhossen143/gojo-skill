# Animation direction checklist

Why AI animations look cheap: nobody directed them, so the model picks the
safe option every time. Decide four things BEFORE the first frame:

1. **Movement** — ease in, ease out; pull back (anticipation) before a jump;
   loose parts keep settling after the body stops (follow-through).
2. **Light** — one bright spot per shot; everything else darker.
3. **Camera** — where it starts, where it ends, and WHY it moves.
4. **Sound** — every big move gets a sound; one moment gets silence.

Review loop: the first version will not be perfect. Watch once with sound
OFF, once with eyes CLOSED, then tell the agent what felt wrong.

Put the four decisions in every animation brief. Works with HyperFrames,
Remotion, Three.js, Skia, or any code-rendered stack. Pair with
`styles/animation-style-gallery.md` to pick a look per niche.

*Direction formula credited to @varunmahaan_ (shared 2026-12-16); style lists
credited in the gallery file.*
