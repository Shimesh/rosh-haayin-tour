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
  const line = (n, d, c, t) => { const w = [...d].sort((a, b) => b - a).slice(0, Math.max(1, d.length / 100 | 0)), q = Math.max(1, d.length / 5 | 0); return `${n}: ${(1000/(fps(d)||1)).toFixed(1)}ms avg ${fps(d).toFixed(1)} low ${fps(w).toFixed(0)} start ${fps(d.slice(0, q)).toFixed(0)} end ${fps(d.slice(-q)).toFixed(0)} | calls ${c} tris ${(t / 1e6).toFixed(2)}M | dpr ${ren.getPixelRatio().toFixed(2)} fx ${T.POST.on ? 1 : 0}` };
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
  const calm = async () => { const t = performance.now(); await wait(2500); while (T.busy() && performance.now() - t < 25000) await wait(300); await wait(4000) }; // near detail built, quality settled
  (async () => {
    const t0 = performance.now(); while (document.getElementById('go')?.hidden !== false && performance.now() - t0 < 240000) await wait(300);
    if (mode !== 'auto' && !sync) { while (T.st.mode === 'intro') await wait(300); await wait(1500); await run('free', 60); return done() }
    await wait(1500); if (T.st.mode === 'intro') T.begin('walk'); if (sync) { own(); raf(tick) }
    // Tapuach street, up and down at a walking pace
    const P = [[-64.8, 264.8], [-83.7, 223], [-91, 192.3], [-89.3, 186.1], [-83.9, 181.9], [-51.6, 178.3]], L = P.map((p, i) => i ? Math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) : 0), all = L.reduce((a, b) => a + b);
    const walk = () => { let u = 0, k = 1; frame = dt => { u += k * Math.min(dt, .1) * 5; if (u > all - 1) k = -1; if (u < 1) k = 1; let s = Math.max(.5, Math.min(all - .5, u)), i = 1; while (s > L[i] && i < P.length - 1) s -= L[i++]; const a = P[i - 1], b = P[i], f = s / L[i]; T.st.x = a[0] + (b[0] - a[0]) * f; T.st.z = a[1] + (b[1] - a[1]) * f; T.st.yaw = Math.atan2(-(b[0] - a[0]) * k, -(b[1] - a[1]) * k) } };
    const sc = (h, rain) => { T.setScene?.(rain ? 'storm' : 'calm'); T.setTime(h); if (T.WT_) Object.assign(T.WT_, rain ? { cloud: 1, rain: .8, snow: 0, wind: 6, fog: .15 } : { cloud: .15, rain: 0, snow: 0, wind: 3, fog: 0 }) };
    for (const [n, h, rain, up, dir] of [['street day', 12, 0, 0], ['street night rain', 21, 1, 0], ['above night rain', 21, 1, 1], ...(sync || !T.POST.on ? [] : [['above, straight to screen', 21, 1, 1, 1]])]) {
      sc(h, rain); frame = null; T.setDrone(false); T.goTo(-83.7, 223, -.4);
      if (up) { T.setDrone(true); T.st.h = 90; let a = 0; frame = dt => { a += Math.min(dt, .1) * .12; T.st.h = 90; T.st.pitch = -.62; T.st.yaw = a; T.st.x = -80 + Math.sin(a) * 60; T.st.z = 223 + Math.cos(a) * 60 } } else walk();
      if (dir) { window.__dir = 1; for (let i = 0; i < 100 && T.POST.k?.dir !== 2; i++) await wait(200) }
      await calm(); await run(n, 20) }
    frame = null; done() })() }
