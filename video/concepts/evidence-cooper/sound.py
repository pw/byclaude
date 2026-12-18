"""sound.py: an original quiet bed made in code (no samples, no music library, no voice) -> out/bed.wav.
The film is built to work muted; this is only a cabin hum, a slow minor figure, a soft knock per exhibit tag, a rush of
wind when the rear stairs open, a stamp."""
import numpy as np, wave
from timing import T, END, STAMP_AT
SR = 44100; DUR = END; N = int(SR * DUR); mix = np.zeros(N)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig)); mix[i:j] += sig[:j - i] * g
def tone(f, d, decay=3.0, harm=(1, .35, .12), attack=0.01):
    t = np.arange(int(d * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * (k + 1) * t) * np.exp(-t * decay * (1 + k * .8)) for k, a in enumerate(harm)) * np.minimum(1, t / attack)
def noise(d, lo=0.02, seed=1):
    r = np.random.default_rng(seed).standard_normal(int(d * SR)); y = np.zeros_like(r)
    for i in range(1, len(r)): y[i] = y[i - 1] + lo * (r[i] - y[i - 1])
    return y
def hz(n): return 440 * 2 ** ((n - 69) / 12)
# low cabin/engine hush that swells slowly, the whole length (quieter on the riverbank)
h = noise(DUR, 0.006, 3); tt = np.arange(len(h)) / SR
duck = np.where(tt > T[5], 0.55, 1.0)
add(h * (0.75 + 0.25 * np.sin(2 * np.pi * tt / 7.0)) * np.minimum(1, tt / 0.3) * duck, 0, 3.0)
# wind rush as the rear stairs open: brighter noise, swells in and dies into the riverbank
wd = T[5] - T[4] + 0.6; w = noise(wd, 0.08, 11); wt = np.arange(len(w)) / SR
add(w * np.sin(np.pi * np.minimum(1, wt / wd)) ** 1.5 * (1 + 0.3 * np.sin(2 * np.pi * wt * 0.9)), T[4] + 0.1, 0.9)
# low drone on D and A
t = np.arange(N) / SR
mix += 0.035 * np.sin(2 * np.pi * hz(38) * t) * (0.8 + 0.2 * np.sin(2 * np.pi * t / 9))
mix += 0.02 * np.sin(2 * np.pi * hz(45) * t)
# slow minor figure, one note every ~1.4 s (D minor), quiet
notes = [62, 65, 69, 67, 65, 64, 62, 57]
for k, tt0 in enumerate(np.arange(0.4, T[6] - 0.5, 1.4)): add(tone(hz(notes[k % 8]), 2.6, 1.6, (1, .2, .05)), tt0, .05)
# a soft wooden knock as each exhibit tag lands
for s in T[1:6]: add(tone(180, .18, 22, (1, .4)), s + 0.15, .22); add(noise(.05, .4, int(s * 10)) * np.exp(-np.arange(int(.05 * SR)) / (SR * .01)), s + 0.15, .2)
# stamp thud + low resolve
add(tone(62, .4, 12, (1, .5)), STAMP_AT, .55); add(noise(.08, .3, 7) * np.exp(-np.arange(int(.08 * SR)) / (SR * .015)), STAMP_AT, .5)
add(tone(hz(38), 2.6, 1.0, (1, .3)), STAMP_AT, .12); add(tone(hz(62), 2.6, 1.2), STAMP_AT + 0.05, .05)
for d, g in ((0.29, .2), (0.53, .12)):
    k = int(d * SR); e = np.zeros(N); e[k:] = mix[:-k]; mix += e * g
mix = np.tanh(mix * 1.6) * 0.75; mix *= np.minimum(1, (N - np.arange(N)) / (SR * 0.6))
w = wave.open('out/bed.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.stack([mix, mix], 1) * 32767).astype('<i2').tobytes()); w.close(); print('bed peak', float(np.abs(mix).max()))
