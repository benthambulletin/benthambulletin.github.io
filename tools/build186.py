import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-26.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
from seiche_chart import chart as seiche
D='2026-12-27'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Sunday':('Sunday','Today'),'Sunday Night':('Sunday Night','Tonight')}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'sun':(g('Sunday'),42),'sun night':(g('Sunday Night'),33),'mon':(g('Monday'),39),'tue':(g('Tuesday'),36),'wed':(g('Wednesday'),38),'thu':(g('Thursday'),39),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
PLATE=S+'2026/12/27/plate.jpg'  # was spool/backup/plate186.jpg
CAP='Lake Erie from space after a windy stretch in November 2015, its bottom stirred up. Margo explains the tilt in the Weather Glass. Image: Jeff Schmaltz, NASA'
pre=R(pre,'No. 185','No. 186')
pre=R(pre,'Saturday &middot; December 26 &middot; 2026','Sunday &middot; December 27 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Sunday")}&deg;</div><div class="k">Gray, Calm</div>',pre,count=1)
pre=R(pre,'<div class="v">4:46</div>','<div class="v">4:47</div>')
pre=R(pre,'<div class="v">6</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">5</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="A tiger turning to look at her cub as they walk through deep snow"','alt="Lake Erie seen from a satellite, green and tan swirls in the water, snow on the land around it"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
def tab(rows):
    th=f'style="{AR}font-size:.6rem;color:#4c5661;text-align:right;padding:.25rem 0"'
    o=f'<table class="jan1" style="width:100%;border-collapse:collapse;margin:.6rem 0 .8rem"><tr><th {th.replace("text-align:right","text-align:left")}>Starting Jan. 1</th><th {th}>2026</th><th {th}>2027</th></tr>'
    for a,b,c,up in rows:
        col={'up':'#8f1d2c','down':'#1f4d3a','same':'#1c2128','good':'#1f4d3a'}[up]; ar={'up':'&#9650;','down':'&#9660;','same':'','good':'&#9650;'}[up]
        o+=f'<tr><td style="font-size:.9rem;line-height:1.25;padding:.4rem 0;border-top:1px solid #c5ccd3">{a}</td><td style="text-align:right;white-space:nowrap;font-size:.9rem;padding:.4rem .2rem .4rem .5rem;border-top:1px solid #c5ccd3">{b}</td><td style="text-align:right;white-space:nowrap;font-weight:700;color:{col};padding:.4rem 0 .4rem .6rem;border-top:1px solid #c5ccd3">{c} <span style="font-size:.6rem">{ar}</span></td></tr>'
    return o+'</table>'
SPOT=open(S+'data/spotlight/jan-1.html').read().replace('[TABLE]',tab([('Thruway, Albany to Buffalo, New York E-ZPass','$12.78','$13.41','up'),('State income tax, middle bracket','5.4%','5.3%','down'),('Minimum wage, upstate','$16.00','$16.00','same'),('Medicare Part B, a month','$202.90','$209.40','up'),('Average Social Security raise, a month','','+$75','good')]))
LS5=open(S+'data/spotlight/lake-school-5.html').read().replace('[CHART]',seiche()[0])

SNOW=[('North Tonawanda','5'),('Buffalo','5'),('Orchard Park','7'),('Dunkirk','5'),('Scottsville','3')]
stab='<table class="tuesnow" style="width:100%;border-collapse:collapse;margin:.5rem 0 .3rem"><tr>'+''.join(f'<td style="width:20%;text-align:center;vertical-align:bottom;padding:.3rem .1rem;border-top:1px solid #c5ccd3"><span style="{AR}font-size:.62rem;line-height:1.2;display:block;color:#4c5661">{t}</span><span style="font-family:\'Playfair Display\',Georgia,serif;font-weight:900;font-size:1.4rem;color:#8f1d2c">{n}"</span></td>' for t,n in SNOW)+'</tr></table><div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.7rem">National Weather Service forecast snow from Monday through Wednesday morning, as of early today. Nearly all of it is Tuesday and Tuesday night.</div>'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Margo</span><h3>Maybe Snow Tuesday. Nothing to Do Yet.</h3>
<p>I know. Sit down. It isn&rsquo;t a sure thing, and I&rsquo;ll tell you exactly how unsure it is.</p>
<p>The main event belongs to the East Coast. A nor&rsquo;easter, a coastal storm named for the direction its wind comes from, blows up tonight and hits from North Carolina to Maine on Monday, with about 60 million people in the way, the AP says. If you know anyone flying through New York, Philadelphia or Boston, tell them to check their flight today.</p>
<p><b>We could get the back end of it.</b> As it pulls away Tuesday, the wind swings around to the northwest and snow showers could start, with the most in the afternoon and at night.</p>
"""+stab+"""
<p><b>How sure?</b> Not very. The chance Tuesday is about 50 percent in North Tonawanda, 40 in Dunkirk and 60 in Scottsville, and there&rsquo;s no watch or warning for any of our towns. The forecasters in Buffalo wrote this morning that they&rsquo;re &ldquo;not confident&rdquo; enough to put one out. And the last time I ran a big number for Buffalo, less than half of it showed up, so excuse me if I don&rsquo;t throw my hat in the f&#8209;&#8209;&#8209;ing air.</p>
<p><b>What to do:</b> nothing yet. Today is fine for driving. Monday could be wet, with some snow mixed in late, but little or none should stick. If you&rsquo;ve got plans Tuesday or Tuesday night, look here again tomorrow.</p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'Israel Kills Hezbollah&rsquo;s Military Chief','An Israeli airstrike south of Beirut killed Bilal Abu Issa, the top military commander of Hezbollah, the Iran-backed armed group in Lebanon, and Hezbollah confirmed it. Israel said it was removing &ldquo;an immediate threat.&rdquo; The BBC calls it Israel&rsquo;s most significant attack on the group since Gadi Eisenkot replaced Benjamin Netanyahu as prime minister this month.')\
+wire(2,'Update: A Second Crush in Nigeria','A day after at least 19 people died at a Christmas food giveaway in Calabar, at least 21 more were killed Saturday in another crowd crush in the northern state of Bauchi, the BBC reports. Thousands had come to the governor&rsquo;s grounds for food and gifts, and police said people fell and were trampled as the crowd surged through the gate.')\
+wire(3,'Pelosi and McConnell Call It a Career','The 119th Congress is wrapping up, and with it the careers of Rep. Nancy Pelosi, the California Democrat, and Sen. Mitch McConnell, the Kentucky Republican, NPR reports. One of its last acts was unanimous: a bill to limit exports of computer chips.')\
+SPOT+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(4,'Wheatfield &middot; Fire on River Road','A fire destroyed a mobile home at 2080 River Road early Saturday, the Niagara Gazette reports. The 911 call came in about 5:50 a.m., and no one was hurt.')\
+wire(5,'Sanborn &middot; A Bible From 1571','The Treichler family has given SUNY Niagara its Swiss Bible, printed in German in Zurich in 1571, and it&rsquo;s now on display at the Henrietta G. Lewis Library, the Niagara Gazette reports. It&rsquo;s six inches thick, it crossed the ocean on a sailing ship in colonial times, and its pages are surprisingly undamaged.')\
+wire(6,'Fredonia &middot; A 3&ndash;2 Vote','Fredonia&rsquo;s Board of Trustees approved a new contract Wednesday with village workers in the CSEA union, 3&ndash;2, with Mayor Michael Ferguson breaking the tie, the Observer reports. The two trustees who voted no had raised concerns about retroactive pay.')\
+wire(6,'Buffalo &middot; The Sabres Make It Seven','The Sabres beat the New Jersey Devils 5&ndash;1 Saturday night for their seventh straight win, WIVB reports. Tage Thompson and Josh Doan scored two goals apiece, and Colten Ellis made 25 saves.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(7,'A Secret Louis Armstrong Tape Gets Its Due','In 1957 a 17-year-old named Josh Chodoroff secretly recorded a Louis Armstrong concert to enjoy at home. Now, with help from the Louis Armstrong House Museum, the tape is an album, CBS News reports.')\
+wire(8,'Wham! Is No. 1 Again','Wham!&rsquo;s &ldquo;Last Christmas&rdquo; is Britain&rsquo;s Christmas No. 1 for a record third time, Billboard reports. Over the years it has spent 14 weeks on top.')\
+wire(9,'&lsquo;Jumanji&rsquo; Opens Big','&ldquo;Jumanji: Open World&rdquo; took in $25.8 million on Christmas Day, its first day in theaters, Variety reports. It still finished behind &ldquo;Avengers: Doomsday.&rdquo;')
news+=wire(10,'The Plaza Is Closing','New York&rsquo;s Plaza Hotel will shut its doors to guests Jan. 20 for at least four years of repairs to the outside of the building, CBS News reports. You know it: it&rsquo;s where Kevin runs up the room service bill in &ldquo;Home Alone 2.&rdquo;')
SNOWBET='4.1'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>The snow bet is settled.</b> The North Tonawanda gauge got {SNOWBET} inches from the Christmas storm. Ariel and Kaylani said 4 to 8. Gregg said more than a foot.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Ariel and Kaylani win by a tenth of an inch. A tenth. That&rsquo;s one snowflake standing on another one&rsquo;s shoulders. Gregg, you missed by eight inches, so you and I can drink our coffee together over in the corner.</p>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>What&rsquo;s going back to the store?</b> Nothing, I&rsquo;m easy to shop for, 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg says he&rsquo;s easy to shop for. Nobody else voted, which I take as the rest of the family declining to comment.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">New Year&rsquo;s Eve: when are you really going to bed?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Before 10, and I&rsquo;m not sorry<br><b>B</b> &nbsp;Somewhere between 10 and midnight<br><b>C</b> &nbsp;Ten seconds after the ball drops<br><b>D</b> &nbsp;When they make me leave</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Joanne asks:</b> &ldquo;Who messed with the thermostat???&rdquo;</p>
<p><b>Margo:</b> Three question marks. Somebody&rsquo;s in trouble. I print one line in the horoscopes about a thermostat and by breakfast you&rsquo;ve got a crime scene. Fine, let&rsquo;s work it.</p>
<p>Who in that house spent a career at the Dunkirk Steam Station and made Chief Operator? The man made steam for a living. You think he can walk past a dial on the wall with his hands in his pockets? Dust it for prints, Joanne. It&rsquo;s Gregg. It has always been Gregg.</p>
<p>And don&rsquo;t think I didn&rsquo;t notice. I asked you what went first from the leftovers and you came back with a question about the heat. That&rsquo;s what a woman says with pie on her f&#8209;&#8209;&#8209;ing chin.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills &middot; Allen Has a Record to Himself</h3><p>Lost in Friday&rsquo;s finish: Josh Allen is now the only quarterback in NFL history with eight seasons of 500 or more rushing yards, Buffalo Rumblings reports. He&rsquo;d shared the mark of seven with Cam Newton and Lamar Jackson.</p><p>DJ Moore said the knee &ldquo;sounded like a shot&rdquo; when he got hurt, and he put his return down to &ldquo;pure willpower,&rdquo; ProFootballTalk reports. He expected to learn more about it Saturday. The Bills are off until Miami next Sunday, so tonight they can sit on the couch and root for Dallas like everybody else.</p></div></div>
<div class="wire"><div><h3>Jets &middot; Patriots at Home, 1:00</h3><p>The Jets have won three of their last four, and they&rsquo;re coming off a 35&ndash;14 win over Arizona. New England added cornerback Christian Gonzalez to its injury report Saturday with an illness, ProFootballTalk reports; he&rsquo;s questionable, along with running back Rhamondre Stevenson and quarterback Tommy DeVito. The Patriots won the first meeting, 26&ndash;19.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+45,16*60+47)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Saturday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Sunday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">cloudy today<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))

