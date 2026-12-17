"""Original score for the FlamesChallenge opening, version C.
128 BPM, cues locked to the intense (B) timeline. All material written here; instruments from the
General MIDI soundfont on this machine plus drums and bass synthesised in code. No third-party music."""
import numpy as np, fluidsynth, subprocess, sys

SR = 44100
BT = 60 / 128; BAR = 4 * BT
B = lambda bar, beat=0: (bar - 1) * BAR + beat * BT
LEN = 43.4
N = int(LEN * SR)
rng = np.random.default_rng(7)

# ---------------- soundfont parts ----------------
ev = []  # (t, chan, note, vel, dur)
def note(t, ch, n, v, d): ev.append((t, ch, n, v, d))
def chord(t, ch, ns, v, d):
    for n in ns: note(t, ch, n, v, d)

D2, F2, A2, Bb1, C2 = 38, 41, 45, 34, 36
Dm = [50, 53, 57, 62]; Bb = [46, 50, 53, 58]; C = [48, 52, 55, 60]; F = [53, 57, 60, 65]
Dmaj = [50, 54, 57, 62]; Gm = [55, 58, 62, 67]; A = [45, 49, 52, 57]
BR, TP, ST, TI, HN, CH = 0, 1, 2, 3, 4, 5   # brass section, trumpet, strings, timpani, horns, choir

# Bar 1: entries trade on every beat — brass stab + timpani each beat
for i, c in enumerate([Dm, Dm, Bb, C]):
    chord(B(1, i), BR, c, 118, .22); note(B(1, i), TI, 38, 120, .4)
# Bar 2: "One challenge" (beat 1) and the challenge name (beat 3)
chord(B(2, 0), BR, Dm, 122, .5); chord(B(2, 2), BR, Bb + [65], 124, .5)
note(B(2, 0), TI, 38, 125, .6); note(B(2, 2), TI, 34, 125, .6)
for k in range(4): note(B(2, 3) + k * BT / 4, TI, 38, 70 + k * 15, .1)   # timpani roll into the logo
# Bar 3 beat 1: logo strike — full brass + horns + choir
chord(B(3), BR, [38] + Dm + [69], 127, 1.4); chord(B(3), HN, [50, 57, 62], 120, 1.6); chord(B(3), CH, [62, 65, 69], 100, 1.8)
note(B(3), TI, 38, 127, 1.2)
# Bars 3-5 under Ash's line 1: low strings pad, horn swells
for bar, c in [(4, Dm), (5, Bb)]:
    chord(B(bar), ST, [x - 12 for x in c], 70, BAR); chord(B(bar), HN, c[1:3], 62, BAR)
chord(B(3, 2), ST, [38, 50, 57], 70, BAR * .5 + BT * 2)
# Bars 6-7: categories, one word per beat — a stab per beat, rising line on top
top = [62, 64, 65, 67, 69, 70, 72, 74]
for i in range(1, 8):
    base = Dm if i < 4 else (Bb if i < 6 else C)
    chord(B(6, i), BR, base, 112 + i, .2); note(B(6, i), TP, top[i] + 12 - 12, 100 + i * 3, .2)
# Bars 8-9: the contest — driving strings ostinato + brass on 1 and 3
for bar in (8, 9):
    for s in range(8):
        note(B(bar, s * .5), ST, [62, 62, 65, 62, 69, 62, 65, 64][s], 92, BT * .45)
    chord(B(bar, 0), BR, Dm if bar == 8 else Gm, 110, .45); chord(B(bar, 2), BR, Bb if bar == 8 else A, 112, .45)
# Bars 10-11: side by side — pulse continues, thinning out; music stops at bar 11 beat 1 (just before "Who decides?")
for s in range(4):
    note(B(10, s), ST, 50, 85 - s * 6, BT * .6); note(B(10, s), TI, 38, 90 - s * 10, .3)
