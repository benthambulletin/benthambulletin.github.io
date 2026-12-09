import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-08.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 167','No. 168')
pre=R(pre,'Tuesday &middot; December 8 &middot; 2026','Wednesday &middot; December 9 &middot; 2026')
pre=R(pre,'<div class="v">43&deg;</div><div class="k">Mostly Sunny</div>','<div class="v">45&deg;</div><div class="k">Mostly Sunny</div>')
pre=R(pre,'<div class="v">5</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">4</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="Gray water stretching to a far, low line of hills under a cloudy sky, seen from a wooded hilltop"','alt="The U.S. Embassy in Havana, a tall stone-and-glass building behind an iron fence, with the American flag"')
pre=R(pre,'<div class="plate-sub">Gregg says those hills on the far horizon are the Niagara Escarpment, about 60 miles from the cabin, and they&rsquo;ve never looked bigger. Photo by Gregg.','<div class="plate-sub">The U.S. Embassy in Havana, the city that gave &ldquo;Havana syndrome&rdquo; its name; file photo. Photo: U.S. Department of State, public domain')
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
D='2026-12-09'
F='f&#8209;&#8209;&#8209;'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, the first Christmas movie:</b> Christmas Vacation 4, Elf 0, Home Alone 0, It&rsquo;s a Wonderful Life 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Garret, Ariel, Gregg and one gutless wonder who signed in as &ldquo;Someone else.&rdquo; Four for Vacation, which surprises nobody, since Gregg told this paper Sunday it can&rsquo;t be Christmas without it. Not one vote for It&rsquo;s a Wonderful Life. Jimmy Stewart is rolling in his grave, and I&rsquo;d join him if I could get a cigarette down there.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Outdoor Christmas lights: where does this family stand?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Colored, the more the better<br><b>B</b> &nbsp;White only, we have taste<br><b>C</b> &nbsp;Inflatables in the yard<br><b>D</b> &nbsp;Nothing; the neighbors can carry it</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Gregg writes:</b> &ldquo;Only 6 more minutes of sunshine loss until it starts the other way.&rdquo;</p>
<p><b>Margo:</b> Six when you sent it, Gregg. Five this morning: 9 hours 6 minutes of daylight today, bottoming out at 9 hours 1 minute around the 21st, then the sun starts crawling back. You are the only person in this family keeping score on the actual sun, which makes you either the smartest one here or the most retired. The rest of you haven&rsquo;t sent me a single damn question. Gregg sends birds, hills and astronomy. What the {F} are you people doing all day?</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>House Panel: Spy Agencies Brushed Off &lsquo;Havana Syndrome&rsquo;</h3><p>U.S. intelligence officials, the CIA among them, interfered with medical findings about &ldquo;Havana syndrome,&rdquo; the unexplained brain condition reported by hundreds of American diplomats and government workers overseas, the House Intelligence Committee said Tuesday, NPR reports. The Republican-led committee says the agencies dismissed medical experts&rsquo; findings on brain injuries, gave outsized weight to one government study and mocked victims.</p><p>The 83-page public report doesn&rsquo;t answer the two big questions: what causes the condition, and whether a foreign adversary was behind it. The committee also finished a more detailed classified version.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>Houthi Strike Hits a Riyadh Skyscraper</h3><p>At least 13 people were hurt when the Kingdom Tower, one of the tallest buildings in the Saudi capital, was damaged in an attack by Yemen&rsquo;s Iran-backed Houthis Tuesday night, the BBC reports. The Saudi-led coalition said two ballistic missiles were intercepted; it isn&rsquo;t clear whether debris or another missile hit the tower.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Lockport &middot; Homeless Told to Clear the Camps</h3><p>Lockport police on Tuesday served notices to vacate on people living in homeless camps on city property, including along a slope above the Erie Canal at the foot of Main Street, the Lockport Journal reports. Mayor John Lombardi III cited the state&rsquo;s trespassing law, and advocates from Niagara Falls came to offer help, the Niagara Gazette reports.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Monroe County &middot; A $1.6 Billion Budget</h3><p>The Monroe County Legislature passed a roughly $1.6 billion budget for 2027 on a 28&ndash;1 vote Tuesday night, lowering the county&rsquo;s property tax rate, Rochester First reports. Questions remain over housing assistance money and a proposed entrance fee for the Lilac Festival.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Fredonia &middot; $40,000 for the Opera House</h3><p>The 1891 Fredonia Opera House got a $40,000 grant from the state Council on the Arts, one of the largest it has received in 30 years of annual awards, executive director Rick Davis said, the Dunkirk Observer reports. The council gave out $80.6 million this year to arts nonprofits and artists in all 10 regions of the state.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>&lsquo;9 to 5,&rsquo; &lsquo;Nemo&rsquo; and &lsquo;The Avengers&rsquo; Get Preserved</h3><p>&ldquo;The Avengers,&rdquo; Dolly Parton, Jane Fonda and Lily Tomlin&rsquo;s &ldquo;9 to 5,&rdquo; and Pixar&rsquo;s &ldquo;Finding Nemo&rdquo; are among 25 films added to the National Film Registry, Variety reports. The Library of Congress picks movies each year to preserve as culturally, historically or aesthetically important; &ldquo;Stand by Me&rdquo; and &ldquo;Rain Man&rdquo; made it too, per The Hollywood Reporter.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>Ziva Is Back</h3><p>Cote de Pablo will return as Ziva David for the last two episodes of &ldquo;NCIS: Origins&rdquo; season 3, airing Jan. 12 and Jan. 19 on CBS and Paramount+, Variety reports. The tease came at the end of this week&rsquo;s fall finale, when Fornell took a call from her and passed it to Mark Harmon&rsquo;s Gibbs, who hung up and said, &ldquo;She&rsquo;s on her way,&rdquo; TVLine reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Obama&rsquo;s 2026 Playlist</h3><p>Barack Obama shared his annual favorites, including Bruce Springsteen&rsquo;s &ldquo;Streets of Minneapolis,&rdquo; which debuted at No. 1 on Billboard&rsquo;s Digital Song Sales chart after its February release, and Olivia Dean&rsquo;s &ldquo;So Easy (to Fall in Love),&rdquo; Billboard reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: The Allen Question</h3><p>Over his last five games Josh Allen has completed 58.4 percent of his passes with a 71.2 passer rating, below the league average on all eight measures Buffalo Rumblings tracked, and the site says fans don&rsquo;t need to explain it away. Sunday&rsquo;s loss led CBS&rsquo;s 4:25 window, which averaged 25.7 million viewers, the weekend&rsquo;s most-watched, ProFootballTalk reports. Next: at Green Bay Sunday night.</p></div></div>
<div class="wire"><div><h3>Jets: Onyemata Back</h3><p>The Jets activated defensive lineman David Onyemata from injured reserve; he&rsquo;s been out since core muscle surgery in September, ProFootballTalk reports. Denver comes to town Sunday at 1.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 14</h3><p>Josh holds the Week 13 pot. Week 14 sheets are open: $5 a week, straight-up winners, the pot to the best record. Sheets lock at each kickoff; first game Thursday at 8:15, Vikings at Patriots. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+34,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),49,'Wednesday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Mostly sunny, 45, wind dying to 6 to 9 by afternoon. That&rsquo;s it. That&rsquo;s the forecast. Yesterday afternoon Lake Erie was piled more than three feet higher at Buffalo than at Toledo, and today the damn thing just sits there. Nine days into December and I&rsquo;ve got nothing to yell about, which is its own special kind of hell for a woman in my line of work. A slight chance of showers creeps back late Thursday, a better one Friday afternoon, and Sunday tries for 54. Leah. You picked marshmallows on cocoa and fake on the tree, then went silent. Colored lights or white? Pick one, and don&rsquo;t you dare say inflatables. Tommy, Claire: send me something, anything. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">32&deg;</div><div class="s">partly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 6&ndash;9</div><div class="s">easy</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Sun</div><div class="s">mostly</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">39&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 62 in 1952; 6 in 1989, 1995, 2002 and 2025, set a year ago. A year ago: 35 and 6, with 0.2 inch of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Wed</div><div class="i">&#127780;</div><div class="h">45</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Thu</div><div class="i">&#9925;</div><div class="h">46</div><div class="w">late shower?</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">42</div><div class="w">p.m. showers?</div></div>
  <div><div class="d">Sat</div><div class="i">&#127780;</div><div class="h">46</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">54</div><div class="w">p.m. showers?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">37<sup>&deg;</sup></div><div class="d">Mostly cloudy<br>high 45&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">41<sup>&deg;</sup></div><div class="d">Cloudy<br>high 45&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">40<sup>&deg;</sup></div><div class="d">Cloudy<br>high 45&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">49<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Wed</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Tue</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Tuesday. Zero, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 10.7"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 14.3" &middot; thru Sun</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 14.3"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 13.7"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A45.5 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">1% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:34</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 6m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The new moon is barely a day old and sets right behind the sun, so it&rsquo;s dark early. Saturn is the evening&rsquo;s bright planet, highest in the south around 8; Jupiter comes up after 10. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A warm moon, and a lucky one. Say yes to the thing you&rsquo;d usually overthink.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon leaves you be. Keep counting the minutes of daylight; somebody has to.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>An easy moon on your side. Margo&rsquo;s asking you something. Answer her.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A prickly moon. Let the lights go up crooked this year.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>No pull from the moon today. Two of you voted Vacation; Claire didn&rsquo;t vote at all. Go watch it anyway.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu</div><div>Vikings at Patriots, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1965.</b> &ldquo;A Charlie Brown Christmas&rdquo; first aired, and CBS executives and even some of its own creators expected a flop, HISTORY.com recounts: no laugh track, real kids doing the voices (Charlie Brown was 8-year-old Peter Robbins), a spare jazz score by Vince Guaraldi, and Linus reciting the birth of Jesus from the New Testament. &ldquo;The general reaction was one of disappointment,&rdquo; a former CBS executive recalled of the test screening. Then more than 15 million households tuned in, about half of everyone watching TV, and it won an Emmy and a Peabody the next year. You&rsquo;re still watching it.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I can travel all over the world, but I never leave my corner. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A stamp.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via NPR, the BBC, the Lockport Journal, the Niagara Gazette, Rochester First, the Dunkirk Observer, Variety, The Hollywood Reporter, Billboard, TVLine &middot; football via Buffalo Rumblings, ProFootballTalk &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':168,'body_html':body,'plate_path':'/home/claude/plate168.jpg','plate_caption':'The U.S. Embassy in Havana, the city that gave “Havana syndrome” its name; file photo. Photo: U.S. Department of State, public domain','headline':'Spy agencies brushed off Havana syndrome · Sunny, 45 · Lights poll'}
for p in ['/home/claude/edition-2026-12-09.json',S+'data/edition-2026-12-09.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
