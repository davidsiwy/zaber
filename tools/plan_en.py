"""English pages scheduled for 2027. Each appears on its publish date (daily GitHub job)."""
from pages import ul, ol
from plan_helpers import obor, guide

P = 'Plans start at $89 a month and your first video is free, no card needed.'
E = 'en'

obor(E, 'video-ads-for-real-estate-agents', 'Video ads for real estate agents: what to film | Reklo',
     'How to make video ads for a real estate agent that bring in sellers and buyers. What to film on a phone and what to promote.',
     'Video ads for real estate agents',
     'Most agents advertise the property. An ad that wins new listings has to sell you: that selling with you is faster, calmer and gets a better price.',
     ['Sellers choose an agent by trust. A video where you talk about a specific sale, what you did and how long it took, builds more trust than a headshot and a logo.', 'Buyers want to see a home the way they would in person: the approach, the light, the view. Not wide-angle photos that double the room.'],
     ['<b>You at a sold home</b> and one sentence on how the sale went.', '<b>A one-take walkthrough</b> from the door to the window.', '<b>The detail that sells it</b>: the view, the deck, the kitchen.', '<b>A client who sold or bought</b>, with consent.', '<b>The neighbourhood</b>: the coffee shop, the park.'],
     ['<b>Free home valuation</b> for your area.', '<b>A specific listing</b> for buyers.', '<b>Sold in X days</b> as proof for sellers.', '<b>Property management</b> for landlords.'],
     [('How much does a real estate video cost?', 'With a videographer, hundreds of dollars per listing. ' + P)],
     ['tasker-auto', 'nabor'], '2027-01-26', label='Real estate agents')

obor(E, 'video-ads-for-dentists', 'Video ads for dentists and private clinics | Reklo',
     'How to make a video ad for a dental practice or private clinic that brings new patients and stays within health advertising rules.',
     'Video ads for dentists and clinics',
     'Patients do not choose a dentist by equipment but by whether they will feel scared. A video of a dentist speaking calmly and kindly removes that fear better than any slogan.',
     ['The strongest healthcare ads show a person, not technology: a dentist or nurse explaining in a sentence or two what to expect. Calm and clarity sell.', 'Meta applies stricter rules to health: no promised outcomes, no prohibited before and after images, nothing that plays on insecurity about appearance.'],
     ['<b>The dentist explaining one common thing</b>, such as how a cleaning works.', '<b>Arriving at the practice</b> and reception.', '<b>Calm details</b>: light, clean instruments, a smile.', '<b>A patient after treatment</b>, only with consent and no medical details.'],
     ['<b>Cleanings</b> for new patients nearby.', '<b>Open appointments</b> this month.', '<b>Whitening and cosmetic care</b>, within the rules.', '<b>Kids\' check-ups</b>.'],
     [('Can I show before and after?', 'For some procedures Meta restricts it. A dentist explaining the process is safer.')],
     ['tasker-recenze', 'vouchery'], '2027-02-23', label='Dentists and clinics')

obor(E, 'video-ads-for-contractors', 'Video ads for contractors and remodelers | Reklo',
     'How to make a video ad for a contractor, remodeler or roofer that brings in leads. What to film on site and how to show the result.',
     'Video ads for contractors',
     'A remodel is a big decision and a big fear: of cost, of delays, of mess. A video from a real job with someone who knows what they are doing shrinks that fear.',
     ['Before and after brings the most leads, plus one sentence from the owner or foreman on what was hardest and how they solved it.', 'Customers notice details: a tidy site, covered floors, tools in order. To them it is a sign their home will be treated the same way.'],
     ['<b>Before, during and after</b>, always from the same spot.', '<b>The foreman</b> saying what was done.', '<b>Craft details</b>: joints, corners, finishes.', '<b>The handover</b> and the client\'s reaction, with consent.', '<b>The clean-up</b>. Few show it, which is why it works.'],
     ['<b>Kitchen and bathroom remodels</b> nearby.', '<b>Open spring slots</b>.', '<b>Testimonials</b> as short videos.', '<b>Hiring tradespeople</b>.'],
     [('How do I film before and after?', 'Put your phone in the same spot at the same height. Mark the spot.')],
     ['tasker-recenze', 'tasker-detaily'], '2027-03-23', label='Contractors')

