#!/usr/bin/env python3
"""Turn episodes/<id>/episode.json + its audio into frames.json + mix.wav.

Usage: python3 engine/build.py episodes/<id>
Timing is automatic: each line starts after the previous one (gap), each beat
is one shot. Subtitles are split by sentence and placed on the voiced parts of
the clip. Mouths follow the audio loudness.
"""
import json, math, os, subprocess, sys, re
import numpy as np

FPS, SR = 30, 44100
EP = sys.argv[1].rstrip('/')
E = json.load(open(f'{EP}/episode.json'))
OUT = f'{EP}/out'; os.makedirs(OUT, exist_ok=True)
GAP_LINE, GAP_BEAT, PRE = E.get('gap_line', 0.25), E.get('gap_beat', 0.35), 0.15
CLS = {'w': 'sw', 'wo': 'sw', 's': 'ss', 'd': 'sd', 'p': 'sp'}

# Fail fast if a shot asks for an app screenshot that is not in engine/web
# (otherwise the renderer waits for a 404 image and hangs).
_WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web')
for _i, _b in enumerate(E['beats']):
    _a = _b.get('app')
    if isinstance(_a, str) and _a != 'accueil' and not os.path.exists(f'{_WEB}/app-{_a}.png'):
        sys.exit(f"plan {_i + 1} : capture manquante engine/web/app-{_a}.png — demander une vraie capture à Roméo")


def load(line):
    f = f"{EP}/audio/{line['audio']}"
    af = ["highpass=f=350,lowpass=f=3200,acompressor=threshold=-20dB:ratio=4,volume=1.4"] if line['who'] == 'p' else ['anull']
    if 'trim' in line:  # keep only [a, b] seconds of the take
        a, b = line['trim']; af.insert(0, f"atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={max(0, b - a - 0.12)}:d=0.12")
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', ','.join(af), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def voiced(x, thr_db=-40, min_sil=0.18):
    """Speech segments [(t0,t1)] from a mono clip."""
    hop = SR // 100; n = len(x) // hop
    db = np.array([20 * math.log10(math.sqrt(float(np.mean(x[i * hop:(i + 1) * hop] ** 2)) + 1e-12)) for i in range(n)])
    on = db > thr_db; segs = []; i = 0
    while i < n:
        if on[i]:
            j = i
            while j < n and (on[j] or (j + int(min_sil * 100) < n and on[j:j + int(min_sil * 100)].any())): j += 1
            segs.append((i / 100, j / 100)); i = j
        else: i += 1
    return segs or [(0, len(x) / SR)]


def chunks(text, segs):
    """Split text into sentences and spread them over the voiced time by length."""
    parts = [p.strip() for p in re.findall(r'[.?!:…]*[^.?!:…]+(?:[.?!:…]+(?:[\s\u00a0\u202f]*»)?)?', text) if p.strip()]
    if not parts: return []
    total = sum(b - a for a, b in segs); L = sum(len(p) for p in parts); out = []; acc = 0
    def at(frac):  # voiced-time fraction -> clip time
        t = frac * total
        for a, b in segs:
            if t <= b - a: return a + t
            t -= b - a
        return segs[-1][1]
    for p in parts:
        a = at(acc / L); acc += len(p); b = at(acc / L); out.append((a, b, p))
    # merge very short pieces with the next one
    merged = []
    for c in out:
        if merged and (merged[-1][1] - merged[-1][0] < 0.7 or len(merged[-1][2]) < 10) and len(merged[-1][2]) + len(c[2]) < 42:
            merged[-1] = (merged[-1][0], c[1], merged[-1][2] + ' ' + c[2])
        else: merged.append(c)
    return merged


# ---------- LECONS.md checks (warnings, the render still runs) ----------
def warn(m): print('ATTENTION :', m)
for b in E['beats']:
    if b.get('title') and len(re.sub(r'<[^>]+>', '', b['title'])) > 40: warn(f"titre trop long ({b['title']!r}) : 40 signes au plus")
_long = sum(len(l['text'].split()) for b in E['beats'] for l in b['lines']) > 110   # ~50 s and more: a real story
if not _long and len(set([E.get('animal', 'chien')] + E.get('animaux', []) + [b['animal'] for b in E['beats'] if b.get('animal')])) > 1:
    warn("plus d'un animal dans la vidéo : un seul animal pour une vidéo de 30 s")
_sc = [b.get('scene', 'salon') for b in E['beats']]
if not _long and len(set(_sc)) > 2: warn(f"{len(set(_sc))} lieux ({', '.join(dict.fromkeys(_sc))}) : ne changer de lieu que si l'histoire le demande")

# ---------- timeline ----------
t = 0.35; placed = []; beats = []
for bi, beat in enumerate(E['beats']):
    b0 = 0 if bi == 0 else max(0, t - PRE)
    for li, line in enumerate(beat['lines']):
        x = load(line); dur = len(x) / SR
        placed.append(dict(line, start=t, x=x, dur=dur, beat=bi))
        t += dur + (GAP_LINE if li < len(beat['lines']) - 1 else 0)
    t += beat.get('hold', 0)
    beats.append(dict(beat, t0=b0, t1=t + GAP_BEAT - PRE))
    t += GAP_BEAT
END0 = t; TOTAL = END0 + E.get('end_secs', 2.4)
beats[-1]['t1'] = TOTAL
N = int(TOTAL * FPS)

