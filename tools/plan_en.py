"""English pages scheduled for 2027. Each appears on its publish date (daily GitHub job)."""
from pages import ul, ol
from plan_helpers import obor, guide

P = 'Plans start at $89 a month and your first video is free, no card needed.'
E = 'en'

guide(E, 'how-to-write-facebook-ad-copy', 'How to write Facebook ad copy that sells | Reklo',
      'How to write Facebook and Instagram ad copy: the first line, length, call to action and what to avoid. Examples for small businesses.',
      'How to write Facebook ad copy',
      'Only a fraction of people read the text under a video, but they are the ones deciding to buy. So it pays to get it right. A few rules are enough.',
      f'''<h2>The first line decides</h2>
<p>Facebook and Instagram show only the start of your text and hide the rest behind "See more". The first line has to stand alone: say who the ad is for, or name a situation the reader knows. Not "We are a family business with tradition" but "Weekends disappearing into housework?"</p>
<h2>How long to write</h2>
<p>For cheaper, simple offers one or two sentences are enough. For pricier services, where people take longer to decide, longer copy with specifics works: what exactly they get, what it costs, how long it takes. Length is not the problem, empty sentences are.</p>
<h2>A structure that works</h2>
{ol(['A situation or problem the reader knows.', 'What you offer, in one sentence.', 'One or two specific proofs: a number, a review, a demo.', 'What to do now: book, message, buy.'])}
<h2>What to avoid</h2>
{ul(['Generic phrases like "quality and professionalism".', 'Several offers in one ad. One ad, one message.', 'Promises Meta will reject: guaranteed results, weight loss, getting rich.', 'All caps and rows of emoji.'])}''',
      [('How long should ad copy be?', 'One or two sentences for simple offers, more for pricier services if every sentence adds a fact.')],
      ['vouchery', 'tasker-auto'], '2027-01-12', label='How to write ad copy')

obor(E, 'video-ads-for-real-estate-agents', 'Video ads for real estate agents: what to film | Reklo',
     'How to make video ads for a real estate agent that bring in sellers and buyers. What to film on a phone and what to promote.',
     'Video ads for real estate agents',
     'Most agents advertise the property. An ad that wins new listings has to sell you: that selling with you is faster, calmer and gets a better price.',
     ['Sellers choose an agent by trust. A video where you talk about a specific sale, what you did and how long it took, builds more trust than a headshot and a logo.', 'Buyers want to see a home the way they would in person: the approach, the light, the view. Not wide-angle photos that double the room.'],
     ['<b>You at a sold home</b> and one sentence on how the sale went.', '<b>A one-take walkthrough</b> from the door to the window.', '<b>The detail that sells it</b>: the view, the deck, the kitchen.', '<b>A client who sold or bought</b>, with consent.', '<b>The neighbourhood</b>: the coffee shop, the park.'],
     ['<b>Free home valuation</b> for your area.', '<b>A specific listing</b> for buyers.', '<b>Sold in X days</b> as proof for sellers.', '<b>Property management</b> for landlords.'],
     [('How much does a real estate video cost?', 'With a videographer, hundreds of dollars per listing. ' + P)],
     ['tasker-auto', 'nabor'], '2027-01-26', label='Real estate agents')

guide(E, 'video-ad-hooks', 'Video ad hooks: how to open an ad in the first second | Reklo',
      'How to open a video ad so people do not scroll past. What works in the first second based on data from $13 million in ad spend, and what does not.',
      'Video ad hooks that work',
      'The first second decides whether anyone sees your ad. In our data the loud openings did not win, the calm ones did. Here is why and how.',
      f'''<h2>What did not work in the first second</h2>
{ul(['A logo and company name.', 'Loud music or a sound effect.', 'A face that starts talking immediately.', 'Big text across the whole screen.'])}
<h2>What worked</h2>
<p>A detail in motion: hands doing something, a product opening, food being served. Quiet, or just with natural sound. The person comes in at the second second and says a line naming the viewer's situation.</p>
<h2>Five openings you can film today</h2>
{ol(['Hands at work, up close.', 'A door, box or fridge opening.', 'Pouring, slicing, unwrapping.', 'A view of where something is about to happen.', 'The result, before showing how it was made.'])}''',
      [('Do I need text in the first second?', 'No. A short caption helps, but big on-screen text made purchases more expensive in our data.')],
      ['tasker-detaily', 'vouchery'], '2027-02-09', label='Video ad hooks')

