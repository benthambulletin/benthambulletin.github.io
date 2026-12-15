# Adds this hour's tent readings to grow/live.json through the GitHub API. No clone needed.
# usage: python3 publish.py ACI_OUT GV_OUT
#   ACI_OUT, GV_OUT: files holding the JSON lines printed by the hourly check's two read-only scripts.
# It only ever writes grow/live.json. It holds no logins.
import base64, json, subprocess, sys, time
REPO = 'benthambulletin/benthambulletin.github.io'
FILE = 'grow/live.json'
KEEP_MS = 8 * 86400 * 1000

def gh(*args, inp=None):
    r = subprocess.run(['gh', 'api', *args], input=inp, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('gh api failed: ' + (r.stderr or r.stdout)[:300])
    return r.stdout

def lines(path):
    out = []
    try:
        for l in open(path, encoding='utf-8', errors='replace'):
            l = l.strip()
            if l.startswith('{'):
                try: out.append(json.loads(l))
                except ValueError: pass
    except OSError:
        pass
    return out

def merge(L, aci, gv, now):
    R = L.setdefault('readings', {})
    C = L.setdefault('changes', {})
    def add(tent, row):
        rows = R.setdefault(tent, [])
        if rows and now - rows[-1][0] < 20 * 60 * 1000:   # a second run inside 20 minutes replaces the first
            rows[-1] = row
        else:
            rows.append(row)
    for o in aci:
        if (o.get('name') or '').lower() != '4x4':
            continue
        P = {p.get('port'): p for p in o.get('ports') or []}
        hour = o.get('hour') or {}
        if o.get('online') and o.get('f') and o.get('h'):
            add('4x4', [now, o['f'], o['h'], (P.get(1) or {}).get('level'), (P.get(2) or {}).get('level'), hour.get('hMax'), hour.get('hMin')])
        p1, p2, p3 = P.get(1) or {}, P.get(2) or {}, P.get(3) or {}
        if p2.get('mode'):
            old = L.get('ctrl') or {}
            ctrl = {'tent': '4x4', 't': now,
                    'light': {'mode': p2.get('mode'), 'on': p2.get('schedOn'), 'off': p2.get('schedOff'), 'level': p2.get('level')},
                    'fan': {'mode': p1.get('mode'), 'onSpeed': p1.get('onSpeed'), 'offSpeed': p1.get('offSpeed'), 'humTrigger': p1.get('humTrigger'), 'level': p1.get('level')},
                    'circ': ({'online': 1, 'level': p3.get('level'), 'mode': p3.get('mode'), 'onSpeed': p3.get('onSpeed')} if p3.get('online') else {'online': 0, 'level': 0}),
                    'sig': o.get('sig') or old.get('sig')}
            osig, nsig = old.get('sig') or {}, o.get('sig') or {}
            for k, label in (('light', 'Light program'), ('fan', 'Fan program'), ('circ', 'Pole fans outlet')):
                if osig.get(k) and nsig.get(k) and osig[k] != nsig[k]:
                    C['s%d-%s' % (now, k)] = {'tent': '4x4', 't': now, 'text': '%s: %s → %s' % (label, osig[k], nsig[k])}
            L['ctrl'] = ctrl
        for c in o.get('changes') or []:
            if c.get('id') and c.get('t') and c.get('text'):
                C[c['id']] = {'tent': c.get('tent') or '4x4', 't': c['t'], 'text': c['text']}
    for g in gv:
        if g.get('tent') and g.get('f') is not None and g.get('h') is not None:
            add(g['tent'], [now, g['f'], g['h']])
    for tent in list(R):
        R[tent] = [r for r in R[tent] if now - r[0] <= KEEP_MS]
    if len(C) > 80:
        for k in sorted(C, key=lambda k: C[k]['t'])[:len(C) - 80]:
            del C[k]
    L['updated'] = now
    return L

def main():
    aci, gv = lines(sys.argv[1]), lines(sys.argv[2])
    if not aci and not gv:
        print('nothing to publish'); return
    for attempt in (1, 2):
        cur = json.loads(gh('repos/%s/contents/%s' % (REPO, FILE)))
        L = json.loads(base64.b64decode(cur['content']).decode('utf-8'))
        L = merge(L, aci, gv, int(time.time() * 1000))
        body = json.dumps({'message': 'Garden: readings', 'branch': 'main', 'sha': cur['sha'],
                           'content': base64.b64encode(json.dumps(L, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).decode('ascii')})
        try:
            gh('-X', 'PUT', 'repos/%s/contents/%s' % (REPO, FILE), '--input', '-', inp=body)
            print('published', {k: len(v) for k, v in L['readings'].items()}); return
        except RuntimeError as e:
            if attempt == 2: raise
            time.sleep(3)

if __name__ == '__main__':
    main()
