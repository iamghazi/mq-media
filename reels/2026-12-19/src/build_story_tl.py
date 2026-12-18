# timeline for the student-story Reel: 3 clips of Ayan's own video + 2 AI-voice scenes
import json, re
CLIPS = [  # name, clip start in source, length, [(text, span start, span end) in source seconds]
 ('A', 16.00, 7.40, [("Before joining Math Quotient, I found the course", 16.03, 18.96),
                     ("challenging and confusing", 18.96, 20.83),
                     ("and I would score only 50%.", 21.41, 23.30)]),
 ('B', 7.90, 7.75, [("I'm doing my Further Pure Mathematics Edexcel", 8.00, 11.76),
                    ("course with Math Quotient", 12.26, 14.14),
                    ("with Hardeep sir.", 14.39, 15.58)]),
 ('C', 24.15, 16.05, [("Now, after joining the course, I understand all my topics", 24.21, 29.63),
                      ("better, and", 29.95, 31.18),
                      ("I'm doing better in my exams,", 31.77, 33.12),
                      ("and I hope to get maybe an 8, grade 8,", 33.84, 38.02),
                      ("or a 9 for my actual GCSE.", 38.71, 40.10)]),
]
NFR = {'A': 222, 'B': 233, 'C': 483}
scenes, place, T = [], [], 0.0
for name, cs, ln, spans in CLIPS:
    words, wt = [], []
    for text, a, b in spans:
        ws = text.split(); L = [len(re.sub(r'\W', '', w)) + 2 for w in ws]; tot = sum(L); acc = 0
        for w, l in zip(ws, L):
            words.append(w); wt.append(round(a - cs + (b - a) * acc / tot, 3)); acc += l
    place.append([f'work/clip{name}.wav', round(T, 3)])
    scenes.append({'k': len(scenes) + 1, 't0': round(T, 3), 'dur': ln, 'words': words, 'w': wt, 'clip': name, 'nfr': NFR[name], 'vEnd': ln})
    T += ln
VO = json.load(open('work/vo.json'))
HEAD, GAP, TAIL = 0.3, 0.25, 0.6
HOLD = {1: 0.3, 2: 1.9}
for k, parts in enumerate(VO, 1):
    t = HEAD; words, wt = [], []
    for p in parts:
        place.append([p['wav'], round(T + t, 3)])
        ws = list(p['words']); ts = [round(t + x, 3) for x in p['w']]
        i = 0
        while i < len(ws):   # "50 percent?" -> "50%?"
            if re.fullmatch(r'\d+', ws[i]) and i + 1 < len(ws) and ws[i + 1].lower().startswith('percent'):
                ws[i] = ws[i] + '%' + ws[i + 1][7:]; del ws[i + 1]; del ts[i + 1]
            i += 1
        words += ws; wt += ts; t += p['dur'] + GAP
    vend = t - GAP
    dur = round(vend + TAIL + HOLD.get(k, 0), 2)
    scenes.append({'k': len(scenes) + 1, 't0': round(T, 3), 'dur': dur, 'words': words, 'w': wt, 'vEnd': round(vend, 3)})
    T += dur
json.dump({'scenes': scenes, 'total': round(T, 2), 'place': place}, open('work/tl.json', 'w'))
print('total', round(T, 2), [(s['t0'], s['dur']) for s in scenes])
for s in scenes[3:]: print(list(zip(s['words'], s['w'])))
