# Founder + animation merge: times 11 (draft v4, 30 Dec 2026)
Ghazi: keep the talking head untouched; build a separate animation video and cut between the two at the key points.
- Talking head: HeyGen avatar of Himanshu (footage/himanshu/heygen/tests/founder-test-01.mp4), full screen, no overlays. Voice runs the whole way.
- Animation track: src/anim3.html, same timeline as the voice (src/timeline.py word times).
- Cuts (30 fps frames): head 0-119, anim 120-353 (title + rule), head 354-377 ("Look"), anim 378-583 (52 x 11 example), head 584-613 ("Now you try"), anim 614-667 (63 x 11), head 668-712 ("Write your answer..."), anim 713-738 (end card).
- Rule: each animation shot must have content on its first frame (entries start a little before the cut). QA: full-size frames on both sides of every cut + a scan for near-empty frames.
Build: timeline.py -> head frames -> node render3.js part K 2 -> concat -> audio3.py (needs audio.py helpers) -> ffmpeg overlay with enable=between(n,...) -> loudnorm.

## v4 rules (Ghazi, 30 Dec): do not touch the talking head video or its sound
- Sound: the HeyGen audio stream is copied as is (`-c:a copy`). No music, no SFX, no loudness change. Check: audio MD5 of output = MD5 of the source.
- Video: head frames at their own 25 fps, only scaled 720x1280 -> 1080x1920 (no zoom, no crop, no overlays). Animation rendered at 25 fps (src/render25.js) and shown in its slots.
- Slots (25 fps frames): anim 100-294, 315-485, 512-555, 594-615; head everywhere else.
- Merge: ffmpeg -i head.mp4 -i anim25.mp4 -filter_complex "[0:v]scale=1080:1920:flags=lanczos[h];[h][1:v]overlay=0:0:enable='between(n,100,294)+between(n,315,485)+between(n,512,555)+between(n,594,615)'[v]" -map "[v]" -map 0:a -c:a copy ...
