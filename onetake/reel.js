/* ONE TAKE — 15秒・ノーカット。球ひとつが 1 → 512 → 1 と旅をする。
   すべて拍 b（128BPM、32拍 = 15秒）の純粋関数。
   1フレームを N 回描いて平均し、モーションブラー・柔らかい影・被写界深度・AA を同時に得る。 */
import * as THREE from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';

const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1920), H = Math.round(W * 9 / 16);
const BEAT = 60 / 128, FPS = 60, TAU = Math.PI * 2;
const SHUTTER = 0.6 / FPS / BEAT; // 拍単位

const COL = {
  ball: '#FF4A14', pink: '#F7B9C6', yellow: '#FFBE0B', sky: '#8FD0F5', cobalt: '#1B37D8',
  green: '#075A49', night: '#1A0B3D', blush: '#FBC6CF', cream: '#FFF3DF',
};
const C = Object.fromEntries(Object.entries(COL).map(([k, v]) => [k, new THREE.Color(v)]));

// ---------- 数学 ----------
const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const prog = (x, a, b) => clamp((x - a) / (b - a));
const smooth = t => t * t * t * (t * (6 * t - 15) + 10);
const outExpo = t => (t >= 1 ? 1 : 1 - 2 ** (-10 * t));
const inOut = t => (t < 0.5 ? 8 * t ** 4 : 1 - 8 * (1 - t) ** 4);
const outBack = (t, s = 1.7) => 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2;
const spring = (t, f = 1.5, d = 4) => (t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(TAU * f * t)); // 0→1
const ring = (t, f = 1.6, d = 3.5) => (t <= 0 ? 0 : Math.exp(-d * t) * Math.sin(TAU * f * t));      // 0→0
const track = (keys, b, ease = smooth) => {
  if (b <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) if (b < keys[i][0]) return lerp(keys[i - 1][1], keys[i][1], (keys[i][2] || ease)(prog(b, keys[i - 1][0], keys[i][0])));
  return keys.at(-1)[1];
};

// ---------- 舞台の寸法 ----------
const FZ = 6.8;                                   // 階段の軸・以降の世界の z
const Q0 = V3(0, 9.4, FZ);                        // 分裂が起きる点
const FLOOR = Q0.y - 15;                          // フィナーレの床
const STEP = { n: 24, r: 3.1, dth: 0.62, dy: 0.95, y0: 10.2, first: 9 };
const stepPos = k => { const a = 0.9 + k * STEP.dth; return V3(Math.cos(a) * STEP.r, STEP.y0 - k * STEP.dy, FZ + Math.sin(a) * STEP.r); };
const RHO = 0.42, UR = 1;                         // 文字の太さ・ボウル半径

// ---------- 主役の球 ----------
const R0 = 0.95;
const heroR = b => track([[11.95, R0], [12.35, 0.74, outExpo], [13, 0.74], [13.35, 0.46, outExpo], [14, 0.46], [14.35, 0.25, outExpo], [19.6, 0.25], [21, 0.9], [25, 0.9], [26, UR - RHO]], b);
const FIELD_HITS = [[1, -6.5, 2], [2, 3.5, -4], [3, 7.5, 4], [4, -9.5, FZ], [5, 0, FZ], [6, 9.5, FZ], [7, 4.5, FZ], [8, 0, FZ]];
const HOPS = [];
{
  const F = FIELD_HITS.map(([b, x, z]) => [b, V3(x, 0, z)]);
  HOPS.push([-0.05, 1, V3(-13, 0, 6), F[0][1], 7.5]);
  const h = [5.2, 5.2, 5.6, 3.6, 3.6, 2.6, 2.6];
  for (let i = 1; i < F.length; i++) HOPS.push([F[i - 1][0], F[i][0], F[i - 1][1], F[i][1], h[i - 1]]);
  HOPS.push([8, 9, F.at(-1)[1], stepPos(0), 5.5]);
  for (let k = 1; k <= 5; k++) HOPS.push([9 + (k - 1) * 0.5, 9 + k * 0.5, stepPos(k - 1), stepPos(k), 1.5]);
}
const LAND = [26, 28, 28.5, 28.8];
const CONTACTS = [...FIELD_HITS.map(h => h[0]), 9, 9.5, 10, 10.5, 11, 11.5, ...LAND];
function heroPath(b) { // 接地点（球の底）基準
  for (const [a, c, p, r, h] of HOPS) if (b < c) {
    const u = (b - a) / (c - a), o = p.clone().lerp(r, u);
    o.y = lerp(p.y, r.y, u) + 4 * h * u * (1 - u);
    return o;
  }
  if (b < 12) { const u = prog(b, 11.5, 12), p = stepPos(5), e = 1 - (1 - u) ** 2; return V3(lerp(p.x, Q0.x, e), lerp(p.y, Q0.y - R0, e), lerp(p.z, Q0.z, e)); }
  return null;
}
function hero(b) {
  const r = heroR(b);
  const o = { p: Q0.clone(), r, sy: 1 };
  let near = 9; for (const c of CONTACTS) near = Math.min(near, Math.abs(b - c));
  const base = heroPath(b);
  if (base) {
    const vy = (heroPath(Math.min(b + 0.01, 11.99)).y - base.y) / 0.01;
    o.sy = 1 + clamp(Math.abs(vy) / 26, 0, 1) * 0.2 * smooth(prog(near, 0.03, 0.2)) - 0.42 * Math.exp(-((near / 0.075) ** 2));
    o.p.copy(base); o.p.y += r * o.sy;
  } else if (b < 19.6) o.p.copy(cell(0, b));
  else if (b < 25.2) {
    const k = smooth(prog(b, 19.6, 21)) * (1 - smooth(prog(b, 24.4, 25.2)));
    o.p.set(Q0.x + Math.sin(b * 2.1) * 0.75 * k, Q0.y - 5 * smooth(prog(b, 19.8, 21.4)), Q0.z + Math.cos(b * 2.7) * 0.6 * k);
  } else {
    const rest = FLOOR + RHO * 2, y0 = Q0.y - 5;
    let y;
    if (b < 26) { const u = prog(b, 25.2, 26); y = lerp(y0, FLOOR + r, u * u); }
    else if (b < 28) { const u = (b - 26) / 2; y = lerp(FLOOR, rest, u) + 4 * 7.2 * u * (1 - u) + r; }
    else if (b < 28.5) { const u = (b - 28) / 0.5; y = rest + 4 * 1.0 * u * (1 - u) + r; }
    else if (b < 28.8) { const u = (b - 28.5) / 0.3; y = rest + 4 * 0.28 * u * (1 - u) + r; }
    else y = rest + r;
    const amp = b < 27 ? 0.45 : b < 28.3 ? 0.26 : 0.1;
    o.sy = 1 - amp * Math.exp(-((near / 0.08) ** 2)) * (b > 28.95 ? 0 : 1);
    o.p.y = y - r * (1 - o.sy) * (near < 0.25 ? 1 : 0);
  }
  return o;
}

