import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-23.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-severe.jpg" alt="Margo Bentham, in ink, in her storm slicker and knit hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re
sys.path.insert(0,S+'tools')
from xmas_travel import xmas_grid
from storm_box import storm_table,text_image,blocks,amount,ORDER,stamp
st=json.load(open(S+'data/storm.json'))
T0='2026-12-25T00:00:00Z'; BL=blocks(T0,5)
A={p:[amount(st['places'][p]['snow_mm'],a,b) for a,b in BL] for p in ORDER}
TOT={p:int(sum(A[p])+.5) for p in ORDER}
print({p:([round(x,1) for x in A[p]],TOT[p]) for p in ORDER}, stamp(st))
# the prose below was written to these numbers; fail loudly if the forecast moves
assert (TOT['Buffalo'],TOT['North Tonawanda'],TOT['Orchard Park'],TOT['Dunkirk'],TOT['Scottsville'])==(18,6,10,2,3), 'numbers moved: rewrite the lead'
CAP='The Grinch on TV, the elf in the tree, and the two best seats in the house.'
pre=R(pre,'No. 182','No. 183')
pre=R(pre,'Wednesday &middot; December 23 &middot; 2026','Thursday &middot; December 24 &middot; 2026')
pre=R(pre,'<div class="v">61&deg;</div><div class="k">Rain Later</div>','<div class="v">63&deg;</div><div class="k">Then Falling</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to Christmas Eve</div>','<div class="v">1</div><div class="k">Day to Bills&ndash;Broncos</div>')
pre=R(pre,'alt="Snow blowing sideways past a green City of Buffalo sign on an empty, snow-covered road at night"','alt="A woman and a small boy on the couch beside a lit Christmas tree, watching the Grinch steal a tree on TV"')
pre=R(pre,'<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
assert '4:45' in pre
D='2026-12-24'
CO='https://tally.so/r/gbGYaN?poll=callout-2026-12-24'
def row(k,v): return f'<div style="display:flex;gap:.7rem;padding:.4rem 0;border-top:1px solid var(--rule,#c5ccd3)"><div style="flex:0 0 5.2rem;font-family:Archivo,Arial,sans-serif;font-weight:800;font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:#8f1d2c;padding-top:.15rem">{k}</div><div style="flex:1">{v}</div></div>'
facts='<div style="margin:.6rem 0 .5rem;border-bottom:1px solid var(--rule,#c5ccd3)">'+row('Starts','After 7 tonight, in North Tonawanda and Niagara County first. Some of it melts at first, while it&rsquo;s still above freezing, then the band slides south into Buffalo overnight. Don&rsquo;t count on bare roads.')+row('Worst','3 a.m. to 3 p.m. Christmas Day, in Buffalo. Up to 2 inches an hour, briefly 3.')+row('Over','It weakens Christmas evening and ends before daybreak Saturday. Saturday gets to 42.')+row('How much','Buffalo about 18 inches. Orchard Park about 10, up to 18 if the band sits on it. North Tonawanda about 6, up to a foot. Scottsville 3. Dunkirk 2.')+'</div>'
mapimg='<a href="https://www.weather.gov/buf/"><img src="https://www.weather.gov/wwamap/png/buf.png" onerror="this.onerror=null;this.src=\'/data/storm/nws-alerts.png\'" alt="National Weather Service map of western New York warnings and advisories" style="width:100%;display:block;margin:.8rem 0 .25rem;border:1px solid var(--rule,#c5ccd3)"></a><div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.7rem">This map updates itself. Orange, if you see it, is this morning&rsquo;s thunderstorm warning covering up the snow colors. Teal is the Lake Effect Snow Warning (Erie, Genesee and Wyoming counties) and purple is the Winter Weather Advisory (Niagara, Orleans and Monroe). Image: National Weather Service.</div>'
lead=f"""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Margo</span><h3>Update: Buffalo Gets the Worst of It</h3>
<p>The snow is coming tonight, and the bull&rsquo;s-eye is Buffalo on Christmas Day, right between most of you and Orchard Park.</p>
{facts}
{storm_table(st,T0)}
<p style="margin-top:.8rem"><b>What changed since yesterday.</b> Orchard Park and North Tonawanda both came down a little. Yesterday&rsquo;s forecast for Orchard Park added up to 14 to 22 inches; today&rsquo;s adds up to 10 to 18. North Tonawanda was 8 to 14; it&rsquo;s now 6 to about a foot. The table uses the Weather Service&rsquo;s single number for each town, which sits at the low end of those ranges. Buffalo is the big one, and we should have shown you that yesterday. Amounts drop off fast on both sides of the band.</p>
<p><b>Today, to Dunkirk.</b> Thunderstorms come through between about 7 and 11 this morning, some with gusts to 60 mph; the Weather Service had Erie and Niagara counties under a severe thunderstorm warning until 8. Stay in until they pass. The afternoon is dry, windy and dropping to 38. Go after 1; from Scottsville the storms last until about 2, so wait for them to pass. Take the Thruway: the Weather Service says spray and water are possible on Route 5 at Athol Springs this morning.</p>
<p><b>Tonight, home from Dunkirk.</b> Dunkirk is nearly clear of it. The snow is at the other end. It starts over the Northtowns and Niagara County after 7, so if you&rsquo;re headed to North Tonawanda you may hit it in the last few miles: about an inch there by 1 a.m., less in Buffalo, then it gets ugly fast. Midnight is the latest you want to be pulling in. Earlier is better.</p>
<p><b>Christmas Day, to Orchard Park.</b> Orchard Park gets about 7 inches between 7 a.m. and 7 p.m., with gusts to 46. Buffalo is worse: about 11 inches in the same hours, gusts to 52, and the Weather Service says very poor visibility and deep snow on the roads inside the band. Buffalo and Erie County officials are asking people to skip unnecessary travel, WGRZ reports. Stay off Route 5 at Athol Springs, too; the water comes up again tomorrow.</p>
<p><b>My call: don&rsquo;t cross Buffalo tomorrow, in either direction.</b> Either go to Orchard Park tonight and stay until Saturday, or move dinner to Saturday. The warning runs to 7 a.m. Saturday; give the plows the morning. It&rsquo;s partly sunny and 42 after that.</p>
{mapimg}
<p>I told this town to get the f&#8209;&#8209;&#8209; off the roads in 1985 and it cost me my job. I&rsquo;d do it again tomorrow. The ham will keep. Merry Christmas.</p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+"""<div class="wire"><div><span class="num">2</span><h3>A Two-Day Christmas Truce in Ukraine</h3><p>A 48-hour Christmas ceasefire between Ukraine and Russia began Wednesday night and appeared to be holding, the BBC reports, after Russian strikes that killed at least 17 people, CBS News says. Russia has already accused Ukraine of breaking it, a claim CBS says could not be verified. Two more are planned, one over New Year&rsquo;s and one for Orthodox Christmas.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>U.S. and China Put Off the Tariff Fight Again</h3><p>The two countries extended their trade truce by six months, to July 10, NPR reports; it had been due to run out Jan. 10. The deal keeps tariffs, the taxes on imports, low and eases China&rsquo;s limits on rare earths, the metals that go into things like electric cars.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Forgot Something? Go Before 6</h3><p>Most stores are open today with short hours: Walmart and Wegmans until 6 p.m. and Target until 8, CBS News reports. Costco is open too, but check the hours with your own store before you drive.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">5</span><h3>Sanborn &middot; SUNY Niagara Keeps Its President</h3><p>SUNY Niagara&rsquo;s trustees gave President Lloyd Holmes a three-year extension that runs through 2030, the Niagara Gazette reports. The community college has grown over the two years he has been in charge, the paper says.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Ellicottville &middot; Holiday Valley Aims for Christmas Day</h3><p>After pushing its opening back twice because it was too warm, Holiday Valley plans to start the ski season at noon on Christmas, with lifts running until 10 p.m., WKBW reports. Three lifts are set to go: Mardi Gras, Yodler and Creekside. From North Tonawanda that drive runs through the Buffalo snow, so it can wait.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Rochester &middot; Meet Soul Santa</h3><p>For nearly 20 years Christopher Brown has dressed up as &ldquo;Soul Santa&rdquo; and posed for photos with families at holiday events, WXXI reports. He was at School 16&rsquo;s holiday concert last week.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">8</span><h3>The Kid From &lsquo;Elf&rsquo; Is a Doctor Now</h3><p>Daniel Tay, who played Will Ferrell&rsquo;s little brother Michael in &ldquo;Elf&rdquo; 23 years ago, is 35 and started this summer as a psychiatry resident at Northwell Health, Us Weekly reports. Andy Richter couldn&rsquo;t find him for a new book about the making of the movie, E! News reports.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>&lsquo;Emily in Paris&rsquo; Says Au Revoir</h3><p>The last 10 episodes land on Netflix today, ending the show after six seasons, E! News reports. We won&rsquo;t tell you who she picks.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>Jake Paul Fights on Christmas Eve</h3><p>Jake Paul comes back from a year-long injury layoff tonight against MMA fighter C&eacute;dric Doumb&eacute;, eight rounds in Dubai, The Hollywood Reporter says. The main event is expected around 5 p.m. our time, and it&rsquo;s $49.99 on DAZN.</p></div></div>
"""
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday&rsquo;s vote, Christmas shopping:</b> done but not wrapped, 3 (Ariel, Leah, Tommy); done and wrapped, 1 (Kaylani); gift cards save lives, 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Three of you have tonight and a roll of tape. Kaylani&rsquo;s done and wrapped, because of course she is.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Call it: how much snow in North Tonawanda by Saturday morning?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Under 4 inches<br><b>B</b> &nbsp;4 to 8<br><b>C</b> &nbsp;8 to 12<br><b>D</b> &nbsp;More than a foot</p>
<p style="font-size:.9rem;margin:.3rem 0">The Weather Service says about 6. We&rsquo;ll print who was right as soon as the gauge reports, them included.</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani writes:</b> &ldquo;Love your hat Margo!&rdquo;</p>
<p><b>Margo:</b> That&rsquo;s not a question, Kaylani. It&rsquo;s a hat. I wear it when Buffalo is about to get its ass kicked, so quit admiring it and go fill the gas tank. And yes, it&rsquo;s a good hat. Tell no one I said thank you.</p>
<p><b>Gregg answered:</b> Christmas Eve dinner starts whenever Tommy&rsquo;s fish is done. That isn&rsquo;t a time, Gregg, it&rsquo;s a hostage situation. Tommy, get the damn oil hot. These people have a drive ahead of them.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills &middot; Allen Is 13 Yards From 6,000</h3><p>Josh Allen has 5,987 career rushing yards, playoffs included, so 13 more in Denver tomorrow gets him to 6,000, ProFootballTalk reports. Coach Joe Brady says nobody will know until game time whether Greg Rousseau can play, Buffalo Rumblings reports, and an illness kept three Broncos defensive linemen out of practice Wednesday.</p></div></div>
<div class="wire"><div><h3>Jets &middot; A UB Back in Waiting</h3><p>Al-Jay Henderson, the former University at Buffalo running back, has spent the whole season on the Jets&rsquo; practice squad and is still waiting for his first NFL game, Gang Green Nation reports. He ran for more than 1,000 yards at UB in 2024.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 16</h3><p>It&rsquo;s $5 a week and the best record takes the pot. Dan, Thom and Andy S have their sheets in, along with the house. Everybody else has until 8:15 tonight to pick Texans at Eagles; each later game stays open until its own kickoff. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
news=news+poll+ask+grid
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+44,16*60+45)
erie=erie_block(json.load(open(S+'data/climate.json')),45,'Wednesday')
alerts="""<div class="alert"><b>In effect, 7 tonight to 7 a.m. Saturday:</b> Lake Effect Snow Warning for Erie County, Orchard Park included (8 to 14 inches where the band sits longest, 15 to 20 in a few spots). Winter Weather Advisory for Niagara County (5 to 10) and Monroe County (3 to 6). Minor flooding on the Erie County lakeshore from this morning on. <b>Until 10 this morning:</b> Wind Advisory for Dunkirk and Orchard Park, gusts 40 to 50.</div>
"""
notes=('Dry after about 11 a.m.; go after 1','At home: about 1" by 1 a.m., the rest after','On the way, Buffalo: about 11" from 7 to 7','On the way, Buffalo: easing, about 16" already down')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + alerts + BYLINE + f"""
<p class="wlede">Sixty-three before dawn, three short of Buffalo&rsquo;s record for Christmas Eve, and it&rsquo;s all downhill from there: storms by breakfast, 37 by afternoon, snow after dark. Claire, you&rsquo;re one tap from ending a long silence. Tonight in Dunkirk you&rsquo;re bringing: <a href="{CO}&amp;pick=A">A) dessert</a>, <a href="{CO}&amp;pick=B">B) a side</a>, or <a href="{CO}&amp;pick=C">C) just yourself</a>?<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">26&deg;</div><div class="s">snow after 7</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 18&ndash;23</div><div class="s">gusts 43</div></div>
  <div class="wxc"><div class="k">Storms</div><div class="v">7&ndash;11</div><div class="s">this morning</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">35&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 66 in 2015; &minus;8 in 1960. A year ago: 39 and 31, with a trace of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="line"><span class="lbl t">Christmas travel</span></div>
