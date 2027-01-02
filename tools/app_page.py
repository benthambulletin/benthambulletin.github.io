"""The app-style front page (Garret, Dec 29, 2026: "set this up more like an app"; "Hook it up", live from Jan 1, 2027).
Reads a finished edition page (/YYYY/MM/DD/index.html, still built and QC'd the usual way) and lays it out in four tabs.
Usage: python3 tools/app_page.py YYYY-MM-DD [--live OUTFILE]    without --live it writes the practice page, /preview/app/
Every section of the edition lands somewhere; tools/app_check.py fails the build if a sentence goes missing.
Edition JSON may carry: "remember": [["Gregg","..."], ...] for Margo's "I remember everything"."""
import re,sys,os,html,json,datetime as dt
from zoneinfo import ZoneInfo
D=sys.argv[1]; LIVE='--live' in sys.argv; OUT=sys.argv[sys.argv.index('--live')+1] if LIVE else sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else 'preview/app/index.html'   # --out: a practice page at another address
Y,M,DD=D.split('-'); src=open(f'{Y}/{M}/{DD}/index.html').read().replace('>My Opinion, Not That You Asked</h2>','>From Margo&rsquo;s Desk</h2>'); NY=ZoneInfo('America/New_York')
if LIVE and '<a href="/#margo">A)' in src: sys.exit('This long page is already finished (its votes point at the front page). Run bulletin_site.py to rebuild both; app_page.py alone would lose the poll and the call-out.')
ED=json.load(open(f'data/edition-{D}.json')) if os.path.exists(f'data/edition-{D}.json') else {}
VOID={'br','img','hr','input','meta','link','circle','rect','path','line','polyline','polygon','stop','animate','use'}
def blocks(s):
    """Top-level elements of a piece of HTML, in order."""
    out=[];d=0;st=None
    for m in re.finditer(r'<(/?)([a-zA-Z][\w-]*)([^>]*)>',s):
        c,t,a=m.group(1),m.group(2).lower(),m.group(3)
        if d==0 and not c:
            st=m.start()
            if t in VOID or a.endswith('/'): out.append(s[st:m.end()]); continue
            d=1; continue
        if t in VOID or a.endswith('/'): continue
        d+=-1 if c else 1
        if d==0: out.append(s[st:m.end()])
        d=max(d,0)
    return out