// ---------- 512個の球：格子 → 花 → トンネル ----------
const N = 512, GOLD = Math.PI * (3 - Math.sqrt(5)), D = 0.66;
const RINGS = 16, PER = 32, SP = 2.6, TR = 4.6;
const tunnelTravel = b => 34 * prog(b, 20, 26) ** 1.55 * 2.35;
const camY = Q0.y + 4.5;
function cell(i, b, out = V3()) {
  // 1→8→64→512
  const l1 = i & 7, l2 = (i >> 3) & 7, l3 = (i >> 6) & 7;
  const e1 = outBack(prog(b, 12, 12.6), 1.5), e2 = outBack(prog(b, 13, 13.6), 1.5), e3 = outBack(prog(b, 14, 14.6), 1.5);
  const s = k => (k ? 1 : -1);
  let x = s(l1 & 1) * 2 * D * e1 + s(l2 & 1) * D * e2 + s(l3 & 1) * D / 2 * e3;
  let y = s(l1 & 2) * 2 * D * e1 + s(l2 & 2) * D * e2 + s(l3 & 2) * D / 2 * e3;
  let z = s(l1 & 4) * 2 * D * e1 + s(l2 & 4) * D * e2 + s(l3 & 4) * D / 2 * e3;
  // 層ごとのねじれ
  const layer = Math.round((y / D) + 3.5);
  const tw = inOut(prog(b, 14.85 + layer * 0.035, 15.55 + layer * 0.035)) * (layer % 2 ? 1 : -1) * Math.PI / 2;
  const spin = 0.35 * (b - 12) + (inOut(prog(b, 12.55, 13.3)) + inOut(prog(b, 13.55, 14.3))) * Math.PI / 2 + tw;
  let c = Math.cos(spin), n = Math.sin(spin);
  [x, z] = [x * c - z * n, x * n + z * c];
  out.set(x, y, z);
  if (b > 15.55) {
    // 花（葉序）：開度を揺らして渦を巻かせる
    const j = i, f = Math.sqrt(j / N);
    const u = inOut(prog(b, 15.55 + (1 - f) * 0.3, 16.7 + (1 - f) * 0.3));
    const ang = j * (GOLD + 0.0035 * Math.sin((b - 16.6) * 1.55) * smooth(prog(b, 16.8, 17.6))) + 0.5 * (b - 16);
    const breathe = 1 + 0.07 * Math.sin((b - f * 1.2) * Math.PI) * prog(b, 16.8, 17.4);
    const rr = 8.6 * f * breathe;
    const fl = V3(Math.cos(ang) * rr, 1.6 * Math.cos(f * 3.6 - (b - 16) * Math.PI) * prog(b, 16.6, 17.4) - 2.2 * f * f, Math.sin(ang) * rr);
    out.lerp(fl, u);
    if (b > 19.3) {
      const J = RINGS - 1 - Math.floor(j / PER), m = j % PER;
      const v = inOut(prog(b, 19.3 + (1 - f) * 0.45, 20.35 + (1 - f) * 0.45));
      const L = RINGS * SP, d0 = J * SP + 2 - tunnelTravel(b);
      const wrap = Math.floor(d0 / L), depth = d0 - wrap * L;
      const lap = -wrap;
      const a = ang * (1 - v) + v * ((m / PER) * TAU + (J % 2) * TAU / PER / 2 + (b - 20) * 0.5 * (J % 2 ? 1 : -1) + J * 0.06);
      const pulse = 1 + 0.1 * Math.max(0, Math.sin((b * 1 - depth * 0.06) * TAU));
      const rad = TR * pulse;
      const gone = (tunnelTravel(b) + depth > 86) ? 1e4 : 0; // 出口：もう再利用しない
      const tp = V3(Math.cos((m / PER) * TAU + (J % 2) * 0.098 + (b - 20) * 0.45 * (J % 2 ? 1 : -1)) * rad, 4.5 - depth - gone, Math.sin((m / PER) * TAU + (J % 2) * 0.098 + (b - 20) * 0.45 * (J % 2 ? 1 : -1)) * rad);
      if (v >= 1) out.copy(tp);
      else { // 極座標で補間し、中心を通らせない
        const r1 = Math.hypot(out.x, out.z), a1 = Math.atan2(out.z, out.x), a2 = Math.atan2(tp.z, tp.x);
        const da = ((a2 - a1 + Math.PI * 3) % TAU) - Math.PI, rm = lerp(r1, rad, v), am = a1 + da * v;
        out.set(Math.cos(am) * rm, lerp(out.y, lap ? out.y : tp.y, v), Math.sin(am) * rm);
      }
    }
  }
  return out.add(Q0);
}
const BALLC = [C.ball, C.pink, C.yellow, C.cream, C.sky];

