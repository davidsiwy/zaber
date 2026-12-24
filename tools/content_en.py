from pages import page, ul, ol, RULES_EN as RULES, REEL_RULES_EN as REEL_RULES

E = dict(lang='en')
PLANS = 'Plans start at $89 a month and your first video is free, no card needed.'


def link(slug, text):
    return f'<a href="/en/{slug}/">{text}</a>'


# ---------- industries ----------

page('video-ads-for-restaurants',
     'Video ads for restaurants and cafes: what to film and how | Reklo',
     'How to make a restaurant or cafe video ad that fills tables. What to film on your phone, how long it should be and what to promote. Real ad examples.',
     'Video ads for restaurants and cafes',
     'A pretty photo of a plate does not fill a table on Friday night. A video that shows in fifteen seconds why people should come today does. Here is exactly what to film, how to edit it and what to promote so it brings guests, not just likes.',
     f'''<h2>Why food photos are not enough</h2>
<p>People see hundreds of food photos a day on Instagram and Facebook. A photo shows what the plate looks like, but not why someone should come to you. A video has fifteen seconds to show three things a photo cannot: the atmosphere, the person who cooks, and the moment a guest takes the first bite.</p>
<p>At the Vista Resort restaurant the ads that brought the most bookings and leads were the ones where someone spoke naturally to camera with the real room behind them. Polished shots set to music looked nice and sold less.</p>
<h2>What to film in a restaurant on your phone</h2>
{ul(['<b>The chef or owner</b> saying in one or two sentences what is on today and why it is good. No acting needed, just talk like you would to a guest.',
     '<b>Plating up close</b>: a plate leaving the pass, wine being poured, steam from soup. The perfect first second of an ad.',
     '<b>The room filling up.</b> People go where people already are. An empty restaurant in an ad puts them off.',
     '<b>A guest tasting</b> and their reaction. Always ask first.',
     '<b>The way in</b>: the entrance, the window, the sign, so people know where to find you.'])}
<p>Film vertically. By a window during the day, in the warm light of the room at night, never under kitchen fluorescents. Ten short clips of five to ten seconds are enough for a month of ads.</p>
<h2>What a restaurant ad should look like</h2>
<p>Ten rules came out of the data from our own campaigns. They apply to hospitality in full:</p>
{RULES}
<p>In practice: the first second is a close-up of the chef laying a steak on the grill, no loud music. In the second second the chef steps in and says "Every Thursday we roast a whole lamb over an open fire." Then two or three shots of a full room, a guest tasting, and around the eighth second the offer: "Book a table for Thursday, we still have space." About fifteen seconds in total.</p>
<h2>What to promote</h2>
{ul(['<b>Lunch specials</b> for nearby offices, targeting a mile or two around you.', '<b>Weekend brunch or a tasting night</b> with booking by web or phone.', '<b>Gift vouchers</b> before Christmas, Valentine\'s and Mother\'s Day.', '<b>Private events and parties.</b> One booking of the whole room earns more than a week of normal service.'])}
<!--videa-->
<h2>How many versions you need</h2>
<p>One video running for a month is a gamble. Facebook and Instagram reward ads that differ from each other. For company parties at Vista Resort we ran three videos from the same shoot: one sold the experience in the forest, one the privacy of the whole restaurant, one the open dates in January. Within days it was clear which brought leads, and the budget went there. Next step: {link('how-to-make-a-facebook-ad', 'how to make a Facebook ad')}.</p>''',
     [('How much does a restaurant video ad cost?', 'A freelance editor typically charges from $70 for a short video, an agency with filming thousands. ' + PLANS),
      ('Do I need a professional camera?', 'No. A phone is enough. In our campaigns ads filmed on a phone in natural light did better than polished production.'),
      ('How long should a restaurant ad be?', 'Between 12 and 25 seconds. A Reel or TikTok on your profile can run up to a minute if it shows a whole process and somebody talks through it.')],
     videos=['restaurace', 'vecirek', 'vouchery'], kind='obor', label='Restaurants and cafes', alt='reklamni-videa-pro-restaurace', **E)

page('video-ads-for-salons',
     'Video ads for beauty salons, hair salons and spas | Reklo',
     'How to make a video ad for a beauty salon, hair salon or spa that fills empty slots. What to film on your phone, before and after, and what to avoid.',
     'Video ads for salons and spas',
     'An empty Wednesday afternoon slot is lost revenue. A video that shows a transformation and a person clients look forward to seeing fills it faster than a discount. Here is what to film and how to edit it.',
     f'''<h2>What sells in a salon</h2>
<p>Clients do not choose a salon by its price list. They choose it by whether they trust they will leave happy. Video shows that in two ways: the result and the person. The result is the before and after. The person is you or your colleague.</p>
<p>At the Vista Resort spa the best-selling ads talked about a situation viewers recognise, not about treatments. Not "60-minute hot stone massage", but "Know someone who has time for everyone except themselves?"</p>
<h2>What to film on your phone</h2>
{ul(['<b>Before and after.</b> Same angle, same light, same distance, so the difference is obvious.', '<b>Close-ups of the work</b>: hands, scissors, brush, hair or skin texture. An ideal first second.', '<b>You or a colleague</b> saying in a sentence or two who the treatment is for and what it does.', '<b>The client\'s reaction</b>, with their consent.', '<b>The salon itself</b> and the welcome, so people know where they are going.'])}
<h2>What a salon ad should look like</h2>
{RULES}
<h2>Common mistakes</h2>
{ul(['<b>A price list filling the screen.</b> Big on-screen text made purchases more expensive in our data. Say the price or put it in a short caption.', '<b>Full-volume music from the first second.</b> A quiet start holds viewers longer.', '<b>A transformation with no context.</b> The same before and after with someone explaining it sells better.', '<b>Stock photos.</b> People can tell it is not your salon.'])}
<!--videa-->
<p>Once you have the footage, Reklo cuts several versions, scores each one and tells you what to film next. To launch it, see {link('instagram-ads', 'Instagram ads for business')}.</p>''',
     [('How much does a salon video ad cost?', 'A freelance editor typically charges from $70 per video. ' + PLANS),
      ('Does before and after work on Facebook?', 'Yes, if the change is quick to see and both shots are from the same angle. Best with a comment from the person who did the work.'),
      ('Do I have to be in the ad?', 'No, but it helps. A person talking naturally lifted click-through in all our brands.')],
     videos=['vouchery', 'tasker-recenze'], kind='obor', label='Salons and spas', alt='reklamni-videa-pro-salony', **E)