obor(E, 'video-ads-for-dentists', 'Video ads for dentists and private clinics | Reklo',
     'How to make a video ad for a dental practice or private clinic that brings new patients and stays within health advertising rules.',
     'Video ads for dentists and clinics',
     'Patients do not choose a dentist by equipment but by whether they will feel scared. A video of a dentist speaking calmly and kindly removes that fear better than any slogan.',
     ['The strongest healthcare ads show a person, not technology: a dentist or nurse explaining in a sentence or two what to expect. Calm and clarity sell.', 'Meta applies stricter rules to health: no promised outcomes, no prohibited before and after images, nothing that plays on insecurity about appearance.'],
     ['<b>The dentist explaining one common thing</b>, such as how a cleaning works.', '<b>Arriving at the practice</b> and reception.', '<b>Calm details</b>: light, clean instruments, a smile.', '<b>A patient after treatment</b>, only with consent and no medical details.'],
     ['<b>Cleanings</b> for new patients nearby.', '<b>Open appointments</b> this month.', '<b>Whitening and cosmetic care</b>, within the rules.', '<b>Kids\' check-ups</b>.'],
     [('Can I show before and after?', 'For some procedures Meta restricts it. A dentist explaining the process is safer.')],
     ['tasker-recenze', 'vouchery'], '2027-02-23', label='Dentists and clinics')

guide(E, 'how-to-add-captions-to-video', 'How to add captions to video, and why they sell | Reklo',
      'How to add captions to videos for Instagram, Facebook and TikTok, how big they should be, where to place them and why captioned ads sell more.',
      'How to add captions to your videos',
      'Many people watch videos on their phone with the sound off. Without captions they miss what you say and scroll on. For ads, captions are a must, not decoration.',
      f'''<h2>How to write captions</h2>
{ul(['Short, two to four words at a time.', 'At the bottom or lower third, not over a face.', 'Big and readable on a small phone, with contrast or a shadow.', 'Exactly what the person says.'])}
<h2>Captions vs on-screen text</h2>
<p>Captions transcribe speech. On-screen text is extra, such as a price or slogan. In our data captions helped, but big blocks of text covering half the screen for a long time made purchases more expensive.</p>
<h2>How to add them</h2>
<p>Instagram, TikTok and CapCut offer automatic captions. Always check them, especially names and numbers. Reklo adds captions automatically and places them so they do not cover faces or app buttons.</p>''',
      [('How big should captions be?', 'Readable on a phone at arm\'s length. Bigger and shorter is better.')],
      ['magu-julie', 'tasker-auto'], '2027-03-09', label='Captions for video')

obor(E, 'video-ads-for-contractors', 'Video ads for contractors and remodelers | Reklo',
     'How to make a video ad for a contractor, remodeler or roofer that brings in leads. What to film on site and how to show the result.',
     'Video ads for contractors',
     'A remodel is a big decision and a big fear: of cost, of delays, of mess. A video from a real job with someone who knows what they are doing shrinks that fear.',
     ['Before and after brings the most leads, plus one sentence from the owner or foreman on what was hardest and how they solved it.', 'Customers notice details: a tidy site, covered floors, tools in order. To them it is a sign their home will be treated the same way.'],
     ['<b>Before, during and after</b>, always from the same spot.', '<b>The foreman</b> saying what was done.', '<b>Craft details</b>: joints, corners, finishes.', '<b>The handover</b> and the client\'s reaction, with consent.', '<b>The clean-up</b>. Few show it, which is why it works.'],
     ['<b>Kitchen and bathroom remodels</b> nearby.', '<b>Open spring slots</b>.', '<b>Testimonials</b> as short videos.', '<b>Hiring tradespeople</b>.'],
     [('How do I film before and after?', 'Put your phone in the same spot at the same height. Mark the spot.')],
     ['tasker-recenze', 'tasker-detaily'], '2027-03-23', label='Contractors')

