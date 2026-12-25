import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-24.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-severe.jpg" alt="Margo Bentham, in ink, in her storm slicker and knit hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'

import re, datetime as dt
from storm_box import storm_table,text_image,blocks,amount,ORDER,stamp
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo-severe.jpg" alt="Margo Bentham, in ink, in her storm slicker and knit hat" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
D='2026-12-25'
st=json.load(open(S+'data/storm.json')); climate=json.load(open(S+'data/climate.json')); snow=json.load(open(S+'data/snow.json'))
al=json.load(open(S+'data/alerts.json'))['alerts']
T0='2026-12-25T18:00:00Z'; N=2; BL=blocks(T0,N)      # 1 p.m. Friday on: what's still to come
A={p:[amount(st['places'][p]['snow_mm'],a,b) for a,b in BL] for p in ORDER}
TOT={p:int(sum(A[p])+.5) for p in ORDER}
BUF77=A['Buffalo'][0]
gust=round(max(x[1] for x in st['places']['Buffalo']['gust_kmh'] if '2026-12-25T18'<=x[0]<'2026-12-26')/1.609)
print('STILL TO COME',{p:([round(x,1) for x in A[p]],TOT[p]) for p in ORDER},'Buffalo 7-7',round(BUF77,1),'gust',gust,stamp(st))
print('ALERTS',[(v['event'],v['places'],v['ends']) for v in al.values()])
T=f['towns']; NT=T['North Tonawanda']
def per(t,name):
    m=[p for p in T[t]['periods'] if p['name'] in ((name,) if name!='Christmas Day' else ('Christmas Day','Today'))]
    return m[0]
CHK={'NT high':(per('North Tonawanda','Christmas Day')['temp'],34),'NT sat':(per('North Tonawanda','Saturday')['temp'],42),'NT sun':(per('North Tonawanda','Sunday')['temp'],41),'DK sat':(per('Dunkirk','Saturday')['temp'],43),'SV sat':(per('Scottsville','Saturday')['temp'],43),
 'NT more':(TOT['North Tonawanda'],1),'BUF more':(TOT['Buffalo'],8),'OP more':(TOT['Orchard Park'],5),'BUF 7-7':(int(BUF77+.5),6),'gust':(gust,47)}
# The words below were written to these numbers. Anything listed here moved: rewrite that line, then update the number.
MOVED={k:v for k,v in CHK.items() if v[0]!=v[1]}; print('MOVED:',MOVED or 'nothing')
assert not MOVED or '--ok' in sys.argv, MOVED

