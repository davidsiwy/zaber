from obory_video import u_nas
import reklamy90
from pages import page, ul, ol, vyber, RULES_EN_LIST as RULES_LIST, REEL_RULES_EN as REEL_RULES
from kusy import tab, calc

NOVE = '2026-12-26'
A = lambda u, t: f'<a href="{u}" target="_blank" rel="nofollow noopener">{t}</a>'

E = dict(lang='en')
PLANS = 'Plans start at $89 a month and your first video is free, no card needed.'


def link(slug, text):
    return f'<a href="/en/{slug}/">{text}</a>'


# ---------- industries ----------

page('video-ads-for-restaurants',
     'Video ads for restaurants and cafes: what to film and how | Reklo',
     'How to make a restaurant or cafe video ad that fills tables. What to film on your phone, how long it should be and what to promote. Real ad examples.',
     'Video ads for restaurants and cafes',
     'A pretty photo of a plate does not fill a table on Friday night. A video that shows in fifteen seconds why people should come today can. Here is exactly what to film, how to edit it and what to promote so it brings guests, not just likes.',
     f'''<h2>Why food photos are not enough</h2>
<p>People see hundreds of food photos a day on Instagram and Facebook. A photo shows what the plate looks like, but not why someone should come to you. A video has fifteen seconds to show three things a photo cannot: the atmosphere, the person who cooks, and the moment a guest takes the first bite.</p>
<p>We took apart 31 ads for Vista Resort, our own hotel and restaurant. More people clicked on the ones where someone talks to the camera with some life in their voice and from their own experience. Montages of pretty shots set to music, with nobody speaking, did worst.</p>
<h2>What to film in a restaurant on your phone</h2>
{ul(['<b>The chef or owner</b> saying in one or two sentences what is on today and why it is good. No acting needed, just talk like you would to a guest.',
     '<b>Plating up close</b>: a plate leaving the pass, wine being poured, steam from soup. The perfect first second of an ad.',
     '<b>The room filling up.</b> People go where people already are. An empty restaurant in an ad puts them off.',
     '<b>A guest tasting</b> and their reaction. Always ask first.',
     '<b>The way in</b>: the entrance, the window, the sign, so people know where to find you.'])}
<p>Film vertically. By a window during the day, in the warm light of the room at night, never under kitchen fluorescents. Ten short clips of five to ten seconds are enough for a month of ads.</p>
{u_nas('restaurace', 'en')[0]}
<h2>What to promote</h2>
{ul(['<b>Lunch specials</b> for nearby offices, targeting a mile or two around you.', '<b>Weekend brunch or a tasting night</b> people can book online or by phone.', '<b>Gift cards</b> before Christmas, Valentine’s Day and Mother’s Day.', '<b>Private events and parties.</b> One booking of the whole room can match several ordinary nights.'])}
{u_nas('restaurace', 'en')[1]}
<!--videa-->
<h2>How many versions you need</h2>
<p>One video running for a month is a gamble. Facebook and Instagram reward ads that differ from each other. For company parties, Vista Resort has three videos from the same shoot: one sells the experience in the forest, one the privacy of having the whole restaurant, one the open dates in January. You can't guess in advance which will bring the most leads. So they run side by side and the budget goes to the one that does. Next step: {link('how-to-make-a-facebook-ad', 'how to make a Facebook ad')}.</p>''',
     [('How much does a restaurant video ad cost?', 'Freelance editors charge $50 to $250 for a short video made from your footage, a service with filming around $1,750 a month. ' + PLANS),
      ('Do I need a professional camera?', 'No. A phone is enough. In our ads, videos that looked like they were filmed on a phone stopped more people than polished production.'),
      ('How long should a restaurant ad be?', 'Between 12 and 25 seconds. A Reel or TikTok on your profile can run up to a minute if it shows a whole process and somebody talks through it.')],
     videos=['restaurace', 'vecirek', 'vouchery'], kind='obor', label='Restaurants and cafes', alt='reklamni-videa-pro-restaurace', **E)

page('video-ads-for-salons',
     'Video ads for beauty salons, hair salons and spas | Reklo',
     'How to make a video ad for a beauty salon, hair salon or spa that fills empty slots. What to film on your phone, before and after, and what to avoid.',
     'Video ads for salons and spas',
     'An empty Wednesday afternoon slot is lost revenue. A video that shows a transformation, and the person clients will look forward to seeing, helps you fill it without a discount. Here is what to film and how to edit it.',
     f'''<h2>What sells in a salon</h2>
<p>Clients do not choose a salon by its price list. They choose it based on whether they trust they’ll leave happy. Video shows that in two ways: the result and the person. The result is the before and after. The person is you or your colleague.</p>
<p>That is why the ad for Vista Resort spa vouchers opens with a situation viewers recognize, not with a treatment. Not "60-minute hot stone massage", but "Know someone who has time for everyone except themselves?"</p>
<h2>What to film on your phone</h2>
{ul(['<b>Before and after.</b> Same angle, same light, same distance, so the difference is obvious.', '<b>Close-ups of the work</b>: hands, scissors, brush, hair or skin texture. An ideal first second.', '<b>You or a colleague</b> saying in a sentence or two who the treatment is for and what it does.', '<b>The client\'s reaction</b>, with their consent.', '<b>The salon itself</b> and the welcome, so people know where they are going.'])}
{u_nas('salony', 'en')[0]}
<h2>Common mistakes</h2>
{ul(['<b>A price list filling the screen.</b> Big on-screen text hides the work people stopped to see. Say the price or put it in a short caption.', '<b>Full-volume music from the first second.</b> It drowns out what you say and gives the ad away.', '<b>A transformation with no context.</b> A before and after alone does not say who did it or why. Add a few words from the person who was there.', '<b>Stock photos.</b> People can tell it is not your salon.'])}
{u_nas('salony', 'en')[1]}
<!--videa-->
<p>Once you have the footage, Reklo cuts several versions, scores each one and tells you what to film next. To launch it, see {link('how-to-make-a-facebook-ad', 'how to make a Facebook or Instagram ad')}.</p>''',
     [('Can I promise how a client will look?', 'No. Meta rejects ads that promise unrealistic results or make people feel bad about how they look. Show a real client and say exactly what you did.'),
      ('Does before and after work on Facebook?', 'Yes for hair, nails and makeup, if the change is quick to see and both shots are from the same angle. For cosmetic procedures Meta restricts before-and-after pictures. Best with a comment from the person who did the work.'),
      ('Do I have to be in the ad?', 'No, but it helps. A person talking naturally lifted click-through in all our brands.')],
     videos=['vouchery', 'tasker-recenze'], kind='obor', label='Salons and spas', alt='reklamni-videa-pro-salony', **E)

