import re
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    open(f,'w').write(s)
sub('life.js',[
 ("h: kid ? .56 + r() * .18 : (f ? .92 : .985) + r() * .08 - (old ? .03 : 0), kid,","h: kid ? .56 + r() * .18 : (f ? .92 : .985) + r() * .08 - (old ? .03 : 0), kid, fem: f, aged: old,"),
 ("if (close && !p.shy) {","if (p.hold) p.idle = 1; else if (close && !p.shy) {"),
 ("    p.sw = lerp(p.sw || 0, sw,","    if (p.hold) { if (p.hy === undefined) p.hy = yaw; let d = Math.atan2(x - X, z - Z) - p.hy; d = Math.atan2(Math.sin(d), Math.cos(d)); p.hy += d * Math.min(1, dt * 5); if (!p.seat || !p.seat.sit) yaw = p.hy; sw = 0; if (ps === POSE.walk) ps = POSE.talk; } else p.hy = undefined; // someone is talking with them: stand still and look at the visitor\n    p.sw = lerp(p.sw || 0, sw,"),
 ("p.X = X; p.Z = Z; const D","p.X = X; p.Y = Y; p.Z = Z; const D"),
 ("p.off = k >= act; });","p.off = k >= act && !p.hold; });"),
])
sub('guide.js',[
 ("  const more = el('div', null, 'g-more')","  if (o.know) box.append(el('h3', 'Life in this year'), o.know);\n  const more = el('div', null, 'g-more')"),
])
sub('index.html',[
 ('<script src="city.js"></script>','<script src="talk.js"></script>\n<script src="city.js"></script>'),
 ('  <div id="foot">','  <button id="meet" hidden></button>\n  <div id="foot">'),
 ('  <div id="card" role="dialog"','''  <section id="talk" aria-labelledby="tname" hidden>
    <header><h2 id="tname"></h2><p id="twork"></p><p>Imagined character, voiced by AI from the city guide</p><button id="tnotes">What this person knows</button><button id="tx" aria-label="End the talk">×</button></header>
    <div id="tlog" aria-live="polite"></div>
    <div id="tback" hidden></div>
    <div id="task"></div>
    <form id="tform"><input id="tin" type="text" maxlength="500" autocomplete="off" enterkeyhint="send" dir="auto" placeholder="Say something, in any language" aria-label="Your words"><button id="tgo" type="submit">Say</button></form>
  </section>
  <div id="card" role="dialog"'''),
 ('Twenty cities, among them Rome, Athens, Giza, Baghdad, Kairouan, Istanbul, Beijing, Paris and Tenochtitlan, have their own landmarks, each shown only in its own years.','Thirty-one cities, among them Rome, Athens, Giza, Baghdad, Istanbul, Beijing, Paris and Tenochtitlan, have their own landmarks, each shown only in its own years. Walk up to people in the street and chat with them: imagined characters, voiced by AI, who know only what was known there in that year.'),
 (' Like Street View for the past.',' Like Street View for the past.'),
])
sub('talk.js',[("#meet{pointer-events:auto;max-width:min(330px,calc(100vw - 24px));margin-inline:auto;text-align:center;line-height:1.2;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n#foot #meet{background:var(--enamel);color:var(--ink);box-shadow:0 3px 0 #0004;height:52px;border-radius:26px}",
 "#meet{position:absolute;z-index:1;right:12px;bottom:calc(76px + env(safe-area-inset-bottom,0px));max-width:calc(100vw - 168px);min-height:52px;padding:7px 20px;border-radius:26px;background:var(--enamel);color:var(--ink);font-weight:600;line-height:1.25;text-align:start;box-shadow:0 3px 0 #0004}#meet small{display:block;font-weight:400;font-size:14px;color:#47625f}"),
 ("#street.talking #foot,","#street.talking #meet,#street.talking #foot,")])
