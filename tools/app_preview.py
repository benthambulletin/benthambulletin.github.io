"""Preview of the four-tab layout (Garret, Dec 29: "set this up more like an app"; "leverage the B logo";
"Classy. Old world newspaper logo"; "The b from our grow project": the gold bee B). Reads a finished edition page and writes /preview/app/index.html.
Nothing live changes. Usage: python3 tools/app_preview.py 2026-12-29"""
import re,sys,os,html
D=sys.argv[1]; Y,M,DD=D.split('-'); src=open(f'{Y}/{M}/{DD}/index.html').read()
def between(a,b,s=src):
    i=s.index(a)+len(a); return s[i:s.index(b,i)]
def sec(name):
    """One section's inner HTML, by its heading."""
    m=re.search(r'<h2 class="sec">'+name+r'</h2>',src); assert m,name
    e=re.search(r'<h2 class="sec">|<div class="part">|<div class="dbl">',src[m.end():]); return src[m.end():m.end()+e.start()]
def wires(s): return re.findall(r'<div class="wire(?: lead)?"><div>.*?</div></div>',s,re.S)
def h3(w): return re.search(r'<h3>(.*?)</h3>',w,re.S).group(1)
nat,fam,home,marq,poll,ask,grid,wx,sky,cal,led,otd,q=[sec(n) for n in ('The National Wire','Family Today','The Home Wire','The Marquee','Today&rsquo;s Poll','Ask Margo','The Gridiron','The Weather Glass','The Almanac Sky','Coming Up','The Ledger','On This Day','Question of the Day')]
stars=sky[sky.index('<div class="stars slim">'):]; sky=sky[:sky.index('<div class="touch-head">')]
# the night sky (Garret, Dec 29: "What about the moon stuff"): a night panel in Weather with the stars under it, and a moon strip on Today
moon=re.search(r'<svg class="moonmini".*?</svg>',sky,re.S).group(0).replace('#1c2128','#4a5d86').replace('opacity=".25"','opacity=".55"').replace('#e9eef2','#f3e7bd')
lit=re.search(r'</svg><div class="s">(.*?)</div>',sky,re.S).group(1); note=re.search(r'<p class="skynote"><b>Tonight:</b> (.*?)</p>',sky,re.S).group(1)
nxt=re.search(r'Next new moon[^,]*, next full one [A-Z][a-z]+\.? \d+\.',note).group(0); note=note.replace(nxt,'').strip(); nxt=re.sub(r'(Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|May|June|July)(\.?) (\d)',r'\1\2&nbsp;\3',nxt)
suncells=re.findall(r'<div class="wxc"><div class="k">(Sunrise|Daylight)</div><div class="v">(.*?)</div><div class="s">(.*?)</div></div>',sky)
arc=sky[sky.index('<svg class="sunarc"'):sky.index('<p class="skynote">')]
night=f'<div class="night">{moon}<div><h3>The moon is {lit}</h3><p>{note}</p><p class="nx">{nxt}</p></div></div>'
strip2=f'<a class="moonrow" href="#weather" data-to="sky">{moon}<div><b>Tonight&rsquo;s moon</b><span>{lit}. New one {re.search(r"new moon ([A-Z][a-z]+[.]? [0-9]+)",nxt.replace("&nbsp;"," ")).group(1).replace(" ","&nbsp;")}.</span></div></a>'
no=re.search(r'No\. (\d+)',src).group(1); date=re.sub(r'\s*&middot;\s*',', ',between('<div class="dateline">','</div>'),count=1).replace(' &middot; ',', ')
tiles=re.findall(r'<div class="v">(.*?)</div><div class="k">(.*?)</div>',between('<div class="tiles">','<div class="plate-wrap">'))
plate=re.search(r'<img src="([^"]*plate[^"]*)" alt="([^"]*)"',src); cap=between('<div class="plate-sub">','</div>')
# poll
res=re.findall(r'<p style="font-size:\.9rem[^>]*>(.*?)</p>',poll,re.S); ques=re.search(r'font-size:1\.15rem[^>]*>(.*?)</p>',poll,re.S).group(1)
opts=re.findall(r'<b>([A-D])</b> &nbsp;(.*?)(?=<br>|</p>)',poll,re.S)
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
# one-tap poll, practice version (Garret, Dec 29, 9:05: "1!"): name asked once and remembered on the phone; votes kept on the phone only until there is somewhere to store them
NAMES=['Ariel','Claire','Derek','Garret','Gregg','Joanne','Kaylani','Leah','Tom','Tommy']; WAIT=[n for n in NAMES if n!='Derek']
BOX=open('data/poll-endpoint.txt').read().strip()   # the vote box; 'test-' polls never reach the paper
def poll1(pid,opts,seed,wait):
    import json as J
    b=''.join(f'<button type="button" class="pv" data-k="{k}" aria-pressed="false"><i class="fill"></i><b>{k}</b><span>{t}<em></em></span><strong></strong></button>' for k,t in opts)
    return f'<div class="tap" data-id="test-{pid}" data-box="{BOX}" data-seed="{html.escape(J.dumps(seed))}" data-wait="{html.escape(J.dumps(wait))}">{b}<div class="who" hidden><p>Who&rsquo;s this? Your phone will remember.</p><div>{"".join(f"<button type=\"button\" data-n=\"{n}\">{n}</button>" for n in NAMES)}</div></div><p class="st8" role="status"></p></div>'
