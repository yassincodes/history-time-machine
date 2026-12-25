// earth.js — the opening globe: a satellite picture of the Earth on a sphere, seen from space, like the start of a globe program.
// Every pixel is one ray against one sphere, so the edge stays round at any distance. hist.js writes the city names over it.
{
const TM = window.TM, R = Math.PI / 180, { sin, cos, sqrt, atan2, asin, max } = Math;
const VS = `#version 300 es
in vec2 p;void main(){gl_Position=vec4(p,0.,1.);}`, FS = `#version 300 es
precision highp float;uniform vec2 uS,uC,uT;uniform vec4 uV;uniform float uK,uF,uD,uL;uniform sampler2D tE,tH;out vec4 o;
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 turn(vec3 v){float y=v.y*uV.z+v.z*uV.w,z=v.z*uV.z-v.y*uV.w;return vec3(v.x*uV.x+z*uV.y,y,z*uV.x-v.x*uV.y);}
float star(vec3 d,float n){vec3 a=abs(d);vec2 q=a.x>a.y&&a.x>a.z?d.yz/a.x:a.y>a.z?d.xz/a.y:d.xy/a.z;q=q*n+100.;vec2 i=floor(q);float r=h2(i);vec2 c=vec2(h2(i+7.1),h2(i+3.7))*.6+.2;return step(.93,r)*smoothstep(.09,.0,length(fract(q)-c))*fract(r*97.);}
void main(){vec2 px=vec2(gl_FragCoord.x,uS.y-gl_FragCoord.y)/uK;vec3 d=normalize(vec3((px.x-uC.x)/uF,(uC.y-px.y)/uF,-1.));
float b=uD*d.z,c=uD*uD-1.,q=b*b-c,e=sqrt(max(0.,uD*uD-b*b));vec3 sky=vec3(.012,.02,.045);
if(q<0.||b>0.){vec3 w=turn(d);sky+=vec3(.85,.92,1.)*(star(w,38.)+.55*star(w.zxy,75.));}
float g=max(0.,e-1.),glow=exp(-g*30.)*.5+exp(-g*8.)*.13;sky+=vec3(.25,.55,1.)*glow*step(b,0.);
float cov=b<0.?smoothstep(0.,1.,(1.-e)*uF/sqrt(c)+.5):0.;if(cov<=0.){o=vec4(sky,1.);return;}
vec3 n=normalize(vec3(0,0,uD)+d*(-b-sqrt(max(0.,q)))),w=turn(n);
vec2 uv=vec2(atan(w.x,w.z)/6.2831853+.5,asin(clamp(w.y,-1.,1.))/3.14159265+.5);
vec2 dx=dFdx(uv),dy=dFdy(uv);dx.x-=floor(dx.x+.5);dy.x-=floor(dy.x+.5);
vec3 s=mix(vec3(.02,.09,.2),textureGrad(tE,uv,dx,dy).rgb,uT.x);
if(uT.x>0.){s=pow(s,vec3(.86))*1.08;float sea=smoothstep(.02,.16,s.b-max(s.r,s.g*.86));s=mix(s,s*vec3(.72,1.12,1.18)+vec3(0.,.018,.035),sea);
float t=1./2048.*1.3,H=textureGrad(tH,uv,dx,dy).r;vec2 gr=vec2(textureGrad(tH,uv+vec2(t,0.),dx,dy).r-H,textureGrad(tH,uv+vec2(0.,t*2.),dx,dy).r-H);
s*=1.+clamp(dot(gr,vec2(1.6,-1.6)),-.45,.5)*uT.y*(1.-sea);
s*=1.+uL*(1.-sea*.8)*(ns(w*420.)*.5+ns(w*1300.)*.32+ns(w*3900.)*.18-.5);}
float f=max(0.,dot(n,-d));vec3 L=normalize(vec3(-.45,.5,.85));float lit=.62+.48*max(0.,dot(n,L));
vec3 r=reflect(d,n);s*=lit;s+=vec3(.25,.55,1.)*pow(1.-f,3.2)*.5;
s+=vec3(.8,.9,1.)*pow(max(0.,dot(r,L)),18.)*.07;o=vec4(mix(sky,s,cov),1.);}`;

// what the eye sees: G {x lon, y lat}, k pixels per degree in the middle, cx cy the middle, f the lens
const view = TM.earthView = (G, k, w, h, cx, cy) => {
  const f = max(w, h) * 1.5, D = 1 + f / (k / R), a = G.x * R, sp = sin(G.y * R), cp = cos(G.y * R), out = [0, 0, 0];
  const at = (lo, la, all) => { const l = la * R, d = lo * R - a, c = cos(l), s = sin(l), t = c * cos(d); let x = c * sin(d), y = s * cp - t * sp, z = s * sp + t * cp; if (z * D < 1 || !all && z - 1 / D < .12 * (1 - 1 / D)) { if (!all) return null; const m = sqrt(1 - 1 / (D * D)), q = Math.hypot(x, y) || 1; if (z * D < 1) { x *= m / q; y *= m / q; z = 1 / D; } } const u = f / (D - z); out[0] = cx + x * u; out[1] = cy - y * u; out[2] = z; return out; };
  const from = (px, py) => { const x = (px - cx) / f, y = (cy - py) / f, n = 1 / sqrt(x * x + y * y + 1), b = -D * n, q = b * b - D * D + 1; if (q < 0) return null; const t = -b - sqrt(q), X = x * n * t, Y = y * n * t, Z = D - n * t, S = Y * cp + Z * sp; return [((G.x + atan2(X, Z * cp - Y * sp) / R) % 360 + 540) % 360 - 180, asin(Math.min(1, max(-1, S))) / R]; };
  return { at, from, f, D, r: f / sqrt(D * D - 1), cx, cy, w, h }; };

// the flat map, the one the machine opens with: the same questions, answered on a plain sheet that goes round
TM.flatView = (G, k, w, h, cx, cy) => { const out = [0, 0, 1], t = d => ((d % 360) + 540) % 360 - 180;
  return { flat: 1, k, x: G.x, y: G.y, cx, cy, w, h, at: (lo, la) => { out[0] = cx + t(lo - G.x) * k; out[1] = cy - (la - G.y) * k; return out; }, from: (px, py) => { const la = G.y - (py - cy) / k; return Math.abs(la) > 90 ? null : [t(G.x + (px - cx) / k), la]; } }; };

let gl = null, U = null, cv = null, dead = 0, tick = null; const on = [0, 0];
const make = () => { try { gl = cv.getContext('webgl2', { alpha: false, antialias: false, depth: false, powerPreference: 'low-power' }); if (!gl) throw 0;
  const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(x)); gl.attachShader(p, x); }
  gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error('link'); gl.useProgram(p); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const l = gl.getAttribLocation(p, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
  U = {}; for (const n of ['uS', 'uC', 'uT', 'uV', 'uK', 'uF', 'uD', 'uL', 'tE', 'tH']) U[n] = gl.getUniformLocation(p, n); gl.uniform1i(U.tE, 0); gl.uniform1i(U.tH, 1); on[0] = on[1] = 0;
  ['img/earth.jpg', 'img/earth-height.jpg'].forEach((u, i) => { const m = new Image(), G = gl; m.onload = () => { if (gl !== G || G.isContextLost()) return; let s = m; const M = G.getParameter(G.MAX_TEXTURE_SIZE); if (m.width > M) { s = document.createElement('canvas'); s.width = M; s.height = M / 2; s.getContext('2d').drawImage(m, 0, 0, M, M / 2); } G.activeTexture(G.TEXTURE0 + i); G.bindTexture(G.TEXTURE_2D, G.createTexture()); G.pixelStorei(G.UNPACK_FLIP_Y_WEBGL, true); G.texImage2D(G.TEXTURE_2D, 0, G.RGB, G.RGB, G.UNSIGNED_BYTE, s); G.generateMipmap(G.TEXTURE_2D); G.texParameteri(G.TEXTURE_2D, G.TEXTURE_MIN_FILTER, G.LINEAR_MIPMAP_LINEAR); G.texParameteri(G.TEXTURE_2D, G.TEXTURE_WRAP_S, G.REPEAT); const X = G.getExtension('EXT_texture_filter_anisotropic'); if (X) G.texParameterf(G.TEXTURE_2D, X.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, G.getParameter(X.MAX_TEXTURE_MAX_ANISOTROPY_EXT))); on[i] = 1; tick(); }; m.src = u; });
} catch (e) { if (e) console.warn('globe', e); gl = null; dead = 1; } };
TM.earthStart = (c, redraw) => { cv = c; tick = redraw; make(); if (dead) cv.hidden = true; cv.addEventListener('webglcontextlost', e => { e.preventDefault(); gl = null; dead = 1; cv.hidden = true; tick(); }); cv.addEventListener('webglcontextrestored', () => { dead = 0; cv.hidden = false; make(); if (dead) cv.hidden = true; tick(); }); };
// draws the ball; false means there is no graphics card to do it, and hist.js draws a plain one
TM.earthDraw = (V, G, d) => { if (!gl) return false; const W = max(1, Math.round(V.w * d)), H = max(1, Math.round(V.h * d)); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; } gl.viewport(0, 0, W, H); gl.uniform2f(U.uS, W, H); gl.uniform2f(U.uC, V.cx, V.cy); gl.uniform1f(U.uK, d); gl.uniform1f(U.uF, V.f); gl.uniform1f(U.uD, V.D); gl.uniform4f(U.uV, cos(G.x * R), sin(G.x * R), cos(G.y * R), sin(G.y * R)); const px = V.f / (V.D - 1) * R; gl.uniform2f(U.uT, on[0], on[1] * 2.2); gl.uniform1f(U.uL, Math.min(.34, max(0, (px - 7) / 60))); gl.drawArrays(gl.TRIANGLES, 0, 3); return on[0] === 1; };
}
