"""The AFC playoff picture, Mondays in The Gridiron (Garret, Dec 4: "yes to the playoff picture").
Drawn from Sportradar standings (fetch_sports_data, data_type "standings", league "nfl") checked that morning.

    from playoff_chart import playoff_block
    html = playoff_block(standings_list, games_left=5, label="AFC playoff picture, through Sunday")

`standings_list` is the tool's "standings" array (all 32 teams). Seeds come from Sportradar's own
conference rank, so the chart never invents a tiebreaker. Returns a label line plus an inline svg.
"""

def _rec(t):
    r = f"{t['wins']}&ndash;{t['losses']}"
    return r + (f"&ndash;{t['ties']}" if t.get('ties') else '')

def playoff_block(standings, games_left, label="AFC playoff picture", conf="AFC", show=9):
    afc = sorted([t for t in standings if t['conference'] == conf], key=lambda t: t['rank']['conference'])[:show]
    W, rowh, top = 340, 24, 8
    H = top + rowh * len(afc) + 26
    F = 'font-family="Archivo,Arial,sans-serif"'
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{conf} playoff seeds" style="display:block;width:100%;height:auto;margin:.4rem 0 .2rem">']
    maxw = max(t['wins'] for t in afc) or 1
    for i, t in enumerate(afc):
        y = top + i * rowh
        seed = t['rank']['conference']
        bills = t['team']['abbreviation'] == 'BUF'
        divwin = t['rank'].get('division') == 1
        if bills:
            o.append(f'<rect x="0" y="{y}" width="{W}" height="{rowh}" fill="#8f1d2c" opacity=".09"/>')
        if seed == 8:
            o.append(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="#1c2128" stroke-width="1.2" stroke-dasharray="4 3"/>')
        col = '#8f1d2c' if bills else '#1c2128'
        o.append(f'<text x="10" y="{y+16}" {F} font-size="12" font-weight="800" fill="#5b87a8">{seed}</text>')
        name = t['team']['name'].split()[-1]
        o.append(f'<text x="30" y="{y+16}" font-family="Lora,Georgia,serif" font-size="13" font-weight="{700 if bills else 400}" fill="{col}">{name}</text>')
        if divwin and seed <= 4:
            o.append(f'<text x="112" y="{y+16}" {F} font-size="8" fill="#1f4d3a" letter-spacing=".6">DIV LEADER</text>')
        bw = 110 * t['wins'] / maxw
        o.append(f'<rect x="172" y="{y+7}" width="{bw:.1f}" height="11" rx="2" fill="{col}" opacity="{.85 if bills else .35}"/>')
        o.append(f'<text x="{W-6}" y="{y+16}" text-anchor="end" {F} font-size="12" font-weight="700" fill="{col}">{_rec(t)}</text>')
    o.append(f'<text x="{W-2}" y="{H-6}" text-anchor="end" {F} font-size="8" fill="#4c5661" letter-spacing=".6">BARS: WINS &middot; DASHED LINE: PLAYOFF CUT &middot; {games_left} LEFT</text>')
    o.append('</svg>')
    return f'<div class="line"><span class="lbl t">{label}</span></div>' + ''.join(o)