""" + xmas_grid(f,notes,('','','don&rsquo;t','stay put till Saturday')) + """
<div class="line"><i>How sure:</i> the Weather Service has aimed the heaviest snow at metro Buffalo two days running. The edges are less certain: if the band shifts a few miles, North Tonawanda or Orchard Park could see a lot more or a lot less than the table says.</div>
<div class="strip5">
  <div><div class="d">Thu</div><div class="i">&#9928;</div><div class="h">63</div><div class="w">storms, then snow</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">33</div><div class="w">snow, windy</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">42</div><div class="w">partly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">42</div><div class="w">chance of rain</div></div>
  <div><div class="d">Mon</div><div class="i">__MI__</div><div class="h">__MH__</div><div class="w">__MW__</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">63<sup>&deg;</sup></div><div class="d">Mostly cloudy, windy<br>37&deg; by afternoon</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">64<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>38&deg; by afternoon</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">63<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>42&deg; by afternoon</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Buffalo &middot; Wed</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Rochester &middot; Wed</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Wednesday. Take a picture of these zeros.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 20.1"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 27.4"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.2<sup>"</sup></div><div class="d">normal 27.4"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.7<sup>"</sup></div><div class="d">normal 24.9" &middot; thru Tue</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A45.3 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">99% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:44</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">+12 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The moon, a day past full in Gemini, comes up at 5:26 and stays until 8:37 a.m. Dunkirk has the best shot at a break in the clouds. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:03. Next full moon Jan. 22. Any other lights moving across the sky tonight are none of our business.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A little push and pull at bedtime. One of you is three and will win.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon&rsquo;s in your corner tonight. Take the good chair.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>No signs either way. Watch the stove.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Things fall into place. Let someone else do the dishes.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The best sky of the bunch. Stay for the cookies.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>Christmas Eve in Dunkirk &middot; Texans at Eagles, 8:15</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas &middot; Bills at Denver, 4:30</div></div>
