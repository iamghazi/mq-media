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
# music: bright loop C Am F G, 112 bpm
bed = np.zeros(N); bar = 60 / 104 * 4
ch = [[146.83, 220, 293.66, 349.23], [116.54, 174.61, 233.08, 293.66], [87.31, 130.81, 220, 261.63], [130.81, 196, 261.63, 329.63]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.55) for i, f in enumerate(fs)) * env(len(t), 0.6, 0.9)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 0.9), t, 0.04); t += bar; k += 1
arp = [[587.33, 698.46, 880, 698.46], [466.16, 587.33, 698.46, 587.33], [440, 523.25, 698.46, 523.25], [523.25, 659.25, 783.99, 659.25]]
def pluck(f, d=0.4):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 9)
step = 60 / 104 / 2; i = 0; t = 0
while t < T: add(bed, pluck(arp[(i // 8) % 4][i % 4]), t, 0.026); t += step; i += 1
kick = lambda: (lambda t: np.sin(2 * np.pi * (55 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 14))(np.arange(int(0.25 * SR)) / SR)
t = tl['scenes'][1]['t0']
while t < T - 1.5: add(bed, kick(), t, 0.1); t += 60 / 104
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
def bell(f=1126.5,d=1.4):
    t = np.arange(int(d * SR)) / SR; return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(3+2*m))/m for m in (1,2.76,5.4))
def boom(d=1.2):
    t = np.arange(int(d * SR)) / SR; n = np.convolve(rng.standard_normal(len(t)), np.ones(30)/30, 'same')
    return (np.sin(2*np.pi*(40+60*np.exp(-t*12))*t) + 1.5*n) * np.exp(-t*4)
def crackle(t0, n=30, dur=0.8):
    for k in range(n): add(sfx, flick(0.02), t0 + dur * rng.uniform(0,1), 0.12)
add(sfx, boom(), W(0,'bang'), 0.35); crackle(W(0,'bang')+0.1)
for s_ in S[1:]: add(sfx, whoosh(), s_['t0'] - 0.2, 0.16)
add(sfx, chime(), W(0,'kilometre'), 0.2)
add(sfx, blip(1400,0.1), W(1,'fast'), 0.15); add(sfx, chime(), W(1,'300000'), 0.22); add(sfx, bell(1318.5), W(1,'once'), 0.15)
add(sfx, blip(300,0.3), W(2,'slower'), 0.18); add(sfx, chime(), W(2,'343'), 0.2)
for k in range(3): add(sfx, blip(660+120*k,0.12), W(3,'3')+0.25*k, 0.15)
add(sfx, chime(), W(3,'1029'), 0.22); add(sfx, bell(), W(3,'kilometre'), 0.16)
add(sfx, blip(700), W(4,'divide'), 0.16); add(sfx, chime(), W(4,'kilometres'), 0.2); add(sfx, boom(0.8), W(4,'6'), 0.2)
add(sfx, blip(1126, 0.2), W(5, 'grade'), 0.16); add(sfx, bell(1318.5), W(5, 'follow'), 0.22); add(sfx, boom(), W(5,'happy'), 0.3); crackle(W(5,'happy')+0.15, 40, 1.0)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.015, 0.3, 0.8); duck = np.convolve(duck, np.ones(int(0.2 * SR)) / (0.2 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
