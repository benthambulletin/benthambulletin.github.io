import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-15.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'




from PIL import Image

from PIL import Image
pre=R(pre,'No. 174','No. 175')
pre=R(pre,'Tuesday &middot; December 15 &middot; 2026','Wednesday &middot; December 16 &middot; 2026')
pre=R(pre,'<div class="v">40&deg;</div><div class="k">Gray, Raw</div>','<div class="v">35&deg;</div><div class="k">Snow Showers</div>')
pre=R(pre,'<div class="v">4</div><div class="k">Days to Bears&ndash;Bills</div>','<div class="v">3</div><div class="k">Days to Bears&ndash;Bills</div>')
pre=R(pre,'alt="A close-up of a small red scratch on a child&rsquo;s back"','alt="An Elf on the Shelf doll on a kitchen counter holding a toy medicine syringe, beside a pouch of fruit snacks and a bag of Hershey&rsquo;s Kisses"')
pre=R(pre,'<div class="plate-sub">The scratch, as reported by Luka, 3, who says it really hurts.','<div class="plate-sub">The elf, on duty overnight with medicine, fruit snacks and a bag of Kisses for the injured party.')
D='2026-12-16'
Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate175.jpg',quality=88)
fam="""<h2 class="sec">Family Today</h2>
<p><b>Update on the scratch.</b> Care of Tuesday&rsquo;s injured party has been taken over by the elf, who turned up overnight with medicine, fruit snacks and a bag of Kisses. Nobody else in the household thought to bring snacks. The paper notes this without comment.</p>
<p>Leah, Tommy: something for the paper this week? <a href="https://tally.so/r/rjxDpl">Send it here.</a></p>
"""
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, when the lights come down:</b> one vote each. New Year&rsquo;s Day, Leah; Jan. 6, Kaylani; when it&rsquo;s warm enough for the ladder, Tommy; they don&rsquo;t, Ariel.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Four people, four answers, zero agreement. Leah has hers in the bin by lunch on the first. Kaylani looked up a feast day to buy herself five more days. Tommy is waiting on April and a ladder. And Ariel just admitted her lights are up all year, which makes them porch decor now, not Christmas lights.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">What do you leave out for Santa?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Cookies and milk<br><b>B</b> &nbsp;Cookies and a beer<br><b>C</b> &nbsp;Carrots for the reindeer<br><b>D</b> &nbsp;Nothing. He&rsquo;s fine.</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Margo:</b> Not one question. I&rsquo;ve got a form, a link and a damn button the size of a school bus, and the only one in this family showing initiative is a doll on the kitchen counter. Ask me something before the elf takes my job too.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
desk="""<h2 class="sec">From Margo&rsquo;s Desk</h2>
<p>Hochul has until Saturday to sign the SUNNY Act, the bill that would let you plug up to 1,200 watts of solar panels into a regular outlet on your porch or balcony and just tell the utility within 30 days, instead of begging its permission. Sign the damn thing, Kathy. A kit under $3,000 can knock $400 to $800 a year off a power bill, by Solar United Neighbors&rsquo; math, and nine states and more than a million balcony systems in Germany are already doing it. The worry is real: house wiring wasn&rsquo;t built to push power backward, utilities fret about line workers in a blackout, and the national safety standard is still stuck in committee. The bill only allows lab-certified gear, as it should. But waiting on the rulebook means waiting on a standard nobody&rsquo;s finished and an electrical code that won&rsquo;t change until 2029, while your electric bill keeps showing up like a ransom note. Certified panels, a heads-up to the utility, and get the hell out of the way.</p>
<p style="text-align:right;font-style:italic;margin:.2rem 0 0">&mdash; Margo</p>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>A Murder Charge in the Alex Pretti Shooting</h3>
<p>Minnesota prosecutors on Tuesday charged Border Patrol agent Jesus Ochoa, 44, of McAllen, Texas, with second-degree murder in the January shooting death of Alex Pretti, a former ICU nurse and U.S. citizen killed during protests against the federal immigration crackdown in Minneapolis, CBS News and the BBC report. Hennepin County issued a warrant for his arrest and is seeking a $1 million bond.</p>
<p>Prosecutors say Pretti was shot 10 times in five seconds, PBS reports, and bystanders&rsquo; video of the shooting was seen around the country. He was killed weeks after Renee Good, another U.S. citizen, was shot by federal immigration agents in the city, the BBC reports. Each of the two counts carries up to 40 years.</p>
<p>The case faces a steep legal fight: the Justice Department says it falls under federal jurisdiction. Pretti&rsquo;s family called the path to justice &ldquo;torturous and cruel&rdquo; and accused the federal government of shielding the agent who shot him.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>A Blood Test for Dozens of Cancers</h3><p>The FDA on Tuesday approved Grail&rsquo;s Galleri, the first test cleared to screen apparently healthy people 50 and older for dozens of kinds of cancer with a single blood draw, the AP reports via CBS News. It doesn&rsquo;t diagnose anything, so a positive result means more tests, and a negative one doesn&rsquo;t guarantee someone is cancer-free; the FDA says it doesn&rsquo;t replace mammograms, colon cancer checks and other long-recommended screenings.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>$1 Billion for Food Banks</h3><p>MacKenzie Scott gave $1 billion to Feeding America, the country&rsquo;s largest network of hunger-relief groups, the biggest gift in the nonprofit&rsquo;s history and Scott&rsquo;s largest publicly disclosed donation, the AP reports via PBS. The money comes with no restrictions and will be spread across its network of more than 250 food banks and the pantries and meal programs they serve.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>The War&rsquo;s Biggest Prisoner Swap</h3><p>Russia and Ukraine exchanged 500 prisoners of war each on Tuesday, the first stage of what is expected to be the largest swap of the nearly five-year war, NPR reports. More were due Wednesday, for an expected total of more than 3,000, and President Zelensky said seriously ill and severely wounded soldiers were among the Ukrainians freed, the BBC reports.</p></div></div>
""" + fam + """<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">5</span><h3>Niagara Falls &middot; The Shelter Needs a Boiler</h3><p>The Niagara Gospel Mission is trying to raise $30,000 to replace a broken boiler at its Portage Road shelter, a little more than a week before Christmas, the Niagara Gazette reports. Volunteers and staff cooked roughly 2,400 Thanksgiving meals for this year&rsquo;s Feed the Falls.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Clymer &middot; The School Merger Fails</h3><p>A proposed merger of the Clymer, Sherman and Panama school districts failed Tuesday: Clymer and Panama voted yes, but Sherman voted it down 369&ndash;314, and it needed all three, the Dunkirk Observer reports. The boards can stay as they are, try the same merger again after a year and a day, or start over on a two-district merger.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Rochester &middot; A Burger for Every Cook Touchdown</h3><p>Every time Bills running back James Cook has scored a touchdown this season, Bill Gray&rsquo;s has given Rochester-area Bills fans a free cheeseburger, and the chain is now giving away 50,000 of them, Rochester First reports. &ldquo;I rather enjoy it. It&rsquo;s a nice treat,&rdquo; said Webster fan John Wilbert.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">8</span><h3>Cameo&rsquo;s Nathan Leftenant Dies at 73</h3><p>Nathan Leftenant, a founding member of the funk and R&amp;B group Cameo, died Saturday at 73, Billboard reports. Former bandmates announced it on Facebook; earlier this month they had said he was hospitalized with a serious illness.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Belichick, Scrubbed</h3><p>Jordon Hudson appears to have wiped every photo of Bill Belichick from her Instagram, Page Six reports, though the two, who split late last year, were together in New York over the weekend at the Army-Navy Gala. Hudson is 25; Belichick, now coaching North Carolina, is 74.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>The Sussexes&rsquo; Christmas Card</h3><p>Prince Harry and Meghan released their Christmas card Tuesday, a rare look at Archie, 7, and Lilibet, 5, holding hands at a window of their new house in the English countryside, E! News reports. The couple moved back to England in August after six years in North America.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Blue, Not Gray, for the Bears</h3><p>The Bills won&rsquo;t wear their gray &ldquo;Nickel City&rdquo; uniforms against Chicago on Saturday night, the team said Tuesday; they&rsquo;ll wear blue jerseys with red helmets instead, WIVB reports. And that late first-and-goal in Green Bay was on purpose: per a team source, the plan was to get the first down without scoring so the Packers couldn&rsquo;t get the ball back, ProFootballTalk reports.</p></div></div>
<div class="wire"><div><h3>Jets: Bailey Chases the Sack Title</h3><p>Rookie David Bailey has 12.5 sacks, one behind Cincinnati&rsquo;s Boye Mafe for the NFL lead, and is bidding to become the first rookie to lead the league since sacks became official in 1982, Gang Green Nation reports. The Jets, 4&ndash;9, are at Arizona Sunday at 4:05.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 15</h3><p>Week 15 is open: $5, pick the straight-up winners, best record takes the pot. Picks lock at each kickoff, starting Thursday at 8:15 with the 49ers at the Chargers, and the Bills&ndash;Bears game is Saturday night. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
""" + desk
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+40,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),48,'Tuesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Cloudy, 35, and a few snow showers this morning that won&rsquo;t amount to a damn thing. More flakes after 3 a.m., same story. Buffalo still hasn&rsquo;t had a measurable flake this season. Friday brings rain and snow showers, and that&rsquo;s the day the record lives or dies: get through it with nothing and it&rsquo;s the latest first snow here since at least 1943, and I&rsquo;ll be insufferable. Claire, I&rsquo;m covering your next wrestling match. Press pass, notebook, front row. You don&rsquo;t have to tell me when it is. I&rsquo;ll find out. I always find out.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">27&deg;</div><div class="s">snow late?</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">NW 8&ndash;12</div><div class="s">gusts 25</div></div>
  <div class="wxc"><div class="k">Snow</div><div class="v">30%</div><div class="s">before 1 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">37&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 64 in 1984 and 2021; 3 in 1945. A year ago: 33 and 18, with a tenth of an inch of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Wed</div><div class="i">&#127784;</div><div class="h">35</div><div class="w">snow showers</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">37</div><div class="w">partly sunny</div></div>
  <div><div class="d">Fri</div><div class="i">&#127783;</div><div class="h">38</div><div class="w">rain, snow</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">35</div><div class="w">partly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127784;</div><div class="h">42</div><div class="w">snow showers?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">34<sup>&deg;</sup></div><div class="d">Cloudy<br>high 35&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">36<sup>&deg;</sup></div><div class="d">Cloudy<br>high 37&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">32<sup>&deg;</sup></div><div class="d">Light snow<br>high 34&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">48<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Tue</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Tue</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Tuesday.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 14.8"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 20.1" &middot; thru Sun</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 20.1"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 18.6"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A4.8 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">45% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:40</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 2m</div><div class="s">under a min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> If the clouds break, a moon just shy of half sits in Pisces and stays up past midnight, with Saturn high in the south around 7 and Jupiter rising in the east at 9:36. Full Cold Moon a week from tonight, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A quiet sky for you. Rest up; the week asks less than you think.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon swims your way today. Go easy and say yes to the second cup of coffee.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Nothing up there is aimed at you. Use the peace to wrap something.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon is on the far side of the sky from you and Mercury is muddling messages. Read the text twice before you answer it.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A soft moon on your side. Take the easy win today; it&rsquo;s offered.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu 17</div><div>49ers at Chargers, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas &middot; Bills at Denver, 4:30</div></div>
