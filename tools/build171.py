import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-11.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'

pre=R(pre,'No. 170','No. 171')
pre=R(pre,'Friday &middot; December 11 &middot; 2026','Saturday &middot; December 12 &middot; 2026')
pre=R(pre,'<div class="v">42&deg;</div><div class="k">Showers Possible</div>','<div class="v">45&deg;</div><div class="k">Mostly Sunny</div>')
pre=R(pre,'<div class="v">4:40</div><div class="k">Sunset</div>','<div class="v">4:41</div><div class="k">Sunset</div>')
pre=R(pre,'<div class="v">2</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">1</div><div class="k">Day to Bills&ndash;Packers</div>')
pre=R(pre,'alt="The Knesset, Israel&rsquo;s parliament building in Jerusalem, with Israeli flags out front"','alt="Luka, upside down in a ball cap, grinning"')
pre=R(pre,'<div class="plate-cap">The Cover</div>\n<div class="plate-sub">The Knesset, Israel&rsquo;s parliament, in Jerusalem; file photo, 2022. Photo: Clema12, CC BY-SA 4.0','<div class="plate-cap">Plate I &middot; The Family Album</div>\n<div class="plate-sub">Upside down, and thrilled about it.')
D='2026-12-12'
F='f&#8209;&#8209;&#8209;'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, Bills at Lambeau:</b> Bills by 10 or more 0, Bills in a close one 1, Packers 0, asleep by halftime 2.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg says Bills in a close one, the only grown-up in the room. Ariel and Leah both voted to be asleep by halftime of a primetime game at Lambeau Field, which is the saddest thing two Bentham women have ever put in writing. Nobody picked a blowout and nobody picked Green Bay. Cowards, all of you, but at least you&rsquo;re cowards who vote.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas morning, what comes first?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Stockings<br><b>B</b> &nbsp;Presents, all of them, now<br><b>C</b> &nbsp;Breakfast first, then presents<br><b>D</b> &nbsp;Coffee. Then we&rsquo;ll talk</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Ariel asks:</b> Why did you make fun of my inflatables?</p>
<p><b>Margo:</b> Because they&rsquo;re inflatables, Ariel. A nylon snowman with a fan up its ass, wheezing on your lawn all night, and you paid money for it. I asked you yesterday a simple question: what the hell is actually out there, how tall, how many. You came in here to file a grievance instead of answering, which is the most Ariel thing that has ever happened. Send me the {F}ing head count, what, how tall, how many, and I&rsquo;ll judge them on the merits. Until then they&rsquo;re full of hot air, and so is this complaint.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Gunman Attacks a Milwaukee Mosque</h3><p>A 19-year-old gunman wearing body armor with a swastika on it killed one person and wounded another outside the Islamic Dawah Center in Milwaukee on Friday afternoon, as worshippers gathered for prayers, the BBC reports. Police Chief Jeffrey Norman called it a &ldquo;targeted attack on the Muslim community,&rdquo; and the gunman appeared to livestream it.</p><p>An armed bystander shot and killed the gunman, police said. CBS News, citing a relative, identified the man who died as David Alston. Buffalo police said they are stepping up patrols at places of worship here after the attack, WIVB reports.</p><div class="pull">&ldquo;By his quick and courageous actions, this individual prevented multiple casualties.&rdquo; &mdash; Chief Jeffrey Norman, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Update: No Shutdown</h3><p>The Senate voted 82 to 14 late Friday, hours before the midnight deadline, to pass the House&rsquo;s funding bill, so the government stays open, CBS News reports. It funds most agencies through March 19, mostly at current levels, and now goes to President Trump to sign.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Buffalo &middot; Days From a Snow Record</h3><p>Buffalo still hasn&rsquo;t had a measurable snowfall this season at the airport, where the official records are kept, and it&rsquo;s days from the record for the latest first one, Dec. 18, WKBW reports. &ldquo;We&rsquo;re the second latest first measurable year, at least at this current date,&rdquo; said David Thomas of the weather service&rsquo;s Buffalo office; colder air Tuesday and Wednesday could bring lake-effect snow, mainly south of Buffalo.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Update: Lockport &middot; 24 Summonses at the Camps</h3><p>Lockport police wrote 24 trespassing summonses to homeless people this week after handing out notices on Tuesday to leave their encampments on city property, the Niagara Gazette reports. Chief Steven Abbott said 11 were written Wednesday and 13 more Thursday, with several people now holding two.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Chautauqua County &middot; A 101-Year-Old Dies in a Fire</h3><p>A 101-year-old man was killed in a house fire in Chautauqua County, and the sheriff has identified him, WGRZ reports. Investigators said smoking materials started the fire on a second-floor porch.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>Gotye Sues Doechii</h3><p>Gotye, the singer behind the 2012 hit &ldquo;Somebody That I Used To Know,&rdquo; sued Doechii and her record labels Friday for at least $10 million, the BBC reports. Her song &ldquo;Anxiety&rdquo; is built on his, and the suit says the sample was never properly licensed, though she thanked him at the Grammys for letting her use it.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Punch the Monkey Dies</h3><p>Punch, the baby macaque who went viral clinging to a stuffed IKEA orangutan after his mother abandoned him, died Friday at a zoo outside Tokyo, CBS News reports. He was one, and had been weak with an intestinal infection since Wednesday, the local mayor said.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Charli xcx Steps Back</h3><p>After two albums and several films this year, Charli xcx says she&rsquo;s putting her own career on hold in 2027 to write and produce for other artists, Billboard reports. &ldquo;I swear that&rsquo;s not a lie this time,&rdquo; she promised; she still plays &ldquo;Saturday Night Live&rdquo; Dec. 19.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: No Rousseau at Lambeau</h3><p>Greg Rousseau, the Bills&rsquo; most productive pass rusher with 12 sacks in 12 games, is out for Sunday night at Green Bay, coach Joe Brady said Friday, per Buffalo Rumblings. Rookie T.J. Parker, Michael Hoecht, Javon Solomon and Mike Danna will have to get after Jordan Love instead. Kickoff 8:20 on NBC.</p></div></div>
<div class="wire"><div><h3>Jets: Broncos After the Bye</h3><p>The Jets come off their bye riding a two-game win streak and host the 9&ndash;3 Broncos Sunday at 1, Gang Green Nation notes. Denver has won the last two meetings, including 13&ndash;11 last season. Denver leads the AFC West but ranks 28th in the league in yards gained, and a win would keep the Jets&rsquo; faint playoff hopes alive.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+37,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),48,'Friday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Mostly sunny and 45, and that&rsquo;s your one dry day, so use it. Rain moves in Sunday morning, gets heavy Monday, close to an inch, and doesn&rsquo;t quit until Monday night. Rake, hang the damn lights, walk the dog, whatever. Sunday you&rsquo;re inside, and the Bills are in Green Bay without Rousseau, their sack leader, so you&rsquo;ll be pissed and wet. Kaylani. One cookie you make that nobody else in this family can pull off. Name it, and don&rsquo;t say store-bought. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">40&deg;</div><div class="s">rising to 46</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">S 5&ndash;8</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Sun</div><div class="s">mostly</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">38&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 60 in 1946, 1949 and 1979; &minus;9 in 1988. A year ago: 29 and 16.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sat</div><div class="i">&#127780;</div><div class="h">45</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">51</div><div class="w">rain after 10</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">55</div><div class="w">rain</div></div>
  <div><div class="d">Tue</div><div class="i">&#127782;</div><div class="h">43</div><div class="w">showers?</div></div>
  <div><div class="d">Wed</div><div class="i">&#127784;</div><div class="h">36</div><div class="w">snow showers?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">34<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 45&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">41<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 47&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">34<sup>&deg;</sup></div><div class="d">Cloudy<br>high 44&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">48<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Fri</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Fri</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Friday. Still zero, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 12.4"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 16.6"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 16.6"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.8"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A35.3 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">12% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:37</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 4m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A thin crescent moon in the southwest after sunset, in Capricornus, setting at 7:53. Saturn is highest in the south around 7; Jupiter clears the horizon at 9:52 p.m. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A friendly moon. Luka has the right idea: look at the world upside down for a day.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon minds its own business. Do the same until Sunday night.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon sits across from you. Somebody will push; don&rsquo;t push back before coffee.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A quiet moon. Use the sun before Sunday&rsquo;s rain.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon squares off with you. Pick your fights; Sunday&rsquo;s rain picks the rest.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20, NBC</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1901.</b> Guglielmo Marconi, listening in St. John&rsquo;s, Newfoundland, heard a radio signal sent from Poldhu in Cornwall, England, more than 2,000 miles across the Atlantic, HISTORY.com recounts. The whole message was three dots, the Morse-code letter &ldquo;S.&rdquo; Doubters had said the curve of the earth would stop radio at about 200 miles; the signal bounced off the upper atmosphere instead, and Marconi became world-famous. Every radio, phone and Wi-Fi signal in your house comes down from that day.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I start with E, end with E, and usually hold just one letter. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> An envelope.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, CBS News, WIVB, WKBW, the Niagara Gazette, WGRZ, Billboard &middot; football via Buffalo Rumblings, Gang Green Nation &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':171,'body_html':body,'plate_path':'/home/claude/plate171.jpg','plate_caption':"Upside down, and thrilled about it.",'headline':'Milwaukee mosque attack · No shutdown · Sunny Saturday'}
for p in ['/home/claude/edition-2026-12-12.json',S+'data/edition-2026-12-12.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
