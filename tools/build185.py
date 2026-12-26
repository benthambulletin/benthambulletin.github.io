import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-25.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2026-12-26'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Saturday':('Saturday','Today'),'Saturday Night':('Saturday Night','Tonight')}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
CHK={'NT sat':(per('North Tonawanda','Saturday')['temp'],42),'NT sat night':(per('North Tonawanda','Saturday Night')['temp'],33),'NT sun':(per('North Tonawanda','Sunday')['temp'],42),'NT mon':(per('North Tonawanda','Monday')['temp'],38),
 'NT tue':(per('North Tonawanda','Tuesday')['temp'],35),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
# The words below were written to these numbers. Anything listed here moved: rewrite that line, then update the number.
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED

# THE SCORECARD. Fell = NWS Buffalo spotter reports (storm.json 'reports', PNS) and the airport climate report (CLI).
# (forecast Wednesday night, forecast printed Thursday morning, what fell, small note)
SC=[('North Tonawanda',7,6,'4 to 6.5','local reports, by 1:15'),('Buffalo airport',15,18,'7.3','final'),('Orchard Park',7,10,'1','at noon, not final'),('Dunkirk',2,2,'?','none by 7 a.m.'),('Scottsville',3,3,'?','none by 7 a.m.')]

NORM='35'; WI,WW='&#9925;','partly sunny'
FAMILY=False       # a photo in spool/next/ replaces plate, caption, alt and label
PLATE=S+'2026/12/26/plate.jpg'  # was spool/backup/plate185.jpg
CAP='Sungari, an Amur tiger, and one of her cubs in the snow at the Buffalo Zoo, February 2008. Photo: Dave Pape, public domain'
pre=R(pre,'No. 184','No. 185')
pre=R(pre,'Friday &middot; December 25 &middot; 2026','Saturday &middot; December 26 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{per("North Tonawanda","Saturday")["temp"]}&deg;</div><div class="k">Thaw, Windy</div>',pre,count=1)
pre=R(pre,'<div class="v">7</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">6</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="Big snowflakes falling at night on a walkway lined with trees wrapped in white lights"','alt="A tiger turning to look at her cub as they walk through deep snow"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
assert '4:46' in pre and 'The Cover' in pre
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
th=f'style="{AR}font-size:.6rem;line-height:1.3;color:#4c5661;text-align:center;vertical-align:bottom;padding:.25rem .1rem"'
def fc(x): return f'<td style="text-align:center;font-size:1.02rem;padding:.45rem .1rem;border-top:1px solid #c5ccd3">{x}"</td>'
score=f'<table class="scorecard" style="width:100%;border-collapse:collapse;table-layout:fixed;margin:.7rem 0 .3rem"><tr><th {th.replace("text-align:center","text-align:left;width:31%")}>Inches of snow</th><th {th}>Forecast<br>Wed. night</th><th {th}>Forecast<br>Thu. morning</th><th {th.replace("#4c5661","#8f1d2c")}>What<br>fell</th></tr>'
for t,a,b,c,n in SC:
    score+=f'<tr><td style="{AR}font-size:.74rem;line-height:1.2;padding:.45rem 0;border-top:1px solid #c5ccd3">{t}</td>{fc(a)}{fc(b)}<td style="text-align:center;padding:.3rem .1rem;border-top:1px solid #c5ccd3;background:#e6edf3"><span style="font-family:\'Playfair Display\',Georgia,serif;font-weight:900;font-size:1.15rem;color:#8f1d2c;white-space:nowrap">{c if c=="?" else c+'"'}</span><br><span style="font-size:.66rem;font-style:italic;color:#4c5661">{n}</span></td></tr>'
score+='</table><div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.7rem">Forecasts and reports from the National Weather Service in Buffalo. Wednesday night&rsquo;s numbers came in after Wednesday&rsquo;s paper. Only Buffalo&rsquo;s count is final. One report about five miles north of Scottsville had 4 inches by Friday evening. The town gauges get read again this morning, and I&rsquo;ll finish the count tomorrow.</div>'
lead=f"""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Margo</span><h3>I Said 18 Inches for Buffalo. It Got About 7.</h3>
<p>Get the red pen. On Thursday morning I ran 18 inches for Buffalo, straight off the Weather Service forecast. They cut it to 13 that afternoon. The airport finished Christmas Day with 7.3. That&rsquo;s not a near miss. That&rsquo;s most of a foot of snow that never f&#8209;&#8209;&#8209;ing showed up.</p>
{score}
<p>The heavy snow was real. It was just skinny, and it picked its spot: 12 inches north of Akron and as much as 10 in Clarence before noon. Orchard Park had one inch at noon. One. I had it down for 10. More was due there in the afternoon, so that one isn&rsquo;t finished.</p>
<p>North Tonawanda came out better. Wednesday&rsquo;s paper said 8 to 14, which was too much. By Thursday morning I had it down to 6, and the reports in and around town ran 4 to 6.5 by early afternoon. That one goes on the refrigerator.</p>
<p>And yes, I told you all to stay off the roads when Orchard Park had an inch on the ground. The way there runs through Buffalo, and Buffalo got a lot more. I&rsquo;d say it again, and I&rsquo;d be just as big a pain in the ass about it.</p>
<p><b>Dinner today?</b> If Christmas got moved to Saturday, go: around 40, cloudy by afternoon, no snow in the forecast. Gusts could hit 38 early this afternoon, so keep both hands on the wheel.</p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'Trinidad and Tobago Pulls Its Diplomats Out of Cuba','Trinidad and Tobago is bringing its diplomats home from Havana as worry grows that the U.S. might take military action in Cuba, CBS News reports; Cuba called it an &ldquo;unwarranted decision.&rdquo; Asked Thursday whether he plans to act soon, President Trump said, &ldquo;We&rsquo;ll see what happens with Cuba.&rdquo;')\
+wire(3,'A Christmas Giveaway Turns Deadly in Nigeria','Police said at least 19 people were killed and 12 hurt in a stampede Friday in Calabar, in southern Nigeria, where crowds had come for food and other items at a Christmas charity event, CBS News reports. It wasn&rsquo;t clear what set it off.')\
+wire(4,'It&rsquo;s a Boy, and He&rsquo;s a Hippo','A rare pygmy hippo was born Monday at the Metro Richmond Zoo in Virginia, the BBC reports, and CBS News says it&rsquo;s a boy. The parents are Iris and Corwin, the species is endangered, and the zoo&rsquo;s video shows the little guy wandering around and getting weighed.')\
+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Niagara Falls &middot; 2,000 Christmas Dinners','Niagara Gospel Mission served more than 2,000 Christmas meals in Niagara Falls on Friday, the Niagara Gazette reports. Volunteers packed them and carried them to neighbors who had asked for one.')\
+wire(6,'Brighton &middot; A New Boss After 15 Years','Nate Salzman takes over as Brighton town supervisor on Jan. 1, following Bill Moehle, who has had the job since 2012, WXXI reports. Salzman says the town has &ldquo;a revenue problem,&rdquo; and he wants more housing and wants the empty storefronts on Monroe Avenue filled.')\
+wire(7,'Albany &middot; A Year&rsquo;s Timeout on Data Centers','Gov. Kathy Hochul signed a bill that pauses construction of data centers in New York for a year, the Niagara Gazette reports. Those are the giant buildings full of computers that run the internet and AI. Lawmakers passed it in June, and she signed around midnight Wednesday, with a significant part of it still to be amended.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(8,'&lsquo;Doomsday&rsquo; Hits $500 Million in a Week','&ldquo;Avengers: Doomsday&rdquo; passed $500 million in the U.S. and Canada on Thursday, its seventh day, tying this summer&rsquo;s &ldquo;Spider-Man: Brand New Day&rdquo; for the fastest ever, the Hollywood Reporter says. Its $24.2 million was the second-best Christmas Eve on record, behind &ldquo;Star Wars: The Force Awakens.&rdquo;')\
+wire(9,'&lsquo;Bridgerton&rsquo; Comes Back May 13','Netflix put out a first look at season five on Christmas morning, the Hollywood Reporter says. It follows Francesca, the quiet middle sister, two years after her husband&rsquo;s death, and her feelings for his cousin Michaela; it&rsquo;s the show&rsquo;s first season built around a queer couple, and all eight episodes arrive at once.')\
+wire(10,'Hilary Swank Has a Baby at 52','The two-time Oscar winner posted a photo with her newborn on Christmas Day with the words &ldquo;Home at last,&rdquo; CBS News reports. She and her husband, Philip Schneider, already have twins, born in 2023.')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>When does your tree come down?</b> New Year&rsquo;s Day, 1 (Leah).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: One vote. So it&rsquo;s unanimous: every tree in this family comes down New Year&rsquo;s Day, because Leah said so and the rest of you were eating.</p>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>The snow bet, North Tonawanda:</b> Ariel and Kaylani said 4 to 8 inches. Gregg said more than a foot.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Every North Tonawanda report after 8 a.m. Friday lands in Ariel and Kaylani&rsquo;s range. The official gauge gets the last word tomorrow. Gregg, sit down.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">What&rsquo;s going back to the store?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Something that doesn&rsquo;t fit<br><b>B</b> &nbsp;Something I&rsquo;ll never say out loud<br><b>C</b> &nbsp;Nothing, I&rsquo;m easy to shop for<br><b>D</b> &nbsp;Nothing, I lost the receipt</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Not one question on Christmas. Fine. I assume your mouths were full. It&rsquo;s Saturday and you&rsquo;ve got nothing to do but avoid the dishes, so ask me something. Ask me about the 18 inches. I&rsquo;d like to yell at somebody about it.</p>
<p>And Leah. You said Bills by a touchdown or more. They won by four. It&rsquo;s on the record, and so the hell are you.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills 24, Broncos 20</h3><p>Down 20&ndash;17 with a minute and a half left, Josh Allen threw a 46-yard touchdown to DJ Moore, who had fumbled and gone to the medical tent with a knee injury earlier in the half. The defense then knocked the ball loose from Denver&rsquo;s Pat Bryant and it was over. (A Denver Post photo shows Bryant&rsquo;s knee was down first, ProFootballTalk says. Nobody caught it.) The Broncos had won 18 straight games decided by one score, an NFL record.</p><p>Allen threw for 291 yards and three touchdowns, and his 25 rushing yards carried him past 6,000 for his career, playoffs included. At 13&ndash;2 the Bills have tied the team record for wins in a regular season. They lock up the AFC&rsquo;s top seed, which means a week off and home playoff games, if Jacksonville loses in Dallas on Sunday night, or loses next weekend, or if they win in Miami next Sunday.</p></div></div>
<div class="wire"><div><h3>Jets &middot; A Chance to Ruin Somebody&rsquo;s Sunday</h3><p>The Jets (5&ndash;9) are out of the playoffs, but the Patriots (8&ndash;6) are fighting to stay in, and they visit tomorrow at 1:00. New England is without quarterback Drake Maye and running back TreVeyon Henderson, ProFootballTalk reports, and Maye&rsquo;s backup, Tommy DeVito, is questionable with a chest injury.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+45,16*60+46)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Friday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
# the biggest tilt on Christmas Day, kept from Friday night's feed (it scrolls out of the 24-hour window by morning)
SLOSH='The wind shoved Lake Erie uphill on Christmas. At the worst of it, about 4:30 Friday afternoon, the water at Buffalo stood almost seven feet higher than at Toledo.'
alerts='<div class="alert"><b>Until 7 a.m.:</b> minor flooding is possible along the Lake Erie shore in Erie County (Lakeshore Flood Advisory).</div>\n' if any(v['event']=='Lakeshore Flood Advisory' for v in al.values()) else ''
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Saturday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{o["text"]}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))
for n in ('Saturday','Saturday Night','Sunday','Sunday Night','Monday','Tuesday','Wednesday'):
    try: print(n,per('North Tonawanda',n)['temp'],per('North Tonawanda',n)['detail'][:230])
    except IndexError: print(n,'not in feed')
IC=[('Sat','Saturday','&#9925;','windy'),('Sun','Sunday','&#9729;','cloudy'),('Mon','Monday','&#127782;','rain or snow?'),('Tue','Tuesday','&#9925;','partly sunny'),('Wed','Wednesday','__WI__','__WW__')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{per("North Tonawanda",n)["temp"]}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Forty-two and blowing, so the snow you shoveled off the driveway will now leave on its own, the smug bastard. Joanne, what&rsquo;s gone first from the leftovers? <a href="{CO}&amp;pick=A">A) the ham</a>, <a href="{CO}&amp;pick=B">B) the pie</a>, or <a href="{CO}&amp;pick=C">C) everything, Gregg was up at midnight</a>?<br>Kaylani, still waiting to hear what Luka went for first.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{per('North Tonawanda','Saturday Night')['temp']}&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 15&ndash;21</div><div class="s">gusts to 38</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Mixed</div><div class="s">partly sunny</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">__NORM__&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">Outdoors</span> Sunday beats today. Same 42, but the wind drops to about 5 mph.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">{towns}</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">{le}<sup>&deg;</sup></div><div class="d">off Buffalo &middot; {LKDAY[:3]}</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">{lo}<sup>&deg;</sup></div><div class="d">off Rochester &middot; {LKDAY[:3]}</div></div>
</div>
"""+erie+f"""
<div class="line" style="margin-top:.4rem"><span class="lbl t">The lake</span> {SLOSH}</div>
<div class="line"><span class="lbl t">Snow so far</span> since July 1, through {wd(last)} morning{"&rsquo;s reports; the rest of Christmas Day isn&rsquo;t in yet" if last=="2026-12-25" else ""}.</div>
<div class="towns snow">{sn}</div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A36.6 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">90% lit, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:45</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 2m</div><div class="s">+20 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Mostly cloudy again. If it breaks, Saturn is halfway up the southern sky around 7, the moon rises at 8:11 among the stars of the constellation Cancer, Jupiter follows at 8:55 and Mars at 9:55. Next new moon Jan. 7; the next full one is Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Easy sailing. One new toy will not survive the weekend, and it&rsquo;s the loud one. You&rsquo;re welcome.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon was yours yesterday. Today you get the recliner.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon&rsquo;s in your sign. Hold court, take the good chair, accept compliments.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>You will want to clean up. Lie down until it passes.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Somebody&rsquo;s going to say something about the thermostat. Let it go.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00 &middot; Jaguars at Cowboys, 8:20 (Bills fans: root for Dallas)</div></div>
<div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Any day</div><div>I still want one Christmas photo from each of you: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calnote">Migraine log: Garret, last Sunday. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1966.</b> The first Kwanzaa was celebrated in Los Angeles, 60 years ago today. Maulana Karenga, who later chaired Black studies at Cal State Long Beach, designed the seven-day holiday after the 1965 riot in the Watts neighborhood, which left 34 people dead, to help a hurting community pull together. The name comes from a Swahili phrase for &ldquo;first fruits,&rdquo; and each night a child lights a candle for one principle, starting with unity. Rochester opens its own Kwanzaa week today at City Hall.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I started the year with 365 and I&rsquo;m down to my last six. I&rsquo;ve been hanging on your wall since January, and on Friday you&rsquo;ll replace me without a word. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> __ANS__</div>
<div class="s">Forecasts, snowfall reports, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, the Niagara Gazette, WXXI, WGRZ, the Hollywood Reporter, Variety &middot; football via Sportradar, the AP, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; On This Day per History.com and Fox Rochester &middot; snow totals and records via ACIS &middot; cover via Wikimedia Commons</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
for k,v in {'__WI__':WI,'__WW__':WW,'__NORM__':NORM,'__ANS__':'A calendar.'}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':185,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'Buffalo got about 7 inches, not 18 · Bills stun Denver, 24–20 · Bridgerton is back May 13'}
for p in ['/home/claude/edition-2026-12-26.json',S+'data/edition-2026-12-26.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
