# Founder + animation cut: times 11 (draft v3, 30 Dec 2026)
Ghazi: keep the talking head untouched; build a separate animation video and cut between the two at the key points.
- Talking head: HeyGen avatar of Himanshu (footage/himanshu/heygen/tests/founder-test-01.mp4), full screen, no overlays. Voice runs the whole way.
- Animation track: src/anim3.html, same timeline as the voice (src/timeline.py word times).
- Cuts (30 fps frames): head 0-119, anim 120-353 (title + rule), head 354-377 ("Look"), anim 378-583 (52 x 11 example), head 584-613 ("Now you try"), anim 614-667 (63 x 11), head 668-712 ("Write your answer..."), anim 713-738 (end card).
- Rule: each animation shot must have content on its first frame (entries start a little before the cut). QA: full-size frames on both sides of every cut + a scan for near-empty frames.
Build: timeline.py -> head frames -> node render3.js part K 2 -> concat -> audio3.py (needs audio.py helpers) -> ffmpeg overlay with enable=between(n,...) -> loudnorm.
