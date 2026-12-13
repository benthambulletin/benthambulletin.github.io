import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-12.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'


pre=R(pre,'No. 171','No. 172')
pre=R(pre,'Saturday &middot; December 12 &middot; 2026','Sunday &middot; December 13 &middot; 2026')
pre=R(pre,'<div class="v">45&deg;</div><div class="k">Mostly Sunny</div>','<div class="v">50&deg;</div><div class="k">Showers Later</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to Bills&ndash;Packers</div>','<div class="v">6</div><div class="k">Days to Bears&ndash;Bills</div>')
pre=R(pre,'alt="Luka, upside down in a ball cap, grinning"','alt="A grinning boy in a striped shirt on a dark blue couch"')
pre=R(pre,'<div class="plate-sub">Upside down, and thrilled about it.','<div class="plate-sub">A grin from the couch.')
D='2026-12-13'
F='f&#8209;&#8209;&#8209;'
SPOT=open(S+'data/spotlight/kids-ai.html').read().replace('[NEXT SPOTLIGHT]','measles in western New York, and what the MMR shot does')
LESSON=open(S+'data/spotlight/lake-school-3.html').read().replace('[ERIE]','47')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, Christmas morning, what comes first:</b> stockings 1, presents 0, breakfast 0, coffee 3.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg, Kaylani and Leah won&rsquo;t look at a present until somebody hands them coffee. That&rsquo;s three grown adults who&rsquo;d let a kid in pajamas stand at the tree while they wait on the pot. Ariel wants stockings first, the last romantic in this family. Nobody voted presents. Whatever kid is up at 5 a.m., get a lawyer.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Gift wrap: what&rsquo;s your move?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Paper, tape, perfect corners<br><b>B</b> &nbsp;Gift bags, every time<br><b>C</b> &nbsp;Whatever&rsquo;s left, plus the Sunday paper<br><b>D</b> &nbsp;The store wraps it</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani answers</b> yesterday&rsquo;s question, the one cookie she makes that nobody else can: &ldquo;Chocolate chip.&rdquo;</p>
<p><b>Margo:</b> Chocolate chip. The recipe printed on the back of every bag of chips in America. I asked for the one cookie nobody else in this family can pull off, and you named the one any eight-year-old with a bag of chips can. On Dec. 1 you voted sugar cookies the best; a week later you flipped to chocolate chip. Now it&rsquo;s your signature. Pick a cookie and stay married to it. Bring a tin Christmas Day and the family judges it blind against Joanne&rsquo;s. If yours wins, I&rsquo;ll eat my words. If it doesn&rsquo;t, I&rsquo;ll eat the cookies anyway and talk s&#8209;&#8209;&#8209; about every one of them.</p>
<p>Nobody else asked me a damn thing. It&rsquo;s Sunday, you&rsquo;re all on the couch waiting on an 8:20 kickoff with nothing to do but scroll. Type a damn question. I&rsquo;ve got forty years of grudges and nobody to spend them on.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Blasts Level a Serbian Explosives Factory</h3><p>A series of explosions starting around 3:40 a.m. Saturday destroyed most of the Prva Iskra explosives factory in Baric, a town of about 6,000 people 18 miles from Belgrade, Serbia&rsquo;s capital, killing at least 11 people, CBS News and the BBC report. More than 1,700 others sought medical help, and the blasts registered as a 2.8-magnitude tremor.</p><p>Serbia&rsquo;s seismology institute recorded more than 10 detonations in five minutes, the BBC reports, citing state broadcaster RTS. The factory&rsquo;s director told RTS the first blast hit a building where explosives were dried by an automated process; the cause is still under investigation, and authorities evacuated the town for fear of more explosions.</p><div class="pull">&ldquo;That should have been absolutely safe.&rdquo; &mdash; factory director Stanoje Biocanin, on the drying process, to RTS, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>The World&rsquo;s Oldest Person Dies at 117</h3><p>Ethel Caterham of England, the world&rsquo;s oldest person, died Thursday at 117 at her care home southwest of London, according to LongeviQuest, which tracks people 110 and older, the Associated Press reports via PBS. The oldest person alive now is 116-year-old Naomi Whitehead of Pennsylvania, born Sept. 26, 1910.</p></div></div>
""" + SPOT + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Erie County &middot; Two More Measles Cases</h3><p>Erie County confirmed two new measles cases, bringing its total for 2026 to four, and announced an MMR vaccine clinic, WGRZ reports. Health officials have listed several places where people may have been exposed.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Lockport &middot; The Tuscarora Club Opens for Events</h3><p>The renovated Tuscarora Club at 128 Walnut St. is open for banquets, ticketed events and music, the Niagara Gazette reports. Its renovation was one of the city projects paid for by Lockport&rsquo;s Downtown Revitalization Initiative grant, and owner Dominick Ciliberto is renting it out for events with outside caterers.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">5</span><h3>Jagger in Drag on &lsquo;SNL&rsquo;</h3><p>Robert De Niro hosted &ldquo;Saturday Night Live&rdquo; for the fourth time and the first in 16 years, and Mick Jagger crashed his Nativity sketch in drag, the two playing Mary&rsquo;s bickering parents visiting the inn, Deadline reports. Slayyyter made her &ldquo;SNL&rdquo; debut as the musical guest, Billboard reports.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Burglars Hit a Killers Guitarist&rsquo;s Home</h3><p>Burglars broke into the Brentwood, Los Angeles, home of The Killers guitarist Dave Keuning Friday night while his wife and baby were inside, the BBC reports. His wife, Emilie, says she jumped out a window with their daughter to escape, and that the baby was not hurt.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Dick Van Dyke Turns 101</h3><p>Dick Van Dyke, the &ldquo;Mary Poppins&rdquo; star, turns 101 today, Page Six reports. His wife, Arlene Silver, posted a throwback photo of the two of them Saturday night, and his 10-year-old great-granddaughter wished him &ldquo;Happy 101st&rdquo; online.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills at Lambeau Tonight</h3><p>The Bills, 10&ndash;2 and still the AFC&rsquo;s top seed after last week&rsquo;s 26&ndash;24 loss in New England, play the 7&ndash;5 Packers tonight at 8:20 on NBC and Channel 2, Buffalo Rumblings and WGRZ report. One of the Packers is a local kid: linebacker Isaiah McDuffie, a former Bennett High star, gets to play the team he grew up watching.</p></div></div>
<div class="wire"><div><h3>Jets: Denver at 1</h3><p>The Jets host the 9&ndash;3 Broncos at 1 coming off their bye, and a Denver win could knock them out of playoff contention, Gang Green Nation notes. They elevated offensive lineman Kohl Levao from the practice squad for the game.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+38,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),47,'Saturday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Fifty degrees in the middle of December, and you&rsquo;ll get it wet: showers after 8, then rain straight through to Tuesday morning. Monday alone could dump 1 to 2 inches. Clean out your gutters today or spend Monday standing in a f&#8209;&#8209;&#8209;ing puddle in your basement. Tommy. Is Leah still awake at the end of the Bills game tonight, yes or no? She voted to be asleep by halftime. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">42&deg;</div><div class="s">rain</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 10&ndash;18</div><div class="s">gusts 30</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">After 8</div><div class="s">50% today</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">38&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 60 in 1984; &minus;1 in 1960. A year ago: 30 and 16, with 3.2 inches of snow.</div>
""" + LESSON + """
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">50</div><div class="w">showers later</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">52</div><div class="w">rain, 1&ndash;2&quot;</div></div>
  <div><div class="d">Tue</div><div class="i">&#127782;</div><div class="h">43</div><div class="w">rain early</div></div>
  <div><div class="d">Wed</div><div class="i">&#127784;</div><div class="h">36</div><div class="w">snow shower?</div></div>
  <div><div class="d">Thu</div><div class="i">&#127784;</div><div class="h">39</div><div class="w">snow shower?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">48<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 50&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">48<sup>&deg;</sup></div><div class="d">Cloudy<br>high 50&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">37<sup>&deg;</sup></div><div class="d">Clear<br>high 52&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">47<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Sat</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sat</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Saturday. Still zero, and nothing in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.0"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 17.5"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 17.5"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 16.5"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A29.1 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">18% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:38</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 3m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The Geminid meteor shower peaks tonight into Monday, NPR reports, one of the best of the year, but the forecast here is rain all night, so it&rsquo;s a washout. The crescent moon is in Capricornus, setting in the evening; Saturn is highest in the south around 7, if a gap opens. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A friendly moon. Bake the cookies before somebody else claims them.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon keeps to itself, and it sits easy with steady old Saturn. A good day to fix one thing that&rsquo;s been bugging you.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon sits across from you. Somebody&rsquo;s going to argue with you tonight. Let them lose.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A quiet moon. Let somebody else make the plans today.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon squares off with you and with Venus. Don&rsquo;t pick the fight over the thermostat.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Tonight</div><div>Bills at Packers, 8:20, NBC</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
</div>
<h2 class="sec">The Week Ahead</h2>
<div class="line"><b>Weather.</b> Last week: forecast highs from 42 Friday to 57 Sunday, and the coldest dawns were 32, Tuesday and Thursday. This week: rain tonight through early Tuesday, the heaviest Monday, then colder, with a slight chance of snow showers Wednesday and Thursday, highs in the 30s.</div>
<div class="line"><b>Games.</b> Bills at Green Bay tonight, then the Bears at home Saturday night; the Jets host Denver today.</div>
<div class="line"><b>Next Sunday&rsquo;s Spotlight.</b> Measles in western New York, and what the MMR shot does.</div>
<h2 class="sec">The Sunday Question</h2>
<div class="qotd"><b>Last week we asked the grandparents: what did you do about TV with your kids?</b><br>Nobody answered. Grandparents, the line is still open.</div>
<div class="qotd"><b>This week: what&rsquo;s the best Christmas present you ever got as a kid?</b><br>Send it at <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a>. Answers run here next Sunday under your names.</div>
<h2 class="sec">On This Day</h2>
<p><b>2003.</b> American soldiers found Saddam Hussein, Iraq&rsquo;s former dictator, hiding in a six-to-eight-foot-deep hole nine miles outside his hometown of Tikrit, in a raid called Operation Red Dawn, HISTORY.com recounts. He came out unkempt, with a bushy beard and matted hair, and did not resist. He stood trial in Iraq and was executed on Dec. 30, 2006.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">You can see me on a cold morning, but you can&rsquo;t catch me, and I&rsquo;m gone before you count to three. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Your breath.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; ice history per NOAA GLERL &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, PBS/AP, NPR, WGRZ, the Niagara Gazette, Deadline, Billboard, Page Six &middot; football via Buffalo Rumblings, Gang Green Nation, WGRZ &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':172,'body_html':body,'plate_path':'/home/claude/plate172.jpg','plate_caption':"A grin from the couch.",'headline':'Serbia factory blasts · Kids and chatbots · Rain Monday'}
for p in ['/home/claude/edition-2026-12-13.json',S+'data/edition-2026-12-13.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
