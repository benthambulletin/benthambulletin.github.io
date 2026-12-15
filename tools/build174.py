import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-14.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'




from PIL import Image
pre=R(pre,'No. 173','No. 174')
pre=R(pre,'Monday &middot; December 14 &middot; 2026','Tuesday &middot; December 15 &middot; 2026')
pre=R(pre,'<div class="v">56&deg;</div><div class="k">Steady Rain</div>','<div class="v">40&deg;</div><div class="k">Gray, Raw</div>')
pre=R(pre,'<div class="v">5</div><div class="k">Days to Bears&ndash;Bills</div>','<div class="v">4</div><div class="k">Days to Bears&ndash;Bills</div>')
pre=R(pre,'alt="Towering cliffs of gas and dust in the Carina Nebula, glowing gold and blue, dotted with stars"','alt="A close-up of a small red scratch on a child&rsquo;s back"')
pre=R(pre,'<div class="plate-cap">The Cover</div>\n<div class="plate-sub">The Cosmic Cliffs in the Carina Nebula, from the Roman Space Telescope&rsquo;s first images, released Dec. 7. Image: NASA, STScI, Caltech/IPAC, public domain, via Wikimedia Commons','<div class="plate-cap">Plate I &middot; The Family Album</div>\n<div class="plate-sub">The scratch, as reported by Luka, 3, who says it really hurts.')
D='2026-12-15'
Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate174.jpg',quality=88)
fam="""<h2 class="sec">Family Today</h2>
<p><b>Front page, by request.</b> Luka, 3, filed a report overnight: there is a scratch on his back, and it really hurts. He brought the matter to the press himself, which tells you how it went at home. Reached for comment, the father seemed quite inept and made a remark about the injured party and his mother that this paper will not print. Feel better, Luka. This desk believes you.</p>
"""
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, the end of the Bills game:</b> turned it off down 17 and didn&rsquo;t come back 2, up for every second 1, asleep 1.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Tommy watched every second, the only one of you with a spine. Ariel slept through it. And Kaylani and Gregg turned it off down 17 and missed the whole damn comeback, so the best Bills finish of the year happened without them. Hope whatever you switched to was worth it, you quitters.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">When do the Christmas lights come down?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;New Year&rsquo;s Day<br><b>B</b> &nbsp;Jan. 6, Epiphany<br><b>C</b> &nbsp;Whenever it&rsquo;s warm enough to stand on a ladder<br><b>D</b> &nbsp;They don&rsquo;t</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Joanne asks:</b> Where can I find some Christmas spirit?</p>
<p><b>Margo:</b> Not in the cookie poll, sweetheart. &ldquo;Whatever Joanne makes&rdquo; got zero votes. Zero. Not even from Gregg, who&rsquo;s been married to you long enough to know better. Then he voted colored lights for your house and you couldn&rsquo;t be bothered to vote at all, so don&rsquo;t come to me looking for spirit; you gave yours away. Here&rsquo;s where it is: the first real snow, whenever the hell it shows up. Go stand in the damn driveway and wait for it. Then bake the cookies anyway and make every one of those ingrates eat their vote. That&rsquo;s Christmas spirit. The rest is Hallmark sh&#8209;t.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>The Ten Commandments Stay on Classroom Walls</h3>
<p>The Supreme Court on Monday declined to hear two challenges to Texas and Louisiana laws that require the Ten Commandments to be posted in public school classrooms, which leaves both laws standing, the BBC reports. The justices gave no reason, and turning a case away sets no national rule, so the court could still take up a similar fight later.</p>
<p>Families from a range of religious backgrounds had sued, arguing the posters violate the First Amendment, which protects freedom of religion and the separation of church and state. In 1980 the court struck down a similar Kentucky law, and it did not say how these cases differ. In Texas, the law requires the King James version, NPR reports.</p>
<p>Supporters say the Commandments have historical significance and note that teachers are not required to work them into lessons, PBS reports.</p>
<div class="pull">&ldquo;We are devastated that the Supreme Court will not hear our case.&rdquo; &mdash; Rabbi Mara Nathan, who sued over the Texas law</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>A Judge Tosses Another Comey Case</h3><p>A federal judge on Monday dismissed the Justice Department&rsquo;s latest case against former FBI Director James Comey, ruling that prosecutors missed the 10-year time limit for charging him over an alleged 2016 leak of classified information to a journalist, the AP reports via NPR. Judge Trevor McFadden left room for prosecutors to seek a new indictment, but his ruling narrows that path; one of Comey&rsquo;s lawyers called it the second time in a year a case against him had been dismissed.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>An Oklahoma Town Loses Its Whole Police Force</h3><p>The entire police force of Howe, Oklahoma, a town of under 800 near the Arkansas border, resigned last week amid outrage over the arrest of a 70-year-old driver, the BBC reports. Body camera video shows Officer Logan Ester pepper-spraying and tasing Linda Mattox, who was driving on a suspended license, refusing to leave her car and demanding to call her son; the town has since canceled its Christmas market, parade and &ldquo;jingle run.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Two Planes Bump Tails at JFK</h3><p>Two planes&rsquo; tails made contact on a terminal ramp at New York&rsquo;s Kennedy Airport at about 12:11 a.m. Tuesday, injuring three people, none with life-threatening injuries, the Port Authority police said, CBS News reports. The planes were an El Al 787 and an Endeavor Air regional jet; passengers were taken back to the terminal, and El Al canceled its flight to Tel Aviv.</p></div></div>
""" + fam + """<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">5</span><h3>North Tonawanda &middot; The Crypto Mine Wants to Be a Data Center</h3><p>World Generation X, which runs the cryptocurrency mine on Erie Avenue, wants to spend $200 million turning the site into a data center for artificial intelligence, with a new 80,000-square-foot enclosed building, the Niagara Gazette reports. Because the city has a moratorium on new crypto mining and data centers, the company filed a hardship application, and most of last week&rsquo;s Common Council meeting went to it; city officials and residents are skeptical it would fix the problems the site already causes.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Town of Tonawanda &middot; Park on the Street a While Longer</h3><p>The Town of Tonawanda&rsquo;s overnight winter parking ban won&rsquo;t take effect until Jan. 1, Supervisor John Flynn and the Town Board announced, WKBW reports. Until then, when it snows, residents are asked to get their cars off the street between 2 and 6 a.m. so highway crews can plow.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Greece &middot; Carbone&rsquo;s Doubles Up</h3><p>Carbone&rsquo;s Pizzeria in Greece is preparing for its first major expansion in more than four decades in business, Rochester First reports. The family-owned shop, open since 1984, is putting nearly $500,000 into a project that will double its space.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">8</span><h3>Dionne Warwick Calls It a Career</h3><p>Dionne Warwick, 86, is retiring from performing after close to 66 years on stage, she said in an Instagram post titled &ldquo;Over &amp; Out,&rdquo; Billboard reports. &ldquo;My feet are getting a little tired,&rdquo; she wrote; her last shows were in Brazil in October, the final dates of her farewell tour.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>A Teen Wins &lsquo;The Voice&rsquo;</h3><p>Joe Henley, a 19-year-old from Alabama, won the 30th season of &ldquo;The Voice&rdquo; in Monday&rsquo;s live finale, giving country star Riley Green a win in his first season as a coach, Billboard reports. Henley gets $100,000, a recording contract and a slot at next year&rsquo;s Governors Ball festival in New York City.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>Frankie Valli in Intensive Care</h3><p>Frankie Valli, 92, the voice of the Four Seasons&rsquo; &ldquo;Sherry&rdquo; and &ldquo;Big Girls Don&rsquo;t Cry,&rdquo; remains in intensive care at Cedars-Sinai in Los Angeles, where he was taken Dec. 10 after he wasn&rsquo;t feeling well, his spokesperson told E! News. &ldquo;While we had hoped he would be home by now, his medical needs require intensive care,&rdquo; the statement said.</p></div></div>
<div class="wire"><div><span class="num">11</span><h3>Doom Arrives</h3><p>&ldquo;Avengers: Doomsday&rdquo; premiered, and the first reactions call it an &ldquo;action-packed spectacle&rdquo; heavy on &ldquo;nostalgia-fueled fan service,&rdquo; with Robert Downey Jr. back as the villain Doctor Doom, Variety reports. It opens the same week as &ldquo;Dune: Part 3,&rdquo; and theater managers are bracing for a crush they&rsquo;ve nicknamed &ldquo;Dunesday,&rdquo; CBS News reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Bears Saturday Night</h3><p>The Bills host the Bears Saturday at 8:20 at Highmark, and FanDuel opened Buffalo as a 2.5-point favorite, Buffalo Rumblings reports. They also worked out offensive lineman Mekhi Becton, the Jets&rsquo; first-round pick in 2020, ProFootballTalk reported Monday.</p></div></div>
<div class="wire"><div><h3>Jets: On to Arizona</h3><p>The Jets, 4&ndash;9, play at Arizona Sunday at 4:05. The silver lining, per Gang Green Nation: they own three first-round picks next spring, all on track for the top half of the draft.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 15</h3><p>Wendy took Week 14 and the $80 pot at 13&ndash;2, beating Mike Sombloski, also 13&ndash;2, on the Monday-night points tiebreaker. Week 15 is open to anyone with the link: $5 a week, straight-up winners, the pot to the best record. Sheets lock at each kickoff; first game Thursday at 8:15, 49ers at Chargers. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+39,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),47,'Monday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Gray as a f&#8209;&#8209;&#8209;ing filing cabinet and 40 degrees, with the wind swinging around to the northwest. Tonight there&rsquo;s a 30 percent shot at snow showers after 11, with little or nothing to show for it, and another shot Wednesday morning. A year ago today Buffalo got 3.9 inches. This season we&rsquo;ve measured zero, and I&rsquo;m starting to take it personally. Gregg, best Bills quarterback you saw before Josh Allen, and don&rsquo;t you dare say Kelly just because everybody does. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">29&deg;</div><div class="s">snow showers?</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">NW 8&ndash;12</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Snow</div><div class="v">30%</div><div class="s">after 11 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">37&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 65 in 1971; &minus;4 in 1943. A year ago: 25 and 9, with 3.9 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Tue</div><div class="i">&#9729;&#65039;</div><div class="h">40</div><div class="w">cloudy</div></div>
  <div><div class="d">Wed</div><div class="i">&#127784;</div><div class="h">35</div><div class="w">snow showers?</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">37</div><div class="w">partly sunny</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">38</div><div class="w">snow showers?</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">36</div><div class="w">partly sunny</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">37<sup>&deg;</sup></div><div class="d">Cloudy<br>high 40&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">43<sup>&deg;</sup></div><div class="d">Cloudy<br>high 42&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">45<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 48&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">47<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Mon</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">45<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Mon</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Monday. Still zero everywhere; Orchard Park and Scottsville could see half an inch or so by Thursday morning.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 14.2"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 19.2" &middot; thru Sun<br>next 2 days: 0.5"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 19.2"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 17.9"<br>next 2 days: 0.6"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A13.7 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">35% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:39</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 2m</div><div class="s">&frac12; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Clouds likely hide it, but a crescent moon sits in Aquarius after sunset, with Saturn high in the south around 7 and Jupiter rising in the east at 9:40. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon leaves you alone today. Tend to the wounded; one of you is filing reports.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A friendly moon in a fellow water sign. Take it easy and let someone else do the driving.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>No pull either way from the moon. A good day to finish what you started.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon sits directly across from you and picks a fight with Mars. Count to ten before you answer anybody.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon is on your side and sweet on Venus. Say the kind thing; it lands today.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu 17</div><div>49ers at Chargers, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calnote">Migraine log: Gregg, Monday. December so far: Gregg 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1939.</b> &ldquo;Gone With the Wind&rdquo; had its world premiere at Loew&rsquo;s Grand Theater in Atlanta, its front dressed up to look like a Southern mansion, the New Georgia Encyclopedia recounts. About 18,000 people packed the street, and the mayor declared a holiday and gave city workers a half day off. Hattie McDaniel, who played Mammy, wasn&rsquo;t there; the Black actors were not invited. A few months later she won the Oscar for best supporting actress, the first Black actress to win one.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I have a tongue but never talk, no legs but I go everywhere you go, and every winter I come home soaked in salt and slush. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A boot.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, NPR, PBS/AP, CBS News, the Niagara Gazette, WKBW, Rochester First, Billboard, E! News, Variety &middot; football via Sportradar, Buffalo Rumblings, ProFootballTalk, Gang Green Nation &middot; On This Day per the New Georgia Encyclopedia &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':174,'body_html':body,'plate_path':'/home/claude/plate174.jpg','plate_caption':"The scratch, as reported by Luka, 3, who says it really hurts.",'headline':'Ten Commandments stay on classroom walls · Luka files a report · Snow?'}
for p in ['/home/claude/edition-2026-12-15.json',S+'data/edition-2026-12-15.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
