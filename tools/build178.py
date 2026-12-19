import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-18.json'))['body_html']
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

from PIL import Image

pre=R(pre,'No. 177','No. 178')
pre=R(pre,'Friday &middot; December 18 &middot; 2026','Saturday &middot; December 19 &middot; 2026')
pre=R(pre,'<div class="v">39&deg;</div><div class="k">Rain, Snow</div>','<div class="v">33&deg;</div><div class="k">Mostly Cloudy</div>')
pre=R(pre,'<div class="v">4:42</div><div class="k">Sunset</div>','<div class="v">4:43</div><div class="k">Sunset</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to Bears&ndash;Bills</div>','<div class="v">2</div><div class="k">Days to the solstice</div>')
pre=R(pre,'alt="Luka, 3, grinning over his shoulder at the camera"','alt="An old family snapshot of a girl in a red cap, bandana and fringed vest, smiling in a living room"')
CAP="A cowgirl in fringe and a bandana, reporting for duty from somewhere deep in the family album."
pre=R(pre,'<div class="plate-sub">Luka, 3, caught in the middle of something he has no intention of explaining.','<div class="plate-sub">'+CAP)
D='2026-12-19'
import os
if os.path.exists(S+'spool/next/plate.jpg'): Image.open(S+'spool/next/plate.jpg').save('/home/claude/plate178.jpg',quality=88)
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, Christmas dinner&rsquo;s main event:</b> ham 1 (Gregg), roast beef or prime rib 1 (Tommy).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Two votes. A tie between ham and beef, broken by nobody. Turkey got zero, which means the turkey finally won something.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Tonight&rsquo;s game: where are you watching?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;On my own couch<br><b>B</b> &nbsp;At somebody else&rsquo;s house<br><b>C</b> &nbsp;At a bar<br><b>D</b> &nbsp;In the stadium, freezing</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani writes:</b> Haha, you&rsquo;re good, Margo. I&rsquo;m writing in my answer for the Christmas dinner: I like chicken parm with pasta.</p>
<p><b>Margo:</b> Twice in two days you&rsquo;ve looked at my ballot and decided the answer wasn&rsquo;t on it. First chocolate chip, now chicken parm. You don&rsquo;t vote, you file amendments. And chicken parm at Christmas is a Tuesday dinner in a nice sweater. I&rsquo;ll allow it, because you&rsquo;re the only one in this family who keeps writing back, and that buys you exactly one free pass. This was it.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Bills and Bears, 11&ndash;2 and 11&ndash;2, Tonight</h3>
<p>The Bills host the first-place Bears tonight at 8:20 at Highmark Stadium, two 11&ndash;2 teams on Saturday Night Football, Buffalo Rumblings reports. Buffalo comes in off last Sunday&rsquo;s come-from-behind 40&ndash;37 win at Green Bay; it&rsquo;s the 15th meeting between the two teams.</p>
<p>Smash Mouth plays at halftime, with a laser light show on the field, the Bills announced Thursday, WIVB reports. The AFC-leading Bills can clinch their sixth division title in seven seasons with a win or tie, or a New England loss or tie, the Dunkirk Observer&rsquo;s wire story says. Sportradar&rsquo;s model gives Buffalo about a 61 percent chance to win.</p></div></div>
<div class="wire"><div><span class="num">2</span><h3>Mangione Gets More Than 35 Years</h3><p>A federal judge in Manhattan sentenced Luigi Mangione to 35 years and five months in prison Friday on stalking charges in the 2024 killing of UnitedHealthcare CEO Brian Thompson, CBS News reports. Thompson&rsquo;s family tearfully told the court he wasn&rsquo;t a symbol of corporate greed and didn&rsquo;t deserve to be gunned down on a Manhattan sidewalk, the AP reports.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Farm Bill Passes, With Year-Round E15</h3><p>The Senate passed the first new farm bill since 2018 on Friday, 88 to 9, sending it to President Trump; it delays federal cuts to SNAP, the food-aid program, by two years, NPR reports. It would also make E15, a gas blend with up to 15 percent corn ethanol, legal to sell year-round, making permanent a summer ban that has been repeatedly waived since the 2022 gas price spike.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>North Tonawanda &middot; A City Ethics Board</h3><p>North Tonawanda is launching a Board of Ethics to handle conflicts of interest and give ethics guidance inside city government, WGRZ reports.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Buffalo &middot; $25.5 Million From MacKenzie Scott</h3><p>Philanthropist MacKenzie Scott is giving $20 million to Say Yes Buffalo and $5.5 million to FeedMore WNY, WKBW reports. Say Yes CEO David Rust said the gift secures its Buffalo endowment for good, keeping its college scholarship promise for students in Buffalo&rsquo;s public and charter schools.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Rochester &middot; Two County Offices Close</h3><p>Monroe County&rsquo;s Office of the Aging and Veterans Service Agency satellite offices at the Mall at Greece Ridge and Baytowne Plaza closed Friday, County Executive Adam Bello said, Rochester First reports. The county is relocating the offices.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Sabres Make NHL History</h3><p>Tage Thompson tied it in the final minute of regulation and Zach Benson won it 13 seconds into overtime as the Sabres beat Montreal 4&ndash;3 Friday night, WIVB reports. Buffalo is the first team in NHL history to win four straight games in overtime.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>&lsquo;Dune&rsquo; Pulled in China</h3><p>The China premiere of &ldquo;Dune: Part Three,&rdquo; which director Denis Villeneuve was to attend in Beijing Dec. 21&ndash;22, has been canceled, Variety reports. It came a day after advance screenings were pulled across the country amid a row over costume designer Jacqueline West&rsquo;s remarks about the Dalai Lama.</p></div></div>
<div class="wire"><div><span class="num">10</span><h3>Avengers Set a Preview Record</h3><p>&ldquo;Avengers: Doomsday&rdquo; made $75 million in Thursday-night previews, the best preview night ever, Variety reports. That beats the $72 million &ldquo;Spider-Man: Brand New Day&rdquo; made in previews this summer, Deadline reports.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Then Denver on Christmas</h3><p>After tonight, the Bills play at Denver on Christmas Day at 4:30.</p></div></div>
<div class="wire"><div><h3>Jets: At Arizona Sunday</h3><p>The Jets, 4&ndash;9, are at Arizona Sunday at 4:05. Sportradar&rsquo;s model makes them about 68 percent favorites.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+42,16*60+43)
erie=erie_block(json.load(open(S+'data/climate.json')),46,'Friday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">It snowed. Buffalo&rsquo;s first measurable snow, under an inch, came Friday, Dec. 18, which ties 2015 for the latest at the airport in records going back to the 1940s. Not beat. Tied. I said I&rsquo;d take it personally, and I do. Tonight the weather service has snow showers likely around Buffalo, under an inch, temperatures rising overnight. Joanne, are you making it to the end of tonight&rsquo;s game or not? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">29&deg;</div><div class="s">then rising</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 6</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Snow</div><div class="v">60%</div><div class="s">tonight</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">36&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 61 in 1957; &minus;4 in 1942. A year ago: 53 and 24, with rain and a trace of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Sat</div><div class="i">&#127784;</div><div class="h">33</div><div class="w">snow tonight</div></div>
  <div><div class="d">Sun</div><div class="i">&#127783;</div><div class="h">41</div><div class="w">rain, snow</div></div>
  <div><div class="d">Mon</div><div class="i">&#9925;</div><div class="h">39</div><div class="w">partly sunny</div></div>
  <div><div class="d">Tue</div><div class="i">&#9925;</div><div class="h">50</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127783;</div><div class="h">59</div><div class="w">rain</div></div>
</div>
<div class="line"><span class="lbl t">Christmas travel</span> The forecast now runs through Wednesday, Dec. 23: rain, with highs of 58 in Dunkirk and 59 around Buffalo. Christmas Eve isn&rsquo;t in it yet.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">25<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 33&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">32<sup>&deg;</sup></div><div class="d">Cloudy<br>high 35&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">28<sup>&deg;</sup></div><div class="d">Clear<br>high 34&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Fri</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Fri</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Friday. Up to about an inch in the next two days around Buffalo and Orchard Park.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 16.7"<br>next 2 days: 0.8"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 22.7"<br>next 2 days: 0.9"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 22.7"<br>next 2 days: 0.5"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.5<sup>"</sup></div><div class="d">normal 20.9"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A23.1 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">75% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:42</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">&frac15; min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The moon, three-quarters lit in Pisces, up since 1:02 p.m. and down at 2:28 a.m., if the snow clouds let you see it. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:24. Full Cold Moon Wednesday.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon&rsquo;s still in your sign. Write in whatever you want; it&rsquo;s your ballot.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Still a cranky sky. Pick a chair for the game and don&rsquo;t move from it.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Easy luck tonight. Make your score prediction out loud.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The sky has nothing for you. Stay up anyway.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Quiet weekend overhead. Spend it on the couch.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>Bears at Bills, 8:20</div></div>
<div class="calrow"><div class="cd">Sun 20</div><div>Jets at Arizona, 4:05</div></div>
<div class="calrow"><div class="cd">Mon 21</div><div>Shortest day of the year</div></div>
<div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon</div></div>
<div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park &middot; Bills at Denver, 4:30</div></div>
<div class="calnote">Migraine log: Gregg, five days ago (Monday). December so far: Gregg 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1843.</b> Charles Dickens&rsquo;s &ldquo;A Christmas Carol&rdquo; went on sale in London, five shillings a copy, the Library of Congress notes. He wrote it in about six weeks and paid the publishing costs himself; the first run of 6,000 copies sold out by Christmas Eve. Even after printing after printing into the next year, his profit came to only about &pound;726. Scrooge has outlived every cent of it.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I hang by the fireplace all year in spirit, but I only get filled once. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A Christmas stocking.</div>
<div class="s">Forecast, lake temperatures, radar and records per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the AP, NPR, WGRZ, WKBW, WIVB, Rochester First, Buffalo Rumblings, the Dunkirk Observer, Variety, Deadline &middot; football via Sportradar &middot; On This Day per the Library of Congress &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':178,'body_html':body,'plate_path':'/home/claude/plate178.jpg','plate_caption':CAP,'headline':'Bills and Bears, both 11–2, tonight · Buffalo’s first snow ties the record'}
for p in ['/home/claude/edition-2026-12-19.json',S+'data/edition-2026-12-19.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
