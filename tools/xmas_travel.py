"""Christmas travel at a glance: four legs (Eve there/back, Christmas there/back) from forecast.json NWS periods.
Usage: from xmas_travel import xmas_grid; xmas_grid(json.load(open('data/forecast.json')))"""
import re
def _p(periods,name):
    for p in periods:
        if p['name']==name: return p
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
    return d0[0].upper()+d0[1:]
def _icon(d):
    l=d.lower()
    if 'snow' in l and 'rain' in l: return '&#127783;&#10052;&#65039;'
    if 'snow' in l: return '&#10052;&#65039;'
    if 'rain' in l or 'shower' in l: return '&#127783;'
    return '&#9925;'
def leg(title,sub,p,hi=True):
    if not p: return ''
    d=p['detail']; g=_gust(d); s=_snow(d)
    t=f"{'high' if hi else 'low'} {p['temp']}&deg;"
    extra=' &middot; '.join(x for x in [f'gusts {g}' if g else '',f'snow {s}' if s else ''] if x)
    return (f'<div style="border:1px solid var(--rule,#c5ccd3);border-radius:6px;padding:.55rem .6rem;background:var(--paper,#f4f2ec)">'
            f'<div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--teal,#1f4d3a)">{title}</div>'
            f'<div style="font-size:.72rem;font-style:italic;color:var(--soft,#4c5661)">{sub}</div>'
            f'<div style="display:flex;align-items:center;gap:.4rem;margin:.25rem 0"><span style="font-size:1.5rem;line-height:1">{_icon(d)}</span>'
            f'<span style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.25rem">{t}</span></div>'
            f'<div style="font-size:.82rem;line-height:1.3">{_what(d)}</div>'
            + (f'<div style="font-size:.78rem;font-weight:700;color:var(--red,#8f1d2c);margin-top:.2rem">{extra}</div>' if extra else '')
            + '</div>')
def xmas_grid(f):
    tr=f['travel']; nt=f['towns']['North Tonawanda']['periods']
    dk=next(v for k,v in tr.items() if k.startswith('Dunkirk'))['periods']
    op=next(v for k,v in tr.items() if k.startswith('Orchard'))['periods']
    cells=[leg('Christmas Eve &middot; going','in Dunkirk',_p(dk,'Thursday')),
           leg('Christmas Eve &middot; home','Thursday night, Dunkirk',_p(dk,'Thursday Night'),False),
           leg('Christmas &middot; going','in Orchard Park',_p(op,'Christmas Day')),
           leg('Christmas &middot; home','Friday night, Orchard Park',_p(op,'Friday Night'),False)]
    cells=[c for c in cells if c]
    if not cells: return ''
    return ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:.45rem;margin:.45rem 0 .3rem">'+''.join(cells)+'</div>'
            '<div style="font-size:.72rem;font-style:italic;color:var(--soft,#4c5661)">From the National Weather Service forecast for each town; updates every morning.</div>')
