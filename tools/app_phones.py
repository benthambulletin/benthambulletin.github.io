"""Draws the front page on eight screens (small phones, large text, tablet, laptop) and checks every internal link. Run after any layout change, from the repo root. Pictures: /home/claude/d-<width>-<text size>-<tab>.png"""
import http.server,threading,os,re,sys
PATH=sys.argv[1] if len(sys.argv)>1 else '/'   # before Jan 1, or for the practice page: /preview/.../
from playwright.sync_api import sync_playwright

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://localhost:{s.server_address[1]}'
CHK="""()=>{const o=[],W=innerWidth;document.querySelectorAll('.tab:not([hidden]) *').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('svg')||getComputedStyle(e).visibility=='hidden')return;if((r.right>W+1||r.left<-1)&&!e.closest('.toon,.mbust,.mhd,.hellow')){o.push('OUT '+e.tagName+'.'+e.className+' '+Math.round(r.left)+'-'+Math.round(r.right))}if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflowX=='hidden'&&e.children.length==0)o.push('CUT '+e.className+' '+e.textContent.slice(0,30))});return [document.documentElement.scrollWidth-W,[...new Set(o)].slice(0,6)]}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,z in ((320,568,16),(360,740,16),(375,667,16),(430,932,16),(393,852,20),(393,852,23),(820,1180,16),(1280,800,16)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
        g.goto(U+PATH,wait_until='domcontentloaded');g.evaluate("localStorage.setItem('bb-me','Kaylani')");g.reload();
        if z!=16: g.add_style_tag(content=f'html{{font-size:{z}px!important}}')
        g.wait_for_timeout(700)
        for t in ('today','news','weather','margo'):
            g.click(f'[data-tab={t}]');g.wait_for_timeout(150);r=g.evaluate(CHK)
            x='' if t!='today' else ' card bottom %d of %d'%(g.evaluate("document.querySelector('.hellow').getBoundingClientRect().bottom"),g.evaluate("document.querySelector('.bar').getBoundingClientRect().top"))
            print(w,z,t,r,x); g.screenshot(path=f'/home/claude/d-{w}-{z}-{t}.png')
        c.close()
    # links
    g=b.new_page();seen=set()
    for u in ('/','/2027/01/01/','/2026/12/31/','/archive/','/album/'):
        g.goto(U+PATH+u,wait_until='domcontentloaded');L=g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)")
        for l in L:
            if l.startswith(U): seen.add((u,l[len(U):].split('#')[0].split('?')[0]))
    for u,l in sorted(seen):
        f='.'+l;ok=os.path.exists(f+'index.html') if l.endswith('/') else os.path.exists(f)
        if not ok: print('DEAD',u,l)
    print('internal links checked',len({l for _,l in seen}))
