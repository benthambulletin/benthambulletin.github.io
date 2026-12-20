#!/usr/bin/env python3
"""Lake School Lesson 4 chart: Buffalo's average snowfall by month, Oct-Apr, seasons 1994-95 to 2024-25 (ACIS, BUF airport).
Data: data/lake_history.json buf_snow_monthly (T counted as 0)."""
import json, statistics
P = dict(ink="#1c2128", soft="#4c5661", rule="#c5ccd3", early="#1f4d3a", late="#5b87a8")
M = [('10','Oct'),('11','Nov'),('12','Dec'),('01','Jan'),('02','Feb'),('03','Mar'),('04','Apr')]
def avgs(path="data/lake_history.json"):
    data = dict(json.load(open(path))['buf_snow_monthly']['data'])
    def v(x):
        if x == 'T': return 0.0
        try: return float(x)
        except (TypeError, ValueError): return None
    S = []
    for y in range(1994, 2025):
        r = {m: v(data.get(f"{y if m in ('10','11','12') else y+1}-{m}")) for m, _ in M}
        if None not in r.values(): S.append(r)
    return {m: statistics.mean(r[m] for r in S) for m, _ in M}, len(S)
def chart(path="data/lake_history.json", p=P):
    A, n = avgs(path)
    W, H, L, R, T, B = 360, 230, 34, 10, 34, 30
    bw = (W - L - R) / len(M)
    Y = lambda v: H - B - v / 30 * (H - T - B)
    f = 'font-family="Archivo,Arial,sans-serif"'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bar chart: Buffalo average snowfall by month, October to April, {n} winters. January is the biggest month at about 28 inches; about two-thirds of a winter\'s snow falls after New Year\'s." style="display:block;width:100%;height:auto">']
    for v in (0, 10, 20, 30):
        s.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{p["rule"]}" stroke-width="1"/>')
        s.append(f'<text x="{L-5}" y="{Y(v)+4:.1f}" {f} font-size="11" fill="{p["soft"]}" text-anchor="end">{v}&quot;</text>')
    for i, (m, lab) in enumerate(M):
        x = L + i * bw + 5; h = Y(0) - Y(A[m]); c = p["early"] if m in ('10','11','12') else p["late"]
        s.append(f'<rect x="{x:.1f}" y="{Y(A[m]):.1f}" width="{bw-10:.1f}" height="{h:.1f}" fill="{c}"/>')
        s.append(f'<text x="{x+(bw-10)/2:.1f}" y="{Y(A[m])-4:.1f}" {f} font-size="11" font-weight="700" fill="{p["ink"]}" text-anchor="middle">{A[m]:.0f}&quot;</text>')
        s.append(f'<text x="{x+(bw-10)/2:.1f}" y="{H-B+15}" {f} font-size="11" fill="{p["soft"]}" text-anchor="middle">{lab}</text>')
    xs = L + 3 * bw
    s.append(f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{T-6}" y2="{Y(0):.1f}" stroke="{p["ink"]}" stroke-width="1" stroke-dasharray="3 3"/>')
    tot = sum(A.values()); late = sum(A[m] for m in ('01','02','03','04'))
    s.append(f'<text x="{xs+5:.1f}" y="{T-10}" {f} font-size="11" font-weight="800" fill="{p["late"]}">After New Year&rsquo;s: {late/tot*100:.0f}%</text>')
    s.append(f'<text x="{xs-5:.1f}" y="{T-10}" {f} font-size="11" font-weight="800" fill="{p["early"]}" text-anchor="end">Before: {(tot-late)/tot*100:.0f}%</text>')
    s.append('</svg>')
    return '\n'.join(s), A, n
if __name__ == '__main__':
    svg, A, n = chart(); print(n, {k: round(v, 1) for k, v in A.items()})
