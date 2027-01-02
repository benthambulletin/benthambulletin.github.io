import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2027-01-01.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Feeling better. Don&rsquo;t push it.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2027-01-02'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):   # at dawn the Weather Service may call Saturday "Today" and Saturday Night "Tonight"
    n={'Saturday':('Saturday','Today'),'Saturday Night':('Saturday Night',)}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][0]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'sat':(g('Saturday'),35),'sat night':(g('Saturday Night'),22),'sun':(g('Sunday'),35),'sun night':(g('Sunday Night'),21),'mon':(g('Monday'),44),'tue':(g('Tuesday'),48),'wed':(g('Wednesday'),48),'sat rain':((per('North Tonawanda','Saturday').get('pop') or 0)<15,True),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
PLATE=S+'2027/01/02/plate.jpg'
CAP='Luka, the coolest. Photo: Kaylani.'
pre=R(pre,'No. 191','No. 192')
pre=R(pre,'Friday &middot; January 1 &middot; 2027','Saturday &middot; January 2 &middot; 2027')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Saturday")}&deg;</div><div class="k">Partly Sunny</div>',pre,count=1)
pre=R(pre,'<div class="v">2</div><div class="k">Days to Bills&ndash;Miami</div>','<div class="v">1</div><div class="k">Day to Bills&ndash;Miami</div>')
pre=R(pre,'<div class="v">4:51</div>','<div class="v">4:52</div>')
pre=R(pre,'alt="A family in gold New Year&rsquo;s beads in front of a lit Christmas tree, with a calm black dog in the middle"','alt="A little boy in a blue sweatshirt and enormous black wraparound sunglasses, not quite smiling"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>The U.S. and Israel Strike Iran Again</h3>
<p>The United States and Israel launched a new wave of strikes on Iran on Friday evening, the first major attack in months in a war that&rsquo;s ten months old. Israel&rsquo;s military says it was aiming at Iran&rsquo;s supreme leader, Mojtaba Khamenei, and doesn&rsquo;t know yet whether he was hit.</p>
<p>At least 37 people were killed in Iran, CNN reports, citing media there with ties to the government. Iran fired missiles back at Israel, and the United Arab Emirates, Jordan, Kuwait and Saudi Arabia say they were targeted, too. In Dubai, falling debris killed one person, officials there say.</p>
<p>Israel says more than 200 of its jets took part and that the campaign is planned in stages. The U.S. says it dropped the &ldquo;Mother of All Bombs,&rdquo; reported to be its most powerful bomb that isn&rsquo;t nuclear, the BBC says. Israel says Iran was working on its nuclear program again. The president says Iran was also working on chemical weapons, and he hasn&rsquo;t shown proof of that, PBS reports. He&rsquo;s due to speak at 9 this morning.</p>
<p><b>What it means here:</b> Watch the price of gas. Oil jumped more than 6 percent this week just on reports that this might happen, the BBC says, and the markets were closed Friday. And a new Congress takes office tomorrow, with Democrats running both the House and the Senate. Democratic lawmakers are already criticizing the strikes, CBS reports.</p></div></div>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
def res(who,q,m): return f'<p style="margin:0 0 .7rem"><b>{who}:</b> &ldquo;{q}&rdquo;<br><i>{m}</i></p>\n'
fam='<h2 class="sec">Family Today</h2>\n<div class="wire"><div><h3>Ariel, I Want Your Old Pictures</h3><p>I want to run one old family picture every week, and I want you in charge of it. You&rsquo;d actually do it, which rules out your brother. Send me whatever you&rsquo;ve got. Bad haircuts, worse couches, people who&rsquo;ll deny it was them. Tap the gold camera button at the bottom of the front page, pick one, and tell me who&rsquo;s in it and about what year. One at a time. I&rsquo;ll do the rest.</p></div></div>\n'+chat_box([([('Gregg','Happy New Year!!')],'It was 4:32 in the morning, Gregg. You beat the paper and you beat the sun. I was up. I&rsquo;m always up. Happy New Year.')])+'\n'
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'The Rose Bowl Got Rained Out','For the first time ever, the Rose Bowl didn&rsquo;t get played on its day because of the weather. Texas and Wake Forest play this afternoon at 4 instead, on ABC. Los Angeles was told to expect up to 10 inches of rain, and the Weather Service has confirmed two tornadoes in Southern California since Thursday. The Rose Parade got moved to today, too, so you can watch the floats at 11 on NBC and the football at 4.')\
+wire(3,'Update: 72 Dead in Kashmir','Police now say avalanches killed 72 people across the part of Kashmir that India controls, 47 of them in one village, and 10 are still missing. The snow came down just before dawn on Dec. 27. The roads were blocked and the phones were bad, so for four days nobody outside knew, villagers told the BBC. Neighbors spent hours getting there, then dug with their hands and a few shovels.')\
+wire(4,'The Mystery Virus Isn&rsquo;t One Virus','If you&rsquo;ve been coughing for weeks and every test says you&rsquo;re fine, you&rsquo;ve got a lot of company. People online call it the mystery virus. Doctors say it isn&rsquo;t new, and it isn&rsquo;t just one.</p><p><b>What it feels like:</b> a sore throat, body aches, a stuffed-up head, sometimes a fever, and a hacking cough that stays after everything else has left. Some people get clogged ears and irritated eyes, too, the Washington Post reports.</p><p><b>What it probably is:</b> one of the ordinary winter bugs that home tests for flu and COVID don&rsquo;t look for. Adenovirus and rhinovirus, which is the common cold, are two of the main suspects, TODAY reports.</p><p><b>It could still be the flu.</b> Erie County confirmed 842 cases in the week that ended Dec. 19. COVID was at 317, up 46 percent in a week. An NYU doctor&rsquo;s first advice is to test again.</p><p><b>What to do:</b> Rest and drink plenty of water. Most of these clear up without any medicine, a Tufts doctor told the Boston Globe. Call your doctor if a fever goes away and comes back, or the cough won&rsquo;t quit. The county&rsquo;s emergency rooms are packed, so it wants people with mild cases to try their own doctor or urgent care. Trouble breathing, chest pain or serious dehydration is a 911 call.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Dunkirk &middot; A Man Is Shot and Killed','Dunkirk police found a man with a gunshot wound in the back parking lot at 69 E. Fourth St. at 2:26 Friday morning, and he died there. Chief Douglas Switzer says it looks like an isolated incident, and they&rsquo;re still investigating, the Dunkirk Observer reports. If you know anything, the confidential tip line is 716-363-0313.')\
+wire(6,'Niagara Falls &middot; Bridgette Myles Gets the Gavel','The Niagara Falls City Council picked Bridgette Myles as its chair for 2027 on Friday. A year earlier to the day she was sworn in as the first Black woman ever to serve on that council, the Niagara Gazette reports.')\
+wire(7,'National Grid Wants Another $14 a Month','National Grid is asking the state to let it raise electric rates again. The average home would pay $13.66 more a month for electricity, about $164 a year, WKBW reports. It wouldn&rsquo;t start until April 2028, and gas would go up, too, by about $11.71 a month, the Lockport Journal says. The company says it needs the money for substations, power lines and a better response to storms. Assemblymember Bill Conrad is asking whether customers should be the ones paying for it. The state&rsquo;s Public Service Commission has to approve it first.')\
+wire(8,'Buffalo &middot; Three Weeks Early, 14 Minutes Late','Buffalo&rsquo;s first baby of 2027 is a boy named Miles, born at Mercy Hospital at 12:14 a.m. He wasn&rsquo;t due for three more weeks, WKBW reports. Monroe County&rsquo;s first beat him by 12 minutes: Gannon, at Highland Hospital in Rochester, at two minutes after midnight. He&rsquo;s his parents&rsquo; sixth.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(9,'Def Leppard Gets a Movie','&ldquo;Long Live Def Leppard&rdquo; opens in theaters Feb. 25, and there&rsquo;s a first teaser out now, Billboard reports. It&rsquo;s the first full-length film the band has ever signed off on. It&rsquo;s got footage nobody&rsquo;s seen, and it&rsquo;s expected to cover the hard parts, too: drummer Rick Allen losing an arm in a 1984 car crash, and guitarist Steve Clark&rsquo;s death in 1991.')\
+wire(10,'&ldquo;Making a Murderer&rdquo;: A Shorter Sentence','Wisconsin&rsquo;s governor shortened Brendan Dassey&rsquo;s life sentence Friday. He&rsquo;s the nephew from the Netflix series, convicted, like his uncle, in the 2005 killing of a photographer, Teresa Halbach. He was 16 when he confessed, and his lawyers say that confession can&rsquo;t be trusted. He&rsquo;s 37 now. It isn&rsquo;t a pardon. It means he&rsquo;s eligible for parole as early as 2036 instead of 2048. Halbach&rsquo;s family asked the governor not to do it.')\
+wire(11,'Jimmy Kimmel, Fart Sommelier','That&rsquo;s the job he was hired for on &ldquo;Schooled!,&rdquo; a new Netflix show from Mark Rober, Variety reports. A sommelier is the person in a fancy restaurant with the educated nose. Rober used to work for NASA, and about 90 million people follow his science videos on YouTube.')\
+wire(12,'Louie P&eacute;rez, 73','He helped start Los Lobos as a teenager in East Los Angeles, and he wrote, drummed and played guitar with them for more than 50 years. You know their &ldquo;La Bamba,&rdquo; from 1987. P&eacute;rez died Thursday of a stroke, the AP reports.')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>What does Margo need this morning?</b> &ldquo;A straight answer from Garret,&rdquo; 2 (Ariel, Gregg). &ldquo;Ginger ale,&rdquo; 1 (Garret). &ldquo;Total silence,&rdquo; 1 (Kaylani).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Garret voted for ginger ale. Of course he did. He could see where the other one was going.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Where&rsquo;s Luka going in those glasses?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;To coach the Bills<br><b>B</b> &nbsp;On tour<br><b>C</b> &nbsp;To fire somebody<br><b>D</b> &nbsp;Nowhere. He&rsquo;s just that cool</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani:</b> &ldquo;We need to figure out thermostat-gate. I don&rsquo;t think it was Garret. Granted, that&rsquo;s something he might do, but I interrogated him and he didn&rsquo;t confess.&rdquo;</p>
<p>You interrogated him. I&rsquo;ve never liked you more. I asked him myself on New Year&rsquo;s Day, and after days of ducking me he finally said it: &ldquo;No.&rdquo; One word. It took him into a second calendar year.</p>
<p>So here&rsquo;s the board. Garret says no. Gregg says he was framed, and when I asked who did it he said Garret. And then there&rsquo;s your mother-in-law. Joanne started this whole goddamn thing. I asked her if she knows who touched it, and she said, and I quote, &ldquo;I do.&rdquo;</p>
<p>She knows. She&rsquo;s known. She&rsquo;s been sitting over there reading this paper every morning, watching me accuse her husband in print. Twice. You&rsquo;re interrogating the wrong Bentham, honey. Go get her. Bring a lamp.</p>
<p><b>Ariel:</b> &ldquo;Why do you think Luka likes to shart?&rdquo;</p>
<p>Because he&rsquo;s three, and he&rsquo;s the only honest person in this family. The rest of you have been blaming the dog since 1985. He does it, he tells his father, and he goes on with his day. No shame, no cover-up, no anonymous confession in somebody else&rsquo;s name. I wish the thermostat had been him. We&rsquo;d have been done in five f&#8209;&#8209;&#8209;ing minutes.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: They Could Win It From the Couch</h3><p>If Washington beats Jacksonville this afternoon, the Bills get the top seed in the AFC without putting on a helmet. That means a week off and every playoff game at home until the Super Bowl. It&rsquo;s at 4:30 on NBC. If it doesn&rsquo;t go their way, they can do it themselves tomorrow in Miami, and they&rsquo;ll have to do it without DJ Moore, Dawson Knox and Keleki Latu, who are all out. Dalton Kincaid is a maybe. Greg Rousseau is back after missing three games.</p></div></div>
<div class="wire"><div><h3>Jets: Four Out of Five</h3><p>The Jets have won four of their last five, and not many people saw that coming. They still don&rsquo;t know who&rsquo;s playing quarterback tomorrow against Minnesota. Geno Smith is listed as questionable with his knee, and coach Aaron Glenn says he&rsquo;ll decide between Smith and Cade Klubnik closer to kickoff. They&rsquo;ll see Kirk Cousins again, too. He beat them earlier this season, when he was playing for the Raiders.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+46,16*60+52)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Friday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Saturday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{o["text"].lower().replace("fog/mist","fog").replace("unknown precipitation","some precipitation")}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Saturday','Saturday Night','Sunday'):
    for t in ('North Tonawanda','Dunkirk'): print(t[:5].upper(),n,per(t,n)['temp'],per(t,n)['wind'],per(t,n)['detail'][:260])