// ---------- カメラ（方位・仰角・距離・画角・注視点） ----------
const D2R = Math.PI / 180;
const CAM = {
  az: [[0, -24], [3.4, -8], [4.3, 0], [7.6, 0], [9, 28], [12, 235], [16, 330], [20, 385], [25.3, 360], [27.6, 370], [32, 356]],
  el: [[0, 34], [2.6, 44], [4.1, 69], [7.6, 64], [9, 24], [11.5, 17], [14, 24], [15.4, 32], [16.8, 89], [25.6, 89.5], [27.7, 9], [32, 7]],
  dist: [[0, 21], [2, 27], [4.1, 39], [7.7, 38], [9, 20], [11.6, 16], [12.2, 12], [15.5, 17], [17.1, 36], [19.3, 38], [20.1, 13], [20.9, 4.5], [25.3, 4.5], [26.1, 13], [27.8, 29], [32, 25.5]],
  fov: [[0, 30], [9, 30], [12, 32], [19.3, 28], [20.9, 82], [24.8, 96], [26.1, 46], [27.8, 28], [32, 28]],
  tx: [[0, -5.5], [2, -1], [4, 0], [8, 0], [25.4, 0], [27.6, -0.45]],
  ty: [[0, 2], [4, 0], [7.6, 0], [9, 9.3], [11.5, 6.4], [12.1, Q0.y], [25.3, Q0.y], [26.1, FLOOR + 1], [27.6, FLOOR + 1.25]],
  tz: [[0, 2], [4, 1.3], [7.8, 1.3], [9, FZ], [27, FZ]],
};
const camera = new THREE.PerspectiveCamera(30, 16 / 9, 0.1, 400);
const camS = {};
function setCamera(b, lx = 0, ly = 0) {
  for (const k in CAM) camS[k] = track(CAM[k], b);
  const az = camS.az * D2R, el = camS.el * D2R;
  const dir = V3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el));
  const up = V3(-Math.sin(az) * Math.sin(el), Math.cos(el), -Math.cos(az) * Math.sin(el));
  const right = V3().crossVectors(up, dir);
  const T = V3(camS.tx, camS.ty, camS.tz);
  // 着地の衝撃
  let sh = 0; for (const c of [1, 2, 3, 4, 8, 26]) sh += ring(b - c, 3.2, 6) * (c === 26 ? 0.3 : 0.14);
  if (b > 20.7 && b < 25.6) sh = 0;
  T.addScaledVector(up, sh);
  camera.position.copy(T).addScaledVector(dir, camS.dist).addScaledVector(right, lx).addScaledVector(up, ly);
  camera.up.copy(up); camera.lookAt(T);
  camera.updateMatrixWorld(true);
  camera.fov = camS.fov; camera.updateProjectionMatrix();
}

// ---------- 背景：色の波がスクリーンに広がる ----------
const WIPES = [[-9, 'pink'], [7.6, 'yellow', 0.6], [12, 'green', 0.75], [15.7, 'night', 0.9], [24.75, 'blush', 1.0]];
const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), quadScene = new THREE.Scene();
quad.frustumCulled = false; quadScene.add(quad);
const VS = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,1.,1.);}';
const bgMat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, vertexShader: VS,
  uniforms: { a: { value: C.pink.clone() }, c: { value: C.pink.clone() }, o: { value: new THREE.Vector2() }, r: { value: 0 } },
  fragmentShader: `varying vec2 u;uniform vec3 a,c;uniform vec2 o;uniform float r;
  void main(){vec2 p=(u*2.-1.)*vec2(16./9.,1.);float d=distance(p,o);vec3 k=mix(a,c,1.-smoothstep(r-.004,r+.004,d));
  float g=length(p-vec2(-.25,.35));gl_FragColor=vec4(k*mix(1.1,.8,smoothstep(0.,2.3,g)),1.);}` });

