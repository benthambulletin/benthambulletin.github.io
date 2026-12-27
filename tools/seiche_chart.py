#!/usr/bin/env python3
"""Lake School Lesson 5 chart: Lake Erie's tilt (Buffalo gauge minus Toledo, feet), Dec 24-26, 2026.
Data: NOAA CO-OPS readings kept by the morning feed, saved in data/spotlight/seiche-2026-12.json (times GMT)."""
import json, datetime as dt
P = dict(ink="#1c2128", soft="#4c5661", rule="#c5ccd3", water="#5b87a8", red="#8f1d2c")
def chart(path="/home/claude/site/data/spotlight/seiche-2026-12.json", p=P):
    d = json.load(open(path)); t0 = dt.datetime(2026, 12, 24); t1 = dt.datetime(2026, 12, 26, 18)
    pts = []
    for k, b, t in zip(d['k'], d['b'], d['t']):
        x = dt.datetime.strptime(k, '%Y-%m-%d %H:%M') - dt.timedelta(hours=5)
        if t0 <= x <= t1: pts.append((x, b - t))
    W, H, L, R, T, B = 360, 236, 30, 8, 44, 34
    X = lambda x: L + (x - t0) / (t1 - t0) * (W - L - R)
    Y = lambda v: H - B - (v + 1) / 8.6 * (H - T - B)
    f = 'font-family="Archivo,Arial,sans-serif"'
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Line chart: how much higher Lake Erie stood at Buffalo than at Toledo, December 24 to 26. It climbed to about 7 feet twice, around midday Thursday and Friday afternoon." style="display:block;width:100%;height:auto">']
    for v in (0, 2, 4, 6):
        s.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{p["ink"] if v==0 else p["rule"]}" stroke-width="1"/>')
        s.append(f'<text x="{L-5}" y="{Y(v)+4:.1f}" {f} font-size="11" fill="{p["soft"]}" text-anchor="end">{"level" if v==0 else str(v)+" ft"}</text>')
    line = ' '.join(f'{X(x):.1f},{Y(v):.1f}' for x, v in pts[::2])
    s.append(f'<polygon points="{X(pts[0][0]):.1f},{Y(0):.1f} {line} {X(pts[-1][0]):.1f},{Y(0):.1f}" fill="{p["water"]}" opacity=".28"/>')
    s.append(f'<polyline points="{line}" fill="none" stroke="{p["water"]}" stroke-width="2.2"/>')
    mid = dt.datetime(2026, 12, 25)
    peaks = [max((q for q in pts if q[0] < mid), key=lambda q: q[1]), max((q for q in pts if q[0] >= mid), key=lambda q: q[1])]
    for x, v in peaks:
        s.append(f'<circle cx="{X(x):.1f}" cy="{Y(v):.1f}" r="4" fill="{p["red"]}"/>')
        s.append(f'<text x="{X(x):.1f}" y="{Y(v)-20:.1f}" {f} font-size="12" font-weight="800" fill="{p["red"]}" text-anchor="middle">{v:.1f} feet</text>')
        h = x.strftime('%I:%M').lstrip('0') + (' a.m.' if x.hour < 12 else ' p.m.')
        s.append(f'<text x="{X(x):.1f}" y="{Y(v)-8:.1f}" {f} font-size="10.5" fill="{p["soft"]}" text-anchor="middle">{x.strftime("%A")}, {h}</text>')
    for i, lab in enumerate(('Christmas Eve', 'Christmas', 'Saturday')):
        a = t0 + dt.timedelta(days=i); e = min(a + dt.timedelta(days=1), t1)
        if i: s.append(f'<line x1="{X(a):.1f}" x2="{X(a):.1f}" y1="{T:.1f}" y2="{H-B+4}" stroke="{p["rule"]}" stroke-width="1" stroke-dasharray="3 3"/>')
        s.append(f'<text x="{(X(a)+X(e))/2:.1f}" y="{H-B+18}" {f} font-size="11" font-weight="700" fill="{p["ink"]}" text-anchor="middle">{lab}</text>')
    s.append('</svg>')
    return '\n'.join(s), peaks
if __name__ == '__main__':
    print(chart()[1])
