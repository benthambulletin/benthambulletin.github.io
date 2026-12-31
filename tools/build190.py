import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/site/data/edition-2026-12-30.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-newyear.jpg" alt="Margo Bentham, in ink, in a 2027 party hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">The hat was not her idea.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
import re, datetime as dt
D='2026-12-31'; OK='--ok' in sys.argv
climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json')); al=json.load(open(S+'data/alerts.json'))['alerts']
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    n={'Thursday':('Thursday','Today'),'Thursday Night':('Thursday Night','Tonight'),'Friday':('Friday',"New Year's Day")}.get(name,(name,))
    return [p for p in T[t]['periods'] if p['name'] in n][-1]
g=lambda n:per('North Tonawanda',n)['temp']
CHK={'thu':(g('Thursday'),41),'thu night':(g('Thursday Night'),31),'fri':(g('Friday'),41),'fri night':(g('Friday Night'),31),'sat':(g('Saturday'),36),'sun':(g('Sunday'),34),'climate date':(climate['date'],D),'alerts':(sorted({v['event'] for v in al.values()}),[])}
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or OK, MOVED
POT=100   # Sunday Tax pot, pool/data/season.json weeks.17.pot: recheck in the morning
assert POT or OK,'set POT'
PLATE=S+'2026/12/31/plate.jpg'
CAP='Buffalo&rsquo;s Electric Tower, right, where the ball drops tonight, beside the old Buffalo Savings Bank. File photo, Dec. 27, 2024: Michael Barera, CC BY-SA 4.0'
pre=R(pre,'No. 189','No. 190')
pre=R(pre,'Wednesday &middot; December 30 &middot; 2026','Thursday &middot; December 31 &middot; 2026')
pre=re.sub(r'<div class="v">-?\d+&deg;</div><div class="k">[^<]*</div>',f'<div class="v">{g("Thursday")}&deg;</div><div class="k">Mostly Cloudy</div>',pre,count=1)
pre=R(pre,'<div class="v">2</div><div class="k">Days to New Year&rsquo;s</div>','<div class="v">1</div><div class="k">Day to 2027</div>')
pre=R(pre,'<div class="v">4:49</div>','<div class="v">4:50</div>')
pre=R(pre,'alt="Railroad tracks between high snowbanks at Donner Pass, California, under a signal bridge capped with snow"','alt="The gold-domed Buffalo Savings Bank and its clock at dusk, with the Electric Tower lit red and green behind it"')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
AR='font-family:Archivo,Arial,sans-serif;font-weight:800;'
lead="""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Update: The Rose Parade Won&rsquo;t Be on New Year&rsquo;s Day</h3>
<p>The Rose Parade is off for Friday, the first time weather has ever moved it, PBS reports. A big Pacific storm is soaking Southern California, and forecasters think Friday morning, right when the floats would have been rolling, could be the heaviest of the rain.</p>
<p>The Tournament of Roses, which runs the parade, wants to hold it Saturday, Jan. 2, but says it can&rsquo;t promise that yet. The wind worries organizers most: gusts could reach 45 mph around Pasadena. Most of the area is expecting 5 to 9 inches of rain through Friday.</p>
<p>The parade has been called off outright four times: three during World War II, and once in 2021 for COVID. It&rsquo;s been a rough year for this sort of thing. Weather moved the Macy&rsquo;s Thanksgiving parade, too. And the late Dolly Parton was set to be honored as this one&rsquo;s grand marshal, the Hollywood Reporter says.</p>
<p><b>What it means here:</b> if the parade is your New Year&rsquo;s morning, you&rsquo;ll need another plan. Organizers plan to say more at 3 p.m. our time today. If they get their Saturday, it would start at 11 a.m. here, going by what Pasadena&rsquo;s mayor told CBS. The Rose Bowl game is still on, Texas against Wake Forest, Friday at 8 p.m.</p></div></div>
"""
IM='width:100%;height:auto;display:block;border-radius:3px'
fam=f"""<h2 class="sec">Family Today</h2>
<div class="wire"><div><h3>Tomorrow, This Paper Gets a New Face</h3>
<p style="margin:0 0 .7rem">New year, new front page. Same link, same time, same me. You&rsquo;ll see four tabs along the bottom of your phone: Today, News, Weather and Ask Margo. Guess which one&rsquo;s the best. The gold camera in the middle sends me a photo.</p>
<p style="margin:0 0 .7rem">The first time you vote or answer me, it&rsquo;ll ask who you are. Tap your name and it remembers. After that a vote is one tap. You can write me a letter right on my page, too.</p>
<p style="margin:0">Nothing&rsquo;s gone. If you like the long paper the way it is, there&rsquo;s a link to it at the bottom.</p></div></div>
<div class="wire"><div><h3>Resolutions: Three of You Had the Guts</h3>
<p>Gregg, Kaylani and Garret have theirs in. You&rsquo;ll read them tomorrow. Garret&rsquo;s made me laugh out loud, and it wasn&rsquo;t supposed to. The rest of you have until bedtime. <a href="https://tally.so/r/rjxDpl">Put yours on the record &rarr;</a></p></div></div>
"""
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'What Changes in New York Tomorrow','A batch of new state laws starts on New Year&rsquo;s Day. Companies with 500 or more store workers in New York have to give them a silent button to call for help, Rochester First reports. Home care aides upstate go to at least $19 an hour. And the inhaler rule from Sunday&rsquo;s paper starts, too: no copay on one rescue inhaler and one daily one for asthma, once a state-regulated health plan is issued or renewed.')\
+wire(3,'Snapchat Has to Slow Down for Teenagers','The company behind Snapchat agreed to pay dozens of states about $350 million, and as much as $500 million if more states join, over claims that it built the app to hook kids. For users 13 to 17 in those states, it has to add daily time limits, limits on late-night use and more controls for parents. And the messages that famously disappear will have to stick around for seven days by default, PBS reports. The deal takes effect Feb. 1, and the changes come in over time, the BBC says.')\
+fam+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(4,'North Tonawanda &middot; Park on the Street Tonight','North Tonawanda and the City of Tonawanda are both lifting their overnight parking bans tonight for New Year&rsquo;s Eve, WGRZ reports. So your company can leave the car where it is.')\
+wire(5,'Niagara Falls &middot; All Five Puppies Have Homes','Two weeks ago, park police found five Belgian Malinois puppies crossing a road on Goat Island, where somebody had dumped them. All five are spoken for, WKBW reports, after hundreds of calls from families who wanted one. &ldquo;From being dumped to happy homes, what else could anybody ask for?&rdquo; said Donny Booth, the Niagara Falls animal control officer. He&rsquo;s still looking for whoever left them.')\
+wire(6,'Brocton &middot; The Fire Hall Still Needs Fixing','Almost a year after a big piece of the ceiling came down in the Brocton fire hall, it still isn&rsquo;t fixed, the Dunkirk Observer reports. The village has asked for grants several times and been turned down every time. &ldquo;If you go in there and you look at that gym, that is not safe,&rdquo; said village trustee Brandy Smith, who&rsquo;s in the fire department herself.')\
+wire(7,'Avon &middot; A Post Office for Officer Mazurkiewicz','The post office in Avon will be named for Anthony Mazurkiewicz, the Rochester police officer killed in the line of duty nearly four and a half years ago. The president signed the bill Wednesday, Rochester First reports.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(8,'Wallace and Gromit&rsquo;s Dad Is a Sir','Nick Park, who created the clay-animation duo Wallace and Gromit, was knighted in King Charles&rsquo;s New Year honors, Variety reports. He was one of 1,171 people on the list. He already has an Oscar.')\
+wire(9,'Those Glasses Used to Make Sense','Two friends in Seattle came up with New Year&rsquo;s Eve number glasses in 1990, because the two nines in 1991 made perfect eyeholes, the AP reports. That worked for 19 years. Then came 2010, a 1 landed where an eye should go, and it&rsquo;s been chaos since. Good luck with the 2 and the 7.')\
+wire(10,'There&rsquo;s Treasure Out There, Really','A man who got into Bitcoin early hid about $4 million worth of gems, historical pieces, Pok&eacute;mon cards and more around the country, then put out a book for the people hunting it. About 80 percent is still out there, the Hollywood Reporter says. The Discovery show &ldquo;Expedition Unknown&rdquo; went looking for one of the boxes in the season&rsquo;s first episode and came home without it.')\
+wire(11,'Peter Walker, 99','One of the first Marlboro Men died Dec. 12 in Connecticut, his niece told the Hollywood Reporter. Peter Walker also did eight Broadway shows and an episode of &ldquo;The Twilight Zone,&rdquo; and he gave Elinor Donahue her first TV kiss, on &ldquo;Father Knows Best.&rdquo; At 16 he lied about his age to get a job as a tour guide at NBC.')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Who set it to 62?</b> &ldquo;Garret. Look at him,&rdquo; 1 (Ariel). &ldquo;Whoever confessed as Gregg,&rdquo; 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: His own sister. And Gregg wants the forger. If they turn out to be the same man, I&rsquo;m framing the front page.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">What are you leaving behind in 2026?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;The last of the Christmas cookies<br><b>B</b> &nbsp;The group chat, on mute<br><b>C</b> &nbsp;The thermostat fight<br><b>D</b> &nbsp;Nothing. I&rsquo;m bringing all of it</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Kaylani writes:</b> &ldquo;Will you do an article on the Chinese new year and it being a fire sheep please.&rdquo;</p>
<p>Yes. And look at that. She said please. That&rsquo;s three times this month: the solstice, the supermoon and now this. The rest of you animals just bark at me.</p>
<p>It lands on Saturday, Feb. 6, and you&rsquo;ll get the whole story that week. Here&rsquo;s the start of it. Sheep, goat or ram, take your pick, because the Chinese word covers all three and nobody&rsquo;s ever settled it. The fire kind only comes around every 60 years. The last one was 1967.</p>
<p>A sheep that&rsquo;s on fire. I&rsquo;ve read your group chat. I know exactly what that looks like.</p>
<p>And Kaylani, you&rsquo;ve still got a man on that couch who won&rsquo;t answer a yes or no question about a thermostat. You have about 18 hours left in the year, Garret. Don&rsquo;t drag this shit into 2027.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: 36 Million People Watched That</h3><p>The Christmas comeback in Denver averaged 36 million viewers in this country, the most ever for a streamed NFL game, Netflix says. Six Bills made the Pro Bowl on Wednesday night, Josh Allen and James Cook among them. DJ Moore, who caught the winning touchdown, sat out Wednesday&rsquo;s walkthrough with a sore knee. His coach calls it day-to-day.</p></div></div>
<div class="wire"><div><h3>Jets: Garrett Wilson, Player of the Week</h3><p>He caught seven passes for 126 yards and a touchdown against New England, and Wednesday the league named him the AFC&rsquo;s offensive player of the week. Geno Smith, still nursing that knee, was limited in Wednesday&rsquo;s walkthrough and could play Sunday, ProFootballTalk says. If he can&rsquo;t, rookie Cade Klubnik makes his first NFL start.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Last Call</h3><p>Sheets lock tonight at 8:15, when Baltimore kicks off at Cincinnati. The pot is $"""+f'{POT:.0f}'+""" and counting. Get yours in before the party, not during it. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+46,16*60+50)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Wednesday'; print('LAKES TEXT (set LKDAY):',f['lakes']['text'][:200])
erie=erie_block(climate,le,LKDAY)
B=climate['stations']['BUF']; ly=B['last_year']
def yrs(r): return ', '.join(r['years'])
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts=''   # any alert in alerts.json stops the build in CHK; write one pale box by hand
def dawn(t):
    o=T[t]['observation']; hi=per(t,'Thursday')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{T[t]["periods"][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{round(o["temp_f"])}<sup>&deg;</sup></div><div class="d">{o["text"].lower()}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))