obor(E, 'video-ads-for-car-dealers', 'Video ads for car dealers | Reklo',
     'How to make video ads for a used car dealer that bring in buyers. What to film on every car and how to build trust.',
     'Video ads for car dealers',
     'Used car buyers are most afraid of being ripped off. A video where the seller shows the car honestly, flaws included, sells more than shiny photos.',
     ['Honesty builds trust: a seller who shows a scratch and says what the car needs seems like someone to trust. A short walkaround with commentary replaces the first phone call.', 'The interior and the engine starting are the two shots buyers watch most.'],
     ['<b>A walkaround</b> with commentary.', '<b>Starting the engine</b>.', '<b>The interior</b>: seats, wheel, screen, trunk.', '<b>An honest detail</b>: a scratch, wear.', '<b>Handing over the keys</b>.'],
     ['<b>A specific car</b> targeted nearby.', '<b>We buy cars</b> for sellers.', '<b>Financing and warranty</b>.', '<b>New arrivals</b> every week.'],
     [('Should I film every car?', 'Ideally yes, a minute per car on your phone.')],
     ['tasker-auto', 'nabor'], '2027-04-27', label='Car dealers')

obor(E, 'video-ads-for-florists', 'Video ads for florists | Reklo',
     'How to make a florist video ad that sells bouquets for holidays and every day. What to film in the shop on a phone.',
     'Video ads for florists',
     'Flowers are one of the most rewarding things to film. Yet most florists post photos of finished bouquets. A video of a bouquet being made sells far more.',
     ['People buy flowers as gifts and want to know they will make someone happy. A florist tying a bouquet and saying who it is for answers exactly that.', 'Valentine\'s, Mother\'s Day and Christmas are peaks. Launch ads two weeks ahead.'],
     ['<b>Tying a bouquet</b> from first stem to ribbon.', '<b>The florist</b> saying who it is for.', '<b>Handover or delivery</b>.', '<b>The shop full of flowers</b> in the morning.'],
     ['<b>Valentine\'s and Mother\'s Day</b> pre-orders.', '<b>Same-day delivery</b>.', '<b>Wedding flowers</b>.', '<b>Office flower subscriptions</b>.'],
     [('When should Mother\'s Day ads start?', 'About two weeks before, so people can order in time.')],
     ['vouchery', 'magu-tereza'], '2027-05-25', label='Florists')

obor(E, 'video-ads-for-coffee-shops', 'Video ads for coffee shops | Reklo',
     'How to make a coffee shop video ad that brings new guests and regulars. What to film behind the counter on a phone.',
     'Video ads for coffee shops',
     'A coffee shop sells atmosphere and people. A barista who knows guests by name is a better ad than a latte art photo.',
     ['Short videos of coffee being made are among the most watched on Instagram. In an ad, add a person and one sentence.', 'Regulars are the core of a coffee shop. Ads targeting a few blocks around you bring people who come back.'],
     ['<b>Making coffee</b> up close: grinding, espresso, milk.', '<b>The barista</b> and one line about today\'s coffee.', '<b>Guests</b> at tables, with consent.', '<b>Pastries</b> in warm light.'],
     ['<b>Breakfast</b> for the neighbourhood.', '<b>A seasonal drink</b>.', '<b>Work-friendly space</b>, Wi-Fi and outlets.', '<b>Events and evenings</b>.'],
     [('How much does a coffee shop video cost?', P)],
     ['restaurace', 'magu-nikola'], '2027-06-22', label='Coffee shops')

