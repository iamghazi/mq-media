# Build smooth one-piece human bodies (male, female) as a signed distance field around the
# Xbot skeleton (bind pose, metres), mesh them with marching cubes, and give each vertex
# skin weights (nearest bones) and a body-region label for painting clothes in the page.
import json, sys, numpy as np
from skimage import measure

J = json.load(open('work/joints.json'))['bones']
def P(n): return np.array(J['mixamorig' + n][1:])
def I(n): return J['mixamorig' + n][0]

def ell(p, c, r):            # approx ellipsoid distance
    q = (p - c) / r
    k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / r, axis=-1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)
def rcone(p, a, b, ra, rb):  # tapered capsule
    ba = b - a; pa = p - a
    h = np.clip((pa @ ba) / (ba @ ba), 0, 1)
    return np.linalg.norm(pa - h[..., None] * ba, axis=-1) - (ra + (rb - ra) * h)
def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)

def body(p, sex):
    M = sex == 'm'
    d = ell(p, np.array([0, 1.675, .012]), np.array([.083, .108, .098]))                      # cranium
    d = smin(d, ell(p, np.array([0, 1.618, .03]), np.array([.066 if M else .058, .062, .075])), .03)  # jaw
    d = smin(d, ell(p, np.array([0, 1.652, .102]), np.array([.013, .022, .016])), .012)        # nose
    for s in (-1, 1):
        d = smin(d, ell(p, np.array([s * .084, 1.658, .005]), np.array([.012, .024, .017])), .008)  # ears
    if M:  # short hair volume
        d = smin(d, ell(p, np.array([0, 1.705, -.004]), np.array([.088, .088, .1])), .012)
    else:  # hair + bun
        d = smin(d, ell(p, np.array([0, 1.69, -.012]), np.array([.089, .1, .104])), .012)
        d = smin(d, ell(p, np.array([0, 1.70, -.112]), np.array([.05, .048, .045])), .02)
    d = smin(d, rcone(p, np.array([0, 1.48, -.02]), np.array([0, 1.61, -.004]), .058 if M else .05, .05 if M else .044), .03)  # neck
    if M:
        t = ell(p, np.array([0, 1.36, .0]), np.array([.168, .135, .112]))                    # chest
        t = smin(t, ell(p, np.array([0, 1.42, -.025]), np.array([.2, .065, .095])), .05)     # shoulders
        t = smin(t, ell(p, np.array([0, 1.2, .012]), np.array([.142, .13, .102])), .06)      # belly
        t = smin(t, ell(p, np.array([0, 1.03, .0]), np.array([.158, .11, .108])), .06)       # pelvis
    else:
        t = ell(p, np.array([0, 1.36, -.005]), np.array([.142, .125, .1]))
        t = smin(t, ell(p, np.array([0, 1.415, -.025]), np.array([.168, .06, .085])), .05)
        for s in (-1, 1):
            t = smin(t, ell(p, np.array([s * .056, 1.335, .07]), np.array([.06, .058, .052])), .03)  # bust
        t = smin(t, ell(p, np.array([0, 1.2, .008]), np.array([.118, .12, .09])), .06)       # waist
        t = smin(t, ell(p, np.array([0, 1.02, -.005]), np.array([.178, .12, .118])), .07)    # hips
    d = smin(d, t, .04)
    ar = (.05, .041, .039, .029) if M else (.043, .036, .033, .025)
    lr = (.087, .06, .057, .041) if M else (.092, .058, .053, .038)
    for side, s in (('Left', 1), ('Right', -1)):
        a, f, h = P(side + 'Arm'), P(side + 'ForeArm'), P(side + 'Hand')
        sh = P(side + 'Shoulder')
        d = smin(d, rcone(p, sh + np.array([s * .04, -.005, 0]), a, .055 if M else .047, ar[0]), .03)
        d = smin(d, rcone(p, a, f, ar[0], ar[1]), .02)
        d = smin(d, rcone(p, f, h, ar[2], ar[3]), .02)
        d = smin(d, ell(p, h + np.array([s * .075, -.006, .004]), np.array([.072, .019, .043])), .02)  # hand
        d = smin(d, rcone(p, h + np.array([s * .01, -.004, .042]), h + np.array([s * .045, -.012, .07]), .014, .011), .012)  # thumb
        u, l, ft, tb = P(side + 'UpLeg'), P(side + 'Leg'), P(side + 'Foot'), P(side + 'ToeBase')
        d = smin(d, rcone(p, u + np.array([0, .03, 0]), l, lr[0], lr[1]), .03)
        d = smin(d, rcone(p, l, ft, lr[2], lr[3]), .02)
        d = smin(d, ell(p, np.array([ft[0], .045, .055]), np.array([.048, .045, .125])), .03)  # foot
    return d

SEG = [('Hips', 'Spine', 'Hips'), ('Spine', 'Spine1', 'Spine'), ('Spine1', 'Spine2', 'Spine1'), ('Spine2', 'Neck', 'Spine2'),
       ('Neck', 'Head', 'Neck'), ('Head', 'HeadTop_End', 'Head')]
