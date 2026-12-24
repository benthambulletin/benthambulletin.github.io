"""Christmas travel at a glance: four legs (Eve there/back, Christmas there/back) from forecast.json NWS periods.
Usage: from xmas_travel import xmas_grid; xmas_grid(json.load(open('data/forecast.json')))"""
import re
def _p(periods,name):
    # once the day has begun the NWS calls it Today / This Afternoon / Tonight
    alias={'Thursday':('Today','This Morning','This Afternoon'),'Thursday Night':('Tonight','This Evening')} if __import__('datetime').datetime.now(__import__('zoneinfo').ZoneInfo('America/New_York')).day==24 else {'Christmas Day':('Today','This Morning','This Afternoon'),'Friday Night':('Tonight','This Evening')}
    for p in periods:
        if p['name']==name or p['name'] in alias.get(name,()): return p
def _gust(d):
    m=re.search(r'gusts as high as (\d+)',d); return int(m.group(1)) if m else None
def _snow(d):
    m=re.search(r'New snow accumulation of ([^.]*?) possible',d)
    if not m: return None
    s=m.group(1).replace('around one inch','about 1"').replace(' inches','"').replace('less than half an inch','under &frac12;"')
    return s
def _what(d):
    d0=d.split('.')[0]
    d0=re.sub(r'(\d+)(am|pm)',lambda m:m.group(1)+(' a.m.' if m.group(2)=='am' else ' p.m.'),d0)
    if len(d0)>90:
        t=re.findall(r'\d+ [ap]\.m\.',d0)
        d0=d0.split(', then')[0]+(', on and off until '+t[-1] if t else '')
    return d0[0].upper()+d0[1:]
def _icon(d):
    l=d.lower()
    if 'snow' in l and 'rain' in l: return '&#127783;&#10052;&#65039;'
    if 'snow' in l: return '&#10052;&#65039;'
    if 'rain' in l or 'shower' in l: return '&#127783;'
    return '&#9925;'
def _hi_snow(d):
    m=re.search(r'New snow accumulation of ([^.]*?) possible',d)
    if not m: return 0
    t=m.group(1)
    if 'less than' in t: return 0.3
    if 'around one inch' in t: return 1
    n=[int(x) for x in re.findall(r'\d+',t)]
    return max(n) if n else 0
def _call(d):
    g=_gust(d) or 0; sn=_hi_snow(d)
    if sn>=6 or g>=50: return ('Margo: leave early or wait it out','#8f1d2c')
    if sn>=2 or g>=40: return ('Margo: go slow','#a8641a')
    return ('Margo: go','#1f4d3a')
def leg(title,sub,p,hi=True,note='',force=False):
    if not p: return ''
    d=p['detail']; g=_gust(d); s=_snow(d); cv,cc=_call(d)
    if force: cv,cc=('Margo: '+force,'#8f1d2c')
    fall=re.search(r'temperatures falling to around (\d+) in the afternoon',d)
    t=f"falling to {fall.group(1)}&deg;" if fall else f"{'high' if hi else 'low'} {p['temp']}&deg;"
    extra=' &middot; '.join(x for x in [f'gusts {g}' if g else '',f'snow {s}' if s else ''] if x)
    return (f'<div style="border:1px solid var(--rule,#c5ccd3);border-radius:6px;padding:.55rem .6rem;background:var(--paper,#f4f2ec)">'
            f'<div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--teal,#1f4d3a)">{title}</div>'
            f'<div style="font-size:.72rem;font-style:italic;color:var(--soft,#4c5661)">{sub}</div>'
            f'<div style="display:flex;align-items:center;gap:.4rem;margin:.25rem 0"><span style="font-size:1.5rem;line-height:1">{_icon(d)}</span>'
            f'<span style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.25rem">{t}</span></div>'
            f'<div style="font-size:.82rem;line-height:1.3">{_what(d)}</div>'
            + (f'<div style="font-size:.78rem;font-weight:700;color:var(--red,#8f1d2c);margin-top:.2rem">{extra}</div>' if extra else '')
            + (f'<div style="font-size:.78rem;font-weight:700;margin-top:.2rem">{note}</div>' if note else '')
            + f'<div style="font-family:Archivo,Arial,sans-serif;font-size:.58rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff;background:{cc};display:inline-block;padding:.15rem .4rem;border-radius:3px;margin-top:.35rem">{cv}</div>'
            + '</div>')
def xmas_grid(f,notes=('','','',''),force=(False,)*4):
    tr=f['travel']; nt=f['towns']['North Tonawanda']['periods']
    dk=next(v for k,v in tr.items() if k.startswith('Dunkirk'))['periods']
    op=next(v for k,v in tr.items() if k.startswith('Orchard'))['periods']
    rank={'#1f4d3a':0,'#a8641a':1,'#8f1d2c':2}
    def worse(a,an,b,bn):
        if not a: return b,bn
        if not b: return a,an
        ra,rb=rank[_call(a['detail'])[1]],rank[_call(b['detail'])[1]]
        if ra!=rb: return (a,an) if ra>rb else (b,bn)
        return (a,an) if _hi_snow(a['detail'])>=_hi_snow(b['detail']) else (b,bn)
    eh,ehn=worse(_p(dk,'Thursday Night'),'Dunkirk',_p(nt,'Thursday Night'),'at home')
    ch,chn=worse(_p(op,'Friday Night'),'Orchard Park',_p(nt,'Friday Night'),'at home')
    cells=[leg('Christmas Eve &middot; going','in Dunkirk',_p(dk,'Thursday'),True,notes[0],force[0]),
           leg('Christmas Eve &middot; home','Thursday night, '+ehn,eh,False,notes[1],force[1]),
           leg('Christmas &middot; going','in Orchard Park',_p(op,'Christmas Day'),True,notes[2],force[2]),
           leg('Christmas &middot; home','Friday night, '+chn,ch,False,notes[3],force[3])]
    cells=[c for c in cells if c]
    if not cells: return ''
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:.45rem;margin:.45rem 0 .3rem">'+''.join(cells)+'</div>'
            '<div style="font-size:.72rem;font-style:italic;color:var(--soft,#4c5661)">From the National Weather Service forecast for each town; updates every morning. The trip home shows whichever end, there or here, looks worse. Margo&rsquo;s call goes by the forecast snow and wind gusts.</div>')
