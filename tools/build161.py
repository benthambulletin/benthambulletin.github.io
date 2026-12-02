import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-01.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office. Called Wednesday on Monday.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 160','No. 161')
pre=R(pre,'Tuesday &middot; December 1 &middot; 2026','Wednesday &middot; December 2 &middot; 2026')
pre=R(pre,'<div class="v">42&deg;</div><div class="k">Mostly Cloudy</div>','<div class="v">48&deg;</div><div class="k">Sunny</div>')
pre=R(pre,'<div class="v">4:42</div><div class="k">Sunset</div>','<div class="v">4:41</div><div class="k">Sunset</div>')
pre=R(pre,'<div class="v">5</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">4</div><div class="k">Days to Bills&ndash;Patriots</div>')
COVER=json.load(open('/home/claude/cover161.json'))
pre=R(pre,'alt="A toy elf hanging from a string in front of a lit Christmas tree"','alt="'+COVER['alt']+'"')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
pre=R(pre,'<div class="plate-sub">Elfy&rsquo;s first night on the job: hanging off the living-room light.','<div class="plate-sub">'+COVER['cap'])
D='2026-12-02'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, best Christmas cookie:</b> peanut butter blossoms 2, cut-out sugar cookies 1, pizzelles 0, whatever Joanne makes 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Leah and Gregg went blossoms, Kaylani went sugar cookies. Zero votes for Joanne&rsquo;s cookies, from people who will be eating Joanne&rsquo;s cookies. Bold.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Santa at Platter&rsquo;s, Saturday. Are you coming?</p>
<p style="margin:.2rem 0 .3rem;font-size:.9rem">Platter&rsquo;s Chocolate Factory, 908 Niagara Falls Blvd., North Tonawanda, Saturday 11 to 3. Free; families can meet Santa and take pictures.</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;I&rsquo;m in<br><b>B</b> &nbsp;Maybe, depends on the weather<br><b>C</b> &nbsp;Can&rsquo;t make it<br><b>D</b> &nbsp;Send pictures</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Not one question since yesterday. I&rsquo;ve got a forecast, a lake and an opinion on every one of you, and the box sits there empty like a church parking lot on a Tuesday. Ask me something, damn it.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
answers=chat_box([([("Gregg","Cincinnati")],"Leah got the question and Gregg answered it. This family can&rsquo;t keep its hands off another person&rsquo;s call-out. Leah, your father says Cincinnati. Agree or don&rsquo;t.")], title="From the Group Chat")
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Warren Buffett Dies at 96</h3><p>Warren Buffett, the investor known as the &ldquo;Oracle of Omaha&rdquo; who built Berkshire Hathaway into one of the world&rsquo;s biggest companies, died peacefully Tuesday at 96, the company said, the BBC reports. He had stepped down as chairman only in September.</p><p>He had a western New York tie: Berkshire Hathaway owned The Buffalo News from 1977 to 2020 under his leadership, WGRZ reports. He was worth an estimated $160 billion when he died, the 10th-richest person in the world, by WGRZ&rsquo;s count.</p><div class="pull">&ldquo;Warren Buffett&rsquo;s skill as an investor made him one of the richest men in the world, but his integrity made him one of the most admired.&rdquo; &mdash; Barack Obama, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Baseball Locks Out Its Players</h3><p>Major League Baseball locked out its players early Wednesday after talks on a new labor contract broke down over the owners&rsquo; push for a salary cap, a limit on how much each team can spend on players, NPR reports. It is the sport&rsquo;s 10th work stoppage and puts opening day, March 24, and possibly the whole 2027 season at risk.</p></div></div>
<h2 class="sec">Family Today</h2>
<div class="alert">&#127881; <b>Fifty years ago today: Gregg and Joanne&rsquo;s first date, at the Fireside.</b></div>
<p>Gregg sent it in himself this morning: &ldquo;Today is the 50th anniversary of Joanne and my first date at the fireside restaurant. Look at the wonderful family we&rsquo;ve grown.&rdquo; Happy fiftieth, you two.</p>
""" + answers + """
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>North Tonawanda Loses Its Stray-Dog Shelter</h3><p>The Niagara SPCA is ending its contracts to shelter stray dogs for North Tonawanda, the Town of Lockport and the Town of Niagara on Jan. 31, the <i>Niagara Gazette</i> reports. Executive director Amy Lewis said new state kennel rules will cut the shelter&rsquo;s room for dogs nearly in half, and those three places send it the most strays.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Dunkirk &middot; Boys Fall at Timon</h3><p>Bishop Timon beat Dunkirk&rsquo;s boys 65&ndash;50 Tuesday in Buffalo, the <i>Observer</i> reports. Timon led by only one after a quarter, then outscored Dunkirk 20&ndash;12 in the second and never gave it back.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Rochester &middot; Teachers Want a Raise</h3><p>The Rochester Teachers Association is asking the city school district for a raise and for more attention to teacher safety, WXXI reports. The superintendent says he doesn&rsquo;t blame them but faces a $55 million budget gap, and he says all schools are safe.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>Michael Caine Dies at 93</h3><p>Michael Caine, who won two Oscars, starred in &ldquo;Alfie&rdquo; and &ldquo;The Italian Job&rdquo; and played Batman&rsquo;s butler Alfred in the &ldquo;Dark Knight&rdquo; movies, died peacefully at home Tuesday, his agent told CBS News. For a lot of families he&rsquo;s Scrooge in &ldquo;The Muppet Christmas Carol,&rdquo; and its director, Brian Henson, paid tribute to his &ldquo;delightful&rdquo; Ebenezer, Variety reports.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Alicia Keys Gets the Super Bowl</h3><p>Alicia Keys will perform before Super Bowl LXI in February, Billboard and WGRZ report. She and her husband, Swizz Beatz, have an album, &ldquo;Lovers Rose,&rdquo; coming Feb. 5, ahead of the game.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Kevin Costner&rsquo;s Son Picks Penn State</h3><p>Hayes Costner, Kevin Costner&rsquo;s 17-year-old son, has committed to play Division I volleyball at Penn State, Page Six reports. He announced it on Instagram, thanking his coaches and his family.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Allen Up for Sportsmanship Again</h3><p>Josh Allen is the Bills&rsquo; nominee for the NFL&rsquo;s Art Rooney Sportsmanship Award for the third straight year; he won it in 2024, the first Bill ever to, WGRZ reports. Meanwhile, Dallas waived 37-year-old pass rusher Von Miller, and Buffalo Rumblings says it wouldn&rsquo;t hate him on the Bills&rsquo; practice squad but doesn&rsquo;t see him as a must.</p></div></div>
<div class="wire"><div><h3>Jets: A Roster Move</h3><p>The Jets waived defensive end Nate Lynn, who played in four games, ProFootballTalk reports. Next up: Denver, Dec. 13.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 13</h3><p>Week 13 sheets are open: picks at <a href="https://tally.so/r/RGOakJ">tally.so/r/RGOakJ</a>, standings at <a href="https://benthambulletin.github.io/pool/">benthambulletin.github.io/pool</a>. $5 a week, straight-up winners, the pot to the best record. First lock is Thursday at 8:15, Chiefs at Rams.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+27,16*60+41)
erie=erie_block(json.load(open(S+'data/climate.json')),50,'Tuesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + """
<p class="wlede">I said Wednesday for the lights, and here it is: sunny, 48, barely a breeze. Enjoy it. Thursday hits 56 with gusts to 33, and Friday turns to rain. Joanne. Not one vote for your cookies yesterday. What are you making this year, so we know what they&rsquo;re missing? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">38&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">2&ndash;6</div><div class="s">south</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Sunny</div><div class="s">all day</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">41&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 68 in 1982; 1 in 1976. A year ago: 30 and 24, with 1.5 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Wed</div><div class="i">&#9728;</div><div class="h">48</div><div class="w">sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#127780;</div><div class="h">56</div><div class="w">gusty</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">56</div><div class="w">rain likely</div></div>
  <div><div class="d">Sat</div><div class="i">&#9729;</div><div class="h">53</div><div class="w">showers?</div></div>
  <div><div class="d">Sun</div><div class="i">&#9729;</div><div class="h">50</div><div class="w">showers?</div></div>
</div>
<div class="line"><span class="lbl t">Santa day</span> Saturday: a chance of showers before 7 a.m., then mostly cloudy, high near 53.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">34<sup>&deg;</sup></div><div class="d">Clear<br>high 48&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">34<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 49&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">34<sup>&deg;</sup></div><div class="d">Partly cloudy<br>high 49&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Tue</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Tue</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Tuesday. Nothing in the next two days, either.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 7.4"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.9"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.9"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 9.3"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A13.9 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">35% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:27</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 14m</div><div class="s">1&frac12; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The thinning crescent moon, in Virgo, comes up at 2:04 a.m. and sets at 1:31 Thursday afternoon. In the evening, Saturn is the only bright planet, highest in the south around 8; Jupiter comes up at 10:30 and Mars at 10:57. Next new moon, December 8; next full, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A quiet sky. Lights are up; you get to sit.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>A friendly moon on a fiftieth. Take her somewhere with a fireplace.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Nothing overhead. A quiet day; take it.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon is in your sign again. Joanne, fifty years since the Fireside. Make the cookies anyway.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A friendly moon. Claire, the tree question is still yours.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu</div><div>Sunday Tax picks lock at 8:15, Chiefs at Rams</div></div>
<div class="calrow"><div class="cd">Sat</div><div>Santa at Platter&rsquo;s, 11 to 3, free</div></div>
<div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Sun</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">The Ledger</h2>
<div class="ledger"><div class="num"><div class="cap">How much more a gallon of regular costs in New York than the national average</div><div class="big">41&cent;</div></div>
<div class="txt">The national average fell to $3.48 Tuesday, AAA says; New York&rsquo;s is $3.89, and Erie and Chautauqua counties are still over $4, WGRZ reports.</div></div>
<h2 class="sec">On This Day</h2>
<p><b>1942.</b> In a squash court under the unused football stands at the University of Chicago, Enrico Fermi&rsquo;s team of 48 men and one woman ran the world&rsquo;s first self-sustaining nuclear chain reaction, at 3:25 p.m., Argonne National Laboratory recounts. It ran 28 minutes before Fermi shut it down, and Eugene Wigner passed around a bottle of Chianti in paper cups. It was the first controlled nuclear chain reaction, the start of the atomic age.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I follow you all day in the sun and vanish the moment it goes behind a cloud. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A shadow.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, WGRZ, NPR, the <i>Niagara Gazette</i>, the Dunkirk <i>Observer</i>, WXXI, CBS News, Variety, Billboard, Page Six, Buffalo Rumblings, ProFootballTalk &middot; gas prices per AAA via WGRZ &middot; On This Day per Argonne National Laboratory &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':161,'body_html':body,'plate_path':COVER['path'],'plate_caption':COVER['plain'],'headline':'Warren Buffett dies at 96 · 50 years since Gregg and Joanne’s first date · Santa at Platter’s: who’s in?'}
for p in ['/home/claude/edition-2026-12-02.json',S+'data/edition-2026-12-02.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
