// Live aircraft around Rosh HaAyin for the 3D tour.
// Browsers may not read adsb.lol from another site (it sends no CORS permission), so this small Worker asks for them.
// It serves one fixed area only, and one answer is shared by everybody for a few seconds, to be gentle on the volunteers' service.
const readsb = d => (d.ac || d.aircraft || []).filter(a => a.lat && a.lon && typeof a.alt_baro === 'number').map(a => [
  a.hex, (a.flight || '').trim(), a.t || '', a.r || '', +a.lat.toFixed(5), +a.lon.toFixed(5),
  a.alt_geom ?? a.alt_baro, Math.round(a.gs || 0), Math.round(a.track ?? a.true_heading ?? 0), Math.round(a.baro_rate ?? a.geom_rate ?? 0),
  Math.round((a.seen_pos || 0) * 1000), a.category || '',
]);
// OpenSky: metres and metres per second
const opensky = d => (d.states || []).filter(s => s[5] && s[6] && !s[8] && (s[13] ?? s[7]) != null).map(s => [
  s[0], (s[1] || '').trim(), '', '', +s[6].toFixed(5), +s[5].toFixed(5), Math.round((s[13] ?? s[7]) / .3048), Math.round((s[9] || 0) / .5144),
  Math.round(s[10] || 0), Math.round((s[11] || 0) / .00508), Math.max(0, Date.now() - (s[3] || d.time) * 1000), '',
]);
const SOURCES = [
  ['adsb.lol', 'https://api.adsb.lol/v2/point/32.096/34.962/25', readsb],
  ['adsb.fi', 'https://opendata.adsb.fi/api/v3/lat/32.096/lon/34.962/dist/25', readsb],
  ['adsb.one', 'https://api.adsb.one/v2/point/32.096/34.962/25', readsb],
  ['opensky', 'https://opensky-network.org/api/states/all?lamin=31.68&lomin=34.47&lamax=32.51&lomax=35.45', opensky],
];
const HEAD = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*' };
const FRESH = 5000;
let last = { at: 0, body: null }, good = 0;

async function load() {
  const why = [];
  for (let i = 0; i < SOURCES.length; i++) {
    const n = (good + i) % SOURCES.length, [name, url, read] = SOURCES[n];
    try {
      const r = await fetch(url, { headers: { 'user-agent': 'rosh-haayin-tour/1.8 (+https://github.com/Shimesh/rosh-haayin-tour)', accept: 'application/json' }, signal: AbortSignal.timeout(6000) });
      const text = await r.text();
      if (!r.ok) { why.push(`${name}: ${r.status} ${text.replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').slice(0, 90)}`); continue; }
      const now = Date.now(), ac = read(JSON.parse(text)).map(a => { a[10] = now - a[10]; return a; });
      good = n;
      return { body: JSON.stringify({ now, src: name, ac }) };
    } catch (e) { why.push(`${name}: ${e}`); }
  }
  return { why };
}

export default {
  async fetch(request) {
    if (request.method === 'OPTIONS') return new Response(null, { headers: { ...HEAD, 'access-control-allow-methods': 'GET' } });
    if (request.method !== 'GET') return new Response('{}', { status: 405, headers: HEAD });
    let why = [];
    if (Date.now() - last.at > FRESH) {
      const r = await load();
      if (r.body) last = { at: Date.now(), body: r.body }; else why = r.why;
    }
    if (!last.body || Date.now() - last.at > 60000) return new Response(JSON.stringify({ error: 'no source', why }), { status: 502, headers: HEAD });
    return new Response(last.body, { headers: { ...HEAD, 'cache-control': 'public, max-age=4' } });
  },
};
