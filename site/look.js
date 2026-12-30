// look.js — how everything looks: one lighting model shared by all materials, textures with relief made here,
// the sun through the day, sky, haze, water, night lamps, and one baked picture of the city used for soft shade.
{
const TM = window.TM, { clamp, lerp, smooth, rng } = TM;
const GL2 = () => TM.gl2;

// ---------- small tileable noises ----------
const lat = (n, px, py, oct, seed) => { // value noise that repeats after n pixels
  const o = new Float32Array(n * n); let amp = .5, tot = 0; const r = rng(seed);
  for (let k = 0; k < oct; k++) { const X = px << k, Y = py << k, g = new Float32Array(X * Y); for (let i = 0; i < g.length; i++) g[i] = r();
    const sx = X / n, sy = Y / n, xi = new Int32Array(n), xj = new Int32Array(n), xf = new Float32Array(n); for (let x = 0; x < n; x++) { const q = x * sx, i = q | 0, f = q - i; xi[x] = i % X; xj[x] = (i + 1) % X; xf[x] = f * f * (3 - 2 * f); }
    for (let y = 0; y < n; y++) { const q = y * sy, j = q | 0, f = q - j, v = f * f * (3 - 2 * f), a = (j % Y) * X, b = ((j + 1) % Y) * X, w = y * n; for (let x = 0; x < n; x++) { const i = xi[x], i2 = xj[x], u = xf[x], p = g[a + i] + (g[a + i2] - g[a + i]) * u, s = g[b + i] + (g[b + i2] - g[b + i]) * u; o[w + x] += amp * (p + (s - p) * v); } }
    tot += amp; amp *= .55; }
  let lo = 9, hi = -9; for (let i = 0; i < o.length; i++) { o[i] /= tot; if (o[i] < lo) lo = o[i]; if (o[i] > hi) hi = o[i]; } for (let i = 0; i < o.length; i++) o[i] = (o[i] - lo) / (hi - lo); return o; };

// ---------- surface textures: R = shade, G,B = relief, A = hollows ----------
// every recipe gets u,v in 0..1 and writes a height and a shade
const cells = (k, l, jit, seed) => { const r = rng(seed), P = []; for (let i = 0; i < k * l; i++) P.push([.5 + (r() - .5) * jit, .5 + (r() - .5) * jit, r()]); return (u, v, out) => { const x = u * k, y = v * l, i = Math.floor(x), j = Math.floor(y); let a = 9, b = 9, id = 0; for (let q = -1; q < 2; q++) for (let p = -1; p < 2; p++) { const I = i + p, J = j + q, c = P[((J % l + l) % l) * k + (I % k + k) % k], dx = I + c[0] - x, dy = J + c[1] - y, d = dx * dx + dy * dy; if (d < a) { b = a; a = d; id = c[2]; } else if (d < b) b = d; } out.d = Math.sqrt(b) - Math.sqrt(a); out.c = Math.sqrt(a); out.id = id; }; };
const hs = (a, b) => { let n = Math.imul(a + 7, 374761393) + Math.imul(b + 3, 668265263) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296; };
const C1 = {}, ss = smooth;
// TILE metres per repeat, N relief strength, G gloss, f(u,v,big,fine,streak,o)
const REC = {
  plaster: { T: 5, N: .62, G: .05, f(u, v, b, f, s, o) { const p = ss(.63, .72, b), c = Math.abs(s - .5) < .006 && b > .74 ? 1 : 0; o.h = f * .5 + b * .8 - p * .4 - c * .05; o.a = 1 + (b - .5) * .2 + (f - .5) * .12 - p * .13 - c * .16; } },
  mud: { T: 4, N: 1.5, G: 0, f(u, v, b, f, s, o) { const l = Math.abs((v * 5 + b * .25) % 1 - .5) < .035 ? 1 : 0; o.h = f * .9 + b * 1.1 + (s - .5) * .5 - l * .22; o.a = 1 + (b - .5) * .3 + (f - .5) * .2 - l * .1 + (hs(u * 512 >> 2, v * 512 | 0) > .985 ? .18 : 0); } },
  stone: { T: 2.6, N: 1.7, G: .08, f(u, v, b, f, s, o) { const y = v * 4, j = Math.floor(y), x = u * 2 + (j % 2) * .5 + (hs(j, 1) - .5) * .16, i = Math.floor(x) % 2, dx = Math.min(x % 1, 1 - x % 1) * 1.3, dy = Math.min(y % 1, 1 - y % 1) * .65, d = Math.min(dx, dy), k = hs(i, j + 11), e = ss(.004, .035, d); o.h = e * (1.5 + k * .45) + f * .4 + b * .25; o.a = (.86 + k * .24) * (.62 + .38 * e) + (f - .5) * .16 + (b - .5) * .12; } },
  rubble: { T: 3, N: 1.8, G: .04, c: [8, 11, .72, 15], f(u, v, b, f, s, o) { C1.rubble(u, v, C1); const e = ss(.03, .28, C1.d); o.h = e * (1.5 + C1.id * .9) + f * .4; o.a = lerp(.66, .8 + C1.id * .4, ss(.02, .12, C1.d)) + (f - .5) * .2; } },
  brick: { T: 2, N: 1.5, G: .03, f(u, v, b, f, s, o) { const y = v * 24, j = Math.floor(y), x = u * 8 + (j % 2) * .5, i = Math.floor(x) % 8, dx = Math.min(x % 1, 1 - x % 1) * 3, dy = Math.min(y % 1, 1 - y % 1), e = ss(.06, .2, Math.min(dx, dy)), k = hs(i, j); o.h = e * (1 + k * .4) + f * .35; o.a = lerp(1.05, .8 + k * .34, e) + (b - .5) * .24 + (f - .5) * .14; } },
  frame: { T: 3, N: 1.3, G: .03, f(u, v, b, f, s, o) { const x = u % .3333, dg = Math.min(Math.abs((v - .08) - (u - .05) * 1.52), Math.abs((v - .08) - (.95 - u) * 1.52)), t = v < .075 || v > .93 || (v > .46 && v < .515) || x < .055 || (v < .47 && dg < .05 && (u < .34 || u > .66)); o.h = t ? 1.6 + s * .5 : f * .5 + b * .3; o.a = t ? .26 + s * .12 : 1.12 + (b - .5) * .16 + (f - .5) * .08; } },
  plank: { T: 2, N: 1.5, G: .05, f(u, v, b, f, s, o) { const x = u * 8, i = x | 0, d = Math.min(x % 1, 1 - x % 1), k = hs(i, 5), g = C1.grain[((v * 64 + k * 40) % 64 | 0) * 256 + ((u * 256) | 0) % 256], j = Math.abs((v + k) % .5 - .25) < .003 && 1; o.h = ss(.0, .09, d) * (1 + k * .35) + g * .55 - j * .6; o.a = (.8 + k * .3) * (.5 + .5 * ss(.0, .07, d)) + (g - .5) * .34 - j * .3 + (b - .5) * .1; } },
  pave: { T: 3.4, N: 1.4, G: .16, c: [7, 8, .42, 25], f(u, v, b, f, s, o) { C1.pave(u, v, C1); const e = ss(.015, .1, C1.d); o.h = e * (1.1 + C1.id * .5) + f * .45 + b * .35; o.a = lerp(.8, .84 + C1.id * .3, e) + (f - .5) * .16 + (b - .5) * .1; } },
  slab: { T: 2.7, N: 1.2, G: .14, f(u, v, b, f, s, o) { const y = v * 5, j = y | 0, x = u * 3 + hs(j, 3) * 3, i = Math.floor(x) % 3, w = (hs(i, j + 5) - .5) * .3, dx = Math.min(Math.abs(x % 1 - 0), 1 - x % 1) * 1.6, dy = Math.min(y % 1, 1 - y % 1), e = ss(.0, .07, Math.min(dx, dy)), k = hs(i + 3, j + 21); o.h = e * (1 + k * .5) + f * .4 + b * .4; o.a = lerp(.78, .84 + k * .28, e) + (f - .5) * .18 + (b - .5) * .16 + w * .1; } },
  setts: { T: 2.4, N: 1.15, G: .16, f(u, v, b, f, s, o) { const y = v * 16 + (s - .5) * .3, j = Math.floor(y), J = (j + 16) % 16, x = u * 10 + hs(J, 3) + (f - .5) * .22, i = Math.floor(x) % 10, w = .2 * hs(i, J + 9), dx = Math.min(x - Math.floor(x), 1 - x + Math.floor(x)) * 1.6 - w * .16, dy = Math.min(y - j, 1 - y + j) - w * .2, e = ss(.02, .3, Math.min(dx, dy)), k = hs(i, J + 40); o.h = e * (1.3 + k * .7) + f * .5 + b * .5; o.a = lerp(.74, .76 + k * .42, e) + (b - .5) * .22 + (f - .5) * .12; } },
  cobble: { T: 2.6, N: 1.6, G: .14, c: [15, 15, .8, 61], f(u, v, b, f, s, o) { C1.cobble(u, v, C1); const e = ss(.03, .4, C1.d); o.h = e * (1.6 + C1.id * .6) + f * .25; o.a = lerp(.72, .78 + C1.id * .4, ss(.02, .2, C1.d)) + (b - .5) * .24; } },
  tile: { T: 2.2, N: 2.1, G: .1, f(u, v, b, f, s, o) { const x = u * 8, i = x | 0, y = v * 7, j = y | 0, p = Math.sin((x % 1) * Math.PI), k = hs(i, j), e = y % 1; o.h = p * 2.4 + (1 - e) * .9 + k * .25 + f * .2; o.a = (.72 + k * .36) * (.62 + .46 * p) * (.72 + .34 * ss(0, .16, e)) + (b - .5) * .3; } },
  thatch: { T: 2.6, N: 1.9, G: 0, f(u, v, b, f, s, o) { const g = C1.grain[((v * 40) % 64 | 0) * 256 + ((u * 512) | 0) % 256], e = (v * 4) % 1; o.h = g * 1.6 + (1 - e) * .9 + f * .4; o.a = .62 + g * .5 + .26 * ss(0, .3, e) + (b - .5) * .3; } },
  leaf: { T: 2, N: 1.6, G: .06, c: [18, 18, .9, 31], f(u, v, b, f, s, o) { C1.leaf(u, v, C1); o.h = (1 - C1.c) * 1.4; o.a = .5 + C1.id * .55 + (1 - C1.c) * .25 + (b - .5) * .3; } },
  plain: { T: 3, N: .45, G: .06, f(u, v, b, f, s, o) { o.h = f * .5 + b * .3; o.a = 1 + (b - .5) * .1 + (f - .5) * .08; } },
  marble: { T: 3, N: .35, G: .35, f(u, v, b, f, s, o) { const w = Math.pow(1 - Math.min(1, Math.abs(s - .5 + (b - .5) * .3) * 9), 2); const y = v * 5, j = Math.min(y % 1, 1 - y % 1), e = ss(.0, .02, j); o.h = e * .8 + f * .15; o.a = 1.04 - w * .2 + (b - .5) * .1 - (1 - e) * .22; } },
  earth: { T: 3.7, N: 1, G: 0, c: [22, 22, 1, 41], f(u, v, b, f, s, o) { C1.earth((u + (f - .5) * .012 + 1) % 1, (v + (s - .5) * .012 + 1) % 1, C1); const w = .15 + C1.id * 1.1 % .22, p = C1.id > .87 ? ss(w, w * .55, C1.c + (f - .5) * .12) : 0, g = hs(u * 512 | 0, v * 512 | 0); o.h = f * 1.25 + b * 1.1 + (s - .5) * .7 + p * .5 + g * .1; o.a = 1 + (f - .5) * .24 + (b - .5) * .24 + (s - .5) * .12 + p * ((C1.id - .935) * 2.6 + .06) + (g - .5) * .09; } },
  turf: { T: 2.6, N: 1.5, G: 0, c: [34, 34, 1, 47], f(u, v, b, f, s, o) { C1.turf((u + (f - .5) * .03 + 1) % 1, (v + (s - .5) * .03 + 1) % 1, C1); const a = C1.id * 6.283, x = u * 512, y = v * 512, q = x * Math.cos(a) + y * Math.sin(a), w = -x * Math.sin(a) + y * Math.cos(a), k = Math.floor(q / 2.1), t = hs(k, C1.id * 999 | 0), e = hs(k + 31, Math.floor(w / 13 + t * 9)), g = t * .55 + e * .45, m = 1 - Math.min(1, C1.c * 1.25); o.h = g * .8 + m * .75 + f * .55 + b * .5; o.a = .66 + g * .3 + m * .2 + (f - .5) * .3 + (b - .5) * .34; } },
  wave: { T: 7, N: 1, G: 1, f(u, v, b, f, s, o) { o.h = b * 1.4 + f * .5; o.a = 1; } },
};
const base = {}; const shared = n => { if (base[n]) return base[n]; const g = new Float32Array(64 * 256), r = rng(4), c = lat(256, 128, 4, 1, 77); for (let y = 0; y < 64; y++) for (let x = 0; x < 256; x++) g[y * 256 + x] = c[(y * 4) * 256 + x] * .6 + hs(x, 9) * .4; C1.grain = g; return base[n] = { b: lat(n, 4, 4, 4, 11), f: lat(n, 32, 32, 3, 12), s: lat(n, 6, 3, 4, 13) }; };
const surface = (k, n) => { const R = REC[k], B = shared(n), N2 = n * n, h = new Float32Array(N2), a = new Float32Array(N2), o = { h: 0, a: 1 }; if (R.c && !C1[k]) C1[k] = cells(...R.c); let m = 0; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const i = y * n + x; R.f((x + .5) / n, (y + .5) / n, B.b[i], B.f[i], B.s[i], o); h[i] = o.h; a[i] = o.a; m += o.a; } m /= N2;
  const d = new Uint8Array(N2 * 4), S = R.N * n / 512 * 1.7; for (let y = 0; y < n; y++) { const y0 = ((y + n - 1) % n) * n, y1 = ((y + 1) % n) * n, w = y * n; for (let x = 0; x < n; x++) { const x0 = (x + n - 1) % n, x1 = (x + 1) % n, i = w + x, H = h[i], nx = (h[w + x0] - h[w + x1]) * S, ny = (h[y0 + x] - h[y1 + x]) * S, l = 1 / Math.sqrt(nx * nx + ny * ny + 1), av = (h[w + x0] + h[w + x1] + h[y0 + x] + h[y1 + x] + h[y0 + x0] + h[y1 + x1]) / 6; d[i * 4] = clamp(a[i] / m / 1.6 * 255, 0, 255); d[i * 4 + 1] = (nx * l * .5 + .5) * 255; d[i * 4 + 2] = (ny * l * .5 + .5) * 255; d[i * 4 + 3] = clamp((.88 + (H - av) * 1.1) * 255, 60, 255); } }
  return d; };
