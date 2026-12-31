import re,base64,sys
src=open('/home/claude/site/tools/luka_cartoon.py').read(); ns={}
exec(src[:src.index('o=[]')],ns); lock=ns['lock']; INK='#241811'
D,M,L,X='#4a2f20','#6d4830','#8f633f','#b88a58'
ns['HD']='#2f1d13'; ns['H3']=X
o=[]
# patches in the hair
o.append(f'<ellipse cx="384" cy="340" rx="13" ry="16" fill="{M}"/><ellipse cx="346" cy="424" rx="13" ry="9" fill="{D}"/>')
def eye(x,y,w,h,t):
    u=f'c{x}'
    return f'''<g transform="rotate({t} {x} {y})"><ellipse cx="{x}" cy="{y+2}" rx="{w*.66}" ry="{h*.74}" fill="#fce9da"/><path d="M{x-w*.6} {y-h*.52}Q{x} {y-h*1.0} {x+w*.56} {y-h*.42}" fill="none" stroke="#d99a7c" stroke-width="3" stroke-linecap="round"/>
<clipPath id="{u}"><path d="M{x-w*.5} {y+2}Q{x-w*.28} {y-h*.56} {x+w*.04} {y-h*.55}Q{x+w*.36} {y-h*.5} {x+w*.5} {y+4}Q{x+w*.24} {y+h*.5} {x-w*.02} {y+h*.5}Q{x-w*.3} {y+h*.46} {x-w*.5} {y+2}Z"/></clipPath>
<g clip-path="url(#{u})"><rect x="{x-w}" y="{y-h}" width="{2*w}" height="{2*h}" fill="#fffdf8"/><circle cx="{x+1}" cy="{y-h*.17}" r="{h*.37}" fill="#75624c" stroke="{INK}" stroke-width="3.500"/><circle cx="{x+1}" cy="{y-h*.19}" r="{h*.2}" fill="#140d09"/><circle cx="{x+h*.15}" cy="{y-h*.31}" r="{h*.105}" fill="#fff"/><circle cx="{x-h*.14}" cy="{y}" r="{h*.055}" fill="#fff" opacity=".85"/><path d="M{x-w*.5} {y-h*.5}h{w}v{h*.16}q{-w*.5} {-h*.14} {-w} 0z" fill="#241811" opacity=".22"/></g>
<path d="M{x-w*.53} {y+5}Q{x-w*.28} {y-h*.58} {x+w*.04} {y-h*.57}Q{x+w*.36} {y-h*.52} {x+w*.54} {y+5}" fill="none" stroke="{INK}" stroke-width="6.500" stroke-linecap="round"/>
<path d="M{x-w*.4} {y+h*.33}Q{x-w*.05} {y+h*.6} {x+w*.36} {y+h*.32}" fill="none" stroke="{INK}" stroke-width="2.400" stroke-linecap="round"/></g>'''
o.append(eye(360,480,92,62,2)+eye(530,470,80,58,-3))
# worried brows
o.append(f'<path d="M314 446C334 436 362 430 392 430" fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round"/><path d="M498 422C520 420 546 424 566 436" fill="none" stroke="{D}" stroke-width="7" stroke-linecap="round"/>')
# forehead on his left: clean skin, then three wisps
o.append('<path d="M478 318Q500 296 530 306Q548 340 548 384L566 420Q520 408 474 426Q462 380 478 318Z" fill="#fce9da"/><path d="M478 318Q500 296 530 306Q542 326 546 356Q520 326 492 330Q476 360 470 400Q466 360 478 318Z" fill="#edbd9f" opacity=".75"/>')
# fringe: one mass, jagged tips, strands running up from the notches
Z=[(196,452),(214,470),(236,498),(240,456),(262,480),(270,448),(288,470),(298,440),(316,458),(322,430),(340,446),(352,420),(362,440),(374,410),(388,436),(400,398),(418,444),(424,392),(446,432),(450,376),(470,404),(474,340)]
d='M190 380L'+' '.join(f'{x} {y}' for x,y in Z[:1]); e=f'M{Z[0][0]} {Z[0][1]}'
for (x0,y0),(x,y) in zip(Z,Z[1:]):
    k=f'Q{(x0+x)/2-3:.0f} {(y0+y)/2+(3 if y>y0 else -3):.0f} {x} {y}'; d+=k; e+=k
o.append(f'<path d="{d}L470 300L380 340L230 370Z" fill="{D}"/><path d="{e}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
for n,(x,y) in enumerate(Z[3::2]):
    o.append(f'<path d="M{x} {y}Q{x-4} {y-60} {x+26} {y-118}" fill="none" stroke="{INK}" stroke-width="2.600" stroke-linecap="round"/><path d="M{x+9} {y-8}Q{x+6} {y-56} {x+34} {y-108}" fill="none" stroke="{L if n%2 else M}" stroke-width="{5 if n%3 else 7}" stroke-linecap="round"/><path d="M{x+15} {y-16}Q{x+13} {y-50} {x+36} {y-92}" fill="none" stroke="{INK}" stroke-width="1.300" stroke-linecap="round" opacity=".7"/>')
for a in ('M496 306Q492 352 510 398','M512 304Q514 350 538 392','M528 308Q534 342 552 372'): o.append(f'<path d="{a}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
# cheek specks, then a mouth that knows what it did
o.append('<ellipse cx="264" cy="529" rx="9" ry="7" fill="#fae0cd"/><ellipse cx="284" cy="529" rx="9" ry="7" fill="#fae0cd"/><ellipse cx="323" cy="529" rx="9" ry="7" fill="#fbe5d5"/><ellipse cx="323" cy="541" rx="9" ry="7" fill="#fbe5d5"/><path d="M384 634Q440 610 520 624Q524 660 480 690Q430 702 396 676Z" fill="#fae0ce"/><path d="M400 652Q424 641 440 645Q462 636 494 640Q476 672 446 674Q416 672 400 652Z" fill="#e6a592"/><path d="M394 648Q420 656 446 653Q478 649 502 632" fill="none" stroke="#241811" stroke-width="5" stroke-linecap="round"/><path d="M498 622Q508 628 509 640M390 642Q388 648 391 654" fill="none" stroke="#241811" stroke-width="3" stroke-linecap="round"/><path d="M426 686Q446 692 466 684" fill="none" stroke="#c98a6e" stroke-width="3" stroke-linecap="round"/>')
b=base64.b64encode(open('luka.png','rb').read()).decode()
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="666" height="882" viewBox="0 0 666 882"><image href="data:image/png;base64,{b}" width="666" height="882"/>{"".join(o)}</svg>'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    B=p.chromium.launch();g=B.new_page(viewport={'width':666,'height':882})
    for bg,f in (('transparent','f.png'),('#f4f2ec','a.png')):
        g.set_content(f'<body style="margin:0;background:{bg}">'+svg); g.wait_for_timeout(300); g.screenshot(path=f,omit_background=True)
