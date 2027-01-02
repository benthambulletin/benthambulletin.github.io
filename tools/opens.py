"""Turns the day's anonymous opens into counts in data/opens.json (votes.yml runs this). No names, no phone ids are kept."""
import json,os,re,sys
F='data/opens.json'; O=json.load(open(F)) if os.path.exists(F) else {}
for k,v in json.load(open(sys.argv[1])).items():
    m=re.fullmatch(r'test-(\d{4})(-\d\d-\d\d)',k)
    if not m or not v: continue
    b=['ABCDEFGH'.index(x) for x in v.values()]
    O[str(int(m[1])-70)+m[2]]={'phones':len(b),'news':sum(x&1>0 for x in b),'weather':sum(x&2>0 for x in b),'margo':sum(x&4>0 for x in b)}
json.dump(dict(sorted(O.items())),open(F,'w'),indent=1)
