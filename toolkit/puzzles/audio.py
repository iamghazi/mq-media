import json, wave, re, numpy as np
SR = 48000
tl = json.load(open('work/tl.json')); T = tl['total']; N = int(T * SR)
rng = np.random.default_rng(11)
def rd(fn):
    w = wave.open(fn); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    sr = w.getframerate(); x = np.arange(0, len(a), sr / SR); return np.interp(x, np.arange(len(a)), a)
def env(n, a, r):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e
def add(b, x, t, g=1.0):
    i = int(t * SR); j = min(len(b), i + len(x))
    if j > i: b[i:j] += g * x[:j - i]
voice = np.zeros(N)
for fn, t in tl['place']:
    x = rd(fn); x = x / (np.abs(x).max() + 1e-9); add(voice, x, t)   # each character at the same level
voice /= np.abs(voice).max(); voice *= 0.9
# music: curious, light Arabic-flavoured loop (A Hijaz feel) at 96 bpm: oud-like plucks, soft pad, darbuka pattern
bpm = 96; beat = 60 / bpm; bar = beat * 4
bed = np.zeros(N)
ch = [[110, 164.81, 220, 277.18], [116.54, 174.61, 233.08, 293.66], [98, 146.83, 196, 233.08], [110, 164.81, 220, 277.18]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.45) for i, f in enumerate(fs)) * env(len(t), 0.6, 0.9)
def oud(f, d=0.5):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + 0.2 * np.sin(6 * np.pi * f * t) * np.exp(-t * 20)) * np.exp(-t * 7)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 0.9), t, 0.028); t += bar; k += 1
scale = [440, 466.16, 554.37, 587.33, 659.25, 698.46, 830.61, 880]
pat = [0, 2, 3, 4, 3, 2, 1, 0, 4, 5, 6, 7, 6, 4, 3, 2]
i = 0; t = 0; step = beat / 2
while t < T:
    if i % 8 not in (3, 7): add(bed, oud(scale[pat[i % 16]] / 2), t, 0.05)
    t += step; i += 1
def dum():
    n = int(.25 * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * (70 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12)
def tek():
    n = int(.06 * SR); tt = np.arange(n) / SR; return (rng.standard_normal(n) * .6 + np.sin(2 * np.pi * 900 * tt)) * np.exp(-tt * 70)
t = tl['scenes'][1]['t0']; i = 0
while t < T - 1.5:
    p = i % 8
    if p in (0, 3): add(bed, dum(), t, 0.09)
    elif p in (2, 4, 6, 7): add(bed, tek(), t, 0.035)
    t += beat / 2; i += 1
sfx = np.zeros(N)
def whoosh(d=0.45):
    n = int(d * SR); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, 'same'); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 3
def coin(f=2600):
    tt = np.arange(int(.5 * SR)) / SR; return sum(np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * (9 + 6 * j)) for j, m in enumerate((1, 1.52, 2.31))) / 2
def paper(d=.25):
    n = int(d * SR); x = np.diff(np.concatenate([[0], rng.standard_normal(n)])); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * .7
def ding():
    tt = np.arange(int(1.0 * SR)) / SR; return sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.5) for f in (1046.5, 1568)) / 2
def wrong():
    tt = np.arange(int(0.6 * SR)) / SR; return (np.sin(2 * np.pi * 196 * tt) + np.sin(2 * np.pi * 185 * tt)) * 0.5 * np.exp(-tt * 3.5)
def riser(d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; f = 300 + 700 * (tt / d) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 + np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * 2) * (tt / d) ** 2
def hit():
    tt = np.arange(int(.7 * SR)) / SR; return np.sin(2 * np.pi * (45 + 80 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 5) + .25 * rng.standard_normal(len(tt)) * np.exp(-tt * 25)
S = tl['scenes']
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def W(si, w, n=1):
    c = 0
    for x, tt in zip(S[si]['words'], S[si]['w']):
        if norm(x) == w:
            c += 1
            if c == n: return S[si]['t0'] + tt
    raise SystemExit(f'word {w} {n} not in scene {si}')
CUTS = [4.48, 6.62, 8.47, 11.95, 15.44, 18.1, 21.59, 29.98, 33.35]
for c in CUTS: add(sfx, whoosh(.4), c - .2, .13)
for k in range(3): add(sfx, paper(), W(1, 'each') + .1 + k * .14, .35)           # three AED 10 notes
add(sfx, ding(), W(2, '25'), .22)                                                 # new price
for k in range(5): add(sfx, coin(2500 + 120 * k), W(2, '5') + .15 + k * .09, .12) # five coins
for k in range(3): add(sfx, coin(2700 + 100 * k), W(3, 'each') + .1 + k * .15, .12)
for k in range(2): add(sfx, coin(2400 + 100 * k), W(3, 'keeps') + .1 + k * .15, .12)
add(sfx, wrong(), W(3, 'cannot'), .12)
for w_ in ('9', '27', '29'): add(sfx, paper(.18), W(4, w_), .25)
add(sfx, wrong(), W(4, '29') + .35, .2)
add(sfx, riser(1.1), W(5, 'where') - 1.0, .12); add(sfx, hit(), W(5, 'where'), .35)
add(sfx, coin(3000), S[6]['t0'] + .25, .15); add(sfx, ding(), W(6, 'comment'), .18)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.015, 0.35, 0.85); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