SEED={}
pollhtml=f'<div class="ballot2"><h3>{ques}</h3>'+poll1(D,opts,SEED,WAIT)+f'<div class="yest"><i>{res[1]}</i></div><p class="prac">Practice poll. Votes are saved and shared, but don&rsquo;t count yet.</p></div>'
# weather
wl=re.search(r'<p class="wlede">(.*?)</p>',wx,re.S).group(1); body,rest=wl.split('Tommy,',1); call='Tommy,'+rest.split('<br>')[0]
cq=re.split(r'\s*<a href="[^"]*pick=A">',call)[0].rstrip(' :')+'. Pick one.'; cq=cq.replace('Vikings on Sunday. Pick one.','The Vikings come Sunday. What do you want?')
copts=re.findall(r'<a href="[^"]*pick=([ABC])">[ABC]\) (.*?)</a>',call)
who,cq=cq.split(', ',1); cq=cq[0].upper()+cq[1:]
callhtml=f'<p>{cq}</p>'+poll1('callout-'+D,[(k,t[0].upper()+t[1:]) for k,t in copts],{},[])+'<p class="prac">Practice. This one doesn&rsquo;t count yet either.</p>'
nowline=re.search(r'<div class="nowline".*?</div>',wx,re.S).group(0)
cells=re.search(r'<div class="wxrow">.*?</div>\n</div>',wx,re.S).group(0)
cells=re.sub(r'<div class="wxc"><div class="k">Tonight</div>.*?</div></div>\s*','',cells,count=1,flags=re.S)
curve=wx[wx.index('<svg viewBox="0 0 340 150"'):wx.index('</svg>',wx.index('<svg viewBox="0 0 340 150"'))+6]
rec=re.search(r'<div class="line"><span class="lbl t">Records</span>.*?</div>',wx,re.S).group(0)
i=wx.index('<div class="strip5">'); j=wx.index('<div class="touch-head"',i); week=wx[i:j]; strip=week[:week.index('<div class="line">')]
around=wx[wx.index('<div class="towns">'):wx.index('<div class="radar">')]; radar=wx[wx.index('<div class="radar">'):wx.index('</script>')+9]
lake=wx[wx.index('<svg viewBox="0 0 380 412"'):wx.index('<div class="line" style="margin-top:.4rem">')]; snow=wx[wx.index('<div class="line" style="margin-top:.4rem">'):]
lead=re.search(r'<div class="wire lead">.*?</div></div>',nat,re.S).group(0); lp=re.findall(r'<p>(.*?)</p>',lead,re.S)
colo=between('<div class="colo"><div class="s">','</div>'); js=re.search(r"<script>(\(function\(\)\{\nvar D=.*?)</script>",src,re.S).group(1)
js=js.replace('#c8302f','#a5701a').replace("if(!s._drawn&&pl.getTotalLength)","if(!s._drawn&&pl.getTotalLength&&pl.getBoundingClientRect().width)").replace("'#f8eedb'","'#f4f1e8'").replace("tick();obs()","window.bbTick=tick;tick();obs()")
curve=curve.replace('#6b5a48','#4c5661')
import json,datetime as dt
FC=json.load(open('data/forecast.json')); TW=FC['towns']; NT=TW['North Tonawanda']; ST={'North Tonawanda':'KIAG','Dunkirk':'KDKK','Scottsville':'KROC'}
def clock(iso):
    t=dt.datetime.fromisoformat(iso).astimezone(__import__('zoneinfo').ZoneInfo('America/New_York')); return t.strftime('%-I:%M ')+('a.m.' if t.hour<12 else 'p.m.')
def deg(v): return '&ndash;' if v is None else f'{v}&deg;'
def now(k,full):
    """Right now: the last reading in the feed, replaced by the live one on the reader's phone."""
    o=NT['observation']; hr=[[h['start'],h['temp'],h['short']] for h in NT['hourly']]
    P=[p for p in NT['periods'] if p['name']!='Overnight'][:3]; P=P if P[0]['name'] not in ('Tonight',) else [P[0],P[1]]+[q for q in NT['periods'][2:] if 'ight' not in q['name']][:1]
    cells=''.join(f'<div><b>{p["name"].replace("This Afternoon","Today").replace("day Night","day night")}</b><strong>{p["temp"]}&deg;</strong><span>{p["short"].split(" then ")[0].lower()}</span></div>' for p in P)
    others=''.join(f'<div class="ob" data-st="{ST[t]}"><b>{t}</b><strong>{deg(TW[t]["observation"]["temp_f"])}</strong><span>{TW[t]["observation"]["text"].lower()}</span><em>{clock(TW[t]["observation"]["time"])}</em></div>' for t in ('Dunkirk','Scottsville')) if full else ''
    tag='a href="#weather"' if not full else 'div'
    return f'''<{tag} class="now{" full" if full else ""}" data-hr="{html.escape(json.dumps(hr))}"><div class="ob main" data-st="KIAG" data-t="{o["time"]}"><strong>{deg(o["temp_f"])}</strong><div><b>{"Right now" if not full else "North Tonawanda"}</b><span>{o["text"].lower()}</span><em>as of {clock(o["time"])}</em></div></div>{f'<div class="near">{others}</div>' if full else ''}<div class="next">{cells}</div></{tag.split()[0]}>'''
