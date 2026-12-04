#!/usr/bin/env python3
"""Margo's Lake School 2: Buffalo's first measurable snow (0.1") each season since 1943, as a strip of dots by date.
Data: data/lake_history.json -> buf_snow_firsts (ACIS, BUF). chart(through='YYYY-MM-DD') marks this season's wait."""
import json, datetime as dt
P = dict(ink="#1c2128", soft="#4c5661", rule="#c5ccd3", dot="#1f4d3a", hi="#8f1d2c", now="#5b87a8")
def doy(season, day):
    return (dt.date.fromisoformat(day) - dt.date(int(season[:4]), 7, 1)).days
def chart(through, path="data/lake_history.json", p=P, cur="2026-2027"):
    S = json.load(open(path))["buf_snow_firsts"]["seasons"]
    pts = sorted((doy(s, v["measurable"]), s, v["measurable"]) for s, v in S.items() if v.get("measurable") and s != cur)
    W, H, L, R = 360, 184, 16, 16
    d0, d1 = doy("2000-2001", "2000-10-01"), doy("2000-2001", "2000-12-25")
    X = lambda d: L + (min(max(d, d0), d1) - d0) / (d1 - d0) * (W - L - R)
    f = 'font-family="Archivo,Arial,sans-serif"'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Buffalo first measurable snow date each season since 1943; the latest was December 18, 2015." style="display:block;width:100%;height:auto">']
    base = 120
    for lab, m, day in (("Oct 1", 10, 1), ("Nov 1", 11, 1), ("Dec 1", 12, 1), ("Dec 25", 12, 25)):
        x = X(doy("2000-2001", f"2000-{m:02d}-{day:02d}"))
        s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="34" y2="{base}" stroke="{p["rule"]}"/>')
        s.append(f'<text x="{x:.1f}" y="{base+16}" {f} font-size="11" fill="{p["soft"]}" text-anchor="{'start' if lab=='Oct 1' else ('end' if lab=='Dec 25' else 'middle')}">{lab}</text>')
    stack = {}
    for d, sea, day in pts:
        k = round(X(d) / 7); n = stack.get(k, 0); stack[k] = n + 1
        hi = d >= doy("2000-2001", "2000-11-29")
        s.append(f'<circle cx="{X(d):.1f}" cy="{base-6-n*7:.1f}" r="3.2" fill="{p["hi"] if hi else p["dot"]}" fill-opacity="{1 if hi else .65}"/>')
    x15 = X(pts[-1][0])
    s.append(f'<text x="{x15:.1f}" y="{base-16:.1f}" {f} font-size="11" font-weight="800" fill="{p["hi"]}" text-anchor="middle">2015: Dec 18</text>')
    xn = X(doy(cur, through))
    s.append(f'<line x1="{xn:.1f}" x2="{xn:.1f}" y1="26" y2="{base}" stroke="{p["now"]}" stroke-width="2" stroke-dasharray="4 3"/>')
    s.append(f'<text x="{xn-4:.1f}" y="22" {f} font-size="11" font-weight="800" fill="{p["now"]}" text-anchor="end">This year: nothing yet</text>')
    s.append(f'<text x="{L}" y="{H-22}" {f} font-size="11" font-weight="700" fill="{p["ink"]}">Buffalo&rsquo;s first measurable snow, every season since 1943</text>')
    s.append(f'<text x="{L}" y="{H-6}" {f} font-size="10" fill="{p["soft"]}">One dot per season. Red: the latest starts, Nov. 29 or later.</text>')
    s.append('</svg>')
    return "".join(s)
if __name__ == "__main__":
    import sys; print(chart(sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()))
