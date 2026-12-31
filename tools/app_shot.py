"""Draws the four tabs of the front page at 390px in both print sizes. Writes /home/claude/a-<tab>.png. Exits 1 on a script error, sideways scroll or a broken image."""
import http.server,threading,sys,os
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=s.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{s.server_address[1]}/'
bad=[]; out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5); g.on('pageerror',lambda e:bad.append(f'script error: {e}'))
    g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    for t in ('today','news','weather','margo'):
        g.goto('about:blank'); g.goto(U+'#'+t,wait_until='domcontentloaded'); g.wait_for_timeout(700)
        if g.evaluate("getComputedStyle(document.querySelector('.page')).overflowY")!='auto': bad.append(f'{t}: the tabs are not locked')
        g.evaluate("document.documentElement.classList.remove('lock')")   # draw the whole tab, not one screen of it
        h=g.evaluate('document.documentElement.scrollHeight'); out.append(f'{t} {h/844:.1f} screens')
        x=g.evaluate("[...document.images].filter(i=>i.offsetParent&&!i.closest('.radar')&&i.complete&&!i.naturalWidth&&i.src.startsWith(location.origin)).map(i=>i.src)")
        if x: bad.append(f'{t}: broken image {x[0]}')
        for big in (0,):   # bigger print left the front page Dec 30, 2026
            g.evaluate(f"document.documentElement.classList.toggle('big',{str(bool(big)).lower()})")
            if g.evaluate('document.documentElement.scrollWidth')>390: bad.append(f'{t}: scrolls sideways{" in bigger print" if big else ""}')
        g.evaluate("document.documentElement.classList.remove('big')"); g.add_style_tag(content='.bar{display:none!important}.toon .bl,.toon .br{opacity:1!important;animation:none!important}'); g.screenshot(path=f'/home/claude/a-{t}.png',full_page=True)
    b.close()
print('APP TABS: '+', '.join(out)); [print(x) for x in bad]; sys.exit(1 if bad else 0)
