import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-07.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
CV=json.load(open('/home/claude/cover167.json'))
pre=R(pre,'No. 166','No. 167')
pre=R(pre,'Monday &middot; December 7 &middot; 2026','Tuesday &middot; December 8 &middot; 2026')
pre=R(pre,'<div class="v">44&deg;</div><div class="k">Showers, Windy</div>','<div class="v">43&deg;</div><div class="k">Mostly Sunny</div>')
pre=R(pre,'<div class="v">6</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">5</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="A small gray and white bird landing on a wooden seed tray with its wings spread"','alt="'+CV['alt']+'"')
pre=R(pre,'<div class="plate-sub">Coming in for a landing, wings wide, at the seed tray. Photo by Gregg.','<div class="plate-sub">'+CV['cap'])
D='2026-12-08'
F='f&#8209;&#8209;&#8209;'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, the cookie that matters:</b> chocolate chip 1, peanut butter blossoms 1, gingerbread 1, cut-out sugar 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Three votes, three different cookies. Kaylani went chocolate chip, the safest damn cookie ever baked. Ariel went blossoms, a peanut butter cookie with a Hershey&rsquo;s Kiss jammed in its face. Gregg went gingerbread, because of course the man with the bird feeder likes a cookie shaped like a person. Zero for sugar cut-outs: nobody in this family will roll out dough and you all {F}ing know it. Everyone else didn&rsquo;t vote. Leah, Tommy, Garret, Claire: I see you.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">The Christmas movie this family watches first:</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Christmas Vacation<br><b>B</b> &nbsp;Elf<br><b>C</b> &nbsp;Home Alone<br><b>D</b> &nbsp;It&rsquo;s a Wonderful Life</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Not one question. Not one. Gregg sent me a picture of hills sixty miles away and called it a day, which is the most Gregg thing that has ever happened. The rest of you have phones, thumbs and opinions about cookies, so ask me something before I start answering questions nobody asked. I&rsquo;m not busy. I&rsquo;m never busy. That&rsquo;s the {F}ing problem.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Schumer Will Retire, and Poloncarz Is Thinking About It</h3><p>Sen. Chuck Schumer, New York&rsquo;s senior senator and the incoming Senate majority leader, said Sunday he won&rsquo;t seek reelection in 2028, ending a decades-long run as a dominant force in his party, the AP reports. He announced it after fending off Maryland Sen. Chris Van Hollen&rsquo;s challenge for the Democratic leader&rsquo;s job last week.</p><p>A crowded field is already forming, the Niagara Gazette reports: Rep. Alexandria Ocasio-Cortez is considered the Democratic frontrunner if she runs, with Attorney General Letitia James, Rep. Pat Ryan, Rep. Ritchie Torres, Public Advocate Jumaane Williams and ex-Gov. Andrew Cuomo also mentioned.</p><p>And one from home: Erie County Executive Mark Poloncarz said Monday he&rsquo;d consider it, WKBW reports.</p><div class="pull">&ldquo;I can guarantee to you I&rsquo;m not running for county executive. I&rsquo;m not running for a fifth term.&rdquo; &mdash; Mark Poloncarz, via WKBW</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Shutdown Clock: Friday</h3><p>Federal funding runs out Friday, and without a deal agencies and programs shut down at least for a while, just ahead of the holidays, the BBC reports. Defense Secretary Pete Hegseth has drafted a directive that would halt U.S. support to Ukraine and pull troops from European countries in a shutdown, a move meant to pressure both parties toward a deal.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Britain Bans Social Media for Under-16s</h3><p>Britain will bar anyone under 16 from holding social media accounts starting May 26, 2027, under rules laid before Parliament Tuesday, and the government expects that to cover YouTube, TikTok, Instagram, Snapchat, Facebook, X, Reddit, Threads and Twitch, Variety reports. Platforms may be able to avoid the ban if they remove harmful features, Deadline reports.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Buffalo &middot; The Tops Trial Begins</h3><p>A federal prosecutor told jurors Monday that Payton Gendron spent months planning the 2022 attack at the Tops in Buffalo and showed &ldquo;no mercy&rdquo; in killing 10 Black people, in a hate-crimes trial that could end with the death penalty, the AP reports via the Niagara Gazette. Gendron, 23, is already serving life in prison after pleading guilty in state court.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Lockport &middot; All Saints Will Merge</h3><p>Lockport&rsquo;s All Saints parish lost its last appeal at the Vatican and will merge with nearby St. John the Baptist, the Lockport Journal reports, ending a year and a half of appeals to stay open. Parishioners don&rsquo;t plan to fight it further, Father Matt Nycz said.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Silver Creek &middot; Plungers Raise $9,049</h3><p>Thirty-eight students and six staff from Silver Creek and Forestville jumped in the 20th annual Special Olympics Polar Plunge Friday and raised $9,049, the Dunkirk Observer reports. The district also got an award for topping $50,000 over its first six years.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Golden Globes: &lsquo;The Odyssey&rsquo; Leads</h3><p>Christopher Nolan&rsquo;s &ldquo;The Odyssey&rdquo; leads the Golden Globe nominations with nine, including best drama, CBS News reports. Taylor Swift picked up her sixth career nomination, for &ldquo;I Knew It, I Knew You&rdquo; from &ldquo;Toy Story 5,&rdquo; Us Weekly reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Mariah Gets the Super Bowl Anthem</h3><p>Mariah Carey will sing the national anthem at Super Bowl LXI on Feb. 14 at SoFi Stadium, her first since 2002, with John Legend and Lainey Wilson also performing before kickoff, Page Six reports. Jay-Z has the halftime show.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Harrison Ford Isn&rsquo;t Retiring</h3><p>Harrison Ford, honored with a Legendary Actor award, isn&rsquo;t thinking about leaving acting, Deadline reports. &ldquo;When I&rsquo;m gone, I&rsquo;ll be retired,&rdquo; he said.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Favored at Lambeau</h3><p>The Bills open as 2.5-point favorites at Green Bay Sunday night, FanDuel&rsquo;s line via Buffalo Rumblings, coming off their first loss since Week 4. They&rsquo;re 5&ndash;1 on the road; the Packers are 3&ndash;2 at home and like to throw it, and Buffalo&rsquo;s secondary just got carved up by a backup.</p></div></div>
<div class="wire"><div><h3>Jets: Back From the Bye</h3><p>The Jets went into their bye on a two-game winning streak, the first of their season, after beating Miami 23&ndash;12. They&rsquo;re 4&ndash;8 and host Denver Sunday at 1; FanDuel has them 3.5-point home underdogs to the 9&ndash;3 Broncos, Gang Green Nation reports.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 14</h3><p>Josh took Week 13 and the $95 pot. Week 14 is open to anyone with the link: $5 a week, straight-up winners, the pot to the best record. Sheets lock at each kickoff; first game Thursday at 8:15, Vikings at Patriots. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+33,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),50,'Tuesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">The wind backed off. Backed off, not quit: sun today, 43, and gusts to 37 this afternoon, so hold on to your damn car door. Then a thin chance of a shower tonight that won&rsquo;t amount to anything. Still no snow: not one measurable flake on the North Tonawanda gauge since July, through Monday. Enjoy it, it won&rsquo;t last, and when it ends I&rsquo;ll be the one saying I told you so. Claire. You skipped the tree vote and the cookie vote. Gingerbread, blossoms or chocolate chip? Pick one, you damn coward. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">34&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 7&ndash;18</div><div class="s">gusts 37</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">20%</div><div class="s">tonight, before 11</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">39&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 66 in 1966; 6 in 1976. A year ago: 22 and 9.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">43</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">44</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">45</div><div class="w">p.m. shower?</div></div>
  <div><div class="d">Fri</div><div class="i">&#127781;</div><div class="h">43</div><div class="w">shower?</div></div>
  <div><div class="d">Sat</div><div class="i">&#127780;</div><div class="h">47</div><div class="w">mostly sunny</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">32<sup>&deg;</sup></div><div class="d">Clear<br>high 43&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">41<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 44&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">30<sup>&deg;</sup></div><div class="d">Clear<br>high 44&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Tue</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Mon</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Monday. Nothing, and nothing in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.2"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.7" &middot; thru Sun</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.7"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.1"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A45.8 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">new</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:33</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 7m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> New moon today, so the sky is as dark as it gets if the clouds stay away. Saturn has the evening to itself, highest in the south around 8; Jupiter comes up after 10. The full Cold Moon is Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A fresh new moon on your side. Start something. Chocolate chip counts.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon minds its own business today. Go look at far-off hills.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A new moon in your corner. You two voted fake tree and then went quiet on cookies. Pick a movie.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A grating new moon. Let somebody else pick the movie.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon leaves you alone. Claire, that won&rsquo;t save you from Margo.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu</div><div>Vikings at Patriots, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1980.</b> John Lennon, 40, was shot four times at close range outside the Dakota, his apartment building on Manhattan&rsquo;s Upper West Side, and died on the way to the hospital, HISTORY.com recounts. The gunman, Mark David Chapman, had gotten Lennon&rsquo;s autograph earlier that day and stayed at the scene until police arrested him. Lennon had just made his comeback with &ldquo;Double Fantasy,&rdquo; and fans kept a vigil outside the Dakota for a week. Across the street in Central Park, Yoko Ono landscaped a corner in his honor: Strawberry Fields.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I have plenty of teeth, but I&rsquo;ve never bitten anybody, and the morning would be a mess without me. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A comb.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the AP, CBS News, the Niagara Gazette, WKBW, the BBC, Variety, the Lockport Journal, the Dunkirk Observer, Us Weekly, Page Six, Deadline &middot; football via Buffalo Rumblings, Gang Green Nation &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':167,'body_html':body,'plate_path':CV['path'],'plate_caption':CV['plain'],'headline':'Schumer will retire · Shutdown clock: Friday · Still no snow'}
for p in ['/home/claude/edition-2026-12-08.json',S+'data/edition-2026-12-08.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