guide(E, 'how-to-film-a-customer-testimonial', 'How to film a customer video testimonial | Reklo',
      'How to film a happy customer\'s video testimonial on a phone: what to ask, how to film and how to turn it into an ad.',
      'How to film a customer testimonial',
      'One sentence from a happy customer carries more weight than ten of yours. One of Tasker\'s best ads is a customer review. Here is how to film one.',
      f'''<h2>What to ask</h2>
{ol(['What was bothering you before?', 'Why did you choose us?', 'What changed?', 'Who would you recommend us to?'])}
<p>Do not tell the customer what to say. Let them speak in their own words and pick the best line.</p>
<h2>How to film</h2>
{ul(['Vertical, phone at eye level.', 'Customer facing the window.', 'Quiet around, phone close.', 'Also film a few shots of what they talk about.'])}
<h2>Turning it into an ad</h2>
<p>Open with a close-up of the result, then the customer\'s strongest line, then the demo and one call to action. Fifteen to twenty seconds. Always get written consent to use it in ads.</p>''',
      [('Does the customer have to talk to camera?', 'It is strongest, but a voice over shots of the result works too.')],
      ['tasker-recenze', 'magu-nikola'], '2027-04-13', label='Customer testimonials')

obor(E, 'video-ads-for-car-dealers', 'Video ads for car dealers | Reklo',
     'How to make video ads for a used car dealer that bring in buyers. What to film on every car and how to build trust.',
     'Video ads for car dealers',
     'Used car buyers are most afraid of being ripped off. A video where the seller shows the car honestly, flaws included, sells more than shiny photos.',
     ['Honesty builds trust: a seller who shows a scratch and says what the car needs seems like someone to trust. A short walkaround with commentary replaces the first phone call.', 'The interior and the engine starting are the two shots buyers watch most.'],
     ['<b>A walkaround</b> with commentary.', '<b>Starting the engine</b>.', '<b>The interior</b>: seats, wheel, screen, trunk.', '<b>An honest detail</b>: a scratch, wear.', '<b>Handing over the keys</b>.'],
     ['<b>A specific car</b> targeted nearby.', '<b>We buy cars</b> for sellers.', '<b>Financing and warranty</b>.', '<b>New arrivals</b> every week.'],
     [('Should I film every car?', 'Ideally yes, a minute per car on your phone.')],
     ['tasker-auto', 'nabor'], '2027-04-27', label='Car dealers')

guide(E, 'facebook-ads-for-small-business', 'Facebook ads for small business on a small budget | Reklo',
      'How to run Facebook and Instagram ads as a small business on a small budget: how much to spend, what to focus on and what to avoid.',
      'Facebook ads on a small budget',
      'On a small budget you cannot test blind. Every dollar has to go to an ad with a real chance of selling. Here is how.',
      f'''<h2>Rules for a small budget</h2>
{ol(['One campaign, one goal.', 'Target the area where customers actually are.', 'Three to five different videos, not one.', 'After a few days keep only the cheapest per result.', 'Do not change the ad every day.'])}
<h2>Where to save</h2>
<p>Small businesses lose the most money on videos that do not work. Film on your phone, have them scored and run only the strongest.</p>
<h2>How much to spend</h2>
<p>A modest daily budget for a week is enough for a local first test. Then compare cost per customer with what one customer earns you.</p>''',
      [('Do ads work with a few hundred dollars a month?', 'Yes, if you target your area and have a video that stops people.')],
      ['tasker-auto', 'vouchery'], '2027-05-11', label='Ads on a small budget')

obor(E, 'video-ads-for-florists', 'Video ads for florists | Reklo',
     'How to make a florist video ad that sells bouquets for holidays and every day. What to film in the shop on a phone.',
     'Video ads for florists',
     'Flowers are one of the most rewarding things to film. Yet most florists post photos of finished bouquets. A video of a bouquet being made sells far more.',
     ['People buy flowers as gifts and want to know they will make someone happy. A florist tying a bouquet and saying who it is for answers exactly that.', 'Valentine\'s, Mother\'s Day and Christmas are peaks. Launch ads two weeks ahead.'],
     ['<b>Tying a bouquet</b> from first stem to ribbon.', '<b>The florist</b> saying who it is for.', '<b>Handover or delivery</b>.', '<b>The shop full of flowers</b> in the morning.'],
     ['<b>Valentine\'s and Mother\'s Day</b> pre-orders.', '<b>Same-day delivery</b>.', '<b>Wedding flowers</b>.', '<b>Office flower subscriptions</b>.'],
     [('When should Mother\'s Day ads start?', 'About two weeks before, so people can order in time.')],
     ['vouchery', 'magu-tereza'], '2027-05-25', label='Florists')

