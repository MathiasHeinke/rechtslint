// MCP über HTTP (Streamable HTTP, zustandslos, nur lesend) für offenesrecht.de.
// Liest ausschließlich die statische Lese-API unter /api/v1/; keine Abhängigkeiten, keine Daten im Bündel.
// Dieselben Werkzeuge wie der lokale Server site/mcp/server.py.

const BASIS = process.env.RECHT_BASIS || 'https://offenesrecht.de';
const PROTOKOLLE = ['2025-06-18', '2025-03-26', '2024-11-05'];
const NAME = 'offenes-recht-lesen';
const VERSION = '1.0.0';

const speicher = new Map(); // warme Instanz: einmal geladene Dateien behalten
async function lade(pfad) {
  if (speicher.has(pfad)) return speicher.get(pfad);
  const r = await fetch(BASIS + pfad, { headers: { accept: 'application/json' } });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(`Quelle antwortet ${r.status} für ${pfad}`);
  const d = await r.json();
  if (speicher.size > 200) speicher.delete(speicher.keys().next().value);
  speicher.set(pfad, d);
  return d;
}

const sauber = (s) => String(s || '').trim().replace(/^\/+|\/+$/g, '');
function teile(k) {
  const m = sauber(k).replace('#', '/').match(/^(.+?)\/((?:abs|t)\d[\w-]*)$/);
  return m ? [m[1], m[2]] : [sauber(k).replace('#', '/'), null];
}
const pfadOk = (id) => /^[a-z]+(\/[\w.~-]+)+$/.test(id) && !id.includes('..');
const norm = (s) => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

async function normDatei(nid) {
  if (!pfadOk(nid)) throw new Error(`ungültige Kennung: ${nid}`);
  const n = await lade(`/api/v1/${nid}.json`);
  if (!n || !n.stellen) throw new Error(`Norm ${nid} nicht im Bestand`);
  return n;
}

async function search_laws({ query, limit = 20 }) {
  const q = norm(String(query || '').trim());
  const { gesetze } = await lade('/api/v1/gesetze.json');
  const treffer = [];
  const m = q.match(/^(?:(§|art\.?)\s*)?(\d+[a-z]?)\s+(.+)$|^(.+?)\s+(?:(§|art\.?)\s*)?(\d+[a-z]?)$/);
  if (m) {
    const num = m[2] || m[6];
    const abk = (m[3] || m[4]).replace(/\s+/g, '');
    for (const g of gesetze.filter((x) => norm(x.abk).replace(/\s+/g, '') === abk).slice(0, 3)) {
      for (const kand of [`${g.id}/${num}`, `${g.id}/art-${num}`]) {
        const n = await lade(`/api/v1/${kand}.json`);
        if (n && n.stellen) { treffer.push({ art: 'norm', id: n.id, bez: `${g.abk} ${n.bez}`, titel: n.titel }); break; }
      }
    }
  }
  const w = q.split(/\s+/).filter(Boolean);
  const gew = [];
  for (const g of gesetze) {
    const a = norm(g.abk), t = norm(g.titel);
    const s = a === q ? 100 : a.startsWith(q) ? 80 : w.every((x) => a.includes(x) || t.includes(x)) ? 40 : 0;
    if (s) gew.push([s, g]);
  }
  gew.sort((x, y) => y[0] - x[0] || y[1].normen - x[1].normen);
  for (const [, g] of gew.slice(0, limit)) treffer.push({ art: 'gesetz', id: g.id, abk: g.abk, titel: g.titel, normen: g.normen, befunde: g.befunde });
  return { treffer: treffer.slice(0, limit), gesamt: gew.length };
}

async function get_law({ id, mit_normen = true }) {
  const gid = sauber(id);
  if (!pfadOk(gid)) throw new Error(`ungültige Kennung: ${gid}`);
  const g = await lade(`/api/v1/${gid}.json`);
  if (!g || !g.normen) throw new Error(`Gesetz ${gid} nicht im Bestand`);
  const aus = { ...g, normen_anzahl: g.normen.length };
  if (!mit_normen) delete aus.normen;
  return aus;
}

async function get_norm({ id }) {
  const [nid, st] = teile(id);
  const n = await normDatei(nid);
  if (!st) return n;
  const stellen = n.stellen.filter((s) => s.schluessel === st || st.startsWith(s.schluessel + '-'));
  if (!stellen.length) throw new Error(`Stelle ${st} gibt es in ${nid} nicht`);
  return { ...n, stellen };
}

