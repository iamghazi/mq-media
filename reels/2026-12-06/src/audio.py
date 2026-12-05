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
# music: curious detective loop Am F C E, 100 bpm
bed = np.zeros(N); bar = 60 / 100 * 4
ch = [[110, 164.81, 220, 261.63], [87.31, 130.81, 220, 261.63], [130.81, 196, 261.63, 329.63], [82.41, 123.47, 207.65, 246.94]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.55) for i, f in enumerate(fs)) * env(len(t), 0.6, 0.9)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 0.9), t, 0.04); t += bar; k += 1
arp = [[440, 523.25, 659.25, 523.25], [440, 523.25, 698.46, 523.25], [392, 523.25, 659.25, 523.25], [415.3, 493.88, 659.25, 493.88]]
def pluck(f, d=0.4):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)
step = 60 / 100 / 2; i = 0; t = 0
while t < T: add(bed, pluck(arp[(i // 8) % 4][i % 4]), t, 0.026); t += step; i += 1
kick = lambda: (lambda t: np.sin(2 * np.pi * (55 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 14))(np.arange(int(0.25 * SR)) / SR)
t = tl['scenes'][1]['t0']
while t < T - 1.5: add(bed, kick(), t, 0.1); t += 60 / 100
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
norm = lambda w: re.sub(r"[^a-z0-9'.]", '', w.lower()).rstrip('.')
def W(si, w, n=1):
    c = 0
    for x, tt in zip(S[si]['words'], S[si]['w']):
        if norm(x) == w:
            c += 1
            if c == n: return S[si]['t0'] + tt
    return S[si]['t0']
def pop_(f=700, d=0.09):
    t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * (1 + 2 * t) * t) * np.exp(-t * 35)
for i in range(23): add(sfx, pop_(500 + 25 * i, 0.06), 0.25 + i * 0.03, 0.08)
add(sfx, thump(), W(0, 'birthday'), 0.35)
for s_ in S[1:]: add(sfx, whoosh(), s_['t0'] - 0.2, 0.16)
add(sfx, thump(), W(1, '365'), 0.3); add(sfx, thump(), W(1, '23'), 0.3)
tg = W(2, '50')
for k in range(30): add(sfx, blip(800 + 30 * k, 0.03), tg - 0.2 + 0.9 * k / 30, 0.07)
add(sfx, chime(), tg + 0.75, 0.2)
add(sfx, blip(1500, 0.15), W(2, 'coin'), 0.15)
tc = W(3, 'chance')
for k in range(22): add(sfx, blip(1000 + 20 * k, 0.025), tc + 1.6 * k / 22, 0.05)
add(sfx, thump(), W(3, '6'), 0.35)
tw = W(4, 'any')
for k in range(40): add(sfx, blip(1200 + 15 * k, 0.02), tw + (W(4, 'pairs') - tw) * k / 40, 0.045)
add(sfx, thump(), W(4, '253'), 0.4)
add(sfx, whoosh(0.5), S[5]['t0'] + 0.1, 0.15); add(sfx, whoosh(0.5), W(5, '71') - 0.3, 0.15); add(sfx, whoosh(0.5), W(5, '99.9') - 0.3, 0.15)
add(sfx, chime(), W(5, '99.9') + 0.4, 0.22)
add(sfx, blip(990), W(6, 'ask'), 0.15); add(sfx, blip(1320), W(6, 'comment'), 0.15)
add(sfx, chime(), W(7, 'follow'), 0.28)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.015, 0.3, 0.8); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
