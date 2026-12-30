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
nxt=re.search(r'Next new moon[^,]*, next full one [A-Z][a-z]+\.? \d+\.',note).group(0); note=note.replace(nxt,'').strip()
suncells=re.findall(r'<div class="wxc"><div class="k">(Sunrise|Daylight)</div><div class="v">(.*?)</div><div class="s">(.*?)</div></div>',sky)
arc=sky[sky.index('<svg class="sunarc"'):sky.index('<p class="skynote">')]
night=f'<div class="night">{moon}<div><h3>The moon is {lit}</h3><p>{note}</p><p class="nx">{nxt}</p></div></div>'
strip2=f'<a class="moonrow" href="#weather" data-to="sky">{moon}<div><b>Tonight&rsquo;s moon</b><span>{lit}. New one {re.search(r"new moon ([A-Z][a-z]+[.]? [0-9]+)",nxt).group(1).replace(" ","&nbsp;")}.</span></div></a>'
no=re.search(r'No\. (\d+)',src).group(1); date=re.sub(r'\s*&middot;\s*',', ',between('<div class="dateline">','</div>'),count=1).replace(' &middot; ',', ')
tiles=re.findall(r'<div class="v">(.*?)</div><div class="k">(.*?)</div>',between('<div class="tiles">','<div class="plate-wrap">'))
plate=re.search(r'<img src="([^"]*plate[^"]*)" alt="([^"]*)"',src); cap=between('<div class="plate-sub">','</div>')
# poll
res=re.findall(r'<p style="font-size:\.9rem[^>]*>(.*?)</p>',poll,re.S); ques=re.search(r'font-size:1\.15rem[^>]*>(.*?)</p>',poll,re.S).group(1)
opts=re.findall(r'<b>([A-D])</b> &nbsp;(.*?)(?=<br>|</p>)',poll,re.S)
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pollhtml=f'<div class="ballot2" data-form="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><h3>{ques}</h3>'+''.join(f'<a class="opt" data-pick="{k}" href="https://tally.so/r/gbGYaN?poll={D}&amp;pick={k}"><b>{k}</b><span>{t}</span></a>' for k,t in opts)+f'<div class="slot"></div><div class="yest"><i>{res[1]}</i></div></div>'
# weather
wl=re.search(r'<p class="wlede">(.*?)</p>',wx,re.S).group(1); body,rest=wl.split('Tommy,',1); call='Tommy,'+rest.split('<br>')[0]
cq=re.split(r'\s*<a href="[^"]*pick=A">',call)[0].rstrip(' :')+'. Pick one.'; cq=cq.replace('Vikings on Sunday. Pick one.','The Vikings come Sunday. What do you want?')
copts=re.findall(r'<a href="[^"]*pick=([ABC])">[ABC]\) (.*?)</a>',call)
callhtml=f'<p>{cq}</p><div data-form="https://tally.so/embed/gbGYaN?poll=callout-{D}&amp;{EMB}">'+''.join(f'<a class="opt" data-pick="{k}" href="https://tally.so/r/gbGYaN?poll=callout-{D}&amp;pick={k}"><b>{k}</b><span>{t[0].upper()+t[1:]}</span></a>' for k,t in copts)+'<div class="slot"></div></div>'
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
js=js.replace("if(!s._drawn&&pl.getTotalLength)","if(!s._drawn&&pl.getTotalLength&&pl.getBoundingClientRect().width)").replace("'#f8eedb'","'#f4f1e8'").replace("tick();obs()","window.bbTick=tick;tick();obs()")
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
def nowrows():
    r=''
    for t in ('North Tonawanda','Dunkirk','Scottsville'):
        o=TW[t]['observation']; hr=html.escape(json.dumps([[h['start'],h['temp'],h['short']] for h in NT['hourly']])) if t=='North Tonawanda' else '[]'
        r+=f'<div class="nr now" data-hr="{hr}"><div class="ob" data-st="{ST[t]}" data-t="{o["time"]}"><div><b>{t}</b><span>{o["text"].lower()}</span><em>{clock(o["time"])}</em></div><strong>{deg(o["temp_f"])}</strong></div></div>'
    return f'<h2 class="sr">Right now</h2><div class="nows">{r}</div>'