def cls(b): m=re.match(r'<\w+[^>]*class="([^"]*)"',b); return m.group(1).split() if m else []
def inner(b): return b[b.index('>')+1:b.rindex('</')]
def text(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def between(a,b,s=src): i=s.index(a)+len(a); return s[i:s.index(b,i)]
def h3(w): return re.search(r'<h3>(.*?)</h3>',w,re.S).group(1)
# every section, by name
_b=re.split(r'<h2 class="sec">(.*?)</h2>',src[src.index('<div class="part">'):src.index('<div class="colo">')],flags=re.S)
SEC={}
for k,v in zip(_b[1::2],_b[2::2]):
    k=re.sub(r'<[^>]+>','',k).split(' &middot; ')[0].strip(); v=re.sub(r'<div class="part">.*?</div>','',v,flags=re.S); v=re.sub(r'<div class="(?:dbl|livealert[^"]*|alert livealert)"[^>]*>.*?</div>','',v,flags=re.S); SEC[k]=v
def take(k): return SEC.pop(k,'')
nat,fam,chat,home,marq,poll,ask,desk,grid,spot,wx,sky,cal,ahead,sunq,led,otd,q=[take(k) for k in ('The National Wire','Family Today','From the Group Chat','The Home Wire','The Marquee','Today&rsquo;s Poll','Ask Margo','From Margo&rsquo;s Desk','The Gridiron','The Sunday Spotlight','The Weather Glass','The Almanac Sky','Coming Up','The Week Ahead','The Sunday Question','The Ledger','On This Day','Question of the Day')]
FC=json.load(open('data/forecast.json')); TW=FC['towns']; NT=TW['North Tonawanda']; ST={'North Tonawanda':'KIAG','Dunkirk':'KDKK','Scottsville':'KROC'}
def clock(iso):
    t=dt.datetime.fromisoformat(iso).astimezone(NY); return t.strftime('%-I:%M ')+('a.m.' if t.hour<12 else 'p.m.')
def deg(v): return '&ndash;' if v is None else f'{v}&deg;'
def cap1(s): return s[0].upper()+s[1:] if s and s[0]!='<' else s
CRED={}   # photo credits, gathered here and printed small at the foot of the page
BEE='<span class="bb"><img src="/assets/bee-b.webp" width="438" height="382" alt=""><img class="wl" src="/assets/bee-l.webp" width="438" height="382" alt=""><img class="wr" src="/assets/bee-r.webp" width="438" height="382" alt=""></span>'   # the bee in three pieces, so the wings can beat
def capline(c,k,override=None):
    """One short line under a picture; the credit goes to the foot of the page (Garret, Dec 30: captions "feels like that's a lot of real estate")."""
    m=re.search(r'\s*\b(?:File photos?|Photos?|Images?|Photo illustration)\b.*$',c,re.S); cr=m.group(0).strip() if m else ''; t=c[:m.start()].strip() if m else c
    line=(override or re.split(r'(?<=[.!?])\s+(?=[A-Z])',t)[0]).strip().rstrip('.'); CRED[k]=f'{line}. {cr}' if cr else ''; return line
END='<span class="endb" aria-hidden="true"></span>'
FAMILY='Ariel|Claire|Derek|Garret|Gregg|Joanne|Kaylani|Leah|Luka|Tommy|Tom'
no=re.search(r'No\. (\d+)',src).group(1); date=re.sub(r'\s*&middot;\s*',', ',between('<div class="dateline">','</div>'),count=1).replace(' &middot; ',', ')
plate=re.search(r'<img src="([^"]*plate[^"]*)" alt="([^"]*)"',src); cap=between('<div class="plate-sub">','</div>') if plate and 'class="plate-sub"' in src else ''
colo=between('<div class="colo"><div class="s">','</div>')

# ---- weather drawing
SUN='<circle cx="16" cy="16" r="6" fill="#d9a62e"/><path d="M16 3v4M16 25v4M3 16h4M25 16h4M6.800 6.800l2.800 2.800M22.400 22.400l2.800 2.800M25.200 6.800l-2.800 2.800M9.600 22.400l-2.800 2.800" stroke="#d9a62e" stroke-width="2.200" stroke-linecap="round"/>'
def cloud(y=0,f='#8b95a8'): return f'<path transform="translate(0 {y})" d="M9 24a5.500 5.500 0 0 1-.500-11A7.500 7.500 0 0 1 23 14.500a4.800 4.800 0 0 1 0 9.500z" fill="{f}"/>'

def icon(s):
    s=s.lower(); snow='snow' in s or 'flurr' in s; rain='rain' in s or 'shower' in s or 'drizzle' in s
    if snow or rain:
        m=''
        for k,a in enumerate((11,16,21)): m+=f'<circle cx="{a}" cy="{26+2*(k%2)}" r="1.500" fill="#14213d"/>' if snow and (not 'rain' in s or k%2) else f'<path d="M{a} 23.500l-1.500 5" stroke="#3d78a0" stroke-width="2" stroke-linecap="round"/>'
        g=cloud(-3)+m
    elif 'partly' in s or 'mostly sunny' in s or 'mostly clear' in s: g=f'<g transform="translate(5 -4) scale(.85)">{SUN}</g>'+cloud(3)
    elif 'sunny' in s or 'clear' in s: g=SUN
    else: g=cloud(-2)
    return f'<svg class="ic" viewBox="0 0 32 32" aria-hidden="true">{g}</svg>'

def words(q):
    s=q['short'].lower(); m=re.search(r'Chance of precipitation is (\d+)%',q['detail']); pop=int(m.group(1)) if m else int(round((q.get('pop') or 0)/10)*10)
    sn=any(k in s for k in ('snow','flurr')); rn=any(k in s for k in ('rain','drizzle')) or ('shower' in s and not sn)
    if not (sn or rn): return s.split(' then ')[0]
    kind='rain or snow' if sn and rn else 'snow' if sn else 'rain'
    return f'{pop}% chance of {kind}' if pop else kind

TOWNS=('North Tonawanda','Dunkirk','Scottsville')
def seq(t):
    """Day rows: (name, period, high, low)."""
    P=[q for q in TW[t]['periods'] if q['name']!='Overnight']; rows=[]; k=0
    while k<len(P) and len(rows)<6:
        q=P[k]
        if 'ight' in q['name']: rows.append((q['name'],q,None,q['temp'])); k+=1
        else: rows.append((q['name'],q,q['temp'],P[k+1]['temp'] if k+1<len(P) else None)); k+=2
    return rows

STARS=''.join(f'<circle cx="{a}" cy="{b}" r="{c}" fill="#f4f1e8" opacity="{d}"/>' for a,b,c,d in ((28,60,1,.7),(70,118,.8,.5),(112,46,.9,.6),(150,92,.7,.5),(196,34,1,.6),(228,120,.8,.45),(258,64,.7,.5),(348,150,.9,.5),(366,46,.8,.6),(48,190,.7,.4),(176,170,.7,.35),(312,196,.8,.4)))
import random as _r; _r.seed(7)
STARS=re.sub(r'<circle ',lambda m:f'<circle style="animation-delay:-{_r.uniform(0,6):.1f}s" ',STARS)
RAIN=''.join(f'<path d="M{x:.0f} {y:.0f}l-7 24" style="animation-delay:-{_r.uniform(0,1):.2f}s;animation-duration:{_r.uniform(.75,1.05):.2f}s"/>' for x,y in ((_r.uniform(0,410),_r.uniform(-60,60)) for _ in range(34)))
FLAKES=''.join(f'<circle cx="{_r.uniform(-10,400):.0f}" cy="-12" r="{_r.uniform(1.3,3.2):.1f}" style="animation-delay:-{_r.uniform(0,12):.1f}s;animation-duration:{_r.uniform(7,13):.1f}s"/>' for _ in range(46))
CL='<path d="M-20 0a46 46 0 0 1 70-52 66 66 0 0 1 118-18 52 52 0 0 1 84 26 40 40 0 0 1 58 44z"/>'
def gusts(w,v):
    """Streaks across the lake, blowing the way the wind is, faster when it is faster."""
    import math
    m=re.search(r'\d+',v or ''); sp=float(m.group()) if m else 0
    if sp<3: return ''
    dx,dy=w[2]-w[0],w[3]-w[1]; d=math.hypot(dx,dy) or 1; dx,dy=dx/d,dy/d; nx,ny=-dy,dx; o=''
    for i in range(-9,10):
        cx,cy=190+nx*i*17,143+ny*i*17; o+=f'<path d="M{cx-dx*190:.0f} {cy-dy*190:.0f}L{cx+dx*190:.0f} {cy+dy*190:.0f}" style="animation-delay:-{(i*37)%50/10:.1f}s"/>'
    return f'<g class="strk" clip-path="url(#lkc)" style="--t:{max(1.6,60/sp):.1f}s">{o}</g>'
def first(p):
    """First sentence; not fooled by "U.S.", "Aug. 2", "6 p.m. and" or "E! News"."""
    for m in re.finditer(r'[.!?](?:&rdquo;|&rsquo;|</b>|</i>)*(?=\s|$)',p):
        a=p[:m.end()]; z=re.sub(r'^(?:\s|<[^>]+>|&[lr][sd]quo;)+','',p[m.end():])
        if re.search(r'(?:\b[A-Z]|\.[A-Z]|\b(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|St|Mr|Mrs|Ms|Dr|Gov|Sen|Rep|Jr|Sr|vs|No|Lt|Col|Inc|Co))\.$',a) or re.search(r'\bE!$',a) or z[:1].islower() or a.count('&ldquo;')>a.count('&rdquo;') or a.count('<b>')>a.count('</b>') or a.count('<a ')>a.count('</a>') or a.count('(')>a.count(')'): continue
        return a
    return p

def headline(t):
    t=t.replace('Update: ',''); k=t.split(' &middot; ',1); return ('',t.replace(' &middot; ',', ')) if 'Tax' in t else (k[0],k[1]) if len(k)==2 and len(k[0])<22 else ('',t)

NAMES=['Ariel','Claire','Derek','Garret','Gregg','Joanne','Kaylani','Leah','Tommy']; WAIT=[n for n in NAMES if n!='Derek']
BOX=open('data/poll-endpoint.txt').read().strip()   # the vote box; 'test-' polls never reach the paper
def poll1(pid,opts,seed,wait):
    import json as J
    b=''.join(f'<button type="button" class="pv" data-k="{k}" aria-pressed="false"><i class="fill"></i><b>{k}</b><span>{t}<em></em></span><strong></strong></button>' for k,t in opts)
    return f'<div class="tap" data-id="{pid if LIVE else "test-"+pid}" data-box="{BOX}" data-seed="{html.escape(J.dumps(seed))}" data-wait="{html.escape(J.dumps(wait))}">{b}<div class="who" hidden><p>One more tap: who are you? Your phone will remember.</p><div>{"".join(f"<button type=\"button\" data-n=\"{n}\">{n}</button>" for n in NAMES)}</div></div><p class="st8" role="status"></p></div>'

# ---- the sky
def cell(k,s): m=re.search(r'<div class="k">'+k+r'</div>.*?(?:<div class="v">(.*?)</div>)?<div class="s">(.*?)</div>',s,re.S); return (m.group(1) or '',m.group(2)) if m else ('','')
moon=re.search(r'<svg class="moonmini".*?</svg>',sky,re.S).group(0).replace('#1c2128','#4a5d86').replace('opacity=".25"','opacity=".55"').replace('#e9eef2','#f3e7bd')
lit=re.search(r'</svg>\s*<div class="s">(.*?)</div>',sky,re.S).group(1)
stars=''.join(b for b in blocks(sky) if 'stars' in cls(b)); arc=''.join(b for b in blocks(sky) if 'sunarc' in cls(b)); daylight=cell('Daylight',sky)
skynotes=[re.sub(r'^<b>Tonight:</b>\s*','',inner(b)) for b in blocks(sky) if b.startswith('<p')]+[b for b in blocks(sky) if 'line' in cls(b)]
rise,sett=[int(v) for v in re.search(r'data-rise="(\d+)" data-set="(\d+)"',arc).groups()]
MON='Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec'
def nb(s): return re.sub(r'\b('+MON+r')(\.?) (\d)',r'\1\2&nbsp;\3',s)
def moonlong():
    v,s=daylight; ls=s.replace('&minus;','-'); more='less' if '-' in ls else 'more'; ls=ls.replace('+','').replace('-','').replace('sec','seconds').replace('min','minutes').strip()
    big=lit if lit.lower().startswith(('full','new','half','first','last')) else 'The moon is '+('a ' if re.search('crescent|moon|sliver',lit.lower()) and not re.match(r'(an?|the) ',lit.lower()) else '')+lit
    day=f'<p class="key day">{v} of daylight, {ls} {more} than yesterday.</p>' if re.match(r'\d',ls) else f'<p class="key day">{v} of daylight, {s}.</p>'
    return f'<div class="moonp" id="sky">{moon}<h2>{cap1(big)}</h2>'+''.join(f'<p>{nb(t)}</p>' if not t.startswith('<div') else t for t in skynotes)+f'</div>{arc}{day}'
# ---- the poll and the call-out
opts=re.findall(r'<b>([A-H])</b> &nbsp;(.*?)(?=<br>|</p>)',poll,re.S); res=[]; ques=''
for b in blocks(poll):
    if b.startswith('<p') and '&nbsp;' in b and re.search(r'<b>A</b>',b) or 'tally-live' in cls(b): continue
    if 'font-size:1.15rem' in b: ques=inner(b)
    else: res.append(inner(b) if b.startswith('<p') else b)
NOTE='' if LIVE else '<p class="prac">Practice poll. Votes are saved and shared, but don&rsquo;t count yet.</p>'
def pollresult():
    """Yesterday's result: each answer, a bar, a count, the names. Edition JSON "result": {"q": "...", "rows": [["answer", ["Ariel","Tom"]], ...], "margo": "..."}; without the key it is read out of the poll text ("answer, 2 (Ariel, Tom)")."""
    if not res: return ''
    r=ED.get('result')
    if not r:
        m=re.match(r'<b>(.*?)</b>\s*(.*)$',res[0],re.S) or re.match(r'()(.*)$',res[0],re.S); q,body=m.groups()
        rows=[[re.sub(r'^[\s.,;:]+|[\s,;]+$','',a.replace('&ldquo;','').replace('&rdquo;','')),[n.strip() for n in w.split(',')]] for a,c,w in re.findall(r'(.+?),?\s*(?:&rdquo;)?\s*(\d+) \(([A-Z][\w ,]*)\)[.;]?',body,re.S)]
        mg=next((re.sub(r'^Margo:\s*','',x) for x in res[1:] if text(x).startswith('Margo:')),'')
        r={'q':q,'rows':rows,'margo':mg} if q and rows and sum(len(a) for a in res)<900 and len(res)<3 else None
    if not r: return '<h2 class="hd">Yesterday&rsquo;s poll</h2><div class="res">'+''.join(f'<p>{t}</p>' for t in res if not text(t).startswith('Margo:'))+'</div>'
    top=max([len(n) for _,n in r['rows']]+[1]); L=lambda a:a[0] if len(a)<2 else ', '.join(a[:-1])+' and '+a[-1]
    rows=''.join(f'<li{" class=\"w\"" if len(n)==top else ""}><p><b>{cap1(a)}</b><strong>{len(n)}</strong></p><i><u style="width:{len(n)/top*100:.0f}%"></u></i><span>{L(n) if n else "Nobody"}</span></li>' for a,n in sorted(r['rows'],key=lambda x:-len(x[1])))
    return f'<h2 class="hd">Yesterday&rsquo;s poll</h2><div class="res"><h3>{r["q"]}</h3><ul>{rows}</ul>'+'</div>'
def pollblock():
    if not (ques and opts): return poll
    return pollresult()+f'<h2 class="hd">Today&rsquo;s poll</h2><div class="ballot2"><h3>{ques}</h3>'+poll1(D,opts,{},WAIT)+NOTE+'</div>'
WX=[]                                    # Weather Glass in groups: [heading, blocks]
for b in blocks(wx):
    if 'touch-head' in cls(b): WX.append([inner(b),[]])
    elif not WX: WX.append(['',[b]])
    else: WX[-1][1].append(b)
def pull(test):
    got=[]
    for g in WX:
        for b in list(g[1]):
            if test(b): got.append(b); g[1].remove(b)
    return got
alertbox=''.join(pull(lambda b:'alert' in cls(b) and 'livealert' not in cls(b))); pull(lambda b:'livealert' in cls(b) or 'nowline' in cls(b) or b.startswith('<div style="display:flex'))
wl=''.join(inner(b) for b in pull(lambda b:'wlede' in cls(b)))
def callout():
    """Margo's daily question to one person, lifted out of the weather line."""
    parts=[p for p in wl.split('<br>') if 'EqxJpo' not in p]; w=parts[0] if parts else ''; more=parts[1:]
    m=re.search(r'<a href="[^"]*(?:pick=A|rjxDpl)"',w)
    if not m: return ' '.join(parts),'',''
    pre=w[:m.start()]; hits=list(re.finditer(r'(?:^|(?<=[.!?] )|(?<=; ))('+FAMILY+r'), ',pre)) or list(re.finditer(r'\b('+FAMILY+r'), ',pre))
    if not hits: return ' '.join(parts),'',''
    h=hits[-1] if len(hits)==1 or len(pre)-hits[-1].start()>40 else hits[-2]; who=h.group(1); ask1=cap1(pre[h.end():].strip()); links=re.findall(r'<a href="[^"]*pick=([A-H])">[A-H]\) (.*?)</a>',w)
    body=w[:h.start()].strip(); tail=''.join(f'<p>{t}</p>' for t in more)
    end=re.sub(r'^[\s?.!)]+','',w[w.rfind('</a>')+4:]) if links else ''; end=re.sub(r'^(?:Tap one|Tap your answer|One tap)[.!]\s*','',end).strip()   # anything she says after the choices
    if end: ask1+=f'</p><p>{end}'
    if links: x=f'<p>{ask1}</p>'+poll1('callout-'+D,[(k,cap1(t)) for k,t in links],{},[])
    else: x=f'<p>{ask1}</p><a class="btn askbtn" href="https://tally.so/r/rjxDpl">Answer her</a>'
    return body,who,x+tail+(NOTE.replace('Practice poll. ','Practice. ') if links else '')
wbody,who,callhtml=callout()
# ---- weather blocks
radar=''.join(pull(lambda b:'radar' in cls(b))); pull(lambda b:b.startswith('<script') or 'strip5' in cls(b) or 'wxrow' in cls(b))
rec=''.join(pull(lambda b:'line' in cls(b) and '>Records<' in b)); pull(lambda b:'line' in cls(b) and '>Next 24 hours<' in b); pull(lambda b:b.startswith('<svg') and 'data-start=' in b[:400])
lake=''.join(pull(lambda b:b.startswith('<svg') and 'viewBox="0 0 380 412"' in b[:200])); lakecap=''.join(pull(lambda b:'gauge minus Toledo' in b))
def spline(P,close=False):
    n=len(P); g=lambda i:P[i%n] if close else P[min(max(i,0),n-1)]; s=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); s+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(d[0]-b[0])/6:.1f} {c[1]-(d[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return s+('Z' if close else '')
def lakeart(s):
    """tools/erie_graphic.py's numbers and shapes, redrawn to match the page; the original drawing if anything can't be read."""
    try:
        t=[(float(a),float(b),html.unescape(re.sub('<[^>]+>','',c))) for a,b,c in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>(.*?)</text>',s)]
        v=[c for a,b,c in t if b==46]; u=[c for a,b,c in t if b==69]; say=next(c for a,b,c in t if b==263); pts=[tuple(map(float,q.split(','))) for q in re.search(r'<polygon points="([^"]+)"',s).group(1).split()][:-1]
        pth=[(float(a),float(b)) for a,b in re.findall(r'[ML]([\d.]+),([\d.]+)',re.search(r'<path d="(M[^"]+)" fill="none"',s).group(1))]; w=[float(k) for k in re.search(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"[^>]*marker-end',s).groups()]
        ax=[(a,re.sub(r'(\d+)([ap])$',lambda m:m.group(1)+(' a.m.' if m.group(2)=='a' else ' p.m.'),c)) for a,b,c in t if b==372]; top=next(c for a,b,c in t if b==281); wc=re.sub(r'^Buffalo gauge, ','',u[2]); wc=re.sub(r'\b(\d+)([ap])\b',lambda m:m.group(1)+(' a.m.' if m.group(2)=='a' else ' p.m.'),wc)
        st=''.join(f'<div><b>{html.escape(a)}</b><span>{b}</span><em>{html.escape(c)}</em></div>' for a,b,c in ((v[0],'water off Buffalo',u[0]),(v[1],'ice cover',u[1]),(v[2],'mph wind at Buffalo',wc)))
        cx,cy=(w[0]+w[2])/2,(w[1]+w[3])/2; k=.62; w=[cx+(w[0]-cx)*k,cy+(w[1]-cy)*k,cx+(w[2]-cx)*k,cy+(w[3]-cy)*k]
        town=''.join(f'<circle cx="{a}" cy="{b}" r="3.2" fill="#14213d"/><text x="{a+dx}" y="{b+dy}" text-anchor="{an}" class="lt">{n}</text>' for n,a,b,dx,dy,an in (('Toledo',29.9,177.3,-6,22,'start'),('Cleveland',152.7,192,0,21,'middle'),('Erie, Pa.',263.2,148.5,6,19,'middle'),('Dunkirk',315.6,124.5,2,20,'start'),('Buffalo',346.7,95,4,-10,'end')))
        m=f'<svg class="lakemap" viewBox="8 68 366 152" role="img" aria-label="Lake Erie from Toledo to Buffalo, with the wind direction"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#a9c3d3"/><stop offset="1" stop-color="#7fa5bd"/></linearGradient><marker id="ew2" markerWidth="9" markerHeight="9" refX="6" refY="4.500" orient="auto"><path d="M1 1L7 4.500L1 8" fill="none" stroke="#14213d" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></marker><clipPath id="lkc"><path d="{spline(pts,True)}"/></clipPath></defs><path d="{spline(pts,True)}" fill="url(#lg)"/>{gusts(w,v[2])}<line x1="{w[0]:.1f}" y1="{w[1]:.1f}" x2="{w[2]:.1f}" y2="{w[3]:.1f}" stroke="#14213d" stroke-width="1.800" stroke-linecap="round" marker-end="url(#ew2)"/>{town}</svg>'
        d=spline(pth); z=f'<svg class="slosh" viewBox="8 262 366 128" role="img" aria-label="{html.escape(say)}"><path d="{d}L364 319L44 319Z" fill="#a9c3d3" opacity=".55"/><line x1="44" y1="319" x2="364" y2="319" stroke="#8b95a8" stroke-width="1"/><path d="{d}" fill="none" stroke="#14213d" stroke-width="2.600" stroke-linecap="round"/><circle cx="{pth[-1][0]}" cy="{pth[-1][1]}" r="4.500" fill="#b07f2a"/><text x="44" y="282" class="lt">Buffalo higher</text><text x="44" y="363" class="lt">Toledo higher</text>'+''.join(f'<text x="{a}" y="385" text-anchor="{"start" if a<60 else "end" if a>350 else "middle"}" class="lt lq">{c}</text>' for a,c in ax)+'</svg>'
        return f'<div class="lstat">{st}</div>{m}<h3 class="sh">The slosh</h3><p class="say">{html.escape(say)} It&rsquo;s called a seiche: a southwest wind piles water up at Buffalo, a northeast wind pushes it to Toledo, and when the wind quits it sloshes back for hours.</p>{z}'
    except Exception as e: print('lake: kept the original drawing,',repr(e)); return s
if lake: lake=lakeart(lake)
if 'class="slosh"' not in lake: lake=re.sub(r'font-size="([\d.]+)"',lambda m:f'font-size="{max(10,float(m.group(1))*1.08):.1f}"' if float(m.group(1))<11 else m.group(0),lake)
snow=''.join(pull(lambda b:'line' in cls(b) and '>Snow so far<' in b)+pull(lambda b:'snow' in cls(b))); snowmore=re.sub(r'^.*?through \w+\.\s*','',inner(blocks(snow)[0])) if snow else ''
towns=''.join(pull(lambda b:'towns' in cls(b)))
TN=re.findall(r'<div class="n">(.*?)</div>\s*<div class="t">(.*?)(?:<sup>.*?</sup>)?</div>\s*<div class="d">(.*?)</div>',towns,re.S); T5={a:(b,c) for a,b,c in TN}
def snowbars():
    """Four yardsticks, one per town: snow stacked to what has fallen, a gold line at normal. A gauge with no number says so and never stops the page."""
    S=[]
    for a,v,d in re.findall(r'<div class="n">(.*?)</div>\s*<div class="t">(.*?)</div>\s*<div class="d">(.*?)</div>',snow,re.S):
        v=html.unescape(text(v)).replace('"','').strip(); d=html.unescape(text(d)); m=re.search(r'normal ([\d.]+)"?',d); x=re.sub(r'^[\s·,;]+|[\s·,;]+$','',d.replace(m.group(0),'') if m else d)
        S.append((a,v,float(v) if re.fullmatch(r'\d+(?:\.\d+)?',v) else None,float(m.group(1)) if m else None,x))
    if not S: return ''
    t=re.search(r'through (\w+)',snow); top=max([12]+[max(b or 0,c or 0) for _,_,b,c,_ in S])*1.06; B,H=262,196; n=len(S); cw=358/n; Y=lambda q:B-q/top*H; step=6 if top<=48 else 12 if top<=110 else 24; o=''
    for k,(a,v,b,c,x) in enumerate(S):
        cx=cw*(k+.5); L,W=cx-19,38; q=step/2; tk=''
        while q<top: big=abs(q/step-round(q/step))<1e-6; tk+=f'<path d="M{L:.1f} {Y(q):.1f}h{12 if big else 7}" stroke="#14213d" stroke-width="{1.6 if big else 1}"/>'+(f'<text class="yn" x="{L+W-4:.1f}" y="{Y(q)+4:.1f}">{q:.0f}</text>' if big and Y(q)>B-H+8 else ''); q+=step/2
        o+=f'<rect x="{L:.1f}" y="{B-H:.1f}" width="{W}" height="{H}" rx="3" fill="#ead9ae"/>{tk}'
        if c: o+=f'<path d="M{L-6:.1f} {Y(c):.1f}h{W+12}" stroke="#b3261e" stroke-width="2.500"/>'
        if b: y=Y(b); o+=f'<g class="pile"><path d="M{cx-cw/2+3:.1f} {B+1}C{cx-30:.1f} {B-1} {cx-26:.1f} {y:.1f} {cx-4:.1f} {y:.1f}S{cx+28:.1f} {B-2} {cx+cw/2-3:.1f} {B+1}Z" fill="#fff"/></g>'
        w1=a.split(' ') if len(a)>10 else [a]
        o+=f'<text class="yv" x="{cx:.1f}" y="30">{v}{chr(34) if b is not None else ""}</text>'+''.join(f'<text class="yt" x="{cx:.1f}" y="{B+24+18*z}">{w}</text>' for z,w in enumerate(w1))+(f'<text class="yc" x="{cx:.1f}" y="{B+26+18*len(w1)}">normal {c:g}"</text>' if c else '')
    lab=', '.join(f'{a} {v}'+(' inches' if b is not None else '')+(f' of a normal {c:g}' if c else '') for a,v,b,c,_ in S); ex=[f'{a}: {x}' for a,_,_,_,x in S if x]
    return f'<svg class="ystk" viewBox="0 0 358 340" role="img" aria-label="Snow since July 1. {html.escape(lab)}."><rect width="358" height="340" fill="#1d3260"/><path d="M0 {B}h358v80H0z" fill="#fff"/>{o}</svg><p class="key">Everything that has fallen since July 1{f", through {t.group(1)}" if t else ""}. The red line is normal for today.</p>'+(f'<p class="say">{html.escape(". ".join(ex))}.</p>' if ex else '')
def lakes():
    if 'class="slosh"' in lake and 'Lake Ontario' in T5: o=T5['Lake Ontario']; return f'<p class="say">Lake Ontario is {o[0]}&deg; off Rochester.</p>'
    e,o=T5.get('Lake Erie'),T5.get('Lake Ontario'); d=(o or e or ('',''))[1].split('&middot;')[-1].strip(); w=[f'Erie {e[0]}&deg; off Buffalo'] if e else []
    if o: w.append(f'Ontario {o[0]}&deg; off Rochester')
    return f'<p class="say">The water: {", ".join(w)}{f" ({d})" if d and len(d)<12 else ""}.</p>' if w else ''
dawn='<div class="line"><span class="lbl t">Dawn</span> '+', '.join(f'{T5[t][0]} in {t}' for t in ('North Tonawanda','Dunkirk','Scottsville') if t in T5)+'.</div>'
LATE=dt.datetime.fromisoformat(NT['observation']['time']).astimezone(NY).hour>=12
def group(name):
    for g in WX:
        if g[0].startswith(name): b=''.join(g[1]); g[1]=[]; return b
    return ''
gtoday=group('Today'); gweek=group('This week'); garound=group('Around us'); gtop=group('')
special=''.join(f'<h2 class="hd">{"The weekend" if a.startswith("The Weekend") else a.replace(" &middot; ",", ")}</h2>{"".join(b)}' for a,b in WX if b)
if LATE and not LIVE: gweek=''.join(b for b in blocks(gweek) if 'this morning' not in b)
def hero():
    tabs='';panes=''; hr=html.escape(json.dumps([[h['start'],h['temp'],h['short']] for h in NT['hourly']]))
    for n,t in enumerate(TOWNS):
        o=TW[t]['observation']; rows=seq(t); nm,q,hi,lo=rows[0]
        line=f'Tonight&rsquo;s low {deg(lo)}. Tomorrow&rsquo;s high {deg(rows[1][2])}.' if hi is None else f'High {deg(hi)}, low {deg(lo)}.'
        tabs+=f'<button type="button" data-town="{n}" aria-pressed="{"true" if n==0 else "false"}"><span>{t}</span></button>'
        panes+=f'<div class="ob pane" data-town="{n}" data-st="{ST[t]}" data-t="{o["time"]}"{"" if n==0 else " hidden"}><strong>{deg(o["temp_f"])}</strong><span>{o["text"].lower().replace("fog/mist","fog")}</span><p>{line}</p><em>as of {clock(o["time"])}</em></div>'
    return f"""<div class="wxhero" data-rise="{rise}" data-set="{sett}" data-hr="{hr}"><svg class="wxart" viewBox="0 0 390 430" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="nt">{STARS}</g><g class="dy"><circle cx="306" cy="196" r="40" fill="#e8c66a"/></g><g class="cl"><g class="c1"><g transform="translate(210 178) scale(.8)" opacity=".28">{CL}</g></g><g class="c2"><g transform="translate(-40 226) scale(.9)" opacity=".2">{CL}</g></g></g><g class="rainy">{RAIN}</g><g class="snowy">{FLAKES}</g></svg>
<div class="wxtop">{BEE}<h1>The Weather</h1></div>{panes}<div class="twn" role="group" aria-label="Pick a town">{tabs}</div><blockquote>{wbody}<cite>Margo, this morning</cite></blockquote></div>"""

def hours():
    h=NT['hourly'][:24]; T=[q['temp'] for q in h]; W,H,L,top,base=358,206,16,44,124; lo,hi=min(T),max(T); sp=max(5,hi-lo)
    X=lambda i:L+i*(W-2*L)/(len(T)-1); Y=lambda t:base-(t-lo)*(base-top)/sp; st=dt.datetime.fromisoformat(h[0]['start']).hour
    pts=' '.join(f'{X(i):.1f},{Y(t):.1f}' for i,t in enumerate(T)); o=f'<svg class="hours" viewBox="0 0 {W} {H-30}" data-start="{st}" role="img" aria-label="Hourly temperatures for North Tonawanda, high {hi}, low {lo}"><defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcbd80" stop-opacity=".75"/><stop offset="1" stop-color="#dcbd80" stop-opacity="0"/></linearGradient></defs><polygon points="{X(0):.1f},{base+28} {pts} {X(len(T)-1):.1f},{base+28}" fill="url(#hg)"/>'
    if lo<32<hi: o+=f'<line x1="{L}" x2="{W-L}" y1="{Y(32):.1f}" y2="{Y(32):.1f}" stroke="#3d78a0" stroke-dasharray="1 5" stroke-width="1.6" stroke-linecap="round"/>'
    S=[float(t) for t in T]   # whole-degree readings draw as stairs; ease them for the line only, the labels keep the real numbers
    for _ in range(3): S=[S[0]]+[(S[i-1]+2*S[i]+S[i+1])/4 for i in range(1,len(S)-1)]+[S[-1]]
    P2=[(X(i),Y(t)) for i,t in enumerate(S)]; pts=' '.join(f'{a:.1f},{b:.1f}' for a,b in P2); sm=f'M{P2[0][0]:.1f} {P2[0][1]:.1f}'
    for i in range(len(P2)-1):   # a smooth line through every reading (it never overshoots them)
        (x1,y1),(x2,y2)=P2[i],P2[i+1]; dx=(x2-x1)/2; s1=0 if i==0 or (y2-y1)*(y1-P2[i-1][1])<=0 else (y2-P2[i-1][1])/4; s2=0 if i+2>=len(P2) or (P2[i+2][1]-y2)*(y2-y1)<=0 else (P2[i+2][1]-y1)/4
        sm+=f'C{x1+dx:.1f} {y1+s1:.1f} {x2-dx:.1f} {y2-s2:.1f} {x2:.1f} {y2:.1f}'
    o=re.sub(r'<polygon points="[^"]*"',f'<path d="{sm}L{P2[-1][0]:.1f} {base+28}L{P2[0][0]:.1f} {base+28}Z"',o)
    o+=f'<path d="{sm}" fill="none" stroke="#14213d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><polyline points="{pts}" fill="none" stroke="none"/>'
    if lo<32<hi: k=max(range(3,21),key=lambda i:min(abs(S[j]-32) for j in range(i-3,min(24,i+4)))); o+=f'<text x="{X(k):.1f}" y="{Y(32)+(-7 if S[k]<32 else 17):.1f}" text-anchor="middle" class="hf">32&deg; freezing</text>'
    im,ix=T.index(lo),T.index(hi)
    for i,dn in {ix:0,im:1}.items():
        a='start' if i<2 else 'end' if i>21 else 'middle'; o+=f'<text x="{X(i):.1f}" y="{Y(T[i])+(24 if dn else -13):.1f}" text-anchor="{a}" class="ht">{"low" if dn else "high"} {T[i]}&deg;</text>'
    for i in range(0,24,6):
        c=(st+i)%24; cl='noon' if c==12 else 'midnight' if c==0 else f'{c%12 or 12} {"a.m." if c<12 else "p.m."}'; o+=f'<text x="{X(i)-(6 if i==0 else 0):.1f}" y="{base+44}" text-anchor="{"start" if i==0 else "middle"}" class="hc">{cl}</text>'
    P=[q for q in NT['periods'] if q['name']!='Overnight'][:2]; b=P[1] if 'ight' in P[0]['name'] else P[0]; c=max(P,key=lambda q:q.get('pop') or 0); w=words(c); wet='chance' in w or w in ('rain','snow','rain or snow')
    nm=cell('Normal',wx)[0]; D={'N':'North','S':'South','E':'East','W':'West','NW':'Northwest','NE':'Northeast','SW':'Southwest','SE':'Southeast'}
    d,sp2=b['wind'].split(' ',1); d=D.get(d,d); fz=''
    return o+f'</svg><p class="say">{d} wind, {sp2}, {"tomorrow" if "ight" in P[0]["name"] else "today"}. '+(f'{w[0].upper()+w[1:]}{" tonight" if "ight" in c["name"] and "ight" not in P[0]["name"] else ""}.' if wet else 'Maybe a dusting of snow.' if any('ew snow accumulation' in (q.get('detail') or '') for q in P) else 'No rain or snow.')+f' A normal high is {nm}.{fz}</p>'

def weekhtml():
    A=[v for t in TOWNS for r in seq(t) for v in r[2:] if v is not None]; mn,mx=min(A),max(A); pc=lambda v:(v-mn)*100/(mx-mn); out=''
    for n,t in enumerate(TOWNS):
        h=''
        for name,q,hi,lo in seq(t):
            nm=name.replace("'","&rsquo;"); bar=f'<u style="left:{pc(lo):.0f}%;right:{100-pc(hi):.0f}%"></u>' if hi is not None and lo is not None else f'<u class="pdot" style="left:{pc(lo if hi is None else hi):.0f}%"></u>'
            h+=f'<div class="dr">{icon(q["short"])}<div><b>{nm}</b><span>{words(q)}</span></div><i>{lo if lo is not None else ""}</i><div class="rg">{bar}</div><strong>{hi if hi is not None else ""}</strong></div>'
        out+=f'<div class="wk" data-town="{n}"{"" if n==0 else " hidden"}><p class="key">Low to high, {t}</p>{h}</div>'
    return out

def band():
    o=NT['observation']; rows=seq('North Tonawanda'); nm,q,hi,lo=rows[0]; hr=html.escape(json.dumps([[h['start'],h['temp'],h['short']] for h in NT['hourly']]))
    line=f'Tonight {deg(lo)}. {rows[1][0]} {deg(rows[1][2])}, {words(rows[1][1])}.' if hi is None else f'High {deg(hi)}, low {deg(lo)}. {rows[1][0]} {deg(rows[1][2])}, {words(rows[1][1])}.'
    return f'<span class="tnow" data-hr="{hr}"><a href="#weather" class="ob" data-st="KIAG" data-t="{o["time"]}"><strong>{deg(o["temp_f"])}</strong> <span>{o["text"].lower().replace("fog/mist","fog")}</span><em hidden></em></a></span>'
    return f'<div class="band" data-hr="{hr}"><a href="#weather" class="ob" data-st="KIAG" data-t="{o["time"]}"><strong>{deg(o["temp_f"])}</strong><div><span>{o["text"].lower().replace("fog/mist","fog")}</span><em>{clock(o["time"])}</em></div></a><a href="#weather" data-to="sky" class="mo">{moon}<small>{lit.split(",")[0]}</small></a><p>{line}</p></div>'

# ---- news
def item(w):
    """Headline, first sentence, the rest (paragraphs, tables, charts) as HTML."""
    bs=[b for b in blocks(inner(blocks(inner(w))[0]) if cls(w)[:1]==['wire'] else inner(w)) if not b.startswith('<h3') and 'num' not in cls(b) and 'kick' not in cls(b)]
    t=h3(w)
    if not bs: return t,'',''
    if bs[0].startswith('<p') and len(text(bs[0]))>0:
        p=inner(bs[0]); a=first(p); r=p[len(a):].strip(); return t,a,(f'<p>{r}</p>' if r else '')+''.join(bs[1:])
    return t,'',''.join(bs)
def split1(w): t,a,r=item(w); return t,a,[r] if r else []
def stories(sec,full=99):
    """The first `full` stories open with their first sentence; the rest are one-line rows that open on a tap."""
    o='';n=0
    for w in (blocks(sec) if isinstance(sec,str) else sec):
        if 'wire' not in cls(w): o+=w if text(w) or '<svg' in w or '<img' in w else ''; continue
        t,a,r=item(w); pl,hl=headline(t); up='Update: ' in t; ph=nphoto(t); n+=0 if ph else 1
        if n>full and not ph:
            q=f'<small>{pl}{", update" if up and pl else "Update" if up else ""}</small>' if pl or up else ''; o+=f'<details class="row"><summary><h3 data-h="{html.escape(html.unescape(t))}">{hl}{q}</h3></summary><div>{f"<p>{a}</p>" if a else ""}{r}</div></details>'; continue
        o+=f'<article class="st{" pic" if ph else ""}">{ph}<h3 data-h="{html.escape(html.unescape(t))}">{hl}</h3>'+(f'<p class="pl">{pl}{", update" if up and pl else "Update" if up else ""}</p>' if pl or up else '')
        if a: o+=f'<p>{a}</p>'+(f'<div class="rest" hidden>{r}</div><button type="button" class="more">Read more</button>' if r else '')
        else: o+=r
        o+='</article>'
    return o
# One picture on the News page: edition JSON "news_photo": {"path": "assets/news/DATE.jpg", "story": "its headline, exactly", "alt": "...", "caption": "what it is + credit"}
NP=ED.get('news_photo') or (json.load(open('data/margo/remember.json')).get('photo-'+D) if os.path.exists('data/margo/remember.json') else None) or {}
def nphoto(t):
    if not NP or text(t)!=text(NP['story']): return ''
    v=__import__('hashlib').md5(open(NP['path'],'rb').read()).hexdigest()[:8]
    return f'<figure class="npic"><img src="/{NP["path"]}?v={v}" alt="{NP["alt"]}" loading="lazy"><figcaption>{capline(NP["caption"],"story")}</figcaption></figure>'
NB=blocks(nat); lead=next((b for b in NB if 'lead' in cls(b)),None) or NB[0]; NB.remove(lead)
lt,la,lr=item(lead); lp1=(la+' '+(inner(blocks(lr)[0]) if lr and lr.startswith('<p>') and la!=inner([b for b in blocks(inner(blocks(inner(lead))[0])) if b.startswith('<p')][0]) else '')).strip(); lrest=lr[len(blocks(lr)[0]):] if lp1!=la else lr
STORM='stormtab' in lead or '<table' in lead
def extra(k): return ED.get(k[0]) or (json.load(open('data/margo/remember.json')).get(k[1]+D) if os.path.exists('data/margo/remember.json') else None)
def vsrc(p): return f'/{p}?v={__import__("hashlib").md5(open(p,"rb").read()).hexdigest()[:8]}'
LP=extra(('lead_photo','lead-')); BOARD=extra(('board','board-'))
def rowhtml(w,n=0,opened=False):
    t,a,r=item(w); pl,hl=headline(t); up='Update: ' in t; q=f'<small>{pl}{", update" if up and pl else "Update" if up else ""}</small>' if pl or up else ''
    return f'<details class="row{" nr" if n else ""}"{" open" if opened else ""}{f" data-pin={chr(34)}{n}{chr(34)}" if n else ""}><summary>{f"<b class={chr(34)}pn{chr(34)}>{n}</b>" if n else ""}<h3 data-h="{html.escape(html.unescape(t))}">{hl}{q}</h3></summary><div>{f"<p>{a}</p>" if a else ""}{r}</div></details>'
# ---- Close to home: a real map of the counties (tools/wny_map.json, Census county lines), a pin for each story's town
PINS_AT={'letchworth':(42.57,-78.05),'north tonawanda':(43.039,-78.864),'tonawanda':(43.02,-78.88),'lockport':(43.171,-78.69),'niagara falls':(43.095,-79.05),'niagara gorge':(43.12,-79.06),'niagara county':(43.2,-78.77),'lewiston':(43.172,-79.036),'wheatfield':(43.1,-78.9),'dunkirk':(42.479,-79.334),'fredonia':(42.44,-79.332),'jamestown':(42.097,-79.235),'chautauqua county':(42.3,-79.4),'westfield':(42.322,-79.578),'rochester':(43.157,-77.615),'scottsville':(43.026,-77.753),'monroe county':(43.2,-77.7),'henrietta':(43.05,-77.62),'greece':(43.21,-77.69),'webster':(43.21,-77.43),'buffalo':(42.886,-78.878),'orchard park':(42.767,-78.744),'hamburg':(42.716,-78.829),'amherst':(42.978,-78.8),'cheektowaga':(42.903,-78.754),'grand island':(43.02,-78.96),'erie county':(42.75,-78.7),'batavia':(42.998,-78.187),'orleans county':(43.25,-78.2),'genesee county':(43,-78.2),'western new york':(42.8,-78.6),
 'brocton':(42.389,-79.441),'pomfret':(42.41,-79.35),'chautauqua':(42.21,-79.467),'silver creek':(42.544,-79.167),'wilson':(43.31,-78.826),'town of tonawanda':(42.985,-78.875),'the tonawandas':(43.03,-78.875),'tonawandas':(43.03,-78.875),'sherman':(42.16,-79.595),'sanborn':(43.137,-78.885),'hilton':(43.288,-77.793),'falconer':(42.119,-79.198),'ellicottville':(42.275,-78.673),'brockport':(43.214,-77.939),'youngstown':(43.247,-79.05),'town of niagara':(43.115,-78.98),'sheridan':(42.488,-79.237),'rochester area':(43.157,-77.615),'portland':(42.38,-79.467),'pendleton':(43.09,-78.74),'olcott':(43.338,-78.715),'ogden':(43.17,-77.81),'niagara':(43.2,-78.77),'newfane':(43.287,-78.71),'honeoye falls':(42.952,-77.59),'hanover':(42.5,-79.12),'frewsburg':(42.055,-79.158),'clymer':(42.021,-79.63),'chili':(43.09,-77.75),'chautauqua lake':(42.17,-79.4),'brighton':(43.12,-77.57),'bemus point':(42.159,-79.391),'arkwright':(42.39,-79.24),'lancaster':(42.9,-78.67),'west seneca':(42.85,-78.8),'lackawanna':(42.826,-78.823),'depew':(42.904,-78.692),'clarence':(42.977,-78.592),'east aurora':(42.768,-78.613),'williamsville':(42.964,-78.738),'kenmore':(42.966,-78.87),'middleport':(43.213,-78.476),'barker':(43.33,-78.553),'medina':(43.22,-78.387),'albion':(43.246,-78.194),'mayville':(42.254,-79.504),'ripley':(42.267,-79.71),'lakewood':(42.104,-79.333),'forestville':(42.469,-79.175),'cassadaga':(42.343,-79.317),'gates':(43.151,-77.707),'irondequoit':(43.213,-77.58),'penfield':(43.13,-77.476),'pittsford':(43.09,-77.515),'spencerport':(43.186,-77.804),'churchville':(43.104,-77.884),'wheatland':(43.02,-77.82),'mumford':(42.993,-77.862),'fairport':(43.099,-77.442),'avon':(42.912,-77.746),'olean':(42.077,-78.43),'springville':(42.508,-78.667)}
NOPIN=("western new york","new york","statewide","albany","finger lakes")   # places with no one spot on this map
def homehtml():
    ws=[b for b in blocks(home) if 'wire' in cls(b)]
    if not ws: return nsec('home','Close to home',home)
    M=json.load(open('tools/wny_map.json')); pins=lab=''; rows=''; n=0; used=[]; boxes=[]
    at=lambda w:PINS_AT.get(text(headline(item(w)[0])[0] or '').lower().strip())
    BOT=808 if any(at(w) and 610<(M['N']-at(w)[0])*M['ky']<795 for w in ws) else 640   # the map grows south for Jamestown, Westfield and the lake
    for w in ws:
        pl=text(headline(item(w)[0])[0] or '').lower().strip(); c=PINS_AT.get(pl)
        if c:
            n+=1; x=(c[1]-M['W'])*M['kx']; y=(M['N']-c[0])*M['ky']
            if not (20<x<980 and 90<y<BOT-13): print(f'NO PIN (off the map): {pl}'); n-=1; rows+=rowhtml(w,0,False); continue
            while any(abs(x-a)<58 and abs(y-b)<58 for a,b in used): x+=60
            used.append((x,y)); nm=headline(item(w)[0])[0]; L=len(text(nm))*21
            for lx,ly,an,bx in ((x+46,y+13,'start',(x+40,y-28,x+46+L,y+28)),(x,y+76,'middle',(x-L/2,y+40,x+L/2,y+90)),(x,y-50,'middle',(x-L/2,y-90,x+L/2,y-40)),(x-46,y+13,'end',(x-46-L,y-28,x-40,y+28))):
                if bx[0]>8 and bx[2]<992 and bx[1]>76 and bx[3]<BOT-6 and not any(bx[0]<q[2] and bx[2]>q[0] and bx[1]<q[3] and bx[3]>q[1] for q in boxes): break
            boxes+=[bx,(x-32,y-32,x+32,y+32)]
            pins+=f'<g class="pin{" on" if n==1 else ""}" data-pin="{n}" role="button" tabindex="0" aria-label="{text(nm)}"><circle class="hit" cx="{x:.0f}" cy="{y:.0f}" r="75"/><circle class="ring" cx="{x:.0f}" cy="{y:.0f}" r="30"/><circle class="pdot" cx="{x:.0f}" cy="{y:.0f}" r="30"/><text class="pno" x="{x:.0f}" y="{y+13:.0f}">{n}</text><text class="tn" x="{lx:.0f}" y="{ly:.0f}" text-anchor="{an}">{nm}</text></g>'
            rows+=rowhtml(w,n)
        else:
            rows+=rowhtml(w,0,False)
            if pl and pl not in NOPIN: print(f'NO PIN: {pl} (add it to PINS_AT)')
    m=f'<svg class="wmap" viewBox="0 70 1000 {BOT-70}" role="group" aria-label="Map of western New York with today&rsquo;s local stories"><path class="ca" d="{M["ca"]}"/><path class="us" d="{M["us"]}"/><path class="cty" d="{M["cty"]}"/><text class="wt" x="640" y="118">Lake Ontario</text><text class="wt" transform="translate(58 598) rotate(-31)">Lake Erie</text>{pins}</svg>' if n else ''
    return f'<h2 class="hd" id="home">Close to home</h2>{m}<div class="rows">{rows}</div>'
# ---- Football: the scoreboard. Edition JSON "board": {"games": [["Friday","Bills",24,"Denver",20], ...], "rec": [["Bills","13–2"],["Jets","6–9"]], "next": "..."} from fetch_sports_data
def boardhtml():
    if not BOARD: return nsec('grid','Football and the rest',grid,2)
    g=''.join(f'<div class="gm"><p>Final, {d}</p><div class="{"win" if x>y else ""}"><span>{a}</span><b class="led">{x}</b></div><div class="{"win" if y>x else ""}"><span>{h}</span><b class="led">{y}</b></div></div>' for d,a,x,h,y in BOARD['games'])
    rc=''.join(f'<span>{t} <b class="led">{r}</b></span>' for t,r in BOARD.get('rec',[]))
    rows=''.join(rowhtml(w) for w in blocks(grid) if 'wire' in cls(w))
    return f'<h2 class="hd" id="grid">Football and the rest</h2><div class="sbd"><div class="gms">{g}</div><div class="rc">{rc}</div><p class="nx">{BOARD.get("next","")}</p></div><div class="rows">{rows}</div>'
# ---- The Marquee: a theater sign, bulbs chasing round it
def marqhtml():
    ws=[b for b in blocks(marq) if 'wire' in cls(b)]
    if not ws: return nsec('marq','The Marquee',marq)
    t,a,r=item(ws[0])
    return f'<section class="mq" id="marq"><div class="mtop"><h2>The Marquee</h2></div><div class="msign"><i class="b1"></i><i class="b2"></i><h3 data-h="{html.escape(html.unescape(t))}">{headline(t)[1]}</h3></div></section><p class="mlead">{a}</p>{r}<div class="rows">{"".join(rowhtml(w) for w in ws[1:])}</div>'
def nathtml():
    """The story with the picture runs big, headline on the photo; the rest are rows."""
    ws=[b for b in NB if 'wire' in cls(b)]; pw=next((w for w in ws if nphoto(item(w)[0])),None)
    if not pw or len(ws)!=len(NB): return nsec('nat','The wider world',''.join(NB))
    t,a,r=item(pw)
    o=f'<article class="ph"><figure><img src="{vsrc(NP["path"])}" alt="{NP["alt"]}" loading="lazy"><h3 data-h="{html.escape(html.unescape(t))}">{headline(t)[1]}</h3></figure><p class="phc">{capline(NP["caption"],"story")}</p><p>{a}</p>'+(f'<div class="rest" hidden>{r}</div><button type="button" class="more">Read more</button>' if r else '')+'</article>'
    return f'<h2 class="hd" id="nat">The wider world</h2>{o}<div class="rows">{"".join(rowhtml(w) for w in ws if w is not pw)}</div>'
def leadhero():
    k=re.search(r'<span class="kick">(.*?)</span>',lead); k=re.sub(r'^The Lead(?: &middot; )?','',k.group(1)) if k else ''; k=k or ('Update' if lt.startswith('Update: ') else ''); up=f'<p class="lup">{k}</p>' if k else ''; r=lrest
    if r.rstrip().endswith('</p>'): k=r.rindex('</p>'); r=r[:k]+'&nbsp;'+END+r[k:]
    b=f'<article class="lbody">{r}</article>' if STORM else f'<article class="lbody"><div class="rest" hidden>{r}</div><button type="button" class="more big1">Read the whole story</button></article>' if r else ''
    if LP: return f'<header class="lh lp1" style="background-image:url({vsrc(LP["path"])})"><div class="wxtop">{BEE}<h1>The News</h1></div>{up}<h2>{lt.replace("Update: ","")}</h2></header><p class="phc">{capline(LP["caption"],"lead")}</p><p class="ldp">{lp1}</p>{b}'
    return f'<header class="lh"><div class="wxtop">{BEE}<h1>The News</h1></div>{up}<h2>{lt.replace("Update: ","")}</h2><p>{lp1}</p></header>{b}'
def spotlight():
    if not spot: return ''
    b=blocks(spot); s=inner(b[0]) if len(b)==1 else spot; bs=blocks(s); t=h3(s) if '<h3>' in s else 'The Sunday Spotlight'; ps=[x for x in bs if not x.startswith('<h3')]
    return f'<h2 class="hd" id="spot">The Sunday Spotlight</h2><article class="st"><h3>{t}</h3>{"".join(ps[:2])}'+(f'<div class="rest" hidden>{"".join(ps[2:])}</div><button type="button" class="more big1">Read the rest</button>' if ps[2:] else '')+'</article>'
def nsec(i,t,s,full=1): b=stories(s,full); return f'<h2 class="hd" id="{i}">{t}</h2>{b}' if text(b) else ''
def ledhtml():
    if not led: return ''
    b=re.search(r'class="big">(.*?)</div>',led).group(1); c=re.search(r'class="cap">(.*?)</div>',led).group(1); t=re.search(r'class="txt">(.*?)</div>',led,re.S).group(1)
    return f'<div class="num1"><strong>{b}</strong><b>{c}</b><p>{t}</p></div>'
def otdhtml():
    m=re.search(r'<p><b>(\d+)\.</b>\s*(.*?)</p>',otd,re.S)
    if not m: return f'<h2 class="hd">On this day</h2>{otd}' if otd else ''
    return f'<div class="otd1"><h2>On this day in</h2><strong>{m.group(1)}</strong><p>{m.group(2)}</p>{otd[m.end():]}</div>'
# ---- today
def famhtml():
    bs=[b for b in blocks(fam) if text(b)]
    if not bs:                             # no family news: the day's lead opens Today
        return f'<article class="fam1"><h2>{lt.replace("Update: ","")}</h2><p>{lp1}</p><a class="more" href="#news">Read the story</a></article>',True
    w=next((b for b in bs if 'wire' in cls(b)),None)
    if w is None:
        t=re.match(r'<p[^>]*><b>(.*?)</b>\s*(.*)</p>$',bs[0],re.S); hd=f'<h2>{t.group(1).rstrip(".")}</h2><p>{cap1(t.group(2))}</p>' if t else f'<h2>In the family</h2>{bs[0]}'
        return f'<article class="fam1">{hd}{"".join(bs[1:])}</article>',False
    pre=''.join(b for b in bs[:bs.index(w)]); rest=bs[bs.index(w)+1:]; x=[b for b in blocks(inner(blocks(inner(w))[0])) if not b.startswith('<h3')]
    a=f'{pre}<article class="fam1"><h2>{h3(w)}</h2>{"".join(x[:1])}'+(f'<div class="rest" hidden>{"".join(x[1:])}</div><button type="button" class="more">Read the rest</button>' if x[1:] else '')+'</article>'
    return a+(f'<div class="fam2">{stories(rest)}</div>' if rest else ''),False
famh,LEADUP=famhtml()
def calhtml():
    o=''
    for r in blocks(''.join(inner(b) if 'calbox' in cls(b) else b for b in blocks(cal))):
        m=re.search(r'<div class="cd">(.*?)</div>\s*<div>(.*)</div>\s*</div>$',r,re.S)
        if not m: o+=r if text(r) else ''; continue
        d,t=m.groups(); t=t.replace('>tally.so/r/rjxDpl</a>','>Answer</a>'); k=re.match(r'([A-Z][a-z]{2})\w*\.? (\d+)$',text(d)); w=text(d)
        if k: tile=f'<b>{k.group(2)}</b><span>{k.group(1)}</span>'
        elif 'question' in w.lower(): tile='<b>?</b><span>Sun</span>'; _q=re.sub(r'\s+',' ',html.unescape(text(re.sub(r'<a .*?</a>','',t)))).strip(); t=t.replace('<a href="https://tally.so/r/rjxDpl"',f'<a data-q="{html.escape(_q)}" href="https://tally.so/r/rjxDpl"'); t='<b>Sunday&rsquo;s question.</b> '+t
        else: tile=f'<b class="wd">{w}</b>'
        o+=f'<div class="dt"><div class="dn">{tile}</div><div>{"".join(f"<p>{cap1(q)}</p>" for q in t.split(" &middot; "))}</div></div>'
    return o
# ---- Margo
def margoask():
    o='';bs=[b for b in blocks(ask) if 'tally-live' not in cls(b) and text(b)]
    qa=any(re.search(r'<b>\w+ (?:writes|asks):</b>',b) for b in bs)
    for n,b in enumerate(bs):
        if b.startswith('<p'):
            t=re.sub(r'^<b>Margo:</b>\s*','',inner(b)); m=re.match(r'<b>(\w+) (?:writes|asks):</b>\s*(.*)$',t,re.S)
            o+=f'<div class="qq"><b>{m.group(1)} {"asks" if "?" in m.group(2) else "says"}</b><p>{m.group(2)}</p></div>' if m else f'<p class="{"lp" if n==0 and not qa else "mans"}">{t}</p>'
        else: o+=b
    return f'<div class="letter{" qa" if qa else ""}">{o}</div>'
ASKQ=bool(re.search(r'<b>\w+ (?:writes|asks):</b>',ask))   # somebody wrote in: her answers get their own section; nobody did: her gripe sits over the box
def answers():
    """Each question with the start of her answer; the rest is a tap away. Nobody asked: her gripe, no title."""
    if not ASKQ: return f'<div class="nobody">{margoask()}</div>'
    G=[]
    for b in blocks(inner(margoask())):
        if 'qq' in cls(b) and (not G or G[-1][1]): G.append([[],[]])
        if not G: G.append([[],[]])
        G[-1][0 if 'qq' in cls(b) else 1].append(b)
    o=''
    for q,a in G:
        k=2 if len(a)>3 else len(a)
        o+=''.join(q)+''.join(a[:k])+(f'<div class="rest" hidden>{"".join(a[k:])}</div><button type="button" class="more">Read the rest</button>' if a[k:] else '')
    return f'<h2 class="hd">Today&rsquo;s answers</h2><div class="letter qa">{o}</div>'
ASKON=os.path.exists('data/ask-on.txt')   # set once the vote box can hold a written question
def askhtml():
    if LIVE and not ASKON: return '<div data-form="https://tally.so/embed/EqxJpo?alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1"><a class="askbtn btn" href="https://tally.so/r/EqxJpo">Ask me something</a><div class="slot"></div></div>'
    pk=''.join(l for l in open('tools/photo_pubkey.pem').read().splitlines() if '-' not in l)
    _st=[('Settle a bet','Settle a bet for us: '),('Roast somebody','I need you to roast '),('Will it snow?','Is it going to snow '),('I need advice','I need advice. ')]
    return f'''<form class="askm" data-box="{BOX}" data-pk="{pk}" data-on="{1 if ASKON else 0}"><label class="vh" for="askt">Your question for Margo</label><textarea id="askt" rows="3" maxlength="500" placeholder="Type your question."></textarea>
<div class="sigl"><span class="me1"></span></div><div class="nm" hidden><p>Who&rsquo;s asking?</p><div>{"".join(f'<button type="button" data-n="{n}">{n}</button>' for n in WAIT)}</div></div>
<button type="submit" class="send">Ask Margo</button><p class="aft">I answer in tomorrow&rsquo;s paper, with your name on it.</p></form><div class="askr" hidden role="status"><p class="rp"></p><p class="yq"></p><p class="yq2">Look for my answer right here tomorrow.</p><button type="button" class="again">Ask me something else</button></div>'''
def deskhtml():
    if not desk: return ''
    bs=[b for b in blocks(desk) if text(b) and text(b)!='— Margo']; m=re.match(r'<p[^>]*><b>(.*?)</b>\s*(.*)</p>$',bs[0],re.S)
    t,bs=(m.group(1),[f'<p>{m.group(2)}</p>']+bs[1:]) if m and len(text(m.group(1)))<70 else ('From my desk',bs)
    return f'<h2 class="hd">My Opinion, Not That You Asked</h2><article class="column"><h3>{t}</h3>{"".join(bs)}</article>'
REM=ED.get('remember') or (json.load(open('data/margo/remember.json')).get(D) if os.path.exists('data/margo/remember.json') else None) or []
# Margo says hello (Garret, Dec 29: "Yes" to a line for whoever's phone it is). Edition JSON: "hello": {"Leah": {"line": "...", "answers": [["A","..."],["B","..."]]}, ...}
HELLO=ED.get('hello') or (json.load(open('data/margo/remember.json')).get('hello-'+D) if os.path.exists('data/margo/remember.json') else None) or {}
RID='test-callout-'+(D if LIVE else '2099'+D[4:])   # the vote box takes three kinds of id; replies to Margo use this one
BUST='<div class="mbust"><img src="/assets/margo-bust.webp" width="420" height="420" alt="Margo, cigarette lit"><svg viewBox="0 0 100 100" aria-hidden="true"><g class="lid"><ellipse cx="52.500" cy="52.600" rx="5.600" ry="2.900"/><path d="M47 53q5.500 3 11 .3"/><ellipse cx="70.800" cy="52.300" rx="4.800" ry="2.700"/><path d="M66.300 53q4.500 2.600 9 0"/></g><g class="smk"><path d="M86 79c-5-9 6-15 1-25s-7-16 0-26 3-19-2-30"/><path d="M86 79c4-10-5-14 0-24s6-17 0-27-4-17 3-27"/><path d="M86 79c-2-8 3-16-1-24s-2-18 3-26 0-20 1-30"/></g><circle class="emb" cx="85" cy="80.700" r="1.900"/></svg></div>'
TRY=not LIVE and os.path.exists('data/margo/remember.json') and json.load(open('data/margo/remember.json')).get('trybust')
FLIP=BUST
if D[5:]=='01-01' or TRY:   # New Year's Day: hung over, hat still on (Garret, Dec 30). tools/margo/hungover.py draws her; the picture is taller than her square, for the hat
    _p=BUST.replace('class="mbust"','class="mbust ny"').replace('height="420" alt="Margo, cigarette lit"','height="470" alt="Margo, looking rough, in a crooked 2027 party hat"')
    BUST=_p.replace('/assets/margo-bust.webp','/'+'assets/margo-bust-newyear.webp'); FLIP=_p.replace('/assets/margo-bust.webp','/assets/margo-bust-newyear-flip.webp')
def hellohtml():
    if not HELLO: return ''
    c=''.join(f'<div class="hc1" data-for="{n}" hidden><h2><span class="gr">Hello</span>, {n}.</h2><p>{h["line"]}</p>'+(f'<div class="ha">{"".join(f"<button type=\"button\" data-k=\"{k}\" data-r=\"{html.escape(html.unescape(r[0])) if r else str()}\">{t}</button>" for k,t,*r in h["answers"])}</div><p class="hs" role="status"></p>' if h.get('answers') else '')+'</div>' for n,h in HELLO.items())
    return f'<div class="hello" data-id="{RID}" data-box="{BOX}" hidden>{BUST}<div class="hb">{c}<div class="hw"><p>Who&rsquo;s this? I&rsquo;ve got something to say to you.</p><em class="ed1">Margo, editor-in-chief</em><div>{"".join(f"<button type=\"button\" data-n=\"{n}\">{n}</button>" for n in NAMES if n in HELLO)}</div></div></div></div>'
remember=f'<h2 class="hd" id="m-rem">I remember everything</h2><p class="key by">Things you people said in this paper. I kept them.</p><ul class="rec">{"".join(f"<li><b>{a}</b><p>{t}</p></li>" for a,t in REM)}</ul>' if REM else ''
sunq=sunq.replace('<a href="https://tally.so/r/rjxDpl"','<a data-q="Sunday&rsquo;s question" href="https://tally.so/r/rjxDpl"') if sunq else sunq
sunday=f'<h2 class="hd">The Sunday question</h2><div class="sq">{sunq}</div>' if sunq else ''
left=''.join(f'<h2 class="hd">{k}</h2>{v}' for k,v in SEC.items() if text(v))   # a section this page has never heard of still runs
meta=''.join(re.findall(r'<meta (?:property="og:|name="twitter:)[^>]*>',src)); css=open('tools/app_page.css').read()
js=re.search(r"<script>(\(function\(\)\{\nvar D=.*?)</script>",src,re.S); js=js.group(1) if js else ''
js=js.replace('#c8302f','#a5701a').replace("if(!s._drawn&&pl.getTotalLength)","if(!s._drawn&&pl.getTotalLength&&pl.getBoundingClientRect().width)").replace("'#f8eedb'","'#f4f1e8'").replace("tick();obs()","window.bbTick=tick;tick();obs()")
crest=BEE.replace('class="bb"','class="bb crest" role="img" aria-label="The Bentham bee, wings spread across a gold letter B"')
_sv='<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ic={'today':_sv+'<ellipse cx="13" cy="16" rx="3.6" ry="6"/><path d="M9.700 14h6.600M9.500 17.200h7M11.200 5.200 9.800 3M14.800 5.200 16.200 3"/><circle cx="13" cy="7.500" r="2.300"/><path d="M10 11.500C6.500 6.800 2.300 7.200 2.400 10.200c.1 2.800 3.800 4.300 7.200 3.400M16 11.500c3.500-4.700 7.700-4.300 7.600-1.300-.1 2.800-3.800 4.300-7.200 3.400"/></svg>',
'news':_sv+'<path d="M3.500 5h15v14.500a2 2 0 0 0 2 2h-15a2 2 0 0 1-2-2zM18.500 9.500h4v10a2 2 0 0 1-2 2"/><path d="M6.800 8.500h8.400v4.200H6.800zM6.800 15.700h8.400M6.800 18.500h5.600"/></svg>',
'weather':_sv+'<path d="M8 21.500a4.200 4.200 0 0 1-.4-8.400 6 6 0 0 1 11.500 1.300 3.600 3.600 0 0 1-.4 7.100z"/><path d="M16 7.600a4 4 0 0 1 5.600 5.200M17.600 2.500v1.600M23.700 5l-1.200 1.200M25 11.200h-1.300M12.200 4.700l1.100 1.200"/></svg>',
'margo':_sv+'<path d="M11 13.700c-.3 3.200-2 5-4.500 5S2.600 16.800 2.300 13.700L1 9.500c3 .9 8 .8 10 1.800zM15 13.700c.3 3.200 2 5 4.500 5s3.900-1.900 4.200-5L25 9.500c-3 .9-8 .8-10 1.800zM11 12.300c1.300-.8 2.700-.8 4 0"/></svg>'}
def namepick(q): return f'<div class="rxn" hidden><p>{q}</p><div>{"".join(f'<button type="button" data-n="{n}">{n}</button>' for n in WAIT)}</div></div>'
def _yr(d,n): return f'{int(d[:4])+n}{d[4:]}'   # the vote box only knows dates: photo reactions live 50 years on, "who's in" 60 years on
TAKEN='test-2020-01-01' if LIVE else 'test-2020-01-02'   # the names already picked on a phone; an old date, so it can never be a poll
# How many phones opened the paper and which tabs they looked at (Garret, Jan 1, 2027: "I want the data for you to suggest new features or approaches").
# NO NAMES, on purpose: each phone makes up a new random word every day, so it is a count and nothing else. Kept 70 years on in the vote box; the letter A-H says which of News, Weather, Ask Margo were opened.
OPENS='' if not LIVE else """(function(){var D='%s',id='test-%s',b={news:1,weather:2,margo:4},key='bb-o',v;
if(location.hostname!=='benthambulletin.github.io'||new Intl.DateTimeFormat('en-CA',{timeZone:'America/New_York',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date())!==D)return;
try{v=JSON.parse(localStorage.getItem(key))}catch(e){return}
if(!v||v.d!==D){v={d:D,n:'Q'+[].map.call(crypto.getRandomValues(new Uint8Array(9)),function(c){return String.fromCharCode(97+c%%26)}).join(''),t:0,s:-1}}
window.bbOpen=function(k){v.t|=b[k]||0;if(v.t===v.s)return;var t=v.t;try{localStorage.setItem(key,JSON.stringify(v))}catch(e){return}
fetch('%s/vote',{method:'POST',body:JSON.stringify({id:id,name:v.n,pick:'ABCDEFGH'[t]})}).then(function(r){if(r.ok){v.s=t;localStorage.setItem(key,JSON.stringify(v))}}).catch(function(){})};})();""" % (D,_yr(D,70),BOX)
def rxhtml():
    """Tap a reaction on the cover photo; the names show under it (Garret, Dec 30: "1-yes")."""
    o=''.join(f'<button type="button" data-k="{k}" aria-label="{l}"><i>{e}</i><b></b></button>' for k,e,l in (('A','&#10084;&#65039;','Love it'),('B','&#128514;','Funny'),('C','&#128558;','Wow'),('D','&#128079;','Nice')))
    return f'<div class="rx" data-id="test-{_yr(D,50)}" data-box="{BOX}" data-none=""><div class="rxb">{o}</div>{namepick("Who&rsquo;s tapping?")}<p class="rxs" role="status"></p></div>'
def rsvphtml():
    """Who's in? Edition JSON "rsvp": {"what": "...", "when": "Sunday at 4", "date": "2027-01-03"}; run it every day until the date, answers carry over."""
    r=ED.get('rsvp') or (None if LIVE else json.load(open('data/margo/remember.json')).get('rsvp-try'))
    if not r: return ''
    o=''.join(f'<button type="button" data-k="{k}"><b>{t}</b></button>' for k,t in (('A','I&rsquo;m in'),('B','Can&rsquo;t'),('C','Maybe')))
    return f'<section class="insc"><h2>{r["what"]}</h2><p class="wn">{r["when"]}</p><div class="rx" data-list="1" data-id="test-{_yr(r["date"],60)}" data-box="{BOX}" data-none="Nobody&rsquo;s answered yet."><div class="rxb">{o}</div>{namepick("Who&rsquo;s answering?")}<div class="rxs" role="status"></div></div></section>'
def lukahtml():
    """The cartoon: two panels, Luka then Margo (Garret, Dec 30: "Can we add a daily cartoon"). Edition JSON "toon": {"luka": "...", "margo": "...", "note": "..."}; "note" only when Luka really said it: who to, and when. "luka" alone still works."""
    J={} if LIVE else json.load(open('data/margo/remember.json')); t=ED.get('toon') or J.get('toon-'+D); l=ED.get('luka') or (None if t else J.get('luka-try'))
    if not t and l: t={'luka':l['line'],'margo':l.get('margo',''),'note':l['note']}
    if not t: return ''
    q=lambda x,c:f'<blockquote class="{c}{" lq" if len(html.unescape(x))>60 else ""}">{x}</blockquote>'
    a=f'<div class="pnl p1"><img src="/assets/luka-cartoon.webp" width="420" height="520" alt="Luka, in ink">{q(t["luka"],"bl")}</div>'
    b=f'<div class="pnl p2">{q(t["margo"],"br")}{FLIP}</div>' if t.get('margo') else ''
    n=f'<p>He really said this. {t["note"]}</p>' if t.get('note') else ''
    return f'<section class="toon"><h2 class="hd">Margo &amp; Luka</h2>{a}{b}{n}</section>'
PON=os.path.exists('data/photo-on.txt') and os.path.exists('data/photo-endpoint.txt'); PBOX=open('data/photo-endpoint.txt').read().strip() if PON else ''   # the photo box; until it is on, the live page's button opens the family form
def arrowhtml():   # "draw an arrow showing her where to upload them" (Garret, Jan 1, 2027): edition key "arrow" is the words on it. It points down at the gold camera, which never moves; tapping it opens the photos too
    a=ED.get('arrow')
    return f'<label class="arw" for="camin"><span>{a}</span><svg viewBox="0 0 120 150" aria-hidden="true"><path class="a1" pathLength="1" d="M24 6C4 52 20 96 60 138"/><path class="a2" pathLength="1" d="M34 128L61 140L63 110"/></svg></label>' if a else ''
def camhtml():
    i=f'<i>{_sv}{MI["cam"]}</svg></i><span>Send a photo</span>'
    if LIVE and not PON: return f'<a class="cam" href="https://tally.so/r/rjxDpl">{i}</a>'
    return f'<label class="cam">{i}<input id="camin" type="file" accept="image/*" aria-label="Send a photo to the paper"></label>'
def snaphtml():
    if LIVE and not PON: return ''
    pk=''.join(l for l in open('tools/photo_pubkey.pem').read().splitlines() if '-' not in l)
    return f'''<dialog id="snap" data-box="{PBOX}" data-pk="{pk}"><div class="s1"><img alt="The photo you picked"><label for="snapt">What&rsquo;s going on here?</label><input id="snapt" type="text" maxlength="200" autocomplete="off" placeholder="Who, where, what happened">
<div class="nm" hidden><p>Who&rsquo;s sending it?</p><div>{"".join(f'<button type="button" data-n="{n}">{n}</button>' for n in WAIT)}</div></div><button type="button" class="go">Send it to the paper</button><button type="button" class="no">Never mind</button></div><div class="s2" hidden role="status"><p class="rp"></p><button type="button" class="go x">Done</button></div></dialog>'''
def newshtml():   # "Send news", resolutions, Sunday answers: written on the page, sealed like a letter to Margo, same box (Garret, Dec 31); tools/asks.py prints them as NEWS or ANSWER
    if not ASKON: return ''
    pk=''.join(l for l in open('tools/photo_pubkey.pem').read().splitlines() if '-' not in l)
    return f'''<dialog id="news" data-box="{BOX}" data-pk="{pk}"><div class="s1"><h2 id="newsh">What&rsquo;s the news?</h2><textarea id="newst" rows="5" maxlength="1200" aria-labelledby="newsh"></textarea><p class="tip">Got a picture? Use the gold camera instead.</p>
<div class="nm" hidden><p>Who&rsquo;s sending it?</p><div>{"".join(f'<button type="button" data-n="{n}">{n}</button>' for n in WAIT)}</div></div><button type="button" class="go">Send it to the paper</button><button type="button" class="no">Never mind</button></div><div class="s2" hidden role="status"><p class="rp"></p><button type="button" class="go x">Done</button></div></dialog>'''
def coverhtml():
    t=None if LIVE else json.load(open('data/margo/remember.json')).get('trycover')   # practice page only: try another photo in the cover spot
    if t: return f'<figure class="cover"><img src="{t["src"]}" alt="{t["alt"]}"><figcaption>{capline(t["caption"],"cover")}</figcaption></figure>'
    return f'<figure class="cover"><img src="{plate.group(1)}" alt="{plate.group(2)}"><figcaption>{capline(cap,"cover",ED.get("cover_line"))}</figcaption></figure>' if plate else ''
MI={'env':'<path d="M3 5.500h20v15H3zM3 6.500l10 8 10-8"/>','cam':'<path d="M3 8.500h4.500l1.800-3h7.400l1.800 3H23v12H3z"/><circle cx="13" cy="14" r="3.800"/>','pen':'<path d="M5 21.500h16M7 17.500l.8-3.800L18 3.500l3 3L10.800 16.700z"/>','alb':'<path d="M3 5h20v16H3zM3 17.500l5.500-5.500 5 5 3-3 6.500 6"/><circle cx="17" cy="9.500" r="1.700"/>','arc':'<path d="M3 4.500h20v5H3zM5 9.500h16v12H5zM10.500 13.500h5"/>','pag':'<path d="M6 3h14v20H6zM9.500 8h7M9.500 12h7M9.500 16h7"/>'}
def mrow(u,i,t): return f'<a href="{u}">{_sv}{MI[i]}</svg><span>{t}</span></a>'
def tab(k,t): return f'<a href="#{k}" data-tab="{k}">{ic[k]}<span>{t}</span></a>'
out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow"><title>The Bentham Bulletin · No. {no} · {date}</title>{meta}<link rel="manifest" href="/app.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Bulletin">
<link rel="stylesheet" href="/assets/style.css?v={__import__("hashlib").md5(open("assets/style.css","rb").read()).hexdigest()[:8]}"><link rel="icon" href="/assets/bee-icon-192.png"><link rel="apple-touch-icon" href="/assets/bee-icon-180.png">
<meta name="theme-color" content="#14213d"><style>{css}</style></head><body class="app">
<main class="page">
<section class="tab" id="t-today">
<div class="flag">{crest}<h1 class="name"><i>The</i> Bentham Bulletin</h1><div class="folio"><span>{date.rsplit(",",1)[0]}</span>{band()}</div></div>
<div class="alert livealert" hidden></div>{alertbox}
{coverhtml()}<div class="hellow">{hellohtml()}</div>{rsvphtml()}
{"" if LEADUP else f'<h2 class="hd">In the family</h2>{famh}{arrowhtml()}'}{f'<h2 class="hd">From the group chat</h2><div class="chat">{chat}</div>' if chat else ''}
{pollblock()+lukahtml() if ED.get('toon_last') else lukahtml()+pollblock()}
{sunday}
<h2 class="hd">Coming up</h2>{calhtml()}{f'<div class="ahead">{ahead}</div>' if ahead else ''}{left}
<nav class="mlist" aria-label="More">{mrow('https://tally.so/r/rjxDpl','env','Send news')}{mrow('https://tally.so/r/obWNYP','pen','Log a migraine')}{mrow('/album/','alb','Family Album')}{mrow('/archive/','arc','Past papers')}{mrow(f'/{Y}/{M}/{DD}/','pag','Today on one long page')}</nav>@@C0@@
</section>
<section class="tab" id="t-news">{leadhero()}
{nathtml()}{spotlight()}{homehtml()}{boardhtml()}{marqhtml()}
{ledhtml()}{otdhtml()}<h2 class="hd">One to chew on</h2>{q}<details class="src"><summary>Sources</summary><p>{colo}</p>@@C1@@</details></section>
<section class="tab" id="t-weather">{hero()}{alertbox}{gtop}
<h2 class="hd">The next 24 hours</h2><p class="key">North Tonawanda</p>{hours()}{gtoday}{special}
<h2 class="hd" id="week">The week</h2>{weekhtml()}<h2 class="hd" id="radar">Radar</h2>{radar}<div class="notes">{gweek}</div>
{moonlong()}
<h2 class="hd">Your stars</h2>{stars}
{f'<h2 class="hd">Snow so far</h2>{snowbars()}{f"<p>{snowmore}</p>" if text(snowmore) else ""}' if snow else ''}
<h2 class="hd" id="lake">The lakes</h2>{lake}{lakes()}{lakecap}{garound}
<h2 class="hd">For the record</h2>{rec}{dawn}</section>
<section class="tab" id="t-margo"><header class="mhd"><div class="wxtop">{BEE}<h1>Ask Margo</h1></div><h2>Ask me anything.</h2><p class="edr">Margo Bentham, editor-in-chief</p>{BUST}</header>
{askhtml()}
{answers()}
{f'<div class="callout"><h2>{who},</h2>{callhtml}</div>' if who else ''}
{deskhtml()}</section>
</main>
{snaphtml()}{newshtml()}<dialog id="sure"><h2></h2><p>I only ask once. This phone&rsquo;s yours from here on.</p><button type="button" class="y"></button><button type="button" class="n">No, go back</button></dialog>
<nav class="bar" aria-label="Sections">{tab('today','Today')}{tab('news','News')}{camhtml()}{tab('weather','Weather')}{tab('margo','Ask Margo')}</nav>
<script>(function(){{var T=['today','news','weather','margo'],R=document.documentElement;R.classList.add('js','lock');var PG=document.querySelector('.page');
function plain(s){{var d=document.createElement('i');d.innerHTML=s;return d.textContent}}
{OPENS}
function show(k,to){{if(T.indexOf(k)<0)k='today';if(window.bbOpen)bbOpen(k);T.forEach(function(t){{document.getElementById('t-'+t).hidden=t!==k;var a=document.querySelector('.bar [data-tab='+t+']');if(t===k)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}});
 var el=null;if(to){{el=document.getElementById(to);if(!el)[].forEach.call(document.querySelectorAll('#t-'+k+' h3'),function(h){{if(h.innerHTML===to||h.textContent===to||h.getAttribute('data-h')===to||h.getAttribute('data-h')===plain(to))el=h}})}}
 if(el&&el.closest('details'))el.closest('details').open=true;if(el)el.scrollIntoView();else{{PG.scrollTop=0;scrollTo(0,0)}}if(window.bbTick)bbTick();[].forEach.call(document.querySelectorAll('.tap'),function(t){{if(t.load)t.load()}})}}
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a){{e.preventDefault();var k=a.getAttribute('href').slice(1);if(location.hash!=='#'+k)history.pushState(null,'','#'+k);show(k,a.getAttribute('data-to'));return}}
 a=e.target.closest&&e.target.closest('[data-form] .opt,[data-form] .btn');if(a){{e.preventDefault();var b=a.closest('[data-form]'),p=a.getAttribute('data-pick');[].forEach.call(b.querySelectorAll('.opt'),function(o){{o.classList.toggle('on',o===a)}});
  b.querySelector('.slot').innerHTML='';var f=document.createElement('iframe');f.title='Form';f.src=b.getAttribute('data-form')+(p?'&pick='+p:'');f.height=p?420:460;b.querySelector('.slot').appendChild(f);if(!p)a.style.display='none'}}}});
document.addEventListener('click',function(e){{var b=e.target.closest&&e.target.closest('.twn button');if(b)town(b.getAttribute('data-town'),1)}});
function town(n,s){{[].forEach.call(document.querySelectorAll('.twn button'),function(b){{b.setAttribute('aria-pressed',b.getAttribute('data-town')===n)}});[].forEach.call(document.querySelectorAll('.wk'),function(w){{w.hidden=w.getAttribute('data-town')!==n}});[].forEach.call(document.querySelectorAll('.pane'),function(w){{w.hidden=w.getAttribute('data-town')!==n}});if(window.mood2)mood2();if(s)try{{localStorage.setItem('bb-town',n)}}catch(e){{}}}}
try{{var tn=localStorage.getItem('bb-town');if(/^[012]$/.test(tn))town(tn)}}catch(e){{}}
document.addEventListener('click',function(e){{if(e.target.classList.contains('more')){{e.target.previousElementSibling.hidden=false;e.target.remove()}}}});
function ck(t){{return new Intl.DateTimeFormat('en-US',{{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'}}).format(t).replace('AM','a.m.').replace('PM','p.m.')}}
function live(){{['KIAG','KDKK','KROC'].forEach(function(s){{fetch('https://api.weather.gov/stations/'+s+'/observations/latest',{{headers:{{Accept:'application/geo+json'}}}}).then(function(r){{return r.ok?r.json():null}}).catch(function(){{return null}}).then(function(j){{
 var p=j&&j.properties,v=p&&p.temperature&&p.temperature.value,t=p&&Date.parse(p.timestamp),ok=typeof v==='number'&&Date.now()-t<6e6;
 [].forEach.call(document.querySelectorAll('.ob[data-st='+s+']'),function(o){{var em=o.querySelector('em');
  if(ok){{o.querySelector('strong').innerHTML=Math.round(v*9/5+32)+'&deg;';o.querySelector('span').textContent=(p.textDescription||'').toLowerCase().replace('fog/mist','fog');if(em)em.textContent='as of '+ck(t);return}}
  if(s!=='KIAG'||Date.now()-Date.parse(o.getAttribute('data-t'))<6e6)return;var H=JSON.parse(o.closest('[data-hr]').getAttribute('data-hr')),h=H.filter(function(q){{var d=Date.now()-Date.parse(q[0]);return d>=0&&d<36e5}})[0];
  if(h){{o.querySelector('strong').innerHTML=h[1]+'&deg;';o.querySelector('span').textContent=h[2].toLowerCase();em.textContent='expected right now'}}}});mood()}})}})}}
function mood(){{var h=document.querySelector('.wxhero'),o=h.querySelector('.pane:not([hidden])'),w=o.querySelector('span').textContent,p=new Intl.DateTimeFormat('en-GB',{{timeZone:'America/New_York',hour:'2-digit',minute:'2-digit',hour12:false}}).format(new Date()).split(':'),m=(p[0]%24)*60+ +p[1];
 h.classList.toggle('isnight',m<+h.getAttribute('data-rise')||m>+h.getAttribute('data-set'));h.classList.toggle('gray',/cloud|overcast|fog|rain|snow|drizzle|mist/.test(w)&&!/partly|few|mostly clear/.test(w));h.classList.toggle('issnow',/snow|flurr|wintry/.test(w)&&!/chance/.test(w));h.classList.toggle('israin',/rain|drizzle|shower|storm/.test(w)&&!/chance/.test(w)&&!/snow showers/.test(w));h.classList.toggle('isclear',/clear|sunny|fair/.test(w)&&!/partly|mostly/.test(w))}}mood();window.mood2=mood;live();setInterval(live,6e5);
function me(n){{var h='';try{{h=localStorage.getItem('bb-me')||''}}catch(e){{}}h=h||me.v||'';if(n&&!h){{h=me.v=n;try{{localStorage.setItem('bb-me',n)}}catch(e){{}}claim(n,'A')}}return h}}   /* one name per phone, for good (Garret, Dec 30: "Can you lock everyone's name once they select it"); /#unlock clears it */
if(location.hash==='#unlock'){{try{{var old=localStorage.getItem('bb-me');if(old)claim(old,'B');localStorage.removeItem('bb-me');localStorage.removeItem('bb-cl')}}catch(e){{}}history.replaceState(null,'','#today')}}
/* a name somebody has picked drops off everybody else's list (Garret, Jan 1, 2027). "I don't see my name" brings the list back, for a second phone, an iPad or a new phone. A = taken, B = let go by #unlock */
function claim(n,k){{try{{if(k==='A')localStorage.setItem('bb-cl',n+'{D}')}}catch(e){{}}fetch('{BOX}/vote',{{method:'POST',body:JSON.stringify({{id:'{TAKEN}',name:n,pick:k}})}}).catch(function(){{try{{localStorage.removeItem('bb-cl')}}catch(e){{}}}})}}
(function(){{var m=me(),all=0;try{{if(m&&localStorage.getItem('bb-cl')!==m+'{D}')claim(m,'A')}}catch(e){{}}if(m)return;
 fetch('{BOX}/votes?ids={TAKEN}',{{cache:'no-store'}}).then(function(r){{return r.json()}}).then(function(j){{var t=j['{TAKEN}']||{{}};if(me()||all)return;var P=[];[].forEach.call(document.querySelectorAll('button[data-n]'),function(b){{if(t[b.getAttribute('data-n')]==='A'){{b.hidden=true;if(P.indexOf(b.parentNode)<0)P.push(b.parentNode)}}}});
  P.forEach(function(p){{var x=document.createElement('button');x.type='button';x.className='alln';x.textContent='I don\u2019t see my name';p.appendChild(x)}})}}).catch(function(){{}});
 document.addEventListener('click',function(e){{if(!e.target.classList||!e.target.classList.contains('alln'))return;e.preventDefault();e.stopPropagation();all=1;[].forEach.call(document.querySelectorAll('button[data-n]'),function(b){{b.hidden=false}});[].forEach.call(document.querySelectorAll('.alln'),function(x){{x.remove()}})}},true)}})();
(function(){{var D=document.getElementById('sure'),b=null,ok=0;document.addEventListener('click',function(e){{var t=e.target.closest&&e.target.closest('button[data-n]');if(!t||ok||me())return;e.stopPropagation();e.preventDefault();b=t;var n=t.getAttribute('data-n');D.querySelector('h2').textContent='You\u2019re '+n+'?';D.querySelector('.y').textContent='Yes, I\u2019m '+n;D.showModal()}},true);
D.querySelector('.y').onclick=function(){{D.close();ok=1;b.click();ok=0}};D.querySelector('.n').onclick=function(){{D.close()}}}})();
[].forEach.call(document.querySelectorAll('.tap'),function(B){{var pid=B.getAttribute('data-id'),box=B.getAttribute('data-box'),id='bb-vote-'+pid,known={{}},err='',busy=0,seed=JSON.parse(B.getAttribute('data-seed')),wait=JSON.parse(B.getAttribute('data-wait')),W=B.querySelector('.who'),S=B.querySelector('.st8'),mem=null,pend=null;
 function saved(v){{try{{if(v!==undefined)localStorage.setItem(id,JSON.stringify(v));return JSON.parse(localStorage.getItem(id))}}catch(e){{if(v!==undefined)mem=v;return mem}}}}
 function list(a){{return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1]}}
 function draw(){{var m=me(),v=saved(),all={{}},k;for(k in seed)if(known[k])all[k]=seed[k];if(v&&v.n===m)all[v.n]=v.k;var mine=m&&all[m],names=Object.keys(all).sort(),n=names.length;B.classList.toggle('done',!!mine);
  [].forEach.call(B.querySelectorAll('.pv'),function(o){{var q=o.getAttribute('data-k'),who=names.filter(function(z){{return all[z]===q}});o.setAttribute('aria-pressed',mine===q);o.classList.toggle('pend',!mine&&pend===q);
   o.querySelector('.fill').style.width=mine&&n?who.length/n*100+'%':'0';o.querySelector('em').textContent=mine?list((who.indexOf(m)<0?[]:['You']).concat(who.filter(function(z){{return z!==m}}))):'';o.querySelector('strong').textContent=mine&&who.length?who.length:''}});
  if(mine){{var w=wait.filter(function(z){{return!all[z]}});S.innerHTML=(err?'':'<b>Got it, '+m+'.</b> ')+(w.length?'Still waiting on '+w.length+' of you.':'That\u2019s everybody.')}}else S.textContent=err?'':'';if(err)S.insertAdjacentHTML('afterbegin','<b>'+err+'</b> ')}}
 B.redraw=draw;
 [].forEach.call(B.querySelectorAll('[data-n]'),function(o){{known[o.getAttribute('data-n')]=1}});
 function take(r){{return r.json().then(function(j){{if(!r.ok||!j[pid])throw r.status;seed=j[pid]}})}}
 function load(){{if(busy||document.hidden||!B.offsetParent)return;fetch(box+'/votes?ids='+pid,{{cache:'no-store'}}).then(take).then(function(){{if(!busy)draw()}}).catch(function(){{}})}}
 function vote(k){{var was=saved(),n=me();saved({{n:n,k:k}});pend=null;W.hidden=true;err='';busy++;draw();
  fetch(box+'/vote',{{method:'POST',body:JSON.stringify({{id:pid,name:n,pick:k}})}}).then(take).catch(function(e){{saved(was);err=e===409?'This poll is closed. Look for the new one in the morning.':'That one didn\u2019t go through. Tap it again.'}}).then(function(){{busy--;draw()}})}}
 B.load=load;setInterval(load,20000);document.addEventListener('visibilitychange',load);
 B.addEventListener('click',function(e){{var o=e.target.closest('.pv'),n=e.target.closest('[data-n]');if(o){{var k=o.getAttribute('data-k');if(me())vote(k);else{{pend=k;W.hidden=false;draw();W.scrollIntoView({{block:'nearest',behavior:'smooth'}})}}}}
  else if(n){{me(n.getAttribute('data-n'));if(pend)vote(pend);else W.hidden=true;[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}})}}}});draw();load()}});
(function(){{var H=document.querySelector('.hello');if(!H)return;var id=H.getAttribute('data-id'),box=H.getAttribute('data-box'),key='bb-hello-'+id,mem=null;
 function got(v){{try{{if(v!==undefined)localStorage.setItem(key,JSON.stringify(v));return JSON.parse(localStorage.getItem(key))}}catch(e){{if(v!==undefined)mem=v;return mem}}}}
 function draw(err){{var m=me(),v=got(),hit=null;[].forEach.call(H.querySelectorAll('.hc1'),function(c){{var y=c.getAttribute('data-for')===m;c.hidden=!y;if(y)hit=c}});var hr=new Date().getHours();[].forEach.call(H.querySelectorAll('.gr'),function(g){{g.textContent=hr<4?'Go to bed':hr<12?'Morning':hr<17?'Afternoon':'Evening'}});H.querySelector('.hw').hidden=!!m;H.hidden=!!(m&&!hit);
  if(hit){{var k=v&&v.n===m?v.k:null;[].forEach.call(hit.querySelectorAll('.ha button'),function(b){{b.setAttribute('aria-pressed',b.getAttribute('data-k')===k)}});var pp=hit.querySelector('p'),ha=hit.querySelector('.ha'),s=hit.querySelector('.hs'),b=k&&!err?hit.querySelector('.ha button[data-k="'+k+'"]'):null;if(!hit._q)hit._q=pp.textContent;
   var r=b&&(b.getAttribute('data-r')||'Noted. It\u2019s going in the paper.'),n=say(pp,r||hit._q);if(ha){{ha.hidden=!!b;if(n)ha.style.animationDelay=(.4+n*.09)+'s'}}
   if(s){{s.textContent='';if(err)s.textContent='That one didn\u2019t go through. Tap it again.';else if(b){{s.appendChild(document.createTextNode('You said \u201c'+b.textContent+'.\u201d '));var u=document.createElement('button');u.type='button';u.className='undo';u.textContent='Change it';s.appendChild(u)}}}}}}}}
 function say(el,t){{if(el._t===t)return 0;el._t=t;el.textContent='';var ws=t.split(' ');ws.forEach(function(w,i){{var x=document.createElement('span');x.className='wd';x.style.animationDelay=(.25+i*.09)+'s';x.textContent=w;el.appendChild(x);el.appendChild(document.createTextNode(' '))}});return ws.length}}
 H.redraw=draw;H.addEventListener('click',function(e){{var n=e.target.closest('[data-n]'),a=e.target.closest('.ha button');
  if(n){{me(n.getAttribute('data-n'));[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}})}}
  else if(e.target.closest('.undo')){{got(null);draw()}}
  else if(a){{var B=H.querySelector('.mbust');B.classList.remove('react');void B.offsetWidth;B.classList.add('react');var was=got(),b={{n:me(),k:a.getAttribute('data-k')}};got(b);draw();fetch(box+'/vote',{{method:'POST',body:JSON.stringify({{id:id,name:b.n,pick:b.k}})}}).then(function(r){{if(!r.ok)throw 0}}).catch(function(){{got(was);draw(1)}})}}}});draw()}})();
[].forEach.call(document.querySelectorAll('.rx'),function(B){{var id=B.getAttribute('data-id'),box=B.getAttribute('data-box'),N=B.querySelector('.rxn'),S=B.querySelector('.rxs'),L=B.getAttribute('data-list'),all={{}},pend=null,busy=0,err='';
 var known={{}};[].forEach.call(N.querySelectorAll('[data-n]'),function(o){{known[o.getAttribute('data-n')]=1}});
 function keep(v){{try{{if(v)localStorage.setItem('bb-rx-'+id,JSON.stringify(v));return JSON.parse(localStorage.getItem('bb-rx-'+id))}}catch(e){{return null}}}}
 function draw(){{var m=me(),v=keep(),a={{}},k,n=0;for(k in all)if(known[k])a[k]=all[k];if(v&&v.n===m)a[m]=v.k;S.textContent='';
  [].forEach.call(B.querySelectorAll('.rxb button'),function(b){{var q=b.getAttribute('data-k'),w=Object.keys(a).filter(function(z){{return a[z]===q}}).sort(function(x,y){{return x===m?-1:y===m?1:x<y?-1:1}});n+=w.length;b.setAttribute('aria-pressed',a[m]===q);
   if(!L)b.querySelector('b').textContent=w.length||'';if(w.length){{var s=document.createElement('span'),t=document.createElement(L?'strong':'i');t.textContent=L?b.textContent.trim()+': ':b.querySelector('i').textContent+' ';s.appendChild(t);s.appendChild(document.createTextNode(w.map(function(z){{return z===m?'You':z}}).join(', ')));S.appendChild(s)}}}});
  if(err||!n)S.textContent=err||plain(B.getAttribute('data-none'))}}B.redraw=draw;
 function take(r){{return r.json().then(function(j){{if(!r.ok||!j[id])throw 0;all=j[id]}})}}
 function load(){{if(busy||document.hidden||!B.offsetParent)return;fetch(box+'/votes?ids='+id,{{cache:'no-store'}}).then(take).then(draw).catch(function(){{}})}}
 function send(k){{var was=keep(),m=me();keep({{n:m,k:k}});N.hidden=true;pend=null;err='';busy++;draw();fetch(box+'/vote',{{method:'POST',body:JSON.stringify({{id:id,name:m,pick:k}})}}).then(take).catch(function(){{if(was)keep(was);else try{{localStorage.removeItem('bb-rx-'+id)}}catch(e){{}}err='That one didn\u2019t go through. Tap it again.'}}).then(function(){{busy--;draw()}})}}
 B.addEventListener('click',function(e){{var b=e.target.closest('.rxb button'),n=e.target.closest('[data-n]');if(b){{b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');if(me())send(b.getAttribute('data-k'));else{{pend=b.getAttribute('data-k');N.hidden=false}}}}
  else if(n){{me(n.getAttribute('data-n'));var k=pend;[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}});if(k)send(k)}}}});draw();load();setInterval(load,20000)}});
(function(){{var M=document.querySelector('.wmap');if(!M)return;var P=[].slice.call(M.querySelectorAll('.pin')),W=[].slice.call(document.querySelectorAll('.row[data-pin]'));
 function on(n){{P.forEach(function(p){{p.classList.toggle('on',p.getAttribute('data-pin')===n)}})}}
 function pick(e){{var p=e.target.closest('.pin');if(!p)return;var n=p.getAttribute('data-pin');W.forEach(function(d){{d.open=d.getAttribute('data-pin')===n}});on(n)}}
 M.addEventListener('click',pick);M.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();pick(e)}}}});
 W.forEach(function(d){{d.addEventListener('toggle',function(){{if(d.open)on(d.getAttribute('data-pin'))}})}})}})();
