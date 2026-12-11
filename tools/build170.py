import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-10.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 169','No. 170')
pre=R(pre,'Thursday &middot; December 10 &middot; 2026','Friday &middot; December 11 &middot; 2026')
pre=R(pre,'<div class="v">47&deg;</div><div class="k">Mostly Cloudy</div>','<div class="v">42&deg;</div><div class="k">Showers Possible</div>')
pre=R(pre,'<div class="v">3</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">2</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="The white marble Federal Reserve building in Washington under a blue sky"','alt="The Knesset, Israel&rsquo;s parliament building in Jerusalem, with Israeli flags out front"')
pre=R(pre,'<div class="plate-sub">The Federal Reserve&rsquo;s Eccles Building in Washington; file photo. Photo: Federal Reserve, public domain','<div class="plate-sub">The Knesset, Israel&rsquo;s parliament, in Jerusalem; file photo, 2022. Photo: Clema12, CC BY-SA 4.0')
D='2026-12-11'
F='f&#8209;&#8209;&#8209;'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, Christmas snow:</b> a real storm 0, a dusting 2, green and gray 0, don&rsquo;t care 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Two votes. Gregg and Tommy, both for a dusting, &ldquo;enough for pictures.&rdquo; That&rsquo;s the most western New York answer possible: we want snow, but only the pretty kind, and only on the lawn, and God forbid it touches the driveway. The other eight of you couldn&rsquo;t be bothered to tap a damn letter. In a season with zero snow so far, you&rsquo;re all still finding a way to be flakes.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Bills at Lambeau, Sunday night:</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;Bills by 10 or more<br><b>B</b> &nbsp;Bills, close one<br><b>C</b> &nbsp;Packers<br><b>D</b> &nbsp;I&rsquo;ll be asleep by halftime</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Another week, and the only things in my mailbox are Gregg&rsquo;s birds and Gregg&rsquo;s hills. I&rsquo;m a professional meteorologist with forty years of grudges, and I&rsquo;m being out-asked by a man who feeds titmice. Ask me about the Bills, the snow that isn&rsquo;t coming, your sister, your marriage, your cookies. I don&rsquo;t care. Just ask me something, for {F}&rsquo;s sake.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>Update: Netanyahu Is Out</h3><p>Benjamin Netanyahu, Israel&rsquo;s longest-serving prime minister, was ousted Thursday when parliament voted 58 to 50, with 12 abstaining, to put centrist Gadi Eisenkot, a former head of Israel&rsquo;s military, in his place, CBS News reports. Eisenkot was sworn in minutes after the vote, which began about 3 p.m. Eastern.</p><p>His coalition is a fragile mix of right-wing, ultra-Orthodox, centrist and left parties, the BBC reports, and it has committed to President Trump&rsquo;s stalled Gaza peace plan, per CBS. Trump said he had &ldquo;a great call&rdquo; with Eisenkot and invited him to the White House; Netanyahu vowed to fight on.</p><div class="pull">&ldquo;I congratulated him. I think he is a really nice guy.&rdquo; &mdash; President Trump to Axios, via the BBC</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Time&rsquo;s Person of the Year: an AI Boss</h3><p>Time magazine named Dario Amodei, chief executive of the artificial intelligence company Anthropic, its 2026 Person of the Year, the BBC reports. &ldquo;More than anyone else, Amodei is the author of this dizzying moment,&rdquo; Time wrote, as AI&rsquo;s fast progress raises worries about cyberattacks, jobs and the environment. (Full disclosure: this paper is put together with Anthropic&rsquo;s AI.)</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">3</span><h3>Niagara Falls &middot; Council vs. Mayor on the Budget</h3><p>The Niagara Falls City Council will meet Monday to try to override Mayor Robert Restaino&rsquo;s vetoes of seven changes it made to his 2027 budget, the Niagara Gazette reports. The council has until Dec. 15; if it doesn&rsquo;t override him, the mayor&rsquo;s original budget takes effect.</p></div></div>
<div class="wire"><div><span class="num">4</span><h3>Buffalo &middot; City Goes After the Old AM&amp;A&rsquo;s</h3><p>The City of Buffalo asked a state judge Wednesday to rule the long-empty former AM&amp;A&rsquo;s department store on Main Street abandoned, which would let the city take ownership, WIVB reports. It&rsquo;s the city&rsquo;s legal push to acquire the long-vacant downtown building.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Jamestown &middot; The DMV Stays Put</h3><p>Chautauqua County&rsquo;s Social Services offices are moving to the Lynn building in Jamestown in 2027, but the Jamestown DMV isn&rsquo;t going with them, the Dunkirk Observer reports. &ldquo;DMV is not moving. DMV is not going anywhere,&rdquo; county public facilities director Tim Card said.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">6</span><h3>&lsquo;The Office&rsquo; Back on One Stage</h3><p>Jenna Fischer, Angela Kinsey and Phyllis Smith reunited on stage for the first time in 13 years, as &ldquo;the Party Planning Committee,&rdquo; at NBC&rsquo;s 100th-anniversary special in Los Angeles Thursday night, Rolling Stone reports. &ldquo;People tell us The Office keeps them company as they go about their day,&rdquo; Kinsey said.</p></div></div>
<div class="wire"><div><span class="num">7</span><h3>&lsquo;GTA VI&rsquo; Sweeps the Game Awards</h3><p>&ldquo;Grand Theft Auto VI,&rdquo; out since Nov. 19, won game of the year and seven other awards at Thursday night&rsquo;s Game Awards in Los Angeles, Billboard reports. Lady Gaga, in her first public appearance since having her daughter, announced she&rsquo;ll voice Aurelia, the bloodthirsty governor of Cintra, in &ldquo;The Witcher 4,&rdquo; per Page Six.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Magic Number Two</h3><p>Minnesota beat New England 10&ndash;9 Thursday night, ProFootballTalk reports, so the Bills now lead the AFC East by 3&frac12; games with five to play. Any combination of two Bills wins or Patriots losses clinches the division, Buffalo Rumblings says; win at Green Bay Sunday and against Chicago next Saturday and it&rsquo;s done. Dion Dawkins is the team&rsquo;s Walter Payton Man of the Year nominee for the fifth straight year, WGRZ reports. Sunday&rsquo;s game is on NBC.</p></div></div>
<div class="wire"><div><h3>Jets: Broncos Sunday</h3><p>Nothing new from the facility. Broncos at MetLife, Sunday at 1.</p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+36,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),48,'Friday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Fog at dawn, 34, a high of 42, and a 40 percent shot at showers after 9 that won&rsquo;t add up to a tenth of an inch. Then Saturday goes sunny and 46, which in December is a goddamn con job. Don&rsquo;t you dare fall for it. Ariel. Everybody with taste went colored lights, and you went inflatables. What the hell is actually on your lawn? Name it, how tall, how many. <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">29&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">W 2&ndash;13</div><div class="s">gusts 23</div></div>
  <div class="wxc"><div class="k">Showers</div><div class="v">40%</div><div class="s">after 9 a.m.</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">38&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 67 in 2021; &minus;6 in 1960. A year ago: 25 and 16, with a trace of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">The Weekend &middot; Margo</div>