page('video-ads-for-ecommerce',
     'Video ads for online stores that actually sell | Reklo',
     'How to make product video ads that sell on Facebook, Instagram and TikTok. Lessons from Magu, a store that gets about 10,000 orders a month from ads.',
     'Video ads for online stores',
     'A product on a white background is easy to scroll past on Instagram today. What gets people to click is a person talking about the product from their own experience. That is how the Magu store gets about 10,000 orders a month from ads.',
     f'''<h2>Why product photos are not enough</h2>
<p>People look at product photos when they are already shopping. In a Facebook or Instagram feed they are not. They are scrolling and you have a few seconds to stop them and convince them they want this. A person and a situation can do that. A product on white cannot.</p>
<p>Magu sells kombucha and other drinks. Its ads do not open with ingredients but with a situation: an evening when you do not want alcohol but want something good. The product comes later, as the answer. In the 42 Magu videos we took apart, the ones that showed the product in the first second stopped fewer people.</p>
<h2>What to film on your phone</h2>
{ul(['<b>The product in hand and in use</b>, not lying on a table.', '<b>A person saying in one sentence what problem it solved.</b> The owner, a colleague or a customer.', '<b>Unboxing.</b> The first moment a customer will experience.', '<b>A close-up of the texture, taste or feature</b> people buy it for.', '<b>The moment it makes sense</b>: an evening at home, a morning at work, a trip.'])}
{u_nas('eshopy', 'en')[0]}
<h2>How many versions to run</h2>
<p>At least three angles: the problem it solves, the joy of the product and a seasonal occasion such as Christmas. Run them side by side and after a few days keep the ones Meta can put money into without the cost per purchase going up.</p>
{u_nas('eshopy', 'en')[1]}
<!--videa-->
<h2>Watch out for</h2>
{ul(['<b>Measure purchases, not views.</b> Without the Meta Pixel or Conversions API you do not know which ad sells. More in our guide on ' + link('how-to-make-a-facebook-ad', 'how to make a Facebook ad') + '.', '<b>The price after the problem.</b> And do not count on a discount. Whether the video mentioned one made no difference in our ads.', '<b>Too much text.</b> Product descriptions belong on your site, not over the video.'])}''',
     [('How much does a product video cost?', 'Editing one short video from your own footage costs $50 to $250, and a monthly service with filming starts around $1,750. ' + PLANS),
      ('Do I need an influencer?', 'Not necessarily. In our ads it didn’t matter how good-looking or well dressed the person was. What mattered was a lively voice and their own experience, and an owner or a colleague has both.'),
      ('Does it work for TikTok?', 'Yes. Reklo prepares 9:16 for Reels, Stories and TikTok and 4:5 for the Facebook and Instagram feed.')],
     videos=['magu-julie', 'magu-nikola', 'magu-tereza'], kind='obor', label='Online stores', alt='reklamni-videa-pro-e-shopy', **E)

page('video-ads-for-home-services',
     'Video ads for cleaning, trades and home services | Reklo',
     'How to make a video ad for a cleaning company, contractor or home service business that brings in leads. What to film on the job and how to edit it.',
     'Video ads for home services',
     'People choose a contractor by whether they trust them. A video from a real job, with the person who does the work, builds that trust in fifteen seconds. That is how the cleaning app Tasker wins customers.',
     f'''<h2>What sells in services</h2>
<p>With a service the customer cannot touch the product. They buy a promise that the job will be done well and the person who shows up will be decent and reliable. Video shows that fastest: a real person, a real job, a real result.</p>
<p>Tasker runs three kinds of ads: a person filmed on a phone in the car on the way to a job, a customer review with before and after shots, and fast close-ups of the work.</p>
<h2>What to film on the job</h2>
{ul(['<b>Before and after</b>, from the same spot and angle.', '<b>You or a colleague at work</b> and one sentence into the camera about what you are doing and why.', '<b>Details of the craft</b>: a joint, a surface, a clean corner. An ideal first second.', '<b>A happy customer</b>, with their consent. One line from them beats ten of yours.', '<b>The drive to the job</b>, the van, the tools. It shows you are a real business.'])}
{u_nas('remesla', 'en')[0]}
{u_nas('remesla', 'en')[1]}
<!--videa-->
<h2>When you have no time</h2>
<p>On a job, two minutes with your phone is enough: one shot before, a few details while working, one after, and if possible one line from the customer. In a month you have material for ten ads.</p>''',
     [('Should I say the price in the ad?', 'At least a starting price. People who cannot afford it will not call, and you save yourself the trips.'),
      ('Where should I run it?', 'For local services, start with Facebook and Instagram ads aimed at the area you serve. Reklo prepares both formats.'),
      ('Can I show customers?', 'Only with their consent. Ask on the spot and get it in writing by message.')],
     videos=['tasker-auto', 'tasker-recenze', 'tasker-detaily'], kind='obor', label='Home services', alt='reklamni-videa-pro-remeslniky', **E)