guide(E, 'what-is-ugc-video', 'What is UGC video, and how to make it for your business | Reklo',
      'What UGC video is, why it works in ads and how to make it for your business without influencers or a big budget.',
      'What is UGC video?',
      'UGC means user-generated content: video that looks like it was filmed by an ordinary customer, not a company. It works in ads because it does not feel like an ad.',
      f'''<h2>Why UGC works</h2>
<p>People trust people more than brands. A phone video of someone talking naturally about a product feels like a friend\'s recommendation. In our data exactly these elements sold most: a person talking naturally, a real setting, no studio production.</p>
<h2>Where to get UGC</h2>
{ul(['Happy customers, with consent.', 'Employees who know the product best.', 'The owner. Yes, you.', 'Creators who make UGC for a fee.'])}
<h2>How to film it yourself</h2>
{ol(['Phone vertical, front camera.', 'A situation the viewer knows.', 'The product in hand and in use.', 'One sentence on why you love it.', 'No memorised script.'])}''',
      [('Do I need an influencer?', 'No. An ordinary person speaking naturally worked best in our data.')],
      ['magu-julie', 'tasker-auto'], '2027-06-08', label='UGC video')

obor(E, 'video-ads-for-coffee-shops', 'Video ads for coffee shops | Reklo',
     'How to make a coffee shop video ad that brings new guests and regulars. What to film behind the counter on a phone.',
     'Video ads for coffee shops',
     'A coffee shop sells atmosphere and people. A barista who knows guests by name is a better ad than a latte art photo.',
     ['Short videos of coffee being made are among the most watched on Instagram. In an ad, add a person and one sentence.', 'Regulars are the core of a coffee shop. Ads targeting a few blocks around you bring people who come back.'],
     ['<b>Making coffee</b> up close: grinding, espresso, milk.', '<b>The barista</b> and one line about today\'s coffee.', '<b>Guests</b> at tables, with consent.', '<b>Pastries</b> in warm light.'],
     ['<b>Breakfast</b> for the neighbourhood.', '<b>A seasonal drink</b>.', '<b>Work-friendly space</b>, Wi-Fi and outlets.', '<b>Events and evenings</b>.'],
     [('How much does a coffee shop video cost?', P)],
     ['restaurace', 'magu-nikola'], '2027-06-22', label='Coffee shops')

guide(E, 'how-to-tell-if-your-facebook-ad-is-working', 'How to tell if your Facebook ad is working | Reklo',
      'Which numbers in Ads Manager to watch to know whether your Facebook and Instagram ads work: cost per result, CTR, frequency.',
      'How to tell if your ad is working',
      'Ads Manager shows dozens of numbers. For a small business four matter. Here they are and what to do about them.',
      f'''<h2>Four numbers</h2>
{ol(['<b>Cost per result.</b> What one lead, booking or purchase costs.', '<b>Click-through rate.</b> Low usually means a weak opening.', '<b>3-second hold.</b> Whether the video stops people.', '<b>Frequency.</b> How many times one person saw it.'])}
<h2>What to do when</h2>
{ul(['<b>Cost per result high, CTR low:</b> change the opening.', '<b>CTR good but no sales:</b> the problem is your website or offer.', '<b>Frequency and cost rising together:</b> people know the video, you need a new one.', '<b>All good:</b> raise the budget gradually.'])}''',
      [('How soon can I tell?', 'Usually after a few days and dozens of results. Earlier it is mostly chance.')],
      ['magu-tereza', 'tasker-detaily'], '2027-07-13', label='Is my ad working?')

