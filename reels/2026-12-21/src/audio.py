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
# music: calm starry loop C Am F G, 96 bpm
bed = np.zeros(N); bar = 60 / 96 * 4
ch = [[130.81, 196, 261.63, 329.63], [110, 164.81, 220, 261.63], [87.31, 130.81, 220, 261.63], [98, 146.83, 246.94, 293.66]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.55) for i, f in enumerate(fs)) * env(len(t), 0.6, 0.9)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 0.9), t, 0.04); t += bar; k += 1
arp = [[523.25, 659.25, 783.99, 659.25], [440, 523.25, 659.25, 523.25], [440, 523.25, 698.46, 523.25], [493.88, 587.33, 783.99, 587.33]]
def pluck(f, d=0.4):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)
step = 60 / 96 / 2; i = 0; t = 0
while t < T: add(bed, pluck(arp[(i // 8) % 4][i % 4]), t, 0.026); t += step; i += 1
kick = lambda: (lambda t: np.sin(2 * np.pi * (55 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 14))(np.arange(int(0.25 * SR)) / SR)
t = tl['scenes'][1]['t0']
while t < T - 1.5: add(bed, kick(), t, 0.1); t += 60 / 96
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
def ding2():  # metro door chime
    t = np.arange(int(0.9 * SR)) / SR; return (np.sin(2*np.pi*784*t)*(t<0.35) + np.sin(2*np.pi*622.25*t)*(t>=0.35)) * np.exp(-((t%0.35))*5) * 0.6
def beep():
    t = np.arange(int(0.08 * SR)) / SR; return np.sin(2 * np.pi * 1500 * t) * 0.6
def tick():
    t = np.arange(int(0.04 * SR)) / SR; return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 90)
add(sfx, chime(), W(0, '360'), 0.18)
add(sfx, buzz(0.25), W(0, '100'), 0.18)
add(sfx, whoosh(0.6), W(1, 'about'), 0.15); add(sfx, blip(990, 0.2), W(1, '360'), 0.22)
add(sfx, thump(), W(2, '360'), 0.3); add(sfx, chime(), W(2, 'degree'), 0.2)
add(sfx, coin(), W(3, '24'), 0.25); add(sfx, buzz(0.25), W(3, '9'), 0.18)
for w in ['3', '4', '6', '8']: add(sfx, blip(880, 0.12), W(4, w), 0.2)
add(sfx, chime(), W(4, 'whole'), 0.22)
for k in range(8): add(sfx, tick(), W(5, 'at') - 0.6 + 0.15 * k, 0.25)
add(sfx, thump(), W(5, '90'), 0.3)
add(sfx, blip(1320, 0.2), W(6, 'grade'), 0.2)
add(sfx, chime(), W(6, 'follow'), 0.28)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.015, 0.3, 0.8); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
