// Live aircraft around Rosh HaAyin for the 3D tour, from adsb.lol (data: ODbL 1.0, contributors of adsb.lol).
// Browsers may not read adsb.lol from another site (it sends no CORS permission), so this small Worker asks for them.
// The key is a secret of the Worker, ADSBLOL_KEY. A free key gets about 1,000 requests a day, so one answer serves everybody for 25 seconds.
const URL_ = 'https://api.adsb.lol/v2/point/32.096/34.962/25';
const HEAD = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' };
const FRESH = 25000, KEEP = 'https://planes.cache/last';
let last = { at: 0, body: null }, rest = 0, why = '';

const read = d => (d.ac || []).filter(a => a.lat && a.lon && typeof a.alt_baro === 'number').map(a => [
  a.hex, (a.flight || '').trim(), a.t || '', a.r || '', +a.lat.toFixed(5), +a.lon.toFixed(5),
  a.alt_geom ?? a.alt_baro, Math.round(a.gs || 0), Math.round(a.track ?? a.true_heading ?? 0), Math.round(a.baro_rate ?? a.geom_rate ?? 0),
  Date.now() - Math.round((a.seen_pos || 0) * 1000), a.category || '',
]);

async function load(key) {
  try {
    const r = await fetch(URL_, { headers: { 'user-agent': 'rosh-haayin-tour (+https://github.com/Shimesh/rosh-haayin-tour)', ...(key ? { 'x-api-key': key.trim() } : {}) }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) {
      why = `adsb.lol ${r.status}`;
      // asked to slow down: do so, for as long as it says (up to an hour)
      rest = Date.now() + Math.min(3600, Math.max(30, +r.headers.get('retry-after') || 60)) * 1000;
      return null;
    }
    const ac = read(await r.json());
    why = '';
    return JSON.stringify({ now: Date.now(), src: 'adsb.lol', ac });
  } catch (e) { why = String(e); rest = Date.now() + 20000; return null; }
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
    if (Date.now() - last.at > FRESH && Date.now() > rest) {
      const body = await load(env?.ADSBLOL_KEY);
      if (body) {
        last = { at: Date.now(), body };
        if (cache) ctx.waitUntil(cache.put(KEEP, new Response(body, { headers: { 'cache-control': 'max-age=60', 'x-at': String(last.at) } })));
      }
    }
    if (!last.body || Date.now() - last.at > 70000) return new Response(JSON.stringify({ error: 'no data', why, key: !!env?.ADSBLOL_KEY }), { status: 502, headers: HEAD });
    // the clock of the answer is the moment it leaves, so that the app can tell how old each position is
    return new Response(last.body.replace(/^\{"now":\d+/, `{"now":${Date.now()}`), { headers: { ...HEAD, 'cache-control': 'no-store' } });
  },
};