page('video-ads-for-ecommerce',
     'Video ads for online stores that actually sell | Reklo',
     'How to make product video ads that sell on Facebook, Instagram and TikTok. Lessons from Magu, a store with over 10,000 ad orders a month.',
     'Video ads for online stores',
     'A product on a white background stops almost nobody on Instagram today. What sells is a person holding the product, using it and saying why they love it. That is how the Magu store gets over 10,000 orders a month from ads.',
     f'''<h2>Why product photos are not enough</h2>
<p>People look at product photos when they are already shopping. In a Facebook or Instagram feed they are not. They are scrolling and you have a few seconds to stop them and convince them they want this. A person and a situation can do that. A product on white cannot.</p>
<p>Magu sells kombucha and drinks. Its strongest ads are not about ingredients, they are about a situation: an evening when you do not want alcohol but want something good. The product arrives as the answer.</p>
<h2>What to film on your phone</h2>
{ul(['<b>The product in hand and in use</b>, not lying on a table.', '<b>A person saying in one sentence what problem it solved.</b> The owner, a colleague or a customer.', '<b>Unboxing.</b> The first moment a customer will experience.', '<b>A close-up of the texture, taste or feature</b> people buy it for.', '<b>The moment it makes sense</b>: an evening at home, a morning at work, a trip.'])}
<h2>What an online store ad should look like</h2>
{RULES}
<h2>How many versions to run</h2>
<p>At least three angles: the problem it solves, the joy of the product and a seasonal occasion such as Christmas. Run them side by side and after a few days keep the ones with the lowest cost per purchase.</p>
<!--videa-->
<h2>Watch out for</h2>
{ul(['<b>Measure purchases, not views.</b> Without the Meta Pixel or Conversions API you do not know which ad sells. More in our guide on ' + link('how-to-make-a-facebook-ad', 'how to make a Facebook ad') + '.', '<b>The price after the problem.</b> A discount in the first second did not work in our data.', '<b>Too much text.</b> Product descriptions belong on your site, not over the video.'])}''',
     [('How much does a product video cost?', 'An editor or agency charges from hundreds to thousands of dollars. ' + PLANS),
      ('Do I need an influencer?', 'Not necessarily. In our data an ordinary person speaking naturally worked best, including the owner or a colleague.'),
      ('Does it work for TikTok?', 'Yes. Reklo prepares 9:16 for Reels, Stories and TikTok and 4:5 for the Facebook and Instagram feed.')],
     videos=['magu-julie', 'magu-nikola', 'magu-tereza'], kind='obor', label='Online stores', alt='reklamni-videa-pro-e-shopy', **E)

page('video-ads-for-home-services',
     'Video ads for cleaning, trades and home services | Reklo',
     'How to make a video ad for a cleaning company, contractor or home service business that brings in leads. What to film on the job and how to edit it.',
     'Video ads for home services',
     'People choose a contractor by whether they trust them. A video from a real job, with the person who does the work, builds that trust in fifteen seconds. That is how the cleaning app Tasker wins customers.',
     f'''<h2>What sells in services</h2>
<p>With a service the customer cannot touch the product. They buy a promise that the job will be done well and the person who shows up will be decent and reliable. Video shows that fastest: a real person, a real job, a real result.</p>
<p>Tasker runs three kinds of ads that work: a person filmed on a phone in the car on the way to a job, a customer review with before and after shots, and fast close-ups of the work.</p>
<h2>What to film on the job</h2>
{ul(['<b>Before and after</b>, from the same spot and angle.', '<b>You or a colleague at work</b> and one sentence to camera about what you are doing and why.', '<b>Details of the craft</b>: a joint, a surface, a clean corner. An ideal first second.', '<b>A happy customer</b>, with their consent. One line from them beats ten of yours.', '<b>The drive to the job</b>, the van, the tools. It shows you are a real business.'])}
<h2>What an ad that brings leads looks like</h2>
{RULES}
<!--videa-->
<h2>When you have no time</h2>
<p>On a job, two minutes with your phone is enough: one shot before, a few details while working, one after, and if possible one line from the customer. In a month you have material for ten ads.</p>''',
     [('How much does a video ad for a contractor cost?', 'A freelance editor typically charges from $70 per video. ' + PLANS),
      ('Where should I run it?', 'For local services Facebook and Instagram targeted around your area work best. Reklo prepares both formats.'),
      ('Can I show customers?', 'Only with their consent. Ask on the spot and get it in writing by message.')],
     videos=['tasker-auto', 'tasker-recenze', 'tasker-detaily'], kind='obor', label='Home services', alt='reklamni-videa-pro-remeslniky', **E)