# ---------- guides ----------

page('how-to-make-a-facebook-ad',
     'How to Make a Facebook or Instagram Ad, Step by Step | Reklo',
     'How to make a Facebook or Instagram ad in Ads Manager: which objective to pick, budget, audience, placements and sizes, how to pay, and when boosting is enough.',
     'How to make a Facebook ad',
     'A small business can set up a Facebook ad in an afternoon, and the same ad runs on Instagram too. Here is the whole process in Ads Manager, from the objective to payment, including the mistake that cost us the most money.',
     f'''<h2>What you need</h2>
{ul(['<b>A Facebook Page</b> for your business. Ads run in its name, not from your personal profile.', '<b>A business portfolio</b> at business.facebook.com. It holds your Page, your Instagram account, the ad account and access for colleagues.', '<b>An ad account</b> in your currency and time zone. You cannot change either one later.', '<b>A card or PayPal.</b>', '<b>Tracking on your website</b> if you want purchases or leads. That is what the <a href="/en/meta-pixel/">Meta pixel</a> is for.', '<b>Three to five videos or images</b> that are really different from each other.'])}
<h2>How Ads Manager is built</h2>
<p>You will find it at adsmanager.facebook.com. It looks like a cockpit, but a small business needs only a corner of it. Everything has three levels:</p>
{tab(('Level', 'What it decides', 'How many'), [('Campaign', 'the objective: sales, leads, awareness', 'one for each offer'), ('Ad set', 'budget, place, dates, what counts as a result', 'one'), ('Ad', 'video, text and button', 'three to five')])}
<h2>Which objective to pick</h2>
{tab(('You want', 'Objective', 'Watch out for'), [('Online sales', 'Sales with the Purchase event', 'Never Add to cart. For one online store that made a purchase five times more expensive'), ('Leads and bookings', 'Leads', 'A form on your website brings fewer people than a form on Facebook, but they mean it more'), ('Messages', 'Engagement, with messaging apps as the destination', 'Only if you have time to answer'), ('People nearby to know you', 'Awareness', 'Measure reach, not clicks')])}
<h2>Your first ad, step by step</h2>
{ol(['Click <b>Create</b> and pick the objective from the table.', 'Set a <b>daily budget</b>. To start, enough for five to ten results a week.', 'Choose the <b>location</b>. For a local business, the area people really come from, not the whole state.', 'Leave age and interests alone. Meta finds people by watching who responds to the ad.', '<b>Keep placements automatic.</b> The ad then runs on Facebook and Instagram, in the feed, Reels and Stories.', 'Upload <b>three to five different videos</b>, vertical 9:16 plus a 4:5 version for the feed. Add a short <a href="/en/ad-copy-examples/">text</a> and a button such as Book Now or Shop Now.', 'Check that pixel tracking is on and publish.', 'Review usually takes up to 24 hours. Then leave the ad alone for a week, because every bigger change resets the learning.'])}
<h2>Is the Boost button enough?</h2>
<p>Boosting a post takes a minute, but it cannot optimize for purchases or run several videos side by side. It is fine for an event this weekend or a post that already did well. The details are in {link('boost-post-vs-ad', 'boost post vs ad')}.</p>
<h2>The same ad on Instagram</h2>
<p>Connect your professional Instagram account to the business portfolio and the campaign above runs there too. These are the places where people see it:</p>
{tab(('Placement', 'Size', 'Who sees it there'), [('Reels', '1080 × 1920', 'people flipping through videos by strangers'), ('Stories', '1080 × 1920', 'people watching stories by friends'), ('Feed', '1080 × 1350', 'people scrolling through posts'), ('Explore', '1080 × 1350', 'people looking for something new')])}
<p>On Instagram your ad sits right next to videos from friends. In our campaigns, videos that looked like they were filmed on a phone stopped more people for all three brands. Two more things matter there:</p>
{vyber('en', 4, 6)}
<h2>What it costs and how to pay</h2>
<p>You pay for impressions and set the budget yourself. A thousand impressions cost online stores in the US $16.08 on average (Lebesgue, 2026). You pay by <a href="https://help.instagram.com/1522953744580283" target="_blank" rel="noopener">card or PayPal</a>, and Meta charges you as you spend. If you boost inside the iPhone app, Apple keeps <a href="https://help.instagram.com/898715828241123" target="_blank" rel="noopener">30 percent of the payment</a>, so pay in a browser or in Ads Manager instead. More numbers and a calculator are in {link('instagram-ads-cost', 'how much Facebook and Instagram ads cost')}.</p>
<h2>What decides the result</h2>
<p><b>The right campaign objective.</b> This was the biggest difference in all our data. For one online store we compared, in the same months, campaigns set to purchases with campaigns set to add to cart. Out of more than 2,000 purchases in total, the ones from the latter cost five times as much, for the same products. Meta finds exactly the people you ask for.</p>
<p><b>Several different videos.</b> Within a campaign, Meta evens out the cost per purchase between videos. You do not recognize a better video by a cheaper purchase, but by how much money Meta can put behind it before the price climbs. A weak one stalls after a few dollars.</p>
<p><b>What is in the video.</b> Vista Resort, Tasker and Magu have put more than $13 million into ads. We took 90 of their videos apart in detail and wrote down {link('what-sells-in-video-ads', 'ten rules')}. Five held for all three brands, the rest are weaker signals and experience. These four are decided before you start filming:</p>
{vyber('en', 0, 1, 2, 3, odkaz=False)}
<!--videa-->
<h2>What to watch in Ads Manager</h2>
<p>Open Columns, choose Customize and keep results, cost per result, amount spent, link <a href="/en/click-through-rate/">click-through rate</a>, frequency and 3-second plays. What they say together, and when to stop an ad, is in {link('why-facebook-ads-are-not-working', 'why Facebook ads are not working')}.</p>
<h2>Settings to leave alone</h2>
{ul(['<b>Advantage+ enhancements for video.</b> Go through them and turn off the ones that add music or change your text.', '<b>Manual bids.</b> They make no sense until you have dozens of results a week.', '<b>Ten ad sets at $3 each.</b> The budget gets spread too thin and none of them learns anything.'])}
<h2>Common mistakes</h2>
{ul(['Engagement or Awareness as the objective when you want to sell.', 'One video running all month.', 'A narrow audience built from ten interests.', 'A horizontal video that shrinks to a strip on a phone.', 'Changes every day, so the campaign never learns.'])}''',
     [('How much does a Facebook ad cost?', 'You set the budget yourself. A thousand impressions cost US online stores $16.08 on average, so $100 shows your ad about 6,200 times.'),
      ('Do I need separate ads for Facebook and Instagram?', 'No. One campaign in Ads Manager runs on both, and Meta moves the money to wherever a result is cheaper.'),
      ('Boost or Ads Manager?', 'Ads Manager for sales and leads. Boosting is simpler but cannot run several videos side by side or optimize for purchases.'),
      ('What video format should I use?', 'Vertical 9:16 for Reels and Stories and 4:5 for the feed.'),
      ('How many ad versions should I run?', 'Three to five different videos in one ad set. Meta then spends more on the ones people respond to.'),
      ('Do I need an agency?', 'Not for setup. If you mostly need videos, you can make them from phone footage with Reklo.')],
     videos=['vouchery', 'tasker-auto', 'magu-julie'], label='How to make a Facebook ad', alt='jak-udelat-reklamu-na-facebooku', updated=NOVE,
     short=['Ads are made in Ads Manager at adsmanager.facebook.com, and one ad runs on both Facebook and Instagram.', 'To sell, choose the Sales objective with the Purchase event. For services, choose Leads.', 'One campaign, one ad set, three to five different videos and a week without changes.', 'On an iPhone, do not pay for a boost inside the app. Apple keeps 30 percent.'],
     rel=['instagram-ads-cost', 'why-facebook-ads-are-not-working', 'boost-post-vs-ad'], **E)

