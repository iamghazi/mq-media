# Family series Reels ("The maths behind Dubai")

Plan and rules: MathQuotient project `claude/plans/2026-12-30-family-maths-series.md`. Clips: `footage/family/epNN/` (shots.md = status).
First used for episode 1 (DXB airport run), built 1 Jan 2027: `reels/2027-01-02-family/`.

## What is in this folder
- `timeline.py`: the STE100 narrator lines, one list per scene. Scene 1 is empty: the hook uses the clip's own dialogue.
- `tts.py`: Kokoro (copy of `toolkit/reel/tts.py` with the family names and clock times added to `CUSTOM`, e.g. '720' = "seven twenty"). Voice **hm_omega 1.1** (Rayan narrates).
- `build_tl.py`: scene times. `HOOK` = seconds of shot 1 used; `HOOKCAP` = the clip's dialogue lines with start/end (captions); `HOLD` = reading time.
- `build_base.py`: cuts the Flow clips in order, scales 720x1280 -> 1080x1920, 30 fps, stretches each part to its scene (`minterpolate` blend for slow motion, at least 0.5x), crop filters for punch-ins, a blurred still under the end cards. Writes `work/base.mp4`.
- `family.html`: the 2D layer over each base frame (hook, maths cards, analogue clock, captions, your-turn card, end card). All numbers and text are ours.
- `render.js`: `node render.js 0,3.5,...` = full-size check frames in `chk/`; `node render.js part K 4` = part K of 4.
- `audio.py`: hook clip dialogue + narrator + Arabic-style bed + SFX tied to words (`W(scene_list_index, 'word')`; times like 6:45 are keyed '645').

## Steps
1. `mkdir -p /tmp/build/fam/work && cd /tmp/build/fam`, copy this folder in, copy `toolkit/puzzles/logo_light.png`.
2. Write `timeline.py`; check every number in Python. `KOKORO_DIR=/tmp/kokoro-multi-lang-v1_0 python3 tts.py hm_omega 1.1 && python3 build_tl.py` (aim 45-60 s).
3. Look at every clip at full size first (faces, clothes, extra people, broken text on signs, clocks). Set `SEG` in build_base.py to cut around problems. `python3 build_base.py`, then `ffmpeg -i work/base.mp4 -q:v 2 work/base/%05d.jpg`.
4. Edit `overlay()` in family.html. Cards go over calm areas, never over faces; cover any broken text in the clip with a card or a blur patch.
5. Check frames at full size (frame 0, both sides of every cut, each card, end cards), fix, repeat.
6. `python3 audio.py`, 2-pass loudnorm to -14 LUFS / -1.5 dBTP, `-ar 44100` -> `work/mix.wav`.
7. `for k in 0 1 2 3; do (node render.js part $k 4 > work/log$k.txt 2>&1 &); done`, wait for 4 x PART_DONE, concat with `-c copy`, add `work/mix.wav` as AAC 128k, `+faststart`. Check frame 0 and 3+ mid frames of the mp4.