const dtex = (d, n, m, o) => { const t = new THREE.DataTexture(d, n, m || n, (o && o.f) || THREE.RGBAFormat); t.wrapS = t.wrapT = o && o.clamp ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; if (o && o.clamp) t.minFilter = THREE.LinearFilter; else { t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; } t.anisotropy = o && o.an || 1; t.needsUpdate = true; return t; };

// ---------- the shared light, written once ----------
const U = TM.U = { uSun: { value: new THREE.Vector3(0, 1, 0) }, uDisc: { value: new THREE.Vector3(0, 1, 0) }, uSunC: { value: new THREE.Color() }, uAmbT: { value: new THREE.Color() }, uAmbG: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uTop: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() }, uLampC: { value: new THREE.Color(3.7, 1.5, .44) }, uFog: { value: 1 / 780 }, uEdge: { value: new THREE.Vector2(1e9, 0) }, uT: { value: 0 }, uNight: { value: 0 }, uLit: { value: 0 }, uExp: { value: 1 }, uDay: { value: 1 }, uCity: { value: null }, uShH: { value: null }, uR: { value: new THREE.Vector4(360, -8, 60, 80) }, uSM: { value: null }, uSMm: { value: new THREE.Matrix4() }, uSMp: { value: new THREE.Vector4(2048, 0, .0009, .05) }, uNz: { value: null }, uCells: { value: new THREE.Vector2(1 / 512, 2) }, uClim: { value: new THREE.Vector4(.3, .3, .3, 0) } };
const HEAD = `
uniform vec3 uSun,uDisc,uSunC,uAmbT,uAmbG,uHor,uTop,uGlow,uLampC;uniform float uFog,uT,uNight,uLit,uExp,uDay;uniform sampler2D uNz,uCity,uShH;uniform vec4 uR,uClim;uniform vec2 uCells,uEdge;
vec3 tone(vec3 c){c*=uExp;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.08);c=(c*(2.43*c+.05))/(c*(2.25*c+.62)+.16);return pow(clamp(c,0.,1.),vec3(.4545));}
vec3 haze(vec3 d){float g=max(dot(d,uDisc),0.);return mix(uHor,uGlow,clamp(pow(g,7.)*.72+pow(g,2.)*.27*(1.-abs(d.y)),0.,1.));}
vec3 skyc(vec3 d){float y=max(d.y,0.);return mix(haze(d),uTop,1.-exp(-y*4.2));}
vec3 air(vec3 c,vec3 P){vec3 v=P-cameraPosition;float D=length(v);float f=1.-exp(-pow(D*uFog,1.35));f*=mix(1.,.72,clamp((P.y-14.)*.012,0.,1.));f=max(f,uEdge.y*smoothstep(uEdge.x-30.,uEdge.x+120.,max(abs(P.x),abs(P.z))));return mix(c,haze(v/D),f);}
`;
const LIGHT = `
#include <packing>
uniform sampler2D uSM;uniform mat4 uSMm;uniform vec4 uSMp;
float tp(vec2 u,float z){return step(z,unpackRGBAToDepth(texture2D(uSM,u)));}
float sunAt(vec3 P,vec3 N,vec2 cu){
 float s=texture2D(uShH,cu+N.xz*.7/(2.*uR.x)).r*uR.w+uR.y;float far=smoothstep(s-1.1,s+.5,P.y+max(N.y,0.)*.35);
 if(uSMp.y<.5)return far;
 vec4 q=uSMm*vec4(P+N*uSMp.w,1.);vec2 e=abs(q.xy-.5);float w=smoothstep(.5,.42,max(e.x,e.y));if(w<=0.)return far;float z=q.z-uSMp.z,S=uSMp.x;
#if Q>=2
 vec2 t=q.xy*S,b=floor(t)+.5,f=t-b;b/=S;float i=1./S;vec3 X=vec3(.5-f.x,1.,.5+f.x)*.5,Y=vec3(.5-f.y,1.,.5+f.y)*.5;
 float r=Y.x*(X.x*tp(b+vec2(-i,-i),z)+X.y*tp(b+vec2(0,-i),z)+X.z*tp(b+vec2(i,-i),z))+Y.y*(X.x*tp(b+vec2(-i,0),z)+X.y*tp(b,z)+X.z*tp(b+vec2(i,0),z))+Y.z*(X.x*tp(b+vec2(-i,i),z)+X.y*tp(b+vec2(0,i),z)+X.z*tp(b+vec2(i,i),z));
#else
 vec2 t=q.xy*S-.5,b=(floor(t)+.5)/S,f=fract(t);float i=1./S;float r=mix(mix(tp(b,z),tp(b+vec2(i,0),z),f.x),mix(tp(b+vec2(0,i),z),tp(b+vec2(i,i),z),f.x),f.y);
#endif
 return mix(far,r,w);}
// alb colour, N normal, P place, cav hollows, gl gloss, th = light coming through (leaves, cloth)
vec3 shade(vec3 alb,vec3 N,vec3 G,vec3 P,float cav,float gl,float th){
 vec2 cu=(P.xz+uR.x)/(2.*uR.x);vec4 cw=texture2D(uCity,cu+G.xz*1.2/(2.*uR.x));float gy=cw.r*cw.r*uR.z+uR.y,hg=max(P.y-gy,0.);
 float open=1.-cw.g*(1.-smoothstep(0.,max(cw.b*40.,2.5),hg));float sv=mix(.42,1.,open)*cav;
 float nl=dot(N,uSun);float sh=sunAt(P,G,cu);
#if Q>=1
 sh*=mix(1.,smoothstep(.34,.56,texture2D(uNz,P.xz*.0021+uT*vec2(.0011,.0006)).r)*.55+.45,uDay);
#endif
 vec3 V=normalize(cameraPosition-P);
 vec3 c=alb*(mix(uAmbG,uAmbT,N.y*.5+.5)*sv+uSunC*sh*(max(nl,0.)+th*max(-nl*.6+.25,0.))+uSunC*uAmbG*vec3(1.12,1.,.86)*(open*.11+(1.-open)*.17)*(1.-abs(G.y)*.55)*cav);
 vec3 H=normalize(V+uSun);float fr=pow(1.-max(dot(N,V),0.),4.);c+=gl*(uSunC*sh*max(nl,0.)*pow(max(dot(N,H),0.),36.)*1.6*cav+fr*mix(uHor,uTop,.35)*sv*.55);
 if(uNight>.01){vec2 d=vec2(uCells.x*1.5,0.);vec2 g=vec2(texture2D(uCity,cu+d.xy).a-texture2D(uCity,cu-d.xy).a,texture2D(uCity,cu+d.yx).a-texture2D(uCity,cu-d.yx).a);vec3 L=normalize(vec3(g.x*3.,(2.6-hg)*.09+.05,g.y*3.));float fl=.86+.14*sin(uT*9.+P.x*.7)*sin(uT*5.3+P.z*.6);c+=alb*uLampC*uNight*cw.a*cw.a*fl*cav*(max(dot(N,L),0.)*.75+.3)*exp(-pow(max(hg-3.,0.)*.24,2.));}
 return c;}
`;
const VS = `
#ifdef INSTANIM
attribute vec4 an;attribute float pf,slot;attribute vec4 iA,iB,iC;attribute vec2 iD;
#endif
#if defined(DECAL)||defined(FARWIN)
attribute float e;varying float vE;
#endif
varying vec3 vP,vN,vC;varying vec2 vT;uniform float uT0;
void main(){vec3 p=position,n=normal;vT=uv;
#ifdef USE_COLOR
vC=color;
#else
vC=vec3(1.);
#endif
#ifdef USE_INSTANCING_COLOR
vC*=instanceColor;
#endif
#if defined(DECAL)||defined(FARWIN)
vE=e;
#endif
#ifdef INSTANIM
{float a=sin(iD.y+an.w)*an.z*iD.x;if(an.z>8.){a=0.;}else if(an.z>.5&&mod(floor(iA.w/128.+.001),2.)>.5)a*=.6;float c=cos(a),s=sin(a);vec2 q=p.yz-an.xy;p.yz=an.xy+vec2(q.x*c-q.y*s,q.x*s+q.y*c);vec2 m=n.yz;n.yz=vec2(m.x*c-m.y*s,m.x*s+m.y*c);
if(an.z>8.){float k=clamp((an.x-p.y)/an.x,0.,1.);p.z+=sin(iD.y+(p.x>0.?0.:3.14))*.24*k*iD.x;p.z*=1.+.25*k*abs(iD.x);}
if(pf>.5){float f=floor(iA.w/exp2(pf-1.)+.001);if(mod(f,2.)<.5)p=vec3(0.,.9,0.);}
vT=uv.x>.5?vec2(0.,1.):vec2(atan(position.x,position.z),position.y);
vC=slot<.5?iB.rgb:slot<1.5?iA.rgb:slot<2.5?iC.rgb:slot<3.5?vec3(iB.w):slot<4.5?iA.rgb*.62:slot<5.5?vec3(.33,.19,.09):vec3(.72,.62,.42);}
#endif
vec4 w=vec4(p,1.);
#ifdef USE_INSTANCING
w=instanceMatrix*w;n=mat3(instanceMatrix)*n;
#endif
w=modelMatrix*w;
#ifdef WIND
{float k=sin(uT0*1.3+w.x*.35+w.z*.27)+.5*sin(uT0*2.9+w.x*.9);w.x+=k*.035;w.z+=k*.022;}
#endif
vP=w.xyz;vN=normalize(n);gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS = HEAD + LIGHT + `
varying vec3 vP,vN,vC;varying vec2 vT;uniform sampler2D tex;uniform vec4 uK;
#if defined(DECAL)
uniform sampler2D tex2;
#endif
#if defined(DECAL)||defined(FARWIN)
varying float vE;
#endif
void main(){vec3 G=normalize(vN);
#if defined(GRASS)
G=vec3(0.,1.,0.);
#elif defined(TWOSIDE)&&!defined(CARD)
if(!gl_FrontFacing)G=-G;
#endif
vec3 a=vC,N=G;float cav=1.,gl=uK.z,th=0.;vec3 em=vec3(0.);
#if defined(DECAL)
vec4 t=texture2D(tex,vT);if(t.a<.5)discard;a*=t.rgb*t.rgb;vec4 n=texture2D(tex2,vT);
#if Q>=1
vec3 T=normalize(vec3(G.z,0.,-G.x)+vec3(1e-4,0.,0.));N=normalize(G+T*(n.r*2.-1.)*.9+vec3(0.,1.,0.)*(n.g*2.-1.)*.9);
#endif
gl=n.a*.4;em=vec3(2.3,1.12,.4)*n.b*step(vE,uLit)*(.55+.6*fract(vE*17.));
#elif defined(ART)
vec4 t=texture2D(tex,vT);if(t.a<.4)discard;a*=t.rgb*t.rgb;
#elif defined(CARD)
vec4 t=texture2D(tex,vT);if(t.a<.42)discard;a*=t.r*1.7;th=.75;cav=.55+t.g*.5;
#ifdef GRASS
{float l=dot(a,vec3(.3,.59,.11));a=mix(vec3(l),a,.8)*vec3(.93,.95,.86)*(.42+vT.y*.92)*(.8+.4*texture2D(uNz,vP.xz*.07).r);}cav=1.;th=.45;
#endif
#elif defined(FARWIN)
em=vec3(2.,1.,.38)*step(vE,uLit);
#elif defined(INSTANIM)
a*=.86+.13*sin(vT.x*7.+sin(vT.y*4.+vT.x*3.)*1.6)+.12*smoothstep(.1,1.4,vT.y);
#else
vec4 t=texture2D(tex,vT*uK.x);a*=t.r*1.6;cav=t.a*1.12;
#if Q>=1
{vec3 T=abs(G.y)>.985?vec3(1.,0.,0.):normalize(vec3(G.z,0.,-G.x));vec3 B=cross(G,T);float nk=uK.y/(1.+distance(cameraPosition,vP)*.014);N=normalize(G+(T*(t.g*2.-1.)+B*(t.b*2.-1.))*nk);}
#endif
{vec4 m=texture2D(uNz,vec2(vP.x+vP.z,vP.y*1.3+vP.x*.2)*.047);vec4 k=texture2D(uNz,vec2((vP.x*.8-vP.z*.7)*.31,vP.y*.031));float w=1.-abs(G.y);a*=.8+.4*m.r;a*=1.-w*.3*smoothstep(.52,.86,k.g);
float gy=texture2D(uCity,(vP.xz+G.xz*1.2+uR.x)/(2.*uR.x)).r;gy=gy*gy*uR.z+uR.y;a*=mix(vec3(1.),vec3(.66,.6,.52),w*smoothstep(1.3,.0,vP.y-gy+m.g-.45)*step(gy-1.5,vP.y));}
#endif
#ifdef CLOTH
th=.55;
#endif
vec3 c=shade(a,N,G,vP,min(cav,1.05),gl,th)+em*uNight;
gl_FragColor=vec4(tone(air(c,vP)),1.);}`;

TM.Q = 2;
const mats = []; TM.lookMats = mats;
TM.lookMat = (def, uni, o) => { const m = new THREE.ShaderMaterial({ uniforms: { ...U, uT0: U.uT, uK: { value: new THREE.Vector4(1, 1, 0, 0) }, tex: { value: null }, ...uni }, vertexShader: VS, fragmentShader: FS, defines: { Q: TM.Q, ...def }, ...o }); m.shadowSide = THREE.DoubleSide; mats.push(m); return m; };
TM.setQ = q => { TM.Q = q; for (const m of mats) if (m.defines && m.defines.Q !== q) { m.defines.Q = q; m.needsUpdate = true; } };

// ---------- painted cells: relief and what glows at night ----------
const GLOW = { shop: 'd', archwin: 'd', shutter: 'd', lattice: 'd', curtain: 'd', vent: 'd', dark: 'k', sash: 'b', glazed: 'b', lancet: 's', rose: 's', shoji: 'l', screen: 'l', trapdoor: 'd' };
const decal2 = src => { const w = 1024, h = 512, c = TM.canvas(w, h), g = c.getContext('2d'); g.drawImage(src, 0, 0, w, h); const p = g.getImageData(0, 0, w, h).data, L = new Float32Array(w * h), o = new Uint8Array(w * h * 4), nm = Object.keys(TM.DEC); for (let i = 0; i < w * h; i++) L[i] = (p[i * 4] * .3 + p[i * 4 + 1] * .59 + p[i * 4 + 2] * .11) / 255 * (p[i * 4 + 3] / 255);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x, l = L[i], x0 = Math.max(0, x - 1), x1 = Math.min(w - 1, x + 1), y0 = Math.max(0, y - 1) * w, y1 = Math.min(h - 1, y + 1) * w, nx = (L[y * w + x0] - L[y * w + x1]) * 1.6, ny = (L[y1 + x] - L[y0 + x]) * 1.6, k = GLOW[nm[(y >> 7) * 8 + (x >> 7)]], R = p[i * 4], B = p[i * 4 + 2]; const cx = x & 127, cy = y & 127; const e = k === 'd' ? (l < .125 ? (nm[(y >> 7) * 8 + (x >> 7)] === 'shop' ? .34 - cy / 500 : 1 - cy / 200) : 0) : k === 'k' ? .5 : k === 'b' ? (B >= R && l < .72 ? 1 : 0) : k === 's' ? (l < .62 ? .8 : 0) : k === 'l' ? (l > .75 ? .75 : 0) : 0; const q = ((h - 1 - y) * w + x) * 4; o[q] = clamp(nx * 127 + 128, 0, 255); o[q + 1] = clamp(ny * 127 + 128, 0, 255); o[q + 2] = e * 255; o[q + 3] = k === 'b' ? (B >= R ? 255 : 30) : 20; } // row order flipped to match the painted atlas
  return o; };
const decalTex = () => { const t = dtex(new Uint8Array(1024 * 512 * 4), 1024, 512, { clamp: 1 }); t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; return t; };

// ---------- leaves, fronds and grass drawn once ----------
const cards = () => { const c = TM.canvas(512, 256), g = c.getContext('2d'), r = rng(21); // left: leafy branch, right top: palm frond, right bottom: grass
  const leaf = (x, y, a, l, w, v, d) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = `rgb(${v},${d},0)`; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(l * .5, -w, l, 0); g.quadraticCurveTo(l * .5, w, 0, 0); g.fill(); g.restore(); };
  for (let i = 0; i < 210; i++) { const a = r() * 6.283, R = Math.pow(r(), .6) * 104, x = 128 + Math.cos(a) * R, y = 128 + Math.sin(a) * R, k = i / 210; leaf(x, y, a + (r() - .5) * 2, 16 + r() * 14, 4.5 + r() * 3.5, 80 + k * 110 + r() * 60 | 0, 60 + k * 190 | 0); }
  g.strokeStyle = 'rgb(120,200,0)'; g.lineWidth = 3; g.beginPath(); g.moveTo(258, 64); g.lineTo(510, 64); g.stroke(); for (let i = 0; i < 46; i++) { const x = 262 + i * 5.3, L = 58 * Math.sin(.35 + i / 46 * 2.6); for (const s of [1, -1]) leaf(x, 64, s * (1.05 - i * .008), L, 3.2, 120 + r() * 90 | 0, 230); }
  for (let i = 0; i < 44; i++) { const x = 270 + r() * 228, h = 60 + r() * 62, b = (r() - .5) * 46, v = 110 + r() * 110 | 0; g.fillStyle = `rgb(${v},${v},0)`; g.beginPath(); g.moveTo(x - 3, 256); g.quadraticCurveTo(x + b * .3, 256 - h * .6, x + b, 256 - h); g.quadraticCurveTo(x + b * .3 + 4, 256 - h * .5, x + 3.5, 256); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.anisotropy = 2; return t; };
TM.UV = { leafy: [.004, .008, .496, .992], frond: [.504, .52, .996, .98], grass: [.51, .01, .99, .49] };

// ---------- the material set ----------
const KEYS = ['plaster', 'mud', 'stone', 'rubble', 'brick', 'frame', 'plank', 'pave', 'slab', 'setts', 'cobble', 'tile', 'thatch', 'leaf', 'plain', 'marble', 'earth', 'turf', 'wave'];
// textures are made one by one while the journey plays: TM.texJobs holds what is left
TM.texJobs = []; const later = (t, f) => { TM.texJobs.push(() => { t.image.data.set(f()); t.needsUpdate = true; }); return t; };
TM.makeMaterials = (aniso, atlas, big) => { const M = {}, n = big ? 512 : 256; TM.surf = {}; const tx = k => TM.surf[k] || (TM.surf[k] = later(dtex(new Uint8Array(n * n * 4).fill(128), n, n, { an: aniso }), () => surface(k, n))); const k4 = (k, g, s) => ({ value: new THREE.Vector4(1 / REC[k].T, s === undefined ? 1.15 : s, g === undefined ? REC[k].G : g, 0) });
  { const m = 256; U.uNz.value = later(dtex(new Uint8Array(m * m * 4).fill(128), m, m), () => { const a = lat(m, 4, 4, 6, 1), b = lat(m, 6, 6, 5, 2), c = lat(m, 3, 3, 5, 3), d = lat(m, 32, 32, 2, 4), o = new Uint8Array(m * m * 4); for (let i = 0; i < m * m; i++) { o[i * 4] = a[i] * 255; o[i * 4 + 1] = b[i] * 255; o[i * 4 + 2] = c[i] * 255; o[i * 4 + 3] = d[i] * 255; } return o; }); }
  const mk = (k, src, g, def, o, s) => { const m = M[k] = TM.lookMat(def || {}, { tex: { value: tx(src) }, uK: k4(src, g, s) }, { vertexColors: true, ...o }); return m; };
  for (const k of KEYS) if (!['wave', 'leaf', 'slab', 'setts', 'cobble'].includes(k)) mk(k, k); TM.surface = tx; tx('wave'); mk('leaf', 'leaf', 0, { WIND: 1 }, { side: THREE.DoubleSide }); M.leaf.defines.TWOSIDE = 1;
  mk('gold', 'plain', 1.5); mk('bronze', 'plain', .8); mk('iron', 'plain', .35); mk('glazed', 'plain', .85); mk('cloth', 'plain', 0, { TWOSIDE: 1, CLOTH: 1 }, { side: THREE.DoubleSide });
  const at = new THREE.CanvasTexture(TM.canvas(2, 2)); at.anisotropy = aniso; const a2 = later(decalTex(), () => { const c = atlas(); at.image = c; at.source.data = c; at.dispose(); at.needsUpdate = true; return decal2(c); }); M.decal = TM.lookMat({ DECAL: 1 }, { tex: { value: at }, tex2: { value: a2 } }, { vertexColors: true, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 });
  const ct = cards(); M.card = TM.lookMat({ CARD: 1, TWOSIDE: 1, WIND: 1 }, { tex: { value: ct } }, { vertexColors: true, side: THREE.DoubleSide }); M.farwin = TM.lookMat({ FARWIN: 1 }, {}, { vertexColors: true });
  M.cardDepth = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: ct, alphaTest: .42, side: THREE.DoubleSide });
  M.folk = TM.lookMat({ INSTANIM: 1, TWOSIDE: 1 }, {}, { side: THREE.DoubleSide }); return M; };
const artM = {}; TM.artMat = k => { if (artM[k]) return artM[k]; const A = TM.art[k.slice(4)], c = TM.canvas(A.size || 512); A.paint(c.getContext('2d'), c.width); const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return artM[k] = TM.lookMat({ ART: 1 }, { tex: { value: t } }, { vertexColors: true }); };

// ---------- the ground ----------
const PAVE = { punic: 'slab', greek: 'slab', egypt: 'slab', roman: 'pave', byzantine: 'slab', mexica: 'slab', maya: 'slab', andes: 'pave', china: 'slab', korea: 'slab', india: 'slab', timber: 'cobble', norse: 'cobble', log: 'cobble', italian: 'slab', colonial: 'cobble', town19: 'setts', ottoman: 'cobble', medina: 'cobble', islamic: 'slab', mesopotamia: 'slab', japan: 'pave' };
TM.terrainMat = (map, mask, M, kit) => { const S = TM.surf, pk = PAVE[kit] || 'pave', m = new THREE.ShaderMaterial({ uniforms: { ...U, map: { value: map }, uMask: { value: mask }, uE: { value: S.earth }, uP: { value: TM.surface(pk) }, uPs: { value: 1 / REC[pk].T }, uG: { value: S.turf } }, defines: { Q: TM.Q }, vertexShader: 'varying vec3 vP,vN;varying vec2 vT;void main(){vT=uv;vP=position;vN=normal;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: HEAD + LIGHT + `
varying vec3 vP,vN;varying vec2 vT;uniform sampler2D map,uMask,uE,uP,uG;uniform float uPs;
void main(){vec4 mk=texture2D(uMask,vT);if(mk.b>.5)discard;vec3 bc=texture2D(map,vT).rgb;bc*=bc;vec3 G=normalize(vN);vec4 z=texture2D(uNz,vP.xz*.013);vec4 z2=texture2D(uNz,vP.xz*.11);
 float pv=smoothstep(.35,.65,mk.r+(z2.a-.5)*.5*step(.02,mk.r)),gr=smoothstep(.3,.62,mk.g*.8+(z.g-.5)*.9*mk.g+(z2.r-.5)*.35*mk.g);
 pv*=smoothstep(.95,1.3,vP.y);
 vec4 e=texture2D(uE,vP.xz*.27),p=texture2D(uP,vP.xz*uPs),g=texture2D(uG,vP.xz*.385);
 float D=distance(cameraPosition,vP);
#if Q>=2
 {vec4 p2=texture2D(uP,vec2(-vP.x,vP.z)*uPs*.93+.37);p2.g=1.-p2.g;p=mix(p,p2,pv*smoothstep(.49,.51,z.b+(z2.g-.5)*.12));}
 if(D<26.){float k=smoothstep(26.,7.,D)*(1.-pv);vec4 q=mix(texture2D(uE,vP.zx*1.13+.3),texture2D(uG,vP.zx*1.31),gr);e.r*=mix(1.,.55+q.r*.72,k);g.r*=mix(1.,.55+q.r*.72,k);e.gb+=(q.bg-.5)*.5*k;g.gb+=(q.bg-.5)*.45*k;}
#endif
 float jn=pv*(1.-smoothstep(.6,.8,p.a)),big=z.r*.6+z2.b*.4,worn=smoothstep(.45,.75,z.g*.65+z2.r*.35);
 vec4 t=mix(mix(e,g,gr),p,pv);
 vec3 a=bc*t.r*1.6*(.7+.6*big)*(.88+.24*z2.g);
 {float l=dot(a,vec3(.3,.59,.11));a=mix(a,mix(vec3(l),a,.74)*vec3(.8,.93,.84)*(.82+.34*z2.b),gr*(1.-pv));a*=1.+(z.b-.5)*vec3(.5,.34,.2)*(1.-pv);}
 float dst=uClim.y*pv*clamp(smoothstep(.5,.85,z.a*.25+z.r*.6+z2.g*.3)*.75+jn*.75,0.,1.);a=mix(a,dot(bc,vec3(.36))*vec3(1.12,.96,.72)*(.85+.4*e.r),dst*.6);
 a=mix(a,a*vec3(.5,.62,.32)+vec3(.006,.012,.002),uClim.x*jn*smoothstep(.42,.7,z2.r*.6+z.b*.5)*.85);
 a*=1.+pv*(worn-.5)*.2;
 float damp=uClim.z*smoothstep(.66,.8,z.b*.7+z2.g*.36)*(1.-.5*gr);a*=1.-.34*damp;
 vec3 N=G;
#if Q>=1
 N=normalize(G+vec3(t.g*2.-1.,0.,t.b*2.-1.)*mix(1.2,.95,pv)*(1.-damp*.5)/(1.+D*.035));
#endif
 float wet=smoothstep(1.35,.35,vP.y+(z2.r-.5)*.5)*(1.-pv);a*=1.-.38*wet;
 vec3 c=shade(a,N,G,vP,mix(min(t.a*1.12,1.05),1.,.3*pv),pv*(.1+.1*worn)*(1.-dst)+wet*.3+damp*.35,0.);gl_FragColor=vec4(tone(air(c,vP)),1.);}` }); mats.push(m); return m; };

// ---------- sky ----------
TM.skyMesh = W => { const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { ...U, uStar: TM.uStar, uMoon: TM.uMoon, uCl: TM.uCl, uCo: TM.uCo }, defines: { Q: TM.Q }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: HEAD + `
varying vec3 d;uniform float uStar;uniform vec3 uMoon;uniform vec2 uCl;uniform vec4 uCo;
float cl(vec2 p){vec2 w=uT*vec2(.0016,.0007);float a=texture2D(uNz,p*.055+w).r*.55+texture2D(uNz,p*.13+w*1.7).g*.27+texture2D(uNz,p*.34-w).a*.1+texture2D(uNz,p*.27+w*2.).b*.16;return a;}
void main(){vec3 v=normalize(d);vec3 c=skyc(v);float g=max(dot(v,uDisc),0.);c+=uGlow*(pow(g,40.)*.35+pow(g,260.)*.9)*uDay;c+=uSunC*smoothstep(.99965,.9998,g)*14.*uDay;
 if(uStar>.01){vec2 s=vec2(atan(v.x,v.z)*62.,asin(clamp(v.y,-1.,1.))*70.);vec2 i=floor(s),f=fract(s)-.5;vec3 h=fract(sin(vec3(dot(i,vec2(127.1,311.7)),dot(i,vec2(269.5,183.3)),dot(i,vec2(41.7,289.1))))*43758.5);float r=length(f-(h.xy-.5)*.6);float st=step(.86,h.z)*smoothstep(.11,.0,r)*(.35+.65*fract(h.z*51.))*(.75+.25*sin(uT*3.+h.x*40.));c+=vec3(.85,.92,1.)*st*uStar*smoothstep(.02,.25,v.y)*1.1;float mw=smoothstep(.35,.0,abs(dot(v,normalize(vec3(.5,.35,.75)))))*texture2D(uNz,v.xz*.6).r;c+=vec3(.10,.11,.16)*mw*uStar*.35;
  float mo=dot(v,uMoon);c+=vec3(.95,.93,.82)*smoothstep(.99955,.99968,mo)*uStar*(.75+.5*texture2D(uNz,v.xy*7.).r)*1.5+vec3(.16,.2,.32)*pow(max(mo,0.),90.)*uStar*.5;}
 if(v.y>.012){vec2 p=v.xz/(v.y+.16)*5.;p=vec2(p.x*uCo.z+p.y*uCo.w,p.y*uCo.z-p.x*uCo.w)*vec2(1.,2.-length(uCo.zw))+uCo.xy;float n=cl(p);float a=smoothstep(uCl.x-.02,uCl.x+.22,n)*smoothstep(.012,.2,v.y);if(a>.003){vec2 l=uSun.xz/(abs(uSun.y)+.35);l=vec2(l.x*uCo.z+l.y*uCo.w,l.y*uCo.z-l.x*uCo.w);
#if Q>=1
 float n2=cl(p+l*.75);float li=clamp((n-n2)*5.+.62,0.,1.);
#else
 float li=.7;
#endif
 float th=smoothstep(uCl.x+.05,uCl.x+.45,n);vec3 lit=uSunC*.42+uGlow*.35*uDay+uHor*.35;vec3 dk=mix(uHor,uTop,.5)*.62+uAmbT*.18;vec3 k=mix(dk,lit,li*(1.-th*.35));k+=uSunC*pow(g,14.)*(1.-th)*.9;c=mix(c,k,a*uCl.y*(1.-uStar*.45));}}
 c=mix(c,haze(v),smoothstep(.045,-.01,v.y));gl_FragColor=vec4(tone(c),1.);}` }), o = new THREE.Mesh(new THREE.SphereGeometry(4300, 28, 16), m); mats.push(m); o.frustumCulled = false; o.renderOrder = 5; m.depthTest = true; return o; };
TM.uStar = { value: 0 }; TM.uMoon = { value: new THREE.Vector3(.5, .6, -.6).normalize() }; TM.uCl = { value: new THREE.Vector2(.56, .85) }; TM.uCo = { value: new THREE.Vector4(0, 0, 1, 0) };
// how cloudy (higher = clearer), then moss, dust and damp on the ground
const AIR = { med: [.6, .22, .32, .12], desert: [.67, 0, .95, 0], river: [.63, .05, .75, .08], steppe: [.6, .08, .5, .05], temperate: [.54, .75, .12, .5], cold: [.53, .55, .1, .45], ice: [.56, 0, 0, 0], tropic: [.53, .95, .1, .6], savanna: [.57, .1, .75, .05], highland: [.57, .3, .4, .15], outback: [.62, .05, .7, 0], asia: [.555, .7, .15, .4] };
TM.horizonMesh = W => { const P = [], C = [], I = [], N = [], X = [], c = new THREE.Color(), b0 = new THREE.Color(W.spec.mountCol || '#5f7078'), sn = new THREE.Color('#f4f6f8'); for (const q of W.spec.horizon || []) { if (q.prof) { // a measured skyline: the angle and distance of the highest land in each direction
    const R = 9400, n = q.prof.length, k = P.length / 3; for (let i = 0; i <= n; i++) { const [t, km] = q.prof[i % n], az = i / n * 6.28319, x = Math.sin(az) * R, z = -Math.cos(az) * R, h = t < -2 ? -40 : 25 + t * R / 1000, f = Math.min(.9, .3 + km / 70); P.push(x, -60, z, x, h * .6, z, x, h, z); X.push(i * .05, 0, i * .05, .05, i * .05, .1); for (let e = 0; e < 3; e++) { C.push(b0.r, b0.g, b0.b); N.push(f); } if (i < n) { const a = k + i * 3; I.push(a, a + 3, a + 4, a, a + 4, a + 1, a + 1, a + 4, a + 5, a + 1, a + 5, a + 2); } } continue; }
  const n = 72, R = q.dist || 3300, k = P.length / 3; for (let i = 0; i <= n; i++) { const u = i / n, az = (q.az + (u - .5) * q.width) * Math.PI / 180, e = Math.sin(Math.PI * u); let h; if (q.kind === 'cone') h = Math.pow(1 - Math.abs(u * 2 - 1), 1.35) * q.h * (.97 + .06 * TM.noise(i, 3)); else if (q.kind === 'twin') h = q.h * Math.max(Math.pow(Math.max(0, 1 - Math.abs(u - .38) / .3), 1.1), .86 * Math.pow(Math.max(0, 1 - Math.abs(u - .6) / .32), 1.1)); else h = q.h * Math.pow(e, .5) * (.35 + .65 * TM.fbm(i * .16 + (q.seed || 1) * 7, 2, 4) * 1.4); const x = Math.sin(az) * R, z = -Math.cos(az) * R, f = q.haze === undefined ? .55 : q.haze; P.push(x, -20, z, x, h * (q.snow || .7), z, x, h, z); const ar = az * R * .001 + (q.seed || 1) * 3.7; X.push(ar, 0, ar, h * (q.snow || .7) * .001, ar, h * .001); const s = TM.fbm(i * .5, (q.seed || 1) * 3, 3) - .5; for (const [t, w] of [[b0, Math.min(1, f + .3)], [b0, f], [q.snow ? sn : b0, f * .85]]) { C.push(t.r * (1 + s), t.g * (1 + s), t.b * (1 + s)); N.push(w); } if (i < n) { const a = k + i * 3; I.push(a, a + 3, a + 4, a, a + 4, a + 1, a + 1, a + 4, a + 5, a + 1, a + 5, a + 2); } } }
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); G.setAttribute('uv', new THREE.Float32BufferAttribute(X, 2)); G.setAttribute('hz', new THREE.Float32BufferAttribute(N, 1)); G.setIndex(I); const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexColors: true, uniforms: { ...U }, vertexShader: 'attribute float hz;varying vec3 vC,vP;varying float vH;varying vec2 vU;void main(){vU=uv;vC=color;vH=hz;vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: HEAD + 'varying vec3 vC,vP;varying float vH;varying vec2 vU;float H(vec2 p){vec4 a=texture2D(uNz,p*vec2(.62,.34)+vec2(p.y*.35,0.)),b=texture2D(uNz,p*vec2(1.9,1.1)-vec2(p.y*.8,0.));return abs(a.r*2.-1.)*.7+abs(b.g*2.-1.)*.3;}void main(){vec3 d=normalize(vP);float h=H(vU),gx=H(vU+vec2(.035,0.))-h,gy=H(vU+vec2(0.,.05))-h;vec3 t=vec3(-d.z,0.,d.x);vec3 n=normalize(vec3(-d.x,.6,-d.z)-t*gx*4.5-vec3(0.,gy*2.,0.));vec3 c=vC*(.72+.5*h)*(uAmbT*(.7+.3*h)+uSunC*max(dot(n,uSun)+.08,0.)*.95);float f=clamp(vH*(1.+.35*exp(-max(vP.y,0.)*.012))-.05,0.,1.);gl_FragColor=vec4(tone(mix(c,haze(d),f)),1.);}' }); const o = new THREE.Mesh(G, m); o.frustumCulled = false; o.visible = I.length > 0; return o; };

// ---------- water ----------
TM.waterMesh = W => { const C = TM.climate[W.spec.climate] || TM.climate.med, col = W.spec.waterCol || C.water || ['#0f4a5a', '#2f8a8c'], m = new THREE.ShaderMaterial({ uniforms: { ...U, wv: { value: TM.surf.wave }, a: { value: new THREE.Color(col[0]) }, s: { value: new THREE.Color(col[1]) }, sh: { value: new THREE.Color(C.shore || '#d8c494') }, lev: { value: W.level }, calm: { value: W.soft.some(q => q.type !== 'line') ? (W.spec.open || W.half > 1e9 ? 1 : .7) : .55 } }, defines: { Q: TM.Q }, vertexShader: 'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}', fragmentShader: HEAD + LIGHT + `
varying vec3 w;uniform sampler2D wv;uniform vec3 a,s,sh;uniform float lev,calm;
void main(){vec2 p=w.xz;vec3 V=cameraPosition-w;float D=length(V);V/=D;
 vec2 n=(texture2D(wv,p*.13+uT*vec2(.021,.013)).gb-.5)+(texture2D(wv,p.yx*.057-uT*vec2(.011,.017)).gb-.5)*1.3;
#if Q>=1
 n+=(texture2D(wv,p*.41+uT*vec2(-.03,.041)).gb-.5)*.6;
#endif
 float k=calm*1.1/(1.+D*.012);vec3 N=normalize(vec3(n.x*k,1.,n.y*k));
 vec2 cu=(p+uR.x)/(2.*uR.x);bool inn=max(abs(p.x),abs(p.y))<uR.x;vec4 cw=texture2D(uCity,cu);float gy=inn?cw.r*cw.r*uR.z+uR.y:-5.;float dep=gy>lev+.3?3.:max(lev-gy,0.);
 float sha=inn?sunAt(vec3(p.x,lev+.3,p.y),vec3(0.,1.,0.),cu):1.;
 vec3 R=reflect(-V,N);R.y=abs(R.y);vec3 rf=skyc(normalize(R+vec3(0.,.13,0.)))*.86;
#if Q>=2
 {float t=.8+texture2D(uNz,p*.83).a*1.1,hit=0.;vec3 rc=vec3(0.);for(int i=0;i<12;i++){vec3 X=vec3(p.x,lev,p.y)+R*t;vec2 q=(X.xz+uR.x)/(2.*uR.x);if(max(abs(X.x),abs(X.z))<uR.x){vec4 z=texture2D(uCity,q);float gz=z.r*z.r*uR.z+uR.y,top=gz+z.b*40.*smoothstep(.06,.4,z.g);float k2=smoothstep(-.12*t-.2,.1*t+.3,top-X.y)*smoothstep(.2,.7,top-lev);if(k2>.02){float w2=k2*(1.-hit);rc+=w2*(mix(vec3(.17,.21,.14),vec3(.38,.31,.22),smoothstep(.02,.12,z.b))*(uAmbT*.9+uSunC*(.25+.35*step(0.,dot(R.xz,-uSun.xz))))+uLampC*z.a*uNight*.25);hit+=w2;if(hit>.96)break;}}t*=1.4;}rf=rf*(1.-hit*.82)+rc*.82;}
#endif
 float f=.03+.97*pow(1.-max(dot(N,V),0.),5.);
 vec3 L=uAmbT*.75+uSunC*sha*max(uSun.y,0.)*.75;vec3 body=mix(mix(mix(sh*sh*.5,s,.35),s,smoothstep(.0,.55,dep)),a,smoothstep(.6,4.2,dep))*L;
 vec3 c=mix(body,rf,clamp(f,0.,1.));vec3 H=normalize(V+uSun);float sp=pow(max(dot(N,H),0.),420.)*9.+pow(max(dot(N,H),0.),70.)*.35;c+=uSunC*sp*sha;
 if(uNight>.01){c+=uLampC*uNight*cw.a*.35*(.6+n.x*2.);}
 if(inn&&dep<1.1&&calm>.8){float e=texture2D(uNz,p*.09+n*.05).a;float wv2=sin(dep*7.-uT*1.1+e*5.);float br=texture2D(uNz,p*.31+n*.1).g;float fo=smoothstep(.8,.05,dep)*smoothstep(.55,1.05,wv2*.45+.45+br*.55-.1)+smoothstep(.13,.02,dep+(br-.5)*.12)*.55;c=mix(c,vec3(.95)*(uAmbT+uSunC*sha*.8),clamp(fo,0.,1.)*.7);}
 gl_FragColor=vec4(tone(air(c,w)),1.);}` }), o = new THREE.Mesh(new THREE.PlaneGeometry(W.spec.dem ? 30000 : 8600, W.spec.dem ? 30000 : 8600).rotateX(-Math.PI / 2), m); mats.push(m); o.position.y = W.level; return o; };

// ---------- the hour: sun, moon, colours ----------
const hx = (...c) => c.map(q => new THREE.Color(q));
const KF = [ // sun height in degrees; sky top, horizon, sun side, sun colour (strength), ambient top, ambient below, exposure
  [-16, ['#071026', '#122040', '#152346'], [0, 0, 0], ['#566c9c', '#2c3246'], .47, 1],
  [-7, ['#162658', '#5a4a80', '#c2604a'], [0, 0, 0], ['#8391c6', '#5e4f62'], .7, .8],
  [-1, ['#34508f', '#e08a72', '#ff7434'], [1.5, .5, .15], ['#a9aeda', '#966a60'], .92, .6],
  [5, ['#3f69ac', '#f0b584', '#ff9a40'], [3.6, 1.72, .62], ['#b6bcdc', '#ad7c56'], 1.02, .46],
  [16, [0, 1, '#ffdca0'], [3.6, 2.7, 1.75], ['#c4cbe4', '#b08c62'], 1.16, .385],
  [42, [0, 1, '#fff3d8'], [3.6, 3.25, 2.8], ['#cbd2e4', '#b0946e'], 1.2, .34]];
TM.sunDir = (hour, la) => { const f = clamp(la === undefined ? 35 : la, -58, 58) / 57.2958, de = (f < 0 ? -1 : 1) * 14 / 57.2958, H = (hour - 12) * .261799, up = Math.sin(f) * Math.sin(de) + Math.cos(f) * Math.cos(de) * Math.cos(H), E = -Math.cos(de) * Math.sin(H), N = Math.sin(de) * Math.cos(f) - Math.cos(de) * Math.cos(H) * Math.sin(f); return new THREE.Vector3(E, up, -N).normalize(); };
TM.light = spec => ({ dir: TM.sunDir(16, spec.lat) }); // kept for callers of the old name
TM.setHour = (hour, spec) => { const C = TM.climate[spec.climate] || TM.climate.med, d = TM.sunDir(hour, spec.lat), el = Math.asin(d.y) * 57.2958; let i = 0; while (i < KF.length - 2 && el > KF[i + 1][0]) i++; const a = KF[i], b = KF[i + 1], t = clamp((el - a[0]) / (b[0] - a[0]), 0, 1), A = new THREE.Color(), B = new THREE.Color(); const col = q => typeof q === 'number' ? C.sky[q] : q, mx = (p, q, o, tint) => { A.set(col(p)); B.set(col(q)); o.copy(A).lerp(B, t); if (tint) { A.set(tint); o.lerp(A, .16 * clamp(el / 20, 0, 1)); } };
  mx(a[1][0], b[1][0], U.uTop.value); U.uTop.value.multiplyScalar(lerp(1, .82, clamp(el / 16, 0, 1))); mx(a[1][1], b[1][1], U.uHor.value); mx(a[1][2], b[1][2], U.uGlow.value); mx(a[3][0], b[3][0], U.uAmbT.value); mx(a[3][1], b[3][1], U.uAmbG.value); const am = lerp(a[4], b[4], t); U.uAmbT.value.multiplyScalar(am); U.uAmbG.value.multiplyScalar(am * .8); const ex = U.uExp.value = lerp(a[5], b[5], t), gn = clamp(.68 / ex, 1, 1.95); for (const k of ['uTop', 'uHor', 'uGlow']) U[k].value.multiplyScalar(gn);
  const sc = a[2].map((v, k) => lerp(v, b[2][k], t)), moon = 1 - smooth(-10, -5, el), st = smooth(-1.2, 2.5, el), ws = new THREE.Color(C.sun || '#fff0d8'); U.uDisc.value.copy(d); TM.uStar.value = 1 - smooth(-13, -4, el); U.uDay.value = smooth(-4, 3, el); if (el > -3) { U.uSun.value.copy(d); U.uSun.value.y = Math.max(U.uSun.value.y, .035); U.uSun.value.normalize(); U.uSunC.value.setRGB(sc[0] * st, sc[1] * st, sc[2] * st).multiply(ws.lerp(new THREE.Color(1, 1, 1), .5)); } else { U.uSun.value.copy(TM.uMoon.value); U.uSunC.value.setRGB(.21, .28, .45).multiplyScalar(moon); }
  { const q = AIR[spec.climate] || AIR.med, h = TM.hash(String(spec.id) + (spec.year / 40 | 0)), r = rng(h), k = r(), an = r() * 6.283, cir = r() < .3 ? .55 : 1; TM.uCl.value.set(q[0] + (k - .5) * .1 + .02 * Math.sin(hour * .7 + k * 9), .85); TM.uCo.value.set(r() * 40 + hour * .35, r() * 40, Math.cos(an) * cir, Math.sin(an) * cir); U.uClim.value.set(q[1], q[2], q[3], 0); }
  U.uNight.value = 1 - smooth(-5, 5, el); const late = hour < 4.5 || hour > 23 ? 1 : 0; U.uLit.value = el > 4 ? 0 : (late ? .2 : .58) * (1 - smooth(-2, 4, el)); U.uFog.value = 1 / ((C.fog || 780) * lerp(1, .8, smooth(20, 3, el)) * (spec.clear || 1)); return { el, dir: U.uSun.value, moon: el <= -3 }; };

// ---------- one picture of the whole city: ground height, crowding, roofs, lamp light; and long shadows ----------
TM.CityBake = class { constructor(W) { this.W = W; const h = W.half, n = this.n = clamp(Math.ceil(h * 2 / 1), 256, W.half > 1200 && TM.Q > 1 ? 1536 : TM.Q > 1 ? 1024 : 768); this.c = h * 2 / n; const T = this.T = new Float32Array(n * n), H = this.H = new Float32Array(n * n); let lo = 1e9, hi = -1e9; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const y = W.height((i + .5) * this.c - h, (j + .5) * this.c - h); T[j * n + i] = H[j * n + i] = y; if (y < lo) lo = y; if (y > hi) hi = y; } this.lo = Math.min(lo, -5) - 1; this.hi = hi; }
  at(x, z) { const n = this.n, i = (x + this.W.half) / this.c | 0, j = (z + this.W.half) / this.c | 0; return i < 0 || j < 0 || i >= n || j >= n ? -1 : j * n + i; }
  rect(x, z, rot, w, d, y) { const c = Math.cos(rot), s = Math.sin(rot), e = this.c * .7, nu = Math.max(1, Math.ceil(w / e)), nv = Math.max(1, Math.ceil(d / e)); for (let a = 0; a <= nu; a++) for (let b = 0; b <= nv; b++) { const u = (a / nu - .5) * (w - .4), v = (b / nv - .5) * (d - .4), k = this.at(x + u * c + v * s, z - u * s + v * c); if (k >= 0 && this.H[k] < y) this.H[k] = y; } }
  tris(g) { const { p, i: I } = g, h = this.W.half, c = this.c, n = this.n; for (let q = 0; q < I.length; q += 3) { const a = I[q] * 3, b = I[q + 1] * 3, e = I[q + 2] * 3, ax = (p[a] + h) / c, az = (p[a + 2] + h) / c, bx = (p[b] + h) / c, bz = (p[b + 2] + h) / c, ex = (p[e] + h) / c, ez = (p[e + 2] + h) / c, x0 = Math.max(0, Math.min(ax, bx, ex) | 0), x1 = Math.min(n - 1, Math.max(ax, bx, ex) | 0), z0 = Math.max(0, Math.min(az, bz, ez) | 0), z1 = Math.min(n - 1, Math.max(az, bz, ez) | 0), D = (bz - ez) * (ax - ex) + (ex - bx) * (az - ez); if (Math.abs(D) < .02) { const Y = Math.max(p[a + 1], p[b + 1], p[e + 1]); if ((x1 - x0) * (z1 - z0) < 3) for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) if (this.H[z * n + x] < Y) this.H[z * n + x] = Y; continue; } for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) { const u = ((bz - ez) * (x + .5 - ex) + (ex - bx) * (z + .5 - ez)) / D, v = ((ez - az) * (x + .5 - ex) + (ax - ex) * (z + .5 - ez)) / D; if (u < -.02 || v < -.02 || u + v > 1.02) continue; const Y = p[a + 1] * u + p[b + 1] * v + p[e + 1] * (1 - u - v); if (this.H[z * n + x] < Y) this.H[z * n + x] = Y; } } }
  finish(lamps) { const n = this.n, N = n * n, T = this.T, H = this.H; let hi = this.hi; for (let i = 0; i < N; i++) if (H[i] > hi) hi = H[i]; this.R = this.hi - this.lo + 1; this.S = hi - this.lo + 2; let A = new Float32Array(N), B = new Float32Array(N), F = new Float32Array(N); for (let i = 0; i < N; i++) { const q = H[i] - T[i]; A[i] = q > 2 ? 1 : 0; B[i] = q > 2 ? Math.min(q, 40) : 0; }
    const blur = (a, r) => { const o = new Float32Array(N), w = 1 / (2 * r + 1); for (let y = 0; y < n; y++) { let s = 0; const k = y * n; for (let x = -r; x <= r; x++) s += a[k + clamp(x, 0, n - 1)]; for (let x = 0; x < n; x++) { o[k + x] = s * w; s += a[k + Math.min(n - 1, x + r + 1)] - a[k + Math.max(0, x - r)]; } } const q = new Float32Array(N); for (let x = 0; x < n; x++) { let s = 0; for (let y = -r; y <= r; y++) s += o[clamp(y, 0, n - 1) * n + x]; for (let y = 0; y < n; y++) { q[y * n + x] = s * w; s += o[Math.min(n - 1, y + r + 1) * n + x] - o[Math.max(0, y - r) * n + x]; } } return q; };
    const r = Math.max(1, Math.round(4 / this.c)), a1 = blur(blur(A, r), r), b1 = blur(blur(B, r), r); this.lampMap = F; const RL = 14; for (const l of lamps) { const R = Math.ceil(RL / this.c), ci = (l.x + this.W.half) / this.c, cj = (l.z + this.W.half) / this.c, y = l.y; for (let dj = -R; dj <= R; dj++) for (let di = -R; di <= R; di++) { const i = (ci | 0) + di, j = (cj | 0) + dj; if (i < 0 || j < 0 || i >= n || j >= n) continue; const ex = i + .5 - ci, ez = j + .5 - cj, d = Math.hypot(ex, ez) * this.c; if (d > RL) continue; let ok = 1; const st = Math.ceil(d / this.c); for (let k = 1; k < st && ok; k++) { const q = (cj + ez * k / st | 0) * n + (ci + ex * k / st | 0); if (H[q] > y + .4 && H[q] - T[q] > 1.6) ok = 0; } if (!ok) continue; const f = 1 - d / RL, v = f * f * (l.k || 1), q = j * n + i; F[q] = Math.min(1, F[q] + v * .8); } }
    F = blur(F, 1); const o = new Uint8Array(N * 4); for (let i = 0; i < N; i++) { o[i * 4] = Math.sqrt((T[i] - this.lo) / this.R) * 255; o[i * 4 + 1] = clamp(a1[i] * 1.15, 0, 1) * 255; o[i * 4 + 2] = clamp(a1[i] > .02 ? b1[i] / a1[i] / 40 : 0, 0, 1) * 255; o[i * 4 + 3] = clamp(Math.sqrt(F[i]), 0, 1) * 255; }
    this.tex = dtex(o, n, n, { clamp: 1 }); this.sd = [new Uint8Array(N), new Uint8Array(N)]; this.st = this.sd.map(d => dtex(d, n, n, { clamp: 1, f: THREE.RedFormat })); this.cur = 0; this.I = new Float32Array(N); this.job = null; U.uCity.value = this.tex; U.uR.value.set(this.W.half, this.lo, this.R, this.S); U.uCells.value.set(1 / n, this.c); }
  // long shadows: walk away from the sun line by line; a few lines each frame while the sun moves
  start(dir) { this.dir = dir.clone(); this.job = { k: 0 }; }
  step(lines) { const J = this.job; if (!J) return false; const n = this.n, H = this.H, I = this.I, d = this.dir, ax = Math.abs(d.x) >= Math.abs(d.z), mj = ax ? d.x : d.z, mn = ax ? d.z : d.x, s = mj > 0 ? 1 : -1, sl = mn / Math.abs(mj || 1e-6), drop = this.c * Math.hypot(1, sl) * Math.max(d.y, .06) / Math.hypot(d.x, d.z || 1e-6), out = this.sd[1 - this.cur], lo = this.lo, q = 255 / this.S; const end = Math.min(n, J.k + lines); for (; J.k < end; J.k++) { const L = s > 0 ? n - 1 - J.k : J.k, U0 = L + s; for (let m = 0; m < n; m++) { const c = ax ? m * n + L : L * n + m; let v = -1e3; if (J.k > 0) { const f = m + sl, a = Math.floor(f), t = f - a, m0 = clamp(a, 0, n - 1), m1 = clamp(a + 1, 0, n - 1), c0 = ax ? m0 * n + U0 : U0 * n + m0, c1 = ax ? m1 * n + U0 : U0 * n + m1, v0 = Math.max(H[c0], I[c0]), v1 = Math.max(H[c1], I[c1]); v = v0 + (v1 - v0) * t - drop; } I[c] = v; out[c] = clamp(((v > this.T[c] + .2 ? v : lo) - lo) * q, 0, 255); } } if (J.k >= n) { this.job = null; this.cur = 1 - this.cur; this.st[this.cur].needsUpdate = true; U.uShH.value = this.st[this.cur]; return true; } return false; }
  all(dir) { this.start(dir); this.step(this.n); }
  dispose() { this.tex && this.tex.dispose(); this.st && this.st.forEach(t => t.dispose()); }
};
}
