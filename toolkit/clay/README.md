# Clay cast Reels (BMI case Reels only, from 30 Dec 2026)

Ghazi, 30 Dec 2026: clay cast episodes are for BMI (Bureau of Math Investigation) case Reels only ("not all, only when its BMI, rest should be as it is"). All other Reels keep the 2D format in toolkit/README.md.
First episode (the model to copy): `reels/drafts/clay-pizza-fractions/` (BMI case "the shrinking pizza", 1/2 + 1/3 = 5/6, 50.4 s).
The interactive cast page: https://claude.ai/artifact/3shLykEsn2nw67p9wS5vbD ("Clay maths friends").

## The cast (keep them the same in every episode)
| Who | Look | Role | Voice (Kokoro) |
|---|---|---|---|
| Ollie | dark navy owl, purple graduation cap, purple eye rings, orange beak, magnifying glass | BMI detective (Bureau of Math Investigation) and narrator. Opens with the hook, stamps the case, closes with "Your turn" and "Follow for the next case." | bm_george 1.08 |
| Pip | peach bunny, long ears, + on the tummy | eager and fast: acts out the common mistake, then is happy when it is fixed ("Oh!") | af_sky 1.12, then `pitch.sh 1.22` |
| Mo | purple, two small horns, − on the tummy | careful checker: taking away, "how many more", checking an answer | am_echo 1.1 (test it first) |
| Tiko | orange cat, pointed ears, whiskers, × on the tummy | quick tricks: times tables, patterns, fast mental maths | af_nicole 1.1 (test it first) |
| Dee | teal, yellow antenna ball, ÷ on the tummy, pizza cutter | sharing and fractions: "same size parts first" | af_bella 1.08, then `pitch.sh 1.08` |
Use 2–3 characters per episode (Ollie + the one who makes the mistake + the one who fixes it). Characters are not MQ students and never say they are; no real child, school or result is shown.

## Episode shape (35–55 s)
1. Hook (frame 0, full hook visible): the wrong sum or the surprising question in a top card + one short line, the cast and the clay objects already on stage. Ollie speaks in the first 0.3 s.
2. The mistake: one character does it the wrong way, step by step (top card fills in as they speak).
3. The check: real clay objects show why it is wrong (pizza, buttons, sweets, coins, blocks, a clock).
4. BMI stamp: "This is a case for the BMI, the Bureau of Math Investigation." + the mistake name.
5. The fix: another character fixes it with the objects; labels show the maths.
6. The win: the right answer, "Oh!" moment, confetti.
7. Your turn: a new question for the comments, then "Follow for the next case." and the MQ logo.
Same rules: STE100, real facts only, BMI spelled out, one-on-one, no fees, no promised marks, offer wording from facts.md only.

## Frame layout (1080 x 1920)
- Tag pill y 96 ("BMI CASE FILE"). Top cards y 170–650 (white card, dark border, fractions with `.fr`).
- 3D stage y 650–1420: wide shots use `setViewOffset` (SHOT third value, 80–150) so the cast sits under the cards; close-ups use 0. Object labels (dark pills) end above y 1420.
- Captions y 1450–1600: speaker chip (Ollie purple, Pip orange, Dee teal) + dark pill, karaoke word colour #FFB347.
- End: follow button y 1250, logo card y 1640 (logo_light.png on #112F3B). Plate labels hide at "follow".

## Build
```
# once per session (GitHub works; jsdelivr and npm do not)
mkdir -p /tmp/three-src && cd /tmp/three-src && git init -q && git remote add origin https://github.com/mrdoob/three.js \
 && git config core.sparseCheckout true && printf "build/three.module.js\nexamples/jsm/utils/BufferGeometryUtils.js\n" > .git/info/sparse-checkout \
 && git fetch -q --depth 1 --filter=blob:none origin tag r160 && git checkout -q r160
# Kokoro as in toolkit/README.md (KOKORO_DIR=/tmp/kokoro-multi-lang-v1_0)
mkdir -p /tmp/build/<date>-clay && cp toolkit/clay/* toolkit/assets/*.png /tmp/build/<date>-clay/ && cd /tmp/build/<date>-clay
```
1. `timeline.py`: `SCENES = [[("ollie", "line"), ...], ...]` and `VOICES`. STE100, digits for numbers.
2. `python3 tts.py`, then `sh pitch.sh 1.22 work/vo/<pip files>` and `sh pitch.sh 1.08 work/vo/<dee files>`.
3. `HOLD` in build_tl.py, `python3 build_tl.py`, `python3 add_spk.py`.
4. `film.html`: copy the example and change the HTML scenes (`#s0`…, `data-at="w:word"` or `"w:word#2"`), the clay props (see `wedge()` for how to build an object from a Shape + ExtrudeGeometry + `clay()` noise), `SHOT` camera list, and the props block in `draw(t)`. Keep `draw(t)` pure (same t = same frame) and all random numbers seeded (`rng(seed)`).
5. Check frames: `node render.js 0,<mid times>,<end>` → `chk/t_*.jpg`. Make a contact sheet and LOOK at it. Fix overlaps (cards over heads, labels over captions, things cut off at the sides) before the full render.
6. Full render (2 CPUs, about 0.47 s a frame, about 6–7 min for 50 s): `for k in 0 1; do nohup node render.js part $k 2 > work/log$k.txt 2>&1 & done`, wait for 2 x `PART_DONE`.
7. Sound: edit the SFX block in `audio.py` (`W(scene_index, 'word')`), `python3 audio.py`, 2-pass loudnorm to −14 LUFS as in toolkit/README.md.
8. Join: concat `part0.mp4`, `part1.mp4` with `-c copy`, add `work/mix.wav` as AAC 128k, `-movflags +faststart`. Check frame 0 and 3+ mid frames of the final file.
9. Commit the mp4, a key-frame sheet and `src/` (film.html, timeline.py, audio.py, tl.json) to `reels/<date>/`.
The render uses Chromium with SwiftShader (`--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`); render.js serves three.js from /tmp/three-src in place of the CDN.

## Emotions (30 Dec 2026, Ghazi: "add a bit of emotion")
Every character has brows, a smile/frown/"o"/flat mouth, blush, tears, a sweat drop and body slump. Moods: neutral, happy, proud, worried, sad, surprised, embarrassed, determined (see `moods-sheet.jpg`, made with `node moodtest.js`).
In the episode set `window.EXPR = [[who, time, mood], ...]` before drawing; time is seconds or `[sceneIndex, 'word', n]` (the word's time from tl.json). Moods blend over 0.25 s and stay until the next entry for that character.
Give every BMI case an emotion arc, for example: Pip proud -> surprised (mistake found) -> sad or embarrassed -> determined (the fix) -> happy/proud. Ollie stays kind: never laughs at the mistake. Sad moments are short (1-2 s) and always end in a win.