page('how-to-make-reels-for-business',
     'How to Make Reels for Business: What Keeps People Watching',
     'How to film Reels for a business on your phone. Measured on 2,469 Snapchat videos and 104,000 TikTok captions: what keeps people watching and what to write.',
     'How to make Reels for your business',
     'A Reel is not a short ad. An ad has to sell, a Reel has to be watched to the end by a stranger and sent to somebody. We used thousands of short videos to measure what keeps people watching and what makes no difference. They come from Snapchat and TikTok, because Instagram does not publish watch time.',
     f'''<h2>How we found out</h2>
<p>Instagram tells nobody how long people watch other people's videos. So we took short videos from places where that is known, and posts by American businesses on TikTok. Reels work in a similar way, because they are shown mostly to people who don’t follow you. But you will only know for sure on your own profile.</p>
{ul(['<b>2,469 short Snapchat videos where we know how long people watched.</b> All of them had over two thousand views. A computer measured their cuts, length, light, colors, movement, sound, what is in the picture and how pretty it is. We scored 240 of them, picked at random, one by one and blind, without knowing the result.', '<b>119 videos of eleven small companies</b> on TikTok: their hits against their ordinary videos.', '<b>103,983 TikTok posts by 4,198 local businesses in the US</b>: what the caption does. Every business was compared only with itself.', '<b>21,535 TikTok posts filmed at hotels and spas in the US</b>: what people share and what they save.'])}
<h2>What keeps people watching</h2>
{REEL_RULES}
<table><thead><tr><th>How many videos held people</th><th>If yes</th><th>If not</th></tr></thead><tbody>
<tr><td>There is something to wait for from the start</td><td>79%</td><td>22%</td></tr>
<tr><td>There is a short title</td><td>77%</td><td>28%</td></tr>
<tr><td>You hear something from the first second</td><td>63%</td><td>36%</td></tr>
</tbody></table>
<p class="note">Held means that the video was in the third with the longest watch time, not in the third with the shortest. If something did not matter, it would come out at about 50%. Sound is measured on 2,469 videos, the first two rows on 240.</p>
<h2>Show it being made, not finished</h2>
<p>What you film makes a big difference. Work, cleaning or cooking held people more often than the finished result. Hands in the shot are not enough though, people have to see something change:</p>
<table><thead><tr><th>What is in the picture</th><th>How many videos held people</th></tr></thead><tbody>
<tr><td>A workshop, a construction site, a craft</td><td>73%</td></tr>
<tr><td>Before and after</td><td>65%</td></tr>
<tr><td>Cooking, hands in the kitchen</td><td>60%</td></tr>
<tr><td>Cleaning</td><td>60%</td></tr>
<tr><td>Hands making or repairing something</td><td>53%</td></tr>
<tr><td>A finished interior</td><td>48%</td></tr>
<tr><td>A close-up of finished food</td><td>37%</td></tr>
<tr><td>A selfie</td><td>29%</td></tr>
<tr><td>Landscapes and views</td><td>23%</td></tr>
</tbody></table>
<p class="note">A computer sorted the videos by what is in the picture. There are 41 to 84 of them in each row, so treat it as a direction, not an exact number.</p>
<p>Just leave the words "behind the scenes" out of the caption. Local business posts that had them got about 23 percent fewer views than the rest. Show the work, do not announce it.</p>
<h2>A pretty video and a video that keeps people watching are two different things</h2>
<p>Of the prettiest fifth of the videos 35% held people, of the least pretty fifth 63%. An ordinary picture with a strong story held people in 18 videos out of 20, pretty shots without a story in none of 11. It does not mean you should film ugly. It means that beauty cannot replace a story, and that you have to decide in advance what you want from the video.</p>
<h2>When you are a place people go to</h2>
<p>A hotel, a spa, a restaurant, a coffee shop or a venue has the easiest way to spread: telling people where to go. Among posts from hotels and spas, "hidden gem" tips were shared almost three times as often as the others (7 in a thousand views against 2.4) and saved almost twice as often. There were 82 of them, so take it as a direction.</p>
{ol(['The first picture is the strongest one you have, best with a person in it.', 'With it, one short line a stranger would not expect: "This coffee shop used to be a pharmacy."', 'Then four to six shots of about two seconds. Each shows one more thing people would enjoy there.', 'At the end the name and the town, so people know where to go.'])}
<h2>Do not act anything out</h2>
<p>A made-up dialogue written over pretty shots ("Customer: It makes a funny noise. Us: That is the engine.") fools nobody and it is embarrassing. The same goes for a joke that does not happen in the shot. Write one true line about what can really be seen and leave the rest to the picture. A funny video only works when something funny really happened.</p>
<h2>What hardly matters</h2>
<p>The number of cuts, the length up to a minute, light and colors. Videos without a single cut held people in 47% of cases, videos with eight or more cuts in 56%. Length mattered only a little: videos under seven seconds held people in 43% of cases, videos between half a minute and a minute in 55%. So neither fast editing nor an expensive camera can replace a story.</p>
<h2>Why one video takes off and another does not</h2>
<p>Whether people will watch a video to the end can be told quite well in advance. Whether this one will be seen by a thousand or a million people, hardly. When we compared the hits of eleven small companies with their ordinary videos, a strong start and a reason to send it on helped only a little, and the data could not explain the rest. So film regularly and do not judge by one video.</p>
<h2>What to write in the caption</h2>
<p>The same business got 17% fewer views when the caption asked for a reaction ("comment", "tag") and a few percent fewer when it was longer than 400 characters. For local businesses, a question or a sale made no clear difference. A specific tip did help: 14% more views. All the numbers are in our study of {link('what-works-for-local-businesses-on-social-media', 'what works for local businesses')}. So write one short sentence that adds something to the video and, if you want people to come in, where you are. The link is on your profile.</p>
<h2>When you want a brand, not a hit</h2>
<p>A hotel, an architect or a studio often does not care about chasing views. They want people to remember what it feels like at their place. That is a different video and it is measured differently:</p>
{ul(['<b>One feeling.</b> Calm after arrival, care, pride in the craft. Throw out what does not serve it.', '<b>A person, a place and a small event.</b> Somebody lays the table, turns on the light and leaves. A parade of pretty details is not enough.', '<b>Hardly any words.</b> Three short lines at most, calm music and the sound of the place.', '<b>The same light.</b> All shots should look like one day.', '<b>Your name at the end.</b> Quietly, for two seconds, on the last picture.'])}
<p>In Reklo you choose with every order whether the posts should spread or build your brand. The same footage makes two different videos, and each has its own score.</p>
<h2>A simple 40-second script</h2>
{ol(['0 to 2 s: show the problem and say who the video is for.', '2 to 8 s: why it happens or what people do wrong.', '8 to 32 s: three to five steps, one shot and one sentence each.', '32 to 40 s: the finished result next to what it looked like at the start. End.'])}
<h2>Technique</h2>
{ul(['Film vertically and wipe the lens.', 'Face the window.', 'Speak close to the phone, sound matters more than picture.', 'Each clip five to ten seconds, with a few spare seconds before and after.', 'Put a short title at the start, two to seven words.'])}
<!--videa-->
<h2>How Reklo helps</h2>
<p>Upload clips from your phone and write a few lines about your business. Reklo makes Reels by these rules, ads by the rules for ads, and a script for what to film next. It also scores a Reel you already have, for free, at {link('free-ad-score', 'free score')}.</p>''',
     [('How long should a Reel be?', 'It depends on the story. 10 to 20 seconds for a place to visit or one quick answer. 25 to 70 seconds for advice or a full process with a voiceover. Length alone matters only a little: videos under seven seconds held people in 43% of cases, videos between half a minute and a minute in 55%.'),
      ('How often should I post?', 'Two or three a week is enough if you are consistent. One video with a story is a better use of your time than five pretty shots.'),
      ('Do I need trending music?', 'No. It matters more that there is sound from the very first second. And people scroll past a montage set to music without a story, whatever is playing.')],
     videos=['tasker-detaily', 'magu-julie'], label='How to make Reels', alt='jak-natocit-reels', updated=NOVE, **E)