<p>Saturday&rsquo;s the day. Mostly sunny everywhere: North Tonawanda 46, Dunkirk 47, Scottsville 45, with light winds. Get the lights up and get the damn shopping done. Sunday goes mild and gray, 53 here and 56 in Scottsville, with a southwest wind gusting to 25 and a 30 percent chance of showers after 1. Then the real rain moves in Sunday night, 90 percent, and Monday is a soaker, a 100 percent chance with a high of 52. Lambeau Sunday night is Green Bay&rsquo;s damn problem. You watch it from the couch with the heat on, like a person with sense.</p>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">42</div><div class="w">showers?</div></div>
  <div><div class="d">Sat</div><div class="i">&#127780;</div><div class="h">46</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">53</div><div class="w">p.m. showers?</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">52</div><div class="w">rain</div></div>
  <div><div class="d">Tue</div><div class="i">&#127784;</div><div class="h">44</div><div class="w">rain/snow?</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">34<sup>&deg;</sup></div><div class="d">Fog<br>high 42&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">36<sup>&deg;</sup></div><div class="d">Fog<br>high 42&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">30<sup>&deg;</sup></div><div class="d">Cloudy<br>high 44&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">48<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Fri</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Thu</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Thursday. Zero, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.8"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.8"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.8"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.1"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A40.2 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">6% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:36</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 4m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A thin crescent moon in the southwest after sunset, setting at 6:49. Saturn is highest in the south around 7; Jupiter rises just before 10. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>The moon keeps leaning on you. Lean back. Saturday&rsquo;s sunny.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon stares you down from across the sky. You voted for a dusting; you&rsquo;ll get mud.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon doesn&rsquo;t care what you do. Tommy voted yesterday. Leah, keep up.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>An easy moon. Joanne, Margo is still waiting on whose house it is.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A friendly moon. Claire, it&rsquo;s been a while since you voted on anything. Prove you&rsquo;re alive.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20, NBC</div></div>
<div class="calrow"><div class="cd">Sat 19</div><div>Bears at Bills, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1936.</b> Edward VIII went on BBC radio and told Britain he had given up the throne, the first English monarch to step down voluntarily, HISTORY.com recounts. He had been king less than a year, and he said he couldn&rsquo;t carry on without &ldquo;the help and support of the woman I love&rdquo;: Wallis Simpson, an American from Pennsylvania, twice divorced. His younger brother became George VI the next day, and the couple married in France the following June, as the Duke and Duchess of Windsor.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">I&rsquo;m full of holes, but I still hold water. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> A sponge.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, the BBC, the Niagara Gazette, WIVB, the Dunkirk Observer, Rolling Stone, Billboard, Page Six &middot; football via ProFootballTalk, Buffalo Rumblings, WGRZ &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':170,'body_html':body,'plate_path':'/home/claude/plate170.jpg','plate_caption':"The Knesset, Israel’s parliament, in Jerusalem; file photo, 2022. Photo: Clema12, CC BY-SA 4.0",'headline':'Netanyahu is out · Bills magic number 2 · Sunny Saturday'}
for p in ['/home/claude/edition-2026-12-11.json',S+'data/edition-2026-12-11.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
