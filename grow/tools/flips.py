# Backup for the flip: notices from the hourly readings that a veg tent has gone onto short days, and marks it as flowering in board.json.
# Called by publish.py after each hour's readings. Reads live.json, changes board.json only when a flip is certain. Nothing here can reach a device.
# A tent runs several degrees cooler in the dark, so the length of its night can be read off the temperature (or the light level, where a controller gives one).
# It takes one night of 10 to 14.5 hours when the flip is planned within three days of it, and two in a row otherwise.
import datetime
try:
    import zoneinfo
    Z = zoneinfo.ZoneInfo('America/New_York')
except Exception:
    Z = datetime.timezone(datetime.timedelta(hours=-5))
HR = 3600 * 1000
day = lambda s: datetime.date.fromisoformat(s)
md = lambda d: '%s %d' % (d.strftime('%b'), d.day)
clock = lambda h: '%d %s' % ((h + 11) % 12 + 1, 'am' if h < 12 else 'pm')

def nights(rows, now):
    """Finished dark stretches of the last four days, oldest first, as (start ms, end ms)."""
    rows = [r for r in rows if now - r[0] <= 96 * HR and r[1] is not None]
    if len(rows) < 20: return []
    if all(len(r) > 4 and r[4] is not None for r in rows):
        lit = [r[4] > 0 for r in rows]
    else:
        f = sorted(r[1] for r in rows)
        lo, hi = f[int(len(f) * .1)], f[int(len(f) * .9)]
        if hi - lo < 5: return []                       # no clear step between light and dark
        lit = [r[1] > (lo + hi) / 2 for r in rows]
    out, start = [], None
    for i in range(1, len(rows)):
        if rows[i][0] - rows[i - 1][0] > 2.2 * HR: start = None; continue      # a hole in the readings: that night does not count
        if lit[i - 1] and not lit[i]: start = rows[i][0]
        elif lit[i] and not lit[i - 1] and start: out.append((start, rows[i][0])); start = None
    return [n for n in out if n[1] - n[0] >= 3 * HR]    # an open door is not a night

def apply(b, live, now):
    """Marks any tent that has flipped. Returns a line per tent changed."""
    done = []
    for tid, t in b['tents'].items():
        if (t.get('stage') or '').lower() != 'veg' or t.get('endLabel') != 'Flip' or t.get('alwaysOn') or not t.get('startDate') or not t.get('endDate'): continue
        N = nights((live.get('readings') or {}).get(tid) or [], now)
        long = lambda n: 10 * HR <= n[1] - n[0] <= 14.5 * HR
        if not N or not long(N[-1]): continue
        run = []
        for n in reversed(N):
            if not long(n): break
            run.insert(0, n)
        s = datetime.datetime.fromtimestamp(run[0][0] / 1000, Z)
        D = s.date() - datetime.timedelta(days=1 if s.hour < 6 else 0)
        plan = day(t['endDate'])
        if len(run) < 2 and abs((D - plan).days) > 3: continue
        if D <= day(t['startDate']): continue
        off = datetime.datetime.fromtimestamp(run[-1][0] / 1000, Z).hour
        on = datetime.datetime.fromtimestamp(run[-1][1] / 1000, Z).hour
        hours, shift, ds = (off - on) % 24, D - plan, D.isoformat()
        end = plan + datetime.timedelta(days=69) + shift
        for r in (b['meta'].get('plan') or {}).get('rows') or []:
            if r.get('tent') != tid: continue
            S = r['segs']
            for i, q in enumerate(S):
                if q['k'] == 'flower' and i and S[i - 1]['k'] == 'veg' and abs((day(q['from']) - plan).days) <= 1:
                    end = day(q['to']) + shift
                    S[i - 1]['to'] = q['from'] = ds; q['to'] = end.isoformat()
                    for x in S[i + 1:]:
                        x['from'] = (day(x['from']) + shift).isoformat(); x['to'] = (day(x['to']) + shift).isoformat()
                    break
        for k in [k for k, e in b['events'].items() if e.get('tent') == tid and not e.get('done')
                  and (e.get('title', '').startswith('Flip ') or 'before the flip' in e.get('title', ''))]:
            del b['events'][k]
        t.update(stage='Flower', startDate=ds, endDate=end.isoformat(), endLabel='Harvest', lightsOn=on, lightsOff=off, updated=ds, flipSeen=ds,
                 status='Flipped to flower on %s. Light runs %s to %s, %d hours. Harvest is planned for about %s.' % (md(D), clock(on), clock(off), hours, md(end)),
                 doNow='Water when the top inch is dry.')
        t.pop('watch', None)
        for p in b['plants'].values():
            if p.get('tent') == tid and not p.get('gone'): p['next'] = 'Harvest about ' + md(end); p['date'] = end.isoformat()
        if not any(r.get('tent') == tid and r.get('flip') and not r.get('harvest') for r in b['runs'].values()):
            b['runs']['%s-%s' % (tid, ds)] = {'dryG': None, 'experiment': t.get('experiment'), 'flip': ds, 'hours': hours, 'sqft': t.get('sqft') or (16 if tid == '4x4' else None),
                'strain': t.get('strain'), 'tent': tid, 'tentName': t.get('size'), 'ts': max([r.get('ts') or 0 for r in b['runs'].values()] + [0]) + 1}
        done.append('%s flipped %s, %d hours of light' % (tid, ds, hours))
    return done