(function(){{var A=document.querySelector('.arw'),C=document.querySelector('.cam');if(!A||!C||!('IntersectionObserver' in window))return;new IntersectionObserver(function(E){{var v=E[0].isIntersecting;A.classList.toggle('on',v);C.classList.toggle('on',v)}},{{threshold:.6}}).observe(A)}})();
(function(){{var S=document.querySelectorAll('.sbd,.msign,.ystk');if(!('IntersectionObserver' in window)){{[].forEach.call(S,function(x){{x.classList.add('lit')}});return}}var o=new IntersectionObserver(function(E){{E.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('lit');o.unobserve(e.target)}}}})}},{{threshold:.4}});[].forEach.call(S,function(x){{o.observe(x)}})}})();
(function(){{var F=document.querySelector('.askm');if(!F)return;var T=F.querySelector('textarea'),Q=document.querySelector('.askr'),N=F.querySelector('.nm'),B=F.querySelector('.send'),need=0;
 var RP=['Fine. I\u2019ll deal with you in the morning.','That\u2019s what you came here with? All right. See you at six.','Oh, I\u2019ve got an answer. You won\u2019t like it.','Noted. Bring coffee.','I heard you. Now go do something useful.','Good question. I hate that. Tomorrow.'];
 function draw(){{var m=me();F.querySelector('.me1').textContent=m?'\u2014 '+m:'';N.hidden=!!m||!need}}F.redraw=draw;
 function b64(u){{var s='';new Uint8Array(u).forEach(function(c){{s+=String.fromCharCode(c)}});return btoa(s)}}
 function seal(t){{var C=crypto.subtle,raw=Uint8Array.from(atob(F.getAttribute('data-pk')),function(c){{return c.charCodeAt(0)}}),iv=crypto.getRandomValues(new Uint8Array(12)),k=crypto.getRandomValues(new Uint8Array(32));
  return Promise.all([C.importKey('spki',raw,{{name:'RSA-OAEP',hash:'SHA-256'}},false,['encrypt']).then(function(p){{return C.encrypt({{name:'RSA-OAEP'}},p,k)}}),C.importKey('raw',k,'AES-GCM',false,['encrypt']).then(function(a){{return C.encrypt({{name:'AES-GCM',iv:iv}},a,new TextEncoder().encode(t))}})]).then(function(r){{var o=new Uint8Array(12+r[1].byteLength);o.set(iv);o.set(new Uint8Array(r[1]),12);return b64(r[0])+'.'+b64(o)}})}}
 function say(t){{var p=Q.querySelector('.rp');p.textContent='';t.split(' ').forEach(function(w,i){{var x=document.createElement('span');x.className='wd';x.style.animationDelay=(.2+i*.09)+'s';x.textContent=w;p.appendChild(x);p.appendChild(document.createTextNode(' '))}})}}
 function send(){{var t=T.value.trim(),m=me();if(!t){{T.focus();T.placeholder='You have to actually ask me something.';return}}if(!m){{need=1;draw();return}}
  B.disabled=true;B.textContent='Sending\u2026';var on=F.getAttribute('data-on')==='1';
  (on?seal(t).then(function(x){{return fetch(F.getAttribute('data-box')+'/ask',{{method:'POST',body:JSON.stringify({{name:m,box:x}})}})}}).then(function(r){{if(!r.ok)throw 0}}):Promise.resolve()).then(function(){{
   F.hidden=true;Q.hidden=false;say(RP[(t.length+new Date().getDate())%RP.length]);Q.querySelector('.yq').textContent='You asked: \u201c'+t+'\u201d'+(on?'':' (Practice. This one wasn\u2019t sent.)');T.value=''}}).catch(function(){{E('That didn\u2019t go through. Your question\u2019s still here. Hit it again.')}}).then(function(){{B.disabled=false;B.textContent='Ask Margo'}})}}
 function E(t){{var e=F.querySelector('.er')||F.insertBefore(document.createElement('p'),B);e.className='er';e.setAttribute('role','alert');e.textContent=t}}
 F.addEventListener('submit',function(e){{e.preventDefault();var x=F.querySelector('.er');if(x)x.remove();send()}});
 F.addEventListener('click',function(e){{var s=e.target.closest('[data-s]'),n=e.target.closest('[data-n]');if(s){{T.value=s.getAttribute('data-s');T.focus();T.setSelectionRange(T.value.length,T.value.length)}}
  else if(n){{me(n.getAttribute('data-n'));var w=need;need=0;[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}});if(w&&T.value.trim())send()}}}});
 Q.querySelector('.again').onclick=function(){{Q.hidden=true;F.hidden=false;T.focus()}};draw()}})();