# the Weather page, one job per block (Garret, Dec 29: "review and reorg the weather page"): now, next 24 hours, the week, radar, lakes and snow, moon and stars, records. Nothing twice.
sys.path.insert(0,'tools'); from curve import curve as drawcurve
rise,sett=[int(v) for v in re.search(r'data-rise="(\d+)" data-set="(\d+)"',arc).groups()]
curve=re.sub(r'<text x="\d+" y="\d+" text-anchor="end".*?</text>','',drawcurve(NT['hourly'],rise,sett)).replace('#6b5a48','#4c5661').replace('font-size="8.5"','font-size="10"').replace('font-size="9.5"','font-size="11"').replace('viewBox="0 0 340 150"','viewBox="0 0 340 134"').replace('text-anchor="middle" font-family="Archivo,Arial" font-size="11"','text-anchor="middle" dy="-3" stroke="#f4f1e8" stroke-width="3" paint-order="stroke" font-family="Archivo,Arial" font-size="11"')
curve+='<p class="key">Bars mean a chance of rain or snow. The dotted line is 32&deg;.</p>'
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
def cells24():
    P=[q for q in NT['periods'] if q['name']!='Overnight'][:2]; a=P[0]; b=P[1]; c=max(P,key=lambda q:q.get('pop') or 0); w=words(c)
    wd=lambda q:q['wind'].replace(' to ','&ndash;').replace(' mph','')
    nm=re.search(r'<div class="k">Normal</div><div class="v">(.*?)</div>',wx).group(1); n=lambda q:q['name'].lower() if 'ight' in q['name'] and q['name']=='Tonight' else q['name']
    ch=re.match(r'(\d+)% chance of (.*)',w)
    return f'<div class="wxrow"><div class="wxc"><div class="k">Wind</div><div class="v">{wd(b)}</div><div class="s">mph, {n(b)}</div></div><div class="wxc"><div class="k">Rain or snow</div><div class="v">{ch.group(1)+"%" if ch else "None"}</div><div class="s">{n(c) if ch else "in the forecast"}</div></div><div class="wxc"><div class="k">Normal high</div><div class="v">{nm}</div><div class="s">for the date</div></div></div>'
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
CL='<path d="M-20 0a46 46 0 0 1 70-52 66 66 0 0 1 118-18 52 52 0 0 1 84 26 40 40 0 0 1 58 44z"/>'
def hero():
    tabs='';panes=''; hr=html.escape(json.dumps([[h['start'],h['temp'],h['short']] for h in NT['hourly']]))
    for n,t in enumerate(TOWNS):
        o=TW[t]['observation']; rows=seq(t); nm,q,hi,lo=rows[0]
        line=f'Tonight&rsquo;s low {deg(lo)}. {rows[1][0]}&rsquo;s high {deg(rows[1][2])}.' if hi is None else f'High {deg(hi)}, low {deg(lo)}.'
        tabs+=f'<button type="button" data-town="{n}" aria-pressed="{"true" if n==0 else "false"}"><span>{t}</span></button>'
        panes+=f'<div class="ob pane" data-town="{n}" data-st="{ST[t]}" data-t="{o["time"]}"{"" if n==0 else " hidden"}><strong>{deg(o["temp_f"])}</strong><span>{o["text"].lower()}</span><p>{line}</p><em>as of {clock(o["time"])}</em></div>'
    return f"""<div class="wxhero" data-rise="{rise}" data-set="{sett}" data-hr="{hr}"><svg class="wxart" viewBox="0 0 390 430" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="nt">{STARS}</g><g class="dy"><circle cx="306" cy="196" r="40" fill="#e8c66a"/></g><g class="cl"><g transform="translate(210 178) scale(.8)" opacity=".28">{CL}</g><g transform="translate(-40 226) scale(.9)" opacity=".2">{CL}</g></g></svg>
<div class="wxtop"><img src="/assets/bee-gold.webp" alt=""><h1>The Weather</h1></div><div class="twn" role="group" aria-label="Pick a town">{tabs}</div>{panes}<blockquote>{body.strip()}<cite>Margo</cite></blockquote></div>"""
def hours():
    h=NT['hourly'][:24]; T=[q['temp'] for q in h]; W,H,L,top,base=358,190,16,44,124; lo,hi=min(T),max(T); sp=max(5,hi-lo)
    X=lambda i:L+i*(W-2*L)/(len(T)-1); Y=lambda t:base-(t-lo)*(base-top)/sp; st=dt.datetime.fromisoformat(h[0]['start']).hour
    pts=' '.join(f'{X(i):.1f},{Y(t):.1f}' for i,t in enumerate(T)); o=f'<svg class="hours" viewBox="0 0 {W} {H-22}" data-start="{st}" role="img" aria-label="Hourly temperatures for North Tonawanda, high {hi}, low {lo}"><defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcbd80" stop-opacity=".75"/><stop offset="1" stop-color="#dcbd80" stop-opacity="0"/></linearGradient></defs><polygon points="{X(0):.1f},{base+14} {pts} {X(len(T)-1):.1f},{base+14}" fill="url(#hg)"/>'
    if lo<32<hi: o+=f'<line x1="{L}" x2="{W-L}" y1="{Y(32):.1f}" y2="{Y(32):.1f}" stroke="#3d78a0" stroke-dasharray="1 5" stroke-width="1.6" stroke-linecap="round"/>'
    o+=f'<polyline points="{pts}" fill="none" stroke="#14213d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
    for i in range(0,24,4):
        c=(st+i)%24; cl='noon' if c==12 else '12 a.m.' if c==0 else f'{c%12 or 12} {"a.m." if c<12 else "p.m."}'; an='start' if i==0 else 'middle'; xx=X(i)-(8 if i==0 else 0)
        o+=f'<text x="{xx:.1f}" y="{min(Y(v) for v in T[max(0,i-1):i+2])-13:.1f}" text-anchor="{an}" class="ht">{T[i]}&deg;</text><text x="{xx:.1f}" y="{base+34}" text-anchor="{an}" class="hc">{cl}</text>'
    P=[q for q in NT['periods'] if q['name']!='Overnight'][:2]; b=P[1] if 'ight' in P[0]['name'] else P[0]; c=max(P,key=lambda q:q.get('pop') or 0); w=words(c); wet='chance' in w or w in ('rain','snow','rain or snow')
    nm=re.search(r'<div class="k">Normal</div><div class="v">(.*?)</div>',wx).group(1); D={'N':'North','S':'South','E':'East','W':'West','NW':'Northwest','NE':'Northeast','SW':'Southwest','SE':'Southeast'}
    d,sp2=b['wind'].split(' ',1); d=D.get(d,d); fz=' The dotted line is freezing.' if lo<32<hi else ''
    return o+f'</svg><p class="say">{d} wind, {sp2}, {b["name"] if "ight" not in b["name"] else "tonight"}. '+(f'{w[0].upper()+w[1:]}.' if wet else 'No rain or snow.')+f' A normal high is {nm}.{fz}</p>'
