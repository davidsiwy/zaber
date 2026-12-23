"""English pieces for the week on the homepage. All of them were made by Reklo in English (tools/tyden.py explains the fields)."""
EN = dict(
    h1=[('Ads', 'pill', 'that sell.'), ('And posts', 'fan', 'for the whole month.')], fan=['en-t-friend', 'en-t-forest', 't-setmi'],
    group='Example: one week in the Reklo app', menu=['Create videos', 'Overview', 'Finished', 'Footage', 'Scoring', 'Instagram', 'Brand'], head='4 new pieces ready for you', week='This week',
    tiles=[('ad', 'z-webu/en-reklama', 'en-t-ad', 63, 'Ad', 'This Is Still Prague'), ('reel', 'app/en-forest', 'en-t-forest', 58, 'Reel', 'Forest Spa in Prague'), ('car', '', 'en-t-rounds', 76, 'Carousel', 'Four hours, three rounds'), ('car', '', 'en-t-friend', 74, 'Carousel', 'For a Friend with Everything')],
    days=[('po', 'Mon', '7:00 PM', 'Reel', 'reel', 'en-t-forest', 'Monday 7 PM, reel', 'Monday 7 PM: reel Forest Spa in Prague'), ('ut', 'Tue', 'Film', '5 clips', '', '', 'Tuesday, what to film', 'Tuesday: what to film next'),
          ('st', 'Wed', '6:30 PM', 'Carousel', 'car', 'en-t-table', 'Wednesday 6:30 PM, carousel', 'Wednesday 6:30 PM: carousel The Table Can Wait'), ('ct', 'Thu', '6:30 PM', 'Carousel', 'car', 'en-t-rounds', 'Thursday 6:30 PM, carousel', 'Thursday 6:30 PM: carousel Four hours, three rounds'),
          ('pa', 'Fri', '7:00 PM', 'Reel', 'reel', 't-setmi', 'Friday 7 PM, reel', 'Friday 7 PM: reel Before Dark'), ('so', 'Sat', '6:30 PM', 'Carousel', 'car', 'en-t-quiet', 'Saturday 6:30 PM, carousel', 'Saturday 6:30 PM: carousel Four Quiet Hours in Prague'),
          ('ne', 'Sun', '7:00 PM', 'Carousel', 'car', 'en-t-friend', 'Sunday 7 PM, carousel', 'Sunday 7 PM: carousel For a Friend with Everything')],
    ad=('This Is Still Prague', 'ad for the whole week', 'All week, ad'), sponsored='Sponsored',
    todo=('What to film next', 'Tips after your last videos', [('On your phone', 'Film vertically and close to the person.'), ('In motion', 'Water poured on hot stones, feet stepping into the pond, steam.'), ('With sound', '10 seconds of water, birds and the hiss of the sauna.'), ('In their own words', 'A small stumble is better than a memorized line.')]),
    phone=[('reel', 'po', 'app/en-forest', 'en-forest', 'Come spend four hours at our forest spa in Prague 5.', ''), ('todo', 'ut'), ('ig', 'st', ['en-p-table1', 'en-p-table2', 'en-p-table3'], 'The spa has three saunas, a steam room, a jacuzzi and a natural pond, all in the forest.'), ('ig', 'ct', ['en-p-rounds1', 'en-p-rounds2', 'en-p-rounds3'], 'First time in a sauna? Save this plan and send it to the person you\'re bringing.'),
           ('reel', 'pa', 'app/en-dark', 'setmi', 'A quiet evening in the forest, eight minutes from the centre of Prague.', ''), ('ig', 'so', ['en-p-quiet1', 'en-p-quiet2'], 'If it\'s a present, a gift voucher works any day of the week.'), ('ig', 'ne', ['en-p-friend1', 'en-p-friend2'], 'For the friend who always says they don\'t need anything.'),
           ('reel', 'ad', 'z-webu/en-reklama', 'en-t-ad', '', 'Book a visit')],
    follow='Follow', grid=[('en-t-forest', 1), ('en-t-friend', 0), ('t-setmi', 1), ('en-t-table', 0), ('en-t-rounds', 0), ('en-t-quiet', 0), ('en-t-ad', 1)],
)