// ---------- シーン ----------
let pit, pitTex, renderer, scene, key, dome, hemi, field, steps, balls, heroMesh, floor, letters = [], sub, subCtx, accum, sampleRT, addMat, outMat;
const PX = 80, PZ = 52, PS = 0.6;
const masks = {};
function wordMask(str) {
  const c = document.createElement('canvas'); c.width = PX; c.height = PZ; const S = 8;
  const g = document.createElement('canvas'); g.width = PX * S; g.height = PZ * S; const x = g.getContext('2d');
  let fs = 27 * S; x.font = `900 ${fs}px "Inter Tight"`; x.letterSpacing = `${0.5 * S}px`;
  fs *= Math.min(1, (52 * S) / x.measureText(str).width); x.font = `900 ${fs}px "Inter Tight"`;
  x.textAlign = 'center'; x.fillStyle = '#fff'; x.fillText(str, g.width / 2, 22.5 * S + fs * 0.36);
  const y = c.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(g, 0, 0, PX, PZ);
  const d = y.getImageData(0, 0, PX, PZ).data; return Float32Array.from({ length: PX * PZ }, (_, i) => d[i * 4 + 3] / 255);
}

// 一本の線で書いた文字（u のボウルに球がぴったり収まる）
const arc = (cx, cy, r, a0, a1, n = 40) => Array.from({ length: n + 1 }, (_, i) => { const a = lerp(a0, a1, i / n) * D2R; return V3(cx + Math.cos(a) * r, cy + Math.sin(a) * r, 0); });
const line = (x0, y0, x1, y1, n = 16) => Array.from({ length: n + 1 }, (_, i) => V3(lerp(x0, x1, i / n), lerp(y0, y1, i / n), 0));
class Poly extends THREE.Curve {
  constructor(p) { super(); this.p = p; this.l = [0]; for (let i = 1; i < p.length; i++) this.l.push(this.l[i - 1] + p[i].distanceTo(p[i - 1])); }
  getPoint(t, o = V3()) { const s = t * this.l.at(-1); let i = 1; while (i < this.l.length - 1 && this.l[i] < s) i++; return o.lerpVectors(this.p[i - 1], this.p[i], clamp((s - this.l[i - 1]) / (this.l[i] - this.l[i - 1] || 1))); }
  getPointAt(t, o) { return this.getPoint(t, o); }
}
function buildLetters(mat) {
  const m = RHO + UR, asc = 3.95; // 中心の高さ、アセンダ
  const gap = 0.36, w = 2 * UR + 2 * RHO;
  const CR = (asc - 0.02) / 2 - RHO / 2 - 0.02;
  const xu = 0, xa = xu - w - gap, xl = xa - w / 2 - gap - RHO, xC = xl - RHO - gap - CR * 0.93 + 0.1, xd = xu + w + gap, xe = xd + w + gap;
  const cyC = RHO + CR;
  const defs = [
    ['C', xC, [arc(0, cyC, CR, 46, 314, 60)], 3],
    ['l', xl, [line(0, asc, 0, RHO)], 2],
    ['a', xa, [arc(0, m, UR, 0, 360, 56), line(UR, m + UR, UR, RHO)], 1],
    ['u', xu, [[...line(-UR, m + UR, -UR, m, 10), ...arc(0, m, UR, 180, 360, 40).slice(1), ...line(UR, m, UR, m + UR, 10).slice(1)]], 0],
    ['d', xd, [arc(0, m, UR, 0, 360, 56), line(UR, asc, UR, RHO)], 1],
    ['e', xe, [[...line(-UR, m, UR, m, 14), ...arc(0, m, UR, 0, 318, 56).slice(1)]], 2],
  ];
  const cap = new THREE.SphereGeometry(RHO, 28, 18);
  for (const [, x, strokes, order] of defs) {
    const g = new THREE.Group(); g.position.set(x, FLOOR, FZ); g.userData = { order, x, s: [] };
    strokes.forEach((pts, k) => {
      const curve = new Poly(pts), seg = 110, rad = 26, geo = new THREE.TubeGeometry(curve, seg, RHO, rad);
      const t = new THREE.Mesh(geo, mat), a = new THREE.Mesh(cap, mat), z = new THREE.Mesh(cap, mat);
      a.position.copy(curve.getPoint(0));
      for (const o of [t, a, z]) { o.castShadow = o.receiveShadow = true; g.add(o); }
      g.userData.s.push({ curve, geo, seg, rad, z, a, t, k });
    });
    scene.add(g); letters.push(g);
  }
}

