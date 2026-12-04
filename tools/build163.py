import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-03.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Owns no umbrella. Needs one today.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 162','No. 163')
pre=R(pre,'Thursday &middot; December 3 &middot; 2026','Friday &middot; December 4 &middot; 2026')
pre=R(pre,'<div class="v">56&deg;</div><div class="k">Partly Sunny</div>','<div class="v">56&deg;</div><div class="k">Rain Later</div>')
pre=R(pre,'<div class="v">3</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">2</div><div class="k">Days to Bills&ndash;Patriots</div>')
pre=R(pre,'alt="A brown cabin with a red metal roof, a pickup, stacked firewood under blue tarps and a stand of tall pines"','alt="Downtown Omaha, Nebraska, at dusk, office towers lit against a pale sky"')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
pre=R(pre,'<div class="plate-sub">The cabin.','<div class="plate-sub">Omaha, Nebraska, Warren Buffett&rsquo;s hometown, at dusk; file photo. Photo: JNOJ1423, CC0')
D='2026-12-04'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, best Christmas movie that isn&rsquo;t Vacation:</b> Elf 1, Home Alone 1, the Grinch 0, It&rsquo;s a Wonderful Life 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg says Elf, Ariel says Home Alone. Two votes and a tie. Jimmy Stewart is rolling over.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Bills at New England Sunday. Call it.</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Bills by 10 or more<br><b>B</b> &nbsp;Bills by less than 10<br><b>C</b> &nbsp;Patriots win<br><b>D</b> &nbsp;Overtime</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Gregg:</b> &ldquo;You&rsquo;re telling me to watch my math&hellip; today?? You should have told me that yesterday when I couldn&rsquo;t figure out how many years since our first date&hellip; jeeze.&rdquo;</p>
<p><b>Margo:</b> Gregg, the stars said check your math. The stars didn&rsquo;t say the math was about you. You took that one on your own. Fifty, forty-seven, who&rsquo;s counting. Apparently not you.</p>
<p><b>Ariel:</b> &ldquo;Will Margo decorate my house for me?&rdquo;</p>
<p><b>Margo:</b> No. I don&rsquo;t climb ladders, I don&rsquo;t untangle lights, and I don&rsquo;t do anything that requires a timer outlet. Saturday afternoon&rsquo;s your best shot: the slight chance of showers is gone by 1, mostly cloudy, 55. Go.</p>
<p><b>Ariel, again:</b> &ldquo;What are our options for Christmas vacation!!&rdquo;</p>
<p><b>Margo:</b> For the movie: tonight, rain showers likely, low around 49. Sunday night, rain, 100 percent. Monday, rain until 1. Pick one and stop asking me. And you still haven&rsquo;t named the couch.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Buffett&rsquo;s Son: &ldquo;How Much Does One Person Need?&rdquo;</h3><p>In a New York Times essay Thursday, Peter Buffett, Warren Buffett&rsquo;s son, a composer and philanthropist, says nearly all of his father&rsquo;s estate will go back to &ldquo;the society that allowed him to do what he loved,&rdquo; and that he and his siblings have been giving his money away since 2006. He remembers a father who still lived in the house Peter was born in, &ldquo;ate like a 6-year-old&rdquo; and came through the garage door at 5:30 calling &ldquo;I&rsquo;m home!&rdquo;, and who came to see the rules as rigged to let the rich grow ever richer.</p><p>Most families have never received an inheritance. About one in four American families has ever received one, according to an analysis of the Federal Reserve&rsquo;s 2025 Survey of Consumer Finances by the planning firm Boldin, and the typical amount for those who did was about $124,000. Meanwhile the number of billionaires worldwide hit a record 3,302 this year, up more than 13%, the Swiss bank UBS says in a new report, according to the BBC; 1,009 of them are American.</p><div class="pull">&ldquo;You can&rsquo;t pull a U-Haul behind a hearse.&rdquo; &mdash; Peter Buffett, in The New York Times</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Nvidia&rsquo;s Boss Says Chips Were Smuggled to China</h3><p>Nvidia CEO Jensen Huang told senators Thursday that he believes computers with Nvidia&rsquo;s AI chips have been smuggled into China, though he said it came from customers, not the company, the BBC reports. It was a three-hour hearing in which lawmakers accused him of lying and endangering national security, his first public questioning since he admitted an affair with a woman suspected of being a Chinese spy.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Five Dead at a Russian Nuclear Center</h3><p>Five people were killed in an accident at a nuclear research center in Sarov, Russia, during scheduled maintenance at one of its non-nuclear production sites, the BBC reports. The center said there was &ldquo;no threat to people or the environment&rdquo;; Sarov is considered the birthplace of the Soviet atomic bomb.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>North Tonawanda &middot; Missing Man Found Dead</h3><p>Kris Bator, 65, of North Tonawanda, missing since Oct. 29, was found dead Wednesday along the upper Niagara River shoreline near 53rd Street Fisherman&rsquo;s Park in Niagara Falls, WGRZ reports. North Tonawanda police said an autopsy confirmed his identity.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Dunkirk &middot; Christmas on Central Saturday</h3><p>Dunkirk&rsquo;s Christmas on Central returns Saturday: downtown shopping from 11 to 7, free horse-drawn wagon rides from noon to 5 starting at City Hall, an ice-sculpture demonstration, and Santa, Mrs. Claus and Rudolph through the day, the <i>Observer</i> reports. It ends with the Dunkirk Holiday Parade, &ldquo;Winter Wonderland&rdquo; themed this year.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Rochester &middot; Three Kings&rsquo; Day Sunday</h3><p>A Three Kings&rsquo; Day celebration with live music, crafts and a chance to meet the Three Kings runs Sunday from 11 to 4 in the Gingerbread House at the ROC Holiday Village in Martin Luther King Jr. Park, WXXI reports. The holiday itself, the Epiphany, is Jan. 6.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Drake, Live in Fortnite</h3><p>Drake will perform inside the video game Fortnite Saturday at 2 p.m. Eastern, billing it as his first show in three years, Billboard reports. &ldquo;My first show in 3 years. We back!!&rdquo; he wrote on Instagram.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Lana Del Rey Goes Christmas</h3><p>Lana Del Rey released her first holiday song, &ldquo;Calico Christmas,&rdquo; with piano and jingle bells, Variety reports. She sings about pancakes, velvet stockings and candy canes.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Aikman Leaving ESPN</h3><p>Troy Aikman will leave ESPN when his contract runs out after Super Bowl LXI on Feb. 14, his agent confirmed, ProFootballTalk reports, citing Bloomberg. He joined in 2022 alongside Joe Buck, and, PFT says, things began to fall apart when Buck got a five-year extension and Aikman didn&rsquo;t.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Cook Out Sick</h3><p>James Cook missed Thursday&rsquo;s practice with an illness, the only Bills player out, ProFootballTalk reports; Friday brings an update on whether it affects Sunday at New England. Cornerback Christian Benford (groin) and defensive lineman T.J. Sanders (shoulder) were limited.</p></div></div>
<div class="wire"><div><h3>Jets: Still on the Bye</h3><p>No game Sunday; Denver is next, Dec. 13.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+29,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Friday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + """
<p class="wlede">Foggy start, then the rain shows up after 1. Fifty-six again, which is fifteen over normal, and I&rsquo;m tired of telling you it&rsquo;s December. Kaylani. Elfy&rsquo;s been on the job since Monday. Best spot he&rsquo;s turned up in so far? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">49&deg;</div><div class="s">showers likely</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">9</div><div class="s">east</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">80%</div><div class="s">after 1 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">41&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 71 in 1941; &minus;2 in 1966. A year ago: 30 and 10, with 1.4 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">The Weekend &middot; Margo</div>
<p>Saturday&rsquo;s the better day. North Tonawanda gets a slight chance of showers before 1, then just clouds, 55; Dunkirk 54, Scottsville 57 with a 30 percent shot at a morning shower. Saturday night drops to the mid and upper 30s. Sunday stays dry until about 1, then showers are a coin flip, 57 in North Tonawanda, and Dunkirk gets gusts to 31. Do Santa at Platter&rsquo;s early and get the kids home before it starts. Sunday night it rains for real, 100 percent, and Monday morning&rsquo;s wet too.</p>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">56</div><div class="w">rain p.m.</div></div>
  <div><div class="d">Sat</div><div class="i">&#9729;</div><div class="h">55</div><div class="w">cloudy</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">57</div><div class="w">showers p.m.</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">51</div><div class="w">rain</div></div>
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">42</div><div class="w">mostly sunny</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">43<sup>&deg;</sup></div><div class="d">Fog<br>high 56&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">50<sup>&deg;</sup></div><div class="d">Fog<br>high 57&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">43<sup>&deg;</sup></div><div class="d">Fog<br>high 56&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Fri</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Fri</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Thursday. Nothing, and nothing in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.3"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.1"<br>thru Wed</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.1"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.6"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A30.3 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">17% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:29</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 11m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Clouds and rain will hide most of it, but Saturn is the only bright planet of the evening, highest in the south around 8; Jupiter comes up at 10:23 and Mars at 10:53. A thin crescent moon, about a tenth lit by then, comes up at 4:18 a.m. and sets at 2:17 Saturday afternoon. New moon Tuesday, December 8; full moon December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon sits across from you again. Somebody wants the last word. Let them have it.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Still an awkward moon. You already found the mistake. That counts.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A friendly moon, and lucky Jupiter is in your corner. Ask for the thing.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Nothing in the way. A clear Friday; spend it how you like.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Quiet overhead. Good night for a movie inside.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Santa at Platter&rsquo;s, free</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1996.</b> NASA launched Mars Pathfinder from Cape Canaveral, Florida, to explore the Martian surface, Britannica notes. It landed on July 4, 1997. It carried Sojourner, the first rover on Mars.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">You can keep me, break me, or make me, but you can never hold me in your hand. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A promise.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via The New York Times, the BBC, WGRZ, the Dunkirk <i>Observer</i>, WXXI, Billboard, Variety, ProFootballTalk &middot; inheritance figures per Boldin&rsquo;s analysis of the Federal Reserve&rsquo;s Survey of Consumer Finances; billionaire count per UBS via the BBC &middot; On This Day per Britannica &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':163,'body_html':body,'plate_path':'/home/claude/plate163.jpg','plate_caption':'Omaha, Nebraska, Warren Buffett’s hometown, at dusk; file photo. Photo: JNOJ1423, CC0','headline':'Buffett’s son asks how much is enough · Margo’s weekend outlook · Call the Bills score'}
for p in ['/home/claude/edition-2026-12-04.json',S+'data/edition-2026-12-04.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