for n in ('Thursday','Thursday Night','Friday','Friday Night','Saturday'):
    for t in ('North Tonawanda','Dunkirk'): print(t[:5].upper(),n,per(t,n)['temp'],per(t,n)['wind'],per(t,n)['detail'][:260])
MID=[h for h in NT['hourly'] if h['start'][:13]=='2027-01-01T00']; print('MIDNIGHT',MID and (MID[0]['temp'],MID[0]['pop'],MID[0]['short']))
IC=[('Thu','Thursday','&#9729;&#65039;','mostly cloudy'),('Fri','Friday','__FI__','__FW__'),('Sat','Saturday','__SI__','__SW__'),('Sun','Sunday','__UI__','__UW__'),('Mon','Monday','&#9728;&#65039;','sunny')]
five=''.join(f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{g(n)}</div><div class="w">{w}</div></div>' for d,n,i,w in IC)
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">Forty-one, mostly gray, and dry right through midnight. On New Year&rsquo;s Eve. In Buffalo. I&rsquo;m as suspicious as you are. Tom, I don&rsquo;t believe I&rsquo;ve ever called on you, and that&rsquo;s on me, so: where are you at midnight? <a href="{CO}&amp;pick=A">A) Up, watching the ball drop</a>, <a href="{CO}&amp;pick=B">B) asleep since ten</a>, or <a href="{CO}&amp;pick=C">C) wherever Ariel told me to be</a>.<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{g('Thursday Night')}&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 1&ndash;8</div><div class="s">mph</div></div>
  <div class="wxc"><div class="k">Rain, snow</div><div class="v">None</div><div class="s">dry all day</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">34&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
<div class="line"><span class="lbl t">Going out tonight</span> Upper 30s at supper, low 30s by midnight, a light southwest wind, no rain and no snow. Wear the good coat. You won&rsquo;t need the ugly one.</div>
<div class="line"><span class="lbl t">New Year&rsquo;s Day</span> Forty-one again and cloudy, with a slight chance of a shower after 1. After that it&rsquo;s a coin flip on rain and snow showers, into Friday night. Dunkirk has the best shot at it, and there it&rsquo;ll likely run into Saturday morning. Nothing much should stick.</div>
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
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A8.6 46 0 0 1 50 4Z" fill="#e9eef2"/></svg><div class="s">fat crescent, shrinking</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:46</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 4m</div><div class="s">+42 sec</div></div>
</div>
<p class="skynote"><b>Tonight:</b> If the clouds break while you&rsquo;re out banging pots at midnight, look east. The bright one is Jupiter. The orange one lower down is Mars. The moon won&rsquo;t be up until after 2 in the morning. Next new moon Jan. 7, next full one Jan. 22.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>One of you will be asleep by eight. The other one will be jealous of him.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon&rsquo;s a little pushy tonight. Push back. You&rsquo;ve had practice this week.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>A good night to be loud. Not that either of you was waiting on permission.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>Nobody&rsquo;s bothering you tonight. Take the comfortable chair before somebody notices.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Forgive somebody by midnight. Write down who, in case you need it later.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>Buffalo&rsquo;s ball drop, Electric Tower, free, from 10 p.m., fireworks at midnight &middot; Sunday Tax sheets due, 8:15</div></div>
<div class="calrow"><div class="cd">Fri 1</div><div>New Year&rsquo;s Day &middot; the new front page &middot; your resolutions, in print</div></div>
<div class="calrow"><div class="cd">Sat 2</div><div>Washington at Jacksonville, 4:30. Root for Washington: a Jaguars loss gives the Bills the top seed</div></div>
<div class="calrow"><div class="cd">Sun 3</div><div>Bills at Miami, 1:00 &middot; Vikings at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Sunday&rsquo;s question</div><div>What was the best day you had in 2026? <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1907.</b> The first ball came down in Times Square 119 years ago tonight. The owner of the New York Times used to throw a New Year&rsquo;s party there with fireworks, until the city banned them. So he had a sign company build a ball out of iron and wood, 700 pounds, with 100 light bulbs on it, and they lowered it down a flagpole at midnight instead. A backup plan, and it outlived everybody who was there. Buffalo&rsquo;s drops tonight for the 39th time.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">Everybody sings me once a year. Hardly anybody knows my second verse, and good luck finding someone who can tell you what my name means. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> &ldquo;Auld Lang Syne.&rdquo;</div>
<div class="s">Forecasts, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; cover via Wikimedia Commons &middot; headlines via PBS and the AP, CBS News, the BBC, WGRZ, WKBW, the Dunkirk Observer, Rochester First, Variety, the Hollywood Reporter &middot; new laws per the New York State Senate and Department of Labor &middot; Lunar New Year per the Farmers&rsquo; Almanac and In Your Pocket &middot; ball drop per the Police Athletic League of Buffalo &middot; football via Sportradar, Sports Illustrated, WGRZ, Buffalo Rumblings, ProFootballTalk, the AP &middot; On This Day per PBS, NPR and Smithsonian magazine &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
FI,FW='&#9729;&#65039;','mostly cloudy'
SI,SW='&#9729;&#65039;','mostly cloudy'
UI,UW='&#9728;&#65039;','mostly sunny'   # Fri, Sat, Sun icons and words: set from the feed
for k,v in {'__FI__':FI,'__FW__':FW,'__SI__':SI,'__SW__':SW,'__UI__':UI,'__UW__':UW}.items(): alm=alm.replace(k,v)
ed={'date':D,'no':190,'body_html':pre+news+alm,'plate_path':PLATE,'plate_caption':CAP,'headline':'The Rose Parade won’t be on New Year’s Day · What changes in New York tomorrow · All five puppies have homes'}
for p in ['/home/claude/edition-2026-12-31.json',S+'data/edition-2026-12-31.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
assert '__' not in ed['body_html'].replace('__PLATE__','')+CAP or OK
print("LAKE ERIE DRAWING:","ok" if erie else "MISSING, NOAA gauges down: cut the Lake Erie levels line from the colophon")
