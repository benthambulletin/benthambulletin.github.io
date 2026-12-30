// The family poll's vote box (Garret, Dec 29, 2026: "1!"). First names and letters only, nothing else.
// GET  /votes?ids=2027-01-01,callout-2027-01-01   -> {"2027-01-01":{"Ariel":"D"}, ...}
// POST /vote  {"id":"2027-01-01","name":"Ariel","pick":"D"}  -> that poll's votes
// GET  /all?since=2027-01-01 -> [{id,name,pick,at}]  (what the morning build reads)
// POST /ask  {"name":"Leah","box":"<sealed>"}  -> {"ok":1}     a question for Margo, sealed on the phone; only the editor's key opens it
// GET  /asks?since=2027-01-01 -> [{n,name,box,at}]            (sealed; tools/asks.py opens them)
import { DurableObject } from 'cloudflare:workers';
const NAME = /^[A-Z][a-z]{1,14}$/;   // the page shows only family names; a poll holds 40 voters at most
const ID = /^(test-)?(callout-)?(20\d\d-\d\d-\d\d)$/;
const SITE = 'https://benthambulletin.github.io';
function open(id, now = new Date()) {            // a poll takes votes on its own day and until 5:30 the next morning, Eastern
  const m = ID.exec(id || ''); if (!m) return false; if (m[1]) return true;
  const day = d => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(d);
  return m[3] === day(now) || m[3] === day(new Date(now - 5.5 * 36e5));
}
export class Box extends DurableObject {
  constructor(ctx, env) { super(ctx, env); this.sql = ctx.storage.sql; this.sql.exec('CREATE TABLE IF NOT EXISTS votes (id TEXT, name TEXT, pick TEXT, at TEXT, PRIMARY KEY (id, name))'); this.sql.exec('CREATE TABLE IF NOT EXISTS asks (n INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, box TEXT, at TEXT)'); }
  votes(ids) { const o = {}; for (const id of ids) { o[id] = {}; for (const r of this.sql.exec('SELECT name, pick FROM votes WHERE id = ?', id)) o[id][r.name] = r.pick; } return o; }
  vote(id, name, pick) { if (this.sql.exec('SELECT count(*) AS n FROM votes WHERE id = ? AND name <> ?', id, name).one().n >= 40) return null; this.sql.exec('INSERT INTO votes VALUES (?,?,?,?) ON CONFLICT(id, name) DO UPDATE SET pick = excluded.pick, at = excluded.at', id, name, pick, new Date().toISOString()); return this.votes([id]); }
  ask(name, box) {   // 12 a day each, 80 a day in all, gone after 60 days
    const d = new Date(Date.now() - 864e5).toISOString(), n = (q, ...a) => this.sql.exec(q, ...a).one().n;
    if (n('SELECT count(*) AS n FROM asks WHERE at > ? AND name = ?', d, name) >= 12 || n('SELECT count(*) AS n FROM asks WHERE at > ?', d) >= 80) return false;
    this.sql.exec('DELETE FROM asks WHERE at < ?', new Date(Date.now() - 60 * 864e5).toISOString());
    this.sql.exec('INSERT INTO asks (name, box, at) VALUES (?,?,?)', name, box, new Date().toISOString()); return true;
  }
  asks(since) { return [...this.sql.exec('SELECT n, name, box, at FROM asks WHERE at >= ? ORDER BY n LIMIT 500', since)]; }
  all(since) { return [...this.sql.exec("SELECT id, name, pick, at FROM votes WHERE id NOT LIKE 'test-%' AND at >= ? ORDER BY at LIMIT 2000", since)]; }
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url), H = { 'content-type': 'application/json', 'access-control-allow-origin': SITE, 'access-control-allow-methods': 'GET,POST,OPTIONS', 'access-control-allow-headers': 'content-type', 'cache-control': 'no-store', 'vary': 'origin' };
    const out = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: H });
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: H });
    const box = env.BOX.get(env.BOX.idFromName('family'));
    if (req.method === 'GET' && u.pathname === '/votes') { const ids = (u.searchParams.get('ids') || '').split(',').filter(i => ID.test(i)).slice(0, 6); return ids.length ? out(await box.votes(ids)) : out({ error: 'no poll' }, 400); }
    if (req.method === 'GET' && u.pathname === '/all') { const s = u.searchParams.get('since') || ''; return /^20\d\d-\d\d-\d\d/.test(s) ? out(await box.all(s)) : out({ error: 'since?' }, 400); }
    if (req.method === 'GET' && u.pathname === '/asks') { const s = u.searchParams.get('since') || ''; return /^20\d\d-\d\d-\d\d/.test(s) ? out(await box.asks(s)) : out({ error: 'since?' }, 400); }
    if (req.method === 'POST' && u.pathname === '/ask') {
      const o = req.headers.get('origin'); if (o && o !== SITE) return out({ error: 'not here' }, 403);
      const t = await req.text(); if (t.length > 6000) return out({ error: 'too long' }, 413);
      let b; try { b = JSON.parse(t); } catch { return out({ error: 'bad ask' }, 400); }
      if (!NAME.test(b?.name) || !/^[A-Za-z0-9+/=.]{400,5500}$/.test(b?.box)) return out({ error: 'bad ask' }, 400);
      return await box.ask(b.name, b.box) ? out({ ok: 1 }) : out({ error: 'full' }, 429);
    }
    if (req.method === 'POST' && u.pathname === '/vote') {
      const o = req.headers.get('origin'); if (o && o !== SITE) return out({ error: 'not here' }, 403);
      const t = await req.text(); if (t.length > 300) return out({ error: 'too long' }, 413);
      let b; try { b = JSON.parse(t); } catch { return out({ error: 'bad vote' }, 400); }
      if (!NAME.test(b?.name) || !/^[A-H]$/.test(b?.pick) || !ID.test(b?.id)) return out({ error: 'bad vote' }, 400);
      if (!open(b.id)) return out({ error: 'closed' }, 409);
      const r = await box.vote(b.id, b.name, b.pick); return r ? out(r) : out({ error: 'full' }, 409);
    }
    return out({ error: 'nothing here' }, 404);
  }
};