async function init(samples) {
  await document.fonts.load('900 40px "Inter Tight"', 'MAKE');
  renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H); document.body.append(renderer.domElement);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.BasicShadowMap;
  renderer.autoClear = false;
  scene = new THREE.Scene();

  // スタジオの映り込み
  const env = new THREE.Scene(); env.background = new THREE.Color(0.55, 0.55, 0.58);
  const panel = (w, h, p, i) => { const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(i, i, i), side: 2 })); o.position.set(...p); o.lookAt(0, 0, 0); env.add(o); };
  panel(9, 5, [-6, 8, 5], 7); panel(3, 9, [10, 3, 2], 3.2); panel(12, 2, [0, 5, -10], 2.2);
  const gnd = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.28, 0.26, 0.28) })); gnd.rotation.x = -Math.PI / 2; gnd.position.y = -6; env.add(gnd);
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(env, 0.02).texture; scene.environmentIntensity = 0.62;

  const mk = (i, s) => { const l = new THREE.DirectionalLight(0xffffff, i); l.castShadow = true; l.shadow.mapSize.set(s, s); l.shadow.camera.near = 1; l.shadow.camera.far = 160; l.shadow.radius = 1.5; scene.add(l, l.target); return l; };
  key = mk(2.3, 2048); key.color.set('#FFF1E2'); dome = mk(0.95, 1024);
  hemi = new THREE.HemisphereLight(0xffffff, 0xffffff, 0.25); scene.add(hemi);
  scene.fog = new THREE.Fog(0xffffff, 100, 200);

  const std = (o) => new THREE.MeshStandardMaterial({ roughness: 0.42, ...o });
  // ピンの海
  const prof = [[0, 0.5], [0.2, 0.5], [0.255, 0.46], [0.275, 0.38], [0.275, -2.6], [0.46, -2.7]].reverse().map(p => new THREE.Vector2(...p));
  field = new THREE.InstancedMesh(new THREE.LatheGeometry(prof, 12), std({ roughness: 0.5 }), PX * PZ);
  field.setColorAt(0, C.pink);
  // ピンのすき間から見える底（ピンの色を暗くして映す）
  pitTex = new THREE.DataTexture(new Uint8Array(PX * PZ * 4).fill(255), PX, PZ); pitTex.magFilter = THREE.LinearFilter; pitTex.colorSpace = THREE.SRGBColorSpace;
  pit = new THREE.Mesh(new THREE.PlaneGeometry(PX * PS, PZ * PS).rotateX(-Math.PI / 2).scale(1, 1, -1), new THREE.MeshBasicMaterial({ map: pitTex, side: 2 })); pit.position.y = -2.4; scene.add(pit);
  // 階段
  steps = new THREE.InstancedMesh(new RoundedBoxGeometry(3.3, 0.55, 1.95, 5, 0.22), std({ roughness: 0.4 }), STEP.n); steps.setColorAt(0, C.cream);
  // 群
  balls = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 28, 20), std({ roughness: 0.28 }), N); balls.setColorAt(0, C.ball);
  heroMesh = new THREE.Mesh(new THREE.SphereGeometry(1, 72, 48), std({ color: C.ball, roughness: 0.24 }));
  for (const o of [field, steps, balls, heroMesh]) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; scene.add(o); }
  floor = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.ShadowMaterial({ color: '#8A1238', opacity: 0.42, fog: false, depthWrite: false })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, FLOOR + 0.05, FZ); floor.receiveShadow = true; scene.add(floor);
  buildLetters(std({ color: C.cobalt, roughness: 0.27, shadowSide: THREE.FrontSide }));
  // 床の文字
  const sc = document.createElement('canvas'); sc.width = 2048; sc.height = 256; subCtx = sc.getContext('2d');
  const st = new THREE.CanvasTexture(sc); st.anisotropy = 8; st.colorSpace = THREE.SRGBColorSpace;
  sub = new THREE.Mesh(new THREE.PlaneGeometry(16, 2), new THREE.MeshBasicMaterial({ map: st, transparent: true, depthWrite: false, fog: false })); scene.add(sub);
  sub.position.set(-0.45, FLOOR - 1.35, FZ + 1.2); sub.renderOrder = 5;

  for (const w of ['MAKE', 'IT', 'MOVE']) masks[w] = wordMask(w);

  const opt = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  sampleRT = new THREE.WebGLRenderTarget(W / 2, H / 2, opt); // 半解像度 × 画素ずらし
  accum = new THREE.WebGLRenderTarget(W, H, { ...opt, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, type: THREE.FloatType, depthBuffer: false });
  addMat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, vertexShader: VS, uniforms: { t: { value: sampleRT.texture }, k: { value: 1 }, o: { value: new THREE.Vector2() } }, fragmentShader: 'varying vec2 u;uniform sampler2D t;uniform float k;uniform vec2 o;void main(){gl_FragColor=vec4(min(texture2D(t,u-o).rgb,vec3(4.))*k,k);}' });
  outMat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, vertexShader: VS, uniforms: { t: { value: accum.texture }, f: { value: 0 } }, fragmentShader: `varying vec2 u;uniform sampler2D t;uniform float f;
    float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
    vec3 sh(vec3 c){vec3 x=max(c-.76,0.);return min(c,vec3(.76))+.24*(1.-exp(-x/.24));}
    void main(){vec2 e=1./vec2(textureSize(t,0));vec3 m=texture2D(t,u).rgb;vec3 bl=(texture2D(t,u+vec2(e.x,0.)).rgb+texture2D(t,u-vec2(e.x,0.)).rgb+texture2D(t,u+vec2(0.,e.y)).rgb+texture2D(t,u-vec2(0.,e.y)).rgb)*.25;vec3 c=sh(max(m+(m-bl)*.85,0.));vec2 p=(u-.5)*vec2(1.78,1.);c*=1.-.16*smoothstep(.45,1.1,length(p));
    c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));
    c+=(h(gl_FragCoord.xy+f*17.3)-.5)/255.*2.2;gl_FragColor=vec4(c,1.);}` });
  Reel.samples = samples;
}

