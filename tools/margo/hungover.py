"""New Year's Day Margo, hung over, 2027 hat still on (Garret, Dec 30). Draws over the approved art; run from the repo root.
Writes assets/margo-bust-newyear.webp (420x470: 50 extra on top for the hat) and assets/margo-newyear-rough.jpg (long-page byline)."""
import base64,io,random
from PIL import Image,ImageDraw,ImageFilter
from playwright.sync_api import sync_playwright
def uri(i,f='PNG'): b=io.BytesIO(); i.save(b,f); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
ny=Image.open('assets/margo-newyear.jpg').convert('RGB'); bust=Image.open('assets/margo-bust.webp').convert('RGBA')
def P(l): return [((30+(x-1353)*.10714)*8,y*.10714*8) for x,y in l]
hat=ny.resize((2400,2400),3).convert('RGBA'); m=Image.new('L',(2400,2400),0); d=ImageDraw.Draw(m)
d.polygon(P([(1697,35),(1960,208),(2230,392),(2472,608),(2446,695),(2365,808),(2200,918),(2000,1018),(1850,1072),(1774,1072),(1746,800),(1720,500),(1690,200),(1682,60)]),255)
d.polygon(P([(1697,35),(1655,55),(1600,130),(1586,220),(1588,300),(1482,425),(1528,472),(1600,380),(1622,262),(1640,300),(1640,365),(1612,450),(1658,470),(1685,380),(1662,250),(1668,150),(1692,90)]),255)
hat.putalpha(m.filter(ImageFilter.GaussianBlur(3)))
INK='#2a1a12'; SK='#ede4ce'; random.seed(27)
def lid(x0,x1,y,top,drop,bot):
    w=x1-x0; c=(x0+x1)/2
    s=f'<path d="M{x0} {y+.5}Q{c-w*.1} {bot+2.2} {x1} {y+.5}Q{c} {drop} {x0} {y+.5}z" fill="#d8574a" opacity=".6" style="mix-blend-mode:multiply"/>'
    for k in (.16,.3,.72,.86): s+=f'<path d="M{x0+w*k} {bot-1.2}l{(k-.5)*-5:.1f} -2.600l{(k-.5)*-2:.1f} -1.500" stroke="#b3261e" stroke-width=".55" fill="none"/>'
    s+=f'<path d="M{x0-.5} {y+.8}Q{c-w*.18} {top-5} {x1+.5} {y+.4}Q{c+w*.05} {drop+3} {x0-.5} {y+.8}z" fill="{SK}"/>'
    s+=f'<path d="M{x0-2} {y+1.6}Q{c+w*.02} {drop+4} {x1+1} {y+.8}" stroke="{INK}" stroke-width="2.300" fill="none" stroke-linecap="round"/>'
    for i,o in enumerate((.36,.64)): s+=f'<path d="M{x0+w*.12+i} {y-.8-i*1.6}Q{c} {top+(drop-top)*o+1.5-i*3.400} {x1-w*.12} {y-1-i*1.500}" stroke="{INK}" stroke-width=".6" fill="none" opacity=".75"/>'
    return s
def bag(x0,x1,y,dp):
    w=x1-x0; c=(x0+x1)/2
    s=f'<path d="M{x0} {y}Q{c} {y+dp*2.1} {x1} {y-1}Q{c} {y+3} {x0} {y}z" fill="#6b4a72" opacity=".68" style="mix-blend-mode:multiply"/>'
    for q,sw in ((2.1,1.2),(1.35,.7)): s+=f'<path d="M{x0+2} {y+.8}Q{c} {y+dp*q} {x1-1} {y}" stroke="{INK}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
    for i in range(9):
        t=.14+i*.09; X=x0+w*t; Y=y+dp*2.1*2*t*(1-t)
        s+=f'<path d="M{X:.1f} {Y-.5:.1f}l1.300 {-dp*.42:.1f}" stroke="{INK}" stroke-width=".55" opacity=".8"/>'
    return s
face=lid(200.5,244,225.2,217,221.2,231)+lid(281.5,313.5,223.6,215.5,214.5,229.500)
face+=bag(205,259,239.5,12.5)+bag(290,320,239.5,10.500)
# the mouth gives up at the corner
face+=f'<path d="M228 314q-4 2.500 -5.500 8" stroke="{INK}" stroke-width="1.500" fill="none" stroke-linecap="round"/>'
# hair that did not make it home
def lock(x0,y0,cx,cy,x1,y1,w):   # a tapered lock: thick at the root, a point at the end
    return f'<path d="M{x0-w} {y0}Q{cx-w*.6} {cy} {x1} {y1}Q{cx+w*.6} {cy} {x0+w} {y0}z" fill="{SK}" stroke="{INK}" stroke-width="1.100" stroke-linejoin="round"/><path d="M{x0} {y0+2}Q{cx} {cy} {x1} {y1-3}" stroke="{INK}" stroke-width=".7" fill="none"/>'
for l in ((226,112,262,134,257,196,5),(219,114,244,142,236,184,3.500),(236,112,284,128,288,172,3),(98,150,66,176,66,232,4),(104,166,84,196,92,248,3)): face+=lock(*l)
conf=''
for x,y,r,c in ((262,72,20,'#a8431f'),(300,98,-30,'#d9a441'),(118,196,40,'#a8431f'),(132,330,15,'#d9a441'),(172,384,55,'#efe6d0')):
    conf+=f'<path d="M-6-3.500Q0-6 6-3.500L5 3.500Q0 1-5 3.500z" transform="translate({x} {y}) rotate({r})" fill="{c}" stroke="{INK}" stroke-width="1.200"/>'
# the cartoon panel flips her, so that one gets the hat turned over on its own axis: flipped again, 2027 reads right
n=(47**2+86**2)**.5; ux,uy=-47/n,-86/n; q=(2*ux*ux-1,2*ux*uy,2*ux*uy,2*uy*uy-1); T=(114-q[0]*114-q[2]*90,90-q[1]*114-q[3]*90)
HAT=lambda t='':f'<g transform="rotate(-15 166 81) translate(-1.5 -42) scale(1.461) {t}"><image href="{uri(hat)}" width="300" height="300"/></g>'
A=lambda H:f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="940" viewBox="0 -50 420 470"><g style="isolation:isolate"><image href="{uri(bust)}" width="420" height="420"/>{face}</g>{H}{conf}</svg>'
b=f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 300 300"><image href="{uri(ny.resize((900,900),3))}" width="300" height="300"/><g transform="scale({1/1.461}) translate(1.5 42)">{face}</g></svg>'
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':840,'height':940})
    for s,o in ((A(HAT()),'assets/margo-bust-newyear.webp'),(A(HAT('matrix('+' '.join(f'{v:.5f}' for v in q+T)+')')),'assets/margo-bust-newyear-flip.webp'),(b,'assets/margo-newyear-rough.jpg')):
        g.set_content(f'<style>*{{margin:0}}svg{{display:block}}</style>{s}'); g.wait_for_timeout(300)
        i=Image.open(io.BytesIO(g.locator('svg').screenshot(omit_background=True)))
        i.save(o,quality=86) if o.endswith('webp') else i.convert('RGB').save(o,quality=88)