page('tiktok-ads-for-business',
     'TikTok Ads for Business: Minimum Budget and How to Start | Reklo',
     'What TikTok ads cost at minimum, three ways to launch them, what 69,000 real TikTok ads look like and when a small business should start on Meta instead.',
     'TikTok ads for business',
     'TikTok ads need a bigger budget to get going than Instagram ads, and they do not suit everyone. Here is the official minimum, how to launch an ad and what real ones look like.',
     f'''<h2>How much TikTok ads cost</h2>
<p>You pay for impressions or clicks and set the budget yourself, but TikTok has a fixed minimum:</p>
{tab(('What', 'How much'), [('Smallest budget for one ad group', 'more than $20 a day'), ('Smallest budget for a whole campaign, if you set one', 'more than $50 a day'), ('A one-week test with one ad group', 'about $140')])}
<p class="src">TikTok's own help page on <a href="https://ads.tiktok.com/help/article/budget?lang=en" target="_blank" rel="noopener">budgets</a>, July 2026.</p>
<p>On Facebook and Instagram you can start with a few dollars a day, so if you only have money for one, start there.</p>
<h2>How to launch</h2>
{ul(['<b>TikTok Ads Manager</b> at ads.tiktok.com. Create an account, pick an objective, a location and a budget and upload a video. It works much like Meta.', '<b>Spark Ads.</b> A post you already have on your profile becomes the ad and keeps its likes and comments.', '<b>Promote in the app.</b> The simplest way. Good for views, not for sales.'])}
<p>If you want purchases or leads, install the TikTok Pixel on your website. Without it TikTok does not know who to show the ad to.</p>
<h2>How TikTok differs from Instagram</h2>
{ul(['People expect raw phone videos. A polished ad stands out in the wrong way.', 'Most people watch with the sound on, so a voice and real sound are worth more.', 'The first second decides, just as on Instagram.'])}
<h2>What to film</h2>
<p>We have not analyzed TikTok ads of our own yet. So start from what worked for us on Facebook and Instagram and test it on your own videos. Begin with these two rules:</p>
{vyber('en', 1, 7)}
<!--videa-->
<h2>Who TikTok ads are for</h2>
{ul(['<b>Yes:</b> online stores, food, cosmetics, anything with a visible transformation, hiring for entry-level jobs.', '<b>Probably not yet:</b> local services with older customers, or a total budget under $300 a month. Start with a <a href="/en/how-to-make-a-facebook-ad/">Facebook and Instagram ad</a> instead.'])}''',
     [('What is the minimum budget for TikTok ads?', 'More than $20 a day for one ad group. If you set a budget for the whole campaign, it must be more than $50 a day.'),
      ('How long should a TikTok ad be?', 'Among 69,000 paid ads we looked at, the usual length was 34 seconds and the middle half ran 19 to 57 seconds. That is what companies run, not proof of what sells best.'),
      ('Can I use the same video as on Instagram?', 'Yes. Upload the original file from your phone, not a downloaded copy with a watermark.')],
     videos=['tasker-auto', 'magu-nikola'], label='TikTok ads', alt='reklama-na-tiktoku', updated=NOVE,
     short=['One ad group needs more than $20 a day, a campaign budget more than $50 a day.', 'Count on about $140 for a one-week test.', 'With a small budget, start on Facebook and Instagram.'],
     rel=['how-to-make-a-facebook-ad', 'reels-vs-tiktok', 'instagram-ads-cost'], **E)