// ---------- 各要素の更新 ----------
const M = new THREE.Matrix4(), Qn = new THREE.Quaternion(), P = V3(), S = V3(), col = new THREE.Color(), Y = V3(0, 1, 0);
const WSP = 15, CSP = 40; // 起伏と色の波の速さ（単位/拍）
const FCOL = [null, C.yellow, C.sky, C.cobalt];
const WORDS = [[4, 'MAKE', C.pink], [5, 'IT', C.yellow], [6, 'MOVE', C.cream], [7.9, null, null]];
function updateField(b) {
  field.visible = b < 9.6; pit.visible = b < 8.05; pit.position.y = -2.4 - 40 * Math.max(0, b - 7.95); if (!field.visible) return;
  const hp = hero(b).p;
  for (let k = 0, iz = 0; iz < PZ; iz++) for (let ix = 0; ix < PX; ix++, k++) {
    const x = (ix - PX / 2 + 0.5) * PS, z = (iz - PZ / 2 + 0.5) * PS;
    let h = 0, sc = 1; col.copy(C.pink);
    for (let i = 0; i < FIELD_HITS.length; i++) {
      const [hb, hx, hz] = FIELD_HITS[i], d = Math.hypot(x - hx, z - hz), tau = b - hb - d / WSP, tc = b - hb - d / CSP;
      if (tc <= 0) continue;
      const amp = (i < 3 ? 2.7 : i === 7 ? 1.3 : i === 6 ? 0.9 : 0.55) * Math.exp(-d * 0.035) * (1 - 0.75 * prog(b, 3.7, 4.2) * (i < 3));
      h -= ring(tau, 2.1, 2.5) * amp;
      if (i < 3) { col.lerp(FCOL[i + 1], prog(tc, 0, 0.09)); sc *= 1 - 0.4 * Math.sin(Math.PI * prog(tc, 0, 0.3)); }
    }
    let mk = 0; const base = col.clone();
    for (let i = 0; i < WORDS.length; i++) {
      const [wb, w, wc] = WORDS[i], H0 = FIELD_HITS[Math.min(i, 2) + 3], d = Math.hypot(x - H0[1], z - H0[2]);
      const tau = b - wb - d / 60, m = w ? masks[w][k] : 0; if (tau <= 0) break;
      const u = i < 3 ? spring(tau, 1.3, 7) : prog(tau, 0, 0.3); mk = lerp(mk, m, u);
      if (wc) col.lerp(m > 0.02 ? base.clone().lerp(wc, smooth(prog(m, 0.25, 0.7))) : base, prog(tau, 0, 0.14));
    }
    h += mk * 2.1;
    // 崩落：黄色い世界が下から現れる
    const d8 = Math.hypot(x, z - FZ), fall = b - 8 - d8 * 0.018 - ((k * 7919) % 97) / 97 * 0.12;
    if (fall > 0) { h -= 60 * fall * fall; sc *= 1 - prog(fall, 0.25, 0.8); }
    M.makeScale(sc, 1, sc).setPosition(x, h - 0.5, z);
    field.setMatrixAt(k, M); field.setColorAt(k, col);
    const pd = pitTex.image.data; pd[k * 4] = Math.sqrt(base.r * 0.3) * 255; pd[k * 4 + 1] = Math.sqrt(base.g * 0.3) * 255; pd[k * 4 + 2] = Math.sqrt(base.b * 0.3) * 255;
  }
  pitTex.needsUpdate = field.instanceMatrix.needsUpdate = field.instanceColor.needsUpdate = true;
}
function updateSteps(b) {
  steps.visible = b > 7.6 && b < 13.4; if (!steps.visible) return;
  for (let k = 0; k < STEP.n; k++) {
    const s = k - 3, p = stepPos(s), hit = 9 + s * 0.5, real = s >= 0 && s <= 5;
    const u = outBack(prog(b, 7.9 + k * 0.13, 8.7 + k * 0.13), 2);
    const dip = real ? -0.5 * ring(b - hit, 1.7, 4) : 0;
    const out = Math.max(0, b - 11.55 - Math.abs(s - 5) * 0.03);
    P.copy(p); P.y += -0.25 + dip - 46 * out * out;
    const rr = STEP.r + (1 - clamp(u)) * 9; const a = 0.9 + s * STEP.dth + (1 - clamp(u)) * 1.4;
    P.x = Math.cos(a) * rr; P.z = FZ + Math.sin(a) * rr;
    Qn.setFromAxisAngle(Y, -a - out * 2);
    const z = Math.max(0.0001, u) * (1 - prog(out, 0.2, 0.65));
    M.compose(P, Qn, S.set(z, z, z)); steps.setMatrixAt(k, M);
    col.copy(C.cream); if (real) col.lerp(C.cobalt, prog(b - hit, 0, 0.06)); steps.setColorAt(k, col);
  }
  steps.instanceMatrix.needsUpdate = steps.instanceColor.needsUpdate = true;
}
function updateBalls(b) {
  balls.visible = b >= 12 && b < 25.9; if (!balls.visible) return;
  const rl = heroR(Math.min(b, 19.6));
  for (let i = 0; i < N; i++) {
    cell(i, b, P);
    const f = Math.sqrt(i / N);
    let r = lerp(rl, 0.13 + 0.27 * f, smooth(prog(b, 15.8, 16.8)));
    r = lerp(r, 0.38, smooth(prog(b, 19.4, 20.5)));
    if (i === 0) r = 0.0001;
    M.makeScale(r, r, r).setPosition(P); balls.setMatrixAt(i, M);
    // 分裂のたびに色が分かれる
    const l = [i & 7, (i >> 3) & 7, (i >> 6) & 7];
    col.copy(C.ball);
    col.lerp(l[1] % 4 === 1 ? C.pink : l[1] % 4 === 2 ? C.yellow : C.ball, prog(b, 13.05, 13.4));
    col.lerp(l[2] === 3 ? C.cream : l[2] === 5 ? C.sky : col.clone(), prog(b, 14.05, 14.4));
    const grad = f < 0.34 ? C.ball.clone().lerp(C.yellow, f / 0.34) : f < 0.7 ? C.yellow.clone().lerp(C.pink, (f - 0.34) / 0.36) : C.pink.clone().lerp(C.sky, (f - 0.7) / 0.3);
    col.lerp(grad, smooth(prog(b, 16, 16.8)));
    const J = RINGS - 1 - Math.floor(i / PER); col.lerp(BALLC[J % 5], smooth(prog(b, 19.5, 20.4)));
    balls.setColorAt(i, col);
  }
  balls.instanceMatrix.needsUpdate = balls.instanceColor.needsUpdate = true;
}
function updateLetters(b) {
  const on = b > 26; for (const g of letters) {
    g.visible = on; if (!on) continue;
    const { order, s } = g.userData, st = 26.05 + order * 0.2;
    const j = ring(b - 28 - order * 0.07, 1.5, 3.2) * (order ? 0.07 : 0.15) + ring(b - st - 0.35, 1.2, 3) * 0.1;
    g.scale.set(1 + j * 0.45, 1 - j, 1 + j * 0.45);
    for (const o of s) {
      const u = inOut(prog(b, st + o.k * 0.45, st + o.k * 0.45 + (o.k ? 0.7 : 1.15)));
      const n = Math.round(u * o.seg); o.geo.setDrawRange(0, n * o.rad * 6);
      const vis = n > 0; o.t.visible = o.a.visible = o.z.visible = vis; if (!vis) continue;
      o.curve.getPoint(n / o.seg, o.z.position);
    }
  }
  floor.visible = b > 25.3;
  sub.visible = b > 28.4; if (sub.visible) {
    sub.rotation.y = camS.az * D2R;
    const x = subCtx, str = 'Motion Designer'; x.clearRect(0, 0, 2048, 256); x.font = '900 132px "Inter Tight"'; x.fillStyle = COL.cobalt; x.textAlign = 'left';
    const tr = 6; let tot = 0; for (const c of str) tot += x.measureText(c).width + tr;
    let px = 1024 - tot / 2; x.save(); x.beginPath(); x.rect(0, 40, 2048, 176); x.clip();
    [...str].forEach((c, i) => { const u = outExpo(prog(b, 28.5 + i * 0.05, 29.4 + i * 0.05)); x.fillText(c, px, 172 + (1 - u) * 190); px += x.measureText(c).width + tr; }); x.restore();
    sub.material.map.needsUpdate = true;
  }
}

