"""ONE TAKE の音。球の接触（reel.js の CONTACTS と同じ拍）がそのまま音符になる。 python3 audio.py out.wav"""
import numpy as np, sys, wave
SR, BEAT, DUR = 48000, 60/128, 15.0
N = int(SR*DUR); rng = np.random.default_rng(4)
dry, wet = np.zeros((N+SR*3, 2)), np.zeros((N+SR*3, 2)); bed = np.zeros((N+SR*3, 2))
hz = lambda m: 440*2**((m-69)/12)
T = lambda d: np.arange(int(d*SR))/SR
def put(x, beat, g=1, pan=0., send=.25, bus=None):
    i = max(0, int(beat*BEAT*SR)); x = x[:len(dry)-i]*g
    st = np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)*1.3
    (dry if bus is None else bus)[i:i+len(x)] += st; wet[i:i+len(x)] += st*send
def bp(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    return np.fft.irfft(F/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4), len(x))
def marimba(m, d=1.1, br=1.):
    t, f = T(d), hz(m)
    x = np.sin(2*np.pi*f*t)*np.exp(-t*4.2) + .32*br*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*16) + .13*br*np.sin(2*np.pi*f*9.6*t)*np.exp(-t*45)
    k = T(.012); x[:len(k)] += bp(rng.standard_normal(len(k)), 900, 6000)*np.exp(-k*380)*.5*br
    return x*np.minimum(1, t/.0012)
def pluck(m, d=.7, b=1.):
    t, f = T(d), hz(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+4*k/b))/k**1.3 for k in range(1, 9))*np.minimum(1, t/.002)*.6
def kick(d=.45, f0=150, f1=47):
    t = T(d); ph = 2*np.pi*(f1*t+(f0-f1)*(1-np.exp(-t*34))/34); return np.tanh(1.7*np.sin(ph)*np.exp(-t*8.5))*np.minimum(1, t/.001)
def noise(d, lo, hi, dec): t = T(d); return bp(rng.standard_normal(len(t)), lo, hi)*np.exp(-t*dec)
def clap():
    x = noise(.3, 900, 5200, 17); t = T(.3)
    for o in (.0, .011, .021): i = int(o*SR); x[i:i+400] += bp(rng.standard_normal(400), 900, 6000)*np.exp(-np.arange(400)/70)*.8
    return x
def whoosh(beats, up=True, lo=250, hi=5200):
    d = beats*BEAT; t = T(d); n = rng.standard_normal(len(t)); u = t/d; out = np.zeros(len(t)); K = 10
    for k in range(K):  # 帯域を滑らせる
        c = lo*(hi/lo)**(k/(K-1)); pos = (k/(K-1)) if up else 1-k/(K-1)
        out += bp(n, c*.75, c*1.35)*np.exp(-((u-pos)/.16)**2)
    return out*(u**1.4 if up else (1-u)**1.2+.05)
def pad(ms, beats, att=.3, rel=.5, cut=1500):
    t = T(beats*BEAT+rel); x = np.zeros(len(t))
    for m in ms:
        for dt in (-.08, 0, .07):
            f = hz(m+dt); x += sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k/(1+(f*k/cut)**2) for k in range(1, 9))
    return x*np.minimum(1, t/att)*np.clip((beats*BEAT+rel-t)/rel, 0, 1)*.1

# 和声（D メジャー系）: A 0-8 / 階段 8-12 / 分裂 12-16 / 花 16-20 / トンネル 20-25 / ラスト 26-
# --- 球の接触
for b, m, p in [(1, 62, -.4), (2, 69, .2), (3, 74, .4), (4, 66, -.5), (5, 69, 0), (6, 74, .5), (7, 78, .3), (8, 81, 0)]:
    put(marimba(m), b, .62, p); put(marimba(m-12, br=.3), b, .3, p); put(kick(.3, 210, 70), b, .3)
for i in range(3):  # 波：ピンがさざめく
    for j in range(16): put(noise(.03, 2400, 9000, 170), i+1.05+j*.052, .13*np.exp(-j*.13), np.sin(j*1.7)*.8, .5)
for b in (4, 5, 6):  # 文字のピンが立ち上がる
    for j in range(9): put(marimba(86+[0, 4, 7, 9, 12][j % 5], .25, .5), b+.03+j*.04, .055, -.7+j*.17, .5)
    put(clap(), b, .16)
for k, m in enumerate([88, 86, 83, 81, 78, 76]):  # 階段：一段ずつ下がる音階
    b = 9+k*.5; put(marimba(m-5), b, .6, np.cos(.9+k*.62)*.5); put(marimba(m-17, br=.4), b, .22); put(noise(.05, 500, 2600, 90), b, .22)
# --- 1 → 8 → 64 → 512
for b, ms, g in [(12, [62, 69, 74], .5), (13, [59, 66, 74, 78], .44), (14, [55, 62, 71, 74, 79, 83], .38)]:
    for j, m in enumerate(ms): put(pluck(m, 1., 1.6), b+j*.012, g*.5, -.6+1.2*j/(len(ms)-1), .4)
    put(noise(.05, 1200, 8000, 80), b, .3)