obor(E, 'video-ads-for-wineries', 'Video ads for wineries and wine shops | Reklo',
     'How to make a video ad for a winery or wine shop that sells wine, tastings and cellar visits. What to film on a phone.',
     'Video ads for wineries',
     'Wine sells through story: the vineyard, the cellar and the person who makes it. A winemaker pouring and saying two sentences about the wine sells more than a bottle shot.',
     ['People buy from wineries for the experience and the relationship. A winemaker speaking naturally is the strongest element.', 'Peaks are harvest, tasting events and the holidays.'],
     ['<b>Pouring into a glass</b> up close.', '<b>The winemaker in the cellar</b>.', '<b>The vineyard</b> in warm light.', '<b>Guests at a tasting</b>.'],
     ['<b>Tastings and tours</b>.', '<b>Holiday gift boxes</b>.', '<b>Online shop and delivery</b>.', '<b>Private events</b>.'],
     [('Can I advertise wine on Facebook?', 'Yes, with restrictions by country and audience age. Meta requires targeting adults.')],
     ['vecirek', 'restaurace'], '2027-07-27', label='Wineries')

guide(E, 'meta-pixel-setup', 'Meta Pixel setup: how to install it and why you need it | Reklo',
      'What the Meta Pixel is, why Facebook ads do not sell without it, how to install it on your website and what the Conversions API is.',
      'How to set up the Meta Pixel',
      'Without measurement you do not know which ad sells, and Meta does not know who to show it to. The Meta Pixel is a piece of code on your website that fixes that.',
      f'''<h2>What the Pixel does</h2>
<p>It records when someone from an ad does something important on your site: buys, fills in a form, books. Meta learns what buyers look like and shows the ad to similar people.</p>
<h2>How to install it</h2>
{ol(['In Meta Business Suite open Events Manager.', 'Choose Connect data sources, then Web.', 'Name the Pixel and enter your website.', 'On Shopify, WordPress, Wix or Squarespace use their integration. Otherwise paste the code into your site header.', 'Set up events: purchase, lead, booking.', 'Check it with Test Events.'])}
<h2>Conversions API</h2>
<p>Some browsers block tracking. The Conversions API sends events straight from your server, so you get more data. Most store platforms offer it as an add-on.</p>
<p>Remember your cookie banner: in the EU tracking may only start after the visitor consents.</p>''',
      [('Do I need the Pixel for message ads?', 'Not necessarily. For message and instant form ads Meta measures results itself.')],
      ['magu-julie'], '2027-08-10', label='Meta Pixel', rules=False)

obor(E, 'video-ads-for-pet-groomers', 'Video ads for pet groomers and vets | Reklo',
     'How to make a video ad for a pet groomer, vet or pet service that brings new clients. What to film on a phone.',
     'Video ads for pet groomers and vets',
     'Pets are the most watched thing on social media. A dog\'s makeover after grooming, or a calm vet with a nervous puppy, sells your service on its own.',
     ['Owners want to see their pet will feel good. Calm, gentle hands and a happy dog are the proof.', 'Grooming before and after is one of the most rewarding formats there is.'],
     ['<b>The dog before and after</b> grooming.', '<b>Hands at work</b> up close.', '<b>The owner at pickup</b> and their reaction.', '<b>The vet</b> explaining one common thing.'],
     ['<b>Open grooming slots</b>.', '<b>Vaccinations and check-ups</b>.', '<b>Pet sitting and walking</b>.', '<b>Gift cards</b>.'],
     [('How much does a pet grooming video cost?', P)],
     ['tasker-recenze', 'tasker-detaily'], '2027-08-24', label='Pet groomers and vets')

guide(E, 'how-to-ab-test-facebook-ads', 'How to A/B test Facebook ads | Reklo',
      'How to test Facebook and Instagram ads so you know which video sells. How many versions, how long and what to change.',
      'How to A/B test your ads',
      'Nobody knows in advance which ad will win. Not even an agency. So it pays to run several versions side by side and let the data decide.',
      f'''<h2>What to test</h2>
{ol(['The opening. It has the biggest impact.', 'The angle: problem, joy, occasion.', 'The person on screen.', 'Copy and button last.'])}
<h2>How to set it up</h2>
{ul(['Three to five videos in one ad set.', 'Same targeting and budget for all.', 'Change one thing at a time.', 'Let it run for at least several days.'])}
<h2>How to judge</h2>
<p>Cost per result decides, not likes. Keep the winner running and add new versions with different openings in the next round. Reklo makes several versions from one shoot and scores each in advance, so only the strongest go into your test.</p>''',
      [('How many versions should I test?', 'Three to five. More splits the budget too thin.')],
      ['vecirek', 'restaurace', 'novorocni'], '2027-09-14', label='A/B testing ads')

