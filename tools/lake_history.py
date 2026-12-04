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

# 1. GLSEA lake-average temperatures via GLERL ERDDAP (Year, Day, Erie in deg C)
glsea = {}
for ds in ["glsea-avgtemps2", "glsea_avgtemps_3"]:
    for q in ["Year,Day,Erie", "year,day,erie"]:
        u = f"https://apps.glerl.noaa.gov/erddap/tabledap/{ds}.csv?{q}"
        try:
            raw = get(u, timeout=90).decode(errors="replace")
        except Exception as e:
            log(f"{ds} {q}: {e}"); continue
        lines = raw.splitlines()
        log(f"{ds}: {lines[:2]}")
        n = 0
        for l in lines[2:]:
            p = l.split(",")
            try: y, d, t = int(float(p[0])), int(float(p[1])), float(p[2])
            except (ValueError, IndexError): continue
            glsea.setdefault(str(y), {"src": ds, "erie_by_doy": {}})["erie_by_doy"][d] = t; n += 1
        log(f"{ds}: {n} rows")
        if n: break
out["glsea_erie"] = glsea

# 2. Buffalo monthly snowfall, ACIS
try:
    d = json.loads(get("https://data.rcc-acis.org/StnData", data=json.dumps({"sid": "BUF", "sdate": "1994-07", "edate": datetime.date.today().strftime("%Y-%m"),
        "elems": [{"name": "snow", "interval": "mly", "duration": "mly", "reduce": "sum", "maxmissing": 3}]}).encode()))
    out["buf_snow_monthly"] = {"meta": d.get("meta"), "data": d.get("data")}
except Exception as e:
    out["buf_snow_monthly"] = {"error": str(e)[:200]}

# 2b. Buffalo daily snowfall since 1940 (ACIS): first trace, first measurable (0.1") and first inch each season (Jul 1 on)
try:
    d = json.loads(get("https://data.rcc-acis.org/StnData", data=json.dumps({"sid": "BUF", "sdate": "1940-07-01", "edate": datetime.date.today().isoformat(),
        "elems": [{"name": "snow"}]}).encode(), timeout=90))
    firsts = {}
    for day, v in d.get("data", []):
        y, m = int(day[:4]), int(day[5:7])
        season = f"{y}-{y+1}" if m >= 7 else f"{y-1}-{y}"
        f = firsts.setdefault(season, {"trace": None, "measurable": None, "inch": None})
        if v in ("M", "", None): continue
        amt = 0.001 if v == "T" else float(v)
        if amt > 0 and not f["trace"]: f["trace"] = day
        if amt >= 0.1 and not f["measurable"]: f["measurable"] = day
        if amt >= 1.0 and not f["inch"]: f["inch"] = day
    out["buf_snow_firsts"] = {"meta": d.get("meta"), "seasons": firsts}
    log(f"buf firsts: {len(firsts)} seasons")
except Exception as e:
    out["buf_snow_firsts"] = {"error": str(e)[:200]}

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
