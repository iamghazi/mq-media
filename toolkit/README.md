# MQ daily social toolkit

Tools to build Math Quotient (MQ) Reels, carousels and Google Business Profile (GBP) cards, and the runbook for the daily job.
Brand: purple #7F56D9 (light #E9D7FE, dark #6941C6), orange #EA4B0D / #FF7A3D, dark #112F3B. Font: Poppins (installed). Tagline: "Math is easy, Now!".

## Setup (fresh session)
```
git clone https://github.com/iamghazi/mq-media /home/claude/mq-media   # after add_repo (owner iamghazi, repo mq-media, access push)
curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2 | tar xj -C /tmp
export KOKORO_DIR=/tmp/kokoro-multi-lang-v1_0
```
Python has numpy, onnxruntime, pillow. Node has playwright with Chromium (`require('playwright')` works anywhere). PyPI and npm installs are blocked; GitHub release downloads work.

## Reel format (from 31 Dec 2026): clay cast episodes
Ghazi, 30 Dec 2026: build every daily Reel as a clay-character episode. Follow **`toolkit/clay/README.md`** (cast, episode shape, layout, build). The 2D motion-graphics steps below are the old format: use them only if Ghazi asks for it, or as the fallback if the 3D render fails twice.

## Build a Reel, old 2D format (1080 x 1920, 30 fps, 35–55 s)
Work in a new folder, for example `/tmp/build/<date>-reel/`. Copy `reel/*` and `assets/*.png` into it.
1. `timeline.py`: `SCENES = [[line, line], ...]`, one list per scene. STE100, short sentences. Numbers as digits ("50 percent" is read and shown as 50%).
2. `python3 tts.py <voice> <speed>`: `am_michael 1.15` (default) or `hm_omega 1.1` (Indian English; use for AED / Dubai-life topics). New words not in the lexicon: add to `CUSTOM` in tts.py (phonemes), keep the change in the repo.
3. `python3 build_tl.py` makes `work/tl.json` (scene start times and word times). `HOLD` adds pauses (key = scene number from 1).
4. `anim.html`: copy the closest example from `examples/` and change the scenes. `draw(t)` must be pure (same t = same frame). Rules: frame 0 shows the full hook (title + main picture, no fade-in for scene 0); keep text above y 1290 (captions sit at y 1340); keep the right column clear at y 1100–1600; key text inside the 3:4 crop (y 240–1680).
5. Check frames: `node render.js 0,3.5,<mid times>` writes `chk/t_*.jpg`. Look at them (Read the image) before the full render. Fix overlaps and empty frames.
6. Full render: `for k in 0 1 2 3; do (node render_part.js $k 4 > work/log$k.txt 2>&1 &); done`, wait for 4 x `PART_DONE`.
7. Sound: edit the SFX block in `audio.py` (use `W(scene_index, 'word')` for timing), `python3 audio.py`, then 2-pass loudnorm to −14 LUFS, true peak −1.5:
   `ffmpeg -i work/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -` then the second pass with the measured values, `-ar 44100 work/mix.wav`.
8. Join: concat `work/part0..3.mp4` with `-c copy`, add `work/mix.wav` as AAC 128k, `-movflags +faststart`. Check frame 0 and 3 mid frames of the final file.

## Build a carousel (1080 x 1350, 6–8 slides) — v2, 8 Dec: less text
`node carousel/carousel.js slides.json out/` → `out/01.jpg ...`. It prints `OVERFLOW slide N` if text does not fit and `WORDY slide N` if a slide has too many words. Fix both before review.
Word limits (kicker and chat labels not counted): cover and photo 14, chat 30, every other slide 25. One idea per slide. Detail goes in the caption, not on the slides.
Slide types: `cover` (kicker, title, sub, img?), `one` (title, text: one big line), `chat` (title, lines[{who:"kid"|"parent", text}], text, kidLabel?, parentLabel?), `photo` (img, title, sub, credit, pos?), `list` (title, items[] — max 5 items, max 5 words each), `step` (n, title, text), `quiz` (title, q, opts[], note), `big` (title, value, text), `text` (title, text), `cta` (title, text, button, note). Inline: `<o>orange</o> <p>purple</p> <g>green</g> <r>red</r> <b>bold</b>`, `\n` = new line.
Any slide with `img` gets the photo look (image path relative to slides.json). Photos come from `photos/mq/gbp/` (268 real MQ photos; pick from `photos/mq/gbp/INDEX.md` and look at the photo first) or `photos/stock/` (see `photos/README.md`). At most 2 photo slides per carousel; no photo is better than a wrong one.
Example: `examples/carousel-chat-homework.json`.
Christmas look (24 Dec): top-level `"theme": "xmas"` gives every slide a green background, snow and hanging ornaments; `"art": true` on a slide adds a drawn tree and gift pile at the bottom (use on the cover and last slide). Reels: `toolkit/xmas.py` has `tree_svg`, `gift_svg` (with name tag), `bauble_svg`, `garland`; example `reels/2026-12-25/src-secret-santa/` (also falling snow in tail.html).
NO REPEATS (Ghazi, 10 Dec): a photo goes out only once. Before the review alert run `python3 toolkit/photo_check.py <slides.json>`; any USED line = pick another photo. Name composed files after the source (`bg-08-gbp-025.jpg`). After scheduling, add a row per photo to `photos/USED.md`. Reels with a photo on frame 0: check and log the same way.
CLARITY (Ghazi, 9 Dec: posts were too vague): build every post on ONE real example — a named grade, a real question with real numbers, the real wrong answer a child gives, and the exact words a parent can say. Show, don't advise. See calendar section 7a.
Slide 1 = the hook in the parent's own words. Slide 2 must be strong (Instagram may show slide 2 to people who skipped slide 1). Last slide = save/share ask.