async function list_findings({ code, ort, stufe, limit = 50, offset = 0 }) {
  let bs;
  if (code) {
    const d = await lade(`/api/v1/befunde/${sauber(code).toUpperCase()}.json`);
    if (!d) throw new Error(`Code ${code} unbekannt`);
    bs = d.befunde;
  } else if (ort) {
    const [o] = teile(ort);
    if (o.split('/').length < 3) throw new Error('Ohne code braucht ort eine Norm (bund/sgb-8/60); für ein ganzes Gesetz bitte code angeben.');
    bs = (await normDatei(o)).befunde.map((b) => ({ ort: o, ...b }));
  } else {
    return { hinweis: 'code oder ort angeben', uebersicht: await lade('/api/v1/befunde/index.json') };
  }
  if (ort) {
    const [o, st] = teile(ort);
    bs = bs.filter((b) => b.ort === o || b.ort.startsWith(o + '/'));
    if (st) bs = bs.filter((b) => (b.stelle || '').endsWith('/' + st));
  }
  if (stufe) bs = bs.filter((b) => b.stufe === stufe);
  return { gesamt: bs.length, offset, befunde: bs.slice(offset, offset + limit),
    hinweis: 'Als Fehler gilt nur stufe=bestaetigt. F- und O-Codes sind Messgrößen, keine Fehler.' };
}

async function find_references({ id, richtung = 'beide', limit = 200 }) {
  const [nid, st] = teile(id);
  const n = await normDatei(nid);
  const stellen = st ? n.stellen.filter((s) => s.schluessel === st) : n.stellen;
  const aus = { id: nid, stelle: st };
  if (richtung !== 'ein') {
    aus.ausgehend = stellen.flatMap((s) => s.verweise_aus.map((v) => ({ von_stelle: s.schluessel, ...v })));
    if (!st) aus.ausgehend.push(...(n.verweise_ohne_absatz || []).map((v) => ({ von_stelle: null, ...v })));
    aus.ausgehend = aus.ausgehend.slice(0, limit);
  }
  if (richtung !== 'aus') {
    const ein = [...stellen.flatMap((s) => s.verweise_ein.map((v) => ({ ziel_stelle: s.schluessel, ...v }))),
      ...(st ? [] : (n.verweise_ein_norm || []).map((v) => ({ ziel_stelle: null, ...v })))];
    aus.eingehend_gesamt = ein.length;
    aus.eingehend = ein.slice(0, limit);
  }
  return aus;
}

async function lean_get({ id }) {
  const [nid] = teile(id);
  const n = await normDatei(nid);
  const l = await lade('/api/v1/lean.json');
  if (!l) throw new Error('Law as Code ist auf dieser Seite nicht eingeschaltet');
  return { id: nid, quelle: l.quelle, ...(n.lean || { stand: 'nicht erfasst' }),
    auffaelligkeiten: (l.befunde || []).filter((b) => (b.normen || []).includes(nid)) };
}

async function lean_coverage({ gesetz } = {}) {
  const l = await lade('/api/v1/lean.json');
  if (!l) throw new Error('Law as Code ist auf dieser Seite nicht eingeschaltet');
  if (!gesetz) return { quelle: l.quelle, gesetze: l.gesetze, zahlen: l.zahlen, auffaelligkeiten: l.befunde };
  const g = sauber(gesetz);
  const normen = Object.fromEntries(Object.entries(l.normen).filter(([k]) => k.slice(0, k.lastIndexOf('/')) === g));
  return { gesetz: g, quelle: l.quelle, normen, zusammenfassung: l.gesetze.find((x) => x.id === g) || null };
}