def weekhtml():
    A=[v for t in TOWNS for r in seq(t) for v in r[2:] if v is not None]; mn,mx=min(A),max(A); pc=lambda v:(v-mn)*100/(mx-mn); out=''
    for n,t in enumerate(TOWNS):
        h=''
        for name,q,hi,lo in seq(t):
            nm=name.replace("'","&rsquo;"); bar=f'<u style="left:{pc(lo):.0f}%;right:{100-pc(hi):.0f}%"></u>' if hi is not None and lo is not None else f'<u class="dot" style="left:{pc(lo if hi is None else hi):.0f}%"></u>'
            h+=f'<div class="dr">{icon(q["short"])}<div><b>{nm}</b><span>{words(q)}</span></div><i>{lo if lo is not None else ""}</i><div class="rg">{bar}</div><strong>{hi if hi is not None else ""}</strong></div>'
        out+=f'<div class="wk" data-town="{n}"{"" if n==0 else " hidden"}><p class="key">Low to high, {t}</p>{h}</div>'
    return out
def snowbars():
    S=re.findall(r'<div class="n">(.*?)</div><div class="t">(.*?)<sup>"</sup></div><div class="d">normal ([\d.]+)"',snow); mx=max(float(c) for _,_,c in S); thru=re.search(r'through (\w+)',snow).group(1)
    return '<div class="sb">'+''.join(f'<div><b>{a}</b><span>{b}" <em>of a normal {c}"</em></span><div class="tr" style="width:{float(c)/mx*100:.0f}%"><u style="width:{min(100,float(b)/float(c)*100):.0f}%"></u></div></div>' for a,b,c in S)+f'</div><p class="key">Since July 1, through {thru}.</p>'