def weekhtml():
    tabs='';blocks=''
    for n,t in enumerate(('North Tonawanda','Dunkirk','Scottsville')):
        P=[q for q in TW[t]['periods'] if q['name']!='Overnight']; rows=[]; k=0
        while k<len(P) and len(rows)<6:
            q=P[k]; nt=not q.get('day','ight' not in q['name'])
            if nt: rows.append((q['name'],q,None,q['temp'])); k+=1
            else: lo=P[k+1]['temp'] if k+1<len(P) else None; rows.append((q['name'],q,q['temp'],lo)); k+=2
        h=''
        for name,q,hi,lo in rows:
            w=words(q)
            h+=f'<div class="dr"><b>{name.replace("New Year&#39;s","New Year&rsquo;s").replace("\'","&rsquo;")}</b>{icon(q["short"])}<span>{w}</span><strong>{deg(hi) if hi is not None else ""}</strong><i>{deg(lo) if lo is not None else ""}</i></div>'
        tabs+=f'<button type="button" data-town="{n}" aria-pressed="{"true" if n==0 else "false"}">{t}</button>'
        blocks+=f'<div class="wk" data-town="{n}"{"" if n==0 else " hidden"}>{h}</div>'
    return f'<div class="twn" role="group" aria-label="Pick a town">{tabs}</div><div class="dr dh"><b></b><u></u><span></span><strong>High</strong><i>Low</i></div>{blocks}'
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
def first(p): return re.match(r'.*?(?<!\b[A-Z])(?<!\.[A-Z])[.!?](?=\s|$)',p,re.S).group(0)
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
{now('t',False)}
{strip2}
<div class="alert livealert" hidden></div>
<figure class="cover"><img src="{plate.group(1)}" alt="{plate.group(2)}"><figcaption>{cap}</figcaption></figure>
{famhtml}
{pollhtml}
<h2 class="hd">In the news</h2>
<ul class="also"><li class="first"><a href="#news"><span>{h3(lead)}</span><small>{first(lp[0])}</small></a></li>{''.join(f'<li><a href="#news" data-to="{o}"><span>{o.replace("Update: ","")}</span></a></li>' for o in (h3(wires(home)[0]),h3(wires(nat)[1])))}<li><a href="#news" data-to="grid"><span>{h3(wires(grid)[0])}</span></a></li></ul>
<h2 class="hd">Coming up</h2>{cal}
<div class="foot"><p><a href="https://tally.so/r/rjxDpl">Send something</a> <a href="https://tally.so/r/obWNYP">Log a migraine</a> <a href="/album/">Family Album</a> <a href="/archive/">Past papers</a> <a href="/{Y}/{M}/{DD}/">One long page</a> <button type="button" id="big">Bigger print</button></p></div>
</section>
<section class="tab" id="t-news">{head('The News',date)}
<nav class="jump"><a href="#news" data-to="nat">Nation</a><a href="#news" data-to="home">Local</a><a href="#news" data-to="marq">Marquee</a><a href="#news" data-to="grid">Football</a></nav>
<div id="nat">{news(nat)}</div><h2 class="hd" id="home">Local news</h2>{news(home)}
<h2 class="hd" id="marq">The Marquee</h2>{news(marq)}<h2 class="hd" id="grid">The Gridiron</h2>{news(grid)}
<h2 class="hd">The Ledger</h2>{led}<h2 class="hd">On this day</h2>{end(otd)}<p class="src">{colo}</p></section>
<section class="tab" id="t-weather">{head('The Weather','Margo Bentham, lead meteorologist')}
<nav class="jump"><a href="#weather" data-to="week">Week</a><a href="#weather" data-to="radar">Radar</a><a href="#weather" data-to="lake">Lakes</a><a href="#weather" data-to="sky">Moon</a></nav>
{nowrows()}<p class="wlede">{body.strip()}</p>
<h2 class="hd">The next 24 hours</h2>{curve}{cells24()}
<h2 class="hd" id="week">The week</h2>{weekhtml()}{notes}
<h2 class="hd" id="radar">Radar</h2>{radar}
<h2 class="hd" id="lake">The lakes and the snow</h2>{lake}{ontario}{snow}
<h2 class="hd" id="sky">The moon and stars</h2>{night}{arc}<p class="key day">{suncells[1][1]} of daylight, {suncells[1][2].replace("+","").replace("&minus;","").replace("sec","seconds").replace("min","minutes")} {"less" if "&minus;" in suncells[1][2] or "-" in suncells[1][2] else "more"} than yesterday.</p>
{stars}
<h2 class="hd">For the record</h2>{rec}{dawn}</section>
<section class="tab" id="t-margo"><header class="mg"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink"><div><h1>Margo</h1><p>Editor-in-chief. Has never once been seen at the office.</p></div></header>
<div class="desk"><h2>Ask me something</h2>{re.search(r'<p>.*?</p>',ask,re.S).group(0)}<div class="askbox" data-form="https://tally.so/embed/EqxJpo?{EMB}"><a class="btn" href="https://tally.so/r/EqxJpo">Ask Margo</a><div class="slot"></div></div></div>
<div class="desk"><h2>I&rsquo;m calling you out</h2>{callhtml}</div>
<h2 class="hd">Question of the day</h2>{q}</section>
</main>
<nav class="bar" aria-label="Sections">{tab('today','Today')}{tab('news','News')}{tab('weather','Weather')}{tab('margo','Margo')}</nav>
<script>(function(){{var T=['today','news','weather','margo'],R=document.documentElement;R.classList.add('js');
function show(k,to){{if(T.indexOf(k)<0)k='today';T.forEach(function(t){{document.getElementById('t-'+t).hidden=t!==k;var a=document.querySelector('.bar [data-tab='+t+']');if(t===k)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}});
 var el=null;if(to){{el=document.getElementById(to);if(!el)[].forEach.call(document.querySelectorAll('#t-'+k+' h3'),function(h){{if(h.innerHTML===to||h.textContent===to)el=h}})}}
 if(el)el.scrollIntoView();else scrollTo(0,0);if(window.bbTick)bbTick()}}
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a){{e.preventDefault();var k=a.getAttribute('href').slice(1);if(location.hash!=='#'+k)history.pushState(null,'','#'+k);show(k,a.getAttribute('data-to'));return}}
 a=e.target.closest&&e.target.closest('[data-form] .opt,[data-form] .btn');if(a){{e.preventDefault();var b=a.closest('[data-form]'),p=a.getAttribute('data-pick');[].forEach.call(b.querySelectorAll('.opt'),function(o){{o.classList.toggle('on',o===a)}});
  b.querySelector('.slot').innerHTML='';var f=document.createElement('iframe');f.title='Form';f.src=b.getAttribute('data-form')+(p?'&pick='+p:'');f.height=p?420:460;b.querySelector('.slot').appendChild(f);if(!p)a.style.display='none'}}}});