sub('app.js',[
 ("in: S.inside && view && view.world ? [view.P.x, view.P.z, view.yaw] : null });","in: S.inside && view && view.world ? [view.P.x, view.P.z, view.yaw] : null }); // the talk itself is only kept across a reload, never stored"),
 ("P.set(e.pointerId, { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, w: left });","P.set(e.pointerId, { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, w: left, t: e.timeStamp });"),
 ("  cv.onpointerup = cv.onpointercancel = e => { const p = P.get(e.pointerId); P.delete(e.pointerId); if (p && p.w) home(); };","  cv.onpointerup = cv.onpointercancel = e => { const p = P.get(e.pointerId); P.delete(e.pointerId); if (p && p.w) home(); if (p && e.type === 'pointerup' && !S.chat && e.timeStamp - p.t < 450 && Math.hypot(e.clientX - p.x0, e.clientY - p.y0) < 9) { const q = pickFolk(e.clientX, e.clientY); if (q) meet(q); } };"),
 ("Tap a landmark name for its story.'","Tap a person to talk, or a landmark name for its story.'"),
 ("and hold Shift to run.'","and hold Shift to run. Walk up to people to talk with them.'"),
 ("mini = $('mini').firstElementChild.getContext('2d'); S.fps = null;","mini = $('mini').firstElementChild.getContext('2d'); endTalk(); TM.talk.load(S.v); S.fps = null;"),
 ("const f = clamp(mv.f + (keys.f || 0) - (keys.b || 0), -1, 1), s = clamp(mv.s + (keys.r || 0) - (keys.l || 0), -1, 1);","let f = clamp(mv.f + (keys.f || 0) - (keys.b || 0), -1, 1), s = clamp(mv.s + (keys.r || 0) - (keys.l || 0), -1, 1); if (S.chat) { s = 0; f = aim(dt); }"),
 ("S.n++; S.auto.frame(real); if (S.n % 15 === 0) {","S.n++; if (!S.chat) { S.auto.frame(real); if (S.n % 8 === 0) offer(); } if (S.n % 15 === 0) {"),
 ("$('leave').onclick = () => { S.inside = false;","$('leave').onclick = () => { endTalk(); S.inside = false;"),
 ("const tour = async more => { const v = S.v, y = S.y; await TM.guide.city(v);","const tour = async more => { const v = S.v, y = S.y; await Promise.all([TM.guide.city(v), TM.talk.load(v)]);"),
 ("if (S.v !== v || S.y !== y || !S.inside) return; const go","if (S.v !== v || S.y !== y || !S.inside || S.chat) return; const N = TM.talk.notes(v, y); const go"),
 ("go: go(l) })), more }));","go: go(l) })), more, know: N.rich ? TM.talk.sheet(N, y) : null }));"),
 ("{ const st = el('style', TM.guide.css);","{ const st = el('style', TM.guide.css + TM.talk.css);"),
 ("if (old && old.in && window.claude && window.claude.hot && old.hot) travel(false).then(() => view && view.put(old.in[0], old.in[1], old.in[2]));","if (old && old.in && window.claude && window.claude.hot && old.hot) travel(false).then(async () => { if (!view) return; view.put(old.in[0], old.in[1], old.in[2]); if (old.chat && old.chat.who) { await Promise.all([TM.guide.city(S.v), TM.talk.load(S.v)]); card(null); openTalk(null, old.chat); } });"),
 ("hot.snapshot(() => ({ ...state(), hot: 1 }))","hot.snapshot(() => ({ ...state(), hot: 1, chat: S.chat ? { who: S.chat.who, turns: S.chat.turns, used: [...S.chat.used], draft: $('tin').value } : null }))"),
 ("// ---------- start ----------","""// ---------- talking with people ----------
const folk = () => view && view.world && view.world.folk && view.world.folk.P || [], can = p => p.on && !p.kid && !p.off && p.X !== undefined;
const facing = max => { let b = null, m = 1e9; const fx = -Math.sin(view.yaw), fz = -Math.cos(view.yaw); for (const p of folk()) { if (!can(p)) continue; const dx = p.X - view.P.x, dz = p.Z - view.P.z, d = Math.hypot(dx, dz) || 1, c = (dx * fx + dz * fz) / d; if (d > max || c < .72) continue; const k = d * (2 - c); if (k < m) { m = k; b = p; } } return b; };
const pickFolk = (x, y) => { let b = null, m = 1e9; const w = innerWidth, h = innerHeight; for (const p of folk()) { if (!can(p)) continue; const d = Math.hypot(p.X - view.P.x, p.Z - view.P.z); if (d > 12) continue; V3.set(p.X, p.Y + p.h * .95, p.Z).project(view.cam); if (V3.z > 1) continue; const X = (V3.x + 1) / 2 * w, Yc = (1 - V3.y) / 2 * h, r = h * .95 / Math.max(1, d) * .62; if (Math.abs(X - x) < Math.max(26, r * .5) && Math.abs(Yc - y) < Math.max(34, r)) { const k = d + Math.abs(X - x) / 40; if (k < m) { m = k; b = p; } } } return b; };
const notesNow = () => { const k = S.y + '|' + (S.v && S.v.n) + '|' + !!(TM.guide.idOf(S.v) && TM.guide.cities[TM.guide.idOf(S.v)]); if (!S.N || S.N.k !== k || !S.N.rich) { S.N = TM.talk.notes(S.v, S.y); S.N.k = k; } return S.N; };
const cast = p => TM.talk.cast(p, spec, notesNow(), info.level === 'wild');
// a button appears when you stand before someone
const offer = () => { const b = $('meet'), p = $('card').hidden && $('hour').hidden ? facing(4.8) : null; if (p === S.near) return; S.near = p; b.hidden = !p; if (!p) return; const w = cast(p); b.textContent = w.name ? 'Talk to ' + w.name : 'Talk'; b.append(el('small', w.role)); };
$('meet').onclick = () => { if (S.near) meet(S.near); };
const meet = async p => { if (S.chat || S.wait) return; S.wait = 1; p.hold = 1; await Promise.all([TM.guide.city(S.v), TM.talk.load(S.v)]).catch(() => { }); S.wait = 0; if (!S.inside) { p.hold = 0; return; } openTalk(p, p.chat || { who: cast(p), turns: [], used: [] }); };
const openTalk = (p, c) => { card(null); $('hour').hidden = true; $('bhour').setAttribute('aria-expanded', false); const C = S.chat = { p, who: c.who, turns: c.turns, used: new Set(c.used), ctl: null, N: notesNow(), t: 0 }; if (p) p.chat = C; $('street').classList.add('talking'); $('talk').hidden = false; S.near = null; $('meet').hidden = true; $('tname').textContent = TM.talk.title(C.who); $('twork').textContent = C.who.work || ''; $('twork').hidden = !C.who.work; back(false); $('tlog').textContent = ''; say('say', C.N.rich ? `Ask about life here in ${TM.yearText(S.y)}. They know what was known then, and nothing after.` : `Ask about life here in ${TM.yearText(S.y)}. We have few sources for this place, so expect some "I don't know".`); for (const t of C.turns) say(t.me ? 'you' : 'they', t.text); chips(); $('tin').value = c.draft || ''; busyTalk(false); if (!matchMedia('(pointer:coarse)').matches) $('tin').focus(); };
const endTalk = () => { const C = S.chat; S.near = null; $('meet').hidden = true; if (!C) return; if (C.ctl) C.ctl.abort(); S.chat = null; if (C.p) { C.p.hold = 0; C.p.shy = 1; C.p.idle = 0; } $('talk').hidden = true; $('street').classList.remove('talking', 'typing'); $('tin').blur(); if (view) view.pitch = 0; };
$('tx').onclick = endTalk;
const say = (k, x) => { const e = el('p', x, k), L = $('tlog'); e.dir = 'auto'; L.append(e); L.scrollTop = L.scrollHeight; return e; };
// turn to the person, step up to them, and keep their face above the panel
const aim = dt => { const C = S.chat, p = C.p; C.t += dt; if (!p || C.t > 4 || p.X === undefined) return 0; const dx = p.X - view.P.x, dz = p.Z - view.P.z, d = Math.hypot(dx, dz), w = innerWidth, h = innerHeight, low = h <= 480, k = Math.min(1, dt * 5); let a = Math.atan2(-dx, -dz) + (low ? .38 : 0) - view.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); view.yaw += a * k; view.pitch += ((w < 860 && !low ? -.34 : -.04) - view.pitch) * k; return d > 3 && Math.abs(a) < .3 + (low ? .4 : 0) ? .7 : 0; };
const arab = C => { const t = C.turns.filter(t => t.me).pop(); return !!t && /[\\u0600-\\u06ff]/.test(t.text); };
const chips = () => { const C = S.chat, D = $('task'); D.textContent = ''; if (!sample) return; for (const [t, q] of TM.talk.asks(C.N, arab(C), C.used).slice(0, 6)) { const b = el('button', q); b.type = 'button'; b.dir = 'auto'; b.onclick = () => { if (C.ctl) return; C.used.add(t); send(q); }; D.append(b); } D.scrollLeft = 0; };
const busyTalk = on => { $('tgo').textContent = on ? 'Stop' : 'Say'; for (const b of $('task').children) b.disabled = on; };
const OOPS = { rate_limited: 'Claude is at its limit for now. Wait a little, then try again.', not_granted: 'The people here can only answer if you allow this page to use Claude. Reopen the page to be asked again.', refused: 'They would rather not talk about that. Try something else.', session_expired: 'You are signed out of Claude. Sign in again, then come back.', sampling_disabled: 'Claude is not available on this account, so nobody can answer here.' };
const send = async text => { const C = S.chat; text = String(text).trim(); if (!C || !text || C.ctl) return; if (!sample) { say('say', 'Nobody can answer in this view. Open the page while signed in to Claude.'); return; } back(false); C.turns.push({ me: true, text }); say('you', text); const b = say('they wait', `${C.who.name || 'They'} ${C.who.name ? 'is' : 'are'} thinking…`), ctl = C.ctl = new AbortController(), L = $('tlog'), slow = setTimeout(() => { if (b.classList.contains('wait')) b.textContent += ' The first words can take up to a minute.'; }, 9000); busyTalk(true); $('tin').value = '';
  const put = x => { const end = L.scrollHeight - L.scrollTop - L.clientHeight < 60; b.classList.remove('wait'); b.textContent = x.replace(/<\\/?visitor>/g, ''); if (end) L.scrollTop = L.scrollHeight; };
  try { const X = { who: C.who, v: S.v, y: S.y, notes: C.N, pos: { x: view.P.x, z: view.P.z }, hour: view.now, labels: view.world.labels }; const r = await sample(TM.talk.input(X, C.turns), { cache: false, signal: ctl.signal, onText: ({ text: t }) => { if (S.chat === C) put(t); } }); const t = r.text.replace(/<\\/?visitor>/g, '').trim() + (r.truncated ? '…' : ''); C.turns.push({ me: false, text: t }); if (S.chat === C) put(t); }
  catch (e) { const code = e && e.code || 'upstream_error'; C.turns.pop(); if (S.chat === C) { if (code === 'cancelled') { b.remove(); $('tin').value = $('tin').value || text; } else { b.className = 'say'; b.textContent = OOPS[code] || 'The answer did not arrive.'; if (!OOPS[code] || code === 'rate_limited') { const a = el('button', 'Try again', 'again'); a.type = 'button'; a.onclick = () => { const q = a.previousElementSibling && a.previousElementSibling.previousElementSibling; if (q && q.classList.contains('you')) q.remove(); b.remove(); a.remove(); send(text); }; L.append(a); L.scrollTop = L.scrollHeight; } } } }
  finally { clearTimeout(slow); C.ctl = null; if (S.chat === C) { busyTalk(false); chips(); } } };
$('tform').onsubmit = e => { e.preventDefault(); const C = S.chat; if (!C) return; if (C.ctl) return C.ctl.abort(); const t = $('tin').value; if (matchMedia('(pointer:coarse)').matches) $('tin').blur(); send(t); };
const back = on => { const B = $('tback'), C = S.chat; B.hidden = !on; $('tlog').hidden = on; $('task').hidden = on; $('tnotes').textContent = on ? 'Back to the talk' : 'What this person knows'; B.textContent = ''; if (on) { B.append(el('p', `These notes, all from sources, are what they can draw on in ${TM.yearText(S.y)}. The person, the name and the way of speaking are imagined.`), TM.talk.sheet(C.N, S.y, { all: 1, past: 1 })); B.scrollTop = 0; } };
$('tnotes').onclick = () => back($('tback').hidden);
// on a phone the keyboard covers the lower half: move the panel to the top while typing
{ const I = $('tin'), st = $('street'); let H0 = 0, W0 = 0, off = 0; const fitTalk = () => { if (innerWidth !== W0) { W0 = innerWidth; H0 = 0; } H0 = Math.max(H0, innerHeight); const vv = window.visualViewport, h = Math.min(innerHeight, vv ? vv.height : 1e9); st.style.setProperty('--th', Math.round(h < H0 * .82 ? h - 16 : H0 * .48) + 'px'); const L = $('tlog'); L.scrollTop = L.scrollHeight; };
  I.onfocus = () => { clearTimeout(off); if (!matchMedia('(pointer:coarse)').matches) return; back(false); fitTalk(); st.classList.add('typing'); scrollTo(0, 0); setTimeout(fitTalk, 400); }; I.onblur = () => { off = setTimeout(() => { st.classList.remove('typing'); scrollTo(0, 0); const L = $('tlog'); L.scrollTop = L.scrollHeight; }, 120); }; I.onkeydown = e => { e.stopPropagation(); if (e.key === 'Escape') endTalk(); }; addEventListener('resize', fitTalk); if (window.visualViewport) visualViewport.addEventListener('resize', fitTalk); fitTalk(); }

// ---------- start ----------"""),
])