for n in ('Sunday','Sunday Night','Monday','Tuesday','Wednesday','Thursday'): print(n,g(n),per('North Tonawanda',n)['detail'][:230])
IC=[('Sun','Sunday','&#9729;','cloudy'),('Mon','Monday','&#127783;','rain or snow?'),('Tue','Tuesday','&#127784;','snow?'),('Wed','Wednesday','&#9728;&#65039;','mostly sunny'),('Thu','Thursday','&#9925;','partly sunny')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Forty-two, gray, and hardly any wind. After the week we&rsquo;ve had I could kiss it on the mouth. Ariel, you and Kaylani won the snow bet. What do you want for it? <a href="{CO}&amp;pick=A">A) bragging rights until spring</a>, <a href="{CO}&amp;pick=B">B) Gregg makes me lunch</a>, or <a href="{CO}&amp;pick=C">C) a public apology from Gregg</a>?<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Sunday Night')}&deg;</div><div class="s">chance of rain</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">E 2&ndash;6</div><div class="s">barely there</div></div>
  <div class="wxc"><div class="k">Rain</div><div class="v">30%</div><div class="s">after 7 p.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">__NORM__&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
"""+LS5+f"""<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">Outdoors</span> Today. It&rsquo;s dry and calm until this evening, and it&rsquo;s the best day until Wednesday.</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">{towns}</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">{le}<sup>&deg;</sup></div><div class="d">off Buffalo &middot; {LKDAY[:3]}</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">{lo}<sup>&deg;</sup></div><div class="d">off Rochester &middot; {LKDAY[:3]}</div></div>
</div>
"""+erie+f"""
<div class="line" style="margin-top:.4rem"><span class="lbl t">The final count</span> from the Christmas storm, with what I told you Thursday morning: North Tonawanda 4.1 inches (6), Buffalo airport 7.3 (18), Hamburg, which stands in for Orchard Park, 4.0 (10), Dunkirk 0.3 (2), Scottsville 0.8 (3). High on all five. I&rsquo;ll be eating that for a while.</div>
<div class="line"><span class="lbl t">Snow so far</span> since July 1, through {wd(last)}.</div>
<div class="towns snow">{sn}</div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A29.1 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">82% lit, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:45</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 2m</div><div class="s">+24 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Cloudy, so mostly take my word for it. The moon rises at 9:30 in the east, right behind Jupiter, which is up at 8:50, and Mars follows at 9:52. Saturn is halfway up the south at 7. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The luck runs one more day. One of you should nap. You know which one, and he&rsquo;ll fight it.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Keep your hands where Joanne can see them.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon and Jupiter are both sitting in your sign. Buy a scratch-off. Split it.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>An investigation is under way. Follow the warm air.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Somebody bigger wants the spotlight today. Let them have it and take the last cookie.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Patriots at Jets, 1:00 &middot; Jaguars at Cowboys, 8:20</div></div>
<div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve</div></div>
<div class="calrow"><div class="cd">Fri 1</div><div>New Year&rsquo;s Day</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Any day</div><div>Send your best Christmas photo and I&rsquo;ll run them together: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calnote">Migraine log: Garret, a week ago today. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">The Week Ahead</h2>
<div class="line"><b>Weather.</b> Last week went from 63 on Christmas Eve morning to 28 at dawn on Christmas. Highs stay in the 30s after today: maybe a little rain tonight, rain or a little snow Monday, the snow question Tuesday, then a mostly sunny Wednesday and a partly sunny New Year&rsquo;s Eve.</div>
<div class="line"><b>Games.</b> The Jets at 1:00 today. Tonight, if Jacksonville loses in Dallas, the Bills have the AFC&rsquo;s top seed.</div>
<div class="line"><b>The Sunday Scoreboard.</b> Who voted, asked or sent something since last Sunday: __SCORE__.</div>
<div class="line"><i>Margo: Claire, a zero. An egg. I&rsquo;ve had more conversation out of the toaster. And Garret, it&rsquo;s your f&#8209;&#8209;&#8209;ing newspaper and you came in sixth out of eight.</i></div>
<div class="line"><b>Next Sunday&rsquo;s Spotlight.</b> The month in migraine: what&rsquo;s new in research and treatment.</div>
<h2 class="sec">The Sunday Question</h2>
<div class="qotd"><b>Last week we asked: what&rsquo;s one Christmas tradition you&rsquo;d fight to keep?</b><br><b>Gregg:</b> &ldquo;The tradition I keep every year&hellip; stuffing walnuts with money then watching the kids smash them open.&rdquo;<br><i>Margo: Cash inside something you have to hit with a hammer. That&rsquo;s the best damn description of a job I ever heard.</i></div>
<div class="qotd"><b>This week: what was the best day you had in 2026?</b><br>Send it at <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a>. Answers run here next Sunday under your names.</div>
<h2 class="sec">On This Day</h2>
<p><b>1932.</b> Radio City Music Hall opened in New York, at the height of the Great Depression, and thousands came. John D. Rockefeller Jr. built it with the Radio Corporation of America as a &ldquo;palace for the people.&rdquo; The Christmas show with the Rockettes started the next year, and it still draws more than a million people a season.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I have a bed but never sleep in it, a mouth nowhere near my head, and when I&rsquo;m in a hurry I go over the edge. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> The Niagara River.</div>
<div class="s">Forecasts, snowfall reports, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; Lake School per NOAA, the EPA and the Buffalo History Gazette &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the AP, NPR, the BBC, CBS News, the Niagara Gazette, WIVB, the Dunkirk Observer, Billboard, Variety &middot; football via Sportradar, ProFootballTalk, Buffalo Rumblings, Gang Green Nation &middot; Spotlight sources linked in the piece &middot; On This Day per History.com &middot; snow totals and records via ACIS &middot; cover via Wikimedia Commons</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
NORM='35'   # check data/normals.json 12-27
SCORE='Gregg 8, Kaylani 7, Tommy 6, Ariel 5, Leah 3, Garret 2, Joanne 1, Claire 0'
for k,v in {'__NORM__':NORM,'__SCORE__':SCORE}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':186,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'Maybe snow Tuesday, nothing to do yet · What changes Friday, from tolls to taxes · The snow bet, settled'}
for p in ['/home/claude/edition-2026-12-27.json',S+'data/edition-2026-12-27.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
