import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-05.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-storm.jpg" alt="Margo Bentham, in ink, in her yellow slicker" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Owns no umbrella. Owns a slicker.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 164','No. 165')
pre=R(pre,'Saturday &middot; December 5 &middot; 2026','Sunday &middot; December 6 &middot; 2026')
pre=R(pre,'<div class="v">54&deg;</div><div class="k">Mostly Cloudy</div>','<div class="v">57&deg;</div><div class="k">Rain, Windy</div>')
pre=R(pre,'<div class="v">4:41</div>','<div class="v">4:40</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to Bills&ndash;Patriots</div>','<div class="v">7</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="Bare trees and pines silhouetted against a pink and orange sky before sunrise"','alt="A black-capped chickadee perched on a yellow work glove in a winter woods"')
pre=R(pre,'<div class="plate-sub">Saturday morning, before sunrise. Photo by Gregg.','<div class="plate-sub">A black-capped chickadee takes Gregg&rsquo;s gloved hand for a perch.')
D='2026-12-06'
SPOT=open(S+'data/spotlight/screen-time.html').read()
LAKE=open(S+'data/spotlight/lake-school-2.html').read().replace('Lesson 2</div>','Lesson two</div>')
assert 'Lesson two' in LAKE
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, hot cocoa on top:</b> both 4, marshmallows 2, whipped cream 0, neither 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Ariel, Garret, Kaylani and Gregg want both. Leah and Tommy said marshmallows, and not one of you defended whipped cream. Six votes. Best turnout yet, and it took cocoa.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">The Christmas tree: what&rsquo;s in your living room?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Real, we cut it ourselves<br><b>B</b> &nbsp;Real, from a lot<br><b>C</b> &nbsp;Fake<br><b>D</b> &nbsp;No tree</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Gregg wrote in:</b> &ldquo;Excellent question of the day&hellip; I sure didn&rsquo;t get it.&rdquo;</p>
<p><b>Margo:</b> The answer was silence, Gregg. You&rsquo;re the father of this family. You&rsquo;ve heard it maybe twice. Still no actual questions this week, so somebody ask me something before I start answering the ones you won&rsquo;t.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Fort Hood Gunman Executed by Firing Squad</h3><p>Nidal Hasan, the former Army major who killed 13 people and wounded dozens more in a 2009 shooting at Fort Hood, Texas, was executed by firing squad there Saturday, CBS News reports. He was pronounced dead at 1:17 p.m. Central time, two days later than planned after court fights over the execution.</p><p>Hasan, 56, was convicted at a military court-martial in 2013 and sentenced to death. The squad was 13 volunteers and an officer in charge, four of them firing live rounds and the rest blanks, the Army said, and about 55 victims and family members were there to watch.</p><div class="pull">&ldquo;It all went pretty quickly.&rdquo; &mdash; Lucas Tomlinson of Fox News, one of two reporters who witnessed it, via CBS News</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Head Start Overhaul Proposed</h3><p>The Trump administration plans to cut about 80 percent of Head Start&rsquo;s federal rules, more than 1,400 of them, CBS News reports. Head Start is the federal preschool and family-support program for more than 700,000 children from low-income families; the plan would also mean English-only teaching, bigger classes and more control for the states, and a final rule could come in the next few months.</p></div></div>
""" + SPOT + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Hilton &middot; First State Football Title</h3><p>Hilton beat Somers 28&ndash;27 Friday night for the Class A state football championship, the program&rsquo;s first state title ever, Rochester First reports. The Cadets went ahead on their first possession on a long touchdown run by senior Tyler Reger, and hundreds of people gathered at a watch party back home to see it.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Niagara Falls &middot; Ex-Clerk Sues the City</h3><p>Elizabeth Eaton, who served Niagara Falls as city clerk, registrar of vital statistics and director of youth and senior services, is suing the city, WIVB reports. She claims she faced retaliation from Mayor Robert Restaino and others.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>UB Loses the MAC Title by a Point</h3><p>Toledo beat the University at Buffalo 17&ndash;16 for the Mid-American Conference championship Saturday at Ford Field in Detroit, on a go-ahead touchdown run by Connor Walendzak late in the fourth quarter, the AP reports via WGRZ. UB came back from 10&ndash;0 with a touchdown, its own onside kick recovery, a second touchdown and a safety to lead 16&ndash;10, before Toledo&rsquo;s 15-play drive won it with 2:51 left.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>Finale Night on TV</h3><p>&ldquo;The Chosen&rdquo; wraps its sixth season tonight, with the Romans forcing Jesus and a reluctant Simon of Cyrene to carry the cross, and CBS&rsquo;s &ldquo;Tracker&rdquo; and &ldquo;Marshals&rdquo; air their fall finales, TVLine reports. Hallmark&rsquo;s new one, &ldquo;An Angel in My Stocking,&rdquo; stars &ldquo;The Good Doctor&rdquo; vet Fiona Gubelmann as a divorc&eacute;e stranded with her ex.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Miley Accepts for Aunt Dolly</h3><p>Miley Cyrus accepted the CNN Heroes Legacy Award on behalf of her late godmother, Dolly Parton, on the CNN Heroes broadcast Saturday night, Us Weekly reports. &ldquo;One of the greatest gifts she gave me was teaching me the importance of giving back,&rdquo; Cyrus said.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>More &lsquo;Heated Rivalry&rsquo; Is in the Can</h3><p>Seasons 2 and 3 of &ldquo;Heated Rivalry,&rdquo; the hockey romance series from Canada&rsquo;s Crave, have &ldquo;finished filming,&rdquo; author Rachel Reid said at a romance book festival, Deadline reports. The show is based on her Game Changers novels.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills at New England, 4:25</h3><p>The Bills play the Patriots in Foxborough this afternoon, and New England gets back wide receiver Romeo Doubs, who caught two touchdowns in the Patriots&rsquo; Week 4 win in Orchard Park, Buffalo Rumblings reports. Sportradar gives the Bills a 79.5 percent chance to win.</p></div></div>
<div class="wire"><div><h3>Jets: Off Today</h3><p>The Jets are on their bye. They&rsquo;re back next Sunday at 1 at home against Denver.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+31,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Sunday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
<div class="alert"><b>High Wind Warning</b> for Orchard Park and Dunkirk, 1 p.m. today to 4 a.m. Monday: southeast to south winds 30 to 40 mph, gusts up to 60 along the Chautauqua Ridge to the Lake Erie shore and on higher hilltops. Trees and power lines will come down; scattered outages expected.<br><b>Wind Advisory</b> for North Tonawanda and Scottsville, 4 p.m. today to 4 a.m. Monday: gusts up to 50. Limbs could come down, with a few outages.</div>
""" + BYLINE + """
<p class="wlede">Dry this morning, rain after 2, then a windy, wet night that actually gets warmer, near 51 by morning. If you&rsquo;re seeing Santa at Platter&rsquo;s, go early. Charge your phones before the lights flicker. Gregg. That chickadee. How long did you stand there with your hand out before it trusted you? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">42&deg;</div><div class="s">rising to 51</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">6&ndash;16</div><div class="s">gusts 33, worse tonight</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">100%</div><div class="s">after 2 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">40&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 69 in 1998; 10 in 1940, 1964 and 1969. A year ago: 34 and 26, with a trace of snow.</div>
""" + LAKE + """
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">57</div><div class="w">rain, windy</div></div>
  <div><div class="d">Mon</div><div class="i">&#127782;</div><div class="h">45</div><div class="w">showers early</div></div>
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">44</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">44</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">45</div><div class="w">late shower?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">39<sup>&deg;</sup></div><div class="d">Cloudy<br>high 57&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">37<sup>&deg;</sup></div><div class="d">Clear<br>high 58&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">39<sup>&deg;</sup></div><div class="d">Cloudy<br>high 57&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Sun</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sat</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Saturday. Nothing yet, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.2"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 12.4" &middot; thru Fri</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 12.4"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.8"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A41.2 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">5% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:31</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 9m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Rain and cloud will hide it anyway, but Saturn is the evening&rsquo;s only bright planet, highest in the south around 8. The moon is a thin sliver that came up at 5:25 this morning and is gone by mid-afternoon, long before dark. New moon Tuesday; the full Cold Moon is Wednesday, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon ignores you today. Take the quiet and the last marshmallow.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A warm, easy moon. Wild things eat out of your hand. Literally, apparently.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A scratchy moon. You picked marshmallows; defend it with your chest.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A cooperative moon. Hand someone a flashlight before the wind asks for it.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon&rsquo;s still in your sign. You get your way today. Spend it on the couch.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Santa at Platter&rsquo;s, free</div></div>
<div class="calrow"><div class="cd">Today</div><div>Bills at Patriots, 4:25</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20</div></div>
</div>
<h2 class="sec">The Week Ahead</h2>
<div class="line"><b>Weather.</b> Last week: forecast highs from 42 Tuesday to 56 Thursday and Friday, and the coldest dawn was 34 Wednesday. This week: rain and wind tonight, showers early Monday at 45, near 29 Monday night, then mostly sunny and mid-40s Tuesday through Thursday.</div>
<div class="line"><b>Games.</b> The Bills are at New England today, then at Green Bay next Sunday night; the Jets come off their bye at home against Denver.</div>
<div class="line"><b>Next Sunday&rsquo;s Spotlight.</b> Kids and AI chatbots.</div>
<h2 class="sec">The Sunday Question</h2>
<div class="qotd"><b>Last week we asked: what&rsquo;s the one Christmas tradition this family can&rsquo;t skip?</b><br><b>Kaylani:</b> &ldquo;Christmas Eve!&rdquo;<br><b>Gregg:</b> &ldquo;Can&rsquo;t be Christmas without Vacation.&rdquo;</div>
<div class="qotd"><b>This week, for the grandparents: what did you do about TV with your kids?</b><br>Send it at <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a>. Answers run here next Sunday under your names.</div>
<h2 class="sec">On This Day</h2>
<p><b>1917.</b> At 9:05 in the morning, the French munitions ship <i>Mont Blanc</i> blew up in the harbor at Halifax, Nova Scotia, about 20 minutes after colliding with the Norwegian ship <i>Imo</i>, HISTORY.com recounts. She was carrying 2,300 tons of picric acid and 200 tons of TNT. More than 1,800 people died and about 9,000 were hurt, 200 of them blinded, in what HISTORY.com calls the most devastating man-made explosion before the atomic age. Halifax still holds a memorial service every Dec. 6 at the bell tower in Fort Needham Park, Britannica notes.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I spend all day pointing at where the wind comes from, and I never go anywhere. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A weather vane.</div>
<div class="s">Forecast, alerts, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, Rochester First, WIVB, WGRZ, the AP, TVLine, Us Weekly, Deadline, Buffalo Rumblings &middot; Spotlight sources linked in it &middot; win odds per Sportradar &middot; On This Day per HISTORY.com and Britannica &middot; snow, records and first-snow history via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':165,'body_html':body,'plate_path':'/home/claude/plate165.jpg','plate_caption':'A black-capped chickadee takes Gregg’s gloved hand for a perch.','headline':'Fort Hood gunman executed · Wind warning tonight · Screen time'}
for p in ['/home/claude/edition-2026-12-06.json',S+'data/edition-2026-12-06.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