document.addEventListener('click',function(e){{var b=e.target.closest&&e.target.closest('.twn button');if(b)town(b.getAttribute('data-town'),1)}});
function town(n,s){{[].forEach.call(document.querySelectorAll('.twn button'),function(b){{b.setAttribute('aria-pressed',b.getAttribute('data-town')===n)}});[].forEach.call(document.querySelectorAll('.wk'),function(w){{w.hidden=w.getAttribute('data-town')!==n}});if(s)try{{localStorage.setItem('bb-town',n)}}catch(e){{}}}}
try{{var tn=localStorage.getItem('bb-town');if(/^[012]$/.test(tn))town(tn)}}catch(e){{}}
document.addEventListener('click',function(e){{if(e.target.className==='more'){{e.target.previousElementSibling.hidden=false;e.target.remove()}}}});
function ck(t){{return new Intl.DateTimeFormat('en-US',{{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'}}).format(t).replace('AM','a.m.').replace('PM','p.m.')}}
function live(){{['KIAG','KDKK','KROC'].forEach(function(s){{fetch('https://api.weather.gov/stations/'+s+'/observations/latest',{{headers:{{Accept:'application/geo+json'}}}}).then(function(r){{return r.ok?r.json():null}}).catch(function(){{return null}}).then(function(j){{
 var p=j&&j.properties,v=p&&p.temperature&&p.temperature.value,t=p&&Date.parse(p.timestamp),ok=typeof v==='number'&&Date.now()-t<6e6;
 [].forEach.call(document.querySelectorAll('.ob[data-st='+s+']'),function(o){{var em=o.querySelector('em');
  if(ok){{o.querySelector('strong').innerHTML=Math.round(v*9/5+32)+'&deg;';o.querySelector('span').textContent=(p.textDescription||'').toLowerCase();if(em)em.textContent='as of '+ck(t);return}}
  if(s!=='KIAG'||Date.now()-Date.parse(o.getAttribute('data-t'))<6e6)return;var H=JSON.parse(o.closest('.now').getAttribute('data-hr')),h=H.filter(function(q){{var d=Date.now()-Date.parse(q[0]);return d>=0&&d<36e5}})[0];
  if(h){{o.querySelector('strong').innerHTML=h[1]+'&deg;';o.querySelector('span').textContent=h[2].toLowerCase();em.textContent='forecast for this hour'}}}})}})}})}}live();setInterval(live,6e5);
addEventListener('popstate',function(){{show(location.hash.slice(1))}});show(location.hash.slice(1));
var g=document.getElementById('big');function sb(o){{R.classList.toggle('big',o);g.textContent=o?'Normal print':'Bigger print';try{{localStorage.setItem('bb-big',o?'1':'0')}}catch(e){{}}}}try{{sb(localStorage.getItem('bb-big')==='1')}}catch(e){{}}g.onclick=function(){{sb(!R.classList.contains('big'))}}}})();</script>
<script>{js}</script></body></html>'''
os.makedirs('preview/app',exist_ok=True); open('preview/app/index.html','w').write(out); print('ok',len(out))
