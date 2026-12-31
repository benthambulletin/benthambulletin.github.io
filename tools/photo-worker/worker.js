// The family photo box (Garret, Dec 30, 2026: "do it"). Separate from the vote box so neither can break the other.
// Every photo is sealed on the phone with the paper's public key before it is sent; nobody can open it here, Cloudflare included.
// POST /photo?name=Leah   body: sealed bytes  -> {"ok":1}
// GET  /photos?since=2027-01-01  -> [{n,name,size,at}]        GET /photo?n=3 -> the sealed bytes (tools/box_photos.py opens them)
import { DurableObject } from 'cloudflare:workers';
const NAME = /^(Ariel|Claire|Derek|Garret|Gregg|Joanne|Kaylani|Leah|Tom|Tommy)$/, SITE = 'https://benthambulletin.github.io', MAX = 1600000;
export class Photos extends DurableObject {
  constructor(ctx, env) { super(ctx, env); this.sql = ctx.storage.sql; this.sql.exec('CREATE TABLE IF NOT EXISTS photos (n INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, box BLOB, size INTEGER, at TEXT)'); }
  put(name, buf) {   // 10 a day each, 40 a day in all, gone after 21 days
    const d = new Date(Date.now() - 864e5).toISOString(), n = (q, ...a) => this.sql.exec(q, ...a).one().n;
    if (n('SELECT count(*) AS n FROM photos WHERE at > ? AND name = ?', d, name) >= 10 || n('SELECT count(*) AS n FROM photos WHERE at > ?', d) >= 40) return false;
    this.sql.exec('DELETE FROM photos WHERE at < ?', new Date(Date.now() - 21 * 864e5).toISOString());
    this.sql.exec('INSERT INTO photos (name, box, size, at) VALUES (?,?,?,?)', name, buf, buf.byteLength, new Date().toISOString()); return true;
  }
  list(since) { return [...this.sql.exec('SELECT n, name, size, at FROM photos WHERE at >= ? ORDER BY n LIMIT 300', since)]; }
  one(n) { return [...this.sql.exec('SELECT box FROM photos WHERE n = ?', n)][0]?.box || null; }
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url), H = { 'access-control-allow-origin': SITE, 'access-control-allow-methods': 'GET,POST,OPTIONS', 'access-control-allow-headers': 'content-type', 'cache-control': 'no-store', 'vary': 'origin' };
    const out = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...H, 'content-type': 'application/json' } });
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: H });
    const box = env.PHOTOS.get(env.PHOTOS.idFromName('family'));
    if (req.method === 'GET' && u.pathname === '/photos') { const s = u.searchParams.get('since') || ''; return /^20\d\d-\d\d-\d\d$/.test(s) ? out(await box.list(s)) : out({ error: 'since?' }, 400); }
    if (req.method === 'GET' && u.pathname === '/photo') { const n = +u.searchParams.get('n'), b = Number.isInteger(n) && n > 0 ? await box.one(n) : null; return b ? new Response(b, { headers: { ...H, 'content-type': 'application/octet-stream' } }) : out({ error: 'no photo' }, 404); }
    if (req.method === 'POST' && u.pathname === '/photo') {
      const o = req.headers.get('origin'); if (o && o !== SITE) return out({ error: 'not here' }, 403);
      const name = u.searchParams.get('name') || ''; if (!NAME.test(name)) return out({ error: 'who?' }, 400);
      if (+(req.headers.get('content-length') || 0) > MAX) return out({ error: 'too big' }, 413);
      const b = await req.arrayBuffer(); if (b.byteLength > MAX) return out({ error: 'too big' }, 413); if (b.byteLength < 2000) return out({ error: 'not a photo' }, 400);
      return await box.put(name, b) ? out({ ok: 1 }) : out({ error: 'full' }, 429);
    }
    return out({ error: 'nothing here' }, 404);
  }
};
