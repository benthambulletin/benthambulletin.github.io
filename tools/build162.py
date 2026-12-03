import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-02.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Owns no umbrella.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 161','No. 162')
pre=R(pre,'Wednesday &middot; December 2 &middot; 2026','Thursday &middot; December 3 &middot; 2026')
pre=R(pre,'<div class="v">48&deg;</div><div class="k">Sunny</div>','<div class="v">56&deg;</div><div class="k">Partly Sunny</div>')
pre=R(pre,'<div class="v">4</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">3</div><div class="k">Days to Bills&ndash;Patriots</div>')
pre=R(pre,'alt="The Buffalo News building, a long concrete office block on a downtown Buffalo corner"','alt="A brown cabin with a red metal roof, a pickup, stacked firewood under blue tarps and a stand of tall pines"')
pre=R(pre,'<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
pre=R(pre,'<div class="plate-sub">The Buffalo News building, owned by Buffett&rsquo;s Berkshire Hathaway from 1977 to 2020; file photo, 2019. Photo: Andre Carrotflower, CC BY-SA 4.0','<div class="plate-sub">The cabin.')
D='2026-12-03'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, Santa at Platter&rsquo;s on Sunday:</b> I&rsquo;m in 2, can&rsquo;t make it 1, maybe 0, send pictures 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Garret and Ariel are going. Leah&rsquo;s out. Everybody else, Santa is free and you still couldn&rsquo;t be bothered to click a letter.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Best Christmas movie that isn&rsquo;t Christmas Vacation?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Elf<br><b>B</b> &nbsp;Home Alone<br><b>C</b> &nbsp;How the Grinch Stole Christmas<br><b>D</b> &nbsp;It&rsquo;s a Wonderful Life</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nothing. Two days now. I answer one question about a movie and the whole family goes quiet like I asked to borrow money. Ask me something.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>The World Just Had Its Hottest November</h3><p>Earth&rsquo;s average temperature last month ran more than 2.05 degrees Celsius (3.69 degrees Fahrenheit) above pre-industrial levels, the European climate service Copernicus reported Wednesday, NPR says. That broke the November record and reached a level many climate models didn&rsquo;t expect for another seven or eight years; scientists called it &ldquo;horrifying,&rdquo; &ldquo;insane&rdquo; and &ldquo;crazy.&rdquo;</p><p>Part of the push is El Ni&ntilde;o, the periodic warming of the tropical Pacific that scrambles weather worldwide. The UN&rsquo;s weather agency now calls this year&rsquo;s El Ni&ntilde;o the strongest on record, and says it may still be weeks from its peak and last well into 2027, the BBC reports.</p><div class="pull">&ldquo;We are running out of superlatives.&rdquo; &mdash; Celeste Saulo, head of the UN&rsquo;s World Meteorological Organization, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>A Pardon for Joe Louis</h3><p>President Trump issued a &ldquo;full and complete&rdquo; posthumous pardon to heavyweight great Joe Louis over the tax troubles that dogged the later years of his career, the BBC reports. Louis held the heavyweight title from 1937 to 1949, still the longest reign in boxing, with a record 25 straight title defenses.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>North Tonawanda &middot; Eat Out for the Food Pantry Tonight</h3><p>The fourth annual Miracle in North Tonawanda is tonight: participating restaurants will give part of every bill to Twin Cities Community Outreach, home of the NT Inter Church food pantry, the <i>Lockport Journal</i> reports. County Legislator Rich Andres is asking people to pick a North Tonawanda restaurant and eat out for it.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>No Snow, No Skiing Yet</h3><p>Holiday Valley in Ellicottville has pushed back its opening day because of the warm weather, WIVB reports. Ski resorts are making snow, but there&rsquo;s no natural snowfall in sight.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Rochester &middot; Red Wings Will Play, Lockout or Not</h3><p>The Rochester Red Wings will play a full 150-game season in 2027 even if a Major League Baseball lockout wipes out the big-league season, general manager Dan Mason told WXXI. &ldquo;We will be playing baseball at ESL Ballpark on Opening Day &mdash; March 26, 2027,&rdquo; he said.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Frewsburg &middot; Collver&rsquo;s Big Night</h3><p>Jaden Collver scored 21 points and pulled down 13 rebounds as Frewsburg beat Salamanca 47&ndash;38 Wednesday, the Dunkirk <i>Observer</i> reports. Ten of his points came in a 17&ndash;6 third quarter that broke the game open.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>&ldquo;Dune: Part Three&rdquo; Lands</h3><p>The first reactions from Wednesday&rsquo;s premiere of Denis Villeneuve&rsquo;s &ldquo;Dune: Part Three&rdquo; call it an &ldquo;epic conclusion&rdquo; that &ldquo;brilliantly brings the story of all three films together,&rdquo; Variety reports. Early reactions call Timoth&eacute;e Chalamet and Zendaya &ldquo;Oscar-worthy&rdquo; and say Robert Pattinson &ldquo;steals the show.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Snoop Dogg, Santa Edition</h3><p>Snoop Dogg hosted his first holiday special, &ldquo;Christmas With Snoop,&rdquo; Wednesday night on NBC, in a red dressing gown, Billboard reports. Jamie Foxx played &ldquo;Little Drummer Boy&rdquo; at a grand piano, and Gwen Stefani, Kristin Chenoweth and Nicole Scherzinger stopped by.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>A Christmas Movie Made Here</h3><p>&ldquo;Three Generations, One Christmas,&rdquo; a holiday movie filmed in western New York with Mario Lopez and Tony Danza, had a special screening Wednesday at The Caz, WIVB reports. The Caz plays &ldquo;The Starlight,&rdquo; a central spot in the film.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Allen Says It Plainly</h3><p>&ldquo;Honestly, I haven&rsquo;t played my best football the last few weeks,&rdquo; Josh Allen said Wednesday, though the Bills have won seven straight; he has eight touchdowns and seven interceptions in his last five games, the Dunkirk <i>Observer</i> reports. Tyler Bass, who made a tying and a winning field goal of more than 55 yards in the fourth quarter on Thanksgiving, is the AFC&rsquo;s special teams player of the week, WGRZ reports, and all 53 players on the roster practiced Wednesday, Buffalo Rumblings reports.</p></div></div>
<div class="wire"><div><h3>Jets: Off This Week</h3><p>The Jets are idle Sunday; next up is Denver, Dec. 13.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 13</h3><p>Last call: Week 13 picks at <a href="https://tally.so/r/RGOakJ">tally.so/r/RGOakJ</a>, standings at <a href="https://benthambulletin.github.io/pool/">benthambulletin.github.io/pool</a>. $5 a week, straight-up winners. Sheets start locking tonight at 8:15, Chiefs at Rams.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+28,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),50,'Wednesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + """
<p class="wlede">Fifty-six degrees on the third of December, fifteen over normal, with southwest gusts to 37. Enjoy it, and hang on to your hat. Rain moves in Friday afternoon and keeps coming at us on and off into next week. Ariel. You asked me when movie night was and I said Friday. You still haven&rsquo;t said whose couch. Name the house. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">42&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">10&ndash;18</div><div class="s">gusts 37</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">Fri</div><div class="s">after 3 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">41&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 74 in 1982; &minus;3 in 1976. A year ago: 34 and 23, with 1.2 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Thu</div><div class="i">&#127780;</div><div class="h">56</div><div class="w">windy</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">56</div><div class="w">rain p.m.</div></div>
  <div><div class="d">Sat</div><div class="i">&#127782;</div><div class="h">56</div><div class="w">showers?</div></div>
  <div><div class="d">Sun</div><div class="i">&#9729;</div><div class="h">53</div><div class="w">showers late</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">51</div><div class="w">rain</div></div>
