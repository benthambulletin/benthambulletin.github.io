import subprocess,sys,time,json,re,datetime,os
TODAY=sys.argv[1] if len(sys.argv)>1 else None
ed=None;prev=None
if TODAY:
    ed=json.load(open(f'edition-{TODAY}.json'))
    dt=datetime.date.fromisoformat(TODAY)
    d=dt-datetime.timedelta(days=1)
    p=f'edition-{d.isoformat()}.json'
    if os.path.exists(p): prev=json.load(open(p))
fails=[];warns=[]
if ed:
    s=ed['body_html']
    # 1. every standing section present
    REQUIRED=['The Weather Glass','The Almanac Sky','The Ledger',
              'The National Wire','The Home Wire','The Gridiron','The Chase','The Marquee',
              'On This Day','Question of the Day']
    if dt.weekday()==6: REQUIRED=[x for x in REQUIRED if x not in('The Marquee',)]
    if str(dt) > '2026-11-09' and str(dt) < '2027-02-01': REQUIRED.remove('The Chase')  # Chase rests between seasons (Nov 9)
    if str(dt) >= '2026-11-22': REQUIRED.remove('The Ledger')  # Ledger runs only on strong-number days (Nov 21)
    for sec in REQUIRED:
        if sec not in s: fails.append(f'MISSING SECTION: {sec}')
    if str(dt) >= '2026-11-10' and 'class="towns lakes"' not in s: fails.append('MISSING: lake row under the towns (Garret, Nov 9)')
    if str(dt) >= '2026-11-10':   # Nov 10 layout: two halves, each fact once
        if s.count('<div class="part">')!=2: fails.append('LAYOUT: need the two part dividers (The News, The Almanac)')
        if 'class="bigtemp"' in s: fails.append('LAYOUT: no big temperature in the Weather Glass (the tile has it)')
        if '<span class="o">' in s.split('<h2 class="sec">',1)[-1].split('<div class="colo">')[0]: fails.append('LAYOUT: section heads are plain, no ornament spans')
        if 0 <= s.find('The Weather Glass') < s.find('The National Wire'): fails.append('LAYOUT: The News comes before The Almanac')
    # Nov 21 (Garret: "do them all"): quotes and Niagara coverage, checked against the morning feed. Warnings only.
    try:
        _news = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'news.json')) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'news.json')) else open('site/data/news.json'))
        _norm = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t).replace('&#8217;', "'").replace('&rsquo;', "'").replace('\u2019', "'").replace('\u2018', "'").replace('&amp;', '&').replace('\u201c', '"').replace('\u201d', '"')).lower().strip()
        _bodies = _norm(' '.join((it.get('body') or '') + ' ' + it.get('title', '') for sec in _news['sections'].values() for it in sec))
        _fam = s.split('From the Group Chat', 1)[-1][:600] if 'From the Group Chat' in s else ''
        for q in [q for para in re.findall(r'<p[^>]*>(.*?)</p>|<div class="pull">(.*?)<br>', s, re.S) for t in para for q in re.findall(r'"([^"\n]+?)"', re.sub(r'<[^>]+>', '', t).replace('&quot;', '"').replace('\u201c', '"').replace('\u201d', '"'))]:
            if len(q) < 25: continue
            frag = _norm(q).strip(' .,')
            if frag[:40] and frag[:40] in _norm(_fam): continue
            _parts = [x.strip(' .,') for x in re.split(r'\.\.\.|\u2026', frag) if len(x.strip(' .,')) >= 10]
            if not all(x[:40] in _bodies for x in _parts):
                warns.append(f'QUOTE NOT IN FEED (check it word for word against the source): "{q[:70]}"')
        _hw = s[s.find('The Home Wire'):s.find('<h2', s.find('The Home Wire') + 20)]
        if not re.search(r'Niagara|Tonawanda|Lockport|Lewiston|Wheatfield', _hw):
            _cut = (datetime.datetime.combine(dt, datetime.time(10)) - datetime.timedelta(hours=48)).isoformat()
            _hits = [it['title'] for it in _news['sections'].get('local', []) if it.get('published', '') >= _cut and re.search(r'Niagara|Tonawanda|Lockport|Lewiston|Wheatfield', it['title'] + ' ' + (it.get('body') or '')[:600])]
            if _hits: warns.append(f'NIAGARA: no Niagara County item in the Home Wire, but the feed has {len(_hits)}: ' + ' | '.join(h[:60] for h in _hits[:4]))
        # Nov 22 (Garret: "Level up"): the reviewer's repeat finds, caught before the review. Warnings only.
        _newshalf = s.split('<div class="part"><span>The Almanac', 1)[0]
        _wirep = [re.sub(r'<[^>]+>', ' ', t) for t in re.findall(r'<div class="wire[^"]*"><div>(.*?)</div></div>', _newshalf, re.S)]
        _wiretxt = ' '.join(_wirep)
        # numbers in the news half that no feed item carries
        _feedtxt = _bodies
        for _n in sorted(set(re.findall(r'\$?\d[\d,.]*\d%?|\$\d+%?|\d+%', _wiretxt))):
            _bare = _n.strip('$%').rstrip('.,')
            if len(_bare.replace(',', '').replace('.', '')) < 2 or re.fullmatch(r'(19|20)\d\d', _bare): continue
            if _bare not in _feedtxt and _bare.replace(',', '') not in _feedtxt:
                warns.append(f'NUMBER NOT IN FEED (source it or cut it): {_n}')
        # verbs stronger than the source
        for _v in ('admitted','admits','slammed','blasted','vowed','insisted','conceded','confessed','lashed','ripped','doubled down','refused','denied','confirmed','warned','claimed','begged','furious','outraged','stunned','shocked','historic','unprecedented','record-breaking'):
            if re.search(r'\b'+_v+r'\b', _wiretxt, re.I) and _v not in _bodies:
                warns.append(f'STRONG WORD NOT IN FEED (use the source\'s own word): "{_v}"')
        # subjects that ran in the last three editions
        _stop = set('The A An And Of In On At To For With From By After Before Over Into New Bills Jets Week Sunday Monday Tuesday Wednesday Thursday Friday Saturday Update Buffalo York Says Said Niagara Falls North Tonawanda Rochester Dunkirk Lockport Scottsville Erie Lake County Orchard Park Western'.split())
        def _keys(h): return {w for w in re.findall(r"\b[A-Z][a-z'A-Z]{2,}\b", re.sub(r'<[^>]+>', '', h)) if w not in _stop}
        _today = [(re.sub(r'<[^>]+>', '', h).strip(), _keys(h)) for h in re.findall(r'<h3>(.*?)</h3>', _newshalf, re.S)]
        for _k in range(1, 4):
            _pf = f'edition-{(dt - datetime.timedelta(days=_k)).isoformat()}.json'
            _pp = _pf if os.path.exists(_pf) else os.path.join('site', 'data', _pf)
            if not os.path.exists(_pp): continue
            _ph = re.findall(r'<h3>(.*?)</h3>', json.load(open(_pp))['body_html'], re.S)
            for _h, _ks in _today:
                if _h.startswith('Update') or 'Sunday Tax' in _h: continue
                for _o in _ph:
                    _shared = _ks & _keys(_o)
                    if len(_shared) >= 2:
                        warns.append(f'RAN {_k} DAY(S) AGO? "{_h[:50]}" ~ "{re.sub("<[^>]+>","",_o)[:50]}" (shared: {", ".join(sorted(_shared))}). Label it Update with new facts, or cut it.'); break
        # item-level repeats (Garret, Dec 12: headline-only matching missed Lockport) and one subject in two sections
        _sw = set("""about after again against also among another around because been before being between both called could during each every first from have here into just later least made many more most much never night other over people said says since some still such than that their them then there these they this those three through today under until very want were what when where which while will with would year years your morning afternoon evening reports report according gazette wkbw wgrz wivb observer rumblings billboard variety deadline journal news""".split())
        def _txt(h): return re.sub(r'\s+', ' ', re.sub(r'&[a-z#0-9]+;', ' ', re.sub(r'<[^>]+>', ' ', h))).lower()
        def _bi(t):
            w = [x for x in re.findall(r"[a-z][a-z'-]{3,}", t) if x not in _sw]
            return {(a, b) for a, b in zip(w, w[1:])}
        def _items(h):
            return [(re.sub(r'<[^>]+>', '', m.group(1)).strip(), _txt(m.group(0))) for m in re.finditer(r'<div class="wire[^"]*"><div>.*?<h3>(.*?)</h3>.*?</div></div>', h, re.S)]
        _mine = [(t, b) for t, b in _items(_newshalf)]
        for _k in range(1, 4):
            _pf = f'edition-{(dt - datetime.timedelta(days=_k)).isoformat()}.json'
            _pp = _pf if os.path.exists(_pf) else os.path.join('site', 'data', _pf)
            if not os.path.exists(_pp): continue
            _old = _items(json.load(open(_pp))['body_html'])
            for _t, _b in _mine:
                if _t.startswith('Update') or 'Sunday Tax' in _t or _t.startswith(('Bills', 'Jets')): continue
                for _ot, _ob in _old:
                    _sh = _bi(_b) & _bi(_ob)
                    if len(_sh) >= 3:
                        warns.append(f'ITEM RAN {_k} DAY(S) AGO? "{_t[:45]}" ~ "{_ot[:45]}" (shared: {"; ".join(" ".join(x) for x in sorted(_sh)[:4])}). Label it Update with new facts, or cut it.'); break
        _rest = re.sub(r'<div class="wire[^"]*"><div>.*?</div></div>', ' ', s, flags=re.S)
        _paras = [_txt(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', _rest, re.S)]
        for _t, _b in _mine:
            for _pa in _paras:
                _sh = _bi(_b) & _bi(_pa)
                if len(_sh) >= 2:
                    warns.append(f'SAME SUBJECT IN TWO SECTIONS? "{_t[:45]}" and "{_pa[:50]}" (shared: {"; ".join(" ".join(x) for x in sorted(_sh)[:4])}). One subject, one home.'); break
    except Exception as _e:
        warns.append(f'feed checks skipped: {_e}')
    # riddle: the answer must not have run before (Nov 12: an umbrella repeat got out)
    import glob as _g
    def _ans(html):
        m = re.search(r'Question of the Day:</b>\s*([^<]+)', html)
        return re.sub(r'^(an?|the)\s+', '', m.group(1).strip().rstrip('.').lower()) if m else None
    _a = _ans(s)
    if _a:
        for _f in sorted(_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site', 'data', 'edition-*.json')) + _g.glob('/home/claude/site/data/edition-*.json')):
            if str(dt) in _f: continue
            try: _b = _ans(json.load(open(_f))['body_html'])
            except Exception: continue
            if _b and _b == _a:
                fails.append(f'RIDDLE: answer "{_a}" already ran in {os.path.basename(_f)}'); break
    # Moon times (Nov 27: the reviewer caught a wrong moonset twice in a week). The Tonight line's
    # rise must match sky.py for today, and its set (the next morning's) must match sky.py for tomorrow.
    try:
        _sk = re.search(r'<p class="skynote">(.*?)</p>', s, re.S)
        if _sk:
            _t = re.sub(r'<[^>]+>', '', _sk.group(1))
            _sky = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sky.py')
            if not os.path.exists(_sky): _sky = os.path.join('site', 'tools', 'sky.py')
            def _moon(d):
                o = subprocess.run([sys.executable, _sky, d], capture_output=True, text=True, timeout=60).stdout
                m = re.search(r'MOON.*?rise ([\d:]+ [ap]\.m\.).*?set ([\d:]+ [ap]\.m\.)', o)
                return m.groups() if m else (None, None)
            _r0, _ = _moon(str(dt)); _, _s1 = _moon(str(dt + datetime.timedelta(days=1)))
            _mr = re.search(r'rises at (\d{1,2}:\d{2})', _t); _ms = re.search(r'sets at (\d{1,2}:\d{2})', _t)
            if _mr and _r0 and _mr.group(1) != _r0.split()[0]:
                fails.append(f'MOONRISE: Tonight line says {_mr.group(1)}, sky.py {dt} says {_r0}')
            if _ms and _s1 and _ms.group(1) != _s1.split()[0]:
                fails.append(f'MOONSET: Tonight line says {_ms.group(1)}, but the coming night\'s set (sky.py {dt + datetime.timedelta(days=1)}) is {_s1}')
    except Exception as _e:
        warns.append(f'moon check skipped: {_e}')
    if str(dt) >= '2026-11-14' and 'Next 24 hours' in s and not re.search(r'<svg[^>]*data-start="\d{1,2}"', s):
        fails.append('LIVE: the 24-hour curve svg needs data-start="<hour of its first point, 0-23>" for the NOW marker')
    if str(dt) >= '2026-11-15' and 'Next 24 hours' in s and 'BARS: CHANCE OF RAIN OR SNOW' not in s:
        fails.append('CURVE: build the 24-hour curve with tools/curve.py (the old sparkline is retired, Nov 14)')
    # 2. issue number consistent
    nos=set(re.findall(r'No\.\s*(\d+)',s))-{'1'}
    if nos and nos!={str(ed['no'])}: fails.append(f'ISSUE NO mismatch: {nos} vs {ed["no"]}')
    # 3. big temperature matches the masthead tile
    tile=re.search(r'<div class="tile good"><div class="v">(\d+)&deg;',s)
    big=re.search(r'<div class="bigtemp">(\d+)<sup>',s)
    if tile and big and tile.group(1)!=big.group(1):
        fails.append(f'TEMP mismatch: tile {tile.group(1)} vs bigtemp {big.group(1)}')
    # 4. yesterday's date must not appear
    if prev and prev['date'] in s: fails.append(f'STALE DATE {prev["date"]} in body')
    # 4b. the masthead must carry this edition's own day and date (Dec 31: a rehearsal printed Thursday on Friday's paper and nothing noticed)
    _dl=re.search(r'<div class="dateline">(.*?)</div>',s,re.S); _dl=re.sub(r'[\s,]+',' ',re.sub(r'<[^>]+>|&middot;|·',' ',_dl.group(1))) if _dl else ''
    if f"{dt:%A} {dt:%B} {dt.day} {dt.year}" not in _dl: fails.append(f'MASTHEAD DATE: says "{_dl.strip()[:60]}", this paper is {dt:%A}, {dt:%B} {dt.day}, {dt.year}')
    # 5. recycled text from yesterday (long identical blocks)
    if prev:
        def blocks(x):
            out=set()
            for pat in (r'<p>(.*?)</p>', r'<div class="line"[^>]*>(.*?)</div>'):
                out |= set(b.strip() for b in re.findall(pat,x,flags=re.S) if len(b)>120)
            return out
        dupes=blocks(s)&blocks(prev['body_html'])
        for dpe in list(dupes)[:6]: warns.append('RECYCLED: '+re.sub('<[^>]+>','',dpe)[:70])
    # 6. duplicate headlines inside today's paper
    heads=[re.sub('<[^>]+>','',h).strip() for h in re.findall(r'<h3>(.*?)</h3>',s,flags=re.S)]
    seen={}
    for h in heads: seen[h]=seen.get(h,0)+1
    for h,c in seen.items():
        if c>1: fails.append(f'DUPLICATE HEADLINE: {h}')
    # 8. stacked rules
    if re.search(r'(?:<div class="dbl"><div class="a"></div><div class="b"></div></div>\n){2,}',s):
        fails.append('STACKED RULES')
    # 9. one-day items must not persist
    for once in ['From the Group Chat','Sunday Spotlight','The Week Ahead','The Week in the Glass',
                 'The Sunday Question','Monday Morning Quarterback']:
        if once in s:
            ok = (once=='Monday Morning Quarterback' and dt.weekday()==0) or \
                 (once in('Sunday Spotlight','The Week Ahead','The Week in the Glass','The Sunday Question') and dt.weekday()==6) or \
                 (once=='From the Group Chat')
            if not ok: fails.append(f'ONE-DAY ITEM PERSISTED: {once}')
    # 9b. every visible web address must be a clickable link (Garret, Oct 18: older readers won't copy and paste)
    _vis=re.sub(r'<a [^>]*>.*?</a>','',s,flags=re.S)
    _vis=re.sub(r'<[^>]+>',' ',_vis)
    for _u in sorted(set(re.findall(r'\b(?:https?://\S*|tally\.so/\S*|benthambulletin\.github\.io\S*|(?:www\.)?[a-z0-9-]+\.(?:com|org|gov|net|edu)\b\S*)',_vis))):
        fails.append(f'UNLINKED URL: {_u}')
    # 9c. barometric pressure retired from the paper (Garret, Oct 21)
    if TODAY>='2026-10-22':
        for _bad,_why in (('The Barograph','Barograph section'),('class="baro','barograph trace/dial'),('&#8243;','inches-of-mercury reading')):
            if _bad in s: fails.append(f'PRESSURE RETIRED: {_why} still in the paper')
    # 10. barograph number matches pressure.json
    pr={x['date']:x['in'] for x in json.load(open('site/data/pressure.json'))}
    m=re.search(r'<div class="press">([\d.]+)',s)
    if m and TODAY in pr and abs(float(m.group(1))-pr[TODAY])>0.001:
        fails.append(f'BAROGRAPH {m.group(1)} vs pressure.json {pr[TODAY]}')
srv=subprocess.Popen([sys.executable,'-m','http.server','8765'],cwd='/home/claude/site',
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.2)
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    pg.goto('http://localhost:8765/' + (TODAY.replace('-', '/') + '/' if TODAY >= '2027-01-01' else ''))   # from Jan 1 the front page is the app page (app_shot.py draws it); this reads the full long page; pg.wait_for_timeout(1500)
    pg.screenshot(path='shot.png',full_page=True)
    for sel in ['.fam','h1.mast','.wire p','.press','.bigtemp']:
        v=pg.evaluate(f"(e=>e?getComputedStyle(e).fontSize:'absent')(document.querySelector('{sel}'))")
        print(f'{sel:12} {v}')
        if sel=='.fam' and v!='absent' and float(v[:-2])>22: fails.append(f'TYPE TOO BIG: {sel} {v}')
    pw=pg.evaluate("(e=>e?e.naturalWidth:0)(document.querySelector('.frame img'))")
    broken=pg.evaluate("[...document.images].filter(i=>!i.naturalWidth && !i.closest('.radar')).length")
    fonts=pg.evaluate("document.fonts.check('16px LO') && document.fonts.check('16px PF') && document.fonts.check('16px AR')")
    print('plate',pw,'broken',broken,'fonts',fonts)
    if broken: fails.append(f'{broken} BROKEN IMAGES')
    if not fonts: fails.append('FONTS NOT LOADED')
srv.terminate()
im=Image.open('shot.png'); w,h=im.size
for i in range(5): im.crop((0,i*h//5,w,(i+1)*h//5)).resize((w//2,h//10)).save(f'r{i}.png')
# the app-style front page (from Jan 1, 2027): it exists, nothing is missing from it, and all four tabs draw
if TODAY and TODAY >= '2027-01-01':
    _r = next(d for d in ('/home/claude/site', '/home/claude/benthambulletin.github.io') if os.path.exists(os.path.join(d, 'link.txt')))
    _h = open(os.path.join(_r, 'index.html')).read()
    if 'id="t-weather"' not in _h: fails.append('APP PAGE: the front page is not the app page (run tools/app_page.py and read the error)')
    else:
        if f'data-id="{TODAY}"' not in _h: fails.append("APP PAGE: today's one-tap poll is missing")
        # "test-callout-<date>" is the live id for replies to Margo's hello; anything else starting test- is practice
        if re.search(r'data-id="test-(?!callout-20)', _h) or 'data-id="test-callout-2099' in _h or 'Practice poll' in _h: fails.append('APP PAGE: practice poll on the live page')
        _c = subprocess.run([sys.executable, 'tools/app_check.py', TODAY, 'index.html'], cwd=_r, capture_output=True, text=True); print(_c.stdout.strip())
        if _c.returncode: fails.append('APP PAGE: something in the edition is missing from the front page')
        _s = subprocess.run([sys.executable, 'tools/app_shot.py'], cwd=_r, capture_output=True, text=True); print(_s.stdout.strip())
        if _s.returncode: fails.append('APP PAGE: ' + (_s.stdout.strip().split('\n')[-1] or _s.stderr[-200:]))
        _v = json.load(open(os.path.join(_r, 'data/votes.json'))) if os.path.exists(os.path.join(_r, 'data/votes.json')) else {}
        if TODAY > '2027-01-01' and _v.get('fetched_utc', '')[:10] < TODAY: warns.append('VOTES: data/votes.json is not from this morning; dispatch votes.yml')
print('\n--- WARNINGS ---'); [print(' ?',x) for x in warns] or print(' none')
print('--- FAILURES ---'); [print(' X',x) for x in fails] or print(' none')
# the picture for the morning text and the link card (Garret, Dec 24)
try:
    from PIL import Image as _PI
    _root = next(d for d in ('/home/claude/site', '/home/claude/benthambulletin.github.io', '.') if os.path.exists(os.path.join(d, 'link.txt')))
    _og = re.search(r'property="og:image" content="https://benthambulletin\.github\.io/([^"?]+)', open(os.path.join(_root, TODAY.replace('-', '/'), 'index.html')).read())
    for _p in ([_og.group(1)] if _og else []) + ['text.jpg']:
        if _PI.open(os.path.join(_root, _p)).width < 900: print('  TEXT PICTURE under 900px wide:', _p); fails.append('TEXT PICTURE too small: ' + _p)
    if not _og: print('  TEXT PICTURE: no og:image'); fails.append('TEXT PICTURE: the page has no og:image')
except Exception as _e:
    print('  TEXT PICTURE missing:', _e); fails.append(f'TEXT PICTURE missing: {_e}')
print('\nRESULT:', 'BLOCKED' if fails else 'clear')