obor(E, 'video-ads-for-yoga-studios', 'Video ads for yoga and pilates studios | Reklo',
     'How to make a video ad for a yoga or pilates studio that brings new students to a first class. What to film on a phone.',
     'Video ads for yoga and pilates studios',
     'New students fear they will not keep up. An ad showing a calm class, a friendly teacher and normal people dissolves that fear.',
     ['Atmosphere sells: light, calm, the teacher\'s voice. A short clip from a class works better than a demanding pose.', 'September and January are when people start. Prepare ads ahead.'],
     ['<b>A clip from class</b> in soft light.', '<b>The teacher</b> with one line for beginners.', '<b>The studio</b> before class.', '<b>A student after class</b>, with consent.'],
     ['<b>A free or low-cost first class</b>.', '<b>Beginner courses</b>.', '<b>Class packs and memberships</b>.', '<b>Corporate yoga</b>.'],
     [('Should I show advanced poses?', 'Better not. They put beginners off.')],
     ['vouchery', 'tasker-auto'], '2027-09-28', label='Yoga and pilates studios')

guide(E, 'holiday-facebook-ads', 'Holiday Facebook and Instagram ads: when and how | Reklo',
      'How to prepare holiday Facebook and Instagram ads for a small business: when to start, what to film and how to sell gifts and vouchers.',
      'Holiday ads on Facebook and Instagram',
      'Before the holidays everyone advertises and ads get pricier. The winners start early and have a video that stops people. At Vista Resort holiday vouchers are one of the strongest campaigns of the year.',
      f'''<h2>When to start</h2>
{ul(['Film in October while it is quiet.', 'Launch in mid-November.', 'Most gifts are bought in the first two weeks of December.', 'Sell gift cards until Christmas Eve, they can be e-mailed.'])}
<h2>What sells</h2>
<p>A situation, not a discount. "Know someone who has time for everyone except themselves?" sold more vouchers than any percentage off. A gift is about the person you give it to.</p>
<h2>What to film</h2>
{ul(['Wrapping a gift or handing over a voucher.', 'The experience the gift brings.', 'A person saying who they would give it to.', 'Warm light, no studio backdrop.'])}''',
      [('Are holiday ads worth it if they cost more?', 'Yes if you sell gifts. People buy more and faster in December.')],
      ['vouchery', 'magu-tereza'], '2027-10-12', label='Holiday ads')

obor(E, 'video-ads-for-med-spas', 'Video ads for med spas and aesthetic clinics | Reklo',
     'How to make a video ad for a med spa or aesthetic clinic that fills appointments and follows Meta\'s health advertising rules.',
     'Video ads for med spas',
     'Clients choose an aesthetic clinic by trust and safety. A calm practitioner explaining a treatment builds that trust better than glossy before and after shots, which Meta often restricts anyway.',
     ['Show the person, the place and the process. A practitioner who speaks clearly and kindly is the strongest element.', 'Meta restricts ads that play on body image or promise outcomes. Focus on experience, safety and expertise.'],
     ['<b>The practitioner</b> explaining one treatment.', '<b>The clinic</b>: calm, clean, welcoming.', '<b>Close-ups of preparation</b>, nothing graphic.', '<b>A client\'s words</b> about the experience, with consent.'],
     ['<b>Consultations</b>.', '<b>Seasonal skincare treatments</b>.', '<b>Gift cards</b>.', '<b>Memberships</b>.'],
     [('Can I show before and after?', 'Often restricted for cosmetic procedures. Process and experience are safer.')],
     ['vouchery', 'tasker-recenze'], '2027-10-26', label='Med spas')

