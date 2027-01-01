import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-31.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-newyear-rough.jpg" alt="Margo Bentham, in ink, looking rough in a 2027 party hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Bad sushi. Don&rsquo;t ask.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2027-01-01'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):   # on New Year's Day the Weather Service says "New Year's Day", not Today or Friday
    n={'Friday':('Friday',"New Year's Day",'Today'),'Friday Night':('Friday Night','Tonight')}.get(name,(name,))
    P=[p for p in T[t]['periods'] if p['name'] in n]
    return [p for p in P if p['name']!='Tonight'][0] if [p for p in P if p['name']!='Tonight'] else P[-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'fri':(g('Friday'),41),'fri night':(g('Friday Night'),30),'sat':(g('Saturday'),35),'sat night':(g('Saturday Night'),23),'sun':(g('Sunday'),36),'mon':(g('Monday'),44),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
PLATE=S+'2027/01/01/plate.jpg'
CAP='New Year&rsquo;s Eve, and one very patient dog.'
pre=R(pre,'No. 190','No. 191')
pre=R(pre,'Thursday &middot; December 31 &middot; 2026','Friday &middot; January 1 &middot; 2027')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Friday")}&deg;</div><div class="k">Mostly Cloudy</div>',pre,count=1)
pre=R(pre,'<div class="v">1</div><div class="k">Day to 2027</div>','<div class="v">2</div><div class="k">Days to Bills&ndash;Miami</div>')
pre=R(pre,'<div class="v">4:50</div>','<div class="v">4:51</div>')
pre=R(pre,'alt="The gold-domed Buffalo Savings Bank and its clock at dusk, with the Electric Tower lit red and green behind it"','alt="A family in gold New Year&rsquo;s beads in front of a lit Christmas tree, with a calm black dog in the middle"')
pre=R(pre,'<div class="plate-cap">The Cover</div>','<div class="plate-cap">Plate I &middot; The Family Album</div>')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Cars From Canada Are Getting a 35% Tariff</h3>
<p>The tax on cars and car parts coming in from Canada is going up from 25 percent to 35, under an order the president signed on New Year&rsquo;s Eve. He&rsquo;d threatened 50.</p>
<p>The White House calls it national security, and an answer to the tariffs Canada put on American cars in retaliation for ours. Canada&rsquo;s prime minister, Mark Carney, calls it &ldquo;entirely unjustified.&rdquo; There&rsquo;s a break built in: a car that qualifies under the 2020 trade deal between the U.S., Mexico and Canada pays only on the parts of it that weren&rsquo;t made here. The new rate kicks in within a week of being published in the government&rsquo;s official record, CBS reports.</p>
<p>Ontario&rsquo;s premier, Doug Ford, called it a &ldquo;senseless trade fight&rdquo; and wants Canada to put 35 percent on American cars right back. The president says the two countries will &ldquo;probably make a deal.&rdquo;</p>
<p><b>What it means here:</b> Ontario is where Canada makes its cars, and it starts at the other end of the Peace Bridge. CNN says the tariff could push up prices on cars built in this country, too, because so many of them are made with Canadian parts.</p></div></div>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
def res(who,q,m): return f'<p style="margin:0 0 .7rem"><b>{who}:</b> &ldquo;{q}&rdquo;<br><i>{m}</i></p>\n'
fam="""<h2 class="sec">Family Today</h2>
<div class="wire"><div><h3>Here&rsquo;s What You Promised</h3>
"""+res('Gregg','My New Year&rsquo;s resolution is the same one I&rsquo;ve made for 29 years. Not to drink alcohol. 30 years come August.','Margo: Twenty-nine years, and you still make it every January. A+, Gregg. It&rsquo;s the only grade here that matters. I&rsquo;m holding space in August.')\
+res('Kaylani','I&rsquo;m just sharing my New Year&rsquo;s resolution, which is striving for more peace.','Margo: In this family. God help her.')\
+res('Ariel','My New Year&rsquo;s resolution is new year, same Ariel.','Margo: Finally, one I can grade without getting up.')\
+res('Garret','My resolution is to be more patient.','Margo: He told me that at 9:44 on Wednesday night. In the hour before that, he&rsquo;d sent me more than a dozen messages about this paper. I counted.')+"""<p style="margin:0">Joanne, Leah, Claire and Tommy sent nothing. I assume you&rsquo;re all perfect. I kept copies of the other three, and I grade those on Dec. 31.</p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'Update Your iPhone Today','If your iPhone is behind on its updates, do it this morning. Hackers are working on an attack that could get at what&rsquo;s on your phone just because you visited the wrong website, CBS reports. It doesn&rsquo;t work reliably yet. Apple fixed the hole on Dec. 14, but about one in three iPhones is still running a version they&rsquo;re after. The security company studying it says it hasn&rsquo;t seen anybody&rsquo;s information stolen this way yet. Go to Settings, then General, then Software Update. You want iOS 27.3, or iPadOS 26.7.4 on an iPad too old for the new one.')\
+wire(3,'37 Flights Due to Land Before They Left','At least 37 planes were due to take off in 2027 and land in 2026, the flight tracker AirNav Radar says. They cross the International Date Line, where the calendar backs up a day. One left Tokyo at 12:50 this morning and was due in Los Angeles at 5:50 last night. Everybody on it got New Year&rsquo;s Eve twice.')\
+wire(4,'An Avalanche Buries a Village in Kashmir','More than 40 people are dead and dozens are missing after an avalanche buried a remote mountain village in the part of Kashmir that India controls, local officials say, according to the BBC. The number is expected to go up, and a government minister had earlier put it at 65. It followed days of heavy snow in the Himalayas. The army says it has now opened a way in for rescuers.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Buffalo &middot; A Fifth Measles Case','Erie County has confirmed its fifth measles case of 2026. People may have been exposed in the emergency room at Golisano Children&rsquo;s Hospital in Buffalo between 7:45 p.m. on Dec. 22 and 4:15 a.m. on Dec. 23, WIVB reports. The county says it has found no sign of measles spreading here right now.')\
+wire(6,'Wheatfield &middot; A Worker Pinned Under a Lift','A 44-year-old man was flown to Erie County Medical Center on Thursday after a scissor lift fell off the side of a trailer and trapped him. It happened just after 9 a.m. at Equipment Share on Lockport Road, the Niagara Gazette reports. Deputies and his co-workers used a forklift to get it off him.')\
+wire(7,'Jamestown &middot; Find 100 Birds by New Year&rsquo;s','The state wants you to spot 100 different kinds of wild birds in New York in 2027, and it&rsquo;ll send you a patch if you do. Jamestown has a claim on this one. It&rsquo;s the birthplace of Roger Tory Peterson, whose field guides taught the country how to tell one bird from another, the Dunkirk Observer says.')\
+wire(8,'Letchworth &middot; Start the Year on Foot','State parks are running First Day Hikes today, and Letchworth and Hamlin Beach are both on the list. They generally run one to five miles, WXXI says. Some have a guide and some are on your own, and the start times are on the state parks website.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(9,'The Who Aren&rsquo;t Done','Pete Townshend says the Who have a new record deal and an album coming in 2027, Rolling Stone reports. He&rsquo;s already making demos for Roger Daltrey &ldquo;to turn down.&rdquo; His joke, not mine.')\
+wire(10,'It Happens on Broadway, Too','Ashley Park of &ldquo;Emily in Paris&rdquo; told Elle she had an accident in her pants onstage, during her Broadway debut in &ldquo;Mamma Mia!&rdquo; in 2014. The other women in the cast were swishing coconut oil around in their mouths. She thought they were eating it, so she ate half a jar.')\
+wire(11,'Alicia Keys Gets the Grammys Back','She&rsquo;s hosting on Feb. 7, for the third time and the first since 2020. They announced it just after midnight on &ldquo;New Year&rsquo;s Rockin&rsquo; Eve.&rdquo; Billboard says no other woman has hosted the Grammys three times.')\
+wire(12,'Caroline Thompson, 70','She wrote &ldquo;Edward Scissorhands&rdquo; and &ldquo;The Nightmare Before Christmas&rdquo; for Tim Burton, and &ldquo;Homeward Bound,&rdquo; too. Thompson died Tuesday at her ranch in California, Variety reports.')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>What are you leaving behind in 2026?</b> &ldquo;The last of the Christmas cookies,&rdquo; 2 (Kaylani, Tommy). &ldquo;Nothing. I&rsquo;m bringing all of it,&rdquo; 2 (Ariel, Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: A tie. Two of you ate the evidence, and two of you brought the thermostat fight in the door with you.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">What does Margo need this morning?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Ginger ale<br><b>B</b> &nbsp;Total silence<br><b>C</b> &nbsp;A better sushi place<br><b>D</b> &nbsp;A straight answer from Garret</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nobody asked me a damn thing yesterday. Good. Stop typing so loud. I had sushi last night from a place with a gas pump out front, and that&rsquo;s all I&rsquo;m going to say about it.</p>
<p>Tommy did answer me. Where would he be at midnight? &ldquo;Up, watching the ball drop.&rdquo; Lovely. I&rsquo;ve also been calling him Tom half the time, like there were two of him. There&rsquo;s one. One&rsquo;s plenty.</p>
<p>And Garret. I gave you until midnight on that thermostat, and you dragged it into a whole new year. Yes or no. Whisper it.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: The Tight Ends Are Hurting</h3><p>Dalton Kincaid didn&rsquo;t practice Thursday because of his hip, and Dawson Knox has missed two days with a bad ankle and knee. That&rsquo;s two tight ends, the big guys who block on one play and catch on the next. DJ Moore is still out, too. The good news is linebacker Terrel Bernard, who&rsquo;s had a chest injury and practiced in full. The team says today who&rsquo;s in for Miami.</p></div></div>
<div class="wire"><div><h3>Jets: Geno, If He Can</h3><p>Geno Smith was limited in practice again Thursday with that knee. Coach Aaron Glenn says Smith starts Sunday against Minnesota if he&rsquo;s healthy enough. If not, it&rsquo;s rookie Cade Klubnik, who went 18 of 27 for 260 yards and two touchdowns last week. We should know more today.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+46,16*60+51)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Thursday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Friday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{o["text"].lower()}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Friday','Friday Night','Saturday','Saturday Night','Sunday'):
    for t in ('North Tonawanda','Dunkirk'): print(t[:5].upper(),n,per(t,n)['temp'],per(t,n)['wind'],per(t,n)['detail'][:260])
IC=[('Fri','Friday','__FI__','__FW__'),('Sat','Saturday','__SI__','__SW__'),('Sun','Sunday','__UI__','__UW__'),('Mon','Monday','&#9728;&#65039;','sunny'),('Tue','Tuesday','&#9925;','partly sunny')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Forty-one and mostly gray, and that&rsquo;s as bright as I can take. Nothing falls until late this afternoon. Claire, it&rsquo;s New Year&rsquo;s Day and I&rsquo;m only going to ask once, quietly. What kind of pants are we in? <a href="{CO}&amp;pick=A">A) real pants</a>, <a href="{CO}&amp;pick=B">B) couch pants</a>, or <a href="{CO}&amp;pick=C">C) none of your business</a>.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Friday Night')}&deg;</div><div class="s">rain, then snow</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">S 6&ndash;10</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain, snow</div><div class="v">80%</div><div class="s">this evening</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">34&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">The Weekend &middot; Margo</div>
<p>Keep it down while I do this. Rain and snow showers move in around suppertime. North Tonawanda could get a little white on the grass, less than an inch. It&rsquo;s not worth a shovel, and it&rsquo;s over by Saturday morning.</p>
<p>Saturday is 35, mostly cloudy and boring, which is the nicest thing I can say about a day right now. Nap through it.</p>
<p>Sunday is the good one: sunny, 36, hardly any wind. So naturally the Bills are on at 1 and you&rsquo;ll miss the whole damn thing. Monday&rsquo;s sunny and 44, and you&rsquo;ll be at work. I don&rsquo;t make the weather. I just enjoy it.</p>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">{towns}</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">{le}<sup>&deg;</sup></div><div class="d">off Buffalo &middot; {LKDAY[:3]}</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">{lo}<sup>&deg;</sup></div><div class="d">off Rochester &middot; {LKDAY[:3]}</div></div>
</div>
"""+erie+f"""
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through {wd(last)}.</div>
<div class="towns snow">{sn}</div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A17.4 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">crescent, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:46</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 5m</div><div class="s">+46 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Clouds and showers, so don&rsquo;t stand out there waiting. If you get a hole in it, Saturn is up in the south after supper and Jupiter, the bright one, climbs up in the east after 8:30. The moon stays down until after 3 in the morning. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>One of you wants peace this year. The other one is three.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>An easy day, and you earned it. Take the good chair and don&rsquo;t give it back.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Somebody&rsquo;s going to tell you to settle down today. They mean well. Ignore them.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A good day to put one thing away. One. Then sit.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon&rsquo;s in your sign, so you&rsquo;re right about everything until Sunday. Try not to enjoy it out loud.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>New Year&rsquo;s Day &middot; Rose Bowl, Texas against Wake Forest, 8 p.m.</div></div>
<div class="calrow"><div class="cd">Sat 2</div><div>The Rose Parade, a day late, 11 a.m. &middot; Washington at Jacksonville, 4:30. If the Jaguars lose, the Bills get the top seed without playing</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>2008.</b> The Sabres played the Penguins outside, in the snow, on a rink built over the Bills&rsquo; football field in Orchard Park. It was the first NHL Winter Classic, and the first regular-season game the league ever played outdoors in this country. The crowd was 71,217. It was 1&ndash;1 when it got to the shootout, where players take turns going in alone on the goalie, and Sidney Crosby pushed the puck through the snow and between Ryan Miller&rsquo;s pads to win it, 2&ndash;1. Buffalo lost, and the league liked it so much it turned it into a tradition. If you were there, I want to hear about it.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I show up as a baby, I leave as an old man with a beard, and I never live to see 367 days. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> The new year.</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, PBS and the AP, the BBC, CNN, WIVB, the Niagara Gazette, the Dunkirk Observer, WXXI, Rolling Stone, E! News, Billboard, Variety &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings &middot; On This Day per the NHL, the AP and History.com &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
FI,FW='&#127783;&#65039;','late showers'
SI,SW='&#9729;&#65039;','mostly cloudy'
UI,UW='&#9728;&#65039;','sunny'   # Fri, Sat, Sun icons and words: set from the feed
X=json.load(open(S+'data/margo/extra-2027-01-01.json'))   # the front page's own pieces: hello, cartoon, photos, scoreboard
for k,v in {'__FI__':FI,'__FW__':FW,'__SI__':SI,'__SW__':SW,'__UI__':UI,'__UW__':UW}.items(): alm=alm.replace(k,v)
body=(pre+news+alm).replace("'Playfair Display'","'PF'").replace('font-family:Archivo,',"font-family:'AR',")   # inline styles named fonts the page doesn't load, so the byline and the poll question fell back to Georgia
ed={'date':D,'no':191,'body_html':body,'plate_path':PLATE,'plate_caption':CAP,'headline':'Cars from Canada are getting a 35% tariff · Update your iPhone today · Your resolutions, in print',**X}
for p in ['/home/claude/edition-2027-01-01.json',S+'data/edition-2027-01-01.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert '__' not in ed['body_html'].replace('__PLATE__','')+CAP or OK
print("LAKE ERIE DRAWING:","ok" if erie else "MISSING, NOAA gauges down: cut the Lake Erie levels line from the colophon")
