# Dubai puzzle Reels (Flow pictures with motion)

Ghazi chose this format on 31 Dec 2026 ("I like this"). Plan, cast and the January puzzles: MathQuotient project `claude/plans/2027-01/puzzle-reels-plan.md`.
Model Reel: `reels/drafts/puzzle-ep01-missing-dirham/mq-puzzle-01-missing-dirham-v2.mp4` (39.1 s).

## What is in this folder
- `motion.html`: the compositor. Layers: Flow picture (CSS zoom/drift) → three.js layer (only for the counter close-ups with AED notes and coins) → grain → pills and hook text → captions. No 3D people (`window.CHARS` is off).
- `timeline.py`: the STE100 script, one list per scene (each string = one voice line).
- `tts.py` is `toolkit/reel/tts.py` (Kokoro, word timings). Voice **hm_omega 1.1**.
- `build_tl.py`: voice lines → `work/tl.json` (scene starts, word times, voice placements). `HOLD` adds time after the hook and on the end card.
- `audio.py`: voice + Arabic-style music bed (oud plucks, pad, darbuka) + sound effects tied to words (`W(scene, 'word', n)`), then loudnorm to -14 LUFS.
- `render.js`: `node render.js 1.5,7.6,...` = check frames to `chk/`; `node render.js part K P` = part K of P to `work/partK.mp4` (run 2 parts at once). `PAGE=motion.html`.
- `bg/bg-counter.jpg`: the empty counter plate for the coin and note close-ups. `logo_light.png`: end card logo.

## Build steps
1. Work folder: `mkdir -p /tmp/build/pz && cd /tmp/build/pz`, copy this folder in, copy the puzzle's pictures to `fl/` (`footage/puzzles/epNN-<slug>/scenes/flow-*.jpg`), and the answer picture of the last puzzle.
2. three.js r160: sparse checkout of mrdoob/three.js (build/ and examples/jsm/) to /tmp/three-src, `ln -s /tmp/three-src three`. Serve with `python3 -m http.server 8765 --bind 127.0.0.1` from the work folder (start it in the same shell command as the render; it stops between turns).
3. Write `timeline.py` (STE100, 35–50 s): hook question → story → numbers → twist question → "Last puzzle: …" answer (1–3 short lines) → "Comment your answer. The answer comes in the next puzzle." Check every number in Python. Add new words to `CUSTOM` in tts.py if Kokoro says them wrong (listen to the line).
4. `KOKORO_DIR=/tmp/kokoro-multi-lang-v1_0 python3 tts.py hm_omega 1.1 && python3 build_tl.py`.
5. In `motion.html` set `SH` (the shot list): `{k:'photo',img:'<name>',a,b,z:[from,to],o:'x% y%',m:'<mode>'}` for pictures (cut at scene starts or sentence breaks from tl.json; alternate zoom in and zoom out), `{k:'counter',m:'notes'|'split'}` for close-ups, `{k:'board'}` for the sum board (blurred picture + pills). Set the pills in `overlay()` on the spoken words (`W['word']`, repeats `W['word#2']`). Hook chip "DUBAI RIDDLE #N".
6. Check frames at FULL size: frame 0, the middle of each shot, both sides of every cut, the board, the end card. Look for text over faces (pills and big text go over sky or background; captions sit at 1255 px), empty frames, wrong numbers. Fix, then render 2 parts, join with the concat demuxer and `-c copy`, add `work/mix.wav` (`python3 audio.py`, then loudnorm) with `-c:v copy`.
7. After the full render: check frame 0 and 3+ mid frames of the mp4. Commit to `reels/<date>/` (mp4, key-frame sheet, src/, post.md with script, caption, answer, facts).

## Pictures (made in Flow, never in a cloud run)
Made by the 10:43 Flow reminder in Ghazi's chat (it has Chrome). Account ghaziindubai@gmail.com only, Flow project `/u/4/project/c145844b-976d-41c5-97fc-e0af2b161373`. Images (Nano Banana, 9:16) cost 0 credits. Steps:
- Characters: "Puzzle Friends" (Omar, Sara, Ravi) and "Stall Crew" (Abu Khalid, Jamal) exist. A new side character: Characters → New character, a full-body picture on a plain grey studio background, name it, write its info.
- Each picture: "+" → pick the characters → "Add to prompt", then the prompt: "Make one image, vertical 9:16. <scene>. Realistic cinematic photo, warm light. Keep all faces and clothes exactly like the characters. Only one image. No text, no logos." Leave the upper part calm (sky, lights) for pills and the hook.
- Check at full size (open the picture): same faces and clothes, right number of people, hands look right, no text or logos, Dubai looks right. Redo a bad one with a changed prompt.
- Transfer: the full image is the tile's `img.src` with the size part replaced: `src.split('=')[0] + '=s0?authuser=4'` (756 x 1344, fetch it on the Flow page). Nano Banana 3 has a daily image limit (about 8-10 a day on the free plan, reset after some hours); when Flow offers "Switch to Nano Banana 2.1", stop and leave the rest for the next day. Fetch it as a data URL, keep it in IndexedDB, then open the GitHub upload page `https://github.com/iamghazi/mq-media/upload/main/footage/puzzles/epNN-<slug>/scenes#<encoded JSON {name: dataURL}>` (up to about 1.9 M characters per page; 4 pictures fit). On GitHub, `fetch()` of a data URL is blocked: decode with `atob` into a Uint8Array, make Files, set them on `input[type=file]` with a DataTransfer, dispatch `change`, then click "Commit changes". Call tabs_context_mcp after every site change.
- Update `footage/puzzles/epNN-<slug>/shots.md` (scene, file, Flow picture id, status).
