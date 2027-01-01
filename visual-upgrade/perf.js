// Frame-rate meter. Opens only with ?perf=1 (a minute of whatever you do) or ?perf=auto (a fixed route, the same on every version).
// ?perf=sync runs the same route without waiting for the screen: every frame ends only when the graphics chip has finished it. Works in a hidden window too.
export function perfHud(ren, T, mode) {
  const gl = ren.getContext(), ext = gl.getExtension('WEBGL_debug_renderer_info'), gpu = gl.getParameter(ext ? ext.UNMASKED_RENDERER_WEBGL : gl.RENDERER);
  const box = document.createElement('div'), text = document.createElement('pre'), copy = document.createElement('button');
  box.style.cssText = 'position:fixed;left:8px;top:calc(150px + env(safe-area-inset-top));z-index:99999;background:#000c;color:#fff;padding:8px;border-radius:8px;direction:ltr';
  text.style.cssText = 'margin:0;font:12px/1.4 monospace;white-space:pre-wrap;max-width:250px;user-select:text;-webkit-user-select:text';
  copy.style.cssText = 'min-height:44px;width:100%;margin-top:6px'; copy.textContent = 'Copy'; copy.hidden = true;
  copy.onclick = () => navigator.clipboard?.writeText(text.textContent).then(() => { copy.textContent = 'Copied' }, () => { copy.textContent = 'Select the text' });
  box.append(text, copy); document.body.append(box);
  ren.info.autoReset = false; // every pass of the frame counts
  const out = [], fps = a => a.length ? 1000 * a.length / a.reduce((s, x) => s + x, 0) : 0;
  const sync = mode === 'sync', px = new Uint8Array(4), mc = new MessageChannel(); let job = null, raf = f => requestAnimationFrame(f); mc.port1.onmessage = () => { const f = job; job = null; f?.(performance.now()) };
  const own = () => { if (!sync) return; window.__hold = 1; raf = f => { job = f; mc.port2.postMessage(0) } };
  let seg = null, last = 0, calls = 0, tris = 0, frame = null;
  const line = (n, d, c, t) => { const w = [...d].sort((a, b) => b - a).slice(0, Math.max(1, d.length / 100 | 0)), q = Math.max(1, d.length / 5 | 0); return `${n}: ${(1000/(fps(d)||1)).toFixed(1)}ms avg ${fps(d).toFixed(1)} low ${fps(w).toFixed(0)} start ${fps(d.slice(0, q)).toFixed(0)} end ${fps(d.slice(-q)).toFixed(0)} | calls ${c} tris ${(t / 1e6).toFixed(2)}M | dpr ${ren.getPixelRatio().toFixed(2)} fx ${T.POST.on ? 1 : 0}${window.__fxms ? ' (' + window.__fxms + ')' : ''}` };
  const foot = () => `${ren.domElement.width}x${ren.domElement.height} | lite ${T.LITE} | v ${document.querySelector('.byv,#ver,[data-v]')?.textContent || ''}\nGPU ${gpu}\n${navigator.userAgent}`;
  const tick = now => {
    if (sync && window.__hold) { try { T.frame1(now) } catch (e) { console.warn(e) } gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px) }
    const r = ren.info.render, dt = now - last; calls = r.calls; tris = r.triangles; ren.info.reset(); last = now;
    frame?.(dt / 1000);
    if (seg && dt < 1000) { seg.d.push(dt); seg.c = Math.max(seg.c, calls); seg.t = Math.max(seg.t, tris) }
    if (seg && now - (seg.s || 0) > 700) { seg.s = now; text.textContent = [...out, line(seg.n, seg.d, seg.c, seg.t)].join('\n') }
    if (!window.__perfDone) raf(tick) };
  if (!sync) raf(tick);
  const wait = ms => new Promise(r => setTimeout(r, ms)), run = async (n, s) => { seg = { n, d: [], c: 0, t: 0 }; await wait(s * 1000); out.push(line(n, seg.d, seg.c, seg.t)); seg = null };
  const done = () => { text.textContent = ['DONE', ...out, foot()].join('\n'); window.__perfDone = text.textContent; copy.hidden = false };
  // ?perf=ab: one place, one thing switched off at a time; every frame waits for the graphics chip, so the numbers are its own time
  const ab = async () => {
    T.setDrone(false); T.goTo(-80, 232, 2.7); T.setScene('storm'); T.setTime(21); Object.assign(T.WT_, { cloud: 1, rain: .8, snow: 0, wind: 6, fog: .15 });
    text.textContent = 'preparing...'; const t = performance.now(); while (performance.now() - t < 30000 && (performance.now() - t < 14000 || T.busy())) await wait(300);
    window.__hold = 1; await wait(500); T.st.x = -80; T.st.z = 232; T.st.yaw = 2.7; T.st.pitch = 0;
    const one = () => { const a = performance.now(); T.draw(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - a };
    const k = T.POST.k, H = T.HERO, U = T.U, size = d => { ren.setPixelRatio(d); ren.setSize(innerWidth, innerHeight, false) }, smp = n => { k.rt.samples = n; k.rt.dispose() };
    const mk = (m, f) => { const c = m.clone(); c.uniforms = m.uniforms; c.fragmentShader = f(m.fragmentShader); return c };
    const D = ren.getPixelRatio(), kids = f => T.scene.children.filter(f), vis = (L, v) => L.forEach(o => { if (v) { if (o.userData._v !== undefined) o.visible = o.userData._v; delete o.userData._v } else { o.userData._v = o.visible; o.visible = false } });
    const V = { 'dpr 1.25': [() => size(1.25), () => size(D)] };
    if (k) { const A = k.ao, O = k.out; Object.assign(V, {
      'msaa 2': [() => smp(2), () => smp(4)], 'msaa 0': [() => smp(0), () => smp(4)],
      'no ao': [() => { k.ao = k.nao ??= mk(A, () => 'void main(){gl_FragColor=vec4(1.);}') }, () => { k.ao = A }],
      'light ao blur': [() => { k.out = k.o2 ??= mk(O, s => s.replace('int y=-2;y<2', 'int y=-1;y<1').replace('int x=-2;x<2', 'int x=-1;x<1')) }, () => { k.out = O }],
      'no reflections': [() => { k.out = k.o3 ??= mk(O, s => s.replace('wt>.02', 'wt>9.')) }, () => { k.out = O }],
      'no post': [() => { T.POST.on = false }, () => { T.POST.on = true }] }) }
    Object.assign(V, { 'no lamps': [() => { H.ln.value = 0 }, () => { H.ln.value = 1 }], 'dry': [() => { U.wet.value = 0 }, () => { U.wet.value = 1 }], 'plain city': [() => T.allPlain(1), () => T.allPlain(0)] });
    const tree = kids(o => o.isInstancedMesh && /LEAF/.test(o.material.userData?.def || '')), lines = kids(o => o.isLineSegments || o.isPoints || o.isSprite), moving = kids(o => o.isInstancedMesh && !tree.includes(o));
    Object.assign(V, { 'no trees': [() => vis(tree, 0), () => vis(tree, 1)], 'no rain/glow': [() => vis(lines, 0), () => vis(lines, 1)], 'no instanced': [() => vis(moving, 0), () => vis(moving, 1)] });
    const med = a => a.sort((x, y) => x - y)[a.length >> 1], res = []; one(); one(); ren.info.reset(); T.draw(); res.push(`calls ${ren.info.render.calls} tris ${(ren.info.render.triangles / 1e6).toFixed(2)}M ${ren.domElement.width}x${ren.domElement.height}`);
    for (const n in V) { text.textContent = [...res, n + '...'].join('\n'); await wait(120); const a = [], b = []; try {
      if (n === 'no post') { T.POST.on = false; await T.ripe(T.scene); T.POST.on = true } if (n === 'plain city') { T.allPlain(1); await T.ripe(T.scene, k ? k.rt : null); T.allPlain(0) }
      V[n][0](); one(); one(); V[n][1](); one(); one();
      for (let i = 0; i < 7; i++) { one(); a.push(one()); V[n][0](); one(); b.push(one()); V[n][1](); await wait(15) } } catch (e) { res.push(n + ' ' + String(e).slice(0, 60)); continue }
      res.push(`${n}: ${med(a).toFixed(1)} -> ${med(b).toFixed(1)} ms`) }
    text.textContent = ['DONE', ...res, foot()].join('\n'); window.__perfDone = text.textContent; copy.hidden = false; window.__hold = 0 };
  // ?perf=check: nobody touches anything. A walk that notes what every long frame was busy with, then one place with one thing taken away at a time
  const check = async () => {
    const H = [], R0 = ren.render.bind(ren), W = []; let G = []; for (const n of ['bufferData', 'bufferSubData', 'texImage2D', 'texSubImage2D', 'texStorage2D', 'texImage3D', 'texSubImage3D', 'generateMipmap', 'compressedTexImage2D', 'linkProgram', 'getProgramParameter', 'readPixels']) { const f = gl[n]; if (!f) continue; W.push([n, f]); gl[n] = function (...a) { const t = performance.now(), r = f.apply(gl, a), d = performance.now() - t, q = a[a.length - 1]; if (d > 3) G.push(n + (q?.width ? q.width + 'x' + q.height : a[1]?.byteLength ? (a[1].byteLength / 1e3 | 0) + 'k' : a[2]?.byteLength ? (a[2].byteLength / 1e3 | 0) + 'k' : n[0] === 't' ? a.filter(v => typeof v === 'number').slice(2, 7).join(',') : '') + ':' + (d | 0)); return r } }
    const B0 = ren.renderBufferDirect, SL = []; ren.renderBufferDirect = (...a) => { const t = performance.now(); B0(...a); const d = performance.now() - t; if (d > 6) { const o = a[4]; G.push('draw ' + (a[0].isOrthographicCamera ? 'sh ' : '') + (o.isInstancedMesh ? 'I' + o.count + ' ' : '') + (o.name || o.parent?.name || o.type) + ' ' + a[3].type.slice(4, 12) + ' v' + (a[2].attributes.position?.count | 0) + ':' + (d | 0)) } }; try { new PerformanceObserver(l => { for (const e of l.getEntries()) SL.push([e.startTime, e.duration | 0, (e.scripts || []).map(x => (x.sourceFunctionName || x.invoker || '?').slice(0, 14) + (x.duration | 0)).join(','), e.renderStart ? e.startTime + e.duration - e.renderStart | 0 : 0]) }).observe({ type: 'long-animation-frame', buffered: false }) } catch (e) {} let cpu = 0, sh = 0, pr = ren.info.programs.length, tx = 0, ge = 0, jb = 0, prev = 0;
    ren.render = (...a) => { const t = performance.now(); if (ren.shadowMap.needsUpdate) sh = 1; R0(...a); cpu += performance.now() - t };
    const P = [[60, 120], [69, 100], [40, 60], [-20, 30], [-60, 90], [-80, 190], [-60, 300]], L = P.map((p, i) => i ? Math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) : 0), all = L.reduce((a, b) => a + b);
    T.setDrone(false); T.setScene?.('calm'); T.setTime(12); T.goTo(60, 120, 0); text.textContent = 'preparing...'; { const t = performance.now(); await wait(4000); while (performance.now() - t < 25000 && T.busy()) await wait(300) }
    let u = 0, k = 1, at = performance.now(); const js0 = [];
    frame = dt => { const now = performance.now(), d = now - at; at = now; const p2 = ren.info.programs.length, m = ren.info.memory; if (prev && d > 70 && d < 2000) H.push([d | 0, cpu | 0, sh, p2 - pr, m.textures > tx ? 1 : 0, m.geometries > ge ? 1 : 0, jb]), H[H.length - 1].g = G, H[H.length - 1].t = now; else if (prev) js0.push(cpu); prev = 1; G = []; cpu = 0; sh = 0; pr = p2; tx = m.textures; ge = m.geometries; jb = T.busy() ? 1 : 0;
      u += k * Math.min(dt, .1) * 6; if (u > all - 1) k = -1; if (u < 1) k = 1; let s = Math.max(.5, Math.min(all - .5, u)), i = 1; while (s > L[i] && i < P.length - 1) s -= L[i++]; const a = P[i - 1], b = P[i], f = s / L[i]; T.st.x = a[0] + (b[0] - a[0]) * f; T.st.z = a[1] + (b[1] - a[1]) * f; T.st.yaw = Math.atan2(-(b[0] - a[0]) * k, -(b[1] - a[1]) * k); T.st.pitch = 0 };
    at = performance.now(); await run('walk', 45); frame = null;
    const c = f => H.filter(f).length, sum = f => H.filter(f).reduce((a, h) => a + h[0], 0) / Math.max(1, c(f)) | 0; out.push(`long ${H.length}: shadow ${c(h => h[2])}(${sum(h => h[2])}) new-program ${c(h => h[3] > 0)}(${sum(h => h[3] > 0)}) upload ${c(h => h[4] || h[5])}(${sum(h => h[4] || h[5])}) building ${c(h => h[6])}(${sum(h => h[6])}) none ${c(h => !h[2] && !(h[3] > 0) && !h[4] && !h[5] && !h[6])} | cpu in them ${H.length ? H.reduce((a, h) => a + h[1], 0) / H.length | 0 : 0}`, 'worst ' + [...H].sort((a, b) => b[0] - a[0]).slice(0, 5).map(h => h.join('/')).join(' '));
    for (const h of [...H].sort((a, b) => b[0] - a[0]).slice(0, 4)) { const e = SL.find(e => e[0] < h.t && e[0] + e[1] > h.t - h[0]); out.push('  ' + h[0] + ': ' + (h.g.slice(0, 5).join(' ; ') || '-') + (e ? ' | frame ' + e[1] + ' [' + e[2] + ']' : '')) } for (const [n, f] of W) gl[n] = f; ren.renderBufferDirect = B0;
    T.goTo(60, 120, 0); T.st.yaw = -.4; await wait(5000); window.__hold = 1; await wait(400); T.st.x = 60; T.st.z = 120; T.st.yaw = -.45; T.st.pitch = 0; T.step(.016); T.nearTrees();
    const S = T.scene.children, one = s => { ren.shadowMap.needsUpdate = !!s; const a = performance.now(); T.draw(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - a }, hide = L => { const v = L.map(o => o.visible); return [() => L.forEach(o => { o.visible = false }), () => L.forEach((o, i) => { o.visible = v[i] })] };
    const leaf = S.filter(o => o.isInstancedMesh && /LEAF/.test(o.material.userData?.def || '') && o !== T.HDG.m && !(T.TUF.m || []).includes(o)), D = ren.getPixelRatio(), size = d => { ren.setPixelRatio(d); ren.setSize(innerWidth, innerHeight, false) }, city = S.filter(o => !o.isInstancedMesh && o.userData.bb), med = a => a.sort((x, y) => x - y)[a.length >> 1], res = [];
    const V = { leaves: hide(leaf), hedges: hide([T.HDG.m].filter(Boolean)), weeds: hide(T.TUF.m || []), 'other copies': hide(S.filter(o => o.isInstancedMesh && !leaf.includes(o) && o !== T.HDG.m && !(T.TUF.m || []).includes(o))), 'city and ground': hide(city), sky: hide(S.filter(o => o.renderOrder === -200)), 'dpr 1': [() => size(1), () => size(D)] };
    for (const n in V) { text.textContent = [...out, n].join('\n'); await wait(60); V[n][0](); one(); one(); V[n][1](); one(); const a = [], b = []; for (let i = 0; i < 7; i++) { one(); a.push(one()); V[n][0](); one(); b.push(one()); V[n][1](); await wait(12) } res.push(`-${n} ${med(a).toFixed(1)}>${med(b).toFixed(1)}`) }
    { await wait(60); T.allPlain(1); await T.ripe(S.concat ? T.scene : T.scene, null); const b = []; for (let i = 0; i < 7; i++) { one(); b.push(one()) } T.allPlain(0); T.step(.016); res.push(`plain ${med(b).toFixed(1)}`) }
    { const a = [], b = []; for (let i = 0; i < 7; i++) { a.push(one(1)); b.push(one()) } res.push(`shadow pass ${med(a).toFixed(1)} vs ${med(b).toFixed(1)}`) }
    { const a = []; for (let i = 0; i < 9; i++) { const t = performance.now(); T.nearTrees(); a.push(performance.now() - t) } res.push(`nearTrees cpu ${med(a).toFixed(1)}`) }
    out.push('ms: ' + res.join(' | ')); window.__hold = 0; ren.render = R0; done() };
  const calm = async () => { const t = performance.now(); await wait(2500); while (T.busy() && performance.now() - t < 25000) await wait(300); await wait(4000) }; // near detail built, quality settled
  // a fixed sum: when it takes longer at the end than at the start, the phone itself slowed down (heat, charging, other apps)
  const bench = () => { let m = 1e9; for (let k = 0; k < 5; k++) { const t = performance.now(); let x = 1.1; for (let i = 0; i < 3e6; i++) x = x * 1.0000001 + (i & 7) * 1e-9; m = Math.min(m, performance.now() - t + (x > 1e9 ? 1 : 0)) } return m.toFixed(1) }; let b0 = 0;
  (async () => {
    const t0 = performance.now(); while (document.getElementById('go')?.hidden !== false && performance.now() - t0 < 1800000) await wait(300);
    if (mode !== 'auto' && mode !== 'ab' && mode !== 'check' && !sync) { while (T.st.mode === 'intro') await wait(300); await wait(1500); await run('free', 60); return done() }
    await wait(1500); b0 = bench(); if (T.st.mode === 'intro') T.begin('walk'); if (sync) { own(); raf(tick) }
    if (mode === 'ab') return ab(); if (mode === 'check') { if (T.st.mode === 'intro') T.begin('walk'); return check() }
    // Tapuach street, up and down at a walking pace
    const P = [[-64.8, 264.8], [-83.7, 223], [-91, 192.3], [-89.3, 186.1], [-83.9, 181.9], [-51.6, 178.3]], L = P.map((p, i) => i ? Math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) : 0), all = L.reduce((a, b) => a + b);
    const walk = () => { let u = 0, k = 1; frame = dt => { u += k * Math.min(dt, .1) * 5; if (u > all - 1) k = -1; if (u < 1) k = 1; let s = Math.max(.5, Math.min(all - .5, u)), i = 1; while (s > L[i] && i < P.length - 1) s -= L[i++]; const a = P[i - 1], b = P[i], f = s / L[i]; T.st.x = a[0] + (b[0] - a[0]) * f; T.st.z = a[1] + (b[1] - a[1]) * f; T.st.yaw = Math.atan2(-(b[0] - a[0]) * k, -(b[1] - a[1]) * k) } };
    const sc = (h, rain) => { T.setScene?.(rain ? 'storm' : 'calm'); T.setTime(h); if (T.WT_) Object.assign(T.WT_, rain ? { cloud: 1, rain: .8, snow: 0, wind: 6, fog: .15 } : { cloud: .15, rain: 0, snow: 0, wind: 3, fog: 0 }) };
    for (const [n, h, rain, up] of [['street day', 12, 0, 0], ['street night rain', 21, 1, 0], ['above night rain', 21, 1, 1]]) {
      sc(h, rain); frame = null; T.setDrone(false); T.goTo(-83.7, 223, -.4);
      if (up) { T.setDrone(true); T.st.h = 90; let a = 0; frame = dt => { a += Math.min(dt, .1) * .12; T.st.h = 90; T.st.pitch = -.62; T.st.yaw = a; T.st.x = -80 + Math.sin(a) * 60; T.st.z = 223 + Math.cos(a) * 60 } } else walk();
      await calm(); await run(n, 20) }
    frame = null;
    if (!sync) { // where the time of one picture goes: the processor's part by part, and the whole until the chip is done
      T.setDrone(false); T.goTo(-80, 232, 2.7); await calm(); window.__hold = 1; await wait(300); const med = f => { const a = []; for (let i = 0; i < 15; i++) { const t = performance.now(); f(i); a.push(performance.now() - t) } return a.sort((x, y) => x - y)[7].toFixed(1) };
      const end = () => gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); T.draw(); end(); const r = [];
      r.push('step ' + med(() => T.step(.016)), 'walls ' + med(i => T.NAV?.step(T.st.x + i * .1, T.st.z)), 'traffic ' + med(() => T.traffic(.016)), 'people ' + med(() => T.walkers(.016)), 'draw cpu ' + med(() => { T.draw() })); end(); r.push('draw all ' + med(() => { T.draw(); end() })); { const near = T.scene.children.filter(o => o.isInstancedMesh && o.count && T.vehicles.some(v => v.hi === o.geometry)), c = near.map(o => o.count); if (near.length) { near.forEach(o => { o.count = 0 }); T.ren.shadowMap.needsUpdate = true; T.draw(); end(); r.push('without ' + c.reduce((a, b) => a + b) + ' near cars ' + med(() => { T.draw(); end() })); near.forEach((o, i) => { o.count = c[i] }) } } r.push('phone ' + b0 + '>' + bench()); out.push('parts ms: ' + r.join(' | ') + ` | objects ${T.scene.children.length} programs ${ren.info.programs.length} jobs ${T.busy()}`); window.__hold = 0 }
    done() })() }
