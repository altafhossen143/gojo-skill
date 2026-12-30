# 54-style animation pack — style catalog

59 styles (54 numbered #07-#60 + 5 cover styles), each with what it makes, a
visual recipe and a build route. All recipes assume 9:16, 1080x1920. Every
frame is drawn in code (Skia / Remotion / Three.js) — repeatable, cheap to
change, no GPU needed.

**Credit and honesty note:** the style ideas come from an Instagram carousel
by @mdmukeem__001 ("Claude Skills Pack", 2026-11-14). These prompts are NOT
the original creator's prompts — the original pack was DM-gated with no
public link, so every recipe here was recreated from the style names and
short descriptions visible on the carousel slides. #01-#06 were not visible,
so numbering starts at #07. Verify every name, date and number in a script
before rendering; never present AI imagery as proof of a real event.

## Style catalog — 54 numbered + 5 cover (59 মোট)

প্রতিটা style-এ: কী বানায়, visual recipe, build route। সব recipe 9:16, 1080x1920 ধরে লেখা। Prompt-গুলো Claude-কে দেওয়ার মতো করে লেখা — topic বসিয়ে চালাও।

### COVER — 5 unnumbered styles (slide 1)

**C0. Glitch — cover, "NEW UPDATE"**
Trending glitch-style short। Distorted face / RGB-split title। Recipe: Gemini Flash still → Skia-তে RGB-split (red/cyan channel offset), horizontal slice displacement, block noise, scanlines, "SYSTEM…" boot text। Route: Skia + ffmpeg। Cover-এর Glitch = #55 Glitch Pack-এরই cover version — একই recipe।
**C0. Cinematic — cover**
Lighthouse at sunset-এর মতো moody cinematic frame। Recipe: Gemini Flash still (golden-hour, one hero subject) → slow Ken Burns push-in, letterbox bars, warm-cool grade, heavy film grain, big serif chapter title। Route: Skia/Remotion + ffmpeg। Cover-এর Cinematic = #56 Doc Cinema-র cover version।
**C0. Quiz — cover**
"Which planet has the most moons?" — 4 options, একটা ticked green, "Question 4/10"। Recipe: question card + 4 answer pills, timer bar, correct answer green tick + confetti pop, wrong answers dim। Route: Skia/Remotion। Cover-এর Quiz = #38 Quiz Countdown-এর cover version।
**C0. Chat Story — cover**
Invented messaging app-এ গল্প: "Mika: They loved it! I think I live here now." Recipe: clean chat header (gradient avatar + online dot), teal bubbles "me" আর grey bubbles other, typing dots, message pop-in একটা একটা করে, notification sound। Route: Skia/Remotion। Cover-এর Chat Story = #41 Chat Story-র cover version।
**C0. 3D — cover**
"BAKERY" — 3D building, slow orbit। Recipe: Three.js-এ low-poly building, warm studio light, slow orbiting camera, soft shadows, label tag। Route: Three.js + Remotion। Cover-এর 3D = #16 Iso Cutaway / #08 Clay Diorama family-র cover version।

### ONE — #55–60

**#55. Glitch Pack — "NEW UPDATE"**
A digital-glitch toolkit: RGB-split titles in Anton, horizontal slice displacement, block noise in red and cyan, scanlines, a "SYSTEM…" boot line। ভিডিও: যেকোনো talking-head / b-roll-এর উপর glitch overlay pack — title slam-এ RGB split, transition-এ slice displacement, মাঝে মাঝে scanline flicker। Route: Skia + ffmpeg (overlay)। Voice: a TTS voice। Captions: Anton, white + red/cyan offset।
**#56. Doc Cinema**
Mini-documentary finishing: letterbox bars, heavy film grain, a warm-cool grade, slow Ken Burns push-ins, big serif chapter titles। ভিডিও: ছোট documentary — একটা গল্প, chapter title দিয়ে ভাগ করা (e.g. "CHAPTER ONE — THE FALL")। Route: Skia/Remotion + ffmpeg। Voice: a TTS voice, slow storytelling pace।
**#57. VHS Camcorder**
A home-video camcorder overlay on your footage: a blocky white PLAY or REC readout, a blinking red dot, a battery icon, a date stamp। On-screen: "PLAY", date "JAN 04 1997"। ভিডিও: পুরোনো home-video look — যেকোনো footage-এ VHS overlay, tracking noise, date stamp, REC blink। Route: Skia/ffmpeg overlay (date stamp বদলে topic-এর date বসাও)।
**#58. Shadow Puppets**
A shadow-puppet theatre: jointed black silhouette puppets on visible rods, pressed against a warm backlit paper screen। ভিডিও: গল্প বলা shadow puppet-এ — puppet-গুলো code-এ আঁকা silhouette, rod দেখা যায়, warm paper texture, puppet নড়ে rod ধরে। Route: Skia (silhouette rig) + TTS voice। Best for: moral story / folk tale।
**#59. Visual Novel**
A visual-novel scene: a soft, blurred painted backdrop, a large original anime-style character bust drawn in code with big glossy eyes। ভিডিও: dialogue-driven story — character bust বাম/ডানে, নাম tag, dialogue box নিচে, background blur। Route: Skia (character bust code-drawn, original character only — কারো copy নয়) + TTS voice।
**#60. Rubber Hose Reel**
A 1930s black-and-white cartoon: an original rubber-hose character with noodle limbs, pie-cut eyes and white gloves bouncing on a simple background। ভিডিও: vintage cartoon short — character code-এ আঁকা, squash-and-stretch walk/bounce, piano-style score, film grain + scratches। Route: Skia (character rig) + synthesised score। Original character only।

### TWO — #49–54

**#49. Karaoke Subs**
Readable subtitles for a talking-head video: a rounded black glass box in the lower third holding two lines, where the word being spoken highlights। ভিডিও: talking-head — TTS voice-এর সাথে word-by-word highlight, দুই line একসাথে, glass box। Route: ffmpeg + timing.json (voice timing থেকে word highlight)।
**#50. Callout Kit**
Hand-drawn annotation tools over your footage: red marker circles that draw themselves, arrows with marker labels, a checklist tick। ভিডিও: explainer — footage-র উপর marker circle/arrow নিজে আঁকা হয়, label pop হয়। Route: Skia (marker stroke animation) + ffmpeg।
**#51. Lower Thirds**
A consistent identity kit for interviews and long videos: a name tag with an amber accent bar and dark glass panel, a serif name, a small role line। ভিডিও: interview/long-form — প্রতি speaker-এর lower third একই design, amber bar, নাম + role। Route: Skia/Remotion template (নাম/role বদলালেই নতুন episode)।
**#52. Headline Backdrop**
A documentary layout: you, cut out with a thick white sticker outline and a soft shadow, standing in front of invented headline cards। ভিডিও: news/documentary explainer — presenter cutout সামনে, পেছনে headline cards (invented headline, real facts ভেতরে)। Route: Gemini Flash still (presenter cutout) + Skia cards। Headline card-এ শুধু যাচাই করা fact।
**#53. Stack Split**
The retention split: your clip on the top half, a satisfying loop drawn in code on the bottom half (kinetic sand being sliced into pieces, paint mixing, dominoes)। ভিডিও: top-এ talking-head, bottom-এ satisfying code-drawn loop — viewer ধরে রাখার split format। Route: Skia (bottom loop) + ffmpeg stack।
**#54. Sticker Pop**
A cosy scrapbook layer over your vlog: die-cut stickers with thick white borders (a title pill, stars, hearts, a coffee cup), striped washi tape, torn paper edges। ভিডিও: vlog — sticker-গুলো pop-in হয়, washi tape corner-এ, torn paper transition। Route: Skia (sticker assets code-drawn) + ffmpeg।

### THREE — #43–48

**#43. Myth or Fact**
A debunk Short on a pale background: a white statement card, a big black question mark, a red MYTH or green FACT stamp slams down। On-screen: "MYTH OR FACT"। ভিডিও: একটা claim → 5 সেকেন্ড suspense → stamp: MYTH (red) বা FACT (green), তারপর এক line ব্যাখ্যা। Route: Skia (stamp slam + shake) + TTS voice। Fact-check gate কঠোর — ভুল stamp চলবে না।
**#44. Recipe Steps**
A top-down cooking Short on a warm wooden table: food and tools drawn in code from above (bowl, pan, plate), ingredient amounts appear step by step। On-screen: "3-MINUTE OMELETTE" / "POUR INTO HOT BUTTER"। ভিডিও: রান্নার step — top-down code-drawn table, প্রতি step-এ ingredient + amount, timer। Route: Skia (top-down kitchen rig)। Best for: quick recipe / food fact।
**#45. Quote Cinema**
A quiet cinematic quote card: deep warm black, a slow drifting light leak, heavy film grain and a slow push-in, with a quote that types itself। On-screen: "The best time to plant a tree was 20 years ago." ভিডিও: একটা quote — ধীর push-in, light leak, typewriter text, শেষে author নাম। Route: Skia/Remotion। Quote-এর source যাচাই করে নাও (misattributed quote চলবে না)।
**#46. Breaking Desk**
A breaking-news-desk package over your footage: a LIVE bug, a channel name, a red ticker bar, a white headline bar with the story। On-screen: "BREAKING" / "NEW AI MODEL RELEASED TODAY"। ভিডিও: news-style explainer — LIVE bug, ticker scroll, headline bar। Route: Skia/Remotion। শুধু real, যাচাই করা খবর — fake breaking news নয়।
**#47. Podcast Clip**
A vertical podcast clip: two stacked rounded speaker panels on black (host on top, guest below), a green ring on whoever is talking, captions under each panel। On-screen: "THE AI CREATOR SHOW", "HOST" / "GUEST"। ভিডিও: দুইজনের কথোপকথন clip — কথা বলছে যে, তার panel-এ green ring, নিচে caption। Route: Skia/Remotion + TTS voice (দুই voice চাইলে voice speed/pitch বদলে আলাদা করো — দুই আলাদা voice নেই, তাই pitch shift দিয়ে distinguish করো)। Best for: interview clip / Q&A।
**#48. Punch Captions**
High-retention captions over your talking-head clip: one to three words at a time in huge white Anton with a thick black outline, each word popping on the beat। On-screen: "ONE THING"। ভিডিও: talking-head — 1–3 word punch caption, beat-এ pop, emoji নয়, শুধু type। Route: ffmpeg + timing.json (word timing থেকে pop)।

### FOUR — #37–42

**#37. Market Tape**
A big-screen explainer on a dark backdrop; a scrolling ticker of green and red prices, animated symbols, candlestick charts that print one candle at a time। On-screen: "WHY PRICES CRASH"। ভিডিও: market/economy explainer — ticker scroll, candle chart একটা একটা করে print, key number highlight। Route: Skia (chart rig) + TTS voice। ⚠️ Trading OFF নিয়ম মনে রেখো — এটা education/explainer format, কখনো trading advice / buy-sell call নয়।
**#38. Quiz Countdown**
A loud trivia Short on a bright orange striped background: a white question card, four answer pills with letter badges, a white timer bar counting down, then the answer reveal। On-screen: "Which planet has the most moons?" / Saturn, timer "0"। ভিডিও: quiz — 10 সেকেন্ড timer, তারপর answer reveal + এক line fact। Route: Skia/Remotion। Fact যাচাই করে নাও (Saturn-এর উদাহরণ: সবচেয়ে বেশি moon — 2026-এর count যাচাই করো)।
**#39. Top 5 Countdown**
A countdown Short on deep navy: a huge outlined rank number, a stack of five photos with the number badge, each rank slamming in with a sound। On-screen: "HIGHEST MOUNTAINS ON EARTH #1 EVEREST"। ভিডিও: top-5 list — #5 থেকে #1, প্রতি rank slam + এক line fact। Route: Skia (rank slam) + Gemini Flash stills (প্রতি rank-এর একটা image)। Ranking-এর source যাচাই করো।
**#40. Tier List**
A classic tier-list board on dark charcoal: S to D rows with bright rainbow labels, ranked item tiles with simple icons drawn in code, tiles drag into place। ভিডিও: ranking — item tile-গুলো S/A/B/C/D row-এ বসে, প্রতি placement-এ এক line কারণ। Route: Skia (tier board rig)। Subjective ranking — "আমার মতে" বলে নাও, fact হিসেবে চালিও না।
**#41. Chat Story**
A story told through an invented messaging app: a clean header with a gradient avatar and an online dot, teal bubbles for "me" and grey for the other person, messages appearing one by one with typing dots। On-screen: "Mika" / "They loved it! I think I live here now." ভিডিও: chat-এ গল্প — message একটা একটা করে আসে, typing indicator, শেষে twist। Route: Skia/Remotion। গল্প fictional হলে সেটা বোঝা যাবে — real chat বলে চালিও না। (= cover Chat Story-র numbered version)
**#42. Versus Split**
A head-to-head Short: the screen splits diagonally into coral and blue halves that slam in from the sides, a black VS badge in the middle, each side making its case। On-screen: "CAT vs DOG"। ভিডিও: versus — দুই পক্ষ, প্রতি পক্ষের 2–3 point, শেষে verdict (বা viewer-কে জিজ্ঞেস)। Route: Skia (diagonal split slam)।

### FIVE — #31–36

**#31. Illustrated Storybook**
A picture-book scene in soft watercolour on cream: soft washes bloom layer by layer, thin brown ink lines draw characters, a page-turn feel। ভিডিও: গল্প — watercolour scene এক layer এক layer bloom হয়, ink line character আঁকে। Route: Gemini Flash stills (watercolour style, consistent) + Skia bloom animation। Best for: Bangla moral story (গল্পের বাগান lane)।
**#32. Retro Pixel Quest**
Chunky pixel art on a 180x320 grid scaled up 4x, a side-scrolling level with a hero, sky bands, pixel clouds, brick platforms, a coin counter। On-screen: "LEVEL 1-1"। ভিডিও: pixel game-style explainer — hero level পার হয়, প্রতি platform-এ একটা fact/point। Route: Skia (pixel grid rig, 4x scale)। Music: chiptune-style synthesised।
**#33. Retro Terminal**
A glowing green-on-black terminal that types commands with a block cursor, dim grey output, red and amber warnings, ASCII art dividers। On-screen: "user password123" / "FAILS ON 0.42 s"। ভিডিও: terminal-style explainer — command type হয়, output আসে, warning flash। Route: Skia (terminal rig, monospace)। ⚠️ আসল password/credential কখনো screen-এ দেখিও না — উদাহরণে fake placeholder ব্যবহার করো ("password123" reel-এর উদাহরণ, real password নয়)।
**#34. Kinetic Type Swiss Grid**
International Typographic Style: a strict six-column grid, one huge number, solid red, black and blue geometric blocks, a single bold statement। On-screen: "73% OF YOUR BRAIN IS WATER." ভিডিও: একটা stat — huge number, grid blocks slide in, এক line statement। Route: Skia (Swiss grid rig)। Stat-এর source যাচাই করো (73% দাবিটা reel-এর, নিজে যাচাই না করে ব্যবহার কোরো না)।
**#35. Data Math Canvas**
A dark slate for maths, an equation in elegant italic serif, a yellow box and handwritten note on a key term, a slow underline drawing itself। ভিডিও: maths/science explainer — equation লেখা হয়, key term-এ yellow box + handwritten note। Route: Skia (slate rig, serif math type)।
**#36. Data Tactics Board**
A top-down pitch with mown stripes, crisp white lines, red and blue numbered player tokens with soft shadows, dashed run lines and arrows। On-screen: "GOAL"। ভিডিও: tactics breakdown — token-গুলো move হয়, dashed run line আঁকা হয়, GOAL moment। Route: Skia (top-down pitch rig)। Best for: football/cricket tactics, strategy explainer।

### SIX — #25–30

**#25. Zine Collage**
A photocopied zine: black-and-white halftone photos, cut-out letters, tape strips, torn edges and scrawled marker headlines। On-screen: "THE BEST OF VINYL"। ভিডিও: zine-style list/essay — halftone photo, cut-out letter headline, tape strip, torn edge transition। Route: Gemini Flash stills (halftone grade) + Skia (tape/torn edge)।
**#26. Comic Panels**
A comic-book page drawn in code: thick black panel borders, halftone dot fills in bright flat colours, round speech balloons, action words ("POW", "ZOOM")। ভিডিও: গল্প comic panel-এ — panel একটা একটা করে আসে, speech balloon pop, action word slam। Route: Skia (comic rig)। Original story/character only।
**#27. Parchment Map**
An aged ink map on stained parchment: hand-inked coastlines with a second faint outline, a graticule, burnt edges, a compass rose, a route drawing itself in red ink। ভিডিও: যাত্রা/ইতিহাস — map-এ route আঁকা হয়, জায়গার নাম আসে। Route: Skia + `make_map.py` (public-domain boundaries)। Map-এর তথ্য যাচাই করো।
**#28. Timeline Rail**
A dark green page with a glowing vertical rail: glowing nodes, cream event cards with a big gold year and a short line, the rail filling up as time passes। On-screen: "2007"। ভিডিও: timeline — year card একটা একটা করে আসে, rail ভরে। Route: Skia (timeline rig)। প্রতিটা year/event fact-check।
**#29. Isotype**
Pictogram statistics in the Isotype tradition: a grid of small grey people icons that pop in row by row, then the share that matters turns colour। ভিডিও: stat explainer — icon grid pop হয়, relevant share colour হয়, এক line takeaway। Route: Skia (isotype grid rig)। Stat-এর source যাচাই করো।
**#30. Evidence Board**
A detective corkboard: speckled cork, polaroids with sketched texture, typed index cards, yellow sticky notes, red push pins and red string connecting clues। ভিডিও: mystery/investigation — clue একটা একটা করে pin হয়, red string connect করে, শেষে reveal। Route: Gemini Flash stills (polaroid grade) + Skia (cork/string rig)। Real case হলে facts যাচাই; fictional হলে সেটা বোঝা যাবে।

### SEVEN — #19–24

**#19. Deep Layers**
A cross-section block of the Earth in Three.js, with a tiny house and trees on top and labelled layers of soil, clay, rock and magma, a drill line going down। On-screen: "HOW DEEP HAVE WE DUG?" / "-12,282 m"। ভিডিও: science explainer — cross-section, drill line নামে, layer label আসে। Route: Three.js (cross-section block)। Depth/number fact-check (12,282 m দাবিটা reel-এর — Kola borehole 12,262 m, যাচাই করে নাও)।
**#20. Synth Grid**
A retro neon world: a magenta wireframe landscape scrolling toward you in Three.js under a striped sunset sun, purple sky, chrome text। On-screen: "THE FUTURE OF GAMING"। ভিডিও: retro-future / tech topic — synthwave grid scroll, chrome title। Route: Three.js (wireframe landscape) + Remotion।
**#21. Product Turntable**
A premium product shot in Three.js: an inverted product turning on a glossy dark pedestal with a glowing amber rim, a warm spotlight, spec callouts appearing। ভিডিও: product showcase — product ঘোরে, spec callout আসে। Route: Three.js (turntable rig) + Gemini Flash still (product shot, your own product)। শুধু নিজের/permission-পাওয়া product।
**#22. Paper Craft**
A world in cut paper with real drop shadows and a fibre texture, rolling paper hills, a paper sun, flowers and a paper bee, all slightly wobbling as if handmade। ভিডিও: soft story/explainer — paper world, gentle wobble, warm light। Route: Skia (paper texture + drop shadow) + Gemini Flash stills (paper style)।
**#23. Marker Board**
A clean whiteboard in a grey frame: black, blue, red and green marker doodles that draw themselves stroke by stroke, a visible hand cursor, key words circled। On-screen: "THE 3-STEP FUNNEL" / "ATTENTION / TRUST / SALE"। ভিডিও: business/strategy explainer — marker doodle নিজে আঁকা হয়, key word circle হয়। Route: Skia (stroke-draw animation)।
**#24. Blueprint**
A technical drawing on blueprint blue: pale line work on a fine grid, dimension lines with arrowheads, a dashed yellow reference line, a part label appearing। On-screen: "HOW A PIN LOCK WORKS"। ভিডিও: how-it-works — blueprint line আঁকা হয়, dimension আসে, part label। Route: Skia (blueprint rig)। Mechanism-এর তথ্য যাচাই করো।

### EIGHT — #13–18

**#13. Size Lineup**
Objects lined up smallest to largest on an endless pale plain, built in Three.js; a scale bar and a human silhouette for reference, each object sliding in। On-screen: "HOW BIG IS A BLUE WHALE?" ভিডিও: size comparison — object একটা একটা করে আসে, scale bar, human reference। Route: Three.js (lineup rig)। Size/number fact-check।
**#14. Data City**
A 3D bar chart that grows like a city skyline at night, built in Three.js: navy towers with lit windows, glowing cyan-to-magenta roofs, a value label on each tower। On-screen: "HOURS ONLINE PER DAY"। ভিডিও: data story — tower একটা একটা করে গজায়, value label আসে। Route: Three.js (bar-city rig)। Data-র source যাচাই করো।
**#15. Glass Icons**
Glossy translucent 3D app icons in Three.js: floating on a soft mint, sky and peach gradient, each with a white symbol on its face, gently bobbing। On-screen: "5 AI TOOLS THAT SAVE HOURS"। ভিডিও: tool list — icon float করে, প্রতি tool-এর এক line। Route: Three.js (glass icon rig)। Tool-এর দাবি যাচাই করো (free/paid, আসল feature)।
**#16. Iso Cutaway**
An isometric cutaway building in Three.js with an orthographic camera: floors like a doll house, warm colours, tiny people, a room lighting up as the narration reaches it। On-screen: "A DAY INSIDE A BAKERY"। ভিডিও: ভেতরের গল্প — floor একটা একটা করে light হয়, tiny people move করে। Route: Three.js (iso cutaway rig)।
**#17. Globe Arcs**
A dark navy globe made of glowing cyan dots in Three.js, turning slowly in a starfield, with warm amber route arcs that draw themselves between glowing cities। On-screen: "WHERE YOUR COFFEE TRAVELS • 9,000 km"। ভিডিও: journey/travel — globe ঘোরে, arc আঁকা হয়, city label আসে। Route: Three.js (dot globe) + `make_map.py` data। Distance/route fact-check।
**#18. Physics Toybox**
Bright plastic toys in Three.js on a sunny yellow floor: glossy balls, a white ramp and a curving chain of coloured dominoes that topple one by one। On-screen: "WHAT IF YOU TIP THE CHAIR?" ভিডিও: physics demo — domino chain পড়ে, ball ramp নামে, cause-effect দেখানো হয়। Route: Three.js (toybox rig)। Physics claim যাচাই করো (ভুল physics দেখিও না)।

### NINE — #07–12

**#07. Pop Info**
A vector-animated infographic drawn entirely in code: a grocery aisle in soft colours, a product with a big price tag, an interactive-looking slider that moves as the narration explains। On-screen: "500…" (edge card cut off in carousel — full text not visible)। ভিডিও: infographic explainer — vector aisle, price tag, slider move। Route: Skia (vector infographic rig)। ⚠️ এই style-এর পুরো description carousel-এ cut off ছিল — recipe নাম + visible fragment থেকে লেখা; you can প্রথম video-তে adjust করা যাবে।
**#08. Clay Diorama**
A soft clay miniature world on a round base, built in Three.js: chunky rounded shapes, warm studio light, a slow orbiting camera, a tiny event happening in the middle। On-screen: "ERUPTION!" ভিডিও: miniature scene — clay world orbit করে, মাঝখানে ছোট event (eruption / celebration)। Route: Three.js (clay rig, rounded shapes, warm light)।
**#09. Bio Glow**
Inside the body, built in Three.js: glossy red cells drift down a glowing red vessel toward the camera, with fog for depth, a warm pulse of light, a counter ticking up। On-screen: "2,000,000" (no unit shown in carousel)। ভিডিও: biology explainer — vessel-এ cell drift করে, counter বাড়ে। Route: Three.js (vessel rig, fog)। ⚠️ "2,000,000"-এর unit carousel-এ লেখা নেই — এই style-এ নিজের topic-এর আসল সংখ্যা + unit ব্যবহার করো, reel-এর সংখ্যা copy কোরো না।
**#10. Cosmic Scale**
Planets and stars at their relative sizes in a deep black void, built in Three.js: painted textures, a camera that pulls back from one body to the next, a scale readout। On-screen: "1,300,000" (no unit shown in carousel)। ভিডিও: space scale — এক body থেকে আরেকটায় pull-back, scale readout। Route: Three.js (cosmic rig)। ⚠️ "1,300,000"-এর unit carousel-এ লেখা নেই — নিজের topic-এর আসল সংখ্যা + unit ব্যবহার করো।
**#11. Exploded View**
A clean studio teardown in Three.js: an object turns slowly on a light grey floor and floats apart into its layers, each part tagged with a thin leader line and a name। On-screen: "WHAT'S INSIDE A PHONE?" ভিডিও: teardown — object ঘোরে, layer আলাদা হয়, part tag আসে। Route: Three.js (exploded rig) + Gemini Flash still (object)। Part-এর নাম/তথ্য যাচাই করো।
**#12. Low-Poly Atlas**
Faceted low-poly terrain in warm sunset light, built in Three.js: flat-shaded hills, sand coasts and blue water, with roads, routes and tiny markers appearing as the story travels। On-screen: "Why Rome Built Roads 80,000 km"। ভিডিও: ইতিহাস/ভ্রমণ — low-poly terrain-এ route আঁকা হয়, marker আসে। Route: Three.js (low-poly terrain rig)। Distance/ইতিহাস fact-check (80,000 km দাবিটা reel-এর — যাচাই করে নাও)।

---