## GBP card (1200 x 900)
`gbp/card.html` + `gbp/card.js`: put a crop of the Reel's hook frame as `card_photo.jpg` (crop 40,180,1040,1430 of a 1080 x 1920 frame), change the kicker, headline and sub line, set the output name in card.js.

## Media hosting
Commit files to this repo: `reels/<YYYY-MM-DD>/<name>.mp4`, `carousels/<YYYY-MM-DD>/<name>/01.jpg...`, `gbp/<NN>-<name>.jpg`, `covers/`. Push (on rejection: `git pull --rebase`, push again). In Buffer use commit-pinned raw URLs: `https://raw.githubusercontent.com/iamghazi/mq-media/<commit sha>/<path>`.

## Buffer
- Org 6add0b165aed43c633b008c3. Channels: Instagram 6adf7e302f1f5ed648db3197, GBP 6aefbbf3e29c69a1719c6310, YouTube 6b04271e8541f09ecb74f8a8. Time zone +04:00.
- Free plan: 10 scheduled posts per channel. Count before you add.
- Media (since 9 Dec): upload every file first with `upload_asset` (organizationId + the commit-pinned raw GitHub URL); it returns an asset id. Then attach by id: `{"video":{"id":...,"metadata":{"thumbnailOffset":100}}}` or `{"image":{"id":...,"metadata":{"altText":...}}}`. One upload_asset call per slide. If upload_asset says the connector needs more permissions, stop and tell Ghazi to reconnect Buffer.
- Instagram Reel: metadata `{"instagram":{"type":"reel","shouldShareToFeed":true,"isAiGenerated":true}}`, video asset with `metadata.thumbnailOffset: 100`.
- Instagram carousel: metadata `{"instagram":{"type":"post","shouldShareToFeed":true}}`, one image asset per slide (in order), each with alt text.
- GBP card: metadata `{"google":{"type":"whats_new","detailsWhatsNew":{"button":"learn_more","link":"<Instagram reel URL>"}}}`, one image, text without phone numbers or hashtags. Post it only after the Reel is live (it needs the Reel's link).
- YouTube Short: metadata `{"youtube":{"type":"short","title":"<title> #Shorts","categoryId":"27","privacy":"public","madeForKids":false,"notifySubscribers":true,"isAiGenerated":true}}`. YouTube fails a 3rd upload inside any 24 hours: keep Shorts about 24 h apart (13:30 daily).

## Getting images the workspace cannot download (Google, Unsplash, Pexels)
The workspace network blocks those image hosts; GitHub does not. Write `photos/<folder>/urls.txt` (one line per image: `<name>.jpg <https url>`), commit and push.
The `fetch-images` GitHub workflow downloads every listed image that is missing and commits it (about 1 minute for a few images). Then `gh run watch` the run and `git pull`.
Stock: search with the Unsplash connector (`search_photos` with `plus: "none"`, `orientation: "portrait"`, `per_page` 4–6: results are large), then call `download_asset` with the chosen id and use the URL it returns + `&w=2000` (never the search `urls`; download_asset also records the download as Unsplash asks). Not by browsing unsplash.com (a site-permission prompt would stop an unattended run). If the connector is not available, use no stock photo. Put the image URL (images.unsplash.com/photo-...) in urls.txt, credit the photographer on the slide ("Photo: Name / Unsplash"). Never Unsplash+ (plus.unsplash.com) photos.
