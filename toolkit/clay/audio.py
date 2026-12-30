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
# music: light, playful loop C G Am F at 104 bpm, marimba plucks + soft pad + shaker
bpm = 104; beat = 60 / bpm; bar = beat * 4
bed = np.zeros(N)
ch = [[130.81, 196, 261.63, 329.63], [98, 146.83, 246.94, 293.66], [110, 164.81, 261.63, 329.63], [87.31, 130.81, 220, 261.63]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.5) for i, f in enumerate(fs)) * env(len(t), 0.5, 0.8)
def marimba(f, d=0.35):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)) * np.exp(-t * 11)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 0.8), t, 0.03); t += bar; k += 1
mel = [[523.25, 659.25, 783.99, 659.25], [493.88, 587.33, 783.99, 587.33], [523.25, 659.25, 880, 659.25], [440, 523.25, 698.46, 523.25]]
i = 0; t = 0; step = beat / 2
while t < T: add(bed, marimba(mel[(i // 8) % 4][i % 4] * (1 if (i // 4) % 2 == 0 else 0.5)), t, 0.05); t += step; i += 1
shk = lambda: rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90)
t = tl['scenes'][1]['t0']; i = 0
while t < T - 1.5: add(bed, shk(), t, 0.04 if i % 2 else 0.02); t += beat / 2; i += 1
sfx = np.zeros(N)
def whoosh(d=0.45):
    n = int(d * SR); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, 'same'); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 3
def blip(f, d=0.12):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t * 30)
def pop(f=520):
    t = np.arange(int(0.12 * SR)) / SR; return np.sin(2 * np.pi * (f + 900 * np.exp(-t * 60)) * t) * np.exp(-t * 35)
def boing(d=0.45):
    t = np.arange(int(d * SR)) / SR; f = 220 + 260 * np.sin(np.pi * t / d); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)
def thump(d=0.35):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (50 + 120 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 40)
def chime():
    t = np.arange(int(1.2 * SR)) / SR; return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3) for f in (880, 1318.5, 1760)) / 3
def wrong():
    t = np.arange(int(0.5 * SR)) / SR; return (np.sin(2 * np.pi * 196 * t) + np.sin(2 * np.pi * 185 * t)) * 0.5 * np.exp(-t * 4)
def swish(d=0.3):
    n = int(d * SR); x = np.diff(np.concatenate([[0], rng.standard_normal(n)])); return x * np.sin(np.linspace(0, np.pi, n)) ** 3 * 0.8
S = tl['scenes']
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def W(si, w, n=1):
    c = 0
    for x, tt in zip(S[si]['words'], S[si]['w']):
        if norm(x) == w:
            c += 1
            if c == n: return S[si]['t0'] + tt
    return S[si]['t0']
for s_ in S[1:]: add(sfx, whoosh(), s_['t0'] - 0.2, 0.16)
add(sfx, boing(), S[1]['t0'] + 0.15, 0.22)                          # Pip hops in
add(sfx, pop(700), W(1, '2'), 0.25); add(sfx, pop(800), W(1, '5'), 0.25)
add(sfx, wrong(), W(1, 'fifths') + 0.3, 0.16)
for k in range(2): add(sfx, thump(), W(2, 'fifths') + 0.45 + k * 0.1, 0.3)   # 2 fifths land
add(sfx, wrong(), W(2, 'smaller'), 0.22)
add(sfx, thump(), S[3]['t0'] + 0.05, 0.5)                            # BMI stamp
add(sfx, wrong(), W(3, 'mistake'), 0.2)
add(sfx, swish(), W(4, 'slices') - 0.05, 0.6); add(sfx, swish(), W(4, 'slices') + 0.12, 0.5)
for k in range(3): add(sfx, pop(600 + 80 * k), W(4, '3') + 0.1 + k * 0.18, 0.22)
for k in range(2): add(sfx, pop(700 + 80 * k), W(4, '2') + 0.1 + k * 0.18, 0.22)
for k in range(3): add(sfx, whoosh(0.35), W(5, '3') + k * 0.12, 0.08)
for k in range(2): add(sfx, whoosh(0.35), W(5, '2') + k * 0.12, 0.08)
add(sfx, chime(), W(5, '5'), 0.3)
add(sfx, boing(), W(5, 'oh'), 0.2)
for k in range(24): add(sfx, blip(1500 + 600 * rng.random(), 0.04), W(5, 'oh') + 0.05 + k * 0.05, 0.05)
add(sfx, pop(500), W(6, 'what'), 0.25)
add(sfx, chime(), W(6, 'follow'), 0.25)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.015, 0.35, 0.85); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