/* never show an old paper: when the page is opened or comes back, ask which paper is newest and get it (Garret's phone held an old copy, Dec 30). Never in the middle of a letter or a photo. */
(function(){{var D='{D if LIVE else ''}',B='@@BUILD@@',away=0,pick=0;if(!D)return;
 function busy(){{var t=document.getElementById('askt'),s=document.getElementById('snap'),n=document.getElementById('news');return(t&&t.value.trim())||(s&&s.open)||(n&&n.open)||Date.now()-pick<180000}}
 function get(f){{return fetch('/'+f+'?'+Date.now(),{{cache:'no-store'}}).then(function(r){{return r.ok?r.text():''}}).then(function(t){{return t.trim()}})}}
 function look(){{if(document.hidden||busy())return;Promise.all([get('today.txt'),get('front.txt')]).then(function(v){{var d=/^20[0-9]{{2}}-[0-9]{{2}}-[0-9]{{2}}$/.test(v[0])?v[0]:'',b=/^[0-9a-f]{{10}}$/.test(v[1])?v[1]:'';if(!(d>D||(d===D&&b&&b!==B))||busy())return;
  var k='bb-new-'+d+b,n=0;try{{n=+sessionStorage.getItem(k)||0;sessionStorage.setItem(k,n+1)}}catch(e){{return}}if(n>1)return;location.replace('/?'+(b||d)+n+(d>D?'':location.hash))}}).catch(function(){{}})}}
 document.addEventListener('click',function(e){{if(e.target.closest&&e.target.closest('.cam'))pick=Date.now()}},true);
 document.addEventListener('visibilitychange',function(){{if(document.hidden)away=Date.now();else if(Date.now()-away>60000)look()}});addEventListener('pageshow',function(e){{if(e.persisted)look()}});setTimeout(look,1500)}})();
