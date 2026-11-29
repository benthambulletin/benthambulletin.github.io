import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
S='/home/claude/site/'
spot=open('/home/claude/spot158.html').read(); lake=open('/home/claude/lake158.html').read()
y=json.load(open('/home/claude/edition-2026-11-28.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
pre=R(pre,'No. 157','No. 158')
pre=R(pre,'Saturday &middot; November 28 &middot; 2026','Sunday &middot; November 29 &middot; 2026')
pre=R(pre,'<div class="v">46&deg;</div><div class="k">Showers, Windy</div>','<div class="v">52&deg;</div><div class="k">Rain Tonight</div>')
pre=R(pre,'<div class="v">4:43</div><div class="k">Sunset</div>','<div class="v">4:42</div><div class="k">Sunset &middot; 1 min less</div>')
pre=R(pre,'<div class="v">8</div><div class="k">Days to Bills&ndash;Patriots</div>','<div class="v">7</div><div class="k">Days to Bills&ndash;Patriots</div>')
pre=R(pre,'alt="A young boy in pajamas coloring at a small table"','alt="A young boy hanging ornaments on a Christmas tree"')
s0=pre.find('<div class="plate-sub">'); s1=pre.find('</div>',s0)
pre=pre[:s0]+'<div class="plate-sub">On tree duty. Photo by Kaylani.'+pre[s1:]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Teaching now. God help us all.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
P='https://tally.so/r/gbGYaN?poll=2026-11-29&amp;pick='
btn='display:block;border:1px solid var(--rule,#d3b88f);border-radius:8px;padding:.5rem .8rem;margin:.35rem 0;text-decoration:none;color:inherit;background:rgba(255,255,255,.35)'
F='f&#8209;&#8209;&#8209;'
poll=f'''<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, best leftover:</b> turkey sandwich 2, stuffing 1, pie for breakfast 1, cold mashed potatoes 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Kaylani and Gregg took the sandwich, like adults. Leah went down alone with the stuffing. Garret ate pie for breakfast and voted for it, which is a confession, not a vote. Four of ten. The rest of you, I see you.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">A family viewing of <i>Christmas Vacation</i> this year: in or out?</p>
<a href="{P}A" style="{btn}"><b>A</b> &nbsp;In</a>
<a href="{P}B" style="{btn}"><b>B</b> &nbsp;Out</a>
<a href="{P}C" style="{btn}"><b>C</b> &nbsp;In, if someone else hosts</a>
<p style="font-size:.85rem;font-style:italic;margin-top:.4rem">Tap one, pick your name, done. Results and Margo&rsquo;s verdict tomorrow.</p>
'''
ask=f'''<h2 class="sec">Ask Margo</h2>
<p>Not one question since Kaylani&rsquo;s on Tuesday. Ten of you, a form that takes thirty seconds, and nothing. I got fired on live television for less than this. Ask me something, anything: the weather, the Bills, your brother. I answer every damn one.</p>
<div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div>
'''
news='''<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Mike Love of the Beach Boys Dies at 85</h3><p>Mike Love, who co-founded the Beach Boys and sang lead on &ldquo;Surfin&rsquo; U.S.A.&rdquo; and &ldquo;California Girls,&rdquo; died Saturday night, &ldquo;surrounded by family,&rdquo; his publicist, Katie Altman, said, NPR and CBS News report. He was 85, and no cause of death was given.</p><p>Love started the band in 1961 with his cousins, the Wilson brothers, Brian, Carl and Dennis, and their friend Al Jardine, Billboard reports; their harmonies made it one of the most influential acts in rock and roll, CBS reports. Billboard calls him a co-writer of &ldquo;Good Vibrations.&rdquo;</p><p>Rolling Stone says Love kept the Beach Boys brand alive for more than 50 years; he appeared onstage at an October show but appeared very frail.</p><div class="pull">&ldquo;An American cultural icon, he will be remembered for his singular talent and inspiration to generations of musicians.&rdquo; &mdash; Katie Altman</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Los Angeles Shaken, No Serious Injuries</h3><p>A preliminary magnitude 5.0 earthquake struck about 6 miles off Manhattan Beach Saturday morning, followed by nearly 20 aftershocks above 2.5, the U.S. Geological Survey said, CBS News reports. The Los Angeles Fire Department reported no significant injuries or damage; some glass shattered inside a terminal at LAX.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Spain Votes Today</h3><p>Spaniards are voting in a snap general election that Prime Minister Pedro S&aacute;nchez called eight months early after lawmakers rejected his housing plan, the BBC reports. Polls show him narrowly behind the conservative People&rsquo;s Party, which may need the far-right Vox party to govern; first results come around 3 p.m. our time.</p></div></div>
''' + spot + '''
<h2 class="sec">Family Today</h2>
<p>Kaylani sent today&rsquo;s cover: Luka, decorating the tree. The tree is up. Nobody else gets to say it&rsquo;s too early.</p>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Niagara Falls &middot; $38 Million for the Air Base</h3><p>The U.S. Senate&rsquo;s 2027 military construction proposal includes $38 million for the Niagara Falls Air Reserve Station, the Niagara Military Affairs Council announced, the <i>Niagara Gazette</i> reports. It would be the last of the money needed for the base&rsquo;s new Combined Operations Alert Facility.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Cheektowaga &middot; Airport Threat Was Unfounded</h3><p>A reported bomb threat aboard a Southwest flight from Florida Saturday night at Buffalo Niagara International Airport was &ldquo;unfounded,&rdquo; the Niagara Frontier Transportation Authority said after NFTA Police investigated, WIVB and WGRZ report. Just over 120 people were aboard, and all were safe, the NFTA told WKBW.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Buffalo &middot; The Navy Ships Are Lit</h3><p>The Buffalo and Erie County Naval Park has strung its ships with holiday lights for a new event, Deck the Hulls, WIVB reports. It runs on select nights through Dec. 26.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Fincher Might Be Done</h3><p>David Fincher, 64, says &ldquo;The Further Mis-Adventures of Cliff Booth,&rdquo; his sequel to Tarantino&rsquo;s &ldquo;Once Upon a Time&hellip; in Hollywood,&rdquo; could be his last movie, the Hollywood Reporter reports. &ldquo;I&rsquo;ve been directing since I was 20,&rdquo; he said; the film is in theaters now and lands on Netflix Dec. 23, Deadline reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Donny Osmond, Garden Hose</h3><p>Donny Osmond, 68, posted video of himself in a gray suit, hosing down a neighbor&rsquo;s barbecue fire on his way home from church, Page Six reports. &ldquo;The flames were just about to reach the house,&rdquo; he wrote.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Tonight: Bertha vs. Agnes</h3><p>&ldquo;The Gilded Age&rdquo; on HBO sets up a showdown between Bertha and Agnes tonight, and Pilate folds under pressure on &ldquo;The Chosen,&rdquo; TVLine reports. Hallmark has &ldquo;Miles to Christmas&rdquo; with Ashley Williams.</p></div></div>
''' + poll + ask + '''
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Off Today</h3><p>After Thursday&rsquo;s 13&ndash;10 win over Kansas City, the Bills have the weekend off. The NFL fined Josh Allen $11,941 for a facemask in the win over Miami, WGRZ reports. Next up: at New England, Sunday, Dec. 6, at 4:25.</p></div></div>
<div class="wire"><div><h3>Jets: at Miami, 1:00</h3><p>The Jets get T&rsquo;Vondre Sweat, their best run defender, back from injured reserve for today&rsquo;s game at Miami, Gang Green Nation reports; without him they&rsquo;ve allowed more than 150 rushing yards a game. Miami starts backup quarterback Kyle McCord.</p></div></div>
'''
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+24,16*60+42)
erie=erie_block(json.load(open(S+'data/climate.json')),50,'Saturday')
alm='''<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
''' + BYLINE + '''
<p class="wlede">Gray and mild, 52, and enjoy it, because the rain moves in after 4 and doesn&rsquo;t quit all night: a quarter to half an inch. Monday the wind comes out of the west, gusting to 33, and the freeze is back by Monday night. Gregg. I asked what job you always get stuck with on Thanksgiving, and you sent me a goddamn Sabres gravy boat with two exclamation points. Sweetheart, that&rsquo;s a dish, not a job. What the hell do you actually do all day, besides guard the gravy? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">42&deg;</div><div class="s">rain</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">6&ndash;9</div><div class="s">mph, south</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">30%</div><div class="s">after 4; tonight 100%</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">43&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>''' + crv + '''
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 68 in 2006; 8 in 1955. A year ago: 33 and 26.</div>
''' + lake + '''
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">52</div><div class="w">rain late</div></div>
  <div><div class="d">Mon</div><div class="i">&#127788;</div><div class="h">46</div><div class="w">windy, showers a.m.</div></div>
  <div><div class="d">Tue</div><div class="i">&#127780;</div><div class="h">42</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">50</div><div class="w">partly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9729;</div><div class="h">55</div><div class="w">mostly cloudy</div></div>
</div>
<div class="line"><span class="lbl t">Frost watch</span> Below freezing Monday night, 28 in North Tonawanda and 29 in Scottsville; Dunkirk stays at 33.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">46<sup>&deg;</sup></div><div class="d">Cloudy<br>high 52&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">43<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 53&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">45<sup>&deg;</sup></div><div class="d">Cloudy<br>high 54&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">50<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Sat</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Sat</div></div>
</div>
''' + erie + '''
<div class="line">Buffalo&rsquo;s end of the lake is still riding high, and Monday&rsquo;s west wind, gusting to 33, tends to push more water this way.</div>
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Saturday. Still zero.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 6.1"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">n/a</div><div class="d">normal 8.2"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 8.2"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 7.7"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#3a2a1c" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A15.7 46 0 0 0 50 4Z" fill="#f4e5b4"/></svg><div class="s">67% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:24</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 18m</div><div class="s">1&frac12; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> the waning moon rises at 10:32 p.m. in Cancer and sets at 12:29 Monday afternoon. Saturn is the evening&rsquo;s bright planet, highest in the south around 8, if the clouds allow; Jupiter rises at 10:41, Mars at 11:03. Next new moon, December 8; next full, December 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon is on your side. Whatever you hung on that tree stays where you hung it.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Nothing in your corner today. Answer Margo; she will not drop it.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon is in your sign. Leah, the stuffing vote was brave. Tommy, that Jets question is still open.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A quiet sky and a quiet Sunday. Take it.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon is leaning on you, and it&rsquo;s at odds with talky Mercury. Think before you text the group.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Jets at Dolphins, 1:00</div></div>
<div class="calrow"><div class="cd">Sat</div><div>UB vs. Toledo, MAC championship</div></div>
<div class="calrow"><div class="cd">Dec. 6</div><div>Bills at Patriots, 4:25</div></div>
</div>
<h2 class="sec">The Week Ahead</h2>
<div class="line"><b>Weather.</b> Last week: forecast highs 39 to 48 after last Sunday&rsquo;s 65, and the coldest dawn was 23 on Wednesday. This week: rain tonight, a windy Monday, a freeze Monday night, then 42 Tuesday climbing to 55 by Thursday.</div>
<div class="line"><b>Games.</b> The Jets today; UB plays for the MAC title Saturday; the Bills are back next Sunday at New England.</div>
<div class="line"><b>The stretch.</b> The regular season ends Jan. 10 with Jets at Bills; Super Bowl LXI is Feb. 14 at SoFi Stadium in Los Angeles.</div>
<div class="line"><b>Next Sunday&rsquo;s Spotlight.</b> Small children and screen time.</div>
<h2 class="sec">The Sunday Question</h2>
<div class="qotd"><b>Last week we asked what one Thanksgiving job you always end up with.</b><br><b>Gregg:</b> &ldquo;It has to be a Sabres gravy boat &#8252;&#65039;&rdquo;</div>
<div class="qotd"><b>This week: what&rsquo;s the one Christmas tradition this family can&rsquo;t skip?</b><br>Send it at <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a>. Answers run here next Sunday under your names.</div>
<h2 class="sec">On This Day</h2>
<p><b>1929.</b> Richard Byrd flew over the South Pole, the first flight there ever, History.com recounts. He and pilot Bernt Balchen, with two more aboard the plane <i>Floyd Bennett</i>, took off from their base, Little America, on the Ross Ice Shelf and flew 18 hours and 41 minutes there and back. Climbing onto the polar plateau, the plane cleared a mountain pass by a few hundred yards. Magnetic compasses are useless that close to the pole, so Byrd navigated with a sun compass.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">You put me away neatly every January, and every December I come out in a knot anyway. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A string of Christmas lights.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; Lake School history per NOAA GLERL (GLSEA) and ACIS &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via NPR, CBS News, Billboard, Rolling Stone, the BBC, the <i>Niagara Gazette</i>, WIVB, WGRZ, WKBW, the Hollywood Reporter, Deadline, Page Six, TVLine, Gang Green Nation &middot; Spotlight per Lundbeck and News-Medical &middot; schedule per ABC7 and Sportradar &middot; On This Day per History.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#127809; &#127810; &#127809;</div></div>'''
body=pre+news+alm
ed={'date':'2026-11-29','no':158,'body_html':body,'plate_path':'/home/claude/plate158.jpg','plate_caption':'On tree duty. Photo by Kaylani.','headline':'Beach Boys’ Mike Love dies at 85 · Margo’s Lake School · the month in migraine'}
for p in ['/home/claude/edition-2026-11-29.json',S+'data/edition-2026-11-29.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',len(body),bool(erie))
