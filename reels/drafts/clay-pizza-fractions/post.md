# Test Reel: clay characters, BMI case "the shrinking pizza" (DRAFT, waits for Ghazi)
File: mq-clay-pizza-fractions.mp4 (50.4 s, 1080 x 1920, 30 fps, -14.0 LUFS). Not in the calendar yet: a format test.
Idea from the daily plan: 10 Dec carousel "1/2 + 1/3 (child says 2/5)", Grade 5 fractions. Not the 29 Dec "how many more" case, so no repeat.
Format: 3D clay characters (three.js, same models as the "Clay maths friends" page), rendered frame by frame.
Cast and voices (Kokoro): Ollie the owl, BMI detective = bm_george 1.08; Pip the bunny, makes the mistake = af_sky 1.12, pitch +22%; Dee, cuts the slices = af_bella 1.08, pitch +8%.
Story: hook "1/2 + 1/3 = 2/5? More pizza. Less pizza?" -> Pip adds tops and bottoms -> real pizza check: 2/5 is less than 1/2 -> BMI stamp: "adding the bottom numbers" -> Dee cuts every pizza into sixths (1/2 = 3/6, 1/3 = 2/6) -> slices fly to one plate: 5/6 -> "Oh! More pizza!" -> your turn: 1/2 + 1/4 = ? (3/4) -> follow + logo.

## Voice script
1. Ollie: Your child added more pizza. And got less pizza. How?
2. Pip: Easy! 1 plus 1 is 2. 2 plus 3 is 5. So it is 2 fifths!
3. Ollie: Let's check with real pizza. Here is 1 half. Here is 1 third. And here is 2 fifths. It is smaller than the half!
4. Ollie: This is a case for the BMI, the Bureau of Math Investigation. The mistake: adding the bottom numbers.
5. Dee: Cut every pizza into 6 equal slices. 1 half is 3 sixths. 1 third is 2 sixths.
6. Ollie: Now all the slices are the same size. 3 sixths plus 2 sixths is 5 sixths. Pip: Oh! More pizza!
7. Ollie: Your turn. What is 1 half plus 1 quarter? Write it in the comments. Follow for the next case.

## Instagram caption (draft)
Dubai parents: your child added more pizza and got LESS pizza? 🍕

🔸 The mistake: 1/2 + 1/3 = 2/5. The child adds the tops (1 + 1) and the bottoms (2 + 3).
🔸 Check with real pizza: 2/5 is less than 1/2. So 2/5 cannot be right.
🔸 The fix: cut into same size slices first. 1/2 = 3/6 and 1/3 = 2/6. Then 3/6 + 2/6 = 5/6.

In our BMI (Bureau of Math Investigation) case files, this mistake is "adding the bottom numbers".

Your turn (Grade 5): 1/2 + 1/4 = ? Comment your child's answer 👇

Follow for the next case!

## Rebuild
Build folder needs /tmp/three-src (git sparse checkout of mrdoob/three.js tag r160: build/three.module.js, examples/jsm/utils/BufferGeometryUtils.js) and Kokoro in /tmp/kokoro-multi-lang-v1_0.
`python3 tts.py` (voices from timeline.py VOICES), pitch Pip/Dee with ffmpeg asetrate+atempo, `python3 build_tl.py`, add `spk` to tl.json, `node render.js 0,7.5,...` for check frames, `node render.js part K 2` x2, `python3 audio.py`, loudnorm 2-pass, concat + mux.