/* send a photo: shrink it, seal it, send it. Drawing it on a canvas also drops the location the phone wrote into it. */
(function(){{var S=document.getElementById('snap'),I=document.querySelector('.cam input');if(!S||!I)return;var im=S.querySelector('img'),T=S.querySelector('#snapt'),N=S.querySelector('.nm'),G=S.querySelector('.go'),A=S.querySelector('.s1'),Z=S.querySelector('.s2'),jpg=null,need=0,url='';
 var RP=['Got it. If it\u2019s any good, it\u2019s going on the front page.','Finally. Somebody in this family owns a camera.','I\u2019ve got it. Now go take another one.','That\u2019s mine now. See you at six.'];
 function er(t){{var e=S.querySelector('.er');if(e)e.remove();if(t){{e=document.createElement('p');e.className='er';e.setAttribute('role','alert');e.textContent=t;A.insertBefore(e,G)}}}}
 function shut(){{S.close();jpg=null;if(url)URL.revokeObjectURL(url);url='';im.removeAttribute('src');I.value=''}}
 function shrink(g){{var W=[2000,1600,1300,1000];return new Promise(function(ok,no){{(function go(i){{var k=Math.min(1,W[i]/Math.max(g.naturalWidth,g.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(g.naturalWidth*k);c.height=Math.round(g.naturalHeight*k);c.getContext('2d').drawImage(g,0,0,c.width,c.height);c.toBlob(function(b){{if(!b)no();else if(b.size>1400000&&i<3)go(i+1);else ok(b)}},'image/jpeg',.86)}})(0)}})}}
 I.addEventListener('change',function(){{var f=I.files[0];if(!f)return;er();A.hidden=false;Z.hidden=true;T.value='';need=0;N.hidden=true;jpg=null;G.disabled=true;url=URL.createObjectURL(f);im.onload=function(){{shrink(im).then(function(b){{jpg=b;G.disabled=false}}).catch(function(){{er('I can\u2019t open that one. Try a different picture.')}})}};im.onerror=function(){{if(url)er('I can\u2019t open that one. Try a different picture.')}};im.src=url;S.showModal();G.focus()}});
 function seal(b,note){{var C=crypto.subtle,pk=Uint8Array.from(atob(S.getAttribute('data-pk')),function(c){{return c.charCodeAt(0)}}),iv=crypto.getRandomValues(new Uint8Array(12)),k=crypto.getRandomValues(new Uint8Array(32)),m=new TextEncoder().encode(JSON.stringify({{t:note}}));
  return new Response(b).arrayBuffer().then(function(j){{var p=new Uint8Array(4+m.length+j.byteLength);new DataView(p.buffer).setUint32(0,m.length);p.set(m,4);p.set(new Uint8Array(j),4+m.length);
   return Promise.all([C.importKey('spki',pk,{{name:'RSA-OAEP',hash:'SHA-256'}},false,['encrypt']).then(function(q){{return C.encrypt({{name:'RSA-OAEP'}},q,k)}}),C.importKey('raw',k,'AES-GCM',false,['encrypt']).then(function(a){{return C.encrypt({{name:'AES-GCM',iv:iv}},a,p)}})])}}).then(function(r){{return new Blob([r[0],iv,r[1]])}})}}
 function send(){{var m=me();if(!jpg)return;if(!m){{need=1;N.hidden=false;return}}er();G.disabled=true;G.textContent='Sending\u2026';var box=S.getAttribute('data-box');
  (box?seal(jpg,T.value.trim()).then(function(x){{return fetch(box+'/photo?name='+m,{{method:'POST',headers:{{'content-type':'text/plain'}},body:x}})}}).then(function(r){{if(!r.ok)throw r.status}}):Promise.resolve()).then(function(){{A.hidden=true;Z.hidden=false;S.querySelector('.rp').textContent=RP[new Date().getSeconds()%RP.length]+(box?'':' (Practice. This one wasn\u2019t sent.)');S.querySelector('.x').focus()}}).catch(function(e){{er(e===429?'That\u2019s plenty for one day. Try me tomorrow.':'That didn\u2019t go through. Your photo\u2019s still here. Hit it again.')}}).then(function(){{G.disabled=false;G.textContent='Send it to the paper'}})}}
 G.onclick=send;S.querySelector('.no').onclick=shut;S.querySelector('.x').onclick=shut;S.addEventListener('cancel',function(e){{e.preventDefault();shut()}});
 S.addEventListener('click',function(e){{var n=e.target.closest('[data-n]');if(!n)return;me(n.getAttribute('data-n'));N.hidden=true;[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}});if(need){{need=0;send()}}}})}})();
