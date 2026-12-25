"""The storm at a glance (Garret, Dec 23: "extremely clear about the weather. The timeline, where the accumulation is").
From data/storm.json, NWS forecast grids: forecast snow by six-hour block for each town. The cells update on the
reader's phone (storm() in site.py LIVE_JS) straight from the NWS, so the table stays current all day.
  from storm_box import storm_table, text_image
  storm_table(storm, start_iso, blocks)      -> html
  text_image(storm, ..., facts, out_jpg)     -> square picture of the same table for the family text
"""
from datetime import datetime, timedelta, timezone
import re
NY = timezone(timedelta(hours=-5))
ORDER = ["North Tonawanda", "Buffalo", "Orchard Park", "Dunkirk", "Scottsville"]

def _t(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))
def _dur(s):
    m = re.match(r'P(?:(\d+)D)?(?:T(?:(\d+)H)?)?', s)
    return timedelta(days=int(m.group(1) or 0), hours=int(m.group(2) or 0))
def blocks(start_iso, n):
    a = _t(start_iso); return [(a + timedelta(hours=6*i), a + timedelta(hours=6*(i+1))) for i in range(n)]
def amount(vals, a, b):
    """inches inside a block, sharing an NWS period out evenly if it straddles the edge"""
    tot = 0.0
    for vt, mm in vals:
        s, d = vt.split('/'); s = _t(s); L = _dur(d); e = s + L
        ov = (min(e, b) - max(s, a)).total_seconds()
        if ov > 0 and mm: tot += mm * ov / L.total_seconds()
    return tot / 25.4
def show(x):
    if x < 0.05: return '0'
    if x < 0.75: return '&lt;1'
    return str(int(x + 0.5))
def shade(x):
    return '#ffffff' if x < .05 else '#e3eef6' if x < .75 else '#bcd7ea' if x < 1.5 else '#7fb0d2' if x < 3.5 else '#2f6f9f'
def ink(x): return '#ffffff' if x >= 3.5 else '#1c2128'
def _h(d):
    d = d.astimezone(NY); return f"{(d.hour % 12) or 12} {'a.m.' if d.hour < 12 else 'p.m.'}"
def _day(d): return d.astimezone(NY).strftime('%a')
def stamp(st):
    t = max(_t(v['updated']) for v in st['places'].values()).astimezone(NY)
    return f"{(t.hour % 12) or 12}:{t.minute:02d} {'a.m.' if t.hour < 12 else 'p.m.'} {t.strftime('%A')}"

def table(st, start_iso, n, scale=1.0):
    B = blocks(start_iso, n); f = lambda r: f'{r*scale:.3f}rem'
    th = f'font-family:Archivo,Arial,sans-serif;font-size:{f(.56)};font-weight:800;line-height:1.3;padding:{f(.25)} 0;text-align:center;vertical-align:bottom;color:#4c5661'
    out = f'<table class="stormtab" style="width:100%;border-collapse:separate;border-spacing:2px;table-layout:fixed;margin:{f(.5)} 0 {f(.3)}"><tr><th style="{th};text-align:left;width:27%">Inches of snow</th>'
    for a, b in B: out += f'<th style="{th}">{_day(a)}<br>{ {19:'night',1:'overnight',7:'morning',13:'afternoon'}.get(a.astimezone(NY).hour,'') }<br>{(a.astimezone(NY).hour%12) or 12} to {(b.astimezone(NY).hour%12) or 12}</th>'
    out += f'<th style="{th};color:#1c2128">Total</th></tr>'
    for p in ORDER:
        if p not in st['places']: continue
        v = st['places'][p]; A = [amount(v['snow_mm'], a, b) for a, b in B]
        out += (f'<tr data-grid="{v.get("grid","")}"><td style="font-family:Archivo,Arial,sans-serif;font-weight:800;font-size:{f(.74)};line-height:1.15;padding:{f(.35)} 0">{p}</td>')
        for (a, b), x in zip(B, A):
            out += (f'<td class="sc" data-a="{int(a.timestamp()*1000)}" data-b="{int(b.timestamp()*1000)}" data-v="{x:.2f}" style="background:{shade(x)};color:{ink(x)};text-align:center;'
                    f'font-weight:700;font-size:{f(1.02)};border:1px solid #c5ccd3;border-radius:3px;padding:{f(.35)} 0">{show(x)}</td>')
        out += f'<td class="st" style="text-align:center;font-family:\'Playfair Display\',Georgia,serif;font-weight:900;font-size:{f(1.3)};color:#8f1d2c">{show(sum(A))}"</td></tr>'
    return out + '</table>'

def storm_table(st, start_iso, n=5):
    return ('<div class="stormbox">' + table(st, start_iso, n) +
            f'<div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4"><span class="ststamp">National Weather Service forecast as of {stamp(st)}.</span> '
            'These numbers refresh on your phone all day; they&rsquo;re rounded, so rows may not add up exactly. The band is narrow: a shift of a few miles changes a town&rsquo;s number a lot.</div></div>')

def text_image(st, start_iso, n, title, facts, out_jpg, foot=(), date=''):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    fx = ''.join(f'<div style="flex:1;border-top:5px solid #8f1d2c;padding-top:10px"><div style="font:800 19px Archivo,Arial;letter-spacing:.06em;color:#1f4d3a">{k}</div><div style="font:700 31px/1.15 \'Playfair Display\',Georgia,serif;margin-top:5px">{v}</div></div>' for k, v in facts)
    ft = ''.join(f'<div style="font-size:28px;line-height:1.3;margin-top:14px"><b>{k}</b> {v}</div>' for k, v in foot)
    h = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@800&family=Lora:ital@0;1&family=Playfair+Display:wght@700;900&display=swap">
<body style="margin:0;width:1080px;height:1080px;box-sizing:border-box;padding:44px 46px;background:#f4f2ec;color:#1c2128;font-family:Lora,Georgia,serif;overflow:hidden">
<div style="font:800 21px Archivo,Arial;letter-spacing:.1em;color:#1f4d3a">THE BENTHAM BULLETIN{' &middot; '+date.upper() if date else ''}</div>
<div style="font:900 74px/1.05 'Playfair Display',Georgia,serif;margin:8px 0 26px">{title}</div>
<div style="display:flex;gap:24px;margin-bottom:24px">{fx}</div>{table(st, start_iso, n, 2.05)}
<div style="font:italic 23px/1.4 Lora,Georgia,serif;color:#4c5661;margin-top:16px">National Weather Service forecast as of {stamp(st)}. Buffalo is on there because most of you drive through it. Rounded, so rows may not add up exactly.</div>{ft}</body>'''
    tmp = out_jpg.rsplit('.', 1)[0] + '.png'
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': 1080, 'height': 1080}); g.set_content(h); g.wait_for_timeout(900)
        over = g.evaluate('document.body.scrollHeight'); g.screenshot(path=tmp); b.close()
    assert over <= 1080, f'text image overflows: {over}'
    Image.open(tmp).convert('RGB').save(out_jpg, quality=90)
