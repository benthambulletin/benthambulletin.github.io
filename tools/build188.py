import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-28.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2026-12-29'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Tuesday':('Tuesday','Today'),'Tuesday Night':('Tuesday Night','Tonight'),'Friday':('Friday',"New Year's Day")}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'tue':(g('Tuesday'),38),'tue night':(g('Tuesday Night'),26),'wed':(g('Wednesday'),36),'thu':(g('Thursday'),39),'fri':(g('New Year\'s Day'),38),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
# LATE RESULTS: set from Sportradar at 5:35. None = not final.
LIONS=(10,17)    # (Giants, Lions)
SABRES=(6,2)   # (Red Wings, Sabres)
BEST='Eight of you tied at 12&ndash;4, two games back: Ariel, Arod, Devin, Garret, Mike Sombloski, Nate V, Tom and Walczyk. Ariel came closest on the tiebreaker.'     # who is best human in the Sunday Tax, from pool/data/season.json (lets the pool do its own scoring)
assert (LIONS and SABRES and BEST) or OK, 'set LIONS, SABRES, BEST'
PLATE=S+'2026/12/29/plate.jpg'  # was spool/backup/plate188.jpg, removed after the build
CAP='The Niagara Whirlpool, near where the trail fell. File photo, 2020: The Cosmonaut, CC BY-SA 2.5 CA'
pre=R(pre,'No. 187','No. 188')
pre=R(pre,'Monday &middot; December 28 &middot; 2026','Tuesday &middot; December 29 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Tuesday")}&deg;</div><div class="k">Cloudy, Chilly</div>',pre,count=1)
pre=R(pre,'<div class="v">4:48</div>','<div class="v">4:49</div>')
pre=R(pre,'<div class="v">4</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">3</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="Family around a table with a red Christmas cloth, a lit green candle and a tray of cookies"','alt="Green water swirling in the Niagara Whirlpool, snow on the gorge walls"')
pre=R(pre,'Plate I &middot; The Family Album</div>','The Cover</div>')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Update: Cuba Breaks Off Relations</h3>
<p>Cuba is cutting diplomatic ties with the United States and has set a deadline for American diplomats to leave, after U.S. jets bombed four warehouses in Havana before dawn Monday. Its foreign minister said one person was injured.</p>
<p><b>What the president says:</b> the site was a &ldquo;direct threat to our homeland,&rdquo; holding drones and missiles. He also told reporters that U.S. intelligence didn&rsquo;t show an attack was coming soon, but that &ldquo;something would have happened at some point.&rdquo; Two U.S. officials told CBS News no more strikes are planned, but the president called this one &ldquo;phase one&rdquo; and said the U.S. &ldquo;may go all the way&rdquo; in ending Cuba&rsquo;s communist government. PBS reports he offered little evidence of the threat.</p>
<p><b>What Cuba says:</b> its president called that a &ldquo;deceitful pretext,&rdquo; and said Cuba has never had weapons meant to attack the United States. The government says it will answer any further attack with force, and that it doesn&rsquo;t want the fight to grow.</p>
<p><b>What Britain says:</b> it can&rsquo;t support the strikes, its foreign secretary said this morning, and he called for talks.</p>
<p><b>Our own delegation is split.</b> Republicans Nick Langworthy and Claudia Tenney back the strikes; Langworthy said the country can&rsquo;t tolerate weapons like these 90 miles offshore. Democrats Tim Kennedy, Kirsten Gillibrand and Chuck Schumer condemn them, and Schumer says Senate Democrats will file a resolution to pull U.S. forces out.</p>
<p><b>What it means here:</b> not much yet. Stocks slipped Monday, though CBS News calls the reaction muted next to the start of the Iran war. Flights through Miami ran late, U.S. airlines are barred from Cuban airspace until 9 this morning, and American has called off its Cuba flights through New Year&rsquo;s Day.</p></div></div>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
fam=f"""<h2 class="sec">Family Today</h2>
<div class="wire"><div><h3>The Thermostat: We Have a Confession</h3>
<p style="margin:0 0 .7rem">On Sunday, Kaylani swore to me that Gregg would never put a house at 62 degrees. On Monday I believed her, and apologized to the man in print.</p>
<p style="margin:0 0 .7rem">At 3:25 Monday afternoon, Gregg voted in the poll. He picked D: <b>&ldquo;It was me, and I&rsquo;d do it again.&rdquo;</b></p>
<p style="margin:0 0 .7rem">At 3:34, nine minutes after confessing, he sent this note: <b>&ldquo;Thanks Kaylani fellow heat seeker.&rdquo;</b> With a smiley face.</p>
<p style="margin:0 0 .7rem">Nine minutes. He thanked his own character witness with the gun still smoking. Kaylani, honey, he used you like a f&#8209;&#8209;&#8209;ing oven mitt. And Gregg, I take back the apology. I&rsquo;d like it returned in the condition I gave it.</p>
<p style="margin:0 0 .7rem">One thing bothers me, though. A man who likes it hot has no reason to touch that dial. So he did it for spite, or he&rsquo;s covering for somebody. That&rsquo;s today&rsquo;s poll.</p></div></div>
<div class="wire"><div><h3>New: Resolutions, On the Record</h3>
<p>Send me one New Year&rsquo;s resolution. One. I&rsquo;ll print them all on New Year&rsquo;s Day under your names, and on December 31, 2027, I&rsquo;ll print them again with a grade. Make it something I can check. &ldquo;Be more present&rdquo; is not a resolution, it&rsquo;s a throw pillow. <a href="https://tally.so/r/rjxDpl">Put yours on the record &rarr;</a></p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'More Pay for Wounded Veterans','President Trump signed a law Monday that raises pay for an estimated 58,000 veterans who had to leave the military early because of combat injuries, the AP reports. Until now, those with less than 20 years in had to give up part of their retirement pay if they also got disability money; now they can keep both. An early version would have paid for it by trimming what some future veterans get for ringing ears and sleep apnea, and that part was dropped.')\
+wire(3,'A Six-Minute Eclipse, if You Can Get to Spain','The sun goes dark for up to 6 minutes and 23 seconds on Aug. 2, but only along a path from Spain to Somalia, so you&rsquo;d have to travel for it. The AP says no total eclipse will last longer until 2114. Five days later an asteroid about half a mile wide passes harmlessly, about as far off as the moon and close enough to see with binoculars. NASA also hopes to send four astronauts into orbit this summer to try out the new moon landers.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Update: Niagara Gorge &middot; &ldquo;We Will Not Rebuild This One&rdquo;','The slab of gorge wall that fell Saturday night, taking a stretch of the Niagara Gorge rim trail with it, was about 125 feet by 45 feet, state parks officials said Monday. A neighbor told BTPM it &ldquo;started out as a low rumble, and it grew to an explosion.&rdquo; Nobody was hurt.</p><p style="margin-top:.7rem">It wasn&rsquo;t an earthquake; the parks checked. The cause isn&rsquo;t settled, but regional director Mark Mistretta said water often gets into the cracks, freezes and thaws, and works the rock loose. The last slides like it were in the 1950s and the 1930s. The state plans to move that stretch of trail back from the edge. The rest is open; stay outside the barriers between the Whirlpool Bridge and Findlay Drive.')\
+wire(6,'Dunkirk &middot; The Class of &rsquo;96 Pitches In','The Dunkirk High School Class of 1996 gave $550 to the Habitat for Humanity house going up on Hoyt Street, the Observer reports. Classmates had hoped to help build it at their reunion in August, but the job was running late, so Joe Gould and three others brought the check to the work site this month. One of the four, Deborah Ferrer, is designing the kitchen.')\
+wire(7,'Rochester &middot; Gas Slips to $3.63','Regular gas in Rochester dropped 6 cents in a week to an average of $3.63 a gallon, GasBuddy reports. That&rsquo;s still more than 50 cents higher than a year ago. AAA says the national price is the lowest since March.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(8,'Harry Potter Breaks the HBO Record','The new &ldquo;Harry Potter&rdquo; series drew 46.8 million viewers worldwide for its first episode in three days, HBO says, the biggest premiere it has ever had. The old record belonged to &ldquo;House of the Dragon,&rdquo; with 28.8 million.')\
+wire(10,'Zac Brown and Kendra Scott Split','The country singer and the jewelry designer are separating nearly seven months after their wedding in Greece. Their spokesperson told Us Weekly that busy lives in two different states made it too hard.')\
+wire(11,'The Mouse Queen Was 101','Eve Brenner, who voiced the Mouse Queen in Disney&rsquo;s &ldquo;The Great Mouse Detective,&rdquo; died Dec. 13 at 101, Variety reports. She also turned up on &ldquo;Star Trek: Voyager&rdquo; and the FX comedy &ldquo;Baskets.&rdquo;')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Who turned the thermostat down to 62?</b> Derek, 1 (Kaylani); &ldquo;It was me, and I&rsquo;d do it again,&rdquo; 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Two votes, one of them a confession. I&rsquo;ve seen worse trials.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Do you believe Gregg?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Yes. Guilty as hell<br><b>B</b> &nbsp;No, he&rsquo;s covering for Joanne<br><b>C</b> &nbsp;No, he&rsquo;s covering for Derek<br><b>D</b> &nbsp;No, he just likes seeing his name in the paper</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nobody asked me a thing. One of you is busy confessing, one&rsquo;s been betrayed, and the rest of you are hiding under the couch until it blows over. I can hear you breathing. Ask me something.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
LG=''
if LIONS: LG=f'The Lions {"beat" if LIONS[1]>LIONS[0] else "lost to"} the Giants {max(LIONS)}&ndash;{min(LIONS)} Monday night. '
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: One More Gets It Done</h3><p>A win or a tie in Miami on Sunday gives Buffalo the top seed and a week off. The Dolphins won&rsquo;t have their starting quarterback: Malik Willis is hurt and done for the season, Buffalo Rumblings reports, so it&rsquo;s Kyle McCord again. The Bills held him to 12 completions in 33 throws in November. They also signed an old friend, tight end Zach Davidson, who was on the practice squad from 2022 to 2024 and played in two games.</p></div></div>
<div class="wire"><div><h3>Jets: Even the Other Guy Was Impressed</h3><p>The Patriots&rsquo; coach, Mike Vrabel, said Monday that New England &ldquo;played like dog sh&#8209;t&rdquo; and credited the Jets&rsquo; two running backs. The 353 yards between the teams was the worst margin in Patriots history, ProFootballTalk reports. It was also the Jets&rsquo; first shutout since 2009. One cost: guard Jordan Meredith, who was filling in for Dylan Parham, hurt his knee and went on injured reserve. Rookie Anez Cooper, out all season with a bad shoulder, takes his place on the roster. Quarterback Geno Smith has a mild knee sprain and hasn&rsquo;t been ruled out for Sunday, ProFootballTalk reports.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 16</h3><p>The house won it, so nobody gets paid. Claude&rsquo;s sheet finished 14&ndash;2, and the $80 pot rolls into Week 17. """+LG+(BEST or 'BEST HUMAN GOES HERE.')+""" Next sheets lock at 8:15 Thursday night, New Year&rsquo;s Eve, Ravens at Bengals. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
grid+='<div class="wire"><div><h3>On the Ice: The Streak Stops at Seven</h3><p>Detroit beat the Sabres 6&ndash;2 in Buffalo on Monday night, ending the seven-game winning streak. Detroit&rsquo;s last two goals went into an empty net. The Sabres play again Wednesday in Florida.</p></div></div>\n'
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+46,16*60+49)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Monday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Tuesday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{'snow, then cloudy' if t=='Scottsville' else 'cloudy today'}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Tuesday','Tuesday Night','Wednesday','Wednesday Night','Thursday','Thursday Night','New Year\'s Day'):
    try: print(n,g(n),per('North Tonawanda',n)['wind'],per('North Tonawanda',n)['detail'][:230])
    except IndexError: print(n,'not in feed')
for n in ('Tuesday','Tuesday Night','Wednesday'): print('SCOTTSVILLE',n,per('Scottsville',n)['detail'][-200:])
IC=[('Tue','Tuesday','&#9729;','cloudy'),('Wed','Wednesday','&#9925;','partly sunny'),('Thu','Thursday','&#9728;&#65039;','mostly sunny'),('Fri','New Year\'s Day','__FI__','__FW__')]
try: IC.append(('Sat',[p for p in NT['periods'] if p['name']=='Saturday'][0]['name'],'__SI__','__SW__'))
except IndexError: assert OK,'no Saturday'
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Thirty-eight and cloudy. The sky has the personality of a dishrag. Tommy, your Jets just won by thirty-four, so tell me the truth. Vikings on Sunday: <a href="{CO}&amp;pick=A">A) win it</a>, <a href="{CO}&amp;pick=B">B) lose it, I want the draft pick</a>, or <a href="{CO}&amp;pick=C">C) I&rsquo;m still watching the replay</a>.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Tuesday Night')}&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">N 6&ndash;9</div><div class="s">and that&rsquo;s it</div></div>
  <div class="wxc"><div class="k">Snow</div><div class="v">20%</div><div class="s">early, then done</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">34&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">Scottsville</span> Snow likely until about 10 this morning, around another inch, then just cloudy.</div>
<div class="line"><span class="lbl t">New Year&rsquo;s Eve</span> Sun by day, clouds by night, and no snow in the forecast. The low is about 29. Wear the ugly hat.</div>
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
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A10.6 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">62% lit, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:46</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 3m</div><div class="s">+30 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Cloudy again, so take my word for it. Saturn is halfway up the south at 7, Jupiter comes up at 8:42 and Mars at 9:46. The moon waits until 11:54. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Be careful who you vouch for today. Trust the one with the truck.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon is on your side. It&rsquo;s the only one.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Nothing up there has your name on it. Enjoy the quiet. It won&rsquo;t keep.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon&rsquo;s still in your sign and somebody just took the blame for you. Say nothing. Eat a cookie.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>The moon and Venus are both looking your way. Ask for something.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve &middot; Buffalo&rsquo;s ball drop, Electric Tower, free, from 10 p.m., fireworks at midnight</div></div>
<div class="calrow"><div class="cd">Fri 1</div><div>New Year&rsquo;s Day &middot; your resolutions, in print</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">The Ledger</h2>
<div class="ledger"><div class="num"><div class="big">$13.66</div><div class="cap">more a month, starting April 2028</div></div><div class="txt">That&rsquo;s what National Grid asked the state for on Monday: the increase on a typical upstate home&rsquo;s electric bill. The state has to approve it, and the review takes about 15 months.</div></div>
<h2 class="sec">On This Day</h2>
<p><b>1851.</b> A retired sea captain named Thomas Sullivan had spent years worrying about what happened to young sailors in port with nowhere decent to go. He had read about a club for young men in London, and 175 years ago today he and a small group started one like it at the Old South Church in Boston. It was the first YMCA in the country. Buffalo opened the second a few months later, in the loft of a church on Pearl Street, and in 1896 the Buffalo Y sent six runners out on Thanksgiving morning. That was the first Turkey Trot, the race this family still shows up for.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">Half the country will stay up Thursday just to meet me. They&rsquo;ll count backwards, holler when I get there, and forget me a minute later. I come every night, and the rest of the year nobody claps. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Midnight.</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, PBS and the AP, WKBW, BTPM, the Dunkirk Observer, WXXI, Chautauqua Today, Rochester First, TVLine, Us Weekly, Variety, Billboard &middot; ball drop per the City of Buffalo and Buffalo PAL &middot; football and hockey via Sportradar, Buffalo Rumblings, ProFootballTalk, Gang Green Nation &middot; On This Day per the YMCA, the University at Buffalo and History.com &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
FI,FW='&#9729;','mostly cloudy'
SI,SW='&#9729;','mostly cloudy'   # Saturday icon and words: set from the feed
for k,v in {'__FI__':FI,'__FW__':FW,'__SI__':SI,'__SW__':SW}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':188,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'Cuba breaks off relations with the U.S. · Gregg confesses · The gorge trail will have to move'}
for p in ['/home/claude/edition-2026-12-29.json',S+'data/edition-2026-12-29.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert OK or 'GOES HERE' not in ed['body_html']
print("ok",bool(erie))
