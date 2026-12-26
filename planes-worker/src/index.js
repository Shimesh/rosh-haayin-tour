// Live aircraft around Rosh HaAyin for the 3D tour, from adsb.lol (data: ODbL 1.0, contributors of adsb.lol).
// While adsb.lol does not answer: adsb.fi open data (https://adsb.fi), for personal, non-commercial use, cited and linked in the app.
// Browsers may not read these from another site (no CORS permission), so this small Worker asks for them.
// The key is a secret of the Worker, ADSBLOL_KEY. A free key gets about 1,000 requests a day, so one answer serves everybody for 25 seconds.
const SRC = [
  { n: 'adsb.lol', url: 'https://api.adsb.lol/v2/point/32.096/34.962/25', rest: 0, bad: 0, why: '' },
  { n: 'adsb.fi', url: 'https://opendata.adsb.fi/api/v3/lat/32.096/lon/34.962/dist/25', rest: 0, bad: 0, why: '' },
];
const HEAD = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' };
const FRESH = 25000, KEEP = 'https://planes.cache/last';
let last = { at: 0, body: null }, busy = null;

const read = d => (d.ac || d.aircraft || []).filter(a => a.lat && a.lon && typeof a.alt_baro === 'number').map(a => [
  a.hex, (a.flight || '').trim(), a.t || '', a.r || '', +a.lat.toFixed(5), +a.lon.toFixed(5),
  a.alt_geom ?? a.alt_baro, Math.round(a.gs || 0), Math.round(a.track ?? a.true_heading ?? 0), Math.round(a.baro_rate ?? a.geom_rate ?? 0),
  Date.now() - Math.round((a.seen_pos || 0) * 1000), a.category || '',
]);

async function ask(q, key) {
  try {
    const r = await fetch(q.url, { headers: { 'user-agent': 'rosh-haayin-tour (+https://github.com/Shimesh/rosh-haayin-tour)', ...(key ? { 'x-api-key': key.trim() } : {}) }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) {
      q.why = `${q.n} ${r.status}`;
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
  for (const q of SRC) if (Date.now() > q.rest) { const b = await ask(q, q === SRC[0] ? key : ''); if (b) return b; }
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
    if (!last.body || Date.now() - last.at > 70000) return new Response(JSON.stringify({ error: 'no data', why: SRC.map(q => q.why).filter(Boolean).join(', '), key: !!env?.ADSBLOL_KEY }), { status: 502, headers: HEAD });
    // the clock of the answer is the moment it leaves, so that the app can tell how old each position is
    return new Response(last.body.replace(/^\{"now":\d+/, `{"now":${Date.now()}`), { headers: { ...HEAD, 'cache-control': 'no-store' } });
  },
};
