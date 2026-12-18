import json, wave, re, numpy as np
SR = 48000
tl = json.load(open('work/tl.json')); T = tl['total']; N = int(T * SR)
rng = np.random.default_rng(7)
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
def rms(x):
    v = x[np.abs(x) > 0.02 * np.abs(x).max()]; return np.sqrt(np.mean(v ** 2))
voice = np.zeros(N)
parts = []
for fn, t in tl['place']:
    a = rd(fn)
    if 'clip' in fn:
        # gentle high-pass for room rumble + short fades
        a = a - np.convolve(a, np.ones(240) / 240, 'same'); a *= env(len(a), 0.02, 0.06)
    parts.append((a, t))
ref = np.median([rms(a) for a, t in parts if 'vo' in '']) if False else None
target = 0.12
for a, t in parts: add(voice, a * (target / rms(a)), t)
voice = np.tanh(voice * 1.2) / 1.2
# music: warm hopeful loop C G Am F, 90 bpm
bed = np.zeros(N); bar = 60 / 90 * 4
ch = [[130.81, 196, 261.63, 329.63], [98, 196, 246.94, 293.66], [110, 164.81, 220, 261.63], [87.31, 174.61, 220, 261.63]]
def pad(fs, d):
    t = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * t) * (1 if i == 0 else 0.5) for i, f in enumerate(fs)) * env(len(t), 0.7, 1.0)
t = 0; k = 0
while t < T: add(bed, pad(ch[k % 4], bar + 1.0), t, 0.045); t += bar; k += 1
def pluck(f, d=0.5):
    t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)
arp = [[523.25, 659.25, 783.99, 659.25], [493.88, 587.33, 783.99, 587.33], [440, 523.25, 659.25, 523.25], [440, 523.25, 698.46, 523.25]]
step = 60 / 90 / 2; i = 0; t = 0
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
S = tl['scenes']
norm = lambda w: re.sub(r"[^a-z0-9'%]", '', w.lower())
def W(si, w, n=1):
    c = 0
    for x, tt in zip(S[si]['words'], S[si]['w']):
        if norm(x) == w:
            c += 1
            if c == n: return S[si]['t0'] + tt
    raise KeyError(w)
for s_ in S[1:]: add(sfx, whoosh(), s_['t0'] - 0.2, 0.16)
add(sfx, thump(), W(0, 'only') + 0.3, 0.35)
add(sfx, chime(), W(2, 'hope'), 0.22)
add(sfx, blip(990, 0.15), S[3]['t0'] + 0.3, 0.15)
add(sfx, thump(), W(3, 'most'), 0.3)
add(sfx, blip(1320, 0.2), W(3, 'start'), 0.18)
add(sfx, chime(), W(4, 'follow'), 0.26)
ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / (0.05 * SR), 'same')
duck = np.where(ve > 0.01, 0.28, 0.8); duck = np.convolve(duck, np.ones(int(0.25 * SR)) / (0.25 * SR), 'same')
fade = np.ones(N); e = int((T - 1.2) * SR); fade[e:] = np.linspace(1, 0, N - e)
fin = env(N, 0.0, 0)  # music starts at once
mix = np.tanh((voice + bed * duck * fade + sfx * fade) * 0.9) * 0.95
st = np.stack([mix, mix], 1)
with wave.open('work/mix_raw.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype(np.int16).tobytes())
print('audio', round(T, 2))