chord(B(11), ST, [38, 45, 50], 60, .4)
# 19.3–22.5 silence ("Who decides?" asked into it). "Unless…" (23.9): low strings creep in
chord(23.9, ST, [38, 45], 45, B(15) - 23.9 - .05)
chord(24.9, HN, [50, 53], 55, B(15) - 24.9 - .05)
for k in range(8): note(B(14, 2) + k * BT / 4, TI, 38, 55 + k * 9, .08)  # roll into "Win."
# "YOU" (22.97) and "DO." (23.44) slam on screen: two stingers, the second bigger
YT, DT = 22.97, 23.44
chord(YT, BR, [26, 38, 45], 124, .42); note(YT, TI, 38, 127, .45); chord(YT, HN, [50, 57], 110, .45)
chord(DT, BR, [38, 50, 53, 57, 62, 69], 127, .45); chord(DT, CH, [62, 65, 69], 112, .5); note(DT, TI, 38, 127, .6); chord(DT, HN, [50, 57, 62], 120, .5)
# Bar 15: "Win." — the hit. Bars 15-19: the rise, a heroic trumpet line over brass and strings
chord(B(15), BR, [38] + Dm + [69], 127, .9); chord(B(15), CH, [62, 65, 69], 105, 1.6); note(B(15), TI, 38, 127, 1.0)
prog = [(15, Dm), (16, Bb), (17, F), (18, C), (19, Dmaj)]
for bar, c in prog:
    chord(B(bar, 0 if bar > 15 else 2), ST, [x - 12 for x in c] + c, 88, BAR - (0 if bar > 15 else 2 * BT))
    chord(B(bar, 0 if bar > 15 else 2), HN, c[:3], 80, BAR - (0 if bar > 15 else 2 * BT))
    if bar > 15: chord(B(bar), BR, c, 112, .35); chord(B(bar, 2), BR, c, 104, .3)
mel = [(15, 2, 62, 1), (15, 3, 69, 1),
       (16, 0, 70, 1.5), (16, 1.5, 69, .5), (16, 2, 65, 1), (16, 3, 62, 1),
       (17, 0, 72, 1.5), (17, 1.5, 69, .5), (17, 2, 77, 2),
       (18, 0, 76, 1), (18, 1, 74, .5), (18, 1.5, 72, .5), (18, 2, 74, 1), (18, 3, 76, 1),
       (19, 0, 78, 2), (19, 2, 81, 2)]
for bar, beat, n, d in mel:
    note(B(bar, beat), TP, n, 112, d * BT * .95)
note(B(17), TI, 41, 120, .6); note(B(19), TI, 38, 127, .8); chord(B(19), CH, [66, 69, 74], 100, BAR)
# Bar 20: invitation — strip back to a building pulse, horns hold, then lift
chord(B(20), HN, [50, 54, 57], 85, BAR); chord(B(20), ST, [38, 50], 80, BAR)
for k in range(16): note(B(20) + k * BT / 4, ST, 62 + (k // 4) * 2, 60 + k * 4, BT / 4 * .8)
# Bar 21: the two biggest hits — "Pick the best." (beat 1) and "Or be the best." (beat 3)
for t, c, v in [(B(21), [34, 46, 50, 53, 58, 62], 127), (B(21, 2), [36, 48, 52, 55, 60, 64], 127)]:
    chord(t, BR, c, v, BT * 1.8); chord(t, HN, c[2:5], 120, BT * 1.8); chord(t, CH, [x + 12 for x in c[3:]], 110, BT * 1.9)
    note(t, TI, c[0] + 4, 127, .9)
# Bar 22: Ash's silent look — a held D major under it, then the final hit
chord(B(22), ST, [50, 54, 57, 62, 66], 78, B(22, 3) - B(22))
chord(B(22), HN, [50, 57], 70, B(22, 3) - B(22))
for k in range(6): note(B(22, 1.5) + k * BT / 4, TI, 38, 70 + k * 10, .08)
chord(B(22, 3), BR, [38, 50, 54, 57, 62, 66, 69, 74], 127, 2.2); chord(B(22, 3), CH, [62, 66, 69, 74], 115, 2.6)
note(B(22, 3), TI, 38, 127, 2.0); chord(B(22, 3), ST, [38, 50, 62, 74], 110, 2.6)

PROG = {BR: 61, TP: 56, ST: 48, TI: 47, HN: 60, CH: 52}
PAN = {BR: 0.45, TP: 0.55, ST: 0.35, TI: 0.5, HN: 0.62, CH: 0.5}
GAIN = {BR: 1.0, TP: 0.9, ST: 0.8, TI: 1.0, HN: 0.7, CH: 0.45}

def render_sf(ch):
    fs = fluidsynth.Synth(samplerate=float(SR), gain=0.6)
    sid = fs.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2'); fs.program_select(0, sid, 0, PROG[ch])
    fs.set_reverb(0.7, 0.4, 0.8, 0.5) if hasattr(fs, 'set_reverb') else None
    acts = []
    for t, c, n, v, d in ev:
        if c == ch: acts += [(t, 1, n, v), (t + d, 0, n, 0)]
    acts.sort(key=lambda a: (a[0], a[1]))
    out = []; cur = 0
    for t, on, n, v in acts:
        s = int(t * SR)
        if s > cur: out.append(np.array(fs.get_samples(s - cur), dtype=np.float32)); cur = s
        fs.noteon(0, n, v) if on else fs.noteoff(0, n)
    out.append(np.array(fs.get_samples(N - cur), dtype=np.float32))
    a = np.concatenate(out).reshape(-1, 2)[:N] / 32768.0
    fs.delete(); return a

mix = np.zeros((N, 2), np.float32)
for ch in PROG:
    a = render_sf(ch); m = a.mean(1)
    mix[:, 0] += m * GAIN[ch] * (1 - PAN[ch]) * 2; mix[:, 1] += m * GAIN[ch] * PAN[ch] * 2

# ---------------- synthesised drums, bass, risers, impacts ----------------
t_ = np.arange(N) / SR
dr = np.zeros(N, np.float32); bass = np.zeros(N, np.float32); fx = np.zeros((N, 2), np.float32)
def add(buf, t, x, g=1.0):
    s = int(t * SR); e = min(N, s + len(x))
    if s < N: buf[s:e] += (x[:e - s] * g).astype(np.float32)
def env(n, a, d): x = np.arange(n) / SR; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)
def kick(g=1.0):
    n = int(.45 * SR); x = np.arange(n) / SR; f = 45 + 110 * np.exp(-x * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7) * g
def snare(g=1.0):
    n = int(.3 * SR); x = np.arange(n) / SR
    return (rng.normal(0, 1, n) * np.exp(-x * 16) * .7 + np.sin(2 * np.pi * 185 * x) * np.exp(-x * 22) * .6) * g
def hat(g=1.0, open_=False):
    n = int((.25 if open_ else .06) * SR); x = np.arange(n) / SR
    h = np.diff(rng.normal(0, 1, n + 1)); return h * np.exp(-x * (10 if open_ else 70)) * .35 * g
def tom(f, g=1.0):
    n = int(.4 * SR); x = np.arange(n) / SR; fr = f * (1 + .6 * np.exp(-x * 20))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-x * 8) * g