// ---------- 1サンプル ----------
const R2 = i => [(0.5 + i * 0.7548776662) % 1, (0.5 + i * 0.5698402910) % 1];
function drawSample(b, i, n) {
  const [j1, j2] = R2(i), [d1, d2] = R2(i * 3 + 7);
  const la = TAU * j1, lr = Math.sqrt(j2);
  const ap = track([[0, 0.22], [4, 0.08], [8, 0.1], [9.5, 0.2], [15.5, 0.24], [16.7, 0.1], [20, 0.1], [20.7, 0.0], [26, 0.0], [28, 0.22]], b);
  setCamera(b, Math.cos(la) * lr * ap, Math.sin(la) * lr * ap);
  // 半解像度の1画素（出力の2画素）を 4×4 に層別してずらす
  const gx = i % 4, gy = i >> 2, full = n === 16;
  const jx = full ? (gx + (gy + 0.5) / 4) / 2 - 1 : d1 * 2 - 1, jy = full ? (gy + (gx + 0.5) / 4) / 2 - 1 : d2 * 2 - 1;
  camera.setViewOffset(W, H, jx, jy, W, H); addMat.uniforms.o.value.set(jx / W, -jy / H);
  updateField(b); updateSteps(b); updateBalls(b); updateLetters(b);
  const h = hero(b); heroMesh.position.copy(h.p); const sx = 1 / Math.sqrt(h.sy); heroMesh.scale.set(h.r * sx, h.r * h.sy, h.r * sx);

  // 背景色
  let w = 0; while (w + 1 < WIPES.length && b >= WIPES[w + 1][0]) w++;
  const now = C[WIPES[w][1]], prev = w ? C[WIPES[w - 1][1]] : now, u = w ? prog(b, WIPES[w][0], WIPES[w][0] + WIPES[w][2]) : 1;
  bgMat.uniforms.a.value.copy(prev); bgMat.uniforms.c.value.copy(now);
  const s = h.p.clone().project(camera); bgMat.uniforms.o.value.set(w === 1 || w === 4 ? 0 : s.x * 16 / 9, w === 1 || w === 4 ? 0 : s.y);
  bgMat.uniforms.r.value = (w === 4 ? u ** 2.6 : w === 1 ? 1 : outExpo(u)) * 4.4;
  const mix = prev.clone().lerp(now, u);
  hemi.color.copy(mix).lerp(C.cream, 0.5); hemi.groundColor.copy(mix);
  hemi.intensity = 0.7;
  // 霧
  const f = scene.fog; if (b < 9.6) { f.color.copy(b < 7.8 ? C.cobalt : C.yellow).lerp(b < 3.2 ? C.pink : C.cobalt, b < 7.8 ? 1 - prog(b, 1, 3.6) : 0); f.near = 60; f.far = 90; }
  else if (b > 19.4 && b < 26) { f.color.copy(C.night).lerp(C.blush, smooth(prog(b, 24.7, 25.6))); f.near = lerp(60, 10, smooth(prog(b, 19.6, 21))); f.far = lerp(120, 34, smooth(prog(b, 19.6, 21))); }
  else { f.near = 300; f.far = 400; }

  // 面光源と天空光をサンプルごとにずらす
  const ext = track([[0, 26], [8, 26], [8.8, 14], [12, 11], [15.7, 9], [16.6, 13], [20, 12], [25, 16], [27, 14]], b);
  const T = V3(camS.tx, camS.ty, camS.tz);
  const [k1, k2] = R2(i * 2 + 3), ka = TAU * k1, kr = Math.sqrt(k2) * 0.17;
  key.target.position.copy(T); key.position.copy(V3(-0.55 + Math.cos(ka) * kr, 1 + Math.sin(ka) * kr * 0.3, 0.5 + Math.sin(ka) * kr).normalize().multiplyScalar(70)).add(T);
  const a = TAU * ((i * 0.61803) % 1), cz = Math.sqrt(1 - ((i + 0.5) / n) * 0.72), sr = Math.sqrt(1 - cz * cz);
  dome.target.position.copy(T); dome.position.set(Math.cos(a) * sr, cz, Math.sin(a) * sr).multiplyScalar(70).add(T);
  for (const l of [key, dome]) { const c = l.shadow.camera; c.left = c.bottom = -ext; c.right = c.top = ext; c.updateProjectionMatrix(); l.shadow.bias = -0.0006; l.shadow.normalBias = ext * (b > 25.3 ? 0.001 : 0.0022); l.target.updateMatrixWorld(); }

  dome.shadow.intensity = 1 - 0.75 * prog(b, 24.6, 25.4);

  renderer.setRenderTarget(sampleRT); renderer.setClearColor(0, 1); renderer.clear();
  quad.material = bgMat; renderer.shadowMap.enabled = true; renderer.render(quadScene, quadCam); renderer.render(scene, camera);
}
const order = n => { const o = Array.from({ length: n }, (_, i) => (i * 0.61803398875 + 0.37) % 1); const s = [...o].sort((a, b) => a - b); return o.map(v => (s.indexOf(v) + 0.5) / n); };
const Reel = window.Reel = {
  probe(b) { const h = hero(b); setCamera(b); return [...h.p.toArray(), h.r, ...camera.position.toArray(), camera.fov, ...cell(100, b).toArray()]; },
  samples: 8,
  draw(frame, n = Reel.samples) {
    const b0 = frame / FPS / BEAT, tm = order(n);
    renderer.setRenderTarget(accum); renderer.setClearColor(0, 0); renderer.clear();
    for (let i = 0; i < n; i++) {
      drawSample(b0 + (tm[i] - 0.5) * SHUTTER, i, n);
      addMat.uniforms.k.value = 1 / n; quad.material = addMat; renderer.setRenderTarget(accum); renderer.render(quadScene, quadCam);
    }
    outMat.uniforms.f.value = frame % 61; quad.material = outMat; renderer.setRenderTarget(null); renderer.render(quadScene, quadCam);
  },
  png() { return renderer.domElement.toDataURL('image/png').slice(22); },
};
await init(+(q.get('n') || 8));
if (!q.has('capture')) { document.body.classList.add('live'); const t0 = performance.now(); (function loop() { Reel.draw(((performance.now() - t0) / 1000 * FPS) % 900, 1); requestAnimationFrame(loop); })(); }
window.__ready = true;
