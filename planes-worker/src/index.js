// Live aircraft around Rosh HaAyin for the 3D tour.
// Browsers may not read adsb.lol from another site (it sends no CORS permission), so this small Worker asks for them.
// It serves one fixed area only, and one answer is shared by everybody for a few seconds, to be gentle on the volunteers' service.
const SOURCES = [
  'https://api.adsb.lol/v2/point/32.096/34.962/25',
  'https://opendata.adsb.fi/api/v3/lat/32.096/lon/34.962/dist/25',
];
const HEAD = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' };
const FRESH = 5000;
let last = { at: 0, body: null }, running = null;

async function load() {
  for (const url of SOURCES) {
    try {
      const r = await fetch(url, { headers: { 'user-agent': 'rosh-haayin-tour (github.com/Shimesh/rosh-haayin-tour)' }, signal: AbortSignal.timeout(6000) });
      if (!r.ok) continue;
      const d = await r.json(), now = Date.now();
      const ac = (d.ac || d.aircraft || []).filter(a => a.lat && a.lon && typeof a.alt_baro === 'number').map(a => [
        a.hex, (a.flight || '').trim(), a.t || '', a.r || '', +a.lat.toFixed(5), +a.lon.toFixed(5),
        a.alt_geom ?? a.alt_baro, Math.round(a.gs || 0), Math.round(a.track ?? a.true_heading ?? 0), Math.round(a.baro_rate ?? a.geom_rate ?? 0),
        now - Math.round((a.seen_pos || 0) * 1000), a.category || '',
      ]);
      return JSON.stringify({ now, src: new URL(url).hostname, ac });
    } catch { /* the next source */ }
  }
  return null;
}

export default {
  async fetch(request) {
    if (request.method === 'OPTIONS') return new Response(null, { headers: { ...HEAD, 'access-control-allow-methods': 'GET' } });
    if (request.method !== 'GET') return new Response('{}', { status: 405, headers: HEAD });
    if (Date.now() - last.at > FRESH) {
      running ??= load().finally(() => { running = null; });
      const body = await running;
      if (body) last = { at: Date.now(), body };
    }
    if (!last.body || Date.now() - last.at > 60000) return new Response('{"error":"no source"}', { status: 502, headers: HEAD });
    return new Response(last.body, { headers: { ...HEAD, 'cache-control': 'public, max-age=4' } });
  },
};