page('how-to-film-an-ad-on-your-phone',
     'How to Film a Video Ad on Your Phone, With a Script | Reklo',
     'How to film a video ad on your phone that makes people stop: camera settings, where to stand, a 20-second script and which clips every business should get.',
     'How to film a video ad on your phone',
     'You do not need a film crew for a good ad. All you need is a phone, ten minutes and a plan for what to film. Here are the settings and a script. The filming rules come from 90 ads by Vista Resort, Tasker and Magu.',
     f'''<h2>Why people stop for a phone video</h2>
<p>On social media people follow people, not ads. When we took apart 90 of our own ads, the ones that looked like they were filmed on a phone stopped more people for all three brands. Polished production read as an ad. So it does not come down to money for a shoot. The numbers are in {link('what-sells-in-video-ads', 'what sells in video ads')}.</p>
<h2>What to keep in mind while filming</h2>
<p>Of the ten rules that came out of our campaigns, three are about filming itself:</p>
{vyber('en', 1, 4, 7)}
<h2>Phone settings</h2>
{ul(['Film vertically, 9:16.', 'Wipe the lens. A greasy fingerprint can blur the whole video.', 'Face the window, not away from it.', 'Keep the microphone close. A cheap lapel mic helps, because sound matters more than picture.', 'Lock exposure and focus by tapping and holding on the screen.', 'Each clip five to ten seconds, with spare seconds before and after.'])}
<h2>A simple 20-second script</h2>
{ol(['0 to 1 s: a detail in motion, quiet.', '1 to 6 s: a person states a problem or situation the customer knows.', '6 to 8 s: what you offer and what makes it different.', '8 to 18 s: show it in practice.', '18 to 20 s: one line on what to do.'])}
<!--videa-->''',
     [('What phone do I need?', 'Any recent one. Light and sound make the difference, not the model.'),
      ('Should I add music?', 'Quiet background music yes, but not instead of a voice and not at full volume in the first second.'),
      ('How many clips should I film?', 'Four to six good clips for one ad, ten to twenty for a full set of versions.')],
     videos=['tasker-auto', 'vouchery', 'magu-julie'], label='How to film an ad on your phone', alt='jak-natocit-reklamu-na-mobil', **E)