askline=re.search(r'<p>(.*?)</p>',ask,re.S).group(1)
# her long memory, from data/margo/ledger.md (what the family said in print)
RECORD=[('Gregg','&ldquo;It was me, and I&rsquo;d do it again.&rdquo; Monday, 3:25 p.m. Framed it.'),
('Kaylani','&ldquo;My guess is Derek.&rdquo; It was the man you were vouching for, honey.'),
('Leah','Took the Bills by a touchdown or more in Denver. They won by four.'),
('Ariel','Won the snow bet. Still hasn&rsquo;t told me what she wants for it.'),
('Garret','I asked him a question on Monday. He owns the paper and he can&rsquo;t find a pen.')]
def split1(w):
    """Headline, first sentence, everything after it."""
    ps=re.findall(r'<p[^>]*>(.*?)</p>',w,re.S); a=first(ps[0]); rest=[ps[0][len(a):].strip()]+ps[1:]; return h3(w),a,[r for r in rest if r]
def headline(t):
    t=t.replace('Update: ',''); k=t.split(' &middot; ',1); return ('',t.replace(' &middot; ',', ')) if 'Tax' in t else (k[0],k[1]) if len(k)==2 and len(k[0])<22 else ('',t)
def stories(ws):
    o=''
    for w in ws:
        t,a,r=split1(w); pl,hl=headline(t); up='Update: ' in t
        o+=f'<article class="st"><h3 data-h="{html.escape(html.unescape(t))}">{hl}</h3>'+(f'<p class="pl">{pl}{", update" if up and pl else "Update" if up else ""}</p>' if pl or up else '')+f'<p>{a}</p>'+(f'<div class="rest" hidden>{"".join(f"<p>{q}</p>" for q in r)}</div><button type="button" class="more">Read more</button>' if r else '')+'</article>'
    return o
def leadhero():
    t=h3(lead).replace('Update: ',''); ps=lp; a=ps[0]
    return f'<header class="lh"><div class="wxtop"><img src="/assets/bee-gold.webp" alt=""><h1>The News</h1></div><h2>{t}</h2><p>{a}</p></header><article class="lbody"><div class="rest" hidden>{"".join(f"<p>{q}</p>" for q in ps[1:-1])}<p>{ps[-1]}&nbsp;{END}</p></div><button type="button" class="more big1">Read the whole story</button></article>'
def ledhtml():
    b=re.search(r'class="big">(.*?)</div>',led).group(1); c=re.search(r'class="cap">(.*?)</div>',led).group(1); t=re.search(r'class="txt">(.*?)</div>',led,re.S).group(1)
    return f'<div class="num1"><strong>{b}</strong><b>{c}</b><p>{t}</p></div>'
def otdhtml():
    m=re.search(r'<p><b>(\d+)\.</b>\s*(.*?)</p>',otd,re.S); return f'<div class="otd1"><h2>On this day in</h2><strong>{m.group(1)}</strong><p>{m.group(2)}</p></div>'
def calhtml():
    o=''
    for d,t in re.findall(r'<div class="cd">(.*?)</div><div>(.*?)</div></div>',cal,re.S):
        k=re.match(r'([A-Z][a-z]{2}) (\d+)$',d); o+=f'<div class="dt"><div class="dn">{f"<b>{k.group(2)}</b><span>{k.group(1)}</span>" if k else "<b>?</b><span>Sun</span>"}</div><div>{"".join(f"<p>{q[0].upper()+q[1:]}</p>" for q in (t.split(" &middot; ") if k else ["<b>Sunday&rsquo;s question.</b> "+t]))}</div></div>'
    return o
def band():
    o=NT['observation']; rows=seq('North Tonawanda'); nm,q,hi,lo=rows[0]; hr=html.escape(json.dumps([[h['start'],h['temp'],h['short']] for h in NT['hourly']]))
    line=f'Tonight {deg(lo)}. {rows[1][0]} {deg(rows[1][2])}, {words(rows[1][1])}.' if hi is None else f'High {deg(hi)}, low {deg(lo)}. {rows[1][0]} {deg(rows[1][2])}, {words(rows[1][1])}.'
    return f'<div class="band" data-hr="{hr}"><a href="#weather" class="ob" data-st="KIAG" data-t="{o["time"]}"><strong>{deg(o["temp_f"])}</strong><div><span>{o["text"].lower()}</span><em>{clock(o["time"])}</em></div></a><a href="#weather" data-to="sky" class="mo">{moon}<small>{lit.split(",")[0]}</small></a><p>{line}</p></div>'
stale=dt.datetime.fromisoformat(FC['fetched_utc'].replace('Z','+00:00') if 'fetched_utc' in FC else NT['observation']['time']).astimezone(__import__('zoneinfo').ZoneInfo('America/New_York')).hour>=12
notes=''.join(l for l in re.findall(r'<div class="line">.*?</div>',week,re.S) if not (stale and 'this morning' in l))
TN=re.findall(r'<div class="n">(.*?)</div><div class="t">(.*?)<sup>&deg;</sup></div><div class="d">(.*?)</div></div>',around,re.S); T5={a:(b,c) for a,b,c in TN}
ontario=f'<div class="line"><span class="lbl t">Lake Ontario</span> {T5["Lake Ontario"][0]}&deg; off Rochester.</div>'
dawn='<div class="line"><span class="lbl t">Dawn</span> '+', '.join(f'{T5[t][0]} in {t}' for t in ('North Tonawanda','Dunkirk','Scottsville'))+'.</div>'
lake=re.sub(r'font-size="([\d.]+)"',lambda m:f'font-size="{max(10,float(m.group(1))*1.08):.1f}"' if float(m.group(1))<11 else m.group(0),lake)
END='<span class="endb" aria-hidden="true"></span>'
def end(s):
    k=s.rindex('</p>'); return s[:k]+'&nbsp;'+END+s[k:]
