#!/usr/bin/env python3
"""Pick-sheet check (Garret, Dec 29: the sheet's headings were off). Usage: form_check.py <saved load_form result>
Compares the form's games with season.json (order, title, options, tiebreaker, nothing unplayed hidden) and makes sure
every heading covers one day only and names that day. Prints FORM CHECK: clear, or one line per problem."""
import json, os, re, sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = open(sys.argv[1]).read(); d = json.loads(raw[raw.index("{"):]); d = d.get("data", d)
s = json.load(open(f"{H}/data/season.json")); n = s["currentWeek"]; G = s["weeks"][str(n)]["games"]
def txt(p): return "".join(x[0] for x in (p.get("safeHTMLSchema") or []) if x and isinstance(x[0], str)) or p.get("text") or p.get("title") or ""
P = []; games = []; head = None; heads = {}; tb = ""; now = datetime.now(timezone.utc)
for b in d["blocks"]:
    t, p = b["type"], b["payload"]; x = txt(p).strip()
    if t == "FORM_TITLE" and not x.endswith(f"Week {n}"): P.append(f"form title says '{x}', the week is {n}")
    if t.startswith("HEADING"): head = (x, bool(p.get("isHidden")))
    if t == "TITLE" and " at " in x and "—" in x: games.append({"t": x, "hid": bool(p.get("isHidden")), "o": [], "h": head})
    elif t == "TITLE" and x.startswith("Total combined"): tb = x
    elif t == "MULTIPLE_CHOICE_OPTION" and games: games[-1]["o"].append(x)
if len(games) != len(G): P.append(f"{len(games)} games on the form, {len(G)} on the slate")
for f, g in zip(games, G):
    want = f"{g['away']} at {g['home']} — {g['when']}"; ko = datetime.fromisoformat(g["kickoff"].replace("Z", "+00:00")); day = ko.astimezone(ZoneInfo("America/New_York"))
    if not f["t"].startswith(want): P.append(f"form says '{f['t']}', slate says '{want}'")
    if g.get("tv") and g["tv"] not in f["t"]: P.append(f"{want}: network should be {g['tv']}")
    if f["o"][:2] != [g["away"], g["home"]]: P.append(f"{want}: options are {f['o']}")
    if ko > now and f["hid"]: P.append(f"{want} is hidden but hasn't kicked off")
    if ko > now and f["h"] and f["h"][1]: P.append(f"heading over {want} is hidden")
    if ko > now:
        h = f["h"][0] if f["h"] else "(none)"; heads.setdefault(h, set()).add(day.strftime("%A, %B %-d"))
        if day.strftime("%A") not in h or day.strftime("%B %-d") not in h: P.append(f"heading '{h}' over {want} should name {day.strftime('%A, %B %-d')}")
for h, ds in heads.items():
    if len(ds) > 1: P.append(f"heading '{h}' covers {' and '.join(sorted(ds))}; one day per heading")
L = G[-1]
if tb != f"Total combined points in {L['away']} at {L['home']}": P.append(f"tiebreaker says '{tb}'")
print("\n".join("FORM: " + x for x in P) if P else f"FORM CHECK: clear ({len(games)} games, {len(heads)} headings)")
sys.exit(1 if P else 0)
