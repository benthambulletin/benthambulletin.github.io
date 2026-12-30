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
no=re.search(r'No\. (\d+)',src).group(1); date=re.sub(r'\s*&middot;\s*',', ',between('<div class="dateline">','</div>'),count=1).replace(' &middot; ',', ')
tiles=re.findall(r'<div class="v">(.*?)</div><div class="k">(.*?)</div>',between('<div class="tiles">','<div class="plate-wrap">'))
plate=re.search(r'<img src="([^"]*plate[^"]*)" alt="([^"]*)"',src); cap=between('<div class="plate-sub">','</div>')
# poll
res=re.findall(r'<p style="font-size:\.9rem[^>]*>(.*?)</p>',poll,re.S); ques=re.search(r'font-size:1\.15rem[^>]*>(.*?)</p>',poll,re.S).group(1)
opts=re.findall(r'<b>([A-D])</b> &nbsp;(.*?)(?=<br>|</p>)',poll,re.S)
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pollhtml=f'<div class="ballot2" data-form="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><h3>{ques}</h3>'+''.join(f'<a class="opt" data-pick="{k}" href="https://tally.so/r/gbGYaN?poll={D}&amp;pick={k}"><b>{k}</b><span>{t}</span></a>' for k,t in opts)+f'<div class="slot"></div><div class="yest"><b>Yesterday:</b> {res[0]}<br><i>{res[1]}</i></div></div>'
# weather
wl=re.search(r'<p class="wlede">(.*?)</p>',wx,re.S).group(1); body,rest=wl.split('Tommy,',1); call='Tommy,'+rest.split('<br>')[0]
cq=re.split(r'\s*<a href="[^"]*pick=A">',call)[0].rstrip(' :')+'. Pick one.'; cq=cq.replace('Vikings on Sunday. Pick one.','The Vikings come Sunday. What do you want?')
copts=re.findall(r'<a href="[^"]*pick=([ABC])">[ABC]\) (.*?)</a>',call)
callhtml=f'<p>{cq}</p><div data-form="https://tally.so/embed/gbGYaN?poll=callout-{D}&amp;{EMB}">'+''.join(f'<a class="opt" data-pick="{k}" href="https://tally.so/r/gbGYaN?poll=callout-{D}&amp;pick={k}"><b>{k}</b><span>{t[0].upper()+t[1:]}</span></a>' for k,t in copts)+'<div class="slot"></div></div>'
nowline=re.search(r'<div class="nowline".*?</div>',wx,re.S).group(0)
cells=re.search(r'<div class="wxrow">.*?</div>\n</div>',wx,re.S).group(0)
curve=wx[wx.index('<svg viewBox="0 0 340 150"'):wx.index('</svg>',wx.index('<svg viewBox="0 0 340 150"'))+6]
rec=re.search(r'<div class="line"><span class="lbl t">Records</span>.*?</div>',wx,re.S).group(0)
i=wx.index('<div class="strip5">'); j=wx.index('<div class="touch-head"',i); week=wx[i:j]; strip=week[:week.index('<div class="line">')]
around=wx[wx.index('<div class="towns">'):wx.index('<div class="radar">')]; radar=wx[wx.index('<div class="radar">'):wx.index('</script>')+9]
lake=wx[wx.index('<svg viewBox="0 0 380 412"'):wx.index('<div class="line" style="margin-top:.4rem">')]; snow=wx[wx.index('<div class="line" style="margin-top:.4rem">'):]
lead=re.search(r'<div class="wire lead">.*?</div></div>',nat,re.S).group(0); lp=re.findall(r'<p>(.*?)</p>',lead,re.S)
colo=between('<div class="colo"><div class="s">','</div>'); js=re.search(r"<script>(\(function\(\)\{\nvar D=.*?)</script>",src,re.S).group(1)
js=js.replace("if(!s._drawn&&pl.getTotalLength)","if(!s._drawn&&pl.getTotalLength&&pl.getBoundingClientRect().width)").replace("'#f8eedb'","'#f4f1e8'").replace("tick();obs()","window.bbTick=tick;tick();obs()")
curve=curve.replace('#6b5a48','#4c5661')
ears=[f'<b>{tiles[0][0]}</b><span>{tiles[0][1]}</span>',f'<b>{tiles[2][0]}</b><span>{tiles[2][1]}</span>']
END='<span class="endb" aria-hidden="true"></span>'
def end(s):
    k=s.rindex('</p>'); return s[:k]+'&nbsp;'+END+s[k:]
