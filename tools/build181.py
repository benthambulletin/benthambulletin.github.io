import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-21.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
CAP=open(S+'spool/next/caption.txt').read().strip() if __import__('os').path.exists(S+'spool/next/caption.txt') else 'Luka, 3, bringing his own log to the fire on the longest night of the year.'
pre=R(pre,'No. 180','No. 181')
pre=R(pre,'Monday &middot; December 21 &middot; 2026','Tuesday &middot; December 22 &middot; 2026')
pre=R(pre,'<div class="v">40&deg;</div><div class="k">Mostly Sunny</div>','<div class="v">48&deg;</div><div class="k">Partly Sunny</div>')
pre=R(pre,'<div class="v">2</div><div class="k">Days to the Cold Moon</div>','<div class="v">1</div><div class="k">Day to the Cold Moon</div>')
pre=R(pre,'alt="The stones of Stonehenge in silhouette against a winter sunset, the sun bursting between two stones"','alt="A small boy in a winter coat carrying a log toward a backyard fire at night"')
import re
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
assert pre.count('<div class="plate-cap">The Cover</div>')==1
pre=pre.replace('<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
assert '4:43' in pre
pre=R(pre,'4:43','4:44')
D='2026-12-22'
CO='https://tally.so/r/gbGYaN?poll=callout-2026-12-22'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, the Christmas Eve fish:</b> fried, 3 (Kaylani, Garret, Tommy); shrimp only, 1 (Gregg); skip the fish, 1 (Ariel). Baked, nobody.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Fried wins, so Tommy and his &ldquo;special oils&rdquo; have a mandate. Gregg wants shrimp and nothing else, and Ariel voted to skip the fish on the one night that&rsquo;s about the fish.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas Eve in Dunkirk: who&rsquo;s asleep on the couch first after dinner?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Gregg<br><b>B</b> &nbsp;Tommy<br><b>C</b> &nbsp;Garret<br><b>D</b> &nbsp;Luka</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani asks:</b> &ldquo;Dearest Margo, Can you give us details on the cold supermoon please.&rdquo;</p>
<p><b>Margo:</b> &ldquo;Dearest.&rdquo; You want something. Fine. The Cold Moon is full Wednesday at 8:28 p.m., about 221,667 miles away, which Fox Weather calls the closest and biggest full moon since Jan. 2, 2018. NASA puts a supermoon at up to 14 percent bigger and 30 percent brighter than the year&rsquo;s faintest full moon. Here it rises at 4:08 Wednesday afternoon, so look east-northeast around sunset, when it&rsquo;s low and looks huge.</p>
<p>Now the bad news, because I&rsquo;m a meteorologist and not your fairy godmother: Wednesday it rains from midmorning straight through the night, under clouds the whole way. It looks full from tonight through Thursday, so tonight&rsquo;s your shot. Mostly cloudy, so stand in the yard and wait for a hole. That&rsquo;s your fourth assignment for me in a week, Kaylani. I&rsquo;m starting to bill you.</p>
<p><b>Margo, still waiting:</b> Claire, Christmas Eve, on time or not? I know you won&rsquo;t answer. I&rsquo;m asking anyway.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Patriots 23, Chiefs 20</h3><p>Tommy DeVito threw a 9-yard touchdown pass to Hunter Henry with 8 seconds left Monday night to beat Kansas City, ProFootballTalk reports; the Chiefs had a chance to run out the clock, but a holding call wiped out a first down. New England is 8&ndash;6 and back in the AFC&rsquo;s seventh and last playoff spot, which makes the Patriots&rsquo; trip to the Jets on Sunday a game that matters.</p></div></div>
<div class="wire"><div><h3>Bills &middot; Christmas in Denver</h3><p>The Bills (12&ndash;2) play the Broncos (11&ndash;3) in Denver on Christmas Day at 4:30, first place in the AFC against second. Zane Durant, the rookie defensive tackle hurt in the last preseason game, has been designated to return from injured reserve, Buffalo Rumblings reports.</p></div></div>
<div class="wire"><div><h3>Jets &middot; The Patriots, Sunday</h3><p>The Jets (5&ndash;9) host New England Sunday at 1:00. The bright side for spring: they own three first-round picks in the 2027 draft, all on track for the top half of the round, Gang Green Nation reports.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 16</h3><p>Dan took Week 15 and the $80 pot at 13&ndash;2, outright. Week 16 is open to anyone with the link: $5 a week, straight-up winners, the pot to the best record. Sheets lock at each kickoff; first game Thursday at 8:15, Christmas Eve, Texans at Eagles. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Tops Shooter Guilty on All 27 Counts</h3>
<p>A federal jury in Buffalo found Payton Gendron guilty Monday on all 27 counts, 14 hate crimes and 13 firearms charges, for the May 14, 2022, shooting at the Tops on Jefferson Avenue, WGRZ and Us Weekly report. He killed 10 Black people and wounded three; he was 18 then and is 23 now, WIVB reports. The jury deliberated a little over an hour, WGRZ reports.</p>
<p>The same jury comes back early next year to decide whether he gets the death sentence, PBS NewsHour reports. His lawyers acknowledged he killed 10 people and said they will raise his mental health in that second phase, WGRZ reports.</p>
<div class="pull">&ldquo;You&rsquo;re doing it for your loved one, but all of the ten.&rdquo; &mdash; Malik Elliott, brother of victim Andre Mackniel, to WGRZ</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Congress Tightens AI Chip Exports</h3><p>The House voted 331&ndash;0 Monday to limit exports of America&rsquo;s most advanced computer chips, after the Senate passed it unanimously in a weekend session; it goes to President Trump to sign, PBS NewsHour reports. The bill makes companies track the chips to stop smuggling to restricted countries like China, after an investigation into how Nvidia&rsquo;s best AI chips got there, and Beijing warned it would answer with countermeasures, the BBC reports.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>Two SpaceX Shares Land in 9 Million Kids&rsquo; Accounts</h3><p>SpaceX and Elon Musk each put one share of SpaceX stock, about $300 for the pair, into the Trump Accounts of more than 9 million children on Monday, NPR and the BBC report. The government has set up accounts for every eligible child, but a parent has to claim one to get the gift; children born by Dec. 31, 2026, still qualify if the account is claimed by December 2028, CBS News reports.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Niagara County &middot; $12.9 Million for 13 Projects</h3><p>Niagara County is getting $12.9 million in state economic development money for 13 projects, the Niagara Gazette reports. The biggest winner is the Niagara Falls Water Board: $10 million to fix up its wastewater treatment plant.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Lockport &middot; Two Parishes Become One in May</h3><p>Bishop Michael Fisher has decreed that Lockport&rsquo;s All Saints parish will merge with St. John the Baptist on Chestnut Street on May 16, Pentecost Sunday, the Niagara Gazette reports. The date gives the parishes five months to get ready.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Dunkirk &middot; Gas Station Held Up at Gunpoint</h3><p>Two masked men robbed a gas station on Central Avenue around 9:45 Saturday night, one of them showing a handgun and demanding cash, Dunkirk police told WGRZ. They got away with an undisclosed amount, and police are asking for help identifying them from the store&rsquo;s camera images.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Rumi Carter Narrates Dad&rsquo;s Super Bowl Trailer</h3><p>Apple Music put out the trailer for Jay-Z&rsquo;s Super Bowl halftime show Monday, narrated by his and Beyonc&eacute;&rsquo;s 9-year-old daughter Rumi and shot at Brooklyn&rsquo;s Marcy Projects, where he grew up, Billboard reports. &ldquo;A map will tell you it&rsquo;s about 2,800 miles, but the real distance isn&rsquo;t measured in miles,&rdquo; she says; the game is Feb. 14 on ESPN and ABC, Deadline reports.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Richard Portnow, Uncle Junior&rsquo;s Lawyer, Dies at 79</h3><p>Richard Portnow, who played Harold Melvoin, the lawyer for Tony Soprano&rsquo;s Uncle Junior on &ldquo;The Sopranos,&rdquo; died Sunday in Los Angeles at 79, The Hollywood Reporter reports. His niece told E! News he had &ldquo;105 films and counting.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>No &lsquo;Taken 4,&rsquo; Says Liam Neeson</h3><p>Liam Neeson says another &ldquo;Taken&rdquo; movie likely won&rsquo;t happen because &ldquo;we&rsquo;ve exhausted the storyline,&rdquo; Variety reports. The series ended 12 years ago with &ldquo;Taken 3,&rdquo; and Neeson said nobody has talked to him about a revival, unless, Variety notes, it&rsquo;s his grandchild who gets kidnapped.</p></div></div>
""" + poll + ask + grid
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+43,16*60+44)
erie=erie_block(json.load(open(S+'data/climate.json')),45,'Monday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Partly sunny and 48, a dozen over normal, barely a breath of wind. Take it. Wednesday is 61 and raining, and Christmas Eve night it turns: snow showers, gusts in the 30s, down to 26. Leah, Christmas in Denver: <a href="{CO}&amp;pick=A">A) Bills by a touchdown or more</a>, <a href="{CO}&amp;pick=B">B) Bills, close</a>, or <a href="{CO}&amp;pick=C">C) Broncos</a>. Tap one.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">42&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SE 2&ndash;6</div><div class="s">light</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Sun</div><div class="s">partly</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">36&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 65 in 1967; 0 in 1944. A year ago: 36 and 20, with 0.1 inch of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="line"><span class="lbl t">Christmas travel</span></div>
<div class="line"><b>Christmas Eve, Thursday &middot; to Dunkirk and back.</b> Going: rain showers until about 1 p.m., high 58 at home and 57 in Dunkirk, a southwest wind gusting to 41 around North Tonawanda and 35 in Dunkirk. Coming home: snow showers likely after 7 p.m. in both places, low 26 at home and 28 in Dunkirk, with around an inch possible. Wet roads going down; snow starting on the way back.</div>
<div class="line"><b>Christmas Day, Friday &middot; to Orchard Park and back.</b> Snow showers in Orchard Park, high 32, a southwest wind gusting to 40, 1 to 2 inches possible during the day. Coming home: snow showers until about 7 p.m., low 31. At home, snow showers likely, high 32, gusts to 43.</div>
<div class="line"><i>How sure:</i> two and three days out. The timing of the change to snow Thursday night is the part most likely to shift. This box updates every morning through Christmas.</div>
<div class="strip5">
  <div><div class="d">Tue</div><div class="i">&#9925;</div><div class="h">48</div><div class="w">partly sunny</div></div>
  <div><div class="d">Wed</div><div class="i">&#127783;</div><div class="h">61</div><div class="w">rain</div></div>
  <div><div class="d">Thu</div><div class="i">&#127783;</div><div class="h">58</div><div class="w">rain, then snow</div></div>
  <div><div class="d">Fri</div><div class="i">&#127784;</div><div class="h">32</div><div class="w">snow showers</div></div>
  <div><div class="d">Sat</div><div class="i">&#9925;</div><div class="h">42</div><div class="w">partly sunny</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">28<sup>&deg;</sup></div><div class="d">Partly cloudy<br>high 48&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">28<sup>&deg;</sup></div><div class="d">Clear<br>high 52&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">28<sup>&deg;</sup></div><div class="d">Clear<br>high 46&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">45<sup>&deg;</sup></div><div class="d">off Buffalo &middot; Mon</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">44<sup>&deg;</sup></div><div class="d">off Rochester &middot; Mon</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Monday.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.1<sup>"</sup></div><div class="d">normal 18.7"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 25.5" &middot; thru Sun</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.2<sup>"</sup></div><div class="d">normal 25.5"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.7<sup>"</sup></div><div class="d">normal 23.3"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A43.3 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">97% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:43</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">same as Monday</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The moon, 97 percent lit in Taurus, up from 3:02 p.m. until 6:22 a.m. Saturn is high in the south around 7; Jupiter clears the eastern horizon at 9:11 and is highest around 11. Full Cold Moon Wednesday.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>An easy sky. Ask for what you want; you will anyway.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Nothing overhead pushing you around. Count the walnuts.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A friendly moon. Good day to finally answer a question.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A little friction. Don&rsquo;t rewrite anyone&rsquo;s list today.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A quiet sky for once. Use it to wrap something.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Wed 23</div><div>Full Cold Moon, 8:28 p.m.</div></div>
<div class="calrow"><div class="cd">Thu 24</div><div>Christmas Eve in Dunkirk</div></div>
<div class="calrow"><div class="cd">Fri 25</div><div>Christmas in Orchard Park &middot; Bills at Denver, 4:30</div></div>
<div class="calrow"><div class="cd">Sat 26</div><div>Your Christmas photos run here. Send one: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calnote">Migraine log: Garret, Sunday; Gregg, Dec. 14. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1956.</b> A western lowland gorilla named Colo was born at the Columbus Zoo in Ohio, the first gorilla ever born in captivity, History.com recounts. She weighed about four pounds, and the zoo built her a nursery, where keepers raised her themselves; her name is Columbus and Ohio mashed together. She lived to be a mother, a grandmother and, in 1996, a great-grandmother, and she died in 2017.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">Feed me and I grow. Give me a drink and I die. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Fire. See Plate I.</div>
<div class="s">Forecast, lake temperatures, radar and records per NWS Buffalo and the National Weather Service &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; supermoon per Fox Weather and NASA &middot; headlines via WGRZ, WIVB, PBS NewsHour, Us Weekly, the BBC, NPR, CBS News, the Niagara Gazette, Billboard, Deadline, The Hollywood Reporter, E! News, Variety &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; On This Day per History.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':181,'body_html':body,'plate_path':'/home/claude/plate181.jpg','plate_caption':CAP,'headline':'Tops shooter guilty on all counts · Supermoon Wednesday · Christmas weather'}
for p in ['/home/claude/edition-2026-12-22.json',S+'data/edition-2026-12-22.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
