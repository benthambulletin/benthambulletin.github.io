import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-13.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'



pre=R(pre,'No. 172','No. 173')
pre=R(pre,'Sunday &middot; December 13 &middot; 2026','Monday &middot; December 14 &middot; 2026')
pre=R(pre,'<div class="v">50&deg;</div><div class="k">Showers Later</div>','<div class="v">56&deg;</div><div class="k">Steady Rain</div>')
pre=R(pre,'<div class="v">6</div><div class="k">Days to Bears&ndash;Bills</div>','<div class="v">5</div><div class="k">Days to Bears&ndash;Bills</div>')
pre=R(pre,'alt="A grinning boy in a striped shirt on a dark blue couch"','alt="Towering cliffs of gas and dust in the Carina Nebula, glowing gold and blue, dotted with stars"')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>\n<div class="plate-sub">A grin from the couch.','<div class="plate-cap">The Cover</div>\n<div class="plate-sub">The Cosmic Cliffs in the Carina Nebula, from the Roman Space Telescope&rsquo;s first images, released Dec. 7. Image: NASA, STScI, Caltech/IPAC, public domain, via Wikimedia Commons')
D='2026-12-14'
ROMAN=open(S+'data/spotlight/roman-story.html').read()
st=json.load(open('/home/claude/st173.json'))
from playoff_chart import playoff_block
PO=playoff_block(st,4,"AFC playoff picture, through Sunday")
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, gift wrap:</b> paper and perfect corners 2, gift bags 1, leftovers plus the Sunday paper 1, the store wraps it 1.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Kaylani and Tommy do perfect corners, which means they also own a label maker and judge you for not having one. Leah&rsquo;s a gift-bag person, tissue paper sticking out like a f&#8209;&#8209;&#8209;ing peacock. Ariel wraps in leftover scraps and the Sunday paper, which is either thrifty or a cry for help. And Gregg lets the store do it and calls it tradition.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Sunday night&rsquo;s Bills game: where were you at the end?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Up for every second of it<br><b>B</b> &nbsp;Asleep, woke up to the score<br><b>C</b> &nbsp;Turned it off down 17, came back<br><b>D</b> &nbsp;Turned it off down 17, didn&rsquo;t come back</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Not one question all weekend. Ten of you, a Sunday forecast for 50 in December, a Bills game that came back from 17 down in the last half-minute, and not one of you had a damn thing to ask me. You had time to vote on wrapping paper. Ask me something, or I start answering questions nobody asked, and you will f&#8209;&#8209;&#8209;ing hate the answers.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
""" + ROMAN + """
<div class="wire"><div><span class="num">2</span><h3>Earthquake Kills 61 in China</h3><p>A strong earthquake hit Gansu province in northwestern China early Monday, local time, killing at least 61 people and injuring 116, according to Chinese state media, CBS News reports. Rescuers were searching collapsed buildings for 41 people believed trapped, in temperatures around 27 degrees; state media put the quake at magnitude 5.8, the U.S. Geological Survey at 5.4.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>New York&rsquo;s Archbishop Named a Cardinal</h3><p>Pope Leo XIV named his first seven new cardinals Sunday, the churchmen who will one day help elect his successor, and one is Ronald Hicks, 59, the archbishop of New York, CBS News reports. Leo, a fellow Chicagoan, picked Hicks a year ago to replace Cardinal Timothy Dolan; Hicks said he was &ldquo;greatly humbled.&rdquo;</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>North Tonawanda &middot; From Cake to a Cruise</h3><p>Debbie March of North Tonawanda reconnected in June with a childhood friend she hadn&rsquo;t talked to in more than 40 years, Patricia Gaughan DiPalma, who now runs the foundation for AHN Westfield Hospital, then bought a $100 Golden Ticket in its &ldquo;10 Days of Giving&rdquo; raffle and won a $4,000 Buffalo Bills Legends Caribbean cruise for two, the Dunkirk Observer reports. &ldquo;I remember feeling like I was the luckiest person in the world when I won the chocolate cake you made in eighth grade,&rdquo; March said. &ldquo;It has taken 40 years, but I have graduated from cake to a cruise!&rdquo;</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Silver Creek &middot; Shopping for Police</h3><p>Silver Creek Mayor Kathy Tampio is looking for grants and &ldquo;other avenues for local policing&rdquo; after a dispute with the Town of Hanover over splitting the cost of extra coverage from the Chautauqua County Sheriff&rsquo;s Office, the Dunkirk Observer reports. Hanover wants the village to pay half; Tampio says 40 percent better matches the village&rsquo;s share of the calls and population.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">5</span><h3>Lee Majors Dies at 87</h3><p>Lee Majors, &ldquo;The Six Million Dollar Man&rdquo; and &ldquo;The Fall Guy,&rdquo; among the biggest TV stars of the 1970s and &rsquo;80s, died Saturday at 87, his wife, Faith, said Sunday, the Associated Press reports via PBS. In &ldquo;Six Million Dollar Man&rdquo; he played Steve Austin, an injured astronaut rebuilt by the government with atom-powered artificial limbs.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Journey&rsquo;s Drummer Dies at 62</h3><p>Deen Castronovo, Journey&rsquo;s drummer for more than two decades, died Saturday after a medical emergency while playing at Scottsdale Stadium in Arizona, police and his family said, the BBC reports. He had announced three days earlier that he was leaving the band to focus on himself and his family.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Taylor Swift Turns 37</h3><p>Taylor Swift celebrated her 37th birthday Sunday at a dinner in Manhattan&rsquo;s West Village with Gigi Hadid, Sabrina Carpenter and others, Page Six reports. She skipped the Chiefs&rsquo; loss in Cincinnati, where her husband, Travis Kelce, scored a touchdown.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron &middot; Monday Morning Quarterback</h2>
<div class="wire"><div><h3>Bills 40, Packers 37</h3><p>The Bills were down 23&ndash;7 late in the first half and 30&ndash;13 in the third quarter at Lambeau Field and came back to win on Josh Allen&rsquo;s 1-yard sneak in the final half-minute, capping a 17-point second-half comeback, the Associated Press reports via WIVB. Allen went 28 for 34 for 256 yards and four touchdowns with one interception, and ran for the winner; James Cook ran for 96 yards, including a 34-yard touchdown, and caught another (Sportradar). Allen also set a new Bills quarterback record for passing touchdowns, WIVB reports.</p><p><b>Got right:</b> Allen, who completed 28 of 34 passes, 82 percent, and ran in the winner himself. <b>Fix:</b> the defense. With Greg Rousseau out, it never sacked Jordan Love, who threw for 282 yards and three touchdowns; Green Bay gained 420 yards. And Tyler Bass missed two extra points.</p></div></div>
<div class="wire"><div><h3>Broncos 24, Jets 22</h3><p>Geno Smith hit Adonai Mitchell for a 1-yard touchdown with 42 seconds left to put the Jets up 22&ndash;21, and Denver&rsquo;s Wil Lutz answered with a 39-yard field goal with 3 seconds left (Sportradar). <b>Got right:</b> the defense, which sacked Bo Nix three times, picked him off once and held Denver to 60 rushing yards, and Jason Sanders, who made five field goals, one from 55. <b>Fix:</b> finishing drives: one touchdown all day, and six field-goal tries. The Jets are 4&ndash;9 and play at Arizona Sunday at 4:05.</p></div></div>
<div class="wire"><div><h3>The AFC East &middot; and the picture</h3><table class="standings"><tr><td>Bills</td><td>11&ndash;2</td></tr><tr><td>Patriots</td><td>7&ndash;6</td></tr><tr><td>Jets</td><td>4&ndash;9</td></tr><tr><td>Dolphins</td><td>1&ndash;12</td></tr></table>
""" + PO + """
<p style="font-size:.78rem;font-style:italic;color:var(--soft,#4c5661);margin:.1rem 0 .6rem">Through Sunday, before Monday night&rsquo;s Steelers&ndash;Jaguars game; seeds and records per Sportradar standings. The Bills hold the No. 1 seed, which comes with the AFC&rsquo;s only first-round bye.</p>
<p><b>Around the league:</b> the 49ers, 12&ndash;1, have clinched the NFC West, and the Bears are 11&ndash;2. The Colts shut out the Eagles 27&ndash;0 in Philadelphia.</p>
<p><b>The AI Editor&rsquo;s scorecard:</b> back in September this paper picked the Bills to go 11&ndash;6 and the Jets 6&ndash;11. The Bills already have 11 wins with four to play, so that pick only comes true if they lose out. The Jets need to win two of their last four to land on 6&ndash;11.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+38,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),47,'Sunday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Rain and fog all damn day, 56 degrees, another half to three-quarters of an inch on top of what fell overnight. It&rsquo;s warm enough to be spring and dark enough to be a f&#8209;&#8209;&#8209;ing cave. Then it turns: 29 by Wednesday morning and a chance of snow showers Thursday night. Garret, real tree or fake at your house this year, and who won that fight? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">40&deg;</div><div class="s">rain, then showers</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">E 5&ndash;12</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">&frac12;&ndash;&frac34;&quot;</div><div class="s">all day</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">37&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 71 in 2015; 2 in 1989. A year ago: 18 and 10, with a trace of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">56</div><div class="w">rain</div></div>
  <div><div class="d">Tue</div><div class="i">&#9729;&#65039;</div><div class="h">44</div><div class="w">mostly cloudy</div></div>
  <div><div class="d">Wed</div><div class="i">&#9925;</div><div class="h">37</div><div class="w">partly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">39</div><div class="w">snow at night?</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">40</div><div class="w">rain/snow showers?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">45<sup>&deg;</sup></div><div class="d">Rain, fog<br>high 56&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">45<sup>&deg;</sup></div><div class="d">Rain, fog<br>high 58&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">43<sup>&deg;</sup></div><div class="d">Light rain<br>high 60&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">47<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Sun</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sun</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Sunday. Still zero.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.6"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 18.3"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 18.3"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 17.2"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A21.9 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">26% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:38</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 3m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Rain and cloud cover everything, so nothing to see. Behind it, a crescent moon in Capricornus, Saturn high in the south around 7 and Jupiter rising at 9:44. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A friendly moon and a friendly sun. Ask for the thing you&rsquo;ve been putting off asking for.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon minds its own business. Stay dry, stay in, fix the drip.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon sits opposite your sign and opposite big Jupiter too. Don&rsquo;t promise more than you can deliver before Christmas.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A quiet moon. Make the list; somebody else can run the errands.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon squares off with you. Let the gray day be gray; don&rsquo;t take it out on anyone.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1911.</b> The Norwegian explorer Roald Amundsen and his team reached the South Pole, the first people ever to stand there, after setting out with sled dogs in October, HISTORY.com recounts. His British rival, Robert Falcon Scott, got there with four men on Jan. 18, 1912, a month too late. None of Scott&rsquo;s party survived the trip back; Scott and two others died in their tent about 11 miles from base camp.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I have five fingers but no hand, and I spend all winter lost under the couch, missing my partner. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A glove.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; Roman images per NASA, STScI and Caltech/IPAC via Wikimedia Commons &middot; Roman reporting per Space.com, the Planetary Society, National Geographic, Wikipedia &middot; headlines via CBS News, PBS/AP, the BBC, the Dunkirk Observer, Page Six &middot; football via Sportradar, the AP via WIVB &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':173,'body_html':body,'plate_path':'/home/claude/plate173.jpg','plate_caption':"The Cosmic Cliffs in the Carina Nebula, from the Roman Space Telescope's first images, released Dec. 7. Image: NASA, STScI, Caltech/IPAC",'headline':'New telescope, first pictures · Bills come back · Rain'}
for p in ['/home/claude/edition-2026-12-14.json',S+'data/edition-2026-12-14.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
