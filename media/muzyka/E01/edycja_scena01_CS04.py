"""Scena 1: lokalna edycja v1 (0 kredytow). Od 32,0 s spektralne zamrozenie faktury z 30,8-33,2 s (G + Es nad G),
# Uzycie: python3 edycja_scena01_CS04.py E01_M_scena01_TM03_BSL4_v1.mp3 wynik.wav; potem ffmpeg -af "rubberband=pitch=1.122462:transients=smooth:pitchq=quality", volume=-1.5dB, libmp3lame 192k.
przenikanie rownomocowe 32,0-33,0 s (przed szeptem 33,70), wygaszenie 43,0-47,0 s, cisza do 48,0 s.
Potem transpozycja +2 poltony (rubberband) -> A (ciaglosc TM-03, scena 18 = A)."""
import sys, subprocess, numpy as np
src, out_wav = sys.argv[1], sys.argv[2]
sr = 44100
x = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(sr),'-f','f32le','-']), np.float32).astype(float).reshape(-1,2)
L = int(48.0*sr); x = np.vstack([x, np.zeros((max(0, L-len(x)), 2))])[:L]
N = 8192; hop = N//4; win = np.hanning(N)
a0, a1 = int(30.8*sr), int(33.2*sr)
rng = np.random.default_rng(1)
y = np.zeros((L, 2))
for ch in range(2):
    seg = x[a0:a1, ch]
    mag = np.mean([np.abs(np.fft.rfft(seg[i:i+N]*win)) for i in range(0, len(seg)-N, hop)], 0)
    acc = np.zeros(L + N); norm = np.zeros(L + N)
    for i in range(0, L, hop):
        fr = np.fft.irfft(mag*np.exp(1j*rng.uniform(0, 2*np.pi, len(mag))), N)*win
        acc[i:i+N] += fr; norm[i:i+N] += win**2
    y[:, ch] = acc[:L]/np.maximum(norm[:L], 1e-3)
# dopasowanie RMS do oryginalu w oknie zrodlowym
g = np.sqrt(np.mean(x[a0:a1]**2))/np.sqrt(np.mean(y[a0:a1]**2)); y *= g
t = np.arange(L)/sr
c0, c1 = 32.0, 33.0
w = np.clip((t-c0)/(c1-c0), 0, 1); go = np.cos(w*np.pi/2); gi = np.sin(w*np.pi/2)
z = x*go[:, None] + y*gi[:, None]
f0, f1 = 43.0, 47.0
fade = np.where(t < f0, 1, np.where(t > f1, 0, 0.5*(1+np.cos(np.pi*(t-f0)/(f1-f0)))))
z *= fade[:, None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-c:a','pcm_f32le',out_wav], input=z.astype(np.float32).tobytes(), check=True)
print('gain freeze', round(20*np.log10(g),2))
