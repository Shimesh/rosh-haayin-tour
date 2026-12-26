// Live aircraft around Rosh HaAyin for the 3D tour, from adsb.lol (data: ODbL 1.0, contributors of adsb.lol).
// (adsb.fi and airplanes.live were looked at as a second source, Dec 2026: the first refuses every Cloudflare Worker, the second is paid.)
// Browsers may not read these from another site (no CORS permission), so this small Worker asks for them.
// The key is a secret of the Worker, ADSBLOL_KEY. A free key gets about 1,000 requests a day, so one answer serves everybody for 25 seconds.
const SRC = [
  { n: 'adsb.lol', url: 'https://api.adsb.lol/v2/point/32.096/34.962/25', rest: 0, bad: 0, why: '' },
];
const HEAD = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' };
const FRESH = 25000, KEEP = 'https://planes.cache/last';
let last = { at: 0, body: null }, busy = null;

const read = d => (d.ac || d.aircraft || []).filter(a => a.lat && a.lon && typeof a.alt_baro === 'number').map(a => [
  a.hex, (a.flight || '').trim(), a.t || '', a.r || '', +a.lat.toFixed(5), +a.lon.toFixed(5),
  a.alt_geom ?? a.alt_baro, Math.round(a.gs || 0), Math.round(a.track ?? a.true_heading ?? 0), Math.round(a.baro_rate ?? a.geom_rate ?? 0),
  Date.now() - Math.round((a.seen_pos || 0) * 1000), a.category || '',
]);

// what was pasted as the key may carry spaces, quotes, invisible marks or the header's name; the key itself looks like sk-lol-...
const clean = k => { const t = String(k || '').replace(/[^\x21-\x7e]/g, ''); return (t.match(/sk-lol-[A-Za-z0-9._~+\/=-]+/) || [t.replace(/^x-api-key:?/i, '').replace(/^["'<]+|["'>]+$/g, '')])[0]; };
// says only what kind of thing the secret is, never any of it
const shape = k => !k ? 'missing' : /^sk-lol-.{8,}$/.test(clean(k)) ? 'looks right' : 'not a key: it should start with sk-lol-';
let said = '';
async function ask(q, key) {
  try {
    const r = await fetch(q.url, { headers: { 'user-agent': 'rosh-haayin-tour (+https://github.com/Shimesh/rosh-haayin-tour)', ...(key ? { 'x-api-key': clean(key) } : {}) }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) {
      q.why = `${q.n} ${r.status}`;
      // the reason in their words, without anything that could be the key
      said = (await r.text().catch(() => '')).replace(/sk-lol-\S*/g, '***').replace(clean(key) || '\0', '***').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').slice(0, 160);
      // refused, or asked to slow down: do so, for as long as it says, and longer each time (a minute to an hour)
      q.rest = Date.now() + Math.min(3600, Math.max(60 * 2 ** Math.min(6, q.bad++), +r.headers.get('retry-after') || 0)) * 1000;
      return null;
    }
    const ac = read(await r.json());
    q.why = ''; q.bad = 0;
    return JSON.stringify({ now: Date.now(), src: q.n, ac });
  } catch (e) { q.why = `${q.n} ${String(e).slice(0, 80)}`; q.rest = Date.now() + 60000; return null; }
}
async function load(key) {
  // a refused key: ask once without it, the keyless allowance may still be open
  for (const q of SRC) if (Date.now() > q.rest) { let b = await ask(q, key); if (!b && key && /40[13]$/.test(q.why)) { const w = q.why, t = said, r = q.rest; b = await ask(q, ''); if (!b) { q.why = w; said = t; q.rest = Math.min(r, q.rest); } } if (b) return b; }
  return null;
}

export default {
  async fetch(request, env, ctx) {
    if (request.method === 'OPTIONS') return new Response(null, { headers: { ...HEAD, 'access-control-allow-methods': 'GET' } });
    if (request.method !== 'GET') return new Response('{}', { status: 405, headers: HEAD });
    const cache = globalThis.caches?.default;
    if (Date.now() - last.at > FRESH) {
      const c = await cache?.match(KEEP);
      if (c) { const at = +c.headers.get('x-at'); if (at > last.at) last = { at, body: await c.text() }; }
    }
    if (Date.now() - last.at > FRESH) {
      const body = await (busy ||= load(env?.ADSBLOL_KEY).finally(() => { busy = null; }));
      if (body) {
        last = { at: Date.now(), body };
        if (cache) ctx.waitUntil(cache.put(KEEP, new Response(body, { headers: { 'cache-control': 'max-age=60', 'x-at': String(last.at) } })));
      }
    }
    if (!last.body || Date.now() - last.at > 70000) return new Response(JSON.stringify({ error: 'no data', why: SRC.map(q => q.why).filter(Boolean).join(', '), key: !!env?.ADSBLOL_KEY, keyLooks: shape(env?.ADSBLOL_KEY), said }), { status: 502, headers: HEAD });
    // the clock of the answer is the moment it leaves, so that the app can tell how old each position is
    return new Response(last.body.replace(/^\{"now":\d+/, `{"now":${Date.now()}`), { headers: { ...HEAD, 'cache-control': 'no-store' } });
  },
};