/* send news: any link to the old family form opens this instead; without it the link still works */
(function(){{var S=document.getElementById('news');if(!S||!S.showModal||!window.crypto||!crypto.subtle)return;var T=S.querySelector('textarea'),H=S.querySelector('h2'),N=S.querySelector('.nm'),G=S.querySelector('.go'),A=S.querySelector('.s1'),Z=S.querySelector('.s2'),P=S.querySelector('.tip'),need=0,kind='NEWS',drafts={{}};
 var RP=['Got it. That\u2019s going in the paper.','Now that\u2019s news. See you at six.','I\u2019ll take it from here.','Good. I was running out of material.'];
 function er(t){{var e=S.querySelector('.er');if(e)e.remove();if(t){{e=document.createElement('p');e.className='er';e.setAttribute('role','alert');e.textContent=t;A.insertBefore(e,G)}}}}
 document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="tally.so/r/rjxDpl"]');if(!a||e.metaKey||e.ctrlKey)return;e.preventDefault();var q=a.getAttribute('data-q')||'',r=/record|resolution/i.test(a.textContent);
  kind=q?'ANSWER to '+q:r?'RESOLUTION':'NEWS';H.textContent=q||(r?'What\u2019s your resolution?':'What\u2019s the news?');T.placeholder=q||r?'Go ahead.':'Who, what, where. I\u2019ll fix the spelling.';P.hidden=!!(q||r);T.value=drafts[kind]||'';A.hidden=false;Z.hidden=true;N.hidden=true;need=0;er();S.showModal();T.focus()}});
 function shut(){{if(!A.hidden)drafts[kind]=T.value;T.value='';S.close()}}
 function b64(u){{var s='';new Uint8Array(u).forEach(function(c){{s+=String.fromCharCode(c)}});return btoa(s)}}
 function seal(t){{var C=crypto.subtle,pk=Uint8Array.from(atob(S.getAttribute('data-pk')),function(c){{return c.charCodeAt(0)}}),iv=crypto.getRandomValues(new Uint8Array(12)),k=crypto.getRandomValues(new Uint8Array(32));
  return Promise.all([C.importKey('spki',pk,{{name:'RSA-OAEP',hash:'SHA-256'}},false,['encrypt']).then(function(q){{return C.encrypt({{name:'RSA-OAEP'}},q,k)}}),C.importKey('raw',k,'AES-GCM',false,['encrypt']).then(function(a){{return C.encrypt({{name:'AES-GCM',iv:iv}},a,new TextEncoder().encode(t))}})]).then(function(r){{var o=new Uint8Array(12+r[1].byteLength);o.set(iv);o.set(new Uint8Array(r[1]),12);return b64(r[0])+'.'+b64(o)}})}}
 function send(){{var m=me(),t=T.value.trim();if(!t){{er('You have to actually write something.');T.focus();return}}er();if(!m){{need=1;N.hidden=false;N.scrollIntoView({{block:'nearest'}});return}}er();G.disabled=true;G.textContent='Sending\u2026';
  seal('['+kind+'] '+t).then(function(x){{return fetch(S.getAttribute('data-box')+'/ask',{{method:'POST',body:JSON.stringify({{name:m,box:x}})}})}}).then(function(r){{if(!r.ok)throw r.status;delete drafts[kind];T.value='';A.hidden=true;Z.hidden=false;S.querySelector('.rp').textContent=RP[new Date().getSeconds()%RP.length];S.querySelector('.x').focus()}}).catch(function(e){{er(e===429?'That\u2019s plenty for one day. Try me tomorrow.':'That didn\u2019t go through. It\u2019s still here. Hit it again.')}}).then(function(){{G.disabled=false;G.textContent='Send it to the paper'}})}}
 G.onclick=send;S.querySelector('.no').onclick=shut;S.querySelector('.x').onclick=shut;S.addEventListener('cancel',function(e){{e.preventDefault();shut()}});
 S.addEventListener('click',function(e){{var n=e.target.closest('[data-n]');if(!n)return;me(n.getAttribute('data-n'));N.hidden=true;[].forEach.call(document.querySelectorAll('.tap,.hello,.askm,.rx'),function(t){{t.redraw()}});if(need){{need=0;send()}}}})}})();
