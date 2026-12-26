#!/usr/bin/env python3
"""Board tidiness check (Garret, Dec 25: "Mess. Dont let that happen again").
land.py runs this on every publish and prints its TIDY lines. It never blocks a publish (a lock must always land),
but any TIDY line means: fix it and land again before ending the run. Never prints picks."""
import json, os, sys
from datetime import datetime, timezone, timedelta
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))

def check(s, po, now=None):
    now = now or datetime.now(timezone.utc)
    n = str(s["currentWeek"]); w = s["weeks"][n]; out = []
    words = lambda t: len((t or "").split())
    def cap(what, text, limit):
        if len(text or "") > limit: out.append(f"{what} is {len(text)} characters; keep it under {limit}")
    col = w.get("column") or ""
    final = w.get("status") == "final"
    if words(col) > (190 if final else 125): out.append(f"the column is {words(col)} words; keep it under {180 if final else 120}")
    if words(w.get("columnHead")) > 8: out.append("the column headline is over eight words")
    # stale column: a game ended (kickoff + 3.5h) after the column was written, and it's been an hour
    log = [e for e in s.get("columnLog", []) if e.get("text") == col]
    if col and log and not final:
        at = P(log[-1]["at"])
        done = [g for g in w["games"] if g.get("winner") and P(g["kickoff"]) + timedelta(hours=3.5) > at and now > P(g["kickoff"]) + timedelta(hours=4.5)]
        if done: out.append(f"the column is stale: {len(done)} game(s) went final since it was written; rewrite it")
    if po and str(po.get("week")) == n:
        cap("the Bills box intro", po.get("intro"), 180)
        rows = po.get("rows") or []
        if len(rows) > 3: out.append("the Bills box has more than three rows")
        for r in rows:
            cap(f"Bills box row '{r.get('if','')[:25]}' (if)", r.get("if"), 45); cap(f"Bills box row '{r.get('if','')[:25]}' (then)", r.get("then"), 100)
        cap("the Bills box foot", po.get("foot"), 70)
    cap("the mugshot line", (w.get("face") or {}).get("line"), 90)
    cap("the Lock of the Week reason", (w.get("housePicks") or {}).get("lockWhy"), 110)
    return out

if __name__ == "__main__":
    s = json.load(open(f"{HERE}/data/season.json"))
    if "--stamp" in sys.argv:
        w = s["weeks"][str(s["currentWeek"])]; log = s.setdefault("columnLog", [])
        if w.get("column") and (not log or log[-1].get("text") != w["column"]):
            log.append({"week": s["currentWeek"], "at": datetime.now(timezone.utc).isoformat(), "head": w.get("columnHead", ""), "text": w["column"]}); del log[:-8]
            json.dump(s, open(f"{HERE}/data/season.json", "w"), indent=2, ensure_ascii=False)
        sys.exit(0)
    try: po = json.load(open(f"{HERE}/data/playoff.json"))
    except Exception: po = None
    for x in check(s, po, P(sys.argv[1]) if len(sys.argv) > 1 else None): print("TIDY:", x)
