import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-04.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-storm.jpg" alt="Margo Bentham, in ink, in her yellow slicker" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Owns no umbrella. Owns a slicker.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 163','No. 164')
pre=R(pre,'Friday &middot; December 4 &middot; 2026','Saturday &middot; December 5 &middot; 2026')
pre=R(pre,'<div class="v">56&deg;</div><div class="k">Rain Later</div>','<div class="v">54&deg;</div><div class="k">Mostly Cloudy</div>')
pre=R(pre,'<div class="v">2</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">1</div><div class="k">Day to Bills&ndash;Patriots</div>')
COVER=json.load(open('/home/claude/cover164.json'))
pre=R(pre,'alt="Downtown Omaha, Nebraska, at dusk, office towers lit against a pale sky"','alt="'+COVER['alt']+'"')
pre=R(pre,'<div class="plate-sub">Omaha, Nebraska, Warren Buffett&rsquo;s hometown, at dusk; file photo. Photo: JNOJ1423, CC0','<div class="plate-sub">'+COVER['cap'])
pre=R(pre,'<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
D='2026-12-05'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, call the Bills game:</b> Bills by 10 or more 1, Bills by less than 10 1, Patriots win 0, overtime 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Ariel says Bills by double digits, Leah says close. Nobody picked New England, which is the smartest thing this family has done all week.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Hot cocoa: what goes on top?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Marshmallows<br><b>B</b> &nbsp;Whipped cream<br><b>C</b> &nbsp;Both<br><b>D</b> &nbsp;Neither, just cocoa</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nothing since yesterday. Ariel asked three times this week and then vanished like a Bills lead in January. The rest of you, ask me something before the wind does it for you.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>U.S. Fighter Jet Goes Down Near the Strait of Hormuz</h3><p>An American F-16 went down in the Strait of Hormuz Friday, and its pilot was picked up by a U.S. drone boat after ejecting near the coast of Oman, the BBC reports. The strait is the narrow channel off Iran that much of the world&rsquo;s oil passes through.</p><p>A U.S. official told CBS News the jet is believed to have been hit by a surface-to-air missile; the military&rsquo;s Central Command says the cause is under investigation. President Trump said the pilot &ldquo;is in great shape&rdquo; but that &ldquo;nobody knows exactly what happened with the plane.&rdquo;</p><div class="pull">&ldquo;They have him 100%. They went out and picked him up.&rdquo; &mdash; President Trump, to Fox News, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Waltz Named Press Secretary</h3><p>President Trump named U.N. Ambassador Mike Waltz the new White House press secretary, starting Jan. 1, seven weeks after Katie Zacharia quit the job after five days, the BBC reports. Waltz left his earlier post as national security adviser after mistakenly adding a journalist to a Signal group chat where officials discussed military plans.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Second Child Dies in New York Measles Outbreak</h3><p>A second child has died of measles in upstate New York, Seneca County public health director Scott King said Friday; the child was not vaccinated. Seneca County, in the Finger Lakes, has 159 of the state&rsquo;s 350 confirmed cases in an outbreak centered in Amish and Mennonite communities, The New York Times reports, and Gov. Hochul extended an emergency order letting licensed midwives give the measles vaccine, WGRZ reports.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Niagara Falls &middot; Winter Market on Pine Today</h3><p>More than 30 vendors, including several kid and teen entrepreneurs, set up today at the Winter Market on Pine inside the Niagara Arts and Cultural Center, with hot cocoa and maybe a visit with Santa, the <i>Niagara Gazette</i> reports. It&rsquo;s organized by Niagara Falls teacher Marisa Religa and local creator Katy Dusharm.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Dunkirk &middot; 200 Miles on a Healing Leg</h3><p>Dunkirk&rsquo;s Keith Mackowiak finished the Mammoth 200, a 200-plus-mile ultramarathon in California, in early October, a few months after a stress fracture in his upper leg, the <i>Observer</i> reports. Near the end he stood atop Mammoth Mountain at more than 11,000 feet.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>Seyfried Hosts SNL Tonight</h3><p>Amanda Seyfried hosts &ldquo;Saturday Night Live&rdquo; tonight on NBC, TVLine reports. She played Theranos founder Elizabeth Holmes in &ldquo;The Dropout&rdquo; and took a jab at Holmes&rsquo; fianc&eacute; over his nude scene in a new documentary about Holmes, E! News reports.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Paris Jackson Wins $1 Million</h3><p>A judge ordered Michael Jackson&rsquo;s estate to pay his daughter Paris more than $1 million in legal fees in her fight with the estate&rsquo;s executors, Rolling Stone reports. The estate has 30 days to pay and said it will abide by the ruling.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Gracie Abrams Borrows From Taylor</h3><p>Gracie Abrams opened her arena tour in Denver on Wednesday with a nightly &ldquo;surprise song,&rdquo; and told the crowd &ldquo;we can all credit Taylor for coming up with this brilliant idea,&rdquo; Billboard reports. Swift is her friend and mentor.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Nearly Whole for New England</h3><p>James Cook practiced fully Friday after missing Thursday sick and has no injury designation for Sunday at New England; only cornerback Christian Benford and defensive lineman T.J. Sanders are questionable, ProFootballTalk reports. The Patriots (6&ndash;5, 3&ndash;0 in the division) opened as 10&frac12;-point home underdogs, and coach Mike Vrabel said, &ldquo;I think they understand that people outside here probably don&rsquo;t expect us to win. I know that we do,&rdquo; the AP reports via the Dunkirk <i>Observer</i>.</p></div></div>
<div class="wire"><div><h3>Jets: The Quarterback Isn&rsquo;t the Problem</h3><p>Geno Smith has a 103.6 passer rating through 12 games, which would be the best of his career, with 16 touchdowns and three interceptions, Gang Green Nation notes. The Jets are 4&ndash;8 at the bye anyway, and the site blames a defense that can&rsquo;t stop the run.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+30,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Friday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
<div class="alert"><b>High Wind Watch</b> for Orchard Park and Dunkirk, Sunday afternoon through late Sunday night: south to southeast winds 20 to 30 mph, with gusts up to 55 mph possible off the Chautauqua Ridge and higher ground. Trees and power lines could come down.</div>
""" + BYLINE + """
<p class="wlede">Today peaks early at 54 and slides to the 40s by afternoon. Tomorrow&rsquo;s the one to watch: rain after 1, and south of Buffalo the wind could gust past 50. Tie down whatever you put on the lawn for Christmas. Tommy. The Jets are off this week. What are you doing with a free Sunday afternoon for once? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">36&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">7&ndash;13</div><div class="s">northwest</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">20%</div><div class="s">8 a.m. to noon</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">40&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 67 in 1982; 7 in 2025, set exactly a year ago, when it was 29 and 7.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sat</div><div class="i">&#9729;</div><div class="h">54</div><div class="w">cooling p.m.</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">59</div><div class="w">rain, windy</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">45</div><div class="w">rain</div></div>
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">44</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">46</div><div class="w">mostly sunny</div></div>
</div>
<div class="line"><span class="lbl t">Santa day</span> Sunday in North Tonawanda: mostly cloudy, 59, rain showers likely after 1, gusts to 32.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">54<sup>&deg;</sup></div><div class="d">Cloudy<br>high 54&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">55<sup>&deg;</sup></div><div class="d">Cloudy<br>high 53&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">54<sup>&deg;</sup></div><div class="d">Cloudy<br>high 55&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Fri</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Fri</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Friday. Still nothing, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.8"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.7"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.7"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.2"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A36.5 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">10% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:30</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 10m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Saturn is the only bright planet of the evening, highest in the south around 8. Jupiter comes up at 10:19 and Mars at 10:51. Sunday&rsquo;s sliver of a moon, about 6 percent lit, comes up at 5:25 a.m. and sets at 2:45 p.m. New moon Tuesday, December 8.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Nothing overhead. Elfy is the one who should be nervous.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>An easy, friendly moon. Good day to fix something at the cabin before the wind does.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A prickly moon. Don&rsquo;t pick the fight; Margo already did.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A helpful moon. Say yes to the plan someone else made.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon is in your sign, sitting next to Venus. Charm works today. Use it on someone who owes you.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sun</div><div>Santa at Platter&rsquo;s, free</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1933.</b> At 5:32 p.m. Eastern, Utah became the 36th state to ratify the 21st Amendment, which repealed Prohibition, the nearly 14-year national ban on making, selling or transporting liquor, HISTORY.com recounts. Pennsylvania and Ohio had ratified earlier the same day. Some states stayed dry on their own; Mississippi was the last, holding out until 1966.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">The more of me there is, the less you hear. Say my name and I&rsquo;m gone. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Silence.</div>
<div class="s">Forecast, alerts, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, The New York Times, WGRZ, the <i>Niagara Gazette</i>, the Dunkirk <i>Observer</i>, TVLine, E! News, Rolling Stone, Billboard, ProFootballTalk, the AP, Gang Green Nation &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':164,'body_html':body,'plate_path':COVER['path'],'plate_caption':COVER['plain'],'headline':'U.S. jet goes down near the Strait of Hormuz · Wind watch Sunday · Cocoa poll'}
for p in ['/home/claude/edition-2026-12-05.json',S+'data/edition-2026-12-05.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
