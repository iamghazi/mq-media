import json, wave, re, numpy as np
SR = 48000
tl = json.load(open('work/tl.json')); T = tl['total']; N = int(T * SR)
rng = np.random.default_rng(5)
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
for fn, t in tl['place']: add(voice, rd(fn), t)
voice /= np.abs(voice).max(); voice *= 0.9
# music: warm evening lo-fi, Fmaj7 Em7 Dm7 Cmaj7, 84 bpm
bed = np.zeros(N); bar = 60 / 84 * 4
ch = [[87.31, 174.61, 220, 261.63, 329.63], [82.41, 164.81, 196, 246.94, 293.66], [73.42, 146.83, 174.61, 220, 261.63], [65.41, 130.81, 164.81, 196, 246.94]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.5) for i, f in enumerate(fs)) * env(len(t), 0.8, 1.0)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 1.0), t, 0.035); t += bar; k += 1
arp = [[523.25, 659.25, 783.99, 659.25], [493.88, 587.33, 783.99, 587.33], [440, 523.25, 698.46, 523.25], [392, 493.88, 659.25, 493.88]]
def pluck(f, d=0.6):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 6)
step = 60 / 84 / 2; i = 0; t = 0
while t < T: add(bed, pluck(arp[(i // 8) % 4][i % 4]), t, 0.022); t += step; i += 1
sfx = np.zeros(N)
def whoosh(d=0.45):
    n = int(d * SR); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, 'same'); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 3
def blip(f, d=0.12):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t * 30)
def thump(d=0.35):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (50 + 120 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 40)
def chime():
    t = np.arange(int(1.2 * SR)) / SR; return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3) for f in (880, 1318.5, 1760)) / 3
def rewind(d=0.6):
    t = np.arange(int(d * SR)) / SR; f = 1400 - 1000 * t / d; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2) * 0.5
S = tl['scenes']
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def W(si, w, n=1):
    c = 0
    for x, tt in zip(S[si]['words'], S[si]['w']):
        if norm(x) == w:
            c += 1
            if c == n: return S[si]['t0'] + tt
    return S[si]['t0']
def flick(d=0.05):
    n = int(d * SR); return rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 120)
def riffle(t0, n=26, dur=0.9):
    for k in range(n): add(sfx, flick(), t0 + dur * k / n + rng.uniform(0, 0.01), 0.18)
def coin():
    t = np.arange(int(0.25 * SR)) / SR; return (np.sin(2 * np.pi * 988 * t) * (t < 0.06) + np.sin(2 * np.pi * 1319 * t) * (t >= 0.06)) * np.exp(-t * 12)
def buzz(d=0.35):
    t = np.arange(int(d * SR)) / SR; return np.sign(np.sin(2 * np.pi * 140 * t)) * np.exp(-t * 6) * 0.5

def pencil(d=0.5):
    n = int(d * SR); x = rng.standard_normal(n); x = np.convolve(x, np.ones(8) / 8, 'same'); return x * (0.5 + 0.5 * np.sin(np.linspace(0, 18, n)) ** 2) * env(n, 0.03, 0.1)
add(sfx, blip(523, 0.25), W(0, "i"), 0.18); add(sfx, thump(), W(0, 'solve'), 0.3); add(sfx, chime(), W(0, '3'), 0.2)
for s_ in S[1:]: add(sfx, whoosh(), s_['t0'] - 0.2, 0.15)
for k in range(3): add(sfx, thump(0.25), W(1, 'boxes') + 0.12 * k, 0.2)
add(sfx, buzz(0.25), W(1, '18'), 0.12)
add(sfx, blip(880), W(2, 'question'), 0.15); add(sfx, pencil(), W(2, 'how'), 0.1)
add(sfx, blip(988), W(3, 'question'), 0.15)
for w in ('3', '24', '18'): add(sfx, blip(1175, 0.1), W(3, w), 0.14)
add(sfx, blip(1047), W(4, 'question'), 0.15); add(sfx, thump(), W(4, '72'), 0.35); add(sfx, chime(), W(4, '72'), 0.2)
add(sfx, pencil(0.8), W(5, 'take'), 0.12); add(sfx, chime(), W(5, '54'), 0.28)
add(sfx, pencil(0.6), W(6, 'show'), 0.1)
add(sfx, blip(1320, 0.2), W(7, 'grade'), 0.2); add(sfx, chime(), W(7, 'follow'), 0.25)

ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')

duck = np.where(ve > 0.015, 0.3, 0.8); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
