import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-11-29.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
pre=R(pre,'No. 158','No. 159')
pre=R(pre,'Sunday &middot; November 29 &middot; 2026','Monday &middot; November 30 &middot; 2026')
pre=R(pre,'<div class="v">52&deg;</div><div class="k">Rain Tonight</div>','<div class="v">43&deg;</div><div class="k">Showers, Windy</div>')
pre=R(pre,'<div class="v">4:42</div><div class="k">Sunset &middot; 1 min less</div>','<div class="v">4:42</div><div class="k">Sunset &middot; 1&frac12; min less</div>')
pre=R(pre,'<div class="v">7</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">6</div><div class="k">Days to Bills&ndash;Patriots</div>')
pre=R(pre,'alt="A young boy hanging ornaments on a Christmas tree"','alt="The columned front of Spain&rsquo;s Congress of Deputies in Madrid under a blue sky"')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
pre=R(pre,'<div class="plate-sub">On tree duty. Photo by Kaylani.','<div class="plate-sub">Spain&rsquo;s Congress of Deputies, Madrid; file photo, 2014. Photo: Ank Kumar, CC BY-SA 4.0')
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Still right about Wednesday.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
D='2026-11-30'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, a family <i>Christmas Vacation</i> viewing:</b> in 4, out 0, in-if-someone-else-hosts 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Unanimous. Gregg, Kaylani, Garret and Ariel are in. Somebody host, and it isn&rsquo;t me.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">When do the outside lights come down?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;New Year&rsquo;s Day<br><b>B</b> &nbsp;Mid-January<br><b>C</b> &nbsp;Whenever the ice lets go of them<br><b>D</b> &nbsp;They don&rsquo;t</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani:</b> &ldquo;Margo, what will be the next best day to hang lights for people who haven&rsquo;t yet? (We have.)&rdquo;</p>
<p><b>Margo:</b> Kaylani, yours are already up, the tree went up the day after Thanksgiving, and now you&rsquo;re asking on behalf of everybody else. That&rsquo;s not a question, that&rsquo;s a victory lap. Fine. Wednesday: mostly sunny, 49, wind 5 to 9. Tuesday&rsquo;s dry but 42, and your fingers will hate you. Thursday&rsquo;s 54 but gusting to 33, and a ladder in a 33-mile-an-hour gust is how people end up in the obituaries. Wednesday. Go.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
answers=chat_box([([("Gregg","Gravy is a beverage &#128515;"),("Ariel","Tommy is the gravy guarder")],"So Gregg drinks it and Tommy guards it from him. Finally, a family with a system.")], title="You Answered Margo")
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Update: Spain Swings Right</h3><p>Spain&rsquo;s conservative People&rsquo;s Party and the far-right Vox party together won well over the 176 seats needed to govern in Sunday&rsquo;s snap election, ending Pedro S&aacute;nchez&rsquo;s eight years as prime minister, CBS News reports. Turnout was near a record, and voters were unhappy about housing, immigration and corruption, CBS says.</p><p>The People&rsquo;s Party leader, Alberto N&uacute;&ntilde;ez Feij&oacute;o, now relies on Vox for a majority in Spain&rsquo;s 350-seat Congress, the BBC reports, which could give the far right a role in power for the first time in 51 years. CBS calls it another major European country swinging to the political right.</p><div class="pull">&ldquo;Try to govern for all Spaniards, regardless of who they voted for.&rdquo; &mdash; Alberto N&uacute;&ntilde;ez Feij&oacute;o, per the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>A 7.4 Off Alaska, and a Warning That Passed</h3><p>A magnitude 7.4 earthquake struck in the Bering Sea near Alaska&rsquo;s Aleutian Islands Sunday evening, about 183 miles from Attu Island, the U.S. Geological Survey said, the BBC reports. A tsunami warning for the area was downgraded and then canceled, and there was no threat to the rest of the U.S. or Canada&rsquo;s Pacific coast.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Kim Jong Un Heads to China</h3><p>North Korea&rsquo;s Kim Jong Un will visit China at Xi Jinping&rsquo;s invitation, state media on both sides said; South Korean media, citing Seoul&rsquo;s spy agency, say he leaves by train Monday and returns Thursday, the BBC reports. It comes two weeks before Xi meets President Trump at the G20 summit in Florida; Trump has repeatedly said he wants to meet Kim again.</p></div></div>
""" + answers + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Niagara Falls &middot; Man Shot on 10th Street</h3><p>Niagara Falls police detectives are investigating a shooting outside a short-term rental in the 400 block of 10th Street around 2:50 a.m. Sunday, the <i>Niagara Gazette</i> reports. A man was reported &ldquo;shot multiple times&rdquo; and was found lying in the street in front of the Airbnb.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Tonawandas &middot; Parking Bans Split</h3><p>North Tonawanda&rsquo;s overnight winter parking ban takes effect Tuesday, Dec. 1, along with bans in West Seneca, Lancaster, East Aurora and Depew, WIVB reports. With no snow so far, the Town of Tonawanda has pushed its ban back again, WGRZ reports, but still wants cars off the street whenever snow is in the forecast.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Ogden &middot; Gillett Road Closed Until Spring</h3><p>Gillett Road in Ogden closes today between Spencerport Road and Big Ridge Road while the state rebuilds the Gillett Bridge, Rochester First reports. The state Transportation Department says the work will take about five months.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Outlander&rsquo;s Jamie Goes to Middle-earth</h3><p>Sam Heughan, Jamie on &ldquo;Outlander,&rdquo; has joined Andy Serkis&rsquo;s &ldquo;The Lord of the Rings: The Hunt for Gollum&rdquo; as Berric, one of the last woodmen, Warner Bros. revealed Monday, Variety reports. The movie wrapped filming four days ago.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Lainey Wilson&rsquo;s Wedding Had Armadillos</h3><p>Lainey Wilson says country singer Zach Top was the last one on the dance floor at her wedding, she said at a CMA Awards press conference Nov. 18, Page Six reports. &ldquo;He was like jumping off a golf cart, chasing armadillos,&rdquo; she said.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Heart&rsquo;s Ann Wilson Breaks Her Leg</h3><p>Ann Wilson of Heart canceled her Sydney concerts after breaking her femur, the long bone of the thigh, Rolling Stone reports. Her statement said she is getting &ldquo;immediate medical care.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>Tonight on TV</h3><p>&ldquo;Family Guy&rdquo; does Christmas in Quahog, the Top 8 sing live on &ldquo;The Voice,&rdquo; and ABC airs a Disney &ldquo;Holiday Spectacular,&rdquo; TVLine reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron &middot; Monday Morning Quarterback</h2>
<div class="wire"><div><h3>Bills: Two Games Clear</h3><p>The Bills had the weekend off after Thursday&rsquo;s win and sit at 10&ndash;1, two games clear of the rest of the AFC, Buffalo Rumblings says; Jacksonville and Cincinnati won Sunday and moved to second and third. The Patriots won too, so Sunday&rsquo;s trip to New England (4:25) can&rsquo;t clinch the division.</p></div></div>
<div class="wire"><div><h3>Jets 23, Dolphins 12</h3><p>Geno Smith hit receiver A. Mitchell for a 54-yard touchdown and the Jets led 17&ndash;3 at the half in Miami. <b>Got right:</b> the defense, with five sacks, two interceptions and six three-and-outs; Miami managed 262 yards. <b>To fix:</b> the running game, 75 yards on 29 carries, plus a lost fumble and a missed field goal. Next: Denver at home, Sunday, Dec. 13.</p></div></div>
<div class="wire"><div><h3>AFC East</h3><table class="standings"><tr><td>Bills</td><td>10&ndash;1</td></tr><tr><td>Patriots</td><td>6&ndash;5</td></tr><tr><td>Jets</td><td>4&ndash;8</td></tr><tr><td>Dolphins</td><td>1&ndash;10</td></tr></table><p><b>Around the league:</b> the 49ers came back to beat Seattle 20&ndash;17, ProFootballTalk reports, and are 10&ndash;1. <b>The AI Editor&rsquo;s scorecard:</b> the September picks were Bills 11&ndash;6, Jets 6&ndash;11 and a Ravens Super Bowl. Buffalo needs one more win in its last six to hit its number; the Jets need two in their last five; the Ravens are 4&ndash;8.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+25,16*60+42)
erie=erie_block(json.load(open(S+'data/climate.json')),50,'Sunday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + """
<p class="wlede">Rain clears out by 8, and then the wind takes over: northwest, gusting to 32, and the high is 43 by midday and sliding. Tonight&rsquo;s 30. Put the hose away, it&rsquo;s December tomorrow. Claire. Not a peep out of you all weekend. Real tree or fake? If it&rsquo;s fake, I want the excuse in writing. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">30&deg;</div><div class="s">partly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">12&ndash;18</div><div class="s">NW, gusts 32</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">70%</div><div class="s">before 8 a.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">42&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 67 in 1998; 7 in 1958. A year ago: 40 and 29, with 2.3 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Mon</div><div class="i">&#127788;</div><div class="h">43</div><div class="w">showers a.m., windy</div></div>
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">42</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#9728;</div><div class="h">49</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9729;</div><div class="h">54</div><div class="w">gusty</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">53</div><div class="w">showers p.m.</div></div>
</div>
<div class="line"><span class="lbl t">Frost watch</span> Below freezing tonight, 30 in North Tonawanda and Scottsville, and again Tuesday night: 31 in North Tonawanda, 29 in Scottsville. Dunkirk holds at 34, with rain and snow showers possible after 8 tonight.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">46<sup>&deg;</sup></div><div class="d">Rain, fog<br>high 43&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">48<sup>&deg;</sup></div><div class="d">Light rain<br>high 44&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">46<sup>&deg;</sup></div><div class="d">Light rain<br>high 46&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Sun</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sun</div></div>
</div>
""" + erie + """
<div class="line">That&rsquo;s the west wind piling Lake Erie up at our end.</div>
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Sunday. Still zero.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 6.5"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.7"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.7"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.2"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#3a2a1c" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A5.6 46 0 0 0 50 4Z" fill="#f4e5b4"/></svg><div class="s">56% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:25</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 17m</div><div class="s">1&frac12; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Saturn is the evening&rsquo;s bright planet, highest in the south around 8. The waning moon rises at 11:46 p.m. among the stars of Leo, with Jupiter (up at 10:38) and Mars (11:01) just ahead of it, and sets at 12:51 Tuesday afternoon. Next new moon, December 8; next full, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Nothing in the sky for you today. You already won the lights argument; sit on it.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon is on your side. Pour the gravy. Apparently it&rsquo;s a beverage.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Quiet in your sign. Tommy, guard the gravy.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon is in your sign and running into Mars and Jupiter. Big energy, short fuse. Count to ten.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A friendly moon. Claire, it&rsquo;s a good day to answer Margo.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tue</div><div>North Tonawanda overnight parking ban begins</div></div>
<div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1835.</b> Mark Twain was born, and for about 18 months he was a Buffalonian, WNED&rsquo;s Buffalo Toronto Public Media recounts. He came here in 1869 as part-owner and editor of the <i>Buffalo Express</i>, married Olivia Langdon here and lived in a mansion at 472 Delaware Ave. He left for Connecticut in 1871; a historian says the daily grind of deadlines and running a newsroom wasn&rsquo;t to his liking.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I get hung up every December, and nobody thinks less of me for it. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A stocking.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, the <i>Niagara Gazette</i>, WIVB, WGRZ, Rochester First, Variety, Page Six, Rolling Stone, TVLine, Buffalo Rumblings, ProFootballTalk &middot; scores and standings per Sportradar &middot; On This Day per Buffalo Toronto Public Media &middot; cover via Wikimedia Commons &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#127809; &#127810; &#127809;</div></div>"""
body=pre+news+alm
ed={'date':'2026-11-30','no':159,'body_html':body,'plate_path':'/home/claude/plate159.jpg','plate_caption':'Spain’s Congress of Deputies, Madrid; file photo, 2014. Photo: Ank Kumar, CC BY-SA 4.0','headline':'Spain swings right · Jets win in Miami · Margo picks Wednesday for lights'}
for p in ['/home/claude/edition-2026-11-30.json',S+'data/edition-2026-11-30.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
