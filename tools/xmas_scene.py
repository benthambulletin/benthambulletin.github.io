"""Christmas masthead (Garret, Dec 12: approved mock C, "Perfect").
North Tonawanda on a snowy night: canal, lift bridge, lit houses, pines, moon,
twinkling lights; a gift tag counts sleeps to Christmas. Runs Dec 1-25 editions."""
import datetime
def christmas(html, date):
    d = datetime.date.fromisoformat(date)
    if d.month != 12 or d.day > 25 or '<div class="wband">' not in html: return html
    import random, math
    random.seed(7)
    INK='#14213d'; RED='#b3122e'; PINE='#1f4d3a'; GOLD='#f2c35b'; SNOW='#f7f8f5'; PAPER='#f4f2ec'
    def pine(x,y,h):
        w=h*.62; s=f'<g>'
        for i,f in enumerate((1,.78,.56)):
            ty=y-h+i*h*.26; by=ty+h*.42
            s+=f'<path d="M{x},{ty:.1f} L{x+w*f/2:.1f},{by:.1f} L{x-w*f/2:.1f},{by:.1f}Z" fill="{PINE}"/>'
            s+=f'<path d="M{x},{ty:.1f} L{x+w*f/5:.1f},{ty+h*.12:.1f} L{x+2},{ty+h*.10:.1f} L{x-2},{ty+h*.13:.1f} L{x-w*f/5:.1f},{ty+h*.12:.1f}Z" fill="{SNOW}"/>'
        s+=f'<rect x="{x-1.5}" y="{y-h*.12:.1f}" width="3" height="{h*.12:.1f}" fill="#3b2a1e"/></g>'
        return s
    
    COLS=('#ff5a6e','#5fd38a','#ffd166','#7fb2ff')
    def bulbs(pts):
        o=''
        for i,(x,y) in enumerate(pts):
            o+=f'<g class="blink" style="color:{COLS[i%4]};animation-delay:-{(i*0.61)%3.2:.2f}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="currentColor" opacity=".28"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="currentColor"/></g>'
        return o
    def house(x,y,w,h,wreath=False):
        r=h*.55
        s=f'<path d="M{x},{y} V{y-h} L{x+w/2},{y-h-r} L{x+w},{y-h} V{y}Z" fill="#0c1529"/>'
        s+=f'<path d="M{x-3},{y-h+1} L{x+w/2},{y-h-r-2} L{x+w+3},{y-h+1} L{x+w},{y-h+4} L{x+w/2},{y-h-r+3} L{x},{y-h+4}Z" fill="{SNOW}"/>'
        for i in range(2):
            s+=f'<rect x="{x+w*(.18+.42*i):.1f}" y="{y-h*.75:.1f}" width="{w*.22:.1f}" height="{h*.32:.1f}" fill="{GOLD}"/>'
        n=5
        pts=[(x-2+(w/2+2)*k/(n-1), y-h+2-(r+2)*k/(n-1)) for k in range(n)]+[(x+w/2+(w/2+2)*k/(n-1), y-h-r+(r+2)*k/(n-1)) for k in range(1,n)]
        s+=bulbs(pts)
        if wreath: s+=f'<circle cx="{x+w/2}" cy="{y-h-r*.35:.1f}" r="3.2" fill="none" stroke="{PINE}" stroke-width="2.2"/><circle cx="{x+w/2}" cy="{y-h-r*.35+3:.1f}" r="1.1" fill="{RED}"/>'
        return s
    S=f'<svg class="xscene" viewBox="0 0 400 130" aria-hidden="true">'
    S+=f'<circle cx="62" cy="24" r="13" fill="{GOLD}" opacity=".95"/><circle cx="62" cy="24" r="21" fill="{GOLD}" opacity=".12"/>'
    for _ in range(70):
        S+=f'<circle cx="{random.uniform(0,400):.1f}" cy="{random.uniform(0,95):.1f}" r="{random.choice((.7,.9,1.2,1.5))}" fill="{SNOW}" opacity="{random.uniform(.45,.9):.2f}"/>'
    S+=f'<path d="M0,78 Q60,62 130,72 T260,68 T400,74 V130 H0Z" fill="#26375a"/>'
    # lift bridge over the canal
    S+=f'<rect x="168" y="38" width="12" height="54" fill="#0c1529"/><rect x="232" y="38" width="12" height="54" fill="#0c1529"/>'
    S+=f'<path d="M168,38 L174,32 L180,38 M232,38 L238,32 L244,38" fill="#0c1529" stroke="#0c1529" stroke-width="2"/>'
    S+=f'<rect x="166" y="36" width="16" height="3" fill="{SNOW}"/><rect x="230" y="36" width="16" height="3" fill="{SNOW}"/>'
    S+=f'<rect x="180" y="80" width="52" height="5" fill="#0c1529"/>'
    S+=''.join(f'<line x1="{180+i*6.5}" y1="80" x2="{186.5+i*6.5}" y2="72" stroke="#0c1529" stroke-width="1.6"/><line x1="{186.5+i*6.5}" y1="72" x2="{193+i*6.5}" y2="80" stroke="#0c1529" stroke-width="1.6"/>' for i in range(8))
    S+=f'<line x1="180" y1="72" x2="232" y2="72" stroke="#0c1529" stroke-width="2"/><rect x="180" y="70.5" width="52" height="1.6" fill="{SNOW}"/>'
    S+=f'<rect x="171" y="50" width="6" height="5" fill="{GOLD}"/><rect x="235" y="50" width="6" height="5" fill="{GOLD}"/>'
    S+=f'<circle cx="174" cy="44" r="1.6" fill="{RED}"/><circle cx="238" cy="44" r="1.6" fill="{RED}"/>'
    S+=f'<path d="M180,72 Q206,79 232,72" fill="none" stroke="#0c1529" stroke-width=".6"/>'
    S+=bulbs([(180+52*k/8, 72+14*(k/8)*(1-k/8)) for k in range(9)])
    # canal
    S+=f'<path d="M0,96 H400 V108 H0Z" fill="#0b1426"/>'
    S+=''.join(f'<rect x="{58+random.uniform(-10,10):.1f}" y="{98+i*2.2:.1f}" width="{random.uniform(4,12):.1f}" height="1" fill="{GOLD}" opacity=".7"/>' for i in range(4))
    S+=''.join(f'<rect x="{random.uniform(0,400):.1f}" y="{random.uniform(97,106):.1f}" width="{random.uniform(3,9):.1f}" height=".8" fill="#5c7396" opacity=".7"/>' for i in range(14))
    # houses and pines on far bank
    for x,w,h,wr in ((22,26,16,True),(56,20,13,False),(84,24,18,False),(262,24,15,False),(292,28,18,True),(328,20,12,False),(352,26,16,False)):
        S+=house(x,95,w,h,wr)
    for x,h in ((10,26),(50,20),(118,30),(140,22),(198,18),(255,24),(386,30),(372,20)):
        S+=pine(x,95,h)
    # near bank: snow drift into the page
    S+=f'<path d="M0,108 Q40,103 90,110 T200,108 T310,111 T400,106 V130 H0Z" fill="{PAPER}"/>'
    for x,h in ((14,34),(36,24),(362,28),(388,36)):
        S+=pine(x,124,h)
    S+='</svg>'
    TAG=f'''<div class="xtag"><svg viewBox="0 0 30 60" class="xstring" aria-hidden="true"><path d="M15,0 C5,20 25,35 15,58" fill="none" stroke="#ff8a9a" stroke-width="2"/></svg><div class="xtagbody"><div class="n">13</div><div class="t">sleeps till Christmas</div></div></div>'''
    CSS=f'''<style>
    .wband{{background:{INK}!important;padding-bottom:0!important}}
    .wband:before{{display:none}}
    .wband .the{{color:#ff6b7f!important}}
    .wband .tag{{color:#c9d6e8!important}}
    .wband .orn{{display:none}}
    .xscene{{display:block;width:calc(100% + 2.2rem);margin:.6rem -1.1rem 0;height:auto}}
    .wband{{overflow:visible!important}}
    .xtag{{pointer-events:none;font-size:14px;position:absolute;right:.9rem;bottom:1.1rem;z-index:3;transform:rotate(6deg);transform-origin:50% 0}}
    .xstring{{display:block;width:18px;height:30px;margin:0 auto -4px}}
    .xtagbody{{background:{PAPER};border:2px solid {RED};padding:.4rem .6rem .45rem;text-align:center;box-shadow:0 2px 0 rgba(20,33,61,.25);clip-path:polygon(14% 0,86% 0,100% 16%,100% 100%,0 100%,0 16%);position:relative}}
    .xtagbody:before{{content:"";position:absolute;left:50%;top:.3rem;width:7px;height:7px;margin-left:-3.5px;border-radius:50%;border:1.5px solid {RED};background:{INK}}}
    .xtagbody .n{{font-family:'PF';font-weight:800;font-size:1.7rem;line-height:1;color:{RED};margin-top:.55rem}}
    .xtagbody .t{{font-family:'PFI';font-style:italic;font-size:.74rem;line-height:1.15;color:{INK};max-width:5.4rem}}
    @keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.2}}}}
    .blink{{animation:blink 3.2s ease-in-out infinite}}
    @media (prefers-reduced-motion:reduce){{.blink{{animation:none}}}}
    .wire.lead p:first-of-type::first-letter{{color:{RED}!important}}
    .dbl .b,.dbl-tight .b{{background:{RED}!important}}
    .page:has(.wband) h2.sec{{border-top:3px solid {INK}!important}}
    .xsign{{text-align:center;margin:1.6rem 0 .1rem}}.xsign .t{{font-family:'PFI';font-style:italic;font-size:1.1rem;color:{RED};margin-top:.3rem}}
    </style>'''
    
    left=(datetime.date(d.year,12,25)-d).days
    if left==0: tagtxt='<div class="n" style="font-size:1.1rem;margin-top:.7rem">Merry</div><div class="t">Christmas</div>'
    else: tagtxt=f'<div class="n">{left}</div><div class="t">{"sleep" if left==1 else "sleeps"} till Christmas</div>'
    TAG2=TAG.split('<div class="xtagbody">')[0]+'<div class="xtagbody">'+tagtxt+'</div></div>'
    h=html.replace('</head>',CSS+'</head>',1)
    k=h.find('<div class="tools under">')
    if k<0: return html
    e=h.find('</div>',h.find('</button>',k))+6
    h=h[:e]+S+TAG2+h[e:]
    SIGN=f'<div class="xsign"><svg viewBox="0 0 60 70" width="44" height="52" aria-hidden="true">{pine(30,66,64).replace(SNOW,"#ffffff")}<circle cx="30" cy="5" r="3.5" fill="{RED}"/></svg><div class="t">Merry Christmas. Now get off the&nbsp;roads.</div></div>'
    h=h.replace('<div class="sig">&mdash; Margo</div>',SIGN+'<div class="sig">&mdash; Margo</div>',1)
    return h