def impact(g=1.0, L=2.5):
    n = int(L * SR); x = np.arange(n) / SR; f = 30 + 70 * np.exp(-x * 6)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 1.6)
    nz = rng.normal(0, 1, n); nz = np.convolve(nz, np.ones(30) / 30, 'same') * np.exp(-x * 3.5)
    return (boom * 1.1 + nz * .6) * g
def crash(g=1.0, L=2.2):
    n = int(L * SR); x = np.arange(n) / SR; c = np.diff(rng.normal(0, 1, n + 1))
    return c * np.exp(-x * 1.9) * .32 * g
def riser(L, g=1.0):
    n = int(L * SR); x = np.arange(n) / SR; nz = rng.normal(0, 1, n); out = np.zeros(n)
    k = 64
    for i in range(0, n, k):
        w = max(2, int(60 * (1 - i / n)) + 2); seg = nz[max(0, i - w):i + k]
        out[i:i + k] = np.convolve(seg, np.ones(w) / w, 'same')[-min(k, n - i):]
    return out * (x / L) ** 2 * g

def groove(b0, b1, kick_every=1, snare_on=(1, 3), hats=16, g=1.0, toms=False):
    beat = b0
    while beat < b1 - 1e-6:
        bt = B(1, beat)
        if (beat % kick_every) < 1e-6: add(dr, bt, kick(1.0 * g))
        if int(round(beat)) % 4 in snare_on and abs(beat - round(beat)) < 1e-6: add(dr, bt, snare(.75 * g))
        beat += 1
    step = 4 / hats
    k = 0; beat = b0
    while beat < b1 - 1e-6:
        add(dr, B(1, beat), hat((.55 if k % 2 else .9) * g)); beat += step; k += 1