for s in ('Left', 'Right'):
    SEG += [(s + 'Shoulder', s + 'Arm', s + 'Shoulder'), (s + 'Arm', s + 'ForeArm', s + 'Arm'), (s + 'ForeArm', s + 'Hand', s + 'ForeArm'),
            (s + 'Hand', s + 'HandMiddle4', s + 'Hand'), (s + 'UpLeg', s + 'Leg', s + 'UpLeg'), (s + 'Leg', s + 'Foot', s + 'Leg'),
            (s + 'Foot', s + 'ToeBase', s + 'Foot'), (s + 'ToeBase', s + 'Toe_End', s + 'ToeBase')]
REG = ['face', 'hair', 'neck', 'torso', 'upperarm', 'forearm', 'hand', 'pelvis', 'thigh', 'shin', 'foot']

def build(sex):
    h = .0075
    xs = np.arange(-1.0, 1.0, h); ys = np.arange(-.03, 1.85, h); zs = np.arange(-.22, .28, h)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing='ij'); pts = np.stack([X, Y, Z], -1)
    D = body(pts.reshape(-1, 3), sex).reshape(X.shape)
    v, f, n, _ = measure.marching_cubes(D, 0, spacing=(h, h, h))
    v += np.array([xs[0], ys[0], zs[0]]); f = f[:, ::-1]
    # normals from the field gradient
    e = 1e-3
    gx = body(v + [e, 0, 0], sex) - body(v - [e, 0, 0], sex); gy = body(v + [0, e, 0], sex) - body(v - [0, e, 0], sex); gz = body(v + [0, 0, e], sex) - body(v - [0, 0, e], sex)
    nrm = np.stack([gx, gy, gz], -1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
    # skin weights
    ds = []; bi = []
    for a, b, bone in SEG:
        A, B = P(a), P(b); ba = B - A; pa = v - A
        t = np.clip((pa @ ba) / max(ba @ ba, 1e-9), 0, 1)
        ds.append(np.linalg.norm(pa - t[:, None] * ba, axis=1)); bi.append(I(bone))
    ds = np.stack(ds, 1); bi = np.array(bi)
    order = np.argsort(ds, 1)[:, :4]; dd = np.take_along_axis(ds, order, 1)
    w = 1 / (dd + .01) ** 5; w /= w.sum(1, keepdims=True)
    # head stays rigid: anything above the neck top belongs to Head
    head = v[:, 1] > 1.6
    sidx = bi[order]; sidx[head] = I('Head'); w[head] = [1, 0, 0, 0]
    # regions
    x, y, z = v[:, 0], v[:, 1], v[:, 2]; ax = np.abs(x)
    reg = np.full(len(v), REG.index('torso'))
    reg[(y < 1.03) & (ax < .3)] = REG.index('pelvis')
    reg[(y < .93) & (ax < .3)] = REG.index('thigh')
    reg[(y < .55)] = REG.index('shin')
    reg[(y < .11)] = REG.index('foot')
    reg[(ax > .24) & (y > 1.25)] = REG.index('upperarm')
    reg[(ax > .43) & (y > 1.25)] = REG.index('forearm')
    reg[(ax > .705) & (y > 1.25)] = REG.index('hand')
    reg[(y > 1.49) & (ax < .2)] = REG.index('neck')
    reg[(y > 1.575) & (ax < .2)] = REG.index('face')
    if sex == 'm':
        hair = y > 1.662 + .052 * np.clip(z / .07, -1, 1) - .012 * np.clip((ax - .04) / .04, 0, 1) * (z > 0)   # smooth hairline, front high, back low
    else:
        hair = y > 1.648 + .062 * np.clip(z / .08, -1, 1) - .03 * np.clip((ax - .04) / .04, 0, 1) * np.clip(1 - z / .09, 0, 1)   # smooth hairline, longer at back and sides
    reg[hair & (y > 1.575) & (ax < .2)] = REG.index('hair')
    f = f[:, ::-1]   # marching cubes winds faces inward: flip so the outside faces out
    tri = v[f]; vol = np.einsum('ij,ij->i', tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6
    if vol < 0: f = f[:, ::-1]
    cen = v.mean(0); 
    if (np.einsum('ij,ij->i', nrm, v - cen) < 0).mean() > .5: nrm = -nrm
    out = {'pos': np.round(v, 4).ravel().tolist(), 'nor': np.round(nrm, 3).ravel().tolist(), 'idx': f.ravel().tolist(),
           'si': sidx.ravel().tolist(), 'sw': np.round(w, 3).ravel().tolist(), 'reg': reg.tolist(), 'regs': REG}
    json.dump(out, open(f'work/body-{sex}.json', 'w'), separators=(',', ':'))
    print(sex, 'verts', len(v), 'tris', len(f))

for s in sys.argv[1:] or ['m', 'f']:
    build(s)