guide(E, 'why-facebook-ads-are-not-working', 'Why your Facebook ads are not working: 7 common reasons | Reklo',
      'Why your Facebook or Instagram ads are not working. The seven most common reasons for small businesses and how to fix them.',
      'Why your Facebook ads are not working',
      'Most small businesses that say ads do not work make the same mistakes. Here are the seven most common.',
      f'''{ol(['<b>One video running for a month.</b> People tire of it and costs rise.', '<b>The wrong objective.</b> Engagement instead of sales.', '<b>A video that looks like an ad.</b> Logo, music, slogan.', '<b>The offer right at the start.</b> People do not yet know why they should want it.', '<b>No measurement.</b> Without the Pixel you do not know what sells.', '<b>Too narrow an audience.</b> The algorithm has no one to show it to.', '<b>Changes every day.</b> Meta never gets to learn.'])}
<p>Better videos and more versions at once fix most of this. You can score a video you already have for free.</p>''',
      [('Is my budget the problem?', 'Rarely. More often it is the video and the campaign objective.')],
      ['tasker-auto', 'vouchery'], '2027-11-09', label='Why ads are not working')

obor(E, 'video-ads-for-wedding-businesses', 'Video ads for wedding venues and vendors | Reklo',
     'How to make video ads for a wedding venue, photographer, florist or caterer that bring inquiries for next season.',
     'Video ads for wedding businesses',
     'Couples plan a year ahead and choose with their hearts. A video from a real wedding sells a venue or service more than a brochure.',
     ['The strongest ads show emotion and place: the bride arriving, the first dance, a table at sunset. Plus one line from the couple or the coordinator.', 'Inquiries for next season come mainly from January to March.'],
     ['<b>The venue</b> during setup and the wedding.', '<b>Details</b>: tables, flowers, cake.', '<b>The couple</b> saying why they chose you, with consent.', '<b>The coordinator</b> and one line about what they handle.'],
     ['<b>Open dates next year</b>.', '<b>Venue tours</b>.', '<b>Micro weddings</b>.', '<b>Wedding fairs</b>.'],
     [('When should wedding ads run?', 'Mainly January to March, when couples choose.')],
     ['vecirek', 'restaurace'], '2027-11-23', label='Wedding businesses')

guide(E, 'reels-vs-tiktok', 'Reels vs TikTok: where should your business post video? | Reklo',
      'Instagram Reels or TikTok? Where a small business has better chances, how audiences and ads differ and whether you can use the same video.',
      'Reels vs TikTok',
      'Both want short vertical video. Audiences, style and ads differ though. Here is where to start.',
      f'''<h2>Where your audience is</h2>
{ul(['<b>Instagram and Facebook</b>: a wider age range, local services, restaurants, salons, hotels.', '<b>TikTok</b>: younger audiences, impulse products, striking transformations.'])}
<h2>Can you use the same video?</h2>
<p>Mostly yes. A phone video of a person speaking naturally works on both. TikTok is watched more with sound, Instagram more muted, so captions are a must.</p>
<h2>Ads</h2>
<p>For most local businesses Meta is easier to start with: one ad runs on Facebook and Instagram. TikTok has a higher minimum budget and suits you once you know which video sells.</p>''',
      [('Should I be on both?', 'Organically yes, with the same videos. Start ads on one platform.')],
      ['tasker-detaily', 'magu-nikola'], '2027-12-14', label='Reels vs TikTok')

obor(E, 'video-ads-for-local-food-producers', 'Video ads for farms and local food producers | Reklo',
     'How to make a video ad for a farm, local producer or market stall that brings customers to your shop and online store.',
     'Video ads for local food producers',
     'People buy from local producers for the story and the trust. A video where the farmer shows where the food comes from sells more than a price tag.',
     ['Origin and the hands that make the food are the strongest argument. A short shot from the farm or workshop and one line from the maker are enough.', 'Regulars are the base, so target your area and remind people before market days.'],
     ['<b>Production</b> up close: cheese, bread, honey, vegetables.', '<b>The maker</b> and one line on what they do differently.', '<b>The market stall</b> full of people.', '<b>Packing and delivery</b>.'],
     ['<b>Where to find us this week</b>.', '<b>Boxes and subscriptions</b>.', '<b>Online shop and delivery</b>.', '<b>Seasonal produce</b>.'],
     [('How much does a farm video cost?', P)],
     ['magu-tereza', 'tasker-detaily'], '2027-12-28', label='Local food producers')