# bar 1: tom on every beat with the stabs
for i in range(4): add(dr, B(1, i), tom(110 - i * 12, 1.0)); add(dr, B(1, i), kick(.9))
add(dr, B(2), kick(1)); add(dr, B(2, 2), kick(1)); add(dr, B(2), crash(.6)); add(fx, B(2, 1), np.stack([riser(B(3) - B(2, 1), .5)] * 2, 1))
for k in range(8): add(dr, B(2, 2) + k * BT / 4, snare(.25 + k * .07))
add(fx, B(3), np.stack([impact(1.0)] * 2, 1)); add(dr, B(3), crash(1.0))
# bars 3-5: under line 1, a heartbeat kick and soft hats
groove(2 * 4 + 1, 5 * 4, kick_every=2, snare_on=(), hats=8, g=.55)
add(fx, B(5, 2), np.stack([riser(B(6) - B(5, 2), .6)] * 2, 1))
# bars 6-9: full drive
add(dr, B(6), crash(.8)); groove(5 * 4, 9 * 4, snare_on=(1, 3), hats=16, g=.95)
for k in range(8): add(dr, B(9, 2) + k * BT / 4, snare(.25 + k * .08))
add(dr, B(10), crash(.7)); groove(9 * 4, 10 * 4, snare_on=(), hats=8, g=.6)
# stop at bar 11. silence. a faint heartbeat under "Unless…"
for t in (24.0, 24.94, 25.4): add(dr, t, kick(.18))
add(fx, YT, np.stack([impact(1.3, 1.0)] * 2, 1)); add(dr, YT, kick(1.3)); add(dr, YT, tom(75, 1.1))
add(fx, DT, np.stack([impact(1.8, 1.4)] * 2, 1)); add(dr, DT, kick(1.6)); add(dr, DT, crash(1.3, 1.6))
add(fx, YT - .9, np.stack([riser(.9, .35)] * 2, 1))
add(fx, 24.4, np.stack([riser(B(15) - 24.4, .7)] * 2, 1))
# bar 15: "Win." impact, then the rise
add(fx, B(15), np.stack([impact(1.1)] * 2, 1)); add(dr, B(15), crash(1.0))
groove(14 * 4 + 1, 19 * 4, snare_on=(1, 3), hats=16, g=.8)
for b in (17, 19): add(dr, B(b), crash(.8))
for k in range(4): add(dr, B(18, 3) + k * BT / 4, tom(140 - k * 15, .8))
# bar 20: invitation — kicks on every beat, snare roll building, riser
for i in range(4): add(dr, B(20, i), kick(.9))
for k in range(16): add(dr, B(20) + k * BT / 4, snare(.15 + k * .045))
add(fx, B(20), np.stack([riser(BAR, .9)] * 2, 1))
# bar 21: the two biggest hits
for t in (B(21), B(21, 2)):
    add(fx, t, np.stack([impact(2.0, 1.4)] * 2, 1)); add(dr, t, crash(1.5)); add(dr, t, kick(1.8)); add(dr, t, tom(70, 1.4))
# bar 22: held, then the final hit rings out
add(fx, B(22, 2), np.stack([riser(BT, .5)] * 2, 1))
add(fx, B(22, 3), np.stack([impact(2.2, 2.6)] * 2, 1)); add(dr, B(22, 3), crash(1.6, 2.6)); add(dr, B(22, 3), kick(1.9))

# synth bass: saw, low-passed, eighth notes, pumping off the kick
def saw_note(f, L, g):
    n = int(L * SR); x = np.arange(n) / SR; ph = (f * x) % 1
    s = 2 * ph - 1; s = np.convolve(s, np.ones(12) / 12, 'same')
    return s * env(n, .005, L * .9) * g
ROOT = {**{b: D2 for b in range(6, 8)}, 8: D2, 9: 43, 15: D2, 16: Bb1 + 12, 17: F2, 18: C2 + 12, 19: D2}
for bar, r in ROOT.items():
    f = 440 * 2 ** ((r - 69) / 12)
    for s in range(8):
        add(bass, B(bar, s * .5), saw_note(f * (2 if s % 2 else 1), BT * .48, .5))
for t, r in [(B(3), D2), (B(21), 34), (B(21, 2), 36), (B(22, 3), D2)]:
    add(bass, t, saw_note(440 * 2 ** ((r - 69) / 12), 1.2, .7))
# sidechain pump: duck bass and pads after every kick
kenv = np.zeros(N, np.float32)
kk = np.abs(dr); kenv = np.convolve(kk, np.ones(800) / 800, 'same'); kenv = kenv / (kenv.max() + 1e-9)
pump = 1 - .45 * np.clip(kenv * 3, 0, 1)

mix[:, 0] *= pump; mix[:, 1] *= pump
# climax lift: brass/choir louder in bar 21 and the final hit
lift = np.ones(N, np.float32); lift[int(B(21) * SR):int((B(22, 3) + 2.5) * SR)] = 1.6; mix *= lift[:, None]
out = mix * .55 + np.stack([dr * .55, dr * .55], 1) + np.stack([bass * pump * .5] * 2, 1) + fx * .5
# simple stereo room: short delays
for dl, g in [(0.023, .18), (0.041, .12)]:
    s = int(dl * SR); out[s:, 0] += out[:-s, 1] * g; out[s:, 1] += out[:-s, 0] * g
# silence window: hard stop at bar 11 beat 1 + short tail, quiet until 23.9
cut0, cut1 = int((B(11) + .35) * SR), int((22.97 - .9) * SR)
fade = np.linspace(1, 0, int(.25 * SR)); out[cut0 - len(fade):cut0] *= fade[:, None]; out[cut0:cut1] *= 0.0
out /= np.percentile(np.abs(out), 99.95) * 1.15
np.save('/home/claude/opening/score_c.npy', out)
tmp = '/tmp/score_c.wav'
import wave
w = wave.open(tmp, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'alimiter=limit=0.95:attack=2:release=60', '-b:a', '192k', sys.argv[1] if len(sys.argv) > 1 else 'score-c.mp3'], check=True)
print('ok')
