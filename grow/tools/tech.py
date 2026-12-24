# Updates the Tech tab (meta.tech in grow/board.json) from one small JSON file and pushes it.
# usage: python3 -I tech.py UPDATE.json [CLONE_DIR] [--dry]
# UPDATE.json: {"checked": "YYYY-MM-DD", "spot": {...} or null, "add": [{"part": TITLE, "item": {...}}], "edit": [{"name": N, "set": {...}}]}
#   spot: week (YYYY-MM-DD), name, brand, price, hook, what, good, catch, here, url
#   item: name, short, big, more [..], fit, src, added, and for gear brand + url
# "New gear to watch" keeps its six newest. It touches nothing outside meta.tech, holds no logins and never force-pushes.
import json, os, re, shutil, subprocess, sys, tempfile, time
URL = 'https://github.com/benthambulletin/benthambulletin.github.io'
FILE = 'grow/board.json'
PARTS = ('How it works', 'Real or hype', 'New gear to watch')
SPOT = {'week': 10, 'name': 60, 'brand': 30, 'price': 24, 'hook': 90, 'what': 420, 'good': 320, 'catch': 320, 'here': 320, 'url': 300}
ITEM = {'name': 60, 'short': 90, 'big': 20, 'fit': 320, 'src': 160, 'added': 10, 'brand': 30, 'url': 300}
DAY = r'20\d\d-\d\d-\d\d'

def git(*args, cwd=None):
    r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('git %s failed: %s' % (args[0], (r.stderr or r.stdout)[-300:]))
    return r.stdout

def text(o, spec, need, where):
    if not isinstance(o, dict) or set(o) - set(spec) - {'more'}: sys.exit('refused: unknown fields in ' + where)
    for k in need:
        if not str(o.get(k) or '').strip(): sys.exit('refused: %s has no %s' % (where, k))
    for k, v in o.items():
        for s in (v if k == 'more' and isinstance(v, list) else [v]):
            if not isinstance(s, str) or len(s) > spec.get(k, 480) or re.search(r'[<>{}\\]', s): sys.exit('refused: %s.%s is not plain text of the right length' % (where, k))
        if k in ('week', 'added') and not re.fullmatch(DAY, v): sys.exit('refused: %s.%s is not a date' % (where, k))
        if k == 'url' and v and not v.startswith('https://'): sys.exit('refused: %s.url' % where)

def check(u):
    if set(u) - {'checked', 'spot', 'add', 'edit'} or not re.fullmatch(DAY, str(u.get('checked'))): sys.exit('refused: the update needs a checked date and no other fields')
    if u.get('spot'): text(u['spot'], SPOT, list(SPOT), 'spot')
    if len(u.get('add') or []) > 3: sys.exit('refused: at most three new items a week')
    for a in u.get('add') or []:
        if a.get('part') not in PARTS or not isinstance(a.get('item'), dict) or not isinstance(a['item'].get('more'), list) or not a['item']['more']: sys.exit('refused: an item needs a known part and a more list')
        text(a['item'], ITEM, ('name', 'short', 'fit', 'added'), 'item')
    for e in u.get('edit') or []: text(e.get('set'), ITEM, (), 'edit')

def apply(t, u):
    s = u.get('spot')
    if s:
        L = t.setdefault('spots', [])
        if any(x['name'].lower() == s['name'].lower() and x['week'] != s['week'] for x in L): sys.exit('refused: %s was already in the spotlight' % s['name'])
        t['spots'] = sorted([s] + [x for x in L if x['week'] != s['week']], key=lambda x: x['week'], reverse=True)
    P = {p['title']: p for p in t['parts']}
    for a in u.get('add') or []:
        L = P[a['part']]['items']
        if any(x['name'].lower() == a['item']['name'].lower() for x in L): sys.exit('refused: %s is already listed' % a['item']['name'])
        L.insert(0, a['item'])
    for e in u.get('edit') or []:
        hit = [x for p in t['parts'] for x in p['items'] if x['name'] == e.get('name')] or [x for x in t.get('spots', []) if x['name'] == e.get('name')]
        if not hit: sys.exit('refused: nothing is called %s' % e.get('name'))
        hit[0].update(e['set'])
    P[PARTS[2]]['items'] = P[PARTS[2]]['items'][:6]
    t['checked'] = u['checked']

def main():
    a = [x for x in sys.argv[1:] if x != '--dry']; dry = '--dry' in sys.argv
    if not a: sys.exit('usage: tech.py UPDATE.json [CLONE_DIR] [--dry]')
    u = json.load(open(a[0], encoding='utf-8')); check(u)
    given = a[1] if len(a) > 1 else None
    work = None if given else tempfile.mkdtemp(prefix='garden-'); site = given or os.path.join(work, 'site')
    try:
        if not given:
            git('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', URL, site, cwd='/')
            git('sparse-checkout', 'set', 'grow', cwd=site)
        path = os.path.join(site, FILE)
        for attempt in (1, 2, 3):
            b = json.load(open(path, encoding='utf-8')); before = json.dumps(b['meta']['tech'], sort_keys=True)
            apply(b['meta']['tech'], u)
            if json.dumps(b['meta']['tech'], sort_keys=True) == before: print('no change'); return
            if dry: print('ok, would publish'); return
            open(path, 'w', encoding='utf-8').write(json.dumps(b, ensure_ascii=False, indent=1))
            git('config', 'user.email', 'noreply@anthropic.com', cwd=site); git('config', 'user.name', 'Claude', cwd=site)
            git('add', FILE, cwd=site); git('commit', '-q', '-m', 'Garden: Tech tab', cwd=site)
            try:
                git('-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main', cwd=site); print('published'); return
            except RuntimeError:
                if attempt == 3: raise
                git('reset', '-q', '--hard', 'HEAD~1', cwd=site); git('pull', '-q', '--depth', '1', '--rebase', 'origin', 'main', cwd=site); time.sleep(2)
    finally:
        if work: shutil.rmtree(work, ignore_errors=True)

if __name__ == '__main__': main()
