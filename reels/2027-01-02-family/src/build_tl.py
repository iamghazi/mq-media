# timeline: scene 1 is the hook clip (its own dialogue, fixed length); other scenes from the narrator lines
import json
VO = json.load(open('work/vo.json'))
HOOK = 6.0                                   # shot 1 used 0-6.2 s (dialogue ends 5.25 s)
HEAD, GAP, TAIL = 0.15, 0.15, 0.4
HOLD = {7: 0.6, 8: 3.0, 9: 1.0}              # payoff, your-turn card (reading time), end card
HOOKCAP = [['Papa, will we make our flight?', 0.56, 3.43], ["Let's do the maths, Zara.", 4.04, 5.25]]
scenes, place, T = [{'k': 1, 't0': 0, 'dur': HOOK, 'words': [], 'w': [], 'vEnd': 0, 'gaps': []}], [], HOOK
for k, parts in enumerate(VO[1:], 2):
    t = HEAD; words, wt = [], []
    for p in parts:
        place.append([p['wav'], round(T + t, 3)])
        words += p['words']; wt += [round(t + x, 3) for x in p['w']]
        t += p['dur'] + GAP
    vend = t - GAP
    dur = round(vend + TAIL + HOLD.get(k, 0), 2)
    scenes.append({'k': k, 't0': round(T, 3), 'dur': dur, 'words': words, 'w': wt, 'vEnd': round(vend, 3), 'gaps': []})
    T += dur
json.dump({'scenes': scenes, 'total': round(T, 2), 'place': place, 'hookcap': HOOKCAP}, open('work/tl.json', 'w'))
print('total', round(T, 2), [(s['k'], round(s['t0'], 2), s['dur']) for s in scenes])
