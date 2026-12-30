# "Textbook vs Trick": school maths trick Reels (from Jan 2027)
Ghazi, 30 Dec 2026: school maths tricks need their own format. Model: `anim.html` + `timeline.py` (times 11, Grade 4-5, 46.7 s), frames in `example-frames.jpg`.

## Look
Warm paper desk. Top pills: "TEXTBOOK vs TRICK" (purple) and the grade (orange). Two lanes: the SCHOOL WAY on a lined notebook page (blue pen, red margin, step counter "step n / 3"), THE TRICK on a yellow sticky note with tape ("done in 1"). Handwriting font Caveat (install: `mkdir -p ~/.fonts && cp toolkit/assets/fonts/Caveat.ttf ~/.fonts/ && fc-cache -f`). Lines appear as if written (`data-fx="write"`). Captions in a dark pill at y 1350.

## Shape (40-55 s), host voice af_heart 1.1 (the tricks voice; other Reels keep am_michael / hm_omega)
1. Hook (frame 0): the sum in big handwriting + both lanes with "3 steps" vs "1 step". First line: the sum and the step count.
2. School way in lane A, step by step (counter goes up).
3. The trick in lane B, then the "TRICK WINS" stamp on lane A.
4. Why it works (always: a trick without the reason is not taught).
5. A harder case (a carry, a bigger number, an edge case).
6. Your turn: 2 questions for the comments (answers in the next trick's caption), follow + logo.
Rules: compare steps, never claim seconds or "school is wrong"; say "the school way" kindly; the trick must give the exact answer (check every number in Python); grade on the pill and in the caption.
Build: same as the 2D Reel in toolkit/README.md (`tts.py af_heart 1.1`, build_tl.py, render.js / render_part.js, audio.py, loudnorm, join).