page('free-ad-score',
     'Free Ad and Reel Score With 3 Fixes in Minutes | Reklo',
     'Upload an ad or a Reel and get a free score with three specific fixes. Ads are scored by what 90 of our own taught us, Reels by what keeps people watching.',
     'Score your ad or Reel for free',
     'Got an ad that is not working or a Reel nobody sees and do not know why? Upload it and within minutes you see a score and three specific fixes, ranked by how much they will help.',
     f'''<h2>What you get</h2>
{ul(['<b>A score from 0 to 100</b>: for an ad whether it stops people and makes them click, for a Reel whether they watch it to the end and send it on.', '<b>A breakdown</b> that shows what holds the video back most.', '<b>Three fixes</b>, each one specific sentence.', 'The result by email too.'])}
<h2>How we score ads</h2>
<p>We look at the story, the person talking, one concrete benefit, the topic, the first second, when the offer comes, how much text is on screen, the setting and light, the sound at the start, the length and the ending. The rules come from more than $13 million of our own campaigns, with 90 videos taken apart in detail, and are described in {link('what-sells-in-video-ads', 'what sells in video ads')}.</p>
<h2>How we score Reels and TikToks</h2>
<p>What works in an ad often hurts a Reel. That is why Reels have their own scale. We tested it blind on 240 Snapchat videos picked at random from the third people watched longest and the third they watched least. In the quarter with the lowest score, 7% of videos held people. In the quarter with the highest score, 80% did. How we measured it is in our guide on {link('how-to-make-reels-for-business', 'how to make Reels')}.</p>
{REEL_RULES}
<h2>How we score brand Reels</h2>
<p>Sometimes it is not about views but about the impression. Mark such a video as a brand Reel. We look at the first picture, light and color, rhythm, restraint, whether there is a person, a place and a small event in it, and whether you can tell whose it is.</p>
<h2>How it works</h2>
{ol(['Sign in with your email, no password needed.', 'Say whether it is an ad, a Reel or a brand Reel and upload the video, up to 3 minutes and 300 MB.', 'Within minutes you see the score and fixes. Three videos are free.', 'If you like, Reklo makes a better version of it with one click. The first one is free.'])}''',
     [('Is it really free?', 'Yes, three videos free and no card. You only pay if you want Reklo to edit your ads for you.'),
      ('What happens to my video?', 'We keep it for up to 7 days so you can make a better version of it with one click. Then we delete it and keep only the result.')],
     cta='score', label='Free ad and Reel score', alt='hodnoceni-reklamy-zdarma', **E)

# ---------- data and costs ----------

page('what-sells-in-video-ads',
     'What Sells in Video Ads: 90 Ads Taken Apart | Reklo',
     'We took apart 90 video ads by a resort, a cleaning app and an online store: what goes with stopping and clicking, what with cost, and what never mattered.',
     'What sells in video ads',
     'We took 90 video ads from our three brands and wrote down what is in each one: who talks, how it opens, when the offer comes, how much text is on screen. Then we compared that with how many people stopped, clicked and bought. Here are the numbers, including the ones that did not work out for us.',
     f'''<h2>What we measured</h2>
<p>Magu is an online drinks store (42 videos), Vista Resort a hotel with a spa and a restaurant (31) and Tasker a home cleaning app (17). Together these companies have put more than $13 million into ads, and we took 90 videos apart in detail. A program measured the cuts, motion, colors, contrast, voice and on-screen text, and 31 more things were noted for each video separately.</p>
<p>Each video is compared only with other videos of the same brand. One brand has few of them, so a single number means nothing. We keep only what pointed the same way for all three.</p>
<h2>What went with stopping and clicking</h2>
{reklamy90.tabulka('en')}
<p class="src">Rank correlation within each brand. Zero means no link to the result, plus or minus one means it decides the result completely. A value around 0.3 is a modest link, and it counts here only because all three brands point the same way.</p>
<p>We also tried it the other way round. A model trained on two of the brands had to guess the order of videos for the third. It reached a correlation of 0.22 to 0.37 for stopping and 0.25 to 0.44 for clicks. Pure luck would give zero.</p>
<p>One caution: we tried more than thirty things, so some of these matches may be luck too. Three stand firmest: the story with a turn, the lively voice and the unpolished phone video.</p>
<h2>The video barely changes the cost per purchase</h2>
<p>This surprised us the most. The cost per purchase only needs numbers from the ad account, nobody has to take the video apart, so we could use more Magu videos here: 61. We adjusted the cost to the same month, because it moves a lot during the year. How many people a video stops has practically no link to it (0.07), neither does how long they watch (0.06), and how many click only a weak one (0.18). The differences between videos were as large as luck alone would make them.</p>
<p>Meta keeps moving money between ads until the prices even out. So you do not recognize a better video by a cheaper purchase, but by how much money it can take at the same price.</p>
<p>The campaign objective decides more than the video. In the same store account and the same months we compared campaigns set to purchases with campaigns set to add to cart, more than 2,000 purchases in total. A purchase from the add-to-cart campaigns cost five times as much.</p>
<h2>What did not matter</h2>
<p>These came out around zero: how good-looking and well-dressed the person is, how luxurious the room is, indoors or outdoors, how colorful the picture is, captions running word by word, a discount mentioned in the video and a call to action at the end. So do not wait for a better backdrop.</p>
<h2>The ten rules we edit by</h2>
<h3>Held for all three brands</h3>
{ol([RULES_LIST[i] for i in (0, 1, 5, 4, 7)])}
<h3>Weaker signals and experience</h3>
<p>These five rest on one test, on two brands or on practice. We stick to them, but we do not pass them off as measured truth.</p>
{ul([RULES_LIST[i] for i in (2, 3, 6, 8, 9)])}
<h2>What it means for a small business</h2>
{ul(['<b>You can film a good ad on your phone.</b> An unpolished phone video is the kind that stopped more people for all three brands.', '<b>Do not open with the product.</b> People need to recognize the situation first, then they care about the solution.', '<b>Set the campaign to purchases or leads.</b> It affects what you pay more than any edit does.', '<b>Do not switch a video off after one expensive week.</b> Below twenty purchases, a difference in cost is mostly luck.'])}
<!--videa-->
<h2>How to read the data</h2>
<p>This is 90 videos from three companies, not the whole market. It shows a link, not a cause: whoever has a good story may also have a better speaker. The data comes from Facebook and Instagram, and the Magu and Tasker ads are in Czech or Slovak. The score Reklo gives each video rests on the same rules, and you can run an ad you already have through it at {link('free-ad-score', 'free ad score')}.</p>''',
     [('Do these rules apply to every industry?', 'We are not sure. We only show what repeated across three companies in different industries, which is a good start, not proof. So test several versions in your field.'),
      ('Is it a guarantee?', 'No. Results also depend on your offer, targeting and budget. The rules raise the chance that people stop and click.'),
      ('Does it hold for Reels on my profile?', 'No. A Reel is there to entertain or help and follows other rules, which are in our guide on making Reels.')],
     videos=['tasker-recenze', 'magu-julie', 'vouchery'], kind='studie', label='What sells in video ads', alt='co-prodava-ve-video-reklamach', dataset='co-prodava.csv',
     short=['A story with a turn was the only thing linked to both stopping and clicking for all three brands.', 'Simply demonstrating the product and hard contrast went with worse results.', 'The video barely changes the cost per purchase. The campaign objective does: purchases, not carts.', 'It didn’t matter how good-looking the person was, how luxurious the room was or whether a discount was mentioned.'], **{**E, 'updated': '2026-12-26'})