for b, n in [(13, 8), (14, 26)]:
    for j in range(n): put(marimba(rng.choice([86, 88, 90, 93, 95, 98]), .3, .4), b+.05+rng.random()*.5, .05, rng.uniform(-.9, .9), .6)
for j in range(8): put(noise(.028, 1500, 7000, 150), 14.9+j*.075, .3, -.7+j*.2, .3)  # 層のねじれ＝ラチェット
put(whoosh(.8, False), 15.2, .16)
# --- 花：静けさと螺旋アルペジオ
put(pad([50, 57, 62, 66, 69, 76], 4.1, .35, .5, 1300), 15.9, .62, 0, .5)
sc = [74, 78, 81, 85, 88, 90, 93, 97]
for j in range(28): put(marimba(sc[(j*3) % 8], .8, .25), 16.5+j*.125, .11*(.6+.4*np.sin(j*.7)), np.sin(j*2.4)*.85, .7)
# --- トンネル：加速する輪
put(whoosh(1.3), 19.5, .3)
j = 0; b = 21.
while b < 25.3:
    put(pluck([50, 57, 62, 64, 66, 69, 74, 76][j % 8]+12, .35, 1.3), b, .24, (-1)**j*.55, .35); j += 1; b += .25
for k, m in enumerate([50, 50, 48, 48, 45]): put(pad([m, m+7, m+12, m+16], 1, .02, .08, 900+500*k), 21+k, .34, 0, .2)
put(whoosh(4.4, True, 200, 9000), 21.4, .34, 0, .4)
t = T(4.2*BEAT); put(np.sin(2*np.pi*np.cumsum(110*2**(2.6*(t/t[-1])**1.6))/SR)*(t/t[-1])**2, 21.6, .07, 0, .5)
# --- 着地 → 文字 → u にはまる
put(kick(1.1, 170, 36), 26, 1.0, 0, .25); put(noise(1.6, 300, 7000, 3.2), 26, .15, 0, .6)
for j, m in enumerate([38, 50, 57, 62, 66, 69]): put(pluck(m, 2.2, .9), 26, .34, -.5+j*.2, .4)
for j, m in enumerate([62, 66, 69, 74, 78, 81]): put(marimba(m, .7), 26.25+j*.2, .2, -.6+j*.24, .5)
t = T(.16); pop = np.sin(2*np.pi*np.cumsum(260+520*(t/.16)**.6)/SR)*np.exp(-t*20)*np.minimum(1, t/.002)
put(pop, 28, .62, 0, .3); put(marimba(74, 2.), 28, .7, 0, .5); put(kick(.6, 160, 44), 28, .7)
put(marimba(81), 28.5, .38, 0, .5); put(marimba(86), 28.8, .24, 0, .5)
put(pad([50, 57, 62, 66, 73, 76], 3.6, .04, .4, 1500), 28, .62, 0, .5)
for j in range(15): put(noise(.02, 3000, 9000, 220), 28.52+j*.05, .07, -.4+j*.055, .3)
for j, m in enumerate([90, 93, 97, 102]): put(marimba(m, 1.2, .3), 29.5+j*.25, .11, -.4+j*.27, .8)
# --- リズム
for b in list(range(1, 12))+[12, 13, 14, 15]+[21, 22, 23, 24, 25]: put(kick(), b, .55 if b < 4 else .72, 0, .04)
for b in [5, 7, 9, 11, 13, 15, 22, 24]: put(clap(), b, .34, .05, .3)
for b in np.r_[np.arange(4, 12, .5), np.arange(12, 15.5, .25), np.arange(21, 25.2, .25)]:
    off = (b*2) % 2 == 1; put(noise(.06 if off else .03, 6500, 15000, 70 if off else 130), b, .22 if off else .1, .25, .1)
roots = {4: 38, 5: 38, 6: 43, 7: 45, 8: 47, 9: 47, 10: 43, 11: 45, 12: 38, 13: 47, 14: 43, 15: 45, 21: 38, 22: 38, 23: 36, 24: 36, 25: 33}
for b, m in roots.items():
    for o, l in ((.5, .2), (.75, .14)):
        t = T(l+.05); x = np.tanh(1.6*(np.sin(2*np.pi*hz(m)*t)+.4*np.sin(4*np.pi*hz(m)*t)+.15*np.sin(6*np.pi*hz(m)*t)))*np.minimum(1, t/.004)*np.clip((l+.05-t)/.05, 0, 1); put(x, b+o, .36, 0, .03)
put(whoosh(1.0, False, 300, 3500), -0.0, .1)
put(whoosh(.9), 7.4, .2)
# --- 残響とまとめ
L = int(2.2*SR); tt = np.arange(L)/SR
for c in range(2):
    ir = rng.standard_normal(L)*np.exp(-tt*3.1); ir = bp(ir, 180, 6500); ir /= np.sqrt((ir**2).sum()); n = len(wet)+L
    dry[:, c] += .55*np.fft.irfft(np.fft.rfft(wet[:, c], n)*np.fft.rfft(ir, n), n)[:len(wet)]
x = dry[:N]; x = np.tanh(x*1.25/np.percentile(np.abs(x), 99.7))*.89
f = int(.25*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
