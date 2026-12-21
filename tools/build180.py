import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-20.json'))['body_html']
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



pre=R(pre,'No. 179','No. 180')
pre=R(pre,'Sunday &middot; December 20 &middot; 2026','Monday &middot; December 21 &middot; 2026')
pre=R(pre,'<div class="v">42&deg;</div><div class="k">Showers</div>','<div class="v">40&deg;</div><div class="k">Mostly Sunny</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to the solstice</div>','<div class="v">2</div><div class="k">Days to the Cold Moon</div>')
pre=R(pre,'alt="The Dunkirk Steam Station, a red brick power plant with twin stacks, across the harbor from City Pier"','alt="The stones of Stonehenge in silhouette against a winter sunset, the sun bursting between two stones"')
CAP="Sunset at Stonehenge, which faces the winter solstice sunset, photographed Dec. 19, 2009 (file photo). Photo: Peter Trimming, CC BY 2.0"
pre=R(pre,'<div class="plate-sub">The Dunkirk Steam Station, where Gregg started work 50 years ago today, seen from City Pier in 2019 (file photo). Photo: Andre Carrotflower, CC BY-SA 4.0','<div class="plate-sub">'+CAP)
D='2026-12-21'
SOL=open(S+'data/spotlight/solstice.html').read()
CO='https://tally.so/r/gbGYaN?poll=callout-2026-12-21'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, when Christmas morning really starts:</b> before 6, 2 (Gregg, Tommy); 7 to 8, 1 (Kaylani); after 8, 1 (Ariel).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg and Tommy are up before the sun, Ariel sleeps till the ham&rsquo;s warm. Somebody&rsquo;s getting woken up, and it isn&rsquo;t Gregg or Tommy.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">The Christmas Eve fish: how should it be done?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Fried<br><b>B</b> &nbsp;Baked<br><b>C</b> &nbsp;Shrimp only<br><b>D</b> &nbsp;Skip the fish</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Tommy answers</b> (asked Sunday what he&rsquo;s bringing to Dunkirk on Christmas Eve): &ldquo;I&rsquo;m frying the fish on Christmas Eve in my own &lsquo;special oils&rsquo; since Brad isn&rsquo;t coming.&rdquo;</p>
<p><b>Margo:</b> &ldquo;Special oils.&rdquo; In quotes. Your own quotes, Tommy, which means even you don&rsquo;t trust them. Brad bails and suddenly you&rsquo;re the fish man with a secret recipe. Fine. I want a report on that fish by Saturday, and I&rsquo;m polling the family on it today, so you&rsquo;re cooking in front of a jury.</p>
<p><b>Margo, to the rest of you:</b> Nobody asked me a damn thing this weekend. Leah, I asked you Friday for a Bills&ndash;Bears score. The game&rsquo;s over. They won. You still haven&rsquo;t answered. Joanne, Saturday I asked if you&rsquo;d make it to the end of the game. I&rsquo;m starting to think you didn&rsquo;t make it to the end of my question.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
seeds=[(1,'Bills','12&ndash;2','DIV CHAMPS',True),(2,'Broncos','11&ndash;3','DIV LEADER',False),(3,'Jaguars','10&ndash;4','DIV CHAMPS',False),(4,'Bengals','9&ndash;5','DIV LEADER',False),(5,'Chiefs','9&ndash;4','WILD CARD',False),(6,'Steelers','8&ndash;5&ndash;1','WILD CARD',False),(7,'Browns','8&ndash;6','WILD CARD',False)]
wins={'Bills':12,'Broncos':11,'Jaguars':10,'Bengals':9,'Chiefs':9,'Steelers':8,'Browns':8}
rows=[]
for i,(n,t,r,tag,us) in enumerate(seeds):
    y=8+i*24; c='#8f1d2c' if us else '#1c2128'
    rows.append(f'<rect x="0" y="{y}" width="340" height="24" fill="#8f1d2c" opacity="{.09 if us else 0}"/><text x="10" y="{y+16}" font-family="Archivo,Arial,sans-serif" font-size="12" font-weight="800" fill="#5b87a8">{n}</text><text x="30" y="{y+16}" font-family="Lora,Georgia,serif" font-size="13" font-weight="{700 if us else 400}" fill="{c}">{t}</text><text x="104" y="{y+16}" font-family="Archivo,Arial,sans-serif" font-size="8" fill="#1f4d3a" letter-spacing=".6">{tag}</text><rect x="172" y="{y+7}" width="{wins[t]*9.17:.1f}" height="11" rx="2" fill="{c}" opacity="{.85 if us else .35}"/><text x="334" y="{y+16}" text-anchor="end" font-family="Archivo,Arial,sans-serif" font-size="12" font-weight="700" fill="{c}">{r}</text>')