const STR = { type: 'string' };
const S = (p, req) => ({ type: 'object', properties: p, additionalProperties: false, ...(req ? { required: req } : {}) });
const WERKZEUGE = [
  ['search_laws', 'Gesetze und Verordnungen nach Abkürzung oder Titel suchen; „bgb 823“ oder „art 20 gg“ liefert die Norm.', S({ query: STR, limit: { type: 'integer', default: 20 } }, ['query']), search_laws],
  ['get_law', 'Ein Gesetz mit Gliederung und allen Normen samt Stellenschlüsseln.', S({ id: { ...STR, description: 'z. B. bund/bgb' }, mit_normen: { type: 'boolean', default: true } }, ['id']), get_law],
  ['get_norm', 'Eine Norm mit Stellen (Absätze mit festem Schlüssel), Text, Verweisen je Stelle, Befunden, Lean-Stand und Beiträgen. Mit Stelle (bund/bgb/823/abs1) nur diese.', S({ id: STR }, ['id']), get_norm],
  ['list_findings', 'Befunde nach Code, Ort (Norm oder Stelle) und Stufe. Als Fehler gilt nur stufe=bestaetigt.', S({ code: STR, ort: STR, stufe: { type: 'string', enum: ['kandidat', 'gelesen', 'bestaetigt', 'verworfen'] }, limit: { type: 'integer', default: 50 }, offset: { type: 'integer', default: 0 } }), list_findings],
  ['find_references', 'Aus- und eingehende Verweise einer Norm oder Stelle.', S({ id: STR, richtung: { type: 'string', enum: ['aus', 'ein', 'beide'], default: 'beide' }, limit: { type: 'integer', default: 200 } }, ['id']), find_references],
  ['lean_get', 'Law as Code für eine Norm: Stand, Aussagen je Absatz mit Link zur Lean-Regel, Auffälligkeiten (Lukas Kawerau, lean4germanlaw).', S({ id: STR }, ['id']), lean_get],
  ['lean_coverage', 'Abdeckung in Lean je Gesetz oder, mit gesetz, je Norm (Lukas Kawerau, lean4germanlaw).', S({ gesetz: STR }), lean_coverage],
];
const FN = Object.fromEntries(WERKZEUGE.map((w) => [w[0], w[3]]));

async function behandle(m) {
  const { method, id, params = {} } = m || {};
  if (id === undefined || id === null) return null; // Benachrichtigung
  const ok = (result) => ({ jsonrpc: '2.0', id, result });
  const fehler = (code, message) => ({ jsonrpc: '2.0', id, error: { code, message } });
  if (method === 'initialize') {
    const pv = PROTOKOLLE.includes(params.protocolVersion) ? params.protocolVersion : PROTOKOLLE[0];
    return ok({ protocolVersion: pv, capabilities: { tools: { listChanged: false } }, serverInfo: { name: NAME, version: VERSION },
      instructions: 'Lesezugriff auf offenesrecht.de: Normen des Bundesrechts mit Stellenschlüsseln, Verweise, Befunde, Law as Code. Nur lesend. Text nichtamtlich, kein Rechtsrat.' });
  }
  if (method === 'ping') return ok({});
  if (method === 'tools/list') return ok({ tools: WERKZEUGE.map(([name, description, inputSchema]) => ({ name, description, inputSchema, annotations: { readOnlyHint: true, openWorldHint: false } })) });
  if (method === 'tools/call') {
    const f = FN[params.name];
    if (!f) return fehler(-32602, `unbekanntes Werkzeug: ${params.name}`);
    try {
      const r = await f(params.arguments || {});
      return ok({ content: [{ type: 'text', text: JSON.stringify(r) }], structuredContent: r, isError: false });
    } catch (e) {
      return ok({ content: [{ type: 'text', text: String(e.message || e) }], isError: true });
    }
  }
  return fehler(-32601, `Methode nicht unterstützt: ${method}`);
}

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Headers', 'content-type, mcp-protocol-version, mcp-session-id');
  res.setHeader('Access-Control-Allow-Methods', 'POST, GET, OPTIONS');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method === 'GET') {
    if ((req.headers.accept || '').includes('text/event-stream')) return res.status(405).setHeader('Allow', 'POST').end();
    return res.status(200).json({ name: NAME, version: VERSION, mcp: 'POST JSON-RPC an diese Adresse (Streamable HTTP, zustandslos)', quelle: BASIS + '/api' });
  }
  if (req.method !== 'POST') return res.status(405).setHeader('Allow', 'POST, GET').end();
  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch { body = undefined; } }
  if (body === undefined) return res.status(400).json({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'kein gültiges JSON' } });
  const antworten = (await Promise.all((Array.isArray(body) ? body : [body]).map(behandle))).filter(Boolean);
  if (!antworten.length) return res.status(202).end();
  return res.status(200).json(Array.isArray(body) ? antworten : antworten[0]);
}