def news(s): return '\n'.join(end(w) if 'class="wire lead"' in w else w for w in wires(s))
def first(p):
    """First sentence; not fooled by "U.S.", "Aug. 2" or "St."."""
    for m in re.finditer(r'[.!?](?:&rdquo;|&rsquo;|</b>)*(?=\s|$)',p):
        if not re.search(r'(?:\b[A-Z]|\.[A-Z]|\b(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|St|Mr|Mrs|Ms|Dr|Gov|Sen|Rep|Jr|Sr|vs|No))\.$',p[:m.end()]) and p[:m.end()].count('&ldquo;')<=p[:m.end()].count('&rdquo;'): return p[:m.end()]
    return p
fw=wires(fam); fp=re.findall(r'<p[^>]*>(.*?)</p>',fw[0],re.S)
famhtml=f'<article class="fam1"><h2>{h3(fw[0])}</h2>'+''.join(f'<p>{t}</p>' for t in fp[:2])+'<div class="rest" hidden>'+''.join(f'<p>{t}{"&nbsp;"+END if t is fp[-1] else ""}</p>' for t in fp[2:])+'</div><button type="button" class="more">Read the rest</button></article>'
cal=cal.replace('your resolutions, in print','your resolutions, in print. <a href="https://tally.so/r/rjxDpl">Send yours</a>').replace('>tally.so/r/rjxDpl</a>','>Answer</a>')
def head(t,sub): return f'<header class="top"><img class="tm" src="/assets/bee-gold.webp" alt=""><div><h1>{t}</h1><p>{sub}</p></div></header>'
others=[h3(w) for w in wires(nat)[1:]]+[h3(w) for w in wires(home)]
css=open('tools/app_preview.css').read()
crest='<img class="crest" src="/assets/bee-gold.webp" alt="The Bentham bee, wings spread across a gold letter B">'
ic={'today':'<span class="beeb"></span>',
'news':'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h19v18.5a2.5 2.5 0 0 0 2.5 2.5H6.500A2.500 2.500 0 0 1 4 24.500z"/><path d="M23 11h5v13.500a2.500 2.500 0 0 1-5 0"/><path d="M8 11h11" stroke-width="3"/><path d="M8 16h4.500M15 16h4M8 19.500h4.500M15 19.500h4M8 23h4.500M15 23h4" stroke-width="1.400"/></svg>',
'weather':'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 9v20M11 29h10"/><path d="M4 9h22"/><path d="M28.500 9l-6-4v8z" fill="currentColor"/><path d="M4 5.500v7l3.500-3.500z" fill="currentColor"/><circle cx="16" cy="18" r="4.500" fill="none"/><path d="M16 5V3"/></svg>',
'margo':'<img src="/assets/margo.jpg" alt="">'}
def tab(k,t): return f'<a href="#{k}" data-tab="{k}">{ic[k]}<span>{t}</span></a>'
out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow"><title>The Bentham Bulletin · app layout preview</title>
<link rel="stylesheet" href="/assets/style.css"><link rel="icon" href="/assets/favicon.svg?v=2"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<meta name="theme-color" content="#14213d"><style>{css}</style></head><body class="app">
<main class="page">
<section class="tab" id="t-today">
<div class="flag">{crest}<h1 class="name"><i>The</i> Bentham Bulletin</h1><div class="folio"><span>No. {no}</span><span>{date}</span></div></div>
{band()}
<div class="alert livealert" hidden></div>
<figure class="cover"><img src="{plate.group(1)}" alt="{plate.group(2)}"><figcaption>{cap}</figcaption></figure>
{famhtml}
{pollhtml}
<h2 class="hd">In the news</h2>
<ul class="also"><li class="first"><a href="#news"><span>{h3(lead).replace("Update: ","")}</span><small>{first(lp[0])}</small></a></li>{''.join(f'<li><a href="#news" data-to="{o}"><span>{o.replace("Update: ","")}</span></a></li>' for o in (h3(wires(home)[0]),h3(wires(nat)[1])))}<li><a href="#news" data-to="grid"><span>{h3(wires(grid)[0])}</span></a></li></ul>
<h2 class="hd">Coming up</h2>{calhtml()}
<div class="foot"><p><a href="https://tally.so/r/rjxDpl">Send something</a> <a href="https://tally.so/r/obWNYP">Log a migraine</a> <a href="/album/">Family Album</a> <a href="/archive/">Past papers</a> <a href="/{Y}/{M}/{DD}/">One long page</a> <button type="button" id="big">Bigger print</button></p></div>
</section>
<section class="tab" id="t-news">{leadhero()}
<h2 class="hd" id="nat">Around the country</h2>{stories(wires(nat)[1:])}
<h2 class="hd" id="home">Close to home</h2>{stories(wires(home))}
<h2 class="hd" id="grid">Football and the rest</h2>{stories(wires(grid))}
<h2 class="hd" id="marq">The Marquee</h2>{stories(wires(marq))}
{ledhtml()}{otdhtml()}<p class="src">{colo}</p></section>
<section class="tab" id="t-weather">{hero()}
<h2 class="hd">The next 24 hours</h2><p class="key">North Tonawanda</p>{hours()}
<h2 class="hd" id="week">The week</h2>{weekhtml()}{notes}
<h2 class="hd" id="radar">Radar</h2>{radar}
<div class="moonp" id="sky">{moon}<h2>The moon is {lit}</h2><p>{note}</p><p class="nx">{nxt}</p></div>
{arc}<p class="key day">{suncells[1][1]} of daylight, {suncells[1][2].replace("+","").replace("&minus;","").replace("sec","seconds").replace("min","minutes")} {"less" if "&minus;" in suncells[1][2] or "-" in suncells[1][2] else "more"} than yesterday.</p>
<h2 class="hd">Snow so far</h2>{snowbars()}
<h2 class="hd" id="lake">Lake Erie</h2>{lake}{ontario}
<h2 class="hd">For the record</h2>{rec}{dawn}</section>
<section class="tab" id="t-margo"><header class="mhead"><img src="/assets/margo-cut.webp" width="720" height="720" alt="Margo Bentham, in ink: gray bun with a pencil through it, cat-eye glasses, cigarette"><h1>Margo</h1></header>
<div class="letter"><p>{askline}</p></div>
<div data-form="https://tally.so/embed/EqxJpo?{EMB}"><a class="askbtn btn" href="https://tally.so/r/EqxJpo">Ask me something</a><div class="slot"></div></div>
<div class="callout"><h2>{who},</h2>{callhtml}</div>
<h2 class="hd">I remember everything</h2><ul class="rec">{''.join(f'<li><b>{a}</b><p>{t}</p></li>' for a,t in RECORD)}</ul>
<h2 class="hd">Your stars</h2>{stars}
<h2 class="hd">One for the road</h2>{q}</section>
</main>
<nav class="bar" aria-label="Sections">{tab('today','Today')}{tab('news','News')}{tab('weather','Weather')}{tab('margo','Margo')}</nav>
<script>(function(){{var T=['today','news','weather','margo'],R=document.documentElement;R.classList.add('js');
function plain(s){{var d=document.createElement('i');d.innerHTML=s;return d.textContent}}
function show(k,to){{if(T.indexOf(k)<0)k='today';T.forEach(function(t){{document.getElementById('t-'+t).hidden=t!==k;var a=document.querySelector('.bar [data-tab='+t+']');if(t===k)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}});
 var el=null;if(to){{el=document.getElementById(to);if(!el)[].forEach.call(document.querySelectorAll('#t-'+k+' h3'),function(h){{if(h.innerHTML===to||h.textContent===to||h.getAttribute('data-h')===to||h.getAttribute('data-h')===plain(to))el=h}})}}
 if(el)el.scrollIntoView();else scrollTo(0,0);if(window.bbTick)bbTick();[].forEach.call(document.querySelectorAll('.tap'),function(t){{if(t.load)t.load()}})}}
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
  if(ok){{o.querySelector('strong').innerHTML=Math.round(v*9/5+32)+'&deg;';o.querySelector('span').textContent=(p.textDescription||'').toLowerCase();if(em)em.textContent='as of '+ck(t);return}}
  if(s!=='KIAG'||Date.now()-Date.parse(o.getAttribute('data-t'))<6e6)return;var H=JSON.parse(o.closest('[data-hr]').getAttribute('data-hr')),h=H.filter(function(q){{var d=Date.now()-Date.parse(q[0]);return d>=0&&d<36e5}})[0];
  if(h){{o.querySelector('strong').innerHTML=h[1]+'&deg;';o.querySelector('span').textContent=h[2].toLowerCase();em.textContent='forecast for this hour'}}}});mood()}})}})}}