obor(E, 'video-ads-for-wineries', 'Video ads for wineries and wine shops | Reklo',
     'How to make a video ad for a winery or wine shop that sells wine, tastings and cellar visits. What to film on a phone.',
     'Video ads for wineries',
     'Wine sells through story: the vineyard, the cellar and the person who makes it. A winemaker pouring and saying two sentences about the wine sells more than a bottle shot.',
     ['People buy from wineries for the experience and the relationship. A winemaker speaking naturally is the strongest element.', 'Peaks are harvest, tasting events and the holidays.'],
     ['<b>Pouring into a glass</b> up close.', '<b>The winemaker in the cellar</b>.', '<b>The vineyard</b> in warm light.', '<b>Guests at a tasting</b>.'],
     ['<b>Tastings and tours</b>.', '<b>Holiday gift boxes</b>.', '<b>Online shop and delivery</b>.', '<b>Private events</b>.'],
     [('Can I advertise wine on Facebook?', 'Yes, with restrictions by country and audience age. Meta requires targeting adults.')],
     ['vecirek', 'restaurace'], '2027-07-27', label='Wineries')

obor(E, 'video-ads-for-pet-groomers', 'Video ads for pet groomers and vets | Reklo',
     'How to make a video ad for a pet groomer, vet or pet service that brings new clients. What to film on a phone.',
     'Video ads for pet groomers and vets',
     'Pets are the most watched thing on social media. A dog\'s makeover after grooming, or a calm vet with a nervous puppy, sells your service on its own.',
     ['Owners want to see their pet will feel good. Calm, gentle hands and a happy dog are the proof.', 'Grooming before and after is one of the most rewarding formats there is.'],
     ['<b>The dog before and after</b> grooming.', '<b>Hands at work</b> up close.', '<b>The owner at pickup</b> and their reaction.', '<b>The vet</b> explaining one common thing.'],
     ['<b>Open grooming slots</b>.', '<b>Vaccinations and check-ups</b>.', '<b>Pet sitting and walking</b>.', '<b>Gift cards</b>.'],
     [('How much does a pet grooming video cost?', P)],
     ['tasker-recenze', 'tasker-detaily'], '2027-08-24', label='Pet groomers and vets')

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

obor(E, 'video-ads-for-wedding-businesses', 'Video ads for wedding venues and vendors | Reklo',
     'How to make video ads for a wedding venue, photographer, florist or caterer that bring inquiries for next season.',
     'Video ads for wedding businesses',
     'Couples plan a year ahead and choose with their hearts. A video from a real wedding sells a venue or service more than a brochure.',
     ['The strongest ads show emotion and place: the bride arriving, the first dance, a table at sunset. Plus one line from the couple or the coordinator.', 'Inquiries for next season come mainly from January to March.'],
     ['<b>The venue</b> during setup and the wedding.', '<b>Details</b>: tables, flowers, cake.', '<b>The couple</b> saying why they chose you, with consent.', '<b>The coordinator</b> and one line about what they handle.'],
     ['<b>Open dates next year</b>.', '<b>Venue tours</b>.', '<b>Micro weddings</b>.', '<b>Wedding fairs</b>.'],
     [('When should wedding ads run?', 'Mainly January to March, when couples choose.')],
     ['vecirek', 'restaurace'], '2027-11-23', label='Wedding businesses')

obor(E, 'video-ads-for-local-food-producers', 'Video ads for farms and local food producers | Reklo',
     'How to make a video ad for a farm, local producer or market stall that brings customers to your shop and online store.',
     'Video ads for local food producers',
     'People buy from local producers for the story and the trust. A video where the farmer shows where the food comes from sells more than a price tag.',
     ['Origin and the hands that make the food are the strongest argument. A short shot from the farm or workshop and one line from the maker are enough.', 'Regulars are the base, so target your area and remind people before market days.'],
     ['<b>Production</b> up close: cheese, bread, honey, vegetables.', '<b>The maker</b> and one line on what they do differently.', '<b>The market stall</b> full of people.', '<b>Packing and delivery</b>.'],
     ['<b>Where to find us this week</b>.', '<b>Boxes and subscriptions</b>.', '<b>Online shop and delivery</b>.', '<b>Seasonal produce</b>.'],
     [('How much does a farm video cost?', P)],
     ['magu-tereza', 'tasker-detaily'], '2027-12-28', label='Local food producers')