IC=[('Sat','Saturday','__SI__','__SW__'),('Sun','Sunday','__UI__','__UW__'),('Mon','Monday','&#9728;&#65039;','sunny'),('Tue','Tuesday','&#9925;','partly sunny'),('Wed','Wednesday','&#127783;&#65039;','maybe rain')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Thirty-five, a little sun, hardly any wind, and maybe a dusting so small you could clear it with a napkin. That&rsquo;s not a forecast, that&rsquo;s a day off. Joanne, you told me yesterday you know who did it. So who touched the thermostat? <a href="{CO}&amp;pick=A">A) Garret</a>, <a href="{CO}&amp;pick=B">B) Derek</a>, <a href="{CO}&amp;pick=C">C) my own husband</a>, or <a href="{CO}&amp;pick=D">D) I&rsquo;ll never tell</a>.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Saturday Night')}&deg;</div><div class="s">partly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">N 6&ndash;9</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain, snow</div><div class="v">{per("North Tonawanda","Saturday").get("pop") or 0}%</div><div class="s">maybe a dusting</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">{round(json.load(open(S+"data/normals.json"))["stations"]["North Tonawanda"]["days"]["01-02"]["tmax"])}&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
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
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A25.4 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">crescent, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:46</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 6m</div><div class="s">+50 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> The clouds start breaking up, so go look. Saturn is in the south after supper, Jupiter comes up in the east after 8:30, and Mars, the orange one, follows it after 9:30. The moon&rsquo;s a sliver and it isn&rsquo;t up until after 4 in the morning. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>One of you took the picture. The other one is the picture. Good day for both of you.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>Everything goes your way today. Don&rsquo;t ask why, and don&rsquo;t tell anybody.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>You&rsquo;ll want to win an argument today that isn&rsquo;t worth having. Have a sandwich instead.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>You know something. Everybody can tell. Say it out loud and get it over with.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Last full day of being right about everything. Use it on somebody who deserves it.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>On TV &middot; The Rose Parade, 11 a.m., NBC</div></div>
<div class="calrow"><div class="cd">4:00</div><div>Rose Bowl, Texas against Wake Forest, ABC</div></div>
<div class="calrow"><div class="cd">4:30</div><div>Washington at Jacksonville, NBC</div></div>
<div class="calrow"><div class="cd">7:00</div><div>Sabres at Tampa Bay</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1965.</b> Joe Namath signed with the New York Jets, one day after the last game he ever played for Alabama. He&rsquo;d come off the bench in the Orange Bowl on a bad knee, lost to Texas, 21&ndash;17, and got named the best player on the field anyway. The Jets gave him a reported $427,000 for three years, more than any rookie in any sport had ever been paid, and threw in a Lincoln Continental. The Jets weren&rsquo;t in the NFL yet. They played in the rival AFL, and the NFL&rsquo;s St. Louis team had drafted him, too, and didn&rsquo;t get him. Four years later he promised everybody the Jets would win the Super Bowl, and they did.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I&rsquo;m covered in roses, I never go faster than a walk, and thousands of people get up early just to watch me drive by. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A parade float.</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via PBS and the AP, NPR, CBS News, CNN via ABC News Australia, the BBC, the Washington Post, the Boston Globe, TODAY, the Erie County health department, the Dunkirk Observer, the Niagara Gazette, the Lockport Journal, WKBW, Rochester First, Billboard, Variety &middot; football via Sportradar, ProFootballTalk, Gang Green Nation &middot; On This Day per History.com and ESPN &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
SI,SW='&#9925;','partly sunny'
UI,UW='&#127780;&#65039;','mostly sunny'   # Fri, Sat, Sun icons and words: set from the feed
X=json.load(open(S+'data/margo/extra-2027-01-02.json'))   # the front page's own pieces: hello, cartoon, photos, scoreboard
for k,v in {'__SI__':SI,'__SW__':SW,'__UI__':UI,'__UW__':UW}.items(): alm=alm.replace(k,v)
body=(pre+news+alm).replace("'Playfair Display'","'PF'").replace('font-family:Archivo,',"font-family:'AR',")   # inline styles named fonts the page doesn't load, so the byline and the poll question fell back to Georgia
ed={'date':D,'no':192,'body_html':body,'plate_path':PLATE,'plate_caption':CAP,'headline':'The U.S. and Israel strike Iran again · The Rose Bowl is today · Garret says no',**X}
for p in ['/home/claude/edition-2027-01-02.json',S+'data/edition-2027-01-02.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert '__' not in ed['body_html'].replace('__PLATE__','')+CAP or OK
print("LAKE ERIE DRAWING:","ok" if erie else "MISSING, NOAA gauges down: cut the Lake Erie levels line from the colophon")
