import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-22.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-severe.jpg" alt="Margo Bentham, in ink, in her storm slicker and knit hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re,sys
sys.path.insert(0,S+'tools')
from xmas_travel import xmas_grid
CAP='Lake-effect snow at the Buffalo city line in November 2014 (file photo). Photo: Anthony Quintano, CC BY 2.0'
pre=R(pre,'No. 181','No. 182')
pre=R(pre,'Tuesday &middot; December 22 &middot; 2026','Wednesday &middot; December 23 &middot; 2026')
pre=R(pre,'<div class="v">48&deg;</div><div class="k">Partly Sunny</div>','<div class="v">61&deg;</div><div class="k">Rain Later</div>')
pre=R(pre,'<div class="v">1</div><div class="k">Day to the Cold Moon</div>','<div class="v">1</div><div class="k">Day to Christmas Eve</div>')
pre=R(pre,'alt="A small boy in a winter coat carrying a log toward a backyard fire at night"','alt="Snow blowing sideways past a green City of Buffalo sign on an empty, snow-covered road at night"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
pre=R(pre,'4:44','4:45')
D='2026-12-23'
CO='https://tally.so/r/gbGYaN?poll=callout-2026-12-23'
lead=f"""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Margo</span><h3>A Foot or Two for Christmas</h3>
<p>Here it is. The National Weather Service in Buffalo has put Erie County under a Lake Effect Snow Warning from 7 p.m. Christmas Eve to 7 a.m. Saturday: 1 to 2 feet where the bands sit longest, gusts to 45, and &ldquo;very difficult travel with poor visibility and snow covered roads, especially on Christmas Day.&rdquo; The heaviest is aimed at metro Buffalo, and Orchard Park is inside the warning. That&rsquo;s where you&rsquo;re all eating Christmas dinner.</p>
<p>Niagara County, North Tonawanda included, is under a Winter Weather Advisory for the same hours: 4 to 8 inches, up to a foot in the far southeast corner of the county, gusts to 45. Monroe County gets an advisory too, 4 to 7 inches, heaviest in the southwest, which is Scottsville. Dunkirk sits outside the snow alerts, but it&rsquo;s under a Wind Advisory until 10 a.m. Thursday, gusts up to 50. Erie County&rsquo;s lakeshore has a flood advisory, minor, from Thursday morning to Saturday morning.</p>
<p>The forecast by town, Christmas Day: Orchard Park 8 to 12 inches, then 6 to 10 more Friday night. North Tonawanda 3 to 5 Thursday night and 5 to 9 Christmas Day. Dunkirk 2 to 4. Scottsville 2 to 4. Before any of it, today is 61 and raining, and Christmas Eve morning is still rain. The switch comes Thursday evening, snow after 7 in Dunkirk, so whoever drives home from Christmas Eve drives home in it.</p>
<p>The plows are ready, at least: &ldquo;Every piece of equipment we have is ready to go,&rdquo; City of Tonawanda Mayor William Strassburg told WKBW. Leave Dunkirk early. Leave Orchard Park before dark. And if the bands park over the Southtowns, stay there and eat the leftovers. I&rsquo;m not digging any of you out.</p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+"""<div class="wire"><div><span class="num">2</span><h3>Starship Comes Home in One Piece</h3><p>A SpaceX Starship came back from orbit Tuesday and was caught by the giant mechanical arms on the same Texas tower that launched it Monday, the first full recovery of the rocket, CBS News reports. The 171-foot ship rode through heat over 2,500 degrees on the way down, then flipped upright and nearly hovered into the arms&rsquo; grip.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Trump&rsquo;s Library Buys the Red Cross Building</h3><p>President Trump said Tuesday the government signed a deal to sell the Red Cross&rsquo;s historic headquarters, next door to the White House, to his presidential library foundation, CBS News reports. He wrote that the West Wing &ldquo;is extremely small&rdquo; and the main purpose is to make the building part of the White House complex.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Olcott &middot; Saving a 117-Year-Old Church</h3><p>Parishioners at the Olcott Beach Church are raising $75,000 to restore the outside of their 117-year-old building, WKBW reports. Plexiglass so old and yellowed you can&rsquo;t see through it covers the century-old stained glass, and at least one window is missing entirely; the bell tower&rsquo;s speakers still play Christmas music through the hamlet.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Niagara Falls &middot; Zoey the Seal Comes Home</h3><p>Zoey, a 17-year-old rescued harbor seal, is back at the Aquarium of Niagara after seven years at a park in Florida, the Niagara Gazette reports. She was found stranded off Massachusetts in 2012 with damage from an inner-ear infection that keeps her from diving deeper than about 15 feet, and in 2017 she had Zara, the first pup ever born at the aquarium.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Chautauqua County &middot; Clymer and Panama Will Merge Anyway</h3><p>Sherman voters rejected a three-way school merger with Clymer and Panama, 369 to 314, and the other two districts now plan to merge on their own, WKBW reports. Clymer approved it 470 to 84 and Panama 347 to 83, after a year of studies.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Clint Eastwood Dies at 96</h3><p>Clint Eastwood, Dirty Harry on screen and the Oscar-winning director of &ldquo;Unforgiven&rdquo; and &ldquo;Million Dollar Baby,&rdquo; died at his ranch in Carmel, California, the town where he was once mayor, his family announced Tuesday evening, PBS NewsHour reports. He was a television actor in the 1950s and a movie star from the 1960s on,, PBS reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Timberlake: &lsquo;My Last World Tour&rsquo;</h3><p>The final episode of Justin Timberlake&rsquo;s Apple TV docuseries came out Tuesday night, and in it he says he&rsquo;s done with world tours and done with alcohol, Billboard reports. Of his 2024 drunk-driving arrest, he says, &ldquo;It doesn&rsquo;t f***ing matter because it happened and I did that,&rdquo; Us Weekly reports.</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Hochul Pardons Shyne</h3><p>Gov. Kathy Hochul pardoned the rapper Shyne, born Moses Barrow, 25 years after his conviction in a 1999 Manhattan nightclub shooting, Billboard reports. He was sentenced to 10 years in prison; his old label boss, Sean &ldquo;Diddy&rdquo; Combs, was acquitted in the same case.</p></div></div>
"""
chat=chat_box([
 ([("Ariel","He&rsquo;s so cuuuuute"),("Ariel","And Margo got a little fresh with you")],"He is. He brought his own log to the fire, which is more than most of you bring to this paper. And fresh? Sweetheart, that was me being nice."),
 ([("Kaylani","She asks for questions then gets mad when I do too much haha")],"I didn&rsquo;t get mad. I sent you an invoice. Keep asking; the meter&rsquo;s running."),
 ([("Tommy","She&rsquo;s a haggered old gal that needs to be put out to pasture")],"Haggard, Tommy. It&rsquo;s one word, and you still managed to put a typo in it. Put me out to pasture? I was telling Buffalo to get the f&#8209;&#8209;&#8209; off the roads before you could spell &lsquo;roads,&rsquo; and I&rsquo;ll be doing it after you&rsquo;ve burned down Dunkirk with your &lsquo;special oils.&rsquo; You can&rsquo;t spell, you can&rsquo;t fry a fish without a secret, and you root for the Jets on purpose. The pasture&rsquo;s full, pal. Get in line behind your football team."),
])
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday&rsquo;s vote, who&rsquo;s first asleep on the couch Christmas Eve:</b> Gregg, 2 (Gregg, Tommy); Tommy, 1 (Kaylani). Garret and Luka, nobody.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg voted for himself. That&rsquo;s not a prediction, that&rsquo;s a plan.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas shopping: where are you?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Done and wrapped<br><b>B</b> &nbsp;Done, not wrapped<br><b>C</b> &nbsp;Out there today<br><b>D</b> &nbsp;Gift cards save lives</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nobody asked me anything yesterday. Up to two feet of snow is coming for Christmas and not one of you wants to know when to leave. Fine. I told you anyway, up top.</p>
<p><b>Leah answered:</b> Bills by a touchdown or more in Denver. Fast, for once. It&rsquo;s on the record now.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills &middot; A Path to the No. 1 Seed</h3><p>Beat the Broncos Friday and the Bills clinch the AFC&rsquo;s top seed if Jacksonville loses either of its next two games, Buffalo Rumblings reports. Greg Rousseau, the team leader with 12 sacks, was listed as limited with a knee injury, and Denver right tackle Mike McGlinchey has a high-ankle sprain but hasn&rsquo;t been ruled out, ProFootballTalk reports.</p></div></div>
<div class="wire"><div><h3>Jets &middot; The Patriots, Sunday</h3><p>New England&rsquo;s win over Kansas City Monday night ended the Jets&rsquo; playoff chances, Gang Green Nation reports. Sunday at home against the Patriots, they get a shot at denting New England&rsquo;s.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 16</h3><p>The house already has its Week 16 sheet in, Texans on Christmas Eve and the Bills by three in Denver; nobody else has filed yet. The first game locks Thursday at 8:15. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
desk=open(S+'data/margo/desk-1223.html').read()
news=news+chat+poll+ask+grid+desk
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+44,16*60+45)
erie=erie_block(json.load(open(S+'data/climate.json')),45,'Tuesday')
alerts="""<div class="alert"><b>Lake Effect Snow Warning</b> for Orchard Park and all of Erie County, 7 p.m. Thursday to 7 a.m. Saturday: 1 to 2 feet in the most persistent bands, gusts to 45 mph.</div>
<div class="alert"><b>Winter Weather Advisory</b> for North Tonawanda (Niagara County) and Scottsville (Monroe County), 7 p.m. Thursday to 7 a.m. Saturday: 4 to 8 inches in Niagara, 4 to 7 in Monroe.</div>
<div class="alert"><b>Wind Advisory</b> for Dunkirk and Orchard Park, 11 a.m. today to 10 a.m. Thursday: gusts up to 50 mph.</div>
<div class="alert"><b>Lakeshore Flood Advisory</b> for the Erie County shore, 7 a.m. Thursday to 7 a.m. Saturday: minor flooding on low-lying roads and property.</div>
"""
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + alerts + BYLINE + f"""
<p class="wlede">Sixty-one and raining today, warmer than the night before, with the wind picking up. Enjoy the mud. Snow is on its way for Christmas. Gregg, Christmas Eve dinner in Dunkirk starts: <a href="{CO}&amp;pick=A">A) by 5</a>, <a href="{CO}&amp;pick=B">B) about 6</a>, or <a href="{CO}&amp;pick=C">C) whenever Tommy&rsquo;s fish is done</a>? Tap one. I&rsquo;m planning everyone&rsquo;s drive home around it.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">54&deg;</div><div class="s">rising to 62</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SE 8&ndash;17</div><div class="s">gusts 39</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">10 a.m.</div><div class="s">on and off</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">35&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 65 in 2015; &minus;5 in 1960. A year ago: 41 and 31, with 1.7 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="line"><span class="lbl t">Christmas travel</span></div>
""" + xmas_grid(f) + """
<div class="line"><b>At home in North Tonawanda:</b> rain until about 1 p.m. Thursday, high 58, then rain and snow Thursday night with 3 to 5 inches, low 25. Christmas Day, snow showers, 5 to 9 inches, high 33, gusts to 46.</div>
<div class="line"><i>How sure:</i> the snow is now in official warnings and advisories. Where the heaviest bands park is the part that can still move, and that&rsquo;s the difference between 6 inches and 2 feet.</div>
<div class="strip5">
  <div><div class="d">Wed</div><div class="i">&#127783;</div><div class="h">61</div><div class="w">rain</div></div>
  <div><div class="d">Thu</div><div class="i">&#127783;</div><div class="h">58</div><div class="w">rain, then snow</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">33</div><div class="w">snow, windy</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">42</div><div class="w">partly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#9729;</div><div class="h">41</div><div class="w">mostly cloudy</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">41<sup>&deg;</sup></div><div class="d">Clear<br>high 61&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">46<sup>&deg;</sup></div><div class="d">Clear<br>high 61&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">45<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 61&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Buffalo &middot; Tue</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Rochester &middot; Tue</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Tuesday. Not for long: North Tonawanda&rsquo;s forecast alone runs 8 to 14 inches from Thursday night through Christmas Day; the &ldquo;next 2 days&rdquo; number runs only through Friday morning.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 19.4" &middot; next 2 days: 4.4"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 26.4"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.2<sup>"</sup></div><div class="d">normal 26.4"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.7<sup>"</sup></div><div class="d">normal 24.1"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A45.7 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">full</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:44</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">+6 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The Cold Moon is full at 8:28, up from 4:08 p.m. until 7:36 a.m. in Taurus, behind rain clouds all night. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:07 and is highest around 11. Next new moon Jan. 7.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A friendly sky. Pack the car tonight.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Nothing in your way. Pick a dinner time and stick to it.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Easy going. Let somebody else carve.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Some friction. The list can wait; the shovel can&rsquo;t.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A quiet sky under a full moon you won&rsquo;t see. Wrap something.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk &middot; snow starts that evening</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park &middot; Bills at Denver, 4:30</div></div>
