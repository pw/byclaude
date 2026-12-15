"""sound.py: an original bed made in code (no samples, no licensed music) under the voice -> out/bed.wav
A low drone in D, a faint room hush, one soft low bell at each new picture, a low hit + chord under the stamp."""
import numpy as np, wave
from timeline import CUT, STAMP, TOTAL
SR = 44100; N = int(SR * TOTAL); mix = np.zeros(N); T = np.arange(N) / SR
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig)); mix[i:j] += sig[:j - i] * g
def tone(f, d, decay=3.0, harm=(1, .35, .12), attack=0.01):
    t = np.arange(int(d * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * (k + 1) * t) * np.exp(-t * decay * (1 + k * .8)) for k, a in enumerate(harm)) * np.minimum(1, t / attack)
def hz(n): return 440 * 2 ** ((n - 69) / 12)
r = np.random.default_rng(3).standard_normal(N); hush = np.zeros(N); a = 0.01
for i in range(1, N): hush[i] = hush[i - 1] + a * (r[i] - hush[i - 1])
swell = np.minimum(1, T / 1.5) * np.minimum(1, (TOTAL - T) / 1.5)
mix += hush * 1.2 * swell
drone = (np.sin(2 * np.pi * hz(38) * T) * .5 + np.sin(2 * np.pi * hz(45) * T + 1) * .32 + np.sin(2 * np.pi * hz(50) * T * 1.002) * .18)
mix += drone * (0.055 + 0.015 * np.sin(2 * np.pi * T / 7)) * swell
for c in CUT[1:]: add(tone(hz(62), 3.5, 1.3, (1, .5, .25, .1)), c, .06); add(tone(hz(69), 3.0, 1.6, (1, .3)), c + .02, .035)
add(tone(55, .5, 9, (1, .6, .2)), STAMP, .45); add(tone(hz(38), 3.0, 1.0, (1, .3)), STAMP, .14)
for n, g in ((50, .07), (53, .06), (57, .06)): add(tone(hz(n + 12), 2.6, 1.1), STAMP + .05, g)
for d, g in ((0.29, .2), (0.53, .12)):
    k = int(d * SR); e = np.zeros(N); e[k:] = mix[:-k]; mix += e * g
mix = np.tanh(mix * 1.4) * 0.7
pcm = (np.stack([mix, mix], 1) * 32767).astype('<i2')
w = wave.open('out/bed.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('bed', TOTAL, 's, peak', float(np.abs(mix).max()))