page('how-much-does-a-video-ad-cost',
     'How Much Does a Video Ad Cost in 2027? Prices Compared | Reklo',
     'What a short video ad costs: freelance editors, monthly editing plans, UGC creators, a monthly service with filming and Reklo. Published prices with sources.',
     'How much does a video ad cost?',
     'Editing one short video from your own footage costs $50 to $250, a video from a creator around $150 to $175 and a monthly service with filming about $1,750. Here are published prices with their sources, and how many videos you really need.',
     f'''<h2>What short video ads cost</h2>
{tab(('What', 'Price', 'Source'), [('One short video edited from your footage', '$50 to $250', A('https://www.manypixels.co/blog/get-a-designer/video-editing-rates', 'ManyPixels, November 2026')), ('Editing plan, 10 short videos a month', '$600 to $799 a month', A('https://www.truefuturemedia.com/articles/short-form-video-packages-pricing', 'TrueFuture Media, December 2026')), ('8 short videos a month with a guided filming session', '$1,750 a month', A('https://www.truefuturemedia.com/articles/short-form-video-packages-pricing', 'TrueFuture Media, December 2026')), ('A video from a UGC creator', '$154 to $175 on average', 'Collabstr and Influee, 2026'), ('Up to 6 ads and 12 posts a month', '$89 a month', '<a href="/en/#cenik">Reklo</a>')])}
<p class="src">Prices published in late 2026. A film crew on site is quoted separately almost everywhere, so ask for a quote.</p>
<h2>What eight videos a month add up to</h2>
{tab(('Way', 'Eight short videos', 'What you still have to do'), [('Freelance editor', '$400 to $2,000', 'filming, picking shots, ideas'), ('Service with filming', '$1,750', 'being in front of the camera, approving'), ('Reklo, Start plan', '$159, up to 15 ads', 'a few phone clips or your website address')])}
<p>The difference is mostly in people. With an agency you get people who plan, film and pick up the phone. With Reklo you film the clips yourself. If you need actors, lights or a drone, hire a crew.</p>
<h2>Is an expensive video worth it?</h2>
<p>For the image of a brand, sometimes. For an ad it is not necessary. We took apart 90 of our own ads for three companies, and for all of them videos that looked like they were filmed on a phone stopped more people. The video itself barely changed the cost per purchase. The {link('what-sells-in-video-ads', 'campaign objective')} mattered more.</p>
<h2>Why not buy just one</h2>
<p>Nobody knows in advance which video people will pick. For a typical local business, one tenth of posts brings about 60 percent of all views. Ads work in a similar way, so we run several different videos side by side and add money to the one that can take more at the same price. Count the cost per month, not per piece.</p>
<p class="src">Views: our own analysis of 1,073 local businesses on TikTok in the US. {link('what-works-for-local-businesses-on-social-media', 'The full study')}.</p>
<h2>Questions to ask before you pay</h2>
{ul(['How many revisions are included?', 'Do I get vertical 9:16 and 4:5 versions?', 'May I run it as a paid ad, music included?', 'Do I get the raw footage too?', 'When will it be done?'])}
<h2>Reklo plans</h2>
{tab(('Plan', 'Monthly', 'Ads', 'Posts'), [('Mini', '$89', 'up to 6', 'up to 12'), ('Start', '$159', 'up to 15', 'up to 20'), ('Growth', '$289', 'up to 40', 'up to 30'), ('Scale', '$579', 'up to 100', 'up to 60')])}
<p>No commitment, and your first video is free, no card needed. What you pay Meta or TikTok for showing the ad is separate, see {link('instagram-ads-cost', 'how much Facebook and Instagram ads cost')}.</p>
<!--videa-->''',
     [('How much does it cost to edit a short video?', 'Freelancers charge $50 to $250 for a short social video made from your footage. Monthly plans bring that down to $60 to $80 each.'),
      ('Is a cheap video worse?', 'Not necessarily. In our ads, videos that looked like they were filmed on a phone stopped more people than polished production that read as an ad.'),
      ('Is ad spend included?', 'No. Reklo makes the videos, and you pay Meta or TikTok directly for showing them.')],
     videos=['tasker-auto', 'vecirek'], kind='data', label='How much a video ad costs', alt='kolik-stoji-reklamni-video', updated=NOVE,
     short=['Editing one short video from your footage costs $50 to $250.', 'A monthly service with filming starts around $1,750 for 8 videos.', 'In our ads, phone videos stopped more people than polished production.', 'Count the cost per month, not per piece.'],
     rel=['instagram-ads-cost', 'what-is-ugc', 'ai-ad-generator'], **E)