function mood(){{var h=document.querySelector('.wxhero'),o=h.querySelector('.pane:not([hidden])'),w=o.querySelector('span').textContent,p=new Intl.DateTimeFormat('en-GB',{{timeZone:'America/New_York',hour:'2-digit',minute:'2-digit',hour12:false}}).format(new Date()).split(':'),m=(p[0]%24)*60+ +p[1];
 h.classList.toggle('isnight',m<+h.getAttribute('data-rise')||m>+h.getAttribute('data-set'));h.classList.toggle('gray',/cloud|overcast|fog|rain|snow|drizzle|mist/.test(w)&&!/partly|few|mostly clear/.test(w))}}mood();window.mood2=mood;live();setInterval(live,6e5);
function me(n){{try{{if(n!==undefined){{if(n)localStorage.setItem('bb-me',n);else localStorage.removeItem('bb-me')}}return localStorage.getItem('bb-me')||me.v||''}}catch(e){{if(n!==undefined)me.v=n;return me.v||''}}}}
[].forEach.call(document.querySelectorAll('.tap'),function(B){{var pid=B.getAttribute('data-id'),box=B.getAttribute('data-box'),id='bb-vote-'+pid,known={{}},err='',busy=0,seed=JSON.parse(B.getAttribute('data-seed')),wait=JSON.parse(B.getAttribute('data-wait')),W=B.querySelector('.who'),S=B.querySelector('.st8'),mem=null,pend=null;
 function saved(v){{try{{if(v!==undefined)localStorage.setItem(id,JSON.stringify(v));return JSON.parse(localStorage.getItem(id))}}catch(e){{if(v!==undefined)mem=v;return mem}}}}
 function list(a){{return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1]}}
 function draw(){{var m=me(),v=saved(),all={{}},k;for(k in seed)if(known[k])all[k]=seed[k];if(v&&v.n===m)all[v.n]=v.k;var mine=m&&all[m],names=Object.keys(all).sort(),n=names.length;B.classList.toggle('done',!!mine);
  [].forEach.call(B.querySelectorAll('.pv'),function(o){{var q=o.getAttribute('data-k'),who=names.filter(function(z){{return all[z]===q}});o.setAttribute('aria-pressed',mine===q);o.classList.toggle('pend',!mine&&pend===q);
   o.querySelector('.fill').style.width=mine&&n?who.length/n*100+'%':'0';o.querySelector('em').textContent=mine?list((who.indexOf(m)<0?[]:['You']).concat(who.filter(function(z){{return z!==m}}))):'';o.querySelector('strong').textContent=mine&&who.length?who.length:''}});
  if(mine){{var w=wait.filter(function(z){{return!all[z]}});S.innerHTML=(w.length?'Still waiting on '+list(w)+'.<br>':'')+'You&rsquo;re '+m+'. Tap another answer to change it. <button type="button" class="notme">Not '+m+'?</button>'}}else S.textContent=err?'':m?'Voting as '+m+'. One tap and you’re done.':'';if(err)S.insertAdjacentHTML('afterbegin','<b>'+err+'</b> ')}}
 B.redraw=draw;
 [].forEach.call(B.querySelectorAll('[data-n]'),function(o){{known[o.getAttribute('data-n')]=1}});
 function take(r){{return r.json().then(function(j){{if(!r.ok||!j[pid])throw 0;seed=j[pid]}})}}
 function load(){{if(busy||document.hidden||!B.offsetParent)return;fetch(box+'/votes?ids='+pid,{{cache:'no-store'}}).then(take).then(function(){{if(!busy)draw()}}).catch(function(){{}})}}
 function vote(k){{var was=saved(),n=me();saved({{n:n,k:k}});pend=null;W.hidden=true;err='';busy++;draw();
  fetch(box+'/vote',{{method:'POST',body:JSON.stringify({{id:pid,name:n,pick:k}})}}).then(take).catch(function(){{saved(was);err='That one didn\u2019t go through. Tap it again.'}}).then(function(){{busy--;draw()}})}}
 B.load=load;setInterval(load,20000);document.addEventListener('visibilitychange',load);
 B.addEventListener('click',function(e){{var o=e.target.closest('.pv'),n=e.target.closest('[data-n]');if(o){{var k=o.getAttribute('data-k');if(me())vote(k);else{{pend=k;W.hidden=false;draw();W.scrollIntoView({{block:'nearest',behavior:'smooth'}})}}}}
  else if(n){{me(n.getAttribute('data-n'));if(pend)vote(pend);else W.hidden=true;[].forEach.call(document.querySelectorAll('.tap'),function(t){{t.redraw()}})}}
  else if(e.target.closest('.notme')){{me('');pend=null;W.hidden=false;[].forEach.call(document.querySelectorAll('.tap'),function(t){{t.redraw()}})}}}});draw();load()}});
addEventListener('popstate',function(){{show(location.hash.slice(1))}});show(location.hash.slice(1));
var g=document.getElementById('big');function sb(o){{R.classList.toggle('big',o);g.textContent=o?'Normal print':'Bigger print';try{{localStorage.setItem('bb-big',o?'1':'0')}}catch(e){{}}}}try{{sb(localStorage.getItem('bb-big')==='1')}}catch(e){{}}g.onclick=function(){{sb(!R.classList.contains('big'))}}}})();</script>
<script>{js}</script></body></html>'''
os.makedirs('preview/app',exist_ok=True); open('preview/app/index.html','w').write(out); print('ok',len(out))