page('video-ads-for-hotels',
     'Video ads for hotels and B&Bs that fill rooms | Reklo',
     'How to make a hotel or B&B video ad for Facebook and Instagram that brings direct bookings. What to film on a phone and what to promote. Lessons from Vista Resort.',
     'Video ads for hotels and B&Bs',
     'Guests now choose hotels by video, not by booking-site photos. A video showing what it feels like to stay with you brings direct bookings with no commission. Here is what to film, based on Vista Resort campaigns.',
     f'''<h2>Why photos are not enough</h2>
<p>Every hotel has room photos and they all look alike. Guests decide by how they will feel: the morning on the terrace, the sound of the restaurant at night, who welcomes them. Only video shows that.</p>
<p>At Vista Resort the best ads sold a specific experience or occasion: a Christmas voucher, a party in the forest, a New Year event. "Our hotel is beautiful" sold least.</p>
<h2>What to film on your phone</h2>
{ul(['<b>Arrival</b>: the gate, the car, the first view of the building.', '<b>The room as a guest walks in</b>: the door opening, the curtain, the view.', '<b>Breakfast up close</b>: coffee, pastries, hands at the table.', '<b>The spa or surroundings</b> in warm light, morning or evening.', '<b>The receptionist or owner</b> saying in one sentence what guests experience.'])}
<p>Film indoors. Indoor shots had a lower cost per booking in our data, even though outdoor shots look more impressive.</p>
<h2>What a hotel ad should look like</h2>
{RULES}
<h2>What to promote</h2>
{ul(['<b>Gift vouchers</b> for stays and spa days, strongest before Christmas.', '<b>Weekend packages</b> with a specific programme.', '<b>Company events and retreats.</b> One lead is worth dozens of nights.', '<b>Off-season packages</b> for the dates you need to fill.'])}
<!--videa-->''',
     [('How much does a hotel video ad cost?', 'Filming with an agency costs thousands of dollars. ' + PLANS),
      ('Do I need a drone?', 'No. Drone shots are nice, but in our data indoor shots and a person talking sold more.'),
      ('How long should a hotel ad be?', '12 to 25 seconds. A longer tour belongs on your website or YouTube, not in an ad.')],
     videos=['vouchery', 'vecirek', 'novorocni'], kind='obor', label='Hotels and B&Bs', alt='reklamni-videa-pro-hotely', **E)

page('video-ads-for-gyms',
     'Video ads for gyms, studios and personal trainers | Reklo',
     'How to make a video ad for a gym, studio or personal trainer that brings new clients. What to film on a phone, what the video should look like and what to promote.',
     'Video ads for gyms and trainers',
     'Someone who wants to start training is most afraid of looking silly among others. An ad showing a friendly trainer and normal people convinces them more than perfect bodies. Here is what to film.',
     f'''<h2>What sells in fitness</h2>
<p>Fitness ads are full of perfect bodies and loud music, which is exactly why people skip them. A new client is not convinced by how you look. They are convinced they will be in good hands and that they can do it too.</p>
<h2>What to film on your phone</h2>
{ul(['<b>The trainer with a client</b> during a session, with a short tip.', '<b>One exercise explained.</b> Useful videos get saved and shared.', '<b>A client saying where they started</b> and what changed, with consent.', '<b>The vibe of a class</b>: the group, laughter, energy.', '<b>A detail in the first second</b>: hands on a bar, laces, a drop of sweat.'])}
<h2>What a gym ad should look like</h2>
{RULES}
<h2>What to promote</h2>
{ul(['<b>A free first session.</b> The lowest barrier for a new client.', '<b>January and September</b>, when people start. Prepare ads ahead.', '<b>Memberships</b> for people who have already visited.', '<b>Personal training</b> with a specific goal, such as back pain or getting back in shape after pregnancy.'])}
<!--videa-->''',
     [('How much does a gym video ad cost?', 'A freelance editor typically charges from $70 per video. ' + PLANS),
      ('Should I show body transformations?', 'Carefully. Meta has rules on health and appearance ads and rejects unrealistic promises. A client\'s own story works better.')],
     videos=['tasker-auto', 'nabor'], kind='obor', label='Gyms and trainers', alt='reklamni-videa-pro-fitness', **E)

# ---------- guides ----------

