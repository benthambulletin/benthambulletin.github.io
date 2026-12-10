import json, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/site/tools')
from curve import curve
from erie_graphic import erie_block
from chat_box import chat_box
S='/home/claude/site/'
y=json.load(open('/home/claude/edition-2026-12-09.json'))['body_html']
f=json.load(open(S+'data/forecast.json'))
def R(s,old,new):
    assert s.count(old)==1, old[:70]
    return s.replace(old,new)
pre=y[:y.find('<div class="part">')]
BYLINE='<div style="display:flex;gap:.8rem;align-items:center;margin:.5rem 0 .7rem"><img src="/assets/margo.jpg" alt="Margo Bentham, in ink" style="width:86px;height:86px;flex:none;border-radius:4px;border:1px solid var(--rule,#d3b88f)"><div><div style="font-family:\'Playfair Display\',Georgia,serif;font-weight:700;font-size:1.2rem;line-height:1.1">Margo Bentham</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.6rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--teal,#2f5e3e);margin-top:.2rem">Editor-in-chief &middot; lead meteorologist</div><div style="font-style:italic;font-size:.85rem;color:var(--soft,#664a2c);margin-top:.3rem">Has never once been seen at the office.</div><div style="font-family:Archivo,Arial,sans-serif;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-top:.35rem"><a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></div></div></div>'
EMB='alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1'
pre=R(pre,'No. 168','No. 169')
pre=R(pre,'Wednesday &middot; December 9 &middot; 2026','Thursday &middot; December 10 &middot; 2026')
pre=R(pre,'<div class="v">45&deg;</div><div class="k">Mostly Sunny</div>','<div class="v">47&deg;</div><div class="k">Mostly Cloudy</div>')
pre=R(pre,'<div class="v">4</div><div class="k">Days to Bills&ndash;Packers</div>','<div class="v">3</div><div class="k">Days to Bills&ndash;Packers</div>')
pre=R(pre,'alt="The U.S. Embassy in Havana, a tall stone-and-glass building behind an iron fence, with the American flag"','alt="The white marble Federal Reserve building in Washington under a blue sky"')
pre=R(pre,'<div class="plate-sub">The U.S. Embassy in Havana, the city that gave &ldquo;Havana syndrome&rdquo; its name; file photo. Photo: U.S. Department of State, public domain','<div class="plate-sub">The Federal Reserve&rsquo;s Eccles Building in Washington; file photo. Photo: Federal Reserve, public domain')
D='2026-12-10'
F='f&#8209;&#8209;&#8209;'
poll=f"""<h2 class="sec">Today&rsquo;s Poll</h2>
<p style="font-size:.9rem;margin:.2rem 0 .1rem"><b>Yesterday, outdoor lights:</b> colored 2, white only 1, inflatables 1, nothing 0.</p>
<p style="font-size:.9rem;font-style:italic;margin:.1rem 0 .7rem">Margo: Kaylani and Gregg went colored, like decent people. Leah answered my call-out with white only, at midnight, which is exactly when a white-lights person votes: alone, in the dark, judging. And Ariel went inflatables. Ariel. Whatever the hell is wheezing on your lawn, I don&rsquo;t want to see it. I have nothing to say to you that I can print, and I print &lsquo;shit&rsquo; in this paper.</p>
<p style="font-family:'Playfair Display',Georgia,serif;font-weight:700;font-size:1.15rem;margin:.2rem 0 .4rem">Christmas in western New York this year:</p>
<p style="margin:.2rem 0"><b>A</b> &nbsp;A real snowstorm, finally<br><b>B</b> &nbsp;A dusting, enough for pictures<br><b>C</b> &nbsp;Green and gray, like now<br><b>D</b> &nbsp;Don&rsquo;t care, I&rsquo;m not shoveling</p>
<div class="tally-live" data-title="Today&rsquo;s Poll" data-src="https://tally.so/embed/gbGYaN?poll={D}&amp;{EMB}"><div class="tally-fallback"><a href="https://tally.so/r/gbGYaN?poll={D}">Vote &rarr;</a></div></div>
"""
ask=f"""<h2 class="sec">Ask Margo</h2>
<p>Nothing. Not one damn question, not one picture, not even Gregg, and Gregg sends me something if a cardinal sneezes. You all have phones, and the best this family could do was vote on Christmas lights. I have forty years of weather in my head and an opinion about every one of you. Ask me something, or I start picking the questions myself, and you will {F}ing hate the questions.</p>
<div class="tally-live" data-title="Ask Margo" data-src="https://tally.so/embed/EqxJpo?{EMB}"><div class="tally-fallback"><div style="text-align:center;margin:.7rem 0 .3rem"><a href="https://tally.so/r/EqxJpo" style="display:inline-block;font-family:Archivo,Arial,sans-serif;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:.75rem 1.4rem;border:2px solid var(--red,#9c3216);color:var(--red,#9c3216);text-decoration:none;border-radius:4px">Ask Margo anything &rarr;</a></div></div></div>
"""
news="""<div class="part"><span>The News</span></div>
<h2 class="sec">The National Wire</h2>
<div class="wire lead"><div><span class="kick">The Lead</span><h3>The Fed Raises Rates</h3><p>The Federal Reserve raised its benchmark interest rate a quarter point Wednesday, to a range of 4 to 4.25 percent, the highest since October 2025, as it tries to tame inflation that has come back, CBS News reports. The federal funds rate is what banks charge each other for short-term loans, and it moves the cost of borrowing for consumers and businesses across the country.</p><p>The vote was unanimous, despite President Trump&rsquo;s push for cuts. The Fed&rsquo;s rate-setting committee said the economy is growing at a strong pace and unemployment has changed little, but &ldquo;inflation remains elevated.&rdquo;</p><div class="pull">&ldquo;Economic activity is expanding at a strong pace.&rdquo; &mdash; the Federal Open Market Committee, via CBS News</div></div></div>
<div class="wire"><div><span class="num">2</span><h3>Update: The House Passed Its Bill; the Senate Stalled</h3><p>The House passed a short-term bill Wednesday, 344&ndash;74, that would fund the government through March 19, but the Senate&rsquo;s plan for a much bigger package stalled when Democrats blocked a procedural vote that evening, CBS News reports. Senate leaders want to add the farm bill, health provisions and the defense bill; Democrats want language barring Pentagon money for the Iran war except for defense. Late Wednesday, Senate Majority Leader John Thune set up a possible vote on the narrower House bill instead.</p></div></div>
<div class="wire"><div><span class="num">3</span><h3>The Hemp THC Ban Starts Friday</h3><p>A federal ban on intoxicating hemp products, the THC gummies and drinks sold in gas stations and smoke shops, takes effect Friday, and neither the House&rsquo;s funding bill nor the Senate&rsquo;s draft would delay it, Marijuana Moment and Cannabis Business Times report. After Friday, only hemp products with 0.4 milligrams of total THC or less per container stay legal; Sen. Tim Sheehy said keeping them legal &ldquo;has become a far harder fight than I thought it would.&rdquo; In New York, cannabis businesses and shoppers may not notice much of a difference, WKBW reports.</p></div></div>
<h2 class="sec">The Home Wire</h2>
<div class="wire"><div><span class="num">4</span><h3>Town of Tonawanda &middot; Rails to Trails Gets $120,000</h3><p>The Town of Tonawanda&rsquo;s Rails to Trails path will get three new connectors with $120,000 in grant money, meant to make the popular trail safer and easier to reach, WGRZ reports.</p></div></div>
<div class="wire"><div><span class="num">5</span><h3>Niagara Falls &middot; New Police Unit Seizes Two Guns</h3><p>A new Niagara Falls police unit, the Strategic Violence Reduction Unit, recovered two guns Tuesday and Wednesday, among them a loaded 10mm handgun with an extended magazine thrown from a car that fled officers, the Niagara Gazette reports. A 27-year-old man faces charges after the first, found in an alley between Forest and Independence avenues.</p></div></div>
<div class="wire"><div><span class="num">6</span><h3>Falconer &middot; Workers Hurt in Plant Blast Head to Court</h3><p>Two workers hurt in a Sept. 2 explosion at the Sefpro plant in Falconer, the former Monofrax plant, have asked a state court in Mayville to order the company to preserve evidence and records while their lawyers decide whom to sue, the Dunkirk Observer reports. Sefpro is owned by Saint-Gobain, a French company.</p></div></div>
<h2 class="sec">The Marquee</h2>
<div class="wire"><div><span class="num">7</span><h3>Pattinson on Being Bond</h3><p>Robert Pattinson, announced last month as the next James Bond, said he learned he&rsquo;d been cast only about 20 minutes before the world did, Page Six reports. &ldquo;It&rsquo;s extraordinarily exciting,&rdquo; he told ITV News at the London premiere of &ldquo;Dune: Part Three,&rdquo; whose director, Denis Villeneuve, is making the Bond film, per Rolling Stone.</p></div></div>
<div class="wire"><div><span class="num">8</span><h3>Post Malone: &lsquo;Album&rsquo;s Done&rsquo;</h3><p>Post Malone played a one-night show for 4,000 fans at the Hollywood Palladium Wednesday for the 10th anniversary of his album &ldquo;Stoney&rdquo; and told the crowd his next album is finished, Billboard reports. He has teased online that it could be a double album called &ldquo;Eternal Buzz.&rdquo;</p></div></div>
<div class="wire"><div><span class="num">9</span><h3>Kimmel Meant to Quit Years Ago</h3><p>Jimmy Kimmel told David Letterman he planned to retire about seven years ago but kept staying, partly to keep going after President Trump, Rolling Stone reports. His ABC contract runs out in May 2027.</p></div></div>
""" + poll + ask + """
<h2 class="sec">The Gridiron</h2>
<div class="wire"><div><h3>Bills: Allen on His Slump</h3><p>&ldquo;I haven&rsquo;t been myself, if you will, and I need to get out of that,&rdquo; Josh Allen said Wednesday, acknowledging he&rsquo;s struggling with his mechanics and confidence, the AP reports via ProFootballTalk. &ldquo;It just felt like the ball wasn&rsquo;t coming off my hand hard,&rdquo; he said, and coach Joe Brady vowed to do a better job calling plays. Greg Rousseau sat out Wednesday&rsquo;s practice with the knee he hurt Sunday; Brady called it &ldquo;maintenance,&rdquo; Buffalo Rumblings reports.</p></div></div>
<div class="wire"><div><h3>Jets: Cooper Practices</h3><p>First-round receiver Omar Cooper was a full participant Wednesday after an ankle injury, ProFootballTalk reports; he has 20 catches for 306 yards and two touchdowns in six games. Denver at home Sunday at 1.</p></div></div>
<div class="wire"><div><h3>The Sunday Tax &middot; Week 14</h3><p>Tonight&rsquo;s the opener: Vikings at Patriots, 8:15, and that sheet locks at kickoff. $5 a week, straight-up winners, the pot to the best record. <a href="https://tally.so/r/RGOakJ">Make your picks</a> &middot; <a href="https://benthambulletin.github.io/pool/">Standings</a></p></div></div>
"""
hourly=f['towns']['North Tonawanda']['hourly']
crv=curve(hourly,7*60+35,16*60+40)
erie=erie_block(json.load(open(S+'data/climate.json')),48,'Thursday')
alm="""<div class="part"><span>The Almanac</span></div>
<h2 class="sec">The Weather Glass</h2>
""" + BYLINE + f"""
<p class="wlede">Gray, 47, and the wind can&rsquo;t be bothered to blow. Ten days into December, the lawn is dead and brown and nobody&rsquo;s even pretending it&rsquo;s winter. Friday spits a few showers, maybe a wet flake by evening, and not a damn thing sticks. Then Sunday hits 54 like the calendar&rsquo;s a {F}ing suggestion. I&rsquo;m done covering for this weather. It&rsquo;s on its own. Joanne. Your husband voted colored lights and you didn&rsquo;t vote at all. Whose damn house is it? <a href="https://tally.so/r/rjxDpl">Answer here.</a><br>Or ask me something yourself: <a href="https://tally.so/r/EqxJpo">Ask Margo &rarr;</a></p>
<div class="touch-head" style="margin-top:1.1rem">Today</div>
<div class="wxrow">
  <div class="wxc"><div class="k">Tonight</div><div class="v">33&deg;</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Wind</div><div class="v">SW 2&ndash;6</div><div class="s">barely</div></div>
  <div class="wxc"><div class="k">Sky</div><div class="v">Gray</div><div class="s">mostly cloudy</div></div>
  <div class="wxc"><div class="k">Normal</div><div class="v">39&deg;</div><div class="s">for the date</div></div>
</div>
<div class="line"><span class="lbl t">Next 24 hours</span></div>""" + crv + """
<div class="line"><span class="lbl t">Records</span> Buffalo&rsquo;s for the date: 59 in 1971; 3 in 1968 and 1977. A year ago: 37 and 25, with 2.2 inches of snow.</div>
<div class="touch-head" style="margin-top:1.1rem">This week</div>
<div class="strip5">
  <div><div class="d">Thu</div><div class="i">&#9729;</div><div class="h">47</div><div class="w">mostly cloudy</div></div>
  <div><div class="d">Fri</div><div class="i">&#127782;</div><div class="h">43</div><div class="w">showers?</div></div>
  <div><div class="d">Sat</div><div class="i">&#127780;</div><div class="h">46</div><div class="w">mostly sunny</div></div>
  <div><div class="d">Sun</div><div class="i">&#127782;</div><div class="h">54</div><div class="w">p.m. showers?</div></div>
  <div><div class="d">Mon</div><div class="i">&#127783;</div><div class="h">52</div><div class="w">rain</div></div>
</div>
<div class="touch-head" style="margin-top:1.1rem">Around us &middot; at dawn</div>
<div class="towns">
  <div class="town"><div class="n">North Tonawanda</div><div class="t">32<sup>&deg;</sup></div><div class="d">Mostly clear<br>high 47&deg;</div></div>
  <div class="town"><div class="n">Dunkirk</div><div class="t">41<sup>&deg;</sup></div><div class="d">Cloudy<br>high 48&deg;</div></div>
  <div class="town"><div class="n">Scottsville</div><div class="t">30<sup>&deg;</sup></div><div class="d">Fog<br>high 48&deg;</div></div>
</div>
<div class="towns lakes">
  <div class="town"><div class="n">Lake Erie</div><div class="t">48<sup>&deg;</sup></div><div class="d">water off Buffalo &middot; Thu</div></div>
  <div class="town"><div class="n">Lake Ontario</div><div class="t">46<sup>&deg;</sup></div><div class="d">water off Rochester &middot; Wed</div></div>
</div>
""" + erie + """
<div class="line" style="margin-top:.4rem"><span class="lbl t">Snow so far</span> since July 1, through Wednesday. Zero, and none in the next two days.</div>
<div class="towns snow"><div class="town"><div class="n">North Tonawanda</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 11.3"</div></div><div class="town"><div class="n">Orchard Park</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.0"</div></div><div class="town"><div class="n">Dunkirk</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 15.0"</div></div><div class="town"><div class="n">Scottsville</div><div class="t">0.0<sup>"</sup></div><div class="d">normal 14.4"</div></div></div>
<h2 class="sec">The Almanac Sky</h2>
<div class="wxrow">
  <div class="wxc"><div class="k">Moon</div><svg class="moonmini" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#1c2128" opacity=".25"/><path d="M50 4 A46 46 0 0 1 50 96 A43.6 46 0 0 0 50 4Z" fill="#e9eef2"/></svg><div class="s">3% lit</div></div>
  <div class="wxc"><div class="k">Sunrise</div><div class="v">7:35</div><div class="s">a.m.</div></div>
  <div class="wxc"><div class="k">Daylight</div><div class="v">9h 5m</div><div class="s">1 min less</div></div>
</div>
<p class="skynote"><b>Tonight:</b> A thin crescent moon low in the southwest after sunset, down by about a quarter to six, if the clouds give it a gap. Saturn is the bright one high in the south early evening; Jupiter comes up around 10. Full Cold Moon Wednesday, Dec. 23.</p>
<div class="touch-head">The Stars &middot; for fun</div>
<div class="stars slim">
<div class="star"><span class="sgn">Aries</span> <span class="who">Kaylani, Luka</span><br>A bossy moon. Somebody tells you how to hang the lights. Let them, then fix it later.</div>
<div class="star"><span class="sgn">Cancer</span> <span class="who">Gregg</span><br>The moon sits across from you. Joanne&rsquo;s about to tell Margo everything.</div>
<div class="star"><span class="sgn">Leo</span> <span class="who">Leah, Tommy</span><br>The moon ignores you. Leah, white lights. Tommy, you&rsquo;ve said nothing all week.</div>
<div class="star"><span class="sgn">Virgo</span> <span class="who">Derek, Joanne</span><br>A friendly moon. A good day to answer a nosy question honestly.</div>
<div class="star"><span class="sgn">Scorpio</span> <span class="who">Ariel, Claire, Garret</span><br>A helpful moon. Ariel, it still won&rsquo;t help the inflatable.</div>
</div>
<h2 class="sec">Coming Up</h2>
<div class="calbox"><div class="calrow"><div class="cd">Tonight</div><div>Vikings at Patriots, 8:15 (Sunday Tax opener)</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Jets vs. Broncos, 1:00</div></div>
<div class="calrow"><div class="cd">Sun 13</div><div>Bills at Packers, 8:20</div></div>
</div>
<h2 class="sec">On This Day</h2>
<p><b>1901.</b> The first Nobel Prizes were handed out in Stockholm, in physics, chemistry, medicine, literature and peace, five years to the day after Alfred Nobel died, HISTORY.com recounts. Nobel made his fortune on dynamite, which he named from the Greek word for power. When his brother died, French newspapers mistook him for Alfred and ran his obituary under the headline &ldquo;The merchant of death is dead.&rdquo; His will left most of his fortune to reward those who &ldquo;conferred the greatest benefit on mankind,&rdquo; which is widely believed to reflect regret over the deadly uses of his inventions.</p>
<h2 class="sec">Question of the Day</h2>
<div class="qotd">The more of me there is, the less you see. What am I? <i>Answer below the fold.</i></div>
<div class="dbl"><div class="a"></div><div class="b"></div></div>
<div class="colo"><div class="s" style="margin-bottom:8px"><b>Question of the Day:</b> Darkness.</div>
<div class="s">Forecast, lake temperatures and radar per NWS Buffalo &middot; Niagara Falls, Dunkirk and Rochester stations &middot; Lake Erie levels and wind per NOAA &middot; normals from NOAA &middot; sky computed for 14120 &middot; headlines via CBS News, Marijuana Moment, Cannabis Business Times, WKBW, WGRZ, the Niagara Gazette, the Dunkirk Observer, Page Six, Rolling Stone, Billboard &middot; football via ProFootballTalk, Buffalo Rumblings &middot; On This Day per HISTORY.com &middot; snow and records via ACIS</div>
<div class="ask"><a href="https://tally.so/r/rjxDpl">Send something to the paper</a> &middot; <a href="https://tally.so/r/obWNYP">Log a migraine</a> &middot; <a href="https://tally.so/r/EqxJpo">Ask Margo</a> &middot; <a href="https://tally.so/r/gbGYaN">Today&rsquo;s Poll</a></div>
<div class="sig">&mdash; Margo</div><div class="orn">&#10052; &#10054; &#10052;</div></div>"""
body=pre+news+alm
ed={'date':D,'no':169,'body_html':body,'plate_path':'/home/claude/plate169.jpg','plate_caption':"The Federal Reserve’s Eccles Building in Washington; file photo. Photo: Federal Reserve, public domain",'headline':'The Fed raises rates · Hemp ban starts Friday · Gray, 47'}
for p in ['/home/claude/edition-2026-12-10.json',S+'data/edition-2026-12-10.json']:
    json.dump(ed,open(p,'w'),ensure_ascii=False)
print('ok',bool(erie))
