import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-29.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2026-12-30'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Wednesday':('Wednesday','Today'),'Wednesday Night':('Wednesday Night','Tonight'),'Friday':('Friday',"New Year's Day")}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'wed':(g('Wednesday'),36),'wed night':(g('Wednesday Night'),25),'thu':(g('Thursday'),40),'thu night':(g('Thursday Night'),30),'fri':(g('New Year\'s Day'),40),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
POT=95   # Sunday Tax pot this morning, from pool/data/season.json weeks.17.pot
assert POT or OK,'set POT'
PLATE=S+'2026/12/30/plate.jpg'
CAP='Donner Pass in the Sierra Nevada, dug out in March 1980. Those mountains could get up to 12 feet this week. File photo: Roger Puta, public domain'
pre=R(pre,'No. 188','No. 189')
pre=R(pre,'Tuesday &middot; December 29 &middot; 2026','Wednesday &middot; December 30 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Wednesday")}&deg;</div><div class="k">Partly Sunny</div>',pre,count=1)
pre=R(pre,'<div class="v">3</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">2</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="Green water swirling in the Niagara Whirlpool, snow on the gorge walls"','alt="Railroad tracks between high snowbanks at Donner Pass, California, under a signal bridge capped with snow"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Up to 12 Feet of Snow for California</h3>
<p>A massive storm has come ashore in California, and parts of the Sierra Nevada mountains could get 6 to 12 feet of snow by the end of the week, the National Weather Service says. At its worst it could come down 3 inches an hour.</p>
<p>Some mountain towns &ldquo;will be effectively cut off for a week after the storm,&rdquo; Weather Service meteorologist Zack Taylor told the AP. Lower down it falls as rain, 3 to 7 inches in places, with a considerable flood risk along the coast and in Southern California.</p>
<p><b>Update, back East:</b> Monday&rsquo;s nor&rsquo;easter has moved into Canada. At least five people were killed, and nearly 400,000 customers were still without power Tuesday evening, PBS reports. Virginia&rsquo;s governor declared a state of emergency.</p>
<p>Even the Rose Parade is in doubt. It&rsquo;s set for Friday at 8 a.m. in Pasadena, and organizers said Tuesday that heavy rain, strong wind and possible lightning could force them to postpone it, CBS News reports. A final decision is expected today.</p>
<p><b>What it means here:</b> nothing on the ground; our own forecast is dry through New Year&rsquo;s Eve. But if you know someone flying to or from California this week, have them check the flight before they leave the house.</p></div></div>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
fam=f"""<h2 class="sec">Family Today</h2>
<div class="wire"><div><h3>The Thermostat: Gregg Says It Wasn&rsquo;t Him</h3>
<p style="margin:0 0 .7rem">Hold everything. At 5:17 this morning Gregg wrote in: &ldquo;I would never turn a thermostat down. I didn&rsquo;t pick a confession.&rdquo;</p>
<p style="margin:0 0 .7rem">Well, somebody did. On Monday a vote came in under Gregg&rsquo;s name for &ldquo;It was me, and I&rsquo;d do it again,&rdquo; and I convicted the man in print. Either his thumb slipped or one of you confessed for him. I&rsquo;m sorry, Gregg. That&rsquo;s twice this week. Don&rsquo;t get used to it.</p>
<p style="margin:0 0 .7rem">Nobody who voted Tuesday bought it anyway. Ariel and Kaylani figured he just likes seeing his name in the paper. Tommy said the same, then came back that night and decided he was covering for Joanne.</p>
<p style="margin:0">So the case is wide open. Lucky for me, Ariel wrote in with a new suspect, and last night the suspect wrote back. It&rsquo;s all in Ask Margo. He should&rsquo;ve kept his mouth shut.</p></div></div>
<div class="wire"><div><h3>Resolutions: The Box Is Empty</h3>
<p>I asked for one New Year&rsquo;s resolution each. So far I have none. Either you&rsquo;re all perfect or you&rsquo;re all cowards. They run Friday, under your names. <a href="https://tally.so/r/rjxDpl">Put yours on the record &rarr;</a></p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'You Have More Than 2,000 Possible Roommates','Scientists asked people across the U.S. and Canada to photograph the wild things living inside their houses, and counted more than 2,000 species, the AP reports. Asian ladybugs, the ones that come in for the winter, topped the list. It also turned up owls, a porcupine and an alligator in a Florida garage. More than half the species were seen only once.')\
+wire(3,'Hyundai and Kia to Pay $80 Million','The two carmakers settled with 51 attorneys general who say they waited years to recall cars whose engines could seize up or catch fire, CBS News reports. The recalls covered 2.5 million vehicles between 2015 and 2021. The deal also makes them take extra steps when they review warranty claims for engine failures and fires. If you own one of theirs, it&rsquo;s worth a call to the dealer.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'Dunkirk &middot; Three Hurt in a House Fire','Three people who live at 205 South Zebra Street were taken to the hospital after a fire there Tuesday morning, and all three were listed in stable condition, the Dunkirk Observer reports. A child and an adult were burned, the fire department told WGRZ. The cause is being investigated.')\
+wire(6,'Niagara County &middot; Wydysh Sworn In','Becky Wydysh took the oath Sunday as the new state Assembly member for the 145th District, the Niagara Gazette reports. She did it at a fire hall in Lewiston and takes over from Angelo Morinello.')\
+wire(7,'Rochester &middot; Midnight, at Noon','The Seneca Park Zoo drops the ball twice at noon on New Year&rsquo;s Eve, for anybody who won&rsquo;t make it to the real one. There&rsquo;s a sparkling juice toast, and you can meet some of the animals up close, Rochester First reports.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(8,'Journey Made Up, With Some Help','Guitarist Neal Schon and keyboard player Jonathan Cain have feuded for years, sometimes in court, while playing in the same band. Now they say they&rsquo;ve reconciled, Variety reports, and they credit their wives, the Lord and ChatGPT.')\
+wire(9,'Conan Apologizes to Willem Dafoe','On tour a couple of years ago, Conan O&rsquo;Brien told his crowds night after night that he had a feud going with Willem Dafoe. He didn&rsquo;t. People kept asking which star he had a beef with, he had no real answer, so he picked Dafoe. He had him on Monday&rsquo;s podcast and said sorry. &ldquo;You&rsquo;re absolved,&rdquo; Dafoe told him.')\
+wire(10,'Broadway&rsquo;s Best Week in Eight Years','Broadway shows took in $56.3 million over Christmas week, the most since 2018, the Hollywood Reporter says. &ldquo;Hamilton&rdquo; led with $4.2 million, at an average of $390 a ticket.')\
+wire(11,'Philomena Lee, 93','Philomena Lee, whose 50-year search for the son she was forced to give up became the movie &ldquo;Philomena,&rdquo; died Tuesday in England. Judi Dench played her. Her family said her story &ldquo;touched the hearts of millions.&rdquo;')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Do you believe Gregg?</b> &ldquo;No, he just likes seeing his name in the paper,&rdquo; 2 (Ariel, Kaylani). &ldquo;No, he&rsquo;s covering for Joanne,&rdquo; 1 (Tommy). Nobody said yes.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Not one of you believed it, and now he says he never said it. Best jury I ever had.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Final verdict: who set it to 62?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Garret. Look at him<br><b>B</b> &nbsp;Derek, still<br><b>C</b> &nbsp;Joanne did it and let the rest of you take the fall<br><b>D</b> &nbsp;Whoever confessed as Gregg</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Ariel writes:</b> &ldquo;Margo, didn&rsquo;t Garret turn down the thermostat?&rdquo;</p>
<p><b>Garret writes:</b> &ldquo;You work for me, woman. A man answers when he is good and ready.&rdquo;</p>
<p>Well, well. The man who owns the f&#8209;&#8209;&#8209;ing paper found a pen.</p>
<p>Ariel, notice what&rsquo;s missing. You asked him a yes or no question and he didn&rsquo;t say no. Innocent people say no. Gregg said it at 5:17 this morning. This one says he&rsquo;ll answer when he&rsquo;s &ldquo;good and ready.&rdquo; That&rsquo;s not a denial. That&rsquo;s a man stalling until his lawyer picks up.</p>
<p>Now. Garret. &ldquo;Woman&rdquo;? I told all of Buffalo to get the f&#8209;&#8209;&#8209; off the roads on live television, lit a cigarette and got fired before the news was over. You think I&rsquo;m going to pipe down for a man who types that with his thumbs?</p>
<p>And &ldquo;good and ready,&rdquo; my ass. I asked you a question in this paper on Monday. Still waiting. But at 7:31 on Christmas Eve morning you were wide awake and ready to ask me what happens if Santa eats too many cookies and shits his pants. That one couldn&rsquo;t wait. The thermostat, he needs a minute.</p>
<p>Yes, I work for you. A smoke alarm works for you too. It still goes off when you&rsquo;ve done something stupid, and you still can&rsquo;t make it shut the f&#8209;&#8209;&#8209; up.</p>
<p><b>Kaylani writes:</b> &ldquo;I&rsquo;m really confused as to why Gregg confessed I just don&rsquo;t believe it.&rdquo;</p>
<p>You were right, honey. He says he didn&rsquo;t. So quit asking why Gregg confessed and start asking who&rsquo;d want it to look like he did. Now look over at the other end of your couch.</p>
<p>Yes or no, Garret. It&rsquo;s one word. A three-year-old could do it, and you&rsquo;ve got one in the house if you need help.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: The Jackets Took 300 Hours</h3><p>Those giant red Santa jackets the Bills wore after beating Denver on Christmas took more than 300 hours to make, WGRZ reports. Old friend Matt Milano, a linebacker who spent his whole career in Buffalo, is signing with the Chicago Bears&rsquo; practice squad, ESPN reports. And here&rsquo;s one to chew on before Miami: both of Buffalo&rsquo;s losses this year were to New England, the team the Jets just beat 34&ndash;0.</p></div></div>
<div class="wire"><div><h3>Jets: Smith if He&rsquo;s Healthy, Klubnik if He Isn&rsquo;t</h3><p>Coach Aaron Glenn says Geno Smith starts Sunday against Minnesota if his knee lets him, and rookie Cade Klubnik gets the job if it doesn&rsquo;t. There&rsquo;s more help coming, too: the Jets have three picks in the first round of April&rsquo;s draft.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 17</h3><p>The pot is up to $"""+f'{POT or 95:.0f}'+""", because the house won last week and that money rolled over. It grows with every sheet that comes in. Garret is in already. He was 13th three weeks ago, then fourth, then tied for second, so somebody stop him. Sheets lock at 8:15 Thursday night, when Baltimore plays at Cincinnati. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
desk="""<h2 class="sec">From Margo&rsquo;s Desk</h2>
<p><b>Sell the pepper spray.</b> New York just decided a grown woman can buy a can of it at an ordinary store. <a href="https://dnyuz.com/2026/12/26/new-law-makes-it-easier-for-new-yorkers-to-buy-pepper-spray/">We&rsquo;re the 49th state</a> to work that out. The governor signed it Dec. 19. Before that you went to a pharmacy or a gun dealer and filled out a sworn form, for something that fits on a keychain.</p>
<p>Who do you think that rule stopped? Not the son of a bitch in the parking lot. It stopped the nurse walking out to her car at midnight. You still have to be 18, prove it, and have no felony or assault conviction. Good. Keep all of that.</p>
<p>Even people who like the change have worries, and I&rsquo;ll give them that. A gun shop owner told <a href="https://cbs6albany.com/news/local/now-easier-to-buy-pepper-spray-in-new-york-after-new-law">CBS6 in Albany</a> he&rsquo;s happy to see it sold more widely, but expecting a big-box clerk to handle the rules is &ldquo;going to be impossible.&rdquo; He also sells the stuff, so weigh that. A jiu jitsu teacher calls it a step in the right direction but wants training to come with it, and he&rsquo;s right. Read the damn insert. And check the wind, which is what I tell you people every day of your lives.</p>
<p>One more thing. Albany wrote the bill so badly that the governor&rsquo;s own memo says it <a href="https://www.lawcommentary.com/articles/new-york-pepper-spray-law-sales-restrictions">could make every sale a crime</a>. She signed it anyway, with a deal to fix the wording. Thirty years to get here and they f&#8209;&#8209;&#8209;ed up the paperwork. The big stores are aiming for mid-January.</p>
<div class="sig">&mdash; Margo</div>
"""
news=news+poll+ask+grid+desk
crv=curve(NT['hourly'],7*60+46,16*60+49)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Tuesday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Wednesday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{o["text"].lower()}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Wednesday','Wednesday Night','Thursday','Thursday Night','New Year\'s Day'):
    try: print(n,g(n),per('North Tonawanda',n)['wind'],per('North Tonawanda',n)['detail'][:230])
    except IndexError: print(n,'not in feed')
for n in ('Wednesday','Wednesday Night','Thursday'): print('SCOTTSVILLE',n,per('Scottsville',n)['detail'][-200:])
IC=[('Wed','Wednesday','&#9925;','partly sunny'),('Thu','Thursday','&#9925;','partly sunny'),('Fri','New Year\'s Day','__FI__','__FW__'),('Sat','Saturday','__SI__','__SW__'),('Sun','Sunday','__UI__','__UW__')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Thirty-six with some actual sun. I&rsquo;m not going to make a speech about it. Go stand in it. Leah, you haven&rsquo;t been called on in a week, so: what happens to your resolution? <a href="{CO}&amp;pick=A">A) I keep it all year</a>, <a href="{CO}&amp;pick=B">B) it&rsquo;s dead by Groundhog Day</a>, or <a href="{CO}&amp;pick=C">C) I don&rsquo;t make them, Margo</a>. And Tommy, I&rsquo;m still waiting on Vikings-Jets.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Wednesday Night')}&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">NW 5&ndash;9</div><div class="s">barely</div></div>
  <div class="wxc"><div class="k">Rain, snow</div><div class="v">None</div><div class="s">dry all day</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">34&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">New Year&rsquo;s Eve</span> Dry, some sun, 40. About 30 for the ball drop, and still dry. You have no excuse.</div>
<div class="line"><span class="lbl t">New Year&rsquo;s Day</span> Forty, with a slight chance of a shower after 1. The better chance comes Friday night, rain and then maybe some snow, especially in Dunkirk. Nothing that stops anybody during the day.</div>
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
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A0.9 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">half lit, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:46</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 4m</div><div class="s">+36 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Saturn is halfway up the south at 7, if the clouds let you have it. Jupiter comes up in the east at 8:38, Mars at 9:42. The moon doesn&rsquo;t show until 1:03 in the morning. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon is staring right at you. Somebody in your house is about to have some explaining to do. Bring a snack.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>You&rsquo;re in the clear. Enjoy it, and keep your phone where you can see it.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Easy skies. Say yes to the first good offer, especially if it comes with dip.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>The moon has moved along and so has the investigation. Enjoy it. It could circle back.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>One of you just told on another one of you. Dinner should be fun.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve &middot; Sunday Tax sheets due, 8:15 p.m. &middot; Buffalo&rsquo;s ball drop, Electric Tower, free, from 10 p.m., fireworks at midnight</div></div>
<div class="calrow"><div class="cd">Fri 1</div><div>New Year&rsquo;s Day &middot; your resolutions, in print</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1936.</b> Ninety years ago today, autoworkers in Flint, Michigan, stopped work at a General Motors plant, sat down inside and refused to leave. Two weeks in, GM shut off the heat, in 16-degree weather. They stayed 44 days. They came out with a 5 percent raise, a union GM had to deal with, and the right to talk to each other at lunch. So yes, people have fought over a thermostat before.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I&rsquo;m made by ruining something useful. I get thrown exactly once, everybody cheers, and then I live in your carpet until March. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Confetti.</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; cover via Wikimedia Commons &middot; headlines via NPR, PBS and the AP, CBS News, the BBC, WGRZ, the Dunkirk Observer, the Niagara Gazette, Rochester First, Variety, the Hollywood Reporter &middot; ball drop per the City of Buffalo &middot; football via Sportradar, WGRZ, ProFootballTalk, Gang Green Nation &middot; pepper spray per The New York Times, Law Commentary, ABC7 New York and CBS6 Albany &middot; On This Day per History.com and CBS Detroit &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
FI,FW='&#9729;','mostly cloudy'
SI,SW='&#127784;&#65039;','rain or snow?'
UI,UW='&#9728;&#65039;','mostly sunny'   # Fri, Sat, Sun icons and words: set from the feed
for k,v in {'__FI__':FI,'__FW__':FW,'__SI__':SI,'__SW__':SW,'__UI__':UI,'__UW__':UW}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':189,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'Up to 12 feet of snow for California · Garret writes back · Broadway’s best week in eight years'}
for p in ['/home/claude/edition-2026-12-30.json',S+'data/edition-2026-12-30.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert '__' not in ed['body_html'].replace('__PLATE__','')+CAP or OK
print("ok",bool(erie))