mix = np.zeros(int(TOTAL * SR) + SR, np.float32)
env = {'w': np.zeros(N), 's': np.zeros(N), 'd': np.zeros(N)}
subs = [None] * N; dings = []
for L_ in placed:
    i0 = int(L_['start'] * SR); x = L_['x']; mix[i0:i0 + len(x)] += x
    spk = L_['who']
    if spk in env:
        hop = SR // FPS
        for k in range(int(L_['dur'] * FPS)):
            seg = x[k * hop:(k + 1) * hop]
            if not len(seg): break
            db = 20 * math.log10(math.sqrt(float(np.mean(seg ** 2))) + 1e-9)
            f = int(L_['start'] * FPS) + k
            if f < N: env[spk][f] = min(1, max(0, (db + 42) / 24))
    pre = "<i>(au téléphone)</i> " if spk == 'p' else ""
    for a, b, txt in chunks(L_['text'], voiced(x)):
        txt = txt.replace('« ', '«\u00a0').replace(' »', '\u00a0»').replace(' ?', '\u00a0?').replace(' !', '\u00a0!').replace(' :', '\u00a0:')  # French spacing never breaks a line
        for f in range(int((L_['start'] + a) * FPS), int((L_['start'] + b) * FPS) + 4):
            if 0 <= f < N: subs[f] = f"<span class='{CLS[spk]}'>{pre}{txt}</span>"
    if L_.get('ding'): dings.append(L_['start'] + L_['ding'])
for k in env:  # fast attack, slow release
    e = env[k]; p = 0
    for i, v in enumerate(e): p = v if v > p else p * 0.55 + v * 0.45; e[i] = p
for td in dings:
    n = int(0.9 * SR); tt = np.arange(n) / SR
    d = (np.sin(2 * np.pi * 1318 * tt) * 0.6 + np.sin(2 * np.pi * 1975 * tt) * 0.3) * np.exp(-tt * 6) * 0.25
    i0 = int(td * SR); mix[i0:i0 + n] += d
mix = mix[:int(TOTAL * SR)]; mix /= max(1e-6, np.abs(mix).max()) / 0.89
mix.astype(np.float32).tofile(f'{OUT}/mix.f32')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', f'{OUT}/mix.f32', f'{OUT}/mix.wav'], check=True)
os.remove(f'{OUT}/mix.f32')

# ---------- frames ----------
FACES = {  # starting expressions per mood
    'worried': dict(wWorry=0.5, wLook=[0.3, -1], wTilt=0.3),
    'phone': dict(wWorry=0.35, wLook=[0.6, 0], phone=True, wTurn=-0.05),
    'calm': dict(wWorry=0.0, wLook=[0.6, -0.3]),
    'deadpan': dict(dOpen=0.75, dLook=[0, 0]),
    'smug': dict(dLook=[0, 0], dTurn=-0.1),
    'sad': dict(dOpen=0.6, dTilt=0.12, dRoll=0.18),
}
def blink(t, off): return 0.1 if (t + off) % 3.7 < 0.12 else 1.0
frames = []
for i in range(N):
    t = i / FPS
    bt = next(b for b in beats if t < b['t1'] or b is beats[-1])
    u = (t - bt['t0']) / max(0.01, bt['t1'] - bt['t0'])
    P = {'t': round(t, 3), 'shot': bt['shot'], 'day': bool(bt.get('day')), 'scene': bt.get('scene', 'salon'), 'animal': bt.get('animal', E.get('animal', 'chien')), 'animaux': E.get('animaux', []), 'perso': bt.get('perso', 'elle'), 'papiers': bool(bt.get('papiers')),
         'om': round(float(max(env['w'][i], env['s'][i])), 3), 'dm': round(float(env['d'][i]), 3),
         'wOpen': blink(t, 0.4), 'wWorry': 0.45, 'wLook': [0.2, -0.6],
         'wTilt': 0.12 + 0.03 * math.sin(t * 1.3) + env['w'][i] * 0.03, 'wTurn': 0.05 * math.sin(t * 0.7), 'wRoll': 0.05 + 0.03 * math.sin(t * 0.9),
         'dOpen': min(blink(t, 1.9), 0.8), 'dLook': [0, 0],
         'dTilt': 0.02 * math.sin(t * 1.1) + env['d'][i] * 0.04, 'dTurn': -0.25 + 0.04 * math.sin(t * 0.6), 'dRoll': 0.08}
    for m in bt.get('mood', '').split(','):
        P.update(FACES.get(m.strip(), {}))
    # per-line face overrides while that line (and after it, in the beat) plays
    for L_ in placed:
        if L_['beat'] == beats.index(bt) and t >= L_['start'] and L_.get('face'):
            P.update(L_['face'])
    z0, z1 = bt.get('zoom', [0, 0]); P['zoom'] = round(z0 + (z1 - z0) * min(1, u), 4)
    if bt.get('title'): P['title'] = bt['title']
    if bt.get('app'):
        P['app'] = bt['app'] if isinstance(bt['app'], str) else True
        if P['app'] == 'poids':  # the real weight curve draws itself from left to right
            k = min(1.0, max(0.0, (u - 0.08) / 0.5)); P['curve'] = round(k * k * (3 - 2 * k), 4)
        td = next((d for d in dings if bt['t0'] <= d < bt['t1']), None)
        if td is not None:
            w = t - td
            P['chk'] = 0 if w < 0 else (round(min(1.25, w / 0.15 * 1.25), 3) if w < 0.15 else round(max(1.0, 1.25 - (w - 0.15) / 0.15 * 0.25), 3))
    if t >= END0: P['end'] = E['end']
    elif subs[i]: P['sub'] = subs[i]
    frames.append(P)
json.dump(frames, open(f'{OUT}/frames.json', 'w'))
json.dump({'frames': N, 'seconds': round(TOTAL, 2), 'beats': [[b['shot'], round(b['t0'], 2), round(b['t1'], 2)] for b in beats]},
          open(f'{OUT}/timeline.json', 'w'), indent=1)
print(f'{N} frames, {TOTAL:.1f} s ->', OUT)
