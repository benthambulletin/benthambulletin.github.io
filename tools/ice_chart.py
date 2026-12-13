#!/usr/bin/env python3
"""Margo's Lake School, Lesson 3: Lake Erie's peak ice cover each winter since 1973 (NOAA GLERL).
Winters are labeled by the year they end (2026 = winter 2025-26). Bars under 50% in cranberry."""
import json
P = dict(ink="#1c2128", soft="#4c5661", rule="#c5ccd3", bar="#5b87a8", lo="#8f1d2c")
def chart(path="data/lake_history.json", p=P):
    y = json.load(open(path))["erie_ice"]["years"]
    R = sorted((int(k), v["max_pct"]) for k, v in y.items() if v.get("max_pct") is not None)
    W, H, L, Rt, T, B = 360, 200, 34, 6, 30, 34
    n = len(R); bw = (W - L - Rt) / n
    Y = lambda v: H - B - v / 100 * (H - T - B)
    f = 'font-family="Archivo,Arial,sans-serif"'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bar chart: Lake Erie peak ice cover each winter, 1973 to 2026. Most winters reach 90 percent or more; ten fell short of half." style="display:block;width:100%;height:auto">']
    for v in (0, 50, 100):
        s.append(f'<line x1="{L}" x2="{W-Rt}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{p["rule"]}" stroke-width="1"/>')
        s.append(f'<text x="{L-5}" y="{Y(v)+4:.1f}" {f} font-size="11" fill="{p["soft"]}" text-anchor="end">{v}%</text>')
    last = R[-1][0]
    for i, (yr, v) in enumerate(R):
        x = L + i * bw
        s.append(f'<rect x="{x+.6:.1f}" y="{Y(v):.1f}" width="{bw-1.2:.1f}" height="{Y(0)-Y(v):.1f}" fill="{p["lo"] if v < 50 else p["bar"]}"/>')
        if yr in (1973, 1990, 2010, last):
            anc = "end" if yr == last else "middle"; xx = x + bw if yr == last else x + bw / 2
            s.append(f'<text x="{xx:.1f}" y="{H-B+15}" {f} font-size="11" fill="{p["soft"]}" text-anchor="{anc}">{yr}</text>')
        if yr == 1998:
            s.append(f'<text x="{x+bw/2:.1f}" y="{Y(v)-5:.1f}" {f} font-size="11" font-weight="700" fill="{p["lo"]}" text-anchor="middle">5%</text>')
    s.append(f'<text x="{L}" y="{T-12}" {f} font-size="11" font-weight="700" fill="{p["ink"]}">Lake Erie&rsquo;s peak ice cover, each winter</text>')
    s.append(f'<text x="{W-Rt}" y="{H-4}" {f} font-size="10" fill="{p["soft"]}" text-anchor="end">red: never got to half frozen</text>')
    s.append('</svg>')
    return "".join(s)
