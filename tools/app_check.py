"""Nothing gets lost between the long page and the app-style front page. Usage: python3 tools/app_check.py YYYY-MM-DD [app file]
Compares every sentence of the edition with the app page; prints what is missing and exits 1 if anything is."""
import re,sys,html
D=sys.argv[1]; Y,M,DD=D.split('-'); src=open(f'{Y}/{M}/{DD}/index.html').read(); app=open(sys.argv[2] if len(sys.argv)>2 else 'index.html').read()
def clean(s):
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S); return s
def norm(s): return re.sub(r'[^a-z0-9$%]+','',html.unescape(re.sub(r'<[^>]+>','',s)).lower())
b=clean(src[src.index('<div class="part">'):src.index('<div class="colo">')])
for a,z in ((r'<div class="wxrow">',r'</div>\s*</div>\s*</div>'),(r'<div class="strip5">',r'</div>\s*</div>\s*</div>'),(r'<div class="tally-live"',r'</div>\s*</div>\s*(?:</div>)?'),(r'<div class="towns',r'</div>\s*</div>\s*</div>'),(r'<svg viewBox="0 0 340 150"',r'</svg>'),(r'<svg viewBox="0 0 380 412"',r'</svg>'),(r'<div style="display:flex;gap:\.8rem',r'</div></div></div>'),(r'<div class="nowline"',r'</div>')):
    b=re.sub(a+r'.*?'+z,' ',b,flags=re.S)
A=norm(clean(app[app.index('<main'):app.index('</main>')])); miss=[]
b=re.sub(r'(<h2 class="sec">Today&rsquo;s Poll</h2>.*?)<p[^>]*>(?:<[^>]+>)*Margo:.*?</p>',r'\1',b,count=1,flags=re.S)   # her verdict on the poll stays on the long page only (Garret, Dec 30)
b=re.sub(r'<br>Or ask me something yourself:.*?</a>','',b); b=re.sub(r'[A-H]\) ','',b)
for piece in re.split(r'</?(?:p|div|h2|h3|li|tr|td|table|br|svg|text|section|button|a)\b[^>]*>',b):
    for s in re.split(r'(?<=[.!?:,;”])\s+| · ',html.unescape(re.sub(r'<[^>]+>','',piece))):
        n=norm(s)
        if len(n)>=14 and n not in A: miss.append(s.strip())
OK=('since July 1,','Vote on the front page','The National Wire','The Weather Glass','Question of the Day','The Home Wire','From Margo’s Desk','My Opinion, Not That You Asked','The Almanac Sky','The Gridiron','Monday Morning Quarterback','The Weekend','tally.so/r/rjxDpl','Next 24 hours','Around us','Update:','Next new moon')   # said another way on the app page
miss=[m for m in miss if not any(m.startswith(o) or o in m for o in OK)]
print(f'APP CHECK {D}: '+('nothing missing' if not miss else f'{len(miss)} missing')); [print('  -',m[:160]) for m in miss]; sys.exit(1 if miss else 0)