</div>
<div class="line"><span class="lbl t">Santa day</span> Sunday: mostly cloudy, high near 53, a 30 percent chance of showers after 1 p.m.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">41<sup>&deg;</sup></div><div class="d">Clear<br>high 56&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">46<sup>&deg;</sup></div><div class="d">Clear<br>high 57&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">39<sup>&deg;</sup></div><div class="d">Clear<br>high 60&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Wed</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Wed</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Wednesday. Still nothing, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 7.8"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.5"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.5"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.0"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A22.7 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">25% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:28</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 13m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Saturn is the only bright planet in the evening, highest in the south around 8. Jupiter comes up at 10:26 and Mars at 10:55. A thin crescent, under a fifth lit, comes up at 3:11 a.m. and sets at 1:53 Friday afternoon. Next new moon, December 8; next full, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon sits across from you. Somebody will push back today. Luka, it&rsquo;s probably you.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>An awkward moon. Check your math before you send anything.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A friendly moon. Say yes to the first good invitation.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon has moved on, and so should you. A quiet day; take it.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Nothing overhead. Lie low; somebody else can be the problem today.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>Sunday Tax picks lock at 8:15, Chiefs at Rams</div></div>
<div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Santa at Platter&rsquo;s, free</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">The Ledger</h2>
<div class="ledger"><div class="num"><div class="cap">How much more New York households pay for electricity than the national average</div><div class="big">56%</div></div>
<div class="txt">28.42 cents a kilowatt-hour in September, seventh-highest in the country, per federal data cited by the Empire Center, the Dunkirk <i>Observer</i> reports.</div></div>
<h2 class="sec">On This Day</h2>
<p><b>1967.</b> In Cape Town, South Africa, surgeon Christiaan Barnard gave 53-year-old Louis Washkansky the heart of Denise Darvall, a 25-year-old fatally injured in a car accident, in the world&rsquo;s first human heart transplant at Groote Schuur Hospital, HISTORY.com recounts. The new heart worked, but Washkansky died 18 days later of double pneumonia.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">You can hear me in the hills and in an empty hall, and I always get the last word, but I never start a conversation. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> An echo.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via NPR, the BBC, the <i>Lockport Journal</i>, WIVB, the Dunkirk <i>Observer</i>, Variety, Billboard, WGRZ, Buffalo Rumblings, Gang Green Nation, WXXI &middot; electricity prices per the Empire Center and EIA via the <i>Observer</i> &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
from PIL import Image
import os
if os.path.exists(S+'spool/next/plate.jpg'): Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate162.jpg',quality=90)
ed={'date':D,'no':162,'body_html':body,'plate_path':'/home/claude/plate162.jpg','plate_caption':'The cabin.','headline':'The world’s hottest November yet · Eat out for the NT food pantry tonight · Best Christmas movie?'}
for p in ['/home/claude/edition-2026-12-03.json',S+'data/edition-2026-12-03.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
