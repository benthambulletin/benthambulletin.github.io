#!/usr/bin/env python3
"""One-off history pull for Margo's Lake School (Garret, Nov 28: OK'd).
Writes data/lake_history.json: Lake Erie lake-wide average surface temp by day (NOAA GLERL GLSEA),
Buffalo monthly snowfall (ACIS, BUF), and Lake Erie daily ice cover per winter (GLERL)."""
import json, re, urllib.request, datetime
UA = {"User-Agent": "BenthamBulletin/1.0 (family almanac)"}
def get(u, timeout=40, data=None):
    req = urllib.request.Request(u, data=data, headers=dict(UA, **({"Content-Type": "application/json"} if data else {})))
    return urllib.request.urlopen(req, timeout=timeout).read()
out = {"generated_utc": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "log": []}
log = out["log"].append

# 1. GLSEA lake-average temperatures. Columns per GLERL: Year Day Sup Mich Huron Erie Ont StClr GL
glsea = {}
base = "https://coastwatch.glerl.noaa.gov/ftp/glsea/avgtemps/"
for y in range(1995, datetime.date.today().year + 1):
    got = False
    urls = []
    try:
        lst = get(f"{base}{y}/", timeout=20).decode(errors="replace")
        urls = [f"{base}{y}/{f}" for f in sorted(set(re.findall(r'href="([^"?/]+\.dat)"', lst)))]
    except Exception as e:
        log(f"glsea list {y}: {e}")
    urls += [f"{base}{y}/glsea-temps{y}_1024.dat", f"{base}{y}/glsea-temps{y}.dat"]
    for u in urls:
        try:
            raw = get(u).decode(errors="replace")
        except Exception as e:
            continue
        rows = {}
        header = None
        for l in raw.splitlines():
            p = l.split()
            if not p: continue
            if not re.match(r"^\d{4}$", p[0]):
                if header is None and re.search(r"[A-Za-z]", l): header = l.strip()
                continue
            if len(p) >= 6:
                try: rows[int(p[1])] = float(p[5])
                except ValueError: pass
        if rows:
            glsea[str(y)] = {"url": u, "header": header, "erie_by_doy": rows}
            got = True; break
    if not got: log(f"glsea {y}: no file")
out["glsea_erie"] = glsea

# 2. Buffalo monthly snowfall, ACIS
try:
    d = json.loads(get("https://data.rcc-acis.org/StnData", data=json.dumps({"sid": "BUF", "sdate": "1994-07", "edate": datetime.date.today().strftime("%Y-%m"),
        "elems": [{"name": "snow", "interval": "mly", "duration": "mly", "reduce": "sum", "maxmissing": 3}]}).encode()))
    out["buf_snow_monthly"] = {"meta": d.get("meta"), "data": d.get("data")}
except Exception as e:
    out["buf_snow_monthly"] = {"error": str(e)[:200]}

# 3. Lake Erie daily ice cover, GLERL (columns = ice years named for the January year)
try:
    raw = get("https://www.glerl.noaa.gov/data/ice/glicd/daily/eri.txt").decode(errors="replace")
    rows = [re.split(r"[\s,]+", l.strip()) for l in raw.splitlines() if l.strip()]
    head = rows[0]; off = 1 if len(rows[1]) == len(head) + 1 else 0
    ice = {}
    for ci, yr in enumerate(head):
        ser = [(r[0], float(r[ci + off])) for r in rows[1:] if len(r) > ci + off and r[ci + off] not in ("NA", "")]
        if not ser: continue
        mx = max(ser, key=lambda t: t[1])
        first10 = next((d for d, v in ser if v >= 10), None)
        ice[yr] = {"max_pct": mx[1], "max_day": mx[0], "first_10pct": first10, "n": len(ser)}
    out["erie_ice"] = {"first_row_days": [r[0] for r in rows[1:4]], "years": ice}
except Exception as e:
    out["erie_ice"] = {"error": str(e)[:200]}

json.dump(out, open("data/lake_history.json", "w"))
print("glsea years", sorted(glsea)[:3], "...", sorted(glsea)[-3:], len(glsea))
print("log", out["log"][:10])