page('how-to-make-a-facebook-ad',
     'How to make a Facebook ad, step by step (2026) | Reklo',
     'How to make a Facebook ad: Business Suite, Ads Manager, campaign objective, budget, audience and a video that sells. Written for small businesses, no agency needed.',
     'How to make a Facebook ad',
     'A small business can set up a Facebook ad in an afternoon. Setup is the easy half though. Whether the ad sells depends mostly on the video. Here are both, step by step.',
     f'''<h2>What you need</h2>
{ul(['<b>A Facebook Page</b> for your business. Ads run as the Page, not your personal profile.', '<b>A business portfolio in Meta Business Suite</b>, where you manage Pages, ad accounts and access for colleagues.', '<b>An ad account and a payment card.</b> Meta charges as you spend.', '<b>The Meta Pixel or Conversions API</b> on your website if you want to measure purchases and leads.', '<b>Three to five videos.</b> Not one. More on why below.'])}
<h2>Boost a post, or Ads Manager?</h2>
<p>The Boost button on your Page is quick but limited: it cannot really optimise for purchases or compare several ad versions side by side. Fine for a first try. For sales, use Ads Manager.</p>
<h2>Setting it up in Ads Manager</h2>
{ol(['<b>Objective.</b> Sales for an online store, Leads for enquiries and bookings, Traffic only if you cannot measure. Awareness and Engagement bring views, not customers.',
     '<b>Budget.</b> A daily budget at campaign level, so Meta moves money to the ads that work. A modest daily budget is enough to start.',
     '<b>Audience.</b> For a local business set the location around you. Leave the rest broad. The algorithm finds buyers better than hand-picked interests.',
     '<b>Placements.</b> Keep Advantage+ placements. Your ad runs in the feed, Reels and Stories on Facebook and Instagram.',
     '<b>The ad.</b> Upload a 9:16 video plus a 4:5 version for the feed. Write a short text and pick a button such as Book Now or Shop Now.',
     '<b>Several versions.</b> Put three to five different videos in one ad set. After a few days you see which has the lowest cost per result.'])}
<h2>What decides the result</h2>
<p><b>The right campaign objective.</b> This was the biggest difference in all our data. For one online store we compared, in the same months, campaigns set to purchases with campaigns set to add to cart. A purchase from the latter cost five times more, for the same products. Meta finds exactly the people you ask for, so ask for purchases, bookings or leads.</p>
<p><b>Several different videos.</b> Within a campaign, Meta evens out the cost per purchase between videos. You do not recognize a better video by a cheaper purchase, but by how much money Meta can put behind it before the price climbs. A weak one stalls after a few dollars. Run three to five different videos and keep adding new ones.</p>
<p><b>What is in the video.</b> Meta now targets by itself and reads from the video who to show the ad to. Across more than $13 million in our own campaigns, the strongest videos had ten things in common:</p>
{RULES}
<!--videa-->
<h2>How to tell it is working</h2>
{ul(['<b>Cost per result</b>: what one lead, booking or purchase costs. The one number that really matters.', '<b>Click-through rate</b>: low usually means a weak opening.', '<b>3-second hold</b>: whether the video stops people at all.', '<b>Frequency</b>: when it climbs past three or four and cost per result rises with it, you need a new video.'])}
<p>Meta needs a few days to learn who to show your ad to. Do not tweak during that time. Next: {link('how-much-do-facebook-ads-cost', 'how much Facebook ads cost')}.</p>''',
     [('How much does a Facebook ad cost?', 'You set the budget yourself. The cost per customer depends on your industry and above all on the quality of the video.'),
      ('Boost or Ads Manager?', 'Ads Manager for sales and leads. Boosting is simpler but cannot compare versions or optimise for purchases.'),
      ('How many ad versions should I run?', 'Three to five different videos in one ad set. Meta then spends more on the ones that work.'),
      ('Do I need an agency?', 'Not for setup. Businesses mostly pay agencies for videos, which you can now make on your phone with Reklo.')],
     videos=['vouchery', 'tasker-auto', 'magu-julie'], label='How to make a Facebook ad', alt='jak-udelat-reklamu-na-facebooku', **E)

page('instagram-ads',
     'Instagram Ads for Business: How to Launch Them | Reklo',
     'How to run Instagram ads for your business: boosting in the app or Ads Manager, Reels and Stories formats, budget and a video that sells.',
     'Instagram ads for business',
     'Instagram ads are set up in the same Ads Manager as Facebook ads. The difference is what stops people on Instagram. Here is how to launch an ad and how to film a video that sells there.',
     f'''<h2>Two ways to launch</h2>
{ul(['<b>The Boost button in the Instagram app.</b> Pick a goal, audience, budget and duration on a post or Reel. Done in two minutes, good for pushing a post that already works.', '<b>Meta Ads Manager.</b> The same tool as for Facebook. It measures purchases and leads and compares versions. The right choice for sales.'])}
<p>Both need a professional Instagram account (business or creator), and Ads Manager needs it connected to your business portfolio in Meta Business Suite.</p>
<h2>Where Instagram ads appear</h2>
{ul(['<b>Reels</b>: full screen 9:16. The strongest placement for video ads today.', '<b>Stories</b>: 9:16 between the stories of people you follow.', '<b>Feed</b>: between posts. A 4:5 video takes more space than a square.', '<b>Explore</b>: among recommended content.'])}
<h2>What stops the thumb</h2>
<p>People scroll faster on Instagram than anywhere else. An ad that looks like an ad gets one second. An ad that looks like an ordinary Reel from a person gets longer. That is why these rules from our campaigns matter so much here:</p>
{RULES}
<!--videa-->
<h2>Organic content and ads</h2>
<p>Ads work better when the profile is alive. Someone who clicks often checks the profile, and if the last post is from last year, they leave. A few Reels a week is enough. See {link('how-to-make-reels-for-business', 'how to make Reels for your business')}.</p>''',
     [('How much do Instagram ads cost?', 'You set the budget yourself. Cost per customer depends mostly on the quality of the video.'),
      ('What video format should I use?', 'Vertical 9:16 for Reels and Stories and 4:5 for the feed.'),
      ('How long should an Instagram ad be?', '12 to 25 seconds in our data. A Reel on your profile can be longer as long as something keeps changing in it.')],
     videos=['magu-nikola', 'tasker-recenze', 'vecirek'], label='Instagram ads', alt='reklama-na-instagramu', **E)

