import json, re, wave, subprocess, numpy as np
SR = 48000; tl = json.load(open('work/tl.json')); T = tl['total']; N = int(T * SR); rng = np.random.default_rng(3)
def add(b, x, t, g=1.0):
    i = int(t * SR); j = min(len(b), i + len(x))
    if j > i and i >= 0: b[i:j] += g * x[:j - i]
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def W(key):
    w, _, n = key.partition('#'); n = int(n or 1); c = 0
    for x, t in zip(tl['words'], tl['w']):
        if norm(x) == w:
            c += 1
            if c == n: return t
    raise KeyError(key)
ts = lambda d: np.arange(int(d * SR)) / SR
def whoosh(d=0.45):
    n = int(d * SR); x = np.convolve(rng.standard_normal(n), np.ones(40) / 40, 'same'); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 3
def riser(d=0.5):
    t = ts(d); x = np.convolve(rng.standard_normal(len(t)), np.ones(25) / 25, 'same') * 3; return x * (t / d) ** 2
def blip(f, d=0.12): t = ts(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * 30)
def thump(d=0.35): t = ts(d); return np.sin(2 * np.pi * (50 + 120 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + 0.25 * rng.standard_normal(len(t)) * np.exp(-t * 40)
def chime(): t = ts(1.3); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3) for f in (880, 1318.5, 1760, 2637)) / 4
def pop(): t = ts(0.09); return np.sin(2 * np.pi * (300 + 900 * t / 0.09) * t) * np.exp(-t * 40)
# music: 104 bpm, Am F C G pad + pluck arp + kick/hat
bed = np.zeros(N); bpm = 104; beat = 60 / bpm; bar = beat * 4
ch = [[110, 164.81, 220, 261.63], [87.31, 130.81, 220, 261.63], [130.81, 196, 261.63, 329.63], [98, 146.83, 246.94, 293.66]]
def env(n, a, r):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def pad(fs, d): t = ts(d); return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else .5) for i, f in enumerate(fs)) * env(len(t), .4, .8)
def pluck(f, d=.35): t = ts(d); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 10)
kick = lambda: (lambda t: np.sin(2 * np.pi * (50 + 100 * np.exp(-t * 35)) * t) * np.exp(-t * 12))(ts(.3))
hat = lambda: rng.standard_normal(int(.04 * SR)) * np.exp(-ts(.04) * 120)
t = 0; k = 0
while t < T:
    add(bed, pad(ch[k % 4], bar + .8), t, .035)
    for i in range(8): add(bed, pluck(ch[k % 4][(i * 3) % 4] * 4), t + i * beat / 2, .022)
    for i in range(4): add(bed, kick(), t + i * beat, .09); add(bed, hat(), t + i * beat + beat / 2, .03)
    t += bar; k += 1
bed *= np.clip(np.minimum(np.arange(N) / (.3 * SR), (N - np.arange(N)) / (1.2 * SR)), 0, 1)
sfx = np.zeros(N)
for s in tl['shots'][1:]:
    if s[0] == 'A': add(sfx, whoosh(.5), s[1] - .05, .2)
    else: add(sfx, thump(), s[1], .3)
for i, s in enumerate(tl['shots'][:-1]):
    if s[0] == 'A' and tl['shots'][i + 1][0] == 'H': add(sfx, riser(.45), s[2] - .45, .12)
add(sfx, whoosh(.3), .3, .18); add(sfx, pop(), .5, .25); add(sfx, whoosh(.3), .6, .18); add(sfx, thump(), .95, .4); add(sfx, whoosh(.4), 1.3, .12)
add(sfx, thump(), W('trick'), .35); add(sfx, thump(), W('look'), .4)
add(sfx, pop(), W('multiply'), .3); add(sfx, pop(), W('multiply') + .12, .3); add(sfx, blip(990), W('number'), .15)
add(sfx, pop(), W('add'), .25); add(sfx, whoosh(.4), W('put'), .18); add(sfx, thump(), W('put') + .5, .35)
add(sfx, thump(), W('52'), .35); add(sfx, thump(), W('times'), .25); add(sfx, blip(660, .2), W('plus'), .2)
for i in range(7): add(sfx, blip(1200 + 80 * i, .05), W('7') + i * .07, .08)
add(sfx, whoosh(.5), W('put#2'), .22); add(sfx, thump(), W('put#2') + .55, .3)
add(sfx, chime(), W('572'), .3); add(sfx, thump(), W('572'), .35)
add(sfx, whoosh(.3), W('63'), .18); add(sfx, whoosh(.3), W('11#3'), .18); add(sfx, pop(), W('write'), .25); add(sfx, chime(), W('comments'), .18)
w = wave.open('work/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
v = np.interp(np.arange(0, len(v), w.getframerate() / SR), np.arange(len(v)), v)[:N]; voice = np.zeros(N); voice[:len(v)] = v
mix = voice * 1.0 + bed + sfx; mix /= max(1, np.abs(mix).max() / .95)
wave_out = wave.open('work/mix.wav', 'w'); wave_out.setnchannels(1); wave_out.setsampwidth(2); wave_out.setframerate(SR)
wave_out.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wave_out.close(); print('ok')
