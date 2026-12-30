# Founder + motion graphics mix: times 11 (draft, 30 Dec 2026)
Talking head: HeyGen avatar of Himanshu (footage/himanshu/heygen/tests/founder-test-01.mp4, free plan 720p, HeyGen mark).
Format: founder full screen for the hook, intro and "your turn"; the founder video shrinks into a floating card (and grows back) while motion graphics teach the trick. 24.6 s, 1080x1920, 30 fps, -14 LUFS target.
Build: python3 timeline.py (speech spans from silencedetect, words spread by syllables) -> ffmpeg head frames to work/head/%04d.jpg -> node render2.js part K 2 -> python3 audio.py -> concat + mux.