<div class="calnote">Migraine log: Gregg, two days ago (Monday). December so far: Gregg 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1773.</b> Colonists disguised as Mohawk Indians boarded three ships in Boston Harbor, the Dartmouth, the Eleanor and the Beaver, and dumped 342 chests of British tea into the water, HISTORY recounts. The tea was worth nearly $2 million in today&rsquo;s money. Parliament answered the next year with the Coercive Acts, closing Boston to shipping and putting Massachusetts under military rule, and the colonies answered that with the First Continental Congress.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I get wrapped around something every December, ripped off in seconds, and somebody always tries to fold me up and save me for next year. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Wrapping paper.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, PBS/AP, NPR, the Niagara Gazette, the Dunkirk Observer, Rochester First, Billboard, Page Six, E! News &middot; football via Sportradar, WIVB, ProFootballTalk &middot; Margo&rsquo;s Desk per Canary Media, Stateline and Solar United Neighbors &middot; On This Day per HISTORY &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':175,'body_html':body,'plate_path':'/home/claude/plate175.jpg','plate_caption':"The elf, on duty overnight with medicine, fruit snacks and a bag of Kisses for the injured party.",'headline':'Agent charged with murder in Pretti killing · The elf takes over · First-snow record watch'}
for p in ['/home/claude/edition-2026-12-16.json',S+'data/edition-2026-12-16.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
