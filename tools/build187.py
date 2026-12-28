import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-27.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2026-12-28'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Monday':('Monday','Today'),'Monday Night':('Monday Night','Tonight'),'Friday':('Friday',"New Year's Day")}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'mon':(g('Monday'),41),'mon night':(g('Monday Night'),32),'tue':(g('Tuesday'),39),'wed':(g('Wednesday'),38),'thu':(g('Thursday'),41),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
# SUNDAY NIGHT FOOTBALL: set (Jacksonville, Dallas) from Sportradar. None = not final, preview only.
SNF=(30,24)
assert SNF or OK, 'set SNF, the Jaguars-Cowboys final'
CLINCH=bool(SNF and SNF[0]<SNF[1])
PLATE=S+'2026/12/28/plate.jpg'  # was spool/backup/plate187.jpg, removed after the build
CAP='Christmas, candles, and a plate of cookies that didn&rsquo;t stand a chance. Sent in by Kaylani'
pre=R(pre,'No. 186','No. 187')
pre=R(pre,'Sunday &middot; December 27 &middot; 2026','Monday &middot; December 28 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Monday")}&deg;</div><div class="k">Gray, Breezy</div>',pre,count=1)
pre=R(pre,'<div class="v">4:47</div>','<div class="v">4:48</div>')
pre=R(pre,'<div class="v">5</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">4</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="Lake Erie seen from a satellite, green and tan swirls in the water, snow on the land around it"','alt="Family around a table with a red Christmas cloth, a lit green candle and a tray of cookies"')
pre=R(pre,'The Cover</div>','Plate I &middot; The Family Album</div>')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
# (town, printed Sunday, forecast now) -- "now" from storm.json grids, Mon 6 a.m. to Wed noon; recheck at 5:35
SNOW=[('North Tonawanda','5"','under 1"'),('Buffalo','5"','under 1"'),('Orchard Park','7"','about 1"'),('Dunkirk','5"','almost none'),('Scottsville','3"','about 2"')]
th=f'style="{AR}font-size:.6rem;color:#4c5661;text-align:right;padding:.25rem 0"'
stab=f'<table class="snowback" style="width:100%;border-collapse:collapse;margin:.6rem 0 .3rem"><tr><th {th.replace("text-align:right","text-align:left")}>Snow through Wednesday morning</th><th {th}>Yesterday</th><th {th}>Now</th></tr>'+''.join(f'<tr><td style="{AR}font-size:.76rem;padding:.42rem 0;border-top:1px solid #c5ccd3">{t}</td><td style="text-align:right;padding:.42rem .3rem;border-top:1px solid #c5ccd3;color:#4c5661;text-decoration:line-through">{a}</td><td style="text-align:right;font-weight:700;white-space:nowrap;padding:.42rem 0;border-top:1px solid #c5ccd3;color:#8f1d2c">{b}</td></tr>' for t,a,b in SNOW)+'</table><div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.7rem">National Weather Service forecasts, Monday through Wednesday morning, as of __ASOF__.</div>'
ASOF='early today'   # 5:35: 'early today'
stab=stab.replace('__ASOF__',ASOF)
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>The U.S. Strikes Cuba</h3>
<p>American fighter jets struck a naval site in Havana&rsquo;s harbor at about 2 this morning. President Trump said the target was a place where Cuba builds and tests attack drones that could threaten the United States, and that the strike was &ldquo;completely successful.&rdquo;</p>
<p><b>What was hit:</b> four warehouses that held Cuban military drones, U.S. officials told CBS News. Two of them said no more strikes are planned. Trump told the New York Times no ground troops were involved. Defense Secretary Pete Hegseth said any retaliation would meet &ldquo;overwhelming force.&rdquo;</p>
<p><b>What Cuba says:</b> its communications ministry called the strike a violation of international law and demanded respect for the country&rsquo;s sovereignty. We found no word yet on anyone hurt or killed.</p>
<p><b>What isn&rsquo;t settled:</b> the AP reports it isn&rsquo;t clear Cuba has the drone and missile program the president described. Hegseth says the U.S. knows Cuba has been &ldquo;covertly procuring, assembling, storing, and testing&rdquo; attack drones. No authorization was sought from Congress, said Sen. Mike Lee, a Utah Republican, who wants to be briefed on why the strike was necessary. Leading Democrats spent the weekend warning against one. The AP calls it the most direct clash between the two countries since the Bay of Pigs invasion in 1961.</p>
<p><b>If you&rsquo;re flying:</b> U.S. airlines are barred from Cuban airspace until this afternoon.</p></div></div>
"""
snowback="""<div class="touch-head" style="margin-top:1.1rem">Never mind about Tuesday</div>
<p>Remember that snow I told you not to do anything about? Good. You didn&rsquo;t, and now most of the damn stuff is gone. The air over Lake Erie stays too warm to make lake snow, and the storm&rsquo;s own snow stays mostly east of us.</p>
"""+stab+"""
<p><b>Scottsville, stay awake.</b> Rain is likely today, then rain and snow tonight, with 1 to 3 inches possible by morning and more snow Tuesday. Livingston County, just south of you, goes under a winter weather advisory at 4 this afternoon, until 7 a.m. Wednesday, and the forecasters say tonight could turn snowier than this at low elevations. I&rsquo;ve been burned once this week, so I&rsquo;m not carving a damn thing in stone.</p>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
fam=f"""<h2 class="sec">Family Today</h2>
<div style="display:flex;gap:.6rem;margin:.5rem 0 .4rem"><img src="/assets/family/2026-12-28-1.jpg" alt="A boy in racing pajamas holding a remote control behind a big green monster truck with teeth" style="flex:1;min-width:0;width:50%;height:auto;display:block;border-radius:3px"><img src="/assets/family/2026-12-28-2.jpg" alt="A lit Christmas tree by a snowy window, a boy lying on the couch beside it" style="flex:1;min-width:0;width:50%;height:auto;display:block;border-radius:3px"></div>
<div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.6rem">Christmas at Kaylani&rsquo;s: the truck, the tree and the couch. Photos sent in by Kaylani.</div>
<p>On Christmas I asked Kaylani what Luka went for first. She hasn&rsquo;t said, but she did send a picture of him at the controls of a green monster truck with a full set of teeth, about the size of a dog. I&rsquo;m calling it: the truck.</p>
<p>And on the right, a man on a couch, staring down the tree, with a present the size of a dishwasher still sitting there in its bow. That&rsquo;s discipline. I wouldn&rsquo;t have lasted ten seconds.</p>
<p>That&rsquo;s one family&rsquo;s Christmas. I know the rest of you own phones. <a href="https://tally.so/r/rjxDpl">Send me yours</a>.</p>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'Update: The Nor&rsquo;easter Arrives','New Jersey has been under a state of emergency since midnight, and its governor calls flooding the biggest concern because the ground is still soaked from Christmas Eve, CBS News reports. Hundreds of flights in and out of the Mid-Atlantic and Northeast were already canceled by Sunday night. Parts of the Catskills and Adirondacks could get up to 16 inches of snow, and the storm lasts through Tuesday.')\
+wire(2,'Update: They Got It Loose With Vise Grips','Two astronauts spent six hours outside the International Space Station on Sunday swapping out a broken cooling pump, and got a stuck ammonia line loose with vise grips and a small wrench, CBS News reports. The old pump weighed 780 pounds. The new one is in place, and a spacewalk Tuesday is meant to hook up its lines and get the cooling running again.')\
+wire(3,'Update: Trump Won&rsquo;t Sign the Chip Bill','President Trump said Sunday he won&rsquo;t sign the bill Congress passed unanimously to limit sales of chip-making equipment to China and other rivals, the BBC reports, but he&rsquo;ll let it become law on Jan. 1 without his signature. Days ago he said he would sign it. He called it &ldquo;not necessary&rdquo; and said it would do &ldquo;serious damage&rdquo; to relations with China; lawmakers say it protects national security.')\
+wire(4,'Serbia&rsquo;s Students Claim the Presidency','The student movement that pushed out Serbia&rsquo;s longtime leader, Aleksandar Vu&#269;i&#263;, says its candidate for president, Radomir Sai&#269;i&#263;, won Sunday with more than 80 percent of the vote, the BBC reports. An independent count put it at about 84 percent. Only about a third of voters turned out.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Niagara Gorge &middot; A Piece of the Trail Is Gone','A rockslide Saturday night took out a section of the upper Niagara Gorge rim trail near the Whirlpool Rapids, the Niagara Gazette reports. State parks officials are watching the area after a large piece of the gorge wall came down, so if a walk there was on the holiday list, pick another one.')\
+wire(7,'Rochester &middot; Lux Lounge Is Back','Lux Lounge in the South Wedge has reopened nearly six months after an arson fire, Rochester First reports. Owner Karrie Laughton said getting the doors open again was a long and intensive process.')\
+wire(7,'Chautauqua Lake &middot; The Bridge Will Take Longer','Repairing the Veterans Memorial Bridge across Chautauqua Lake was supposed to take three years and will now take about five, an Observer editorial says, because engineers found more damaged steel once the old deck came off. The $78 million price is going up too, and the work runs toward 2028.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(8,'Update: Bing Crosby Has the No. 1 Album in America','&ldquo;Ultimate Christmas&rdquo; put Bing Crosby on top of the Billboard 200 for the first time since January 1958, nearly 69 years ago. Billboard says that&rsquo;s the longest gap between No. 1 albums on record. He died in 1977.')\
+wire(9,'Emma Watson, Master of Arts','Hermione finished the homework: Emma Watson has graduated from Oxford with a master&rsquo;s in creative writing, Deadline reports, and started an online poetry newsletter to go with it.')\
+wire(10,'Livvy Dunne and Paul Skenes Are Engaged','The former LSU gymnast and the Pittsburgh Pirates&rsquo; star pitcher announced it Sunday after three years together, E! News reports. He got down on one knee on a New York City rooftop full of Christmas trees.')\
+wire(11,'Travis Kelce Used a Finger','The Chiefs tight end appeared to give San Francisco&rsquo;s Nick Bosa the middle one Sunday, E! News reports, in a scuffle after another 49er knocked Kelce out of the air. A first offense for unsportsmanlike conduct runs $14,926, according to The Athletic.')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>New Year&rsquo;s Eve, when are you really going to bed?</b> Ten seconds after the ball drops, 2 (Kaylani, Tommy); before 10 and not sorry, 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Gregg&rsquo;s in bed before 10. Kaylani and Tommy get ten seconds of 2027 and then lights out. Hell of a party. I&rsquo;ll bring the blankets.</p>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>The snow bet prize:</b> Kaylani takes bragging rights until spring.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Granted. Ariel, you won too, and I&rsquo;m still waiting to hear what you want for it.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Who turned the thermostat down to 62?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Derek<br><b>B</b> &nbsp;Gregg, and he&rsquo;s a hell of an actor<br><b>C</b> &nbsp;Joanne, and she&rsquo;s framing the rest of us<br><b>D</b> &nbsp;It was me, and I&rsquo;d do it again</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani writes:</b> &ldquo;Good guess on the thermostat but Gregg would never put it down to 62 degrees me and him have the same threshold for cold and we like it warm. My guess is Derek.&rdquo;</p>
<p><b>Margo:</b> Sixty-two? Nobody told me it was sixty-two. That&rsquo;s not a thermostat setting, that&rsquo;s a root cellar. You hang a ham at sixty-two.</p>
<p>All right. Gregg, I accused you in print, and I take it back. The man spent a career making steam. He&rsquo;d no more set a house to 62 than I&rsquo;d drink decaf. I&rsquo;m a big enough woman to say so, once, and don&rsquo;t frame it.</p>
<p>Derek, though. That&rsquo;s good, Kaylani. That&rsquo;s f&#8209;&#8209;&#8209;ing detective work. He doesn&rsquo;t read this paper, so he can&rsquo;t defend himself, which makes him the perfect suspect. It goes to the family today. Vote up above. I&rsquo;ll read the verdict tomorrow.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
seeds=[(1,'Bills','13&ndash;2','DIV CHAMPS',True,13),(2,'Broncos','11&ndash;4','DIV LEADER',False,11),(3,'Jaguars','10&ndash;4','DIV CHAMPS',False,10),(4,'Bengals','10&ndash;5','DIV LEADER',False,10),(5,'Chiefs','10&ndash;5','WILD CARD',False,10),(6,'Steelers','8&ndash;6&ndash;1','WILD CARD',False,8),(7,'Patriots','8&ndash;7','WILD CARD',False,8)]
if SNF: seeds[2]=(3,'Jaguars','10&ndash;5' if CLINCH else '11&ndash;4','DIV CHAMPS',False,10 if CLINCH else 11)   # recheck the 2/3 order in Sportradar standings
rows=[]
for i,(n,t,r,tag,us,w_) in enumerate(seeds):
    y_=8+i*24; c='#8f1d2c' if us else '#1c2128'
    rows.append(f'<rect x="0" y="{y_}" width="340" height="24" fill="#8f1d2c" opacity="{.09 if us else 0}"/><text x="10" y="{y_+16}" font-family="Archivo,Arial,sans-serif" font-size="12" font-weight="800" fill="#5b87a8">{n}</text><text x="30" y="{y_+16}" font-family="Lora,Georgia,serif" font-size="13" font-weight="{700 if us else 400}" fill="{c}">{t}</text><text x="104" y="{y_+16}" font-family="Archivo,Arial,sans-serif" font-size="8" fill="#1f4d3a" letter-spacing=".6">{tag}</text><rect x="172" y="{y_+7}" width="{w_*8.6:.1f}" height="11" rx="2" fill="{c}" opacity="{.85 if us else .35}"/><text x="334" y="{y_+16}" text-anchor="end" font-family="Archivo,Arial,sans-serif" font-size="12" font-weight="700" fill="{c}">{r}</text>')
svg='<svg viewBox="0 0 340 180" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AFC playoff seeds through Sunday: Bills first at 13-2" style="display:block;width:100%;height:auto;margin:.4rem 0 .2rem">'+''.join(rows)+'</svg>'
SEED=(f'<b>The Bills have the top seed.</b> Dallas beat Jacksonville {SNF[1]}&ndash;{SNF[0]} Sunday night, so Buffalo gets a week off and home games in the AFC playoffs, for the first time since the 1993 season.' if CLINCH else
      f'Jacksonville beat Dallas {SNF[0]}&ndash;{SNF[1]} Sunday night, so the top seed waits. One Bills win, or one more Jaguars loss, locks it up, and the Jaguars play first, Saturday against Washington. Buffalo hasn&rsquo;t had the No. 1 seed since the 1993 season.' if SNF else 'JAGUARS-COWBOYS RESULT GOES HERE.')
grid="""<h2 class="sec">The Gridiron &middot; Monday Morning Quarterback</h2>
<div class="wire"><div><h3>Jets 34, Patriots 0</h3><p>That is not a typo. The Jets outgained New England 450 yards to 97, held the ball for 42 of the 60 minutes, and gave up five first downs all day. <b>Got right:</b> everything, and with the backup: rookie Cade Klubnik came in when Geno Smith hurt his knee in the first quarter and threw for 260 yards and two touchdowns, and Braelon Allen ran for 105. <b>Fix:</b> Breece Hall lost a fumble near the goal line. The Jets think Smith has a ligament injury in the knee, ProFootballTalk reports. That&rsquo;s four wins in five games, and the Vikings visit Sunday at 1:00.</p></div></div>
<div class="wire"><div><h3>Bills 24, Broncos 20</h3><p>You know how it ended. <b>Got right:</b> Josh Allen when it counted, 26 for 39 with three touchdowns and no interceptions, and third downs, 8 for 13. <b>Fix:</b> two lost fumbles, a missed field goal, and kick coverage; Denver averaged 31 yards a kickoff return. Next: at Miami (1&ndash;14) Sunday at 1:00.</p></div></div>
<div class="wire"><div><h3>The AFC East &middot; and the picture</h3><table class="standings"><tr><td>Bills</td><td>13&ndash;2</td></tr><tr><td>Patriots</td><td>8&ndash;7</td></tr><tr><td>Jets</td><td>6&ndash;9</td></tr><tr><td>Dolphins</td><td>1&ndash;14</td></tr></table>
<p>"""+SEED+"""</p>
<div class="line"><span class="lbl t">AFC playoff seeds, through Sunday</span></div>"""+svg+"""<p style="font-size:.8rem;font-style:italic;color:var(--soft,#4c5661);margin:.1rem 0 .5rem">Seeds and records per Sportradar standings.</p>
<p><b>Around the league:</b> the Chiefs beat the 49ers 20&ndash;9, and San Francisco still leads the NFC at 13&ndash;2. <b>The AI Editor&rsquo;s scorecard:</b> in September this paper picked the Jets to finish 6&ndash;11. They have their six, so that one is perfect as long as they never win again, and I refuse to root for it. The Bills pick, 11&ndash;6, is busted, the good way. My Super Bowl champion was Baltimore. The Ravens are 5&ndash;9&ndash;1 and eliminated. Moving on.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+45,16*60+48)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Sunday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Monday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">cloudy today<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Monday','Monday Night','Tuesday','Tuesday Night','Wednesday','Thursday','Friday'):
    try: print(n,g(n),per('North Tonawanda',n)['wind'],per('North Tonawanda',n)['detail'][:230])
    except IndexError: print(n,'not in feed')
