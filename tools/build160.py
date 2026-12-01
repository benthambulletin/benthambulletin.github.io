import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-11-30.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
pre=R(pre,'No. 159','No. 160')
pre=R(pre,'Monday &middot; November 30 &middot; 2026','Tuesday &middot; December 1 &middot; 2026')
pre=R(pre,'<div class="orn">&#127809; &#127810; &#127809;</div>','<div class="orn">&#10052; &#10054; &#10052;</div>')
pre=R(pre,'<div class="v">43&deg;</div><div class="k">Showers, Windy</div>','<div class="v">42&deg;</div><div class="k">Mostly Cloudy</div>')
pre=R(pre,'<div class="k">Sunset &middot; 1&frac12; min less</div>','<div class="k">Sunset</div>')
pre=R(pre,'<div class="v">6</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">5</div><div class="k">Days to Bills&ndash;Patriots</div>')
pre=R(pre,'alt="The columned front of Spain&rsquo;s Congress of Deputies in Madrid under a blue sky"','alt="A toy elf hanging from a string in front of a lit Christmas tree"')
pre=R(pre,'<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
pre=R(pre,'<div class="plate-sub">Spain&rsquo;s Congress of Deputies, Madrid; file photo, 2014. Photo: Ank Kumar, CC BY-SA 4.0','<div class="plate-sub">Elfy&rsquo;s first night on the job: hanging off the living-room light.')
D='2026-12-01'
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Has opinions about your tree.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, when the outside lights come down:</b> New Year&rsquo;s Day 2, whenever the ice lets go 2, mid-January 1, they don&rsquo;t 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Ariel and Leah, New Year&rsquo;s Day, like adults. Gregg and Garret are leaving it to the ice. Kaylani says mid-January, which is just a later lie.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Best Christmas cookie?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Cut-out sugar cookies<br><b>B</b> &nbsp;Peanut butter blossoms<br><b>C</b> &nbsp;Pizzelles<br><b>D</b> &nbsp;Whatever Joanne makes</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Ariel:</b> &ldquo;What day should we do the movie?&rdquo;</p>
<p><b>Margo:</b> Ariel, you voted in, you asked when, and you still haven&rsquo;t said whose couch. That&rsquo;s the whole damn question. Friday night: rain showers, 90 percent, a low around 44. Nobody&rsquo;s doing a f&#8209;&#8209;&#8209;ing thing outside. Clark Griswold, a dry couch, done. Now somebody host.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
answers=chat_box([([("Kaylani","Fake! Less mess")],"Claire got asked and Kaylani answered. Fine. A fake tree and a real elf. Claire, you&rsquo;re still on the hook."),([("Gregg","Received 2.75&rdquo; of rain at the cabin in the last few days.")],"Two and three-quarter inches, Gregg. Good thing it wasn&rsquo;t snow, or you&rsquo;d be digging till Easter.")], title="From the Group Chat")
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Buffalo Votes to Close Six Schools</h3><p>The Buffalo Board of Education voted 5&ndash;4 Monday night to approve Interim Superintendent Ebony Prophet-Bullock&rsquo;s plan to close six schools, starting in the 2027&ndash;28 school year, WKBW reports. Students, parents and teachers had spent weeks urging the board to reconsider.</p><p>The district says it has to close schools to stop a deficit; its chief financial officer told WKBW it would reach $100 million without closures and other steps, and that the state&rsquo;s Buffalo Fiscal Stability Authority could impose a control board, an outside panel that would have to approve the district&rsquo;s budgets and contracts. A teacher at Riverside Academy, one of the schools on the list, said the school will appeal to the state education commissioner and, if needed, go to court.</p><div class="pull">&ldquo;What happened here tonight was a complete and total disgrace.&rdquo; &mdash; Mark Bruno, Riverside Academy teacher, per WKBW</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Los Angeles Braces for a Big Storm</h3><p>Los Angeles Mayor Karen Bass declared a state of emergency ahead of a winter storm the National Weather Service warns could bring life-threatening flash flooding, with the peak expected Tuesday, the BBC reports. Evacuation orders cover &ldquo;burn scar&rdquo; areas, hillsides stripped by recent wildfires where heavy rain can send down mud and debris, and Bass asked people to work from home and stay off the roads.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Fort Hood Gunman&rsquo;s Execution Paused</h3><p>A federal judge in Kansas has paused the execution of Nidal Hasan, the former Army psychiatrist who killed 13 soldiers at Fort Hood, Texas, in 2009, days before a military firing squad was to carry it out on Dec. 3, the BBC reports. Hasan wants time to challenge his sentence; survivors and relatives reacted with exasperation, one calling it &ldquo;a slap in the face.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>An AI Pokes at the Locks on the Internet</h3><p>Anthropic, the company behind the Claude chatbot, says one of its newest AI models found possible weaknesses in &ldquo;lattices,&rdquo; the math behind some of the newest and most advanced encryption, the kind meant to keep messages and bank transfers private in the future, the BBC reports. The company says it poses no practical threat to today&rsquo;s security systems; a University of Michigan professor told the BBC there is no near-term concern, but the longer-term direction is the question.</p></div></div>
<h2 class="sec">Family Today</h2>
<p>Elfy, the elf on the shelf, reported for duty at Garret and Kaylani&rsquo;s house Monday night. That&rsquo;s him on the cover, already hanging around.</p>
""" + answers + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">5</span><h3>Update: North Tonawanda&rsquo;s Parking Ban Waits</h3><p>North Tonawanda&rsquo;s overnight winter parking ban, set to start today, has been pushed back because there hasn&rsquo;t been any measurable snow, WGRZ reports. West Seneca and Lancaster delayed theirs for the same reason.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Dunkirk &middot; 86&ndash;20 on Opening Night</h3><p>Dunkirk&rsquo;s girls basketball team beat Pine Valley 86&ndash;20 Monday at Dunkirk High School, the first win anywhere in Section VI this season, the <i>Observer</i> reports. Chianti Lopez opened the game with a corner three and Janessa Rosado closed the first quarter with a three at the buzzer.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Monroe County &middot; $537,500 Jail Settlement</h3><p>Monroe County has agreed to pay $537,500 to settle a federal civil rights lawsuit from an autistic Brighton man who was punched four times in the head by a jail deputy in 2020, causing facial fractures, WXXI reports. The county Legislature still has to approve the deal.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">8</span><h3>Haloti Ngata Dies at 42</h3><p>Haloti Ngata, the big defensive tackle who made two All-Pro teams with the Baltimore Ravens and helped them win the Super Bowl after the 2012 season, has died at 42, NPR reports; no cause was given. The Ravens said they were &ldquo;stunned and heartbroken&rdquo; and called him one of the greatest men to wear a Baltimore uniform.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Kimmel Takes a Victory Lap</h3><p>Back from Thanksgiving break Monday night, Jimmy Kimmel celebrated a federal judge&rsquo;s ruling last Wednesday that halted the FCC&rsquo;s early review of his network ABC&rsquo;s broadcast licenses, Deadline reports. Aiming at FCC chairman Brendan Carr, he said, &ldquo;Your boss is an idiot, and I&rsquo;m going to keep pointing that out.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>A Director Says Nolan Has &ldquo;No Soul&rdquo;</h3><p>Matt Johnson, director of &ldquo;Tony&rdquo; and co-creator of &ldquo;Nirvana the Show the Band,&rdquo; told Vulture that Christopher Nolan&rsquo;s movies are &ldquo;cold and dead,&rdquo; Variety reports. He said it while Nolan&rsquo;s &ldquo;The Odyssey&rdquo; is seen as a front-runner for this year&rsquo;s best picture Oscar.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Ten Wins, Eight Years Running</h3><p>At 10&ndash;1, the Bills have won at least ten games for the eighth straight season, ProFootballTalk notes; only the Eagles have a streak even half that long, and Buffalo has never won 14 in a season. FanDuel opened them as 9.5-point favorites for Sunday&rsquo;s rematch at New England, Buffalo Rumblings reports; the Patriots are the only team that has beaten them this year.</p></div></div>
<div class="wire"><div><h3>Jets: Bailey&rsquo;s Knee Is OK</h3><p>Rookie pass rusher David Bailey said he &ldquo;just stepped wrong&rdquo; when he left Sunday&rsquo;s win in Miami and that his knee felt &ldquo;pretty good,&rdquo; ProFootballTalk reports. His two sacks gave him 11.5, a Jets rookie record, three short of the NFL rookie mark.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 13</h3><p>Mike Sombloski won Week 12 at 14&ndash;2 and takes the $95 pot. Week 13 is open: picks at <a href="https://tally.so/r/RGOakJ">tally.so/r/RGOakJ</a>, standings at <a href="https://benthambulletin.github.io/pool/">benthambulletin.github.io/pool</a>. $5 a week, straight-up winners, the pot to the best record, and anyone with the link can play. Sheets lock at each kickoff; first game Thursday at 8:15, Chiefs at Rams.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+26,16*60+42)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Monday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + """
<p class="wlede">December shows up gray and quiet: mostly cloudy, 42, hardly any wind. Dry until Friday afternoon, then the rain comes back. Thursday hits 55 with gusts to 32, so tie the inflatables down. Leah. Bills are 10&ndash;1. Who scares you more in January, Jacksonville or Cincinnati? Pick one, and stuffing is not an answer. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">32&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">2&ndash;6</div><div class="s">west</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Gray</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">42&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 64 in 1982; 9 in 1976. A year ago: 32 and 23.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Tue</div><div class="i">&#9729;</div><div class="h">42</div><div class="w">mostly cloudy</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">47</div><div class="w">partly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9729;</div><div class="h">55</div><div class="w">gusty</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">55</div><div class="w">rain p.m.</div></div>
  <div><div class="d">Sat</div><div class="i">&#127782;</div><div class="h">51</div><div class="w">showers a.m.</div></div>
</div>
<div class="line"><span class="lbl t">Frost watch</span> Tonight: 32 in North Tonawanda and Dunkirk, 29 in Scottsville.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">37<sup>&deg;</sup></div><div class="d">Cloudy<br>high 42&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">39<sup>&deg;</sup></div><div class="d">Cloudy<br>high 41&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">39<sup>&deg;</sup></div><div class="d">Cloudy<br>high 43&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Mon</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Mon</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Monday. December, and still zero.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 6.9"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.3"<br>thru Sun</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.3"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.8"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A4.4 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">45% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:26</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 15m</div><div class="s">1&frac12; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The waning moon, just under half lit, rises at 12:56 a.m. among the stars of Leo and sets at 1:11 Wednesday afternoon. Before it, Saturn is the only bright planet of the evening, highest in the south around 8; Jupiter comes up at 10:34 and Mars at 10:59. Next new moon, December 8; next full, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Nothing in the sky for you. Luka, watch the elf. Kaylani, watch the tree; it&rsquo;s fake, it&rsquo;s not going anywhere.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A friendly moon. Dry out the cabin.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Quiet in your sign. Leah, Margo asked you something.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon is in your sign. Joanne, the cookie poll is about you; act surprised.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A friendly moon. Ariel, pick a couch.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu</div><div>Sunday Tax picks lock at 8:15, Chiefs at Rams</div></div>
<div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1955.</b> Rosa Parks, a 42-year-old seamstress and secretary of the local NAACP, refused to give up her seat on a Montgomery, Alabama, bus to a white passenger and was arrested, HISTORY.com recounts. Black residents answered with a bus boycott that lasted 381 days. It ended after the U.S. Supreme Court ruled that segregated buses were unconstitutional, and it made a young local minister, Martin Luther King Jr., a national figure.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I hang from the gutter all winter and grow longer at the bottom. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> An icicle.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via WKBW, the BBC, NPR, WGRZ, the Dunkirk <i>Observer</i>, WXXI, Deadline, Variety, Buffalo Rumblings, ProFootballTalk &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
from PIL import Image
import os
if os.path.exists(S+'spool/next/plate.jpg'): Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate160.jpg',quality=90)
ed={'date':'2026-12-01','no':160,'body_html':body,'plate_path':'/home/claude/plate160.jpg','plate_caption':'Elfy’s first night on the job: hanging off the living-room light.','headline':'Buffalo votes to close six schools · Elfy reports for duty · Margo picks movie night'}
for p in ['/home/claude/edition-2026-12-01.json',S+'data/edition-2026-12-01.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
