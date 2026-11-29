#!/usr/bin/env python3
"""Margo's Lake School chart: Lake Erie lake-wide temp on Dec 1 vs Buffalo December snowfall, one dot per year.
Data: data/lake_history.json (NOAA GLERL GLSEA via ERDDAP; ACIS for BUF). Palette: pass a dict to recolor."""
import json, calendar
P = dict(ink="#24170c", soft="#664a2c", rule="#d3b88f", dot="#2f5e3e", hi="#9c3216", now="#cf6f1a")
def rows(path="data/lake_history.json"):
    d = json.load(open(path)); g = d["glsea_erie"]; sn = dict(d["buf_snow_monthly"]["data"])
    out = []
    for y in range(1995, 2026):
        doy = 336 if calendar.isleap(y) else 335
        t = g.get(str(y), {}).get("erie_by_doy", {}).get(str(doy))
        s = sn.get(f"{y}-12")
        try: out.append((y, t * 9 / 5 + 32, float(s)))
        except (TypeError, ValueError): pass
    return out, d
def chart(path="data/lake_history.json", now_f=None, now_label=None, label_years=(2001, 2015, 2014, 2022), p=P):
    R, _ = rows(path)
    W, H, L, Rt, T, B = 360, 262, 38, 14, 30, 44
    x0, x1, y0, y1 = 40, 55, 0, 90
    X = lambda v: L + (v - x0) / (x1 - x0) * (W - L - Rt)
    Y = lambda v: H - B - (v - y0) / (y1 - y0) * (H - T - B)
    f = 'font-family="Archivo,Arial,sans-serif"'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Scatter chart: Lake Erie lake-wide water temperature on December 1 against Buffalo December snowfall, 1995 to 2025. No clear pattern." style="display:block;width:100%;height:auto">']
    for v in range(0, 91, 30):
        s.append(f'<line x1="{L}" x2="{W-Rt}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{p["rule"]}" stroke-width="1"/>')
        s.append(f'<text x="{L-5}" y="{Y(v)+4:.1f}" {f} font-size="11" fill="{p["soft"]}" text-anchor="end">{v}&quot;</text>')
    for v in range(40, 56, 5):
        s.append(f'<text x="{X(v):.1f}" y="{H-B+16}" {f} font-size="11" fill="{p["soft"]}" text-anchor="middle">{v}&deg;</text>')
    s.append(f'<text x="{(L+W-Rt)/2:.0f}" y="{H-8}" {f} font-size="11" font-weight="700" fill="{p["ink"]}" text-anchor="middle">Lake Erie on Dec. 1 (lake-wide average)</text>')
    s.append(f'<text x="{L-30}" y="{T-16}" {f} font-size="11" font-weight="700" fill="{p["ink"]}">Buffalo snow that December</text>')
    if now_f:
        xn = X(min(now_f, x1 - 0.2))
        s.append(f'<line x1="{xn:.1f}" x2="{xn:.1f}" y1="{T+8}" y2="{H-B}" stroke="{p["now"]}" stroke-width="2" stroke-dasharray="4 3"/>')
        s.append(f'<text x="{xn-4:.1f}" y="{Y(42):.1f}" {f} font-size="11" font-weight="800" fill="{p["now"]}" text-anchor="end">{now_label}</text>')
    for y, t, sn in R:
        hi = y in label_years
        s.append(f'<circle cx="{X(t):.1f}" cy="{Y(sn):.1f}" r="{5 if hi else 4}" fill="{p["hi"] if hi else p["dot"]}" fill-opacity="{1 if hi else .7}"/>')
        if hi:
            anchor = "end" if y == 2001 else ("start" if X(t) < W - 70 else "end"); dx = 8 if anchor == "start" else -8
            s.append(f'<text x="{X(t)+dx:.1f}" y="{Y(sn)+4:.1f}" {f} font-size="11" font-weight="700" fill="{p["hi"]}" text-anchor="{anchor}">{y}: {sn:g}&quot;</text>')
    s.append("</svg>")
    return "".join(s)
if __name__ == "__main__":
    print(chart(now_f=53.6, now_label="2026, Nov. 27: 53.6&deg;"))
