# Sets the seed price shown on the Plan page (meta.seeds in grow/board.json) and pushes it.
# usage: python3 seeds.py PRICE SALE CHECKED [CLONE_DIR]
#   PRICE   the 5-pack price as text, e.g. "$70.85"
#   SALE    "" or a few words about a sale
#   CHECKED the day the price was read from a live page, YYYY-MM-DD
# It only ever changes those three values. It holds no logins. It never force-pushes.
import json, os, re, shutil, subprocess, sys, tempfile, time
URL = 'https://github.com/benthambulletin/benthambulletin.github.io'
FILE = 'grow/board.json'

def git(*args, cwd=None):
    r = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError('git %s failed: %s' % (args[0], (r.stderr or r.stdout)[-300:]))
    return r.stdout

def main():
    if len(sys.argv) < 4:
        print('usage: seeds.py PRICE SALE CHECKED [CLONE_DIR]'); sys.exit(2)
    price, sale, checked = (a.strip() for a in sys.argv[1:4])
    bad = (not re.fullmatch(r'\d{4}-\d\d-\d\d', checked) or not re.search(r'\$\d', price) or len(price) > 80
           or len(sale) > 80 or re.search(r'[<>{}\\\n\r]', price + sale))
    if bad:
        print('refused: the values do not look like a price, a sale note and a date'); sys.exit(2)
    given = sys.argv[4] if len(sys.argv) > 4 else None
    work = None if given else tempfile.mkdtemp(prefix='garden-')
    site = given or os.path.join(work, 'site')
    try:
        if not given:
            git('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', URL, site, cwd='/')
            git('sparse-checkout', 'set', 'grow', cwd=site)
        git('config', 'user.email', 'noreply@anthropic.com', cwd=site)
        git('config', 'user.name', 'Claude', cwd=site)
        path = os.path.join(site, FILE)
        for attempt in (1, 2, 3):
            b = json.load(open(path, encoding='utf-8'))
            meta = b.setdefault('meta', {})
            old = meta.get('seeds') or {}
            new = {'checked': checked, 'price': price, 'sale': sale}
            if old == new or str(old.get('checked') or '') > checked:
                print('no change'); return
            meta['seeds'] = new
            open(path, 'w', encoding='utf-8').write(json.dumps(b, ensure_ascii=False, indent=1))
            git('add', FILE, cwd=site)
            git('commit', '-q', '-m', 'Garden: seed price', cwd=site)
            try:
                git('-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main', cwd=site)
                print('published', new); return
            except RuntimeError:
                if attempt == 3: raise
                git('reset', '-q', '--hard', 'HEAD~1', cwd=site)
                git('pull', '-q', '--depth', '1', '--rebase', 'origin', 'main', cwd=site)
                time.sleep(2)
    finally:
        if work: shutil.rmtree(work, ignore_errors=True)

if __name__ == '__main__':
    main()