def news(s): return '\n'.join(end(w) if 'class="wire lead"' in w else w for w in wires(s))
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
<div class="flag"><div class="ears"><div class="ear">{ears[0]}</div>{crest}<div class="ear">{ears[1]}</div></div>
<h1 class="name"><i>The</i> Bentham Bulletin</h1><div class="folio"><span>No. {no}</span><span>{date}</span></div></div>
<figure class="cover"><img src="{plate.group(1)}" alt="{plate.group(2)}"><figcaption>{cap}</figcaption></figure>
<div class="alert livealert" hidden></div>
<h2 class="hd">The family</h2>
{end(wires(fam)[0])}
{pollhtml}
{wires(fam)[1]}
<h2 class="hd">The news</h2>
<div class="wire lead"><div><h3>{h3(lead)}</h3><p>{lp[0]}</p><p><a class="go" href="#news">Read the whole story</a></p></div></div>
<ul class="also">{''.join(f'<li><a href="#news" data-to="{o}">{o}</a></li>' for o in others)}<li><a href="#news" data-to="grid">Bills, Jets, Sabres and the Sunday Tax</a></li></ul>
<h2 class="hd">The weather</h2>
{strip}
<p class="wlede">{body.strip()}</p><p><a class="go" href="#weather">Radar, the lake, snow totals and the sky</a></p>
<h2 class="hd">Coming up</h2>{cal}
<div class="foot"><div class="sig">&mdash; Margo</div><p><a href="https://tally.so/r/rjxDpl">Send something to the paper</a><br><a href="https://tally.so/r/obWNYP">Log a migraine</a><br><a href="/{Y}/{M}/{DD}/">Read it all on one page</a><br><a href="/album/">The Family Album</a> and <a href="/archive/">past papers</a></p><button type="button" id="big">Bigger print</button></div>
</section>
<section class="tab" id="t-news">{head('The News',date)}
<nav class="jump"><a href="#news" data-to="nat">Nation</a><a href="#news" data-to="home">Home</a><a href="#news" data-to="marq">Marquee</a><a href="#news" data-to="grid">Football</a></nav>
<div id="nat">{news(nat)}</div><h2 class="hd" id="home">The Home Wire</h2>{news(home)}
<h2 class="hd" id="marq">The Marquee</h2>{news(marq)}<h2 class="hd" id="grid">The Gridiron</h2>{news(grid)}
<h2 class="hd">The Ledger</h2>{led}<h2 class="hd">On this day</h2>{end(otd)}<p class="src">{colo}</p></section>
<section class="tab" id="t-weather">{head('The Weather','Margo Bentham, lead meteorologist')}
{nowline}<p class="wlede">{body.strip()}</p>{cells}{curve}
<h2 class="hd">Radar</h2>{radar}
<h2 class="hd">This week</h2>{week}
<h2 class="hd">Around us at dawn</h2>{around}
<h2 class="hd">The lake</h2>{lake}
<h2 class="hd">Snow and records</h2>{snow}{rec}
<h2 class="hd">The sky</h2>{sky}</section>
<section class="tab" id="t-margo"><header class="mg"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink"><div><h1>Margo</h1><p>Editor-in-chief. Has never once been seen at the office.</p></div></header>
<div class="desk"><h2>Ask me something</h2>{re.search(r'<p>.*?</p>',ask,re.S).group(0)}<div class="askbox" data-form="https://tally.so/embed/EqxJpo?{EMB}"><a class="btn" href="https://tally.so/r/EqxJpo">Ask Margo</a><div class="slot"></div></div></div>
<div class="desk"><h2>I&rsquo;m calling you out</h2>{callhtml}</div>
<h2 class="hd">The stars, for fun</h2>{stars}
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
addEventListener('popstate',function(){{show(location.hash.slice(1))}});show(location.hash.slice(1));
var g=document.getElementById('big');function sb(o){{R.classList.toggle('big',o);g.textContent=o?'Normal print':'Bigger print';try{{localStorage.setItem('bb-big',o?'1':'0')}}catch(e){{}}}}try{{sb(localStorage.getItem('bb-big')==='1')}}catch(e){{}}g.onclick=function(){{sb(!R.classList.contains('big'))}}}})();</script>
<script>{js}</script></body></html>'''
os.makedirs('preview/app',exist_ok=True); open('preview/app/index.html','w').write(out); print('ok',len(out))
