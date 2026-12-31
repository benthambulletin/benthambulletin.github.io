"""The family log (Garret, Dec 29, 2026: "I want all of that information kept somewhere for data").
data/family-log.csv: one row per thing a family member said to the paper, or Margo's line to them. Only what ran or will run in the paper;
never the migraine log, health, money or anything held back.
  python3 tools/family_log.py votes                 poll votes, call-out answers and replies from data/votes.json (votes.yml runs this)
  python3 tools/family_log.py lines YYYY-MM-DD      Margo's personal lines from that day's edition
  python3 tools/family_log.py add DATE KIND NAME "what was asked" "what they said"     Ask Margo, Sunday question, sent in, group chat
Kinds: Poll, Call-out, Reply to Margo, Ask Margo, Sunday question, Sent in, Group chat, Resolution, Margo's line"""
import csv,html,json,os,re,sys
from datetime import datetime
from zoneinfo import ZoneInfo
F='data/family-log.csv'; COL=['date','kind','name','asked','said','pick','time']; FAMILY=['Ariel','Claire','Derek','Garret','Gregg','Joanne','Kaylani','Leah','Luka','Tom','Tommy']
def text(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).replace('\u2011','-').strip()
def load(): return list(csv.DictReader(open(F,encoding='utf-8'))) if os.path.exists(F) else []
def save(rows):
    rows.sort(key=lambda r:(r['date'],r['time'],r['kind'],r['name']))
    with open(F,'w',newline='',encoding='utf-8') as f: w=csv.DictWriter(f,COL,lineterminator='\n'); w.writeheader(); w.writerows(rows)
ONE=('Photo','Poll','Call-out','Reply to Margo',"Margo's line")   # one row a day each; everything else can repeat
def put(rows,**r):
    r={k:str(r.get(k,'') or '') for k in COL}
    if r['name']=='Tom': r['name']='Tommy'   # one person (Garret, Dec 31)
    for o in rows:
        if (o['date'],o['kind'],o['name'])==(r['date'],r['kind'],r['name']) and (r['kind'] in ONE or o['said']==r['said']): o.update({k:v for k,v in r.items() if v}); return
    rows.append(r)
def edition(d): p=f'data/edition-{d}.json'; return json.load(open(p)) if os.path.exists(p) else {}
def poll(d):
    b=edition(d).get('body_html',''); i=b.find('Today&rsquo;s Poll</h2>'); b=b[i:b.find('<h2 class="sec">',i+20)] if i>=0 else ''
    q=re.search(r'font-size:1\.15rem[^>]*>(.*?)</p>',b,re.S); return (text(q.group(1)) if q else '',{k:text(t) for k,t in re.findall(r'<b>([A-H])</b>\s*&nbsp;(.*?)(?=<br>|</p>)',b,re.S)})
def callout(d):
    m=re.search(r'<p class="wlede">(.*?)</p>',edition(d).get('body_html',''),re.S)
    if not m: return '',{}
    w=m.group(1).split('<br>')[0]; L=re.findall(r'<a href="[^"]*pick=([A-H])">(?:[A-H]\) )?(.*?)</a>',w); i=w.find('<a '); pre=text(w[:i]) if i>=0 else ''
    h=list(re.finditer(r'(?:^|(?<=[.!?] ))(?:'+'|'.join(FAMILY)+r'),',pre)); return (pre[h[-1].start():] if h else pre).rstrip(' :'),{k:text(t) for k,t in L}
def when(at): return datetime.fromisoformat(at.replace('Z','+00:00')).astimezone(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M') if at else ''
def vote(rows,pid,name,pick,at=''):
    if name not in FAMILY: return
    c=pid.startswith('callout-'); d=pid[-10:]; q,o=(callout if c else poll)(d); put(rows,date=d,kind='Call-out' if c else 'Poll',name=name,asked=q,said=o.get(pick,''),pick=pick,time=when(at))
def hello(d): return edition(d).get('hello') or {}
def lines(rows,d):
    for n,h in hello(d).items(): put(rows,date=d,kind="Margo's line",name=n,asked='',said=text(h['line']))
if __name__=='__main__':
    rows=load(); n=len(rows); a=sys.argv[1:]
    if a[0]=='votes':
        V=json.load(open('data/votes.json'))
        for v in V.get('votes',[]): vote(rows,v['id'],v['name'],v['pick'],v.get('at',''))
        for d,who in (V.get('replies') or {}).items():
            for nm,k in who.items():
                h=hello(d).get(nm); 
                if h and nm in FAMILY: put(rows,date=d,kind='Reply to Margo',name=nm,asked=text(h['line']),said=text({a[0]:a[1] for a in h.get('answers',[])}.get(k,'')),pick=k)
        for d,who in (V.get('reactions') or {}).items():
            for nm,k in who.items():
                if nm in FAMILY: put(rows,date=d,kind='Photo',name=nm,asked=text(edition(d).get('plate_caption','')),said={'A':'heart','B':'laugh','C':'wow','D':'clap'}.get(k,''),pick=k)
    elif a[0]=='lines': lines(rows,a[1])
    elif a[0]=='add': put(rows,date=a[1],kind=a[2],name=a[3],asked=a[4],said=a[5])
    save(rows); print(f'family log: {len(rows)} rows ({len(rows)-n} new)')
