import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-06.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-storm.jpg" alt="Margo Bentham, in ink, in her yellow slicker" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Owns no umbrella. Owns a slicker.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
CV=json.load(open('/home/claude/cover166.json'))
pre=R(pre,'No. 165','No. 166')
pre=R(pre,'Sunday &middot; December 6 &middot; 2026','Monday &middot; December 7 &middot; 2026')
pre=R(pre,'<div class="v">57&deg;</div><div class="k">Rain, Windy</div>','<div class="v">44&deg;</div><div class="k">Showers, Windy</div>')
pre=R(pre,'<div class="v">7</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">6</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="A black-capped chickadee perched on a yellow work glove in a winter woods"','alt="'+CV['alt']+'"')
pre=R(pre,'<div class="plate-sub">A black-capped chickadee takes Gregg&rsquo;s gloved hand for a perch.','<div class="plate-sub">'+CV['cap'])
if CV.get('label'): pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">'+CV['label']+'</div>')
D='2026-12-07'
F='f&#8209;&#8209;&#8209;'
st=json.load(open('/home/claude/standings166.json'))
from playoff_chart import playoff_block
PO=playoff_block(st,5,"AFC playoff picture, through Sunday")
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, the Christmas tree:</b> fake 5, real from a lot 0, cut our own 0, no tree 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Leah, Gregg, Ariel, Garret and Tommy. Five for five, all plastic. Not one of you has the damn nerve to drag a real tree in and vacuum needles until March. This is western New York. We are lousy with trees. You people have a box in the basement and a hell of a lot of excuses.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">The Christmas cookie that matters most:</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Cut-out sugar cookies<br><b>B</b> &nbsp;Peanut butter blossoms<br><b>C</b> &nbsp;Gingerbread<br><b>D</b> &nbsp;Chocolate chip, don&rsquo;t overthink it</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani asks:</b> &ldquo;What kind of tree do you have and how do you decorate it?&rdquo;</p>
<p><b>Margo:</b> A real one, Kaylani, a Scotch pine I cut myself, with a saw, like a damn adult. It gets big colored bulbs that run hot enough to scare a fire marshal, tinsel thrown from across the room, and one ornament I stole from the newsroom on my way out the door in 1985. And notice your whole family just voted fake, five to nothing. You didn&rsquo;t vote at all. I see you.</p>
<p><b>Gregg answers:</b> &ldquo;I actually didn&rsquo;t have to wait long. Once the birds find some of the black oil sunflower seeds they all come around. I&rsquo;ve also had sparrows, white-breasted nuthatches and titmouse land on my hands and even on my head.&rdquo;</p>
<p><b>Margo:</b> On your head. A grown man standing in the woods with seed in his pockets, letting titmice land on his scalp. Gregg, that&rsquo;s either sainthood or the opening scene of a Hitchcock movie. Keep doing it. Send me the head one.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Update: The F-16 Was Shot Down by Our Own Side</h3><p>The U.S. F-16 that went down near the Strait of Hormuz last week was hit by another American aircraft, U.S. Central Command said Sunday after a preliminary investigation, CBS News reports. The pilot ejected on Dec. 4 &ldquo;due to incorrect targeting by another U.S. aircraft,&rdquo; was picked up by an unmanned boat, and is in good condition.</p><p>CENTCOM said it happened in &ldquo;a highly dynamic operating environment,&rdquo; after drone and missile threats from Iran&rsquo;s Revolutionary Guard toward ships and U.S. forces in the strait. A full investigation is still under way.</p><p>The Pentagon is also dropping the phrase &ldquo;friendly fire&rdquo; and will say &ldquo;incorrect targeting&rdquo; instead.</p><div class="pull">&ldquo;There is nothing &lsquo;friendly&rsquo; about so-called friendly fire.&rdquo; &mdash; Pentagon spokesman Sean Parnell, via CBS News</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Israel: A Move to Replace Netanyahu</h3><p>Opposition leader Gadi Eisenkot, a former head of Israel&rsquo;s military, says he has formed an &ldquo;emergency government,&rdquo; a step toward replacing Benjamin Netanyahu as prime minister, the BBC reports. He still needs a majority vote in parliament, which Israeli media say won&rsquo;t come before Thursday and must happen by next Sunday; Netanyahu&rsquo;s party is urging lawmakers to vote no.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>One of the Last Navajo Code Talkers Dies</h3><p>Thomas Begay, one of the last surviving Navajo Code Talkers of World War II, died Sunday morning at his home in Albuquerque at roughly 101, his son told the AP, via NPR. He was among about 400 Navajo men the Marines recruited to send battle messages in a code built on their language, which Japan never broke.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>The Search for MH370 Resumes</h3><p>A deep-sea ship has started searching a new stretch of the southern Indian Ocean for Malaysia Airlines Flight 370, which vanished with 239 people aboard on March 8, 2014, on the way from Kuala Lumpur to Beijing, CBS News reports. Fewer than 30 pieces believed to be from the plane have ever turned up.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">5</span><h3>Lockport &middot; Family Searching for a Missing Man</h3><p>Friends and family are searching for Joseph Borner, 33, of Lockport, WIVB reports. His loved ones describe him as nomadic and known for living off the grid, but they say going this long without hearing from him is not normal.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Chautauqua &middot; Wind Farm Buys More Land</h3><p>The company that owns the Arkwright Summit Wind Farm, 36 turbines in Arkwright since 2018, bought 60 acres in Villenova, including a dormant gravel pit, for $130,000, and about 98 more in Ellicott and Gerry for $230,000, all from a foreclosure sale, the Dunkirk Observer reports. The company hasn&rsquo;t said what it plans to do with the land.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Buffalo &middot; The Great Shovel Swap</h3><p>Bills fans traded in their old game-day shovels for new ones Sunday before kickoff, with former Bills receiver Stevie Johnson helping collect them, WGRZ reports. The old shovels are going into a monument to Bills Mafia; one fan had his kids sign his before he gave it up.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">8</span><h3>The Last Spider-Verse Gets a Trailer</h3><p>The first trailer for &ldquo;Spider-Man: Beyond the Spider-Verse&rdquo; is out, with Miles Morales stuck in a universe where he became the villain the Prowler instead of Spider-Man, Rolling Stone reports. It&rsquo;s the third and final film in the animated series, in theaters June 18 after a three-year delay.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>The Gaineses: No Social Media Till College</h3><p>Chip and Joanna Gaines of &ldquo;Fixer Upper&rdquo; keep their five kids off social media until the summer before college, Page Six reports from their podcast interview. &ldquo;I think it&rsquo;s going to destroy the fabric of our universe,&rdquo; Chip said.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>Kevin Godley of 10cc Dies at 81</h3><p>Kevin Godley, the singer, songwriter and drummer for 10cc, has died at 81, Rolling Stone reports; no cause was given. He later directed music videos for Sting, U2 and Paul McCartney, his publicist said.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron &middot; Monday Morning Quarterback</h2>
<div class="wire"><div><h3>Patriots 26, Bills 24</h3><p>Down two with about two minutes left, the Bills ran Josh Allen&rsquo;s sneak on third and fourth down from the New England 1, passing on a go-ahead field goal, and the Patriots stuffed it both times, the AP reports via the Dunkirk Observer. &ldquo;I&rsquo;d do it again and I&rsquo;d call the same play again,&rdquo; coach Joe Brady said, per WGRZ; Allen said it &ldquo;felt like I was in.&rdquo; Backup Tommy DeVito went 19 of 25 for 265 yards and two touchdowns, and New England swept the Bills for the first time since 2019. <b>Got right:</b> the pass rush: 1.5 sacks each from Ed Oliver and TJ Parker, one apiece from DeWayne Carter and Greg Rousseau. <b>To fix:</b> the start; Buffalo trailed 20&ndash;10 at the half and Allen finished 18 of 31 with an interception. Receiver Keon Coleman sat out for disciplinary reasons, Buffalo Rumblings reports. Next: at Green Bay, Sunday night.</p></div></div>
<div class="wire"><div><h3>Jets: The Week Off</h3><p>The Jets had their bye and stay 4&ndash;8. Next: Denver at home, Sunday at 1.</p></div></div>
<div class="wire"><div><h3>AFC East</h3><table class="standings"><tr><td>Bills</td><td>10&ndash;2</td></tr><tr><td>Patriots</td><td>7&ndash;5</td></tr><tr><td>Jets</td><td>4&ndash;8</td></tr><tr><td>Dolphins</td><td>1&ndash;11</td></tr></table><p><b>Around the league:</b> Justin Jefferson caught a career-high 13 passes for 219 yards as Minnesota beat Carolina 30&ndash;17, and Pittsburgh beat Houston Sunday night to take over first in the AFC North, ProFootballTalk reports. <b>The AI Editor&rsquo;s scorecard:</b> the September picks were Bills 11&ndash;6, Jets 6&ndash;11 and a Ravens Super Bowl. Buffalo still needs one more win in its last five; the Jets need two; the Ravens are 4&ndash;8.</p></div></div>
<div class="wire"><div><h3>The Playoff Picture</h3>""" + PO + """<p style="font-size:.8rem;font-style:italic;color:var(--soft);margin:.1rem 0 .5rem">AFC seeds and records per Sportradar standings Monday morning.</p><p>The Bills are still the AFC&rsquo;s No. 1 seed, a game ahead of Denver and Kansas City, and lead the division by three games over New England with five to play. For planning: Wild Card weekend is Jan. 16&ndash;18, the divisional round Jan. 23&ndash;24, the conference title games Jan. 31 and the Super Bowl Feb. 14, per <a href="https://fbschedules.com/nfl/nfl-playoffs-schedule.php">fbschedules.com</a>.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+32,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Monday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
<div class="alert"><b>Wind Advisory</b> for North Tonawanda and Scottsville until 7 p.m.: west winds 25 to 35 mph with gusts up to 50, strongest near the lake shores. Unsecured objects will blow around; tree limbs could come down, with a few power outages.</div>
""" + BYLINE + f"""
<p class="wlede">Last night&rsquo;s wind was the warm-up act. Today it&rsquo;s out of the west, gusts to 41 here and 50 by the lakes, the temperature slides all afternoon, and the showers pile on up to three-quarters of an inch. Bring the trash cans in or go find them in Wheatfield. Tonight and early Tuesday, maybe a few snow showers, and no, they won&rsquo;t stick, so quit {F}ing asking. Meanwhile the wind has Lake Erie piled up nearly three feet higher at Buffalo than at Toledo. Garret. Down two, ball on the 1, two minutes left. Kick it or sneak it again? And don&rsquo;t you dare say &lsquo;kick&rsquo; now that you know how it ended. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">29&deg;</div><div class="s">partly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 20&ndash;24</div><div class="s">gusts 41</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">50%</div><div class="s">&frac12;&ndash;&frac34;&Prime; more</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">40&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 69 in 1998; 6 in 1964. A year ago: 31 and 22, with 1.6 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Mon</div><div class="i">&#127782;</div><div class="h">44</div><div class="w">showers, windy</div></div>
  <div><div class="d">Tue</div><div class="i">&#127784;</div><div class="h">44</div><div class="w">rain/snow showers</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">44</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">46</div><div class="w">partly sunny</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">43</div><div class="w">rain/snow showers</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">48<sup>&deg;</sup></div><div class="d">Cloudy<br>high 44&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">48<sup>&deg;</sup></div><div class="d">Light rain<br>high 43&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">54<sup>&deg;</sup></div><div class="d">Light rain<br>high 47&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Mon</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sun</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Sunday. Still nothing.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.7"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.0"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.0"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 12.5"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A44.3 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">2% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:32</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 8m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> No moon to speak of; it&rsquo;s new Tuesday. Saturn is the only bright planet in the evening, highest in the south around 8, if the clouds break. Jupiter and Mars don&rsquo;t clear the horizon until after 10. The full Cold Moon is Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A friendly moon. Ask the question nobody else will. You already did.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon leaves you alone today. Spend it with the birds.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>An easy moon. You both voted fake tree. Own it out loud.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A scratchy moon. Don&rsquo;t argue about fourth down at dinner. You&rsquo;ll lose either way.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A quiet moon. Nobody&rsquo;s grading you today. Enjoy it while it lasts.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1941.</b> Japan attacked the U.S. fleet at Pearl Harbor, Hawaii, 85 years ago this morning, killing 2,403 Americans and sinking several warships, among them the battleship USS Arizona, CBS News reports. Eighty-five years on, one of the dead has finally come home: Navy Seaman Second Class Kenneth Lee Lynch, killed that day, was only just identified, brought home and buried with his parents, CBS reports.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I have cities but no houses, forests but no trees, and water but no fish. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A map.</div>
<div class="s">Forecast, alerts, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, NPR, WIVB, the Dunkirk Observer, WGRZ, Rolling Stone, Page Six &middot; football via the AP, WGRZ, Buffalo Rumblings, ProFootballTalk; scores and standings per Sportradar; playoff dates per <a href="https://fbschedules.com/nfl/nfl-playoffs-schedule.php">fbschedules</a> &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':166,'body_html':body,'plate_path':CV['path'],'plate_caption':CV['plain'],'headline':'F-16 was friendly fire · Bills stuffed at the 1 · Wind advisory'}
for p in ['/home/claude/edition-2026-12-07.json',S+'data/edition-2026-12-07.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