/* swipe left or right between the tabs (Garret, Dec 30: "sure as long as the tabs stay") */
(function(){{var x=0,y=0,t=0,ok=0;function at(){{var a=document.querySelector('.bar [aria-current]');return T.indexOf(a?a.getAttribute('data-tab'):'today')}}
 PG.addEventListener('touchstart',function(e){{var p=e.touches[0];ok=e.touches.length===1&&p.clientX>26&&p.clientX<innerWidth-26&&!e.target.closest('textarea,input,select,iframe,.wmap,dialog');x=p.clientX;y=p.clientY;t=Date.now()}},{{passive:true}});
 PG.addEventListener('touchmove',function(e){{if(e.touches.length>1)ok=0}},{{passive:true}});
 PG.addEventListener('touchend',function(e){{if(!ok)return;ok=0;var p=e.changedTouches[0],dx=p.clientX-x,dy=p.clientY-y;if(Math.abs(dx)<70||Math.abs(dy)>Math.abs(dx)*.5||Date.now()-t>700||(window.visualViewport&&visualViewport.scale>1.05)||String(getSelection()))return;
  var i=at()+(dx<0?1:-1);if(i<0||i>=T.length)return;history.replaceState(null,'','#'+T[i]);show(T[i]);var s=document.getElementById('t-'+T[i]);s.classList.remove('fromr','froml');void s.offsetWidth;s.classList.add(dx<0?'fromr':'froml')}},{{passive:true}})}})();