<div class="calrow"><div class="cd">Sat 26</div><div>Your Christmas photos run here. Send one: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calnote">Migraine log: Garret, Sunday; Gregg, Dec. 14. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1972.</b> The Steelers trailed the Raiders 7&ndash;6 in a playoff game in Pittsburgh with 22 seconds left, fourth-and-10, no timeouts. Terry Bradshaw threw for Frenchy Fuqua, Oakland&rsquo;s Jack Tatum hit Fuqua, and the ball bounced back to a rookie, Franco Harris, who caught it inches off the turf and ran 60 yards to win, History.com recounts. People still argue over whether the ball touched Fuqua last, which would have made it an incomplete pass; the Immaculate Reception kicked off a decade in which Pittsburgh won four Super Bowls.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I fall all winter and never get hurt. Buffalo pretends I&rsquo;m no big deal. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Snow. See the front page.</div>
<div class="s">Forecast, warnings, advisories, lake temperatures, radar and records per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via WKBW, CBS News, the Niagara Gazette, PBS NewsHour, Billboard, Us Weekly, Smithsonian, STAT &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; On This Day per History.com &middot; snow via ACIS &middot; cover via Wikimedia Commons</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':182,'body_html':body,'plate_path':'/home/claude/plate182.jpg','plate_caption':CAP,'headline':'Up to 2 feet of snow for Christmas · Clint Eastwood dies'}
for p in ['/home/claude/edition-2026-12-23.json',S+'data/edition-2026-12-23.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
