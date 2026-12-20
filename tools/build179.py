import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-19.json'))['body_html']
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


pre=R(pre,'No. 178','No. 179')
pre=R(pre,'Saturday &middot; December 19 &middot; 2026','Sunday &middot; December 20 &middot; 2026')
pre=R(pre,'<div class="v">33&deg;</div><div class="k">Mostly Cloudy</div>','<div class="v">42&deg;</div><div class="k">Showers</div>')
pre=R(pre,'<div class="v">2</div><div class="k">Days to the solstice</div>','<div class="v">1</div><div class="k">Day to the solstice</div>')
pre=R(pre,'alt="An old family snapshot of a girl in a red cap, bandana and fringed vest, smiling in a living room"','alt="The Dunkirk Steam Station, a red brick power plant with twin stacks, across the harbor from City Pier"')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
CAP="The Dunkirk Steam Station, where Gregg started work 50 years ago today, seen from City Pier in 2019 (file photo). Photo: Andre Carrotflower, CC BY-SA 4.0"
pre=R(pre,'<div class="plate-sub">A cowgirl in fringe and a bandana, reporting for duty from somewhere deep in the family album.','<div class="plate-sub">'+CAP)
D='2026-12-20'
import os
if os.path.exists(S+'spool/cover/plate179.jpg'): Image.open(S+'spool/cover/plate179.jpg').save('/home/claude/plate179.jpg',quality=88)
SPOT=open(S+'data/spotlight/measles.html').read().replace('<div class="sig">&mdash; Margo</div>','<p style="text-align:right;font-style:italic;margin:.2rem 0 0">&mdash; Margo</p>')
LS4=open(S+'data/spotlight/lake-school-4.html').read()
fam="""<h2 class="sec">Family Today</h2>
<div class="alert">&#127881; <b>Fifty years, Gregg.</b></div>
<div class="fam"><b>Gregg writes:</b> &ldquo;December 20th is the 50th anniversary of my first day of work at the Dunkirk Steam Station for Niagara Mohawk. My first walk-through was absolutely awesome. I started as a janitor, and nine years later I achieved the Chief Operator&rsquo;s position. It&rsquo;s hard to say how grateful I was and am for the job that gave us almost everything.&rdquo;
<p style="margin:.5rem 0 0"><b>Margo:</b> Janitor to chief operator in nine years. Most people can&rsquo;t get promoted from the couch to the kitchen in nine years. Fifty years ago today, Gregg. The whole family owes that plant a thank-you card, and you an NA beer.</p></div>
"""
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, where you watched the game:</b> on my own couch 3 (Ariel, Gregg, Kaylani). Somebody else&rsquo;s house, a bar, the stadium: zero.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Three votes, three couches. The Bills clinched the division and this family didn&rsquo;t get up. Respect.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas morning: what time does it really start?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Before 6<br><b>B</b> &nbsp;6 to 7<br><b>C</b> &nbsp;7 to 8<br><b>D</b> &nbsp;After 8, like civilized people</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Ariel writes:</b> Margo, what are your Christmas plans?</p>
<p><b>Margo:</b> Same as every year since 1985. Me, the radar, a rye and a cigarette on the porch, and a phone that doesn&rsquo;t ring, because this family cut me off over one little word on live television. Kaylani asked about my traditions; you&rsquo;re the first to ask about my plans, Ariel, which is either sweet or a trap. I&rsquo;ll be watching the storm that may be coming for your Christmas Eve drive. Somebody has to.</p>
<p><b>Kaylani writes:</b> Will you please do an article on the winter solstice and old-world traditions, before Jesus and Santa became a thing?</p>
<p><b>Margo:</b> Tomorrow. The solstice is Monday, so that&rsquo;s when you get it. Three requests in four days. You&rsquo;re not a reader anymore, you&rsquo;re an assignment editor.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Bills 34, Bears 28: The East Is Theirs</h3>
<p>Josh Allen threw four touchdown passes and the Bills came back from 14&ndash;0 down to beat the Bears 34&ndash;28 Saturday night, clinching their sixth AFC East title in seven years, the AP reports. Tyler Bass&rsquo;s 45-yard field goal with 27 seconds left put it away.</p>
<p>DJ Moore caught two of the touchdowns, and Khalil Shakir and Keon Coleman caught the others, by Sportradar&rsquo;s count. Allen passed Jim Kelly for the most regular-season completions in Bills history, and James Cook&rsquo;s 115 rushing yards moved him past Fred Jackson into third on the team&rsquo;s all-time rushing list, Buffalo Rumblings reports.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>Update: A Storm Aimed at Christmas Travel</h3><p>A major storm is expected to develop over the Plains and strengthen as it moves toward the Midwest and Great Lakes, with heavy snow, strong wind, flooding rain and severe storms possible, CBS News reports; the main concern for travelers is Tuesday through Christmas Eve. Its timing and strength are still uncertain, the AP reports, and forecasters say heavy rain and wind may hit the Northeast.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Congress Rewrites College Sports</h3><p>The Senate voted 71&ndash;27 early Sunday to approve a sweeping overhaul of college sports, setting national rules for how athletes are paid and how they transfer, and sent it to President Trump, NPR reports. It caps a last-minute push to pass the bill before lawmakers left for the holidays.</p></div></div>
""" + SPOT + fam + """<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Lockport &middot; Scalzo Park Fire Was Set</h3><p>A fire Tuesday at Scalzo Park that brought out at least six fire vehicles was trash burning at a former homeless camp, the Niagara Gazette reports. &ldquo;It was rubbish that was lit on fire and it was intentional,&rdquo; Police Chief Steven Abbott said; it is under investigation.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Rochester &middot; Super Bowl Tickets for John Kucko</h3><p>The Bills surprised former News 8 sports anchor John Kucko, who is battling brain cancer, with two tickets to Super Bowl 61 on the field before Saturday&rsquo;s game, Rochester First reports. Generations of Rochester sports fans know his face.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Chalamet&rsquo;s SNL Sign-Off</h3><p>Timoth&eacute;e Chalamet closed his &ldquo;Saturday Night Live&rdquo; hosting gig with a plea for the government to &ldquo;put some guardrails&rdquo; on artificial intelligence, Deadline reports. He said it surrounded by the cast, musical guest Charli XCX and his &ldquo;Dune: Part Three&rdquo; co-stars Anya Taylor-Joy and Jason Momoa, Variety reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Update: Doomsday Rolls On</h3><p>&ldquo;Avengers: Doomsday&rdquo; had already taken in $533 million worldwide by Saturday morning, ahead of where &ldquo;Star Wars: The Force Awakens&rdquo; stood on its opening weekend, Deadline reports, a total from its first few days in theaters.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>A&rsquo;ja Wilson&rsquo;s News</h3><p>WNBA star A&rsquo;ja Wilson of the Las Vegas Aces and Miami Heat center Bam Adebayo are engaged and expecting a baby, E! News reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Champions, and Banged Up</h3><p>The Bills won without Greg Rousseau, out with a knee injury, and lost defensive lineman Landon Jackson to a head injury early in the game, WGRZ reports. Next: Christmas Day at Denver, 4:30.</p></div></div>
<div class="wire"><div><h3>Jets: Sunny in Arizona</h3><p>The Jets, 4&ndash;9, play at Arizona today at 4:05, in sunshine and the upper 60s, Gang Green Nation reports. With Max Mitchell and Marcelino McCrary-Ball back from injured reserve, they are about as healthy as they&rsquo;ve been all season.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+42,16*60+43)
erie=erie_block(json.load(open(S+'data/climate.json')),46,'Saturday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Snow showers to start, rain by afternoon, 42, and a southwest wind gusting near 30. Then the week goes sideways: 59 and pouring Wednesday, then rain and snow showers Christmas Eve, and a storm forecasters are still trying to pin down. Tommy, what are you bringing to Dunkirk on Christmas Eve? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">33&deg;</div><div class="s">rain</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 15</div><div class="s">gusts 28</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">90%</div><div class="s">tonight</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">36&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 62 in 1957; &minus;7 in 1942 and 1983. A year ago: 43 and 25, with a trace of snow.</div>
""" + LS4 + """
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">42</div><div class="w">showers</div></div>
  <div><div class="d">Mon</div><div class="i">&#9728;&#65039;</div><div class="h">39</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Tue</div><div class="i">&#9925;</div><div class="h">49</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127783;</div><div class="h">59</div><div class="w">rain</div></div>
  <div><div class="d">Thu</div><div class="i">&#127784;</div><div class="h">49</div><div class="w">rain, snow</div></div>
</div>
<div class="line"><span class="lbl t">Christmas travel</span> Christmas Eve in Dunkirk: rain showers until about 1 p.m., then a chance of rain and snow showers, high 48. Leaving North Tonawanda: rain showers before 10 a.m., then rain and snow showers likely, high 49. Wednesday&rsquo;s rain comes with south gusts to 36 there. Christmas Day isn&rsquo;t in the forecast yet.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">38<sup>&deg;</sup></div><div class="d">Cloudy, windy<br>high 42&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">36<sup>&deg;</sup></div><div class="d">Cloudy<br>high 43&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">34<sup>&deg;</sup></div><div class="d">Cloudy<br>high 43&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Buffalo</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">45<sup>&deg;</sup></div><div class="d">water off Rochester</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Saturday. The first tenth of an inch finally showed up at North Tonawanda and Dunkirk.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 17.4"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 23.6" &middot; thru Fri</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 23.6"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.7<sup>"</sup></div><div class="d">normal 21.7"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A31.5 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">84% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:42</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">bottoming out</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A bright moon, 84 percent lit in Aries, up from 1:32 p.m. to 3:44 a.m., behind the rain clouds. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:19. Full Cold Moon Wednesday.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon has moved on. Hand the assignments to someone else for a day.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A friendly moon on your big day. Tell the old plant stories; people want them.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A scratchy sky. Don&rsquo;t argue about who drives.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Easy going today. Finish the wrapping.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon sits across from you. Let somebody else win one.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Gregg, 50 years since his first day at the Dunkirk Steam Station &middot; Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Mon 21</div><div>Shortest day of the year</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park &middot; Bills at Denver, 4:30</div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calnote">Migraine log: Gregg, six days ago (Monday). December so far: Gregg 1.</div>
</div>
<h2 class="sec">The Week Ahead</h2>
<div class="line"><b>Weather.</b> Last week: dawns from 48 last Sunday down to 25 Saturday, and the first measurable snow of the season at the Buffalo airport Friday. This week: rain tonight, mostly sunny and 39 Monday, 49 Tuesday, then 59 and rain Wednesday, and rain and snow showers Christmas Eve.</div>
<div class="line"><b>Games.</b> The Jets at Arizona today; the Bills at Denver on Christmas Day; the Jets host New England next Sunday.</div>
<div class="line"><b>The family.</b> Christmas Eve in Dunkirk, Christmas Day in Orchard Park. This paper watches the roads for both.</div>
<div class="line"><b>Next Sunday&rsquo;s Spotlight.</b> What changes on Jan. 1.</div>
<h2 class="sec">The Sunday Question</h2>
<div class="qotd"><b>Last week we asked: what&rsquo;s the best Christmas present you ever got as a kid?</b><br><b>Gregg:</b> &ldquo;A Sears Silvertone electric guitar when I was 14.&rdquo;<br><b>Kaylani:</b> &ldquo;Barbie Jeep that I could drive.&rdquo;<br><i>Margo: A guitar and a getaway car. Explains a lot about this family.</i></div>
<div class="qotd"><b>This week: what&rsquo;s one Christmas tradition you&rsquo;d fight to keep?</b><br>Send it at <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a>. Answers run here next Sunday under your names.</div>
<h2 class="sec">On This Day</h2>
<p><b>1946.</b> &ldquo;It&rsquo;s a Wonderful Life&rdquo; was shown at a charity preview at the Globe Theater in New York, a day before its official premiere, History Hit recounts. It lost money in theaters. Then, in 1974, its copyright holder forgot to file a renewal, the film fell into the public domain, and TV stations aired it free every Christmas until it became the holiday staple it is now.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I&rsquo;m round and green with no beginning, I hang on your door but never knock, and I go up in December and come down in January. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A Christmas wreath.</div>
<div class="s">Forecast, lake temperatures, radar and records per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the AP, CBS News, NPR, the Niagara Gazette, WGRZ, Rochester First, Buffalo Rumblings, Gang Green Nation, Deadline, Variety, E! News &middot; football via Sportradar &middot; Spotlight sources linked in the piece &middot; On This Day per History Hit &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':179,'body_html':body,'plate_path':'/home/claude/plate179.jpg','plate_caption':CAP,'headline':'Bills clinch the AFC East, 34–28 · Gregg’s 50 years · Measles'}
for p in ['/home/claude/edition-2026-12-20.json',S+'data/edition-2026-12-20.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