/* the cartoon's timing: Luka talks, a beat, then she does; tap to see it again */
(function(){{var C=document.querySelector('.toon');if(!C||!C.querySelector('.br')||!('IntersectionObserver' in window))return;C.classList.add('wait');var o=new IntersectionObserver(function(E){{if(E[0].isIntersecting){{o.disconnect();C.classList.add('go')}}}},{{threshold:.55}});o.observe(C);C.addEventListener('click',function(){{C.classList.remove('go');void C.offsetWidth;C.classList.add('go')}})}})();
addEventListener('popstate',function(){{show(location.hash.slice(1))}});show(location.hash.slice(1));
}})();</script>
<script>{js}</script></body></html>'''
out=out.replace('@@C0@@',f'\n<p class="cred">{CRED["cover"]}</p>' if CRED.get('cover') else '').replace('@@C1@@',''.join(f'<p>{CRED[k]}</p>' for k in ('lead','story') if CRED.get(k)))
os.makedirs(os.path.dirname(OUT) or '.',exist_ok=True); B=__import__('hashlib').md5(out.encode()).hexdigest()[:10]; out=out.replace('@@BUILD@@',B); open(OUT,'w').write(out)
if LIVE and OUT=='index.html': open('front.txt','w').write(B)   # what the newest front page is; open copies compare themselves with it
print('app page ok',D,len(out))