CAP='Snow and lights on College Walk in Manhattan (file photo). Photo: olekinderhook, CC BY 3.0'
PLATE='/home/claude/plate184.jpg'; FAMILY=False       # a photo in spool/next/ replaces all three
pre=R(pre,'No. 183','No. 184')
pre=R(pre,'Thursday &middot; December 24 &middot; 2026','Friday &middot; December 25 &middot; 2026')
pre=R(pre,'<div class="v">63&deg;</div><div class="k">Then Falling</div>',f'<div class="v">{per("North Tonawanda","Christmas Day")["temp"]}&deg;</div><div class="k">Snow, Windy</div>')
pre=R(pre,'4:45','4:46')
pre=R(pre,'<div class="v">1</div><div class="k">Day to Bills&ndash;Broncos</div>','<div class="v">7</div><div class="k">Days to New Year&rsquo;s</div>')
pre=R(pre,'alt="A woman and a small boy on the couch beside a lit Christmas tree, watching the Grinch steal a tree on TV"','alt="Big snowflakes falling at night on a walkway lined with trees wrapped in white lights"')
if not FAMILY: pre=R(pre,'<div class="plate-cap">Plate I &middot; The Family Album</div>','<div class="plate-cap">The Cover</div>')
m=re.search(r'<div class="plate-sub">[^<]*',pre); pre=pre.replace(m.group(0),'<div class="plate-sub">'+CAP,1)
CO='https://tally.so/r/gbGYaN?poll=callout-'+D
def row(k,v): return f'<div style="display:flex;gap:.7rem;padding:.4rem 0;border-top:1px solid var(--rule,#c5ccd3)"><div style="flex:0 0 5.2rem;font-family:Archivo,Arial,sans-serif;font-weight:800;font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:#8f1d2c;padding-top:.15rem">{k}</div><div style="flex:1">{v}</div></div>'
BOX='border-bottom:1px solid var(--rule,#c5ccd3)'
facts=f'<div style="margin:.6rem 0 .5rem;{BOX}">'+row('Worst','Buffalo, until about 4 this afternoon. Up to 2 inches an hour.')+row('At home','North Tonawanda gets the lighter end: less than an inch more, with gusts near 50.')+row('Over','Before daybreak Saturday.')+'</div>'
drives=f'<div style="margin:.9rem 0 .6rem;{BOX}">'+row('To Orchard Park','<b>Not today.</b> Buffalo is in the way, with about 6 more inches by 7 tonight, power outages reported in the city, and travel advisories for the city and all of Erie County. From Scottsville, the band sits across the Thruway at Pembroke. From Dunkirk you miss Buffalo, but Orchard Park gets about 3 more inches by 7.')+row('Already there','<b>Stay the night.</b> The road home is the same road, and 3 to 7 inches are possible there tonight.')+row('Dinner','<b>Do it Saturday.</b> It&rsquo;ll be about 42 and mostly sunny in Orchard Park. Give the plows the morning.')+'</div>'
mapimg='<a href="https://www.weather.gov/buf/"><img src="https://www.weather.gov/wwamap/png/buf.png" onerror="this.onerror=null;this.src=\'/data/storm/nws-alerts.png\'" alt="National Weather Service map of western New York warnings and advisories" style="width:100%;display:block;margin:.8rem 0 .25rem;border:1px solid var(--rule,#c5ccd3)"></a><div style="font-size:.76rem;font-style:italic;color:#4c5661;line-height:1.4;margin-bottom:.7rem">Teal is the heavy snow warning, purple the lighter snow advisory. Image: National Weather Service.</div>'
lead=f"""<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead &middot; Margo &middot; Updated 1 p.m.</span><h3>Merry Christmas. Stay Put.</h3>
<p>Merry Christmas, every last one of you. Open the presents, burn the bacon, keep your slippers on. Buffalo is getting the snow I warned you about, and nobody&rsquo;s ham is worth driving through it.</p>
{facts}
{storm_table(st,T0,N)}
{drives}
<p>At breakfast I had Buffalo at 12 inches after 7 a.m. The Weather Service&rsquo;s numbers now add up to 14. One narrow stretch, from near the Buffalo airport to Pembroke, should end up with 15 to 20.</p>
<p>Forty-one years I spent Christmas with a radar and a carton of Pall Malls. This one I&rsquo;ve got you people. Don&rsquo;t make me regret it by getting stuck on the f&#8209;&#8209;&#8209;ing Thruway.</p></div></div>
"""
chat=chat_box([([("Tom","Still warm here 61 degrees"),("Joanne","Temp has dropped")],"That was Thursday morning, and Joanne had it right. Tom was standing outside bragging about 61 like he&rsquo;d built it himself. By 8 last night it was 34. Next time, Tom, ask your mother-in-law.")])
def wire(n,h,p): return f'<div class="wire"><div><span class="num">{n}</span><h3>{h}</h3><p>{p}</p></div></div>\n'
news='<div class="part"><span>The News</span></div>\n'+lead+wire(2,'A Stuck Connector on the Space Station','Two astronauts spent Christmas Eve outside the International Space Station trying to swap out a failed cooling pump, and one ammonia line would not let go, CBS News reports. They tried a socket wrench and a crowbar; the next try is Sunday, CBS says. NASA says the failed pump is in a safe state for now, the BBC reports.')\
+wire(3,'Snow in Australia, in Summer','It is summer there, and it snowed on Christmas Eve anyway, in the Snowy Mountains, days after a heat wave, the BBC reports. If it kept up on Christmas Day, it would be the mainland&rsquo;s first white Christmas since 2006.')\
+wire(4,'Update: The Truce Holds, and a Pope&rsquo;s Prayer','Ukraine and Russia both say their 48-hour Christmas truce is holding, though each accuses the other of breaking it, the BBC reports. It runs out about 4 this afternoon our time, and the Kremlin is resisting calls to extend it. At Christmas Eve Mass in the Vatican, Pope Leo asked that the peace of Christmas &ldquo;grow and spread throughout the world today.&rdquo;')\
+'<h2 class="sec">The Home Wire</h2>\n'\
+wire(5,'North Tonawanda &middot; A New Assistant Coach, and 44 Points','Gabby McDuffie has joined the Lady Jacks&rsquo; basketball bench as an assistant coach, the Lockport Journal reports. Against Nardin on Dec. 17 the team started slowly, Lilly Day went over for a word with her, and Day finished with 44 points.')\
+wire(6,'Erie County &middot; Truck Hits a Route 400 Overpass','A truck hit an overpass and closed Route 400 on Thursday, WGRZ reports, and state engineers were checking the bridge. As of Thursday evening, police expected lane closures until it&rsquo;s repaired.')\
+wire(7,'Chautauqua County &middot; A Christmas Eve Walk to Remember','For nearly a decade, people have hiked every Christmas Eve to the memorial for the 1872 train wreck near Prospect Station, WKBW reports. The mail train from Mayville left a wooden trestle and fell into a snowy gorge, and 20 people died.')\
+wire(8,'Canandaigua &middot; A Bakery&rsquo;s Last Christmas Eve','Sweet Solutions, on Main Street for more than 20 years, was set to close for good on Christmas Eve, Rochester First reports. The case held brownies, cinnamon rolls, croissants and cupcakes.')\
+'<h2 class="sec">The Marquee</h2>\n'\
+wire(9,'Harry Potter Starts Over, Today','The new &ldquo;Harry Potter&rdquo; series went up on HBO Max at 3 this morning with its first two episodes, Billboard reports. It&rsquo;s the first time the books have been adapted for television, Rolling Stone says, with a new Harry, Ron and Hermione.')\
+wire(10,'The King Gave His Speech From Home','King Charles gave his Christmas message today from Highgrove, his own house in the country, which E! News says is a first for a British monarch. The speeches have traditionally been filmed at Buckingham Palace, Windsor or Sandringham.')\
+wire(11,'Still Bing','Bing Crosby&rsquo;s &ldquo;White Christmas&rdquo; is the best-selling record of all time, about 50 million copies, according to Guinness World Records. Billboard&rsquo;s reviewer called it in August 1942: &ldquo;This tune will become more and more important.&rdquo;')
news=R(news,'<h2 class="sec">The Home Wire</h2>',chat+'\n<h2 class="sec">The Home Wire</h2>')
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>The snow bet, North Tonawanda by Saturday morning:</b> 4 to 8 inches, 2 (Ariel, Kaylani); more than a foot, 1 (Gregg).</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: The gauge settles it tomorrow. Gregg said more than a foot. Either he knows something or he just wants to be snowed in with the leftovers.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">When does your tree come down?</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Tomorrow, I&rsquo;m done<br><b>B</b> &nbsp;New Year&rsquo;s Day<br><b>C</b> &nbsp;When it starts dropping needles in the coffee<br><b>D</b> &nbsp;It lives here now</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p><b>Garret writes:</b> &ldquo;What if Santa ate too many cookies and shits his pants?&rdquo;</p>
<p><b>Margo:</b> You own a newspaper, Garret. It was Christmas Eve. This is what you sat down and typed. He&rsquo;s got every roof on earth to do by morning and not one rest stop, so he does what any man from Buffalo does: keeps driving, blames the reindeer, and never speaks of it again. Why the hell do you think the suit&rsquo;s got a belt that wide? Next year leave out one cookie and a roll of paper towels, you animal.</p>
<p><b>Claire&rsquo;s question, answered by two people who aren&rsquo;t Claire:</b> I asked her what she was bringing to Dunkirk. Ariel said a side. Tommy said just himself. Tommy, you were frying the damn fish. Claire, I&rsquo;m still covering your next wrestling match. Bring words.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
grid="""<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills &middot; Red Helmets in Denver, 4:30</h3><p>The Bills (12&ndash;2) wear their red helmets against the Broncos (11&ndash;3) today on Channel 2, WGRZ reports. Denver is missing linebacker Alex Singleton, the NFL&rsquo;s leading tackler, after an ankle procedure. Cornerback Tre&rsquo;Davious White is up from the Bills&rsquo; practice squad for the game, ProFootballTalk says.</p></div></div>
<div class="wire"><div><h3>Jets &middot; A Rookie Chases a Record</h3><p>David Bailey has 13 sacks, already the most ever by a Jets rookie and one and a half short of Jevon Kearse&rsquo;s NFL rookie record, ProFootballTalk reports. A hamstring injury limited him in practice, but coach Aaron Glenn feels good about him playing Sunday against the Patriots.</p></div></div>
"""
news=news+poll+ask+grid
crv=curve(NT['hourly'],7*60+45,16*60+46)
LK=f['lakes']['readings']; le=[v for k,v in LK.items() if 'Erie' in k][0]; lo=[v for k,v in LK.items() if 'Ontario' in k][0]
LKDAY='Friday'   # set from forecast.json lakes.text
erie=R(erie_block(climate,le,LKDAY),'Lake Erie this morning','Lake Erie at noon')
B=climate['stations']['BUF']; print('CLIMATE DATE',climate['date'])
def yrs(r): return ', '.join(r['years'])
ly=B['last_year']
rec=f'Buffalo&rsquo;s for the date: {B["record_high"]["f"]} in {yrs(B["record_high"])}; {str(B["record_low"]["f"]).replace("-","&minus;")} in {yrs(B["record_low"])}. A year ago: {ly["high"]:.0f} and {ly["low"]:.0f}.'
alerts="""<div class="alert"><b>Until 7 a.m. Saturday:</b> Lake Effect Snow Warning for Orchard Park and the rest of Erie County; Winter Weather Advisory for North Tonawanda and Scottsville; minor flooding on the Erie County lakeshore.</div>
"""
ob={'North Tonawanda':{'temp_f':28,'text':'Light Snow'},'Dunkirk':{'temp_f':30,'text':'Light Snow'},'Scottsville':{'temp_f':31,'text':'Light Snow'}}   # dawn, kept for the day's updates
def dawn(t):
    o=ob[t]; hi=per(t,'Christmas Day')['temp']
    if o.get('temp_f') is None: return f'<div class="t">{[p for p in T[t]["periods"]][0]["temp"]}<sup>&deg;</sup></div><div class="d">forecast low<br>high {hi}&deg;</div>'
    return f'<div class="t">{o["temp_f"]}<sup>&deg;</sup></div><div class="d">{o["text"]}<br>high {hi}&deg;</div>'
