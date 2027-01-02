"""Weekly reader roll-up for Garret (asked Fri Jan 1, 2027: "Can you track reader data and roll it up to me once a week").
What people DID (votes, replies, letters, photos, answers) from data/family-log.csv. Plus data/opens.json: how many phones opened the paper and which tabs, never whose.
  python3 tools/reader_week.py 2027-01-02      the seven days ending that Saturday, against the seven before"""
import csv,sys
from collections import Counter,defaultdict
from datetime import date,timedelta as D
end=date.fromisoformat(sys.argv[1]); W=[str(end-D(i)) for i in range(7)]; P=[str(end-D(i)) for i in range(7,14)]
WHO=['Ariel','Claire','Garret','Gregg','Joanne','Kaylani','Leah','Tommy']
R=[r for r in csv.DictReader(open('data/family-log.csv',encoding='utf-8')) if r['kind']!="Margo's line" and r['name'] in WHO]
def tally(days): 
    c=Counter(); d=defaultdict(set); k=defaultdict(Counter)
    for r in R:
        if r['date'] in days: c[r['name']]+=1; d[r['name']].add(r['date']); k[r['name']][r['kind']]+=1
    return c,d,k
c,d,k=tally(W); p,pd,_=tally(P)
print(f'{W[-1]} to {W[0]}: {sum(c.values())} things from {len(c)} of {len(WHO)} readers (week before: {sum(p.values())} from {len(p)})')
for n in sorted(WHO,key=lambda n:-c[n]): print(f'{n}: {c[n]} on {len(d[n])} days (before: {p[n]} on {len(pd[n])}) | '+', '.join(f'{a} {b}' for a,b in k[n].most_common()))
print('By day:',', '.join(f'{x[5:]} {sum(r["date"]==x for r in R)}' for x in reversed(W)))
import json,os
O=json.load(open('data/opens.json')) if os.path.exists('data/opens.json') else {}
for x in reversed(W):
    if x in O: print(f"{x}: {O[x]['phones']} phones opened it; News {O[x]['news']}, Weather {O[x]['weather']}, Ask Margo {O[x]['margo']}")
