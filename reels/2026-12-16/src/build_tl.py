# real timeline from the voice lines: scene words, word times, tone gaps, voice placements
import json
VO = json.load(open('work/vo.json'))
HEAD, GAP, TAIL = 0.1, 0.2, 0.6
HOLD = {1: 0.5, 2: 0.4, 3: 0.4, 4: 0.6, 7: 2.0}          # extra hold after the hook and on the end card
scenes, place, T = [], [], 0.0
for k, parts in enumerate(VO, 1):
    t = HEAD; words, wt, gaps = [], [], []
    for p in parts:
        if 'gap' in p:
            gaps.append([round(t, 3), round(t + p['gap'], 3)]); t += p['gap']; continue
        place.append([p['wav'], round(T + t, 3)])
        words += p['words']; wt += [round(t + x, 3) for x in p['w']]
        t += p['dur'] + GAP
    vend = t - GAP
    dur = round(vend + TAIL + HOLD.get(k, 0), 2)
    scenes.append({'k': k, 't0': round(T, 3), 'dur': dur, 'words': words, 'w': wt, 'vEnd': round(vend, 3), 'gaps': gaps})
    T += dur
json.dump({'scenes': scenes, 'total': round(T, 2), 'place': place}, open('work/tl.json', 'w'))
print('total', round(T, 2), [s['dur'] for s in scenes]); print([s['gaps'] for s in scenes if s['gaps']])