<div class="calrow"><div class="cd">Sat 26</div><div>Your Christmas photos run here, plus what the snow really did. Send a photo: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calnote">Migraine log: Garret, Sunday. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1814.</b> __OTD__</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">Nobody thinks of me until Christmas morning, and then half the toys in the house won&rsquo;t do a thing without me. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Batteries.</div>
<div class="s">Forecast, warnings, advisories, snow by time of day, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via WGRZ, the BBC, NPR, CBS News, the Niagara Gazette, WKBW, WXXI, E! News, Us Weekly, The Hollywood Reporter &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; On This Day per History.com and the National Park Service &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
OTD=open(S+'data/drafts/otd-1224.txt').read().strip()
mon=[p for p in f['towns']['North Tonawanda']['periods'] if p['name']=='Monday'][0]; print('MON',mon['temp'],mon['detail'])
alm=alm.replace('__OTD__',OTD).replace('__MH__',str(mon['temp'])).replace('__MI__','&#9729;').replace('__MW__',MONW:=open(S+'data/drafts/mon.txt').read().strip())
body=pre+news+alm
TXT='/home/claude/text183.jpg'
text_image(st,T0,5,'Christmas snow:<br>when and how much',[('STARTS','After 7 tonight, Niagara County first'),('WORST','3 a.m. to 3 p.m. Christmas, in Buffalo'),('OVER','Before daybreak Saturday')],TXT,
  foot=[('Tonight, home from Dunkirk:','midnight at the latest. Earlier is better.'),('Christmas, to Orchard Park:','don&rsquo;t cross Buffalo Friday. Go tonight and stay till Saturday, or do dinner Saturday.')])
ed={'date':D,'no':183,'body_html':body,'plate_path':'/home/claude/plate183c.jpg','plate_caption':CAP,'text_image_path':TXT,'headline':'Snow after 7 tonight; Buffalo gets the worst on Friday · Home by midnight · Allen near 6,000'}
for p in ['/home/claude/edition-2026-12-24.json',S+'data/edition-2026-12-24.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
