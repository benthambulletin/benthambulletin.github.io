# Adds this hour's tent readings to grow/live.json and pushes it. It makes its own small clone of the repo.
# usage: python3 publish.py ACI_OUT GV_OUT [CLONE_DIR]
#   ACI_OUT, GV_OUT: files holding the JSON lines printed by the hourly check's two read-only scripts.
# It only ever changes grow/live.json and grow/status.json, plus grow/board.json when tools/flips.py sees that a tent has flipped to flower. It holds no logins. It never force-pushes.
# status.json is the Home Screen widget's feed: each tent's card colour, worked out by tools/status.js from the page's own rules.
import datetime, json, os, shutil, subprocess, sys, tempfile, time
URL = 'https://github.com/benthambulletin/benthambulletin.github.io'
FILE = 'grow/live.json'
STATUS = 'grow/status.json'
BOARD = 'grow/board.json'
KEEP_MS = 16 * 86400 * 1000   # long enough to hold a whole 14-day dry

def git(*args, cwd=None):
    r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('git %s failed: %s' % (args[0], (r.stderr or r.stdout)[-300:]))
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

def outside(site, L, now):
    # The outdoor temperature for this hour and the next day, from the weather file the paper already keeps in this repo. Best effort: it never stops the readings.
    try:
        w = json.loads(git('show', 'HEAD:data/forecast.json', cwd=site))
        hrs = []
        for p in w['towns']['North Tonawanda'].get('hourly') or []:
            t = int(datetime.datetime.fromisoformat(p['start']).timestamp() * 1000)
            if isinstance(p.get('temp'), (int, float)): hrs.append([t, p['temp']])
        cur = [h for h in hrs if h[0] <= now < h[0] + 3600000]
        if cur:
            out = [o for o in L.get('out') or [] if now - 16 * 86400000 < o[0] < now - 20 * 60 * 1000]
            L['out'] = out + [[now, cur[0][1]]]
        L['outNext'] = [h for h in hrs if h[0] > now]
    except Exception as e:
        print('outside skipped:', str(e)[:200])

def flips(site, L, now):
    # Best effort too: never stops the readings.
    try:
        sys.path.insert(0, os.path.join(site, 'grow', 'tools'))
        import flips as F
        p = os.path.join(site, BOARD)
        b = json.load(open(p, encoding='utf-8'))
        done = F.apply(b, L, now)
        if done:
            text = json.dumps(b, ensure_ascii=False, indent=1)
            open(p, 'w', encoding='utf-8').write(text)
            git('add', BOARD, cwd=site)
            print('flip seen:', '; '.join(done))
    except Exception as e:
        print('flip check skipped:', str(e)[:200])

def status(site):
    # Best effort: a failure here must never stop the readings from publishing.
    try:
        r = subprocess.run(['node', os.path.join(site, 'grow', 'tools', 'status.js'), os.path.join(site, 'grow')],
                           capture_output=True, text=True, timeout=60)
        d = json.loads(r.stdout) if r.returncode == 0 else None
        if d and d.get('tents'):
            json.dump(d, open(os.path.join(site, STATUS), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            git('add', STATUS, cwd=site)
        else:
            print('status skipped:', (r.stderr or '')[-200:].strip())
    except Exception as e:
        print('status skipped:', str(e)[:200])

def main():
    aci, gv = lines(sys.argv[1]), lines(sys.argv[2])
    if not aci and not gv:
        print('nothing to publish'); return
    given = sys.argv[3] if len(sys.argv) > 3 else None     # an existing clone of the repo to use, if the caller made one
    work = None if given else tempfile.mkdtemp(prefix='garden-')
    site = given or os.path.join(work, 'site')
    try:
        if not given:
            git('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', URL, site, cwd='/')
            git('sparse-checkout', 'set', 'grow', cwd=site)
        git('config', 'user.email', 'noreply@anthropic.com', cwd=site)
        git('config', 'user.name', 'Claude', cwd=site)
        path = os.path.join(site, FILE)
        now = int(time.time() * 1000)
        for attempt in (1, 2, 3):
            L = merge(json.load(open(path, encoding='utf-8')), aci, gv, now)
            outside(site, L, now)
            json.dump(L, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            git('add', FILE, cwd=site)
            flips(site, L, now)
            status(site)
            if not git('status', '--porcelain', FILE, cwd=site).strip():
                print('no change'); return
            git('commit', '-q', '-m', 'Garden: readings', cwd=site)
            try:
                git('-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main', cwd=site)
                print('published', {k: len(v) for k, v in L['readings'].items()}); return
            except RuntimeError:
                if attempt == 3: raise
                git('reset', '-q', '--hard', 'HEAD~1', cwd=site)     # drop our commit, take theirs, merge again
                git('pull', '-q', '--depth', '1', '--rebase', 'origin', 'main', cwd=site)
                time.sleep(2)
    finally:
        if work: shutil.rmtree(work, ignore_errors=True)

if __name__ == '__main__':
    main()
