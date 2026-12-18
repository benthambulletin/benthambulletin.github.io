import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-17.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'




from PIL import Image

from PIL import Image

from PIL import Image

from PIL import Image
pre=R(pre,'No. 176','No. 177')
pre=R(pre,'Thursday &middot; December 17 &middot; 2026','Friday &middot; December 18 &middot; 2026')
pre=R(pre,'<div class="v">38&deg;</div><div class="k">Mostly Cloudy</div>','<div class="v">39&deg;</div><div class="k">Rain, Snow</div>')
pre=R(pre,'<div class="v">2</div><div class="k">Days to Bears&ndash;Bills</div>','<div class="v">1</div><div class="k">Day to Bears&ndash;Bills</div>')
pre=R(pre,'alt="Luka, 3, in a gray work respirator much too big for him, looking up at the camera"','alt="Luka, 3, grinning over his shoulder at the camera"')
pre=R(pre,'<div class="plate-sub">Luka, 3, suited up in a respirator built for a grown man.','<div class="plate-sub">Luka, 3, caught in the middle of something he has no intention of explaining.')
D='2026-12-18'
import os
if os.path.exists(S+'spool/next/plate.jpg'): Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate177.jpg',quality=88)
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, when the presents get opened:</b> all of them Christmas morning 3, one on Christmas Eve and the rest in the morning 1.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Ariel, Kaylani and Leah hold the line for Christmas morning. Gregg wants one on the Eve, which is how a grown man gets a pair of socks a night early and calls it tradition.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas dinner: what&rsquo;s the main event?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Ham<br><b>B</b> &nbsp;Turkey, again<br><b>C</b> &nbsp;Roast beef or prime rib<br><b>D</b> &nbsp;Lasagna, and don&rsquo;t argue</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani writes:</b> Well if I remember correctly, chocolate chip was not one of your options, so I had to pick the damn sugar cookie.</p>
<p><b>Margo:</b> I checked, and you&rsquo;re right. Chocolate chip wasn&rsquo;t on the Dec. 1 ballot. So you didn&rsquo;t flip; you voted under duress. I&rsquo;ll take that one. But you had a write-in box called this entire newspaper and you didn&rsquo;t use it, so don&rsquo;t act like a political prisoner. And notice you only came back to argue the cookie. Not the Bills game you turned off down 17. Not the Jan. 6 feast day you dug up to keep the lights on. Just the cookie. Fine. Chocolate chip. Bring a tin Christmas Day and we&rsquo;ll see if it was worth the fight.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Update</span><h3>Congress Overrides the Epstein Veto</h3>
<p>Congress overrode President Trump&rsquo;s veto of the second Epstein files bill on Thursday, less than a day after he issued it, and the bill became law immediately, the BBC reports. The House voted 415 to 5 and the Senate 98 to 1, well past the two-thirds both needed; all six no votes were Republicans, CBS News reports. It is the first veto override of Trump&rsquo;s second term.</p>
<p>The law lets Epstein survivors, members of Congress and state attorneys general sue the Justice Department over files they believe were wrongly withheld or blacked out. Trump called the override &ldquo;not surprising&rdquo; and said he has &ldquo;nothing to hide,&rdquo; and Attorney General Todd Blanche signaled the administration could challenge the law in court, the BBC reports.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>Lutnick Grilled Over Nvidia Chips</h3><p>Commerce Secretary Howard Lutnick rejected blame Thursday for advanced Nvidia AI chips being smuggled into China, in a three-hour Senate Banking Committee hearing where he faced calls to resign, the BBC reports. He acknowledged that &ldquo;smuggling happens&rdquo; but said he had worked to close loopholes, and pushed back on claims he was too slow to blacklist Megaspeed, a Singapore company suspected of funneling the chips.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Niagara Falls &middot; Five Puppies Dumped on Goat Island</h3><p>State Park Police found five abandoned Belgian Malinois, all under a year old, crossing the road near Three Sisters Island on Goat Island Tuesday night, and Niagara Falls Animal Control is investigating it as animal cruelty, WKBW reports. The Niagara SPCA has waived adoption fees for the five, and for all its adult dogs and cats.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Orchard Park &middot; A Monument to the Shovelers</h3><p>The Bills are putting up a new monument in Hammer&rsquo;s Lot to honor the fans who&rsquo;ve shoveled snow out of Highmark Stadium&rsquo;s seats, WGRZ reports.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Brockport &middot; The Bus Comes Back</h3><p>RTS will restore bus service to SUNY Brockport for the spring 2027 semester, the college announced, Rochester First reports. The route will run between the RTS Transit Center and campus, with stops at the Brockport Park &amp; Ride and the Brockport Wegmans.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>James Taylor&rsquo;s House Burns</h3><p>James Taylor, 78, said a fire destroyed his family&rsquo;s home in western Massachusetts earlier this month, &ldquo;a total loss,&rdquo; most likely an electrical fire involving the power line through the woods, Billboard reports. He and his family were at a Boston Symphony Orchestra holiday party when an orchestra member who is also a volunteer firefighter pulled them aside with the news.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Joy Behar Steps Back</h3><p>Joy Behar told &ldquo;The View&rdquo; audience Thursday that she&rsquo;s stepping back from co-hosting while she recovers from a shoulder injury from a fall in September. &ldquo;I&rsquo;ll be here once in a while, but not every day,&rdquo; she said, Deadline reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Elton John, Billion-Stream Club</h3><p>Elton John played a free, invite-only show in London on Thursday for his most devoted Spotify listeners: all six of his songs that have passed a billion streams, plus a handful of classics, Billboard reports. Lola Young joined him for a surprise &ldquo;Don&rsquo;t Go Breaking My Heart&rdquo; duet, Rolling Stone reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Saturday, 8:20</h3><p>The Bills host the Bears tomorrow night at Highmark Stadium. Margo has the game-night weather in the Weekend Outlook.</p></div></div>
<div class="wire"><div><h3>Jets: Defending the Blitz</h3><p>The all-out blitz the Jets called in the final minute against Denver, which gave up a 37-yard completion, was a defensible call that didn&rsquo;t work, Gang Green Nation argues; coach Aaron Glenn is 7&ndash;23 near the end of his second season. The Jets, 4&ndash;9, are at Arizona Sunday at 4:05.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+41,16*60+42)
erie=erie_block(json.load(open(S+'data/climate.json')),47,'Thursday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Record day, maybe. Rain and snow showers this morning, 39, and the weather service says less than half an inch could stick. Buffalo hasn&rsquo;t had a measurable flake all season. Get to midnight clean and this is the latest first snow here since at least 1943, beating 2015. I&rsquo;ve waited three weeks to say that, so if one f&#8209;&#8209;&#8209;ing tenth of an inch lands on the airport gauge this morning, I&rsquo;m going to take it personally. Leah, Bills or Bears tomorrow night, and by how much? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">24&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 8&ndash;15</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain/Snow</div><div class="v">70%</div><div class="s">before 11 a.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">36&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 58 in 1967; 4 in 1973. A year ago: 54 and 30, with a little rain.</div>
<div class="touch-head" style="margin-top:1.1rem">The Weekend &middot; Margo</div>
<p>Saturday is gray and mostly dry, 35 around Buffalo, 37 in Dunkirk after a few morning flakes, 34 in Scottsville. Then the game: a coin-flip chance of snow showers from 7 p.m. on around Buffalo, turning to rain and snow overnight, so dress for Orchard Park like you mean it and park where you can get out. Sunday turns sloppy, rain and snow showers likely, 41 to 43 across the board, with a southwest wind gusting past 30 in Buffalo and Dunkirk. Lake Erie gets ugly Sunday, so stay off the breakwall. Monday dries out at 42, and Tuesday the forecast says 52. In December. Don&rsquo;t ask me, I just read it.</p>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Fri</div><div class="i">&#127783;</div><div class="h">39</div><div class="w">rain, snow</div></div>
  <div><div class="d">Sat</div><div class="i">&#9729;&#65039;</div><div class="h">35</div><div class="w">mostly cloudy</div></div>
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">41</div><div class="w">rain, snow</div></div>
  <div><div class="d">Mon</div><div class="i">&#9925;</div><div class="h">42</div><div class="w">partly sunny</div></div>
  <div><div class="d">Tue</div><div class="i">&#9925;</div><div class="h">52</div><div class="w">partly sunny</div></div>
</div>
<div class="line"><span class="lbl t">Christmas travel</span> The forecast doesn&rsquo;t reach Christmas Eve yet. The weather service says it is watching a storm system, not yet formed, that may bring impacts to the central and eastern U.S. next week leading up to Christmas, with heavy rain, heavy snow and gusty winds all possible. More every morning until you&rsquo;re there.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">36<sup>&deg;</sup></div><div class="d">Wet<br>high 39&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">37<sup>&deg;</sup></div><div class="d">Cloudy<br>high 38&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">36<sup>&deg;</sup></div><div class="d">Cloudy<br>high 39&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">47<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Thu</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Thu</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Thursday.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 16.0"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 21.8"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 21.8"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.5<sup>"</sup></div><div class="d">normal 20.1"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A14.0 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">65% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:41</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">&frac13; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A fattening moon, two-thirds lit, in Pisces, up since 12:38 p.m. and down at 2:28 a.m. Saturn rides high in the south around 7; Jupiter clears the eastern horizon at 9:28. Full Cold Moon Wednesday. The shortest day of the year is Monday.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon is still yours today, and it likes your arguments. Win one.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A prickly moon again. Open one present early if you must, but only one.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Your sky is friendly and the messages land. Make the call you&rsquo;ve been putting off.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Nothing in the sky aimed your way. Lists, wrapping paper, quiet.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon leaves you be. Keep your plans to yourself until Sunday.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Mon 21</div><div>Shortest day of the year</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park</div></div>
<div class="calnote">Migraine log: Gregg, four days ago (Monday). December so far: Gregg 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1865.</b> Secretary of State William Seward certified that the 13th Amendment had been ratified, abolishing slavery in the United States, the National Archives records. Lincoln, who had pushed the amendment through the House that January, didn&rsquo;t live to see it; he was killed in April. Georgia was the 27th state to ratify, on Dec. 6, putting it over the three-fourths it needed.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I&rsquo;m the longest night of the year, I come every December, and on Monday I&rsquo;m all yours. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> The winter solstice.</div>
<div class="s">Forecast, lake temperatures, radar and the national outlook per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, CBS News, WKBW, WGRZ, Rochester First, Billboard, Deadline, Rolling Stone &middot; football via Sportradar, Gang Green Nation &middot; On This Day per the National Archives &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':177,'body_html':body,'plate_path':'/home/claude/plate177.jpg','plate_caption':"Luka, 3, caught in the middle of something he has no intention of explaining.",'headline':'Congress overrides Trump’s Epstein veto · Snow record on the line'}
for p in ['/home/claude/edition-2026-12-18.json',S+'data/edition-2026-12-18.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