page('how-to-make-reels-for-business',
     'How to Make Reels for Business: What Keeps People Watching',
     'How to film Reels for a business on your phone. Data from 2,000 videos and 92,000 captions: what keeps people watching and what is a myth.',
     'How to make Reels for your business',
     'A Reel is not a short ad. An ad has to sell, a Reel has to be watched to the end by a stranger and sent to somebody. We measured on thousands of short videos what really keeps people watching, and what is just a myth.',
     f'''<h2>How we found out</h2>
<p>We went through four sources, and in none of them did the number of followers matter:</p>
{ul(['<b>2,469 short videos where we know how long people really watched.</b> A computer measured their cuts, length, light, colours, movement, sound, what is in the picture and how pretty it is. We scored 240 of them, picked at random, one by one and blind, without knowing the result.', '<b>119 videos of eleven small companies</b> on TikTok: their hits against their ordinary videos.', '<b>92,242 posts of 4,271 local companies</b>: what the caption does. Every company was compared only with itself.', '<b>21,535 posts from hotels and spas</b>: what people send on and what they save.'])}
<h2>What keeps people watching</h2>
{REEL_RULES}
<table><thead><tr><th>How many videos held people</th><th>If yes</th><th>If not</th></tr></thead><tbody>
<tr><td>There is something to wait for from the start</td><td>79%</td><td>22%</td></tr>
<tr><td>There is a short title</td><td>77%</td><td>28%</td></tr>
<tr><td>You hear something from the first second</td><td>63%</td><td>36%</td></tr>
</tbody></table>
<p class="note">Held means that the video was in the third with the longest watch time, not in the third with the shortest. If something did not matter, it would come out at about 50%. Sound is measured on 2,469 videos, the first two rows on 240.</p>
<h2>Show it being made, not finished</h2>
<p>The biggest difference you can make even with an ordinary phone is what you film:</p>
<table><thead><tr><th>What is in the picture</th><th>How many videos held people</th></tr></thead><tbody>
<tr><td>A workshop, a building site, a craft</td><td>73%</td></tr>
<tr><td>Before and after</td><td>65%</td></tr>
<tr><td>Cooking, hands in the kitchen</td><td>60%</td></tr>
<tr><td>Cleaning</td><td>60%</td></tr>
<tr><td>A finished interior</td><td>48%</td></tr>
<tr><td>A close-up of finished food</td><td>37%</td></tr>
<tr><td>A selfie</td><td>29%</td></tr>
<tr><td>Landscapes and views</td><td>23%</td></tr>
</tbody></table>
<p class="note">A computer sorted the videos by what is in the picture. There are 41 to 84 of them in each row, so treat it as a direction, not an exact number.</p>
<h2>A pretty video and a video that keeps people are two different things</h2>
<p>Of the prettiest fifth of the videos 35% held people, of the least pretty fifth 63%. An ordinary picture with a strong story held people in 18 videos out of 20, pretty shots without a story in none of 11. It does not mean you should film ugly. It means that beauty cannot replace a story, and that you have to decide in advance what you want from the video.</p>
<h2>When you are a place people go to</h2>
<p>A hotel, a spa, a restaurant, a café or a venue has the easiest way to spread: a tip where to go. Among posts from hotels and spas, "hidden gem" tips were sent on almost three times as often as the others (7 in a thousand views against 2.4) and saved almost twice as often. There were 82 of them, so take it as a direction.</p>
{ol(['The first picture is the strongest one you have, best with a person in it.', 'With it one short line a stranger would not expect: "This café used to be a pharmacy."', 'Then four to six shots of about two seconds. Each shows one more thing people would enjoy there.', 'At the end the name and the town, so people know where to go.'])}
<h2>Do not act anything out</h2>
<p>A made-up dialogue written over pretty shots ("Customer: It makes a funny noise. Us: That is the engine.") fools nobody and it is embarrassing. The same goes for a joke that does not happen in the shot. Write one true line about what can really be seen and leave the rest to the picture. A funny video only works when something funny really happened.</p>
<h2>What hardly matters</h2>
<p>The number of cuts, the length up to a minute, light and colours. Videos without a single cut held people in 47% of cases, videos with eight or more cuts in 56%. Seven seconds or fifty made almost no difference. So neither fast editing nor an expensive camera can replace a story.</p>
<h2>Why one video takes off and another does not</h2>
<p>Whether people will watch a video to the end can be told quite well in advance. Whether this one will be seen by a thousand or a million people, hardly. When we compared the hits of eleven small companies with their ordinary videos, a strong start and a reason to send it on helped only a little, the rest was chance. So film regularly and do not judge by one video.</p>
<h2>What to write in the caption</h2>
<p>The same company got a fifth fewer views when the caption asked for a reaction ("comment", "tag"), a sixth fewer when it was longer than 220 characters and an eighth fewer when it offered a sale. A question neither helped nor hurt. A specific tip did help: an eighth more views and a fifth more saves. So write one short sentence that adds something to the video. People find your address and link on your profile.</p>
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
     [('How long should a Reel be?', 'It depends on the story. A tip where to go or one answer 10 to 20 seconds, advice or a whole process with a voice 25 to 70 seconds. Length alone hardly matters: videos under seven seconds held people in 43% of cases, videos between half a minute and a minute in 55%.'),
      ('How often should I post?', 'Two or three a week is enough if you are consistent. One with a clear reason to send it on does more than five pretty shots.'),
      ('Do I need trending music?', 'No. It matters more that there is sound from the very first second. And people scroll past a montage set to music without a story, whatever is playing.')],
     videos=['tasker-detaily', 'magu-julie'], label='How to make Reels', alt='jak-natocit-reels', updated='2026-12-22', **E)

page('tiktok-ads-for-business',
     'TikTok ads for business: how to start and what to film | Reklo',
     'How to run TikTok ads for a small business: TikTok Ads Manager, Spark Ads, video format, and what to film so your ad does not look like an ad.',
     'TikTok ads for business',
     'TikTok is no longer just for teenagers, and ads there can be a cheap way to reach new customers. One rule applies more strongly than anywhere else though: anything that looks like an ad gets skipped instantly.',
     f'''<h2>How to launch</h2>
{ul(['<b>TikTok Ads Manager</b> at ads.tiktok.com. Create an ad account, set an objective, budget and audience and upload a video.', '<b>Spark Ads</b>: promote a post already on your profile. The ad looks like a normal TikTok and engagement counts toward the post.', '<b>Promote in the app</b>: the simplest, good for reach rather than sales.'])}
<p>Install the TikTok Pixel on your website to measure purchases and leads.</p>
<h2>How TikTok differs from Instagram</h2>
{ul(['People expect raw phone videos. Polished ads stand out in the wrong way.', 'Sound plays a bigger role. Most people watch with sound on.', 'The first second matters even more.', 'Talking straight to camera works, as if filming for a friend.'])}
<h2>What to film</h2>
{RULES}
<!--videa-->''',
     [('How much do TikTok ads cost?', 'You set the budget yourself, but TikTok requires a higher minimum daily budget than Meta.'),
      ('Can I use the same video as on Instagram?', 'Yes, as long as it does not look like an ad. A phone video of a person talking works on both.')],
     videos=['tasker-auto', 'magu-nikola'], label='TikTok ads', alt='reklama-na-tiktoku', **E)

page('how-to-film-an-ad-on-your-phone',
     'How to Film a Video Ad on Your Phone: 10 Rules | Reklo',
     'How to film a video ad that sells on your phone. Rules from more than $13 million in ad spend: the opening, the offer, light, length and a script.',
     'How to film a video ad on your phone',
     'You do not need a film crew for an ad that sells. You need a phone, ten minutes and to know what to film. We learned these rules from the campaigns of Vista Resort, Tasker and Magu, more than $13 million of ad spend.',
     f'''<h2>Why phone ads outsell expensive production</h2>
<p>On social media people follow people, not ads. A video that looks like a post from a person gets more time before it is scrolled past. Polished production read as an ad in our data and sold less. Good news: you can film your best ad yourself.</p>
<h2>Ten rules that sold in our data</h2>
{RULES}
<h2>Phone settings</h2>
{ul(['Film vertically, 9:16.', 'Wipe the lens. A greasy fingerprint is the most common cause of blurry video.', 'Face the window, not away from it.', 'Keep the microphone close. A cheap lapel mic helps, sound matters more than picture.', 'Lock exposure and focus by tapping and holding on the screen.', 'Each clip five to ten seconds, with spare seconds before and after.'])}
<h2>A simple 20-second script</h2>
{ol(['0 to 1 s: a detail in motion, quiet.', '1 to 6 s: a person states a problem or situation the customer knows.', '6 to 8 s: what you offer and what makes it different.', '8 to 18 s: show it in practice.', '18 to 20 s: one line on what to do.'])}
<!--videa-->''',
     [('What phone do I need?', 'Any recent one. Light and sound make the difference, not the model.'),
      ('Should I add music?', 'Quiet background music yes, but not instead of a voice and not at full volume in the first second.'),
      ('How many clips should I film?', 'Four to six good clips for one ad, ten to twenty for a full set of versions.')],
     videos=['tasker-auto', 'vouchery', 'magu-julie'], label='How to film an ad on your phone', alt='jak-natocit-reklamu-na-mobil', **E)

page('how-long-should-a-video-ad-be',
     'How Long Should a Video Ad Be? Lengths That Sold | Reklo',
     'The ideal length of a video ad and a post on Instagram, Facebook and TikTok, from data on more than $13 million in ad spend. When to state the offer and how to open.',
     'How long should a video ad be?',
     'Shorter is not automatically better. A video ad has to be long enough to show the problem, the offer and the proof, and short enough that people finish it. Clear numbers settled in our campaigns.',
     f'''<h2>Lengths that worked for us</h2>
<table><thead><tr><th>Video</th><th>Length</th></tr></thead><tbody>
<tr><td>Ad on Facebook, Instagram, TikTok</td><td>12 to 25 seconds</td></tr>
<tr><td>Reel or TikTok on your profile: a tip where to go or one answer</td><td>10 to 20 seconds</td></tr>
<tr><td>Reel or TikTok on your profile: advice or a whole process with a voice</td><td>25 to 70 seconds</td></tr>
<tr><td>When the offer or price lands</td><td>around the 6th to 8th second</td></tr>
<tr><td>The first second</td><td>a detail in motion, quiet, no face, no logo</td></tr>
</tbody></table>
<h2>Why not shorter</h2>
<p>A six-second ad cannot tell a story with a turn. Viewers see the product but not why they should want it. The videos that brought the most purchases had time to show a situation, a change and a result.</p>
<h2>Why not longer</h2>
<p>After thirty seconds most people leave. What does not fit into 25 seconds belongs in a second ad with a different angle, not a longer video.</p>
<h2>Rules that apply at any length</h2>
{RULES}
<!--videa-->''',
     [('How long should an Instagram ad be?', '12 to 25 seconds in our data. A Reel on your profile: 10 to 20 seconds for a tip where to go or one answer, 25 to 70 seconds for advice or a whole process with a voice.'),
      ('When should I mention the price?', 'After the problem, around the sixth to eighth second.')],
     videos=['tasker-detaily', 'novorocni'], label='How long a video ad should be', alt='jak-dlouhe-ma-byt-reklamni-video', updated='2026-12-22', **E)

page('free-ad-score',
     'Free ad and Reel score: a score and 3 fixes in minutes | Reklo',
     'Upload an ad or a Reel and get a free score with three specific fixes. Ads are measured by $13 million of ad spend, Reels by what people share.',
     'Score your ad or Reel for free',
     'Got an ad that is not working or a Reel nobody sees and do not know why? Upload it and within minutes you see a score and three specific fixes, ranked by how much they will help.',
     f'''<h2>What you get</h2>
{ul(['<b>A score from 0 to 100</b>: for an ad how well it should sell, for a Reel whether people watch it to the end and send it on.', '<b>Part scores</b> that show what holds the video back most.', '<b>Three fixes</b>, each one specific sentence.', 'The result by e-mail too.'])}
<h2>How we score ads</h2>
{RULES}
<h2>How we score Reels and TikToks</h2>
<p>What sells in an ad hurts a Reel. That is why it has its own scale. We tested it blind on 240 random videos where we know how long people really watched: of the quarter with the lowest score 7% of videos held people, of the quarter with the highest score 80%. How we measured it is in our guide on {link('how-to-make-reels-for-business', 'how to make Reels')}.</p>
{REEL_RULES}
<h2>How we score brand Reels</h2>
<p>Sometimes it is not about views but about the impression. Mark such a video as a brand Reel. We look at the first picture, light and colour, rhythm, restraint, whether there is a person, a place and a small event in it, and whether you can tell whose it is.</p>
<h2>How it works</h2>
{ol(['Sign in with your e-mail, no password needed.', 'Say whether it is an ad, a Reel or a brand Reel and upload the video, up to 3 minutes and 300 MB.', 'Within minutes you see the score and fixes. Three videos are free.', 'If you like, Reklo makes a better version of it with one click. The first one is free.'])}''',
     [('Is it really free?', 'Yes, three videos free and no card. You only pay if you want Reklo to edit your ads for you.'),
      ('What happens to my video?', 'We keep it for up to 7 days so you can make a better version of it with one click. Then we delete it and keep only the result.')],
     cta='score', label='Free ad and Reel score', alt='hodnoceni-reklamy-zdarma', **E)

# ---------- data and costs ----------

page('what-sells-in-video-ads',
     'What sells in video ads: 10 rules from $13M in ad spend | Reklo',
     'What the video ads that brought purchases and leads have in common. Ten rules from campaigns with more than $13 million of ad spend.',
     'What sells in video ads',
     'Our group has spent more than $13 million on ads for Vista Resort, the Tasker app and the Magu online store. We compared the videos that brought purchases and leads with the ones that just burned budget. Here is what we found.',
     f'''<h2>Where the data comes from</h2>
<p>Three different businesses in three industries: a luxury resort with a restaurant and spa, a home cleaning app, and an online drinks store that gets over 10,000 orders a month from ads. All three advertise mainly on Facebook and Instagram. For every ad we tracked not just views but click-through and cost per purchase or lead, and broke down what was in each video: who talks, how it opens, when the offer lands, how much text is on screen, the light and setting, the pace.</p>
<p>We kept only what repeated across all three businesses. What worked for just one could be chance or specific to that industry.</p>
<h2>Ten rules</h2>
{RULES}
<h2>What did not matter</h2>
<p>Across all three brands it made no difference how good looking or well dressed the person was, how luxurious the room looked, whether it was filmed indoors or outdoors, how colourful the picture was or whether the video mentioned a discount. So do not wait for a better backdrop.</p>
<h2>What did not work</h2>
{ul(['Montages of nice shots with music, no person and no story.', 'A discount or price in the first second.', 'Big blocks of text covering half the screen.', 'A studio look that reads as a TV ad.', 'Loud sound at the start.'])}
<!--videa-->
<p>Reklo is built on these rules. Upload your footage and it edits ads by them and scores every version. You can run an ad you already have through the same scoring at {link('free-ad-score', 'free ad score')}.</p>
<p class="note">Writing about this data? Feel free to quote this page with a link to reklo.cz.</p>''',
     [('Do these rules apply to every industry?', 'We kept only what repeated across three businesses in different industries, so we treat them as general rules. It still pays to test several versions in your field.'),
      ('Does it hold for Reels on my profile?', 'No. A Reel is there to entertain or help and follows other rules, see our guide on making Reels.'),
      ('Is it a guarantee?', 'No. Results also depend on your offer, targeting and budget. The rules raise the chance that a video stops people and convinces them.')],
     videos=['vouchery', 'tasker-recenze', 'magu-julie'], kind='studie', label='What sells in video ads', alt='co-prodava-ve-video-reklamach', **E)

page('how-much-does-a-video-ad-cost',
     'How Much Does a Video Ad Cost? Agency, Freelancer, DIY | Reklo',
     'What a video ad costs: an agency with a shoot, a freelance editor, or filming it yourself with Reklo. Prices compared, what you get and how many versions you need.',
     'How much does a video ad cost?',
     'A video ad can cost anything from nothing to tens of thousands of dollars. It depends on who films it, who edits it and how many versions you need. Here is what you pay for, and what actually sells.',
     f'''<h2>Ways to get a video ad</h2>
<table><thead><tr><th>Option</th><th>Typical cost</th><th>What you get</th></tr></thead><tbody>
<tr><td>Agency with a shoot</td><td>thousands to tens of thousands of dollars</td><td>A shoot day, crew, editing, usually one to three videos.</td></tr>
<tr><td>Freelance editor</td><td>typically from $70 per short video</td><td>Edits of your footage, revisions by agreement, days of turnaround.</td></tr>
<tr><td>Do it yourself</td><td>free, but hours of your time</td><td>A video edited by gut feeling.</td></tr>
<tr><td>Reklo</td><td>from $89 a month</td><td>6 to 100 ads a month by plan, posts with captions, a score for every video and a script for your next shoot.</td></tr>
</tbody></table>
<h2>Why paying for one video does not pay off</h2>
<p>One ad is a gamble. You do not know in advance whether the opening hooks people or the offer lands at the right moment. In our campaigns it paid most to run several versions side by side and move the budget to the one that sells. So count the cost per month of ads, not per shoot day.</p>
<h2>Reklo plans</h2>
<table><thead><tr><th>Plan</th><th>Monthly</th><th>Ads</th><th>Posts</th></tr></thead><tbody>
<tr><td>Mini</td><td>$89</td><td>up to 6</td><td>up to 12</td></tr>
<tr><td>Start</td><td>$159</td><td>up to 15</td><td>up to 20</td></tr>
<tr><td>Growth</td><td>$289</td><td>up to 40</td><td>up to 30</td></tr>
<tr><td>Scale</td><td>$579</td><td>up to 100</td><td>up to 60</td></tr>
</tbody></table>
<p>No commitment, and your first video is free, no card needed. Ad spend on Meta or TikTok is paid to them separately, see {link('how-much-do-facebook-ads-cost', 'how much Facebook ads cost')}.</p>
<!--videa-->''',
     [('Is a cheap video worse?', 'Not necessarily. In our data phone videos with a person talking sold better than expensive production that read as an ad.'),
      ('Is ad spend included?', 'No. Reklo makes the videos, you pay Meta or TikTok directly for showing them.')],
     videos=['tasker-auto', 'vecirek'], kind='data', label='How much a video ad costs', alt='kolik-stoji-reklamni-video', **E)

page('how-much-do-facebook-ads-cost',
     'How much do Facebook and Instagram ads cost in 2026? | Reklo',
     'How much Facebook and Instagram ads cost: how Meta charges, what budget to start with and what really lowered our cost per customer.',
     'How much do Facebook and Instagram ads cost?',
     'Facebook ads have no price list. You decide what to spend. So the real question is not what an ad costs, but what one customer costs you and how much you can afford to pay for one.',
     f'''<h2>How Meta charges</h2>
<p>You pay for impressions and Meta charges your card as you spend. You set a daily or lifetime budget. On individual days Meta may spend a little more than the daily budget, but not over the week on average. You can pause any time.</p>
<p>The cost per thousand impressions changes with industry, season and competition. Before Christmas ads are more expensive because everyone advertises. For a small business the number that matters is the cost per result.</p>
<h2>What budget to start with</h2>
{ul(['<b>A local business</b>: a modest daily budget for a week is enough for a first test.', '<b>An online store</b>: more, because Meta needs to see enough purchases to learn who to target.', '<b>Rule of thumb</b>: a smaller budget with three to five different videos beats a large budget on one video.'])}
<h2>How much you can afford</h2>
<p>Work out what one customer earns you. Not revenue, profit. If a salon client comes four times on average and you make $20 each visit, they are worth $80. Ads pay off as long as a new customer costs less.</p>
{ol(['Cost per result = budget spent / number of results.', 'Compare it with the profit from one customer.', 'Give more budget to the ads with the lowest cost per result and switch off the rest.'])}
<h2>What lowers cost per customer most</h2>
<p><b>The right campaign objective.</b> This was the biggest difference in all our data. For one online store we compared, in the same months, campaigns set to purchases with campaigns set to add to cart. A purchase from the latter cost five times more, for the same products. Meta finds exactly the people you ask for, so ask for purchases, bookings or leads.</p>
<p><b>Several different videos.</b> Within a campaign, Meta evens out the cost per purchase between videos. You do not recognize a better video by a cheaper purchase, but by how much money Meta can put behind it before the price climbs. A weak one stalls after a few dollars. Run three to five different videos and keep adding new ones.</p>
<p><b>A video that stops the right people.</b> Across more than $13 million in spend, the videos that took the most budget had ten things in common:</p>
{RULES}
<!--videa-->
<p>How to set it up step by step: {link('how-to-make-a-facebook-ad', 'how to make a Facebook ad')}.</p>''',
     [('Are Instagram ads more expensive than Facebook ads?', 'Both run from the same Ads Manager and Meta moves money to wherever results are cheaper. You do not need to manage them separately.'),
      ('Why are my ads getting more expensive?', 'Usually because people have already seen the video. When frequency rises and cost per result follows, you need a new video.')],
     videos=['magu-tereza', 'vouchery'], kind='data', label='How much Facebook ads cost', alt='kolik-stoji-reklama-na-facebooku', **E)