for n in ('Monday','Monday Night','Tuesday','Tuesday Night'): print('SCOTTSVILLE',n,per('Scottsville',n)['detail'][-200:])
IC=[('Mon','Monday','&#9729;','cloudy'),('Tue','Tuesday','&#127784;','flurries?'),('Wed','Wednesday','&#9925;','partly sunny'),('Thu','Thursday','&#9728;&#65039;','mostly sunny'),('Fri','Friday','__FI__','__FW__')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Forty-one and gray, with a northeast wind that&rsquo;s got no business being here and knows it. Garret, it&rsquo;s your paper, so you tell me. What do you want out of me in 2027? <a href="{CO}&amp;pick=A">A) more weather</a>, <a href="{CO}&amp;pick=B">B) more insults</a>, or <a href="{CO}&amp;pick=C">C) insulting weather</a>.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Monday Night')}&deg;</div><div class="s">rain or snow?</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">NE 9&ndash;14</div><div class="s">gusts to 24</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Gray</div><div class="s">dry all day</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">34&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
"""+snowback+f"""<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">Outdoors</span> Thursday, New Year&rsquo;s Eve: mostly sunny and 41.</div>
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
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A20.2 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">72% lit, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:45</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 2m</div><div class="s">+30 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Cloudy again. The moon rises at 10:44. Before it, if a hole opens up, Saturn is halfway up the south at 7, Jupiter is up at 8:46 and Mars at 9:49. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>Nothing in the sky for you today. You have a truck with teeth. You&rsquo;ll manage.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Your name has been cleared. Don&rsquo;t let it go to your head.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A quiet Monday. Finish the cookies before somebody makes a rule about it.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon&rsquo;s in your sign, right next to Mars. One of you is hot. One of you is cold. Work it out.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Take the good blanket. You&rsquo;ve earned a Monday.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>CBS runs a tribute to Clint Eastwood</div></div>
<div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve</div></div>
<div class="calrow"><div class="cd">Fri 1</div><div>New Year&rsquo;s Day</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1895.</b> Two brothers, Louis and Auguste Lumi&egrave;re, charged people money to watch moving pictures at the Grand Caf&eacute; in Paris, and the movies were in business. The show was ten short films, none longer than 40 seconds, and the most famous one was just workers walking out of the family factory. The camera that shot them was also the projector. A hundred and thirty-one years later we sit through three hours of &ldquo;Avengers&rdquo; and call it an afternoon.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">You&rsquo;ll make me Thursday night, break me by Sunday, and never once have to sweep me up. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A New Year&rsquo;s resolution.</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, CBS News, PBS and the AP, the Niagara Gazette, the Dunkirk Observer, Rochester First, TVLine, Billboard, Deadline, E! News &middot; football via Sportradar, ProFootballTalk, Gang Green Nation, WIVB &middot; On This Day per History.com and AFP &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
FI,FW='&#9729;','mostly cloudy'   # Friday icon and words: set from the feed
for k,v in {'__FI__':FI,'__FW__':FW}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':187,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'The U.S. strikes Cuba · The Tuesday snow mostly goes away · Kaylani’s Christmas pictures'}
for p in ['/home/claude/edition-2026-12-28.json',S+'data/edition-2026-12-28.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert OK or 'GOES HERE' not in ed['body_html']
print('ok',bool(erie))
