import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-16.json'))['body_html']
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
pre=R(pre,'No. 175','No. 176')
pre=R(pre,'Wednesday &middot; December 16 &middot; 2026','Thursday &middot; December 17 &middot; 2026')
pre=R(pre,'<div class="v">35&deg;</div><div class="k">Snow Showers</div>','<div class="v">38&deg;</div><div class="k">Mostly Cloudy</div>')
pre=R(pre,'<div class="v">4:41</div><div class="k">Sunset</div>','<div class="v">4:42</div><div class="k">Sunset</div>')
pre=R(pre,'<div class="v">3</div><div class="k">Days to Bears&ndash;Bills</div>','<div class="v">2</div><div class="k">Days to Bears&ndash;Bills</div>')
pre=R(pre,'alt="An Elf on the Shelf doll on a kitchen counter holding a toy medicine syringe, beside a pouch of fruit snacks and a bag of Hershey&rsquo;s Kisses"','alt="Luka, 3, in a gray work respirator much too big for him, looking up at the camera"')
pre=R(pre,'<div class="plate-sub">The elf, on duty overnight with medicine, fruit snacks and a bag of Kisses for the injured party.','<div class="plate-sub">Luka, 3, suited up in a respirator built for a grown man.')
D='2026-12-17'
Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate176.jpg',quality=88)
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, what Santa gets:</b> cookies and milk 2, cookies and a beer 0, carrots for the reindeer 0, nothing 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Kaylani and Gregg, cookies and milk. Two votes, zero imagination. The man works one night a year, all night, in December, over Lake Erie; give him a beer and a cold slice, for God&rsquo;s sake. The rest of you couldn&rsquo;t even be bothered to leave him a vote.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">When do the presents get opened?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;One on Christmas Eve, the rest in the morning<br><b>B</b> &nbsp;All of them Christmas morning<br><b>C</b> &nbsp;All of them Christmas Eve<br><b>D</b> &nbsp;The minute the kid wakes up</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani asks:</b> Do you have any Christmas traditions?</p>
<p><b>Margo:</b> One. Every Christmas Eve since 1985 I pour a rye, light a cigarette on the porch, turn on whoever&rsquo;s doing the weather on TV, and say &ldquo;amateur&rdquo; out loud. Forty-one years, never missed. That&rsquo;s a tradition. Now you, Kaylani. On the first of the month you swore by cut-out sugar cookies. Six days later it was chocolate chip. You picked the Epiphany for the lights like a f&#8209;&#8209;&#8209;ing canon lawyer, and you bailed on the Bills down 17. That&rsquo;s not a tradition, that&rsquo;s a woman who can&rsquo;t commit to a cookie. Pick one, write it on a card, nail it to the wall, and leave Santa a beer like a grown-up.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Trump Vetoes the Epstein Files Bill</h3>
<p>President Trump vetoed the Epstein Files Transparency Act II about 20 minutes before it would have become law at midnight, the BBC reports. The bill, which passed the House and Senate by near-unanimous margins earlier this month, would let Epstein survivors, members of Congress and state attorneys general sue the Justice Department over files they believe were unlawfully withheld or redacted, CBS News reports.</p>
<p>Trump called the bill &ldquo;patently unconstitutional&rdquo; and said it punished witnesses who had helped law enforcement. It is only the third veto of his second term, NPR reports.</p>
<p>Congress can still make it law with a two-thirds vote in both chambers. The House is expected to vote on an override Thursday, and lawmakers in both the House and Senate quickly signaled late Wednesday that they supported defying the president, CBS reports. The bill had overwhelming bipartisan support, the BBC says.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>Four States Sue the AI Giants</h3><p>The attorneys general of Kentucky, New Hampshire, New Mexico and Rhode Island, Republicans and Democrats, sued nine AI companies in federal court Wednesday to force independent safety reviews and hold them liable for harms from what they call &ldquo;ultrahazardous&rdquo; AI, the BBC and The Hollywood Reporter report. The defendants include Anthropic, Google&rsquo;s parent Alphabet, Meta, OpenAI, SpaceX and four Chinese firms; Anthropic said it agrees AI needs strong government oversight but disagrees with the lawsuit&rsquo;s claims. (This paper is put together with Anthropic&rsquo;s Claude.)</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>The Supreme Court Takes Up Trump v. Carroll</h3><p>The Supreme Court agreed Wednesday to review the $83 million defamation judgment writer E. Jean Carroll won against President Trump, the BBC reports. The Justice Department argues federal law protects federal employees like Trump from personal liability on the job; Carroll won the judgment in 2024 after Trump said in 2019 that she made up her sexual abuse allegations.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>North Tonawanda &middot; A Neighbor Killed in Alden</h3><p>A 51-year-old North Tonawanda man was killed early Tuesday when the car he was driving hit a tree on Genesee Street in Alden, between Billo and Zoeller roads, the Erie County Sheriff&rsquo;s Office said, WIVB reports. Police were called about 7:25 a.m., WIVB reports, and the Sheriff&rsquo;s Office is investigating, WKBW reports.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Lewiston &middot; The Pumpkin Farm Is Done</h3><p>The Niagara Pumpkin Farm in Lewiston, a fall and Christmas stop for families for five years, is closing for good, WIVB reports. The owners cited legal costs and town restrictions, WGRZ reports.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Brockport &middot; The Lift Bridge Goes Dark for Years</h3><p>Brockport&rsquo;s Park Avenue lift bridge will close in May 2027 for up to five years, village officials said, Rochester First reports. The state Canal Corporation is doing a major rehabilitation that includes repairing deteriorated parts.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>A Clean Sweep on &lsquo;Survivor&rsquo;</h3><p>Sharonda Cox won &ldquo;Survivor 51&rdquo; and its $1 million with a unanimous 9&ndash;0 jury vote in Wednesday&rsquo;s finale, the first woman to win the show unanimously, Us Weekly reports. Eric Macksoud and Devin Way were runners-up in the first season of the show&rsquo;s &ldquo;Open Era,&rdquo; in which any twist from the past 25 years can come back.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Meryl Streep, Lion</h3><p>The second trailer for Greta Gerwig&rsquo;s Netflix &ldquo;Narnia: The Magician&rsquo;s Nephew&rdquo; set off a backlash over Meryl Streep&rsquo;s voice as Aslan the lion, with a petition to recast the part drawing more than 500 signatures its first day, The Hollywood Reporter reports. Gerwig told Variety Streep&rsquo;s Aslan is &ldquo;astonishing&rdquo;; the movie opens in February.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Kaia Gerber and Lewis Pullman Split</h3><p>Actress Kaia Gerber, 25, Cindy Crawford&rsquo;s daughter, and actor Lewis Pullman, 33, Bill Pullman&rsquo;s son, have broken up after nearly two years together, E! News reports, citing multiple outlets. E! said their representatives had not responded.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>A Sex Pistol in the Hospital</h3><p>Sex Pistols guitarist Steve Jones was rushed to a hospital Tuesday in Portsmouth, England, with reported heart issues about 45 minutes before the band was due onstage, Deadline reports. Singer Frank Carter broke the news to the crowd.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Allen, Player of the Week</h3><p>Josh Allen was named the AFC&rsquo;s offensive player of the week for the comeback at Green Bay, where he led five straight touchdown drives, WIVB reports. And Packers coach Matt LaFleur pushed back Wednesday on Bills guard Alec Anderson saying Green Bay&rsquo;s defensive line was &ldquo;dying morally&rdquo;: &ldquo;as far as quitting? That is not the case,&rdquo; ProFootballTalk reports.</p></div></div>
<div class="wire"><div><h3>Jets: Brownlee Waived</h3><p>The Jets waived cornerback Jarvis Brownlee Jr. on Tuesday after a month as a healthy scratch; rookie D&rsquo;Angelo Ponds took his job, Gang Green Nation reports. The Jets, 4&ndash;9, are at Arizona Sunday at 4:05.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 15</h3><p>Week 15 kicks off tonight at 8:15, 49ers at Chargers, and that game locks the minute it starts. $5 to play, straight-up winners, best record takes the pot; the Bills and Bears go Saturday night. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+40,16*60+42)
erie=erie_block(json.load(open(S+'data/climate.json')),48,'Wednesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Mostly cloudy and 38, a 40 percent shot at rain and snow showers before dawn Friday, then Friday itself: rain and snow showers, 90 percent, little or no snow piling up, and the whole damn record on the line. Buffalo has to stay unmeasured through Friday to beat 2015. Scottsville already caved with half an inch, and crews started dropping the ice boom into the Niagara River Wednesday with the lake still at 48. Optimists, every one of them. Ariel, you told this paper your Christmas lights never come down. Prove it. Send me a picture. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">31&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">S 3&ndash;9</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain/Snow</div><div class="v">40%</div><div class="s">after 4 a.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">37&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 61 in 1984; 5 in 2013. A year ago: 41 and 32.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Thu</div><div class="i">&#9729;&#65039;</div><div class="h">38</div><div class="w">mostly cloudy</div></div>
  <div><div class="d">Fri</div><div class="i">&#127783;</div><div class="h">38</div><div class="w">rain, snow</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">35</div><div class="w">partly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127784;</div><div class="h">40</div><div class="w">snow likely</div></div>
  <div><div class="d">Mon</div><div class="i">&#9925;</div><div class="h">42</div><div class="w">partly sunny</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">32<sup>&deg;</sup></div><div class="d">Cloudy<br>high 38&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">28<sup>&deg;</sup></div><div class="d">Clear<br>high 39&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">30<sup>&deg;</sup></div><div class="d">Cloudy<br>high 39&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">48<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Wed</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Wed</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Wednesday. Orchard Park could pick up about half an inch in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.4"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">n/a</div><div class="d">next 2 days: 0.5"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 20.9"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.5<sup>"</sup></div><div class="d">normal 19.4"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A4.5 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">55% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:40</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">&frac13; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A moon just past half, in Pisces, is up from midday until after midnight. Saturn sits high in the south around 7 and Jupiter clears the eastern horizon at 9:32. Full Cold Moon next Wednesday, Dec. 23. Clouds may win.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon is in your sign today. You get the floor; use it before someone takes it back.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon pokes at you from a bad angle. Somebody will move your stuff. Let it go by noon.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A fire moon in step with you. Say yes to the plan someone else made.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon has nothing to say to you today. Neither does the oven timer. Bake anyway.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Out of the moon&rsquo;s way today. A good day to be quietly right about something.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>49ers at Chargers, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas &middot; Bills at Denver, 4:30</div></div>
<div class="calnote">Migraine log: Gregg, three days ago (Monday). December so far: Gregg 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1903.</b> At 10:35 a.m. at Kitty Hawk, North Carolina, Orville Wright made the first powered airplane flight, 12 seconds and about 120 feet into a 27 mph wind, with Wilbur running alongside, the National Park Service recounts. The brothers wore coats and ties for the occasion and shook hands before takeoff because the engine was too loud to talk over. They took turns that morning; Wilbur&rsquo;s last flight went 852 feet in 59 seconds, and then a gust rolled the plane and damaged it beyond simple repair.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I only come out when it snows, I push but never shove, and I always bury the end of your driveway the minute you finish shoveling. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A snowplow.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, CBS News, NPR, The Hollywood Reporter, WIVB, WKBW, WGRZ, Rochester First, Us Weekly, Variety, E! News, Deadline &middot; football via Sportradar, WIVB, ProFootballTalk, Gang Green Nation &middot; On This Day per the National Park Service &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':176,'body_html':body,'plate_path':'/home/claude/plate176.jpg','plate_caption':"Luka, 3, suited up in a respirator built for a grown man.",'headline':'Trump vetoes the Epstein files bill · States sue AI firms · Still no snow'}
for p in ['/home/claude/edition-2026-12-17.json',S+'data/edition-2026-12-17.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