towns=''.join(f'<div class="town"><div class="n">{t}</div>{dawn(t)}</div>' for t in ('North Tonawanda','Dunkirk','Scottsville'))
sp=snow['places']; last=max(v['last_date'] for v in sp.values()); wd=lambda d: dt.date.fromisoformat(d).strftime('%A')
sn=''.join(f'<div class="town"><div class="n">{t}</div><div class="t">{sp[t]["season_in"]:.1f}<sup>"</sup></div><div class="d">normal {sp[t]["normal_in"]}"{"" if sp[t]["last_date"]==last else " &middot; thru "+wd(sp[t]["last_date"])[:3]}</div></div>' for t in ('North Tonawanda','Orchard Park','Dunkirk','Scottsville'))
ic={'Fri':('&#127784;','snow, windy'),'Sat':('&#9925;','partly sunny'),'Sun':('&#127782;','maybe a shower')}
def strip(d,name,i,w): return f'<div><div class="d">{d}</div><div class="i">{i}</div><div class="h">{per("North Tonawanda",name)["temp"]}</div><div class="w">{w}</div></div>'
for n in ('Monday','Tuesday'): print(n,per('North Tonawanda',n)['temp'],per('North Tonawanda',n)['detail'])
five=strip('Fri','Christmas Day',*ic['Fri'])+strip('Sat','Saturday',*ic['Sat'])+strip('Sun','Sunday',*ic['Sun'])+strip('Mon','Monday','__MI__','__MW__')+strip('Tue','Tuesday','__TI__','__TW__')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
"""+alerts+BYLINE+f"""
<p class="wlede">A white Christmas in North Tonawanda, and 42 by tomorrow, so build the snowman now, before the wind takes his damn head off. Kaylani, what did Luka go for first? <a href="{CO}&amp;pick=A">A) something with wheels</a>, <a href="{CO}&amp;pick=B">B) something loud</a>, or <a href="{CO}&amp;pick=C">C) the box it came in</a>?<br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">{per('North Tonawanda','Tonight')['temp']}&deg;</div><div class="s">snow tapering</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 29</div><div class="s">gusts near 50</div></div>
  <div class="wxc"><div class="k">Snow</div><div class="v">60%</div><div class="s">and blowing</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">35&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>"""+crv+f"""
<div class="line"><span class="lbl t">Records</span> {rec}</div>
<div class="touch-head" style="margin-top:1.1rem">The Weekend &middot; Margo</div>
<p>Saturday&rsquo;s the day. Forty-two and partly sunny in North Tonawanda, 43 in Dunkirk and Scottsville, with gusts to 39 to blow the last of this crap off your roof. Shovel early, eat late, hug whoever you missed. Sunday is 41 with a slight chance of rain or snow, and by then your snowman is a hat and a carrot. If you&rsquo;ve got returns to make, wait for Monday like a civilized person.</p>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">{five}</div>
"""+mapimg+f"""
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">{towns}</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">{le}<sup>&deg;</sup></div><div class="d">off Buffalo &middot; {LKDAY[:3]}</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">{lo}<sup>&deg;</sup></div><div class="d">off Rochester &middot; {LKDAY[:3]}</div></div>
</div>
"""+erie+f"""
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through this morning&rsquo;s reports. Today&rsquo;s snow isn&rsquo;t all in yet.</div>
<div class="towns snow">{sn}</div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 0 50 96 A42.2 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">96% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:45</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 1m</div><div class="s">__DL__</div></div>
</div>
<p class="skynote"><b>Tonight:</b> Mostly cloudy, so take what you can get. The moon comes up at 6:49 in Cancer. Saturn is high in the south around 7, Jupiter clears the horizon at 8:59, and Mars follows at 9:58. Next new moon Jan. 7.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A little friction over batteries. Somebody naps, and it may not be the three-year-old.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon is all yours today. So is the last piece of pie.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>Nothing in the sky for you. Check under the tree again.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>An easy day. The wrapping paper will still be on the floor tomorrow.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>Everything lines up. Stay in your pajamas and don&rsquo;t explain yourself.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Today</div><div>Christmas &middot; Packers at Bears, 1:00 &middot; Bills at Denver, 4:30 &middot; Rams at Seahawks, 8:15</div></div>
<div class="calrow"><div class="cd">Sat 26</div><div>What the snow really did, and your Christmas photos. Send one: <a href="https://tally.so/r/rjxDpl">tally.so/r/rjxDpl</a></div></div>
<div class="calrow"><div class="cd">Sun 27</div><div>Patriots at Jets, 1:00</div></div>
<div class="calrow"><div class="cd">Thu 31</div><div>New Year&rsquo;s Eve</div></div>
<div class="calnote">Migraine log: Garret, Sunday. December so far: Gregg 1, Garret 1.</div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1914.</b> In the first winter of World War I, British and German soldiers climbed out of their trenches in Belgium on Christmas and shook hands. They traded cigarettes, plum pudding and brass buttons, kicked a ball around, and one British soldier set up a barbershop. &ldquo;Here we were laughing and chatting to men whom only a few hours before we were trying to kill!&rdquo; a British soldier named John Ferguson remembered. Nobody in charge had approved it, and orders went out that it was never to happen again.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I came in the box with your present, you were too polite to mention me, and by Saturday I&rsquo;ll be the most useful thing under the tree. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A gift receipt.</div>
<div class="s">Forecast, warnings, advisories, snow by time of day, lake temperatures and radar per the National Weather Service in Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via the BBC, CBS News, the Lockport Journal, WGRZ, WKBW, Rochester First, Billboard, Rolling Stone, E! News &middot; football via Sportradar, WGRZ, ProFootballTalk &middot; On This Day per History.com and NPR &middot; snow totals and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
for k,v in {'__MI__':'&#9925;','__MW__':'partly sunny','__TI__':'&#9925;','__TW__':'partly sunny','__DL__':'+15 sec'}.items(): alm=alm.replace(k,v)
body=pre+news+alm
TXT='/home/claude/text184.jpg'
text_image(st,T0,N,'Merry Christmas.<br>Stay put.',[('WORST','Buffalo, until about 4 this afternoon'),('AT HOME','North Tonawanda: less than an inch more'),('OVER','Before daybreak Saturday')],TXT,
  foot=[('To Orchard Park:','not today, from any direction. Already there? Stay the night.'),('Dinner:','Saturday. About 42 and mostly sunny.')],date='Friday, Dec. 25')
ed={'date':D,'no':184,'body_html':body,'plate_path':PLATE,'plate_caption':CAP,'text_image_path':TXT,'headline':'Merry Christmas. Stay put, and stay out of Buffalo · Bills at Denver, 4:30 · Harry Potter is back'}
for p in ['/home/claude/edition-2026-12-25.json',S+'data/edition-2026-12-25.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