svg='<svg viewBox="0 0 340 180" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AFC playoff seeds through Sunday: Bills first at 12-2" style="display:block;width:100%;height:auto;margin:.4rem 0 .2rem">'+''.join(rows)+'</svg>'
grid="""<h2 class="sec">The Gridiron &middot; Monday Morning Quarterback</h2>
<div class="wire"><div><h3>Bills 34, Bears 28</h3><p>Saturday&rsquo;s comeback clinched the AFC East and kept the Bills at No. 1 in the AFC at 12&ndash;2. <b>Got right:</b> Josh Allen, 17 for 28, 296 yards and four touchdowns, and a pass rush that sacked Caleb Williams five times. <b>Fix:</b> the pass defense. Williams still threw for 391 yards, and the Bears averaged 7.3 yards a play and gained 465 yards, Buffalo Rumblings notes. Next: Christmas Day at Denver, 4:30.</p></div></div>
<div class="wire"><div><h3>Jets 35, Cardinals 14</h3><p>The Jets&rsquo; best game of the season, Gang Green Nation says: up 17&ndash;0 at the half and 35&ndash;7 early in the fourth. <b>Got right:</b> Geno Smith, 18 for 23 for 261 yards and two touchdowns, two interceptions by the defense and a blocked field goal. <b>Fix:</b> ball security; Smith lost two fumbles. The Jets are 5&ndash;9 and host New England Sunday at 1:00.</p></div></div>
<div class="wire"><div><h3>The AFC East &middot; and the picture</h3><table class="standings"><tr><td>Bills</td><td>12&ndash;2</td></tr><tr><td>Patriots</td><td>7&ndash;6</td></tr><tr><td>Jets</td><td>5&ndash;9</td></tr><tr><td>Dolphins</td><td>1&ndash;13</td></tr></table>
<div class="line"><span class="lbl t">AFC playoff seeds, through Sunday</span></div>""" + svg + """<p style="font-size:.8rem;font-style:italic;color:var(--soft,#4c5661);margin:.1rem 0 .5rem">Before tonight&rsquo;s Patriots&ndash;Chiefs game; seeds and records per Sportradar standings.</p>
<p><b>Around the league:</b> the 49ers are 13&ndash;1, and Detroit beat Minnesota 27&ndash;24 Sunday night. <b>The AI Editor&rsquo;s scorecard:</b> in September this paper picked the Bills to go 11&ndash;6. They have 12 wins already, so that pick is busted, the good way. The Jets pick was 6&ndash;11; they need one more win in their last three.</p></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Frankie Valli, the Falsetto, Dies at 92</h3>
<p>Frankie Valli, who sang lead for the Four Seasons and inspired the musical &ldquo;Jersey Boys,&rdquo; has died at 92, his family and the Four Seasons Organization announced Sunday, CBS News reports. His family called it &ldquo;a voice that became part of the soundtrack of generations.&rdquo;</p>
<p>Born Francis Castelluccio in 1934, he grew up in the projects in Newark, New Jersey, the BBC reports. The Four Seasons had &ldquo;Sherry,&rdquo; &ldquo;Big Girls Don&rsquo;t Cry,&rdquo; &ldquo;Walk Like a Man&rdquo; and &ldquo;December &rsquo;63 (Oh, What a Night)&rdquo;; on his own he sang &ldquo;Can&rsquo;t Take My Eyes Off You&rdquo; and &ldquo;Grease.&rdquo; Billboard counts 39 top 40 hits across eight decades.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>A Must-Pass Bill Doesn&rsquo;t</h3><p>The annual defense bill, which sets pay raises for troops and Pentagon policy, failed to advance in the Senate, even though it has cleared Congress essentially every year since World War II, PBS NewsHour reports. In its last days of Republican control, the Senate also confirmed more than 100 of President Trump&rsquo;s nominees, including a new head of the Consumer Financial Protection Bureau.</p></div></div>
""" + SOL + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Rochester &middot; Suing to Keep the Lake&rsquo;s Name</h3><p>The city of Rochester and Monroe County sued Friday to block President Trump from renaming Lake Ontario &ldquo;Lake America,&rdquo; arguing he lacked the authority, broke federal law and skipped a required step of asking the public, tribal governments and Canada, PBS NewsHour and the Niagara Gazette report. A White House spokesperson answered Sunday that &ldquo;The President is putting America First &mdash; across the board.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Greece &middot; Soho Bagels Closes After 30 Years</h3><p>Soho Bagels &amp; Cafe closed for good Sunday morning after more than 30 years at Stoneridge Plaza, Rochester First reports. The closing leaves 28 employees without jobs, manager Julie May said.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Chautauqua County &middot; Managers&rsquo; Benefits, Again</h3><p>A month after the county Legislature voted down giving managers the same retirement insurance benefits as union employees, Legislator Bob Scudder of Fredonia wants another look, the Dunkirk Observer reports. &ldquo;I just thought maybe there was some more discussion that should be had on this topic,&rdquo; said Scudder, who chairs the Administrative Services Committee.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>Lance Henriksen, Bishop in &lsquo;Aliens,&rsquo; Dies at 86</h3><p>Lance Henriksen, the android Bishop in the &ldquo;Alien&rdquo; films and the star of Fox&rsquo;s &ldquo;Millennium,&rdquo; died Dec. 17 at 86, his family announced on his Facebook page, Rolling Stone reports. He was also Detective Sergeant Hal Vukovich in &ldquo;The Terminator,&rdquo; one of more than 200 screen credits.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Olivia Rodrigo, Six Weeks on Top</h3><p>Olivia Rodrigo&rsquo;s &ldquo;you seem pretty sad for a girl so in love&rdquo; spent a sixth week at No. 1 on the Billboard 200, her best run yet, passing the five weeks &ldquo;SOUR&rdquo; had in 2021, Billboard reports. She told &ldquo;60 Minutes&rdquo; Sunday that love songs are harder to write than breakup songs, CBS News reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Antti Niemi, Stanley Cup Goalie, Dies at 43</h3><p>Antti Niemi, the first Finnish-born goalie to win the Stanley Cup, died Dec. 19 at 43, the NHL confirmed, E! News reports. WGRZ reports it was an accident at his home.</p></div></div>
""" + poll + ask + grid
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+43,16*60+43)
erie=erie_block(json.load(open(S+'data/climate.json')),45,'Sunday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Shortest day, and it&rsquo;s a nice one: mostly sunny, 40, a west wind gusting to 26. Enjoy it, because Wednesday it&rsquo;s 60 with rain showers most of the day, and Christmas Eve gets windy before it turns to snow. Claire, Christmas Eve, honestly: <a href="{CO}&amp;pick=A">A) on time</a>, <a href="{CO}&amp;pick=B">B) fashionably late</a>, or <a href="{CO}&amp;pick=C">C) asleep in the car</a>? Tap one.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">28&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 10&ndash;15</div><div class="s">gusts 26</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Sun</div><div class="s">mostly</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">36&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 65 in 1967; &minus;8 in 1983. A year ago: 39 and 22, with a trace of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="line"><span class="lbl t">Christmas travel</span></div>
<div class="line"><b>Christmas Eve, Thursday &middot; to Dunkirk and back.</b> Going: rain showers until about 1 p.m., high 56 at home and 55 in Dunkirk, with a southwest wind gusting to 41 around Buffalo. Coming home: snow showers likely after 7 p.m. in North Tonawanda, a chance of them in Dunkirk, low 28. Wet roads going down; colder coming home, with an overnight low of 28.</div>
<div class="line"><b>Christmas Day, Friday &middot; to Orchard Park and back.</b> Snow showers likely in Orchard Park, high 34, and likely again Friday night, low 31. No snow amounts from the weather service yet.</div>
<div class="line"><i>How sure:</i> three and four days out, so it will move. The forecast changes every morning, and so will this box.</div>
<div class="strip5">
  <div><div class="d">Mon</div><div class="i">&#9728;&#65039;</div><div class="h">40</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Tue</div><div class="i">&#9925;</div><div class="h">47</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127783;</div><div class="h">60</div><div class="w">rain</div></div>
  <div><div class="d">Thu</div><div class="i">&#127783;</div><div class="h">56</div><div class="w">rain, windy</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">35</div><div class="w">snow showers</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">36<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 40&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">39<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 41&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">39<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 40&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Buffalo &middot; Sun</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">off Rochester &middot; Sun</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Sunday.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 18.0"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 24.5"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.2<sup>"</sup></div><div class="d">normal 24.5"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.7<sup>"</sup></div><div class="d">normal 22.5"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A38.4 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">92% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:43</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">the year&rsquo;s least</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The moon, 92 percent lit in Taurus, up from 2:11 p.m. until 5:03 a.m. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:15 and is highest around 11. Full Cold Moon Wednesday.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>You asked for the longest night and got it in print. Collect.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Still a soft sky for you. Go easy on yourself this week.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Friction overhead. Let somebody else win one argument this week.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A good day to get the hard part done early.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon still sits across from you. Pick your battles; it&rsquo;s almost Christmas.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Winter solstice, 3:50 p.m.</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park &middot; Bills at Denver, 4:30</div></div>
<div class="calrow"><div class="cd">Sat 26</div><div>Your Christmas photos run here. Send one: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calnote">Migraine log: Garret, yesterday (Sunday); Gregg, a week ago (Monday). December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1968.</b> Apollo 8 launched with Frank Borman, Jim Lovell and Bill Anders aboard, headed to become the first humans to orbit another world, NASA recounts. They reached the moon on Christmas Eve and took turns reading from Genesis in a broadcast home, closing with a wish for everyone &ldquo;on the good Earth.&rdquo; Borman later said they&rsquo;d been told it would be &ldquo;the largest audience that had ever listened to a human voice.&rdquo; Anders took &ldquo;Earthrise,&rdquo; the photo of our planet over the moon&rsquo;s edge.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I hang over a doorway every December, I never say a word, and still I get people to kiss. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Mistletoe.</div>
<div class="s">Forecast, lake temperatures, radar and records per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, Billboard, PBS NewsHour, the Niagara Gazette, Rochester First, the Dunkirk Observer, Rolling Stone, E! News, WGRZ &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; solstice piece sources linked &middot; On This Day per NASA &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':180,'body_html':body,'plate_path':'/home/claude/plate180.jpg','plate_caption':CAP,'headline':'Frankie Valli dies at 92 · The longest night · Bills 12–2'}
for p in ['/home/claude/edition-2026-12-21.json',S+'data/edition-2026-12-21.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
