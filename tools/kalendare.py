"""Marketingový kalendář 2027 pro další anglicky mluvící země: Británie s Irskem, Kanada, Austrálie. Každá země má svoje svátky, svůj text i soubor .ics.
Řádek je (kdy, co, k čemu) a kdy je MM-DD (den v týdnu se dopočítá), nebo (text, co, k čemu, [(od, do), …]) pro rozsahy, nebo jen text bez data."""
from pages import page
from napady import kal, U
import kalendar_ics as K

M = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
R = lambda t, a, b, co, k: (t, co, k, [(a, b)])
LEV = ('all month', 'Cheaper ads', 'Fewer companies advertise after Christmas. A good time to test new videos')
BF = 'The most expensive ads of the year. Skip it unless your offer is strong'
EV = 'A digital gift card sells right up to Christmas Eve'
WD = 'Better to show who works with you than to run a discount'
SIL = 'Opening hours and a thank you, nothing more'

UK = [
 [('01-01', 'New Year\'s Day', 'Bank holiday. In Scotland Monday 4 January is off too'),
  ('all month', 'Dry January and Veganuary', 'A new dish or an alcohol-free drink gives you something to show'),
  ('01-25', 'Burns Night', 'Haggis, whisky, a set menu. Open bookings in the first week of January'), LEV],
 [('02-01', 'St Brigid\'s Day in Ireland', 'Bank holiday in Ireland. Say whether you are open'),
  ('02-06', 'Lunar New Year', 'Restaurants, bakeries, gifts'),
  ('02-09', 'Pancake Day', 'Cafés, pubs, families. Film the flip and keep the landing for the end'),
  ('02-14', 'Valentine\'s Day', 'Gift cards from 1 February, tables from late January'),
  ('mid-February', 'Half-term', 'Dates vary by council. Days out, workshops for kids')],
 [('03-01', 'St David\'s Day and new 27 plates', 'Daffodils and Welsh cakes in Wales. Car dealers, detailers and driving schools everywhere'),
  ('03-04', 'World Book Day', 'Costumes, bookshops, schools'),
  ('03-07', 'Mother\'s Day', 'One of the strongest dates for gift cards and flowers. Start on 15 February, straight after Valentine\'s Day'),
  ('03-08', 'International Women\'s Day', WD),
  R('9 or 10 Mar', '03-09', '03-10', 'Eid al-Fitr', 'The date depends on the moon. Sweets, gifts, family meals'),
  ('03-17', 'St Patrick\'s Day', 'A day off in Ireland and Northern Ireland, a busy night for pubs everywhere'),
  R('26 to 29 Mar', '03-26', '03-29', 'Easter weekend', 'Good Friday to Easter Monday, early this year. Scotland has no bank holiday on the Monday'),
  ('03-28', 'Clocks go forward', 'Lighter evenings: pub gardens, outdoor classes, gardening')],
 [('04-01', 'April Fools\' Day', 'Only with a really good idea, and only before noon'),
  ('04-06', 'New tax year', 'Accountants and bookkeepers: what changes and what to send you'),
  ('04-22', 'Earth Day', 'Repair instead of replace'),
  ('04-23', 'St George\'s Day', 'Pubs, bakeries, food grown in England')],
 [('05-03', 'Early May bank holiday', 'A long weekend for gardens, DIY and short breaks. Post your opening hours by Thursday'),
  ('late May', 'Chelsea Flower Show', 'Garden centres, landscapers, florists'),
  ('05-31', 'Spring bank holiday', 'Half-term in most of England. Days out, camps, short trips'),
  ('all month', 'Weddings', 'Hair, make-up, flowers, photos')],
 [('06-07', 'June bank holiday in Ireland', 'A long weekend. Say whether you are open'),
  ('06-20', 'Father\'s Day', 'Tools, experiences, cars, Sunday lunch'),
  ('from late June', 'Wimbledon', 'Strawberries, pub gardens, tennis lessons')],
 [('07-12', 'Bank holiday in Northern Ireland', 'Say whether you are open'),
  ('late July', 'School summer holidays', 'Scotland breaks up in late June. Camps, ice cream, days out'),
  ('all month', 'Holiday season', 'Film extra videos now and you’ll be glad in August')],
 [('08-02', 'Bank holiday in Scotland and Ireland', 'A long weekend. Say whether you are open'),
  ('mid-August', 'A-level and GCSE results', 'Restaurants, driving schools, student kit'),
  ('08-26', 'International Dog Day', 'A photo of the shop dog'),
  ('08-30', 'Summer bank holiday', 'England, Wales and Northern Ireland. The last long weekend of summer')],
 [('09-01', 'New 77 plates', 'Car dealers, detailers, driving schools. Ads from mid-August'),
  ('early September', 'Back to school', 'Haircuts, eye tests, after-school clubs'),
  ('all month', 'New routines', 'Gyms, courses, clubs')],
 [('10-01', 'International Coffee Day', 'Cafés and bakeries'),
  R('1\u00a0Oct to 13\u00a0Nov', '10-01', '11-13', 'Men\'s Rugby World Cup', 'Played in Australia, so kick-off here is in the morning or around lunch. Pub breakfasts, early opening'),
  ('10-25', 'October bank holiday in Ireland', 'A long weekend at the start of the school break'),
  ('late October', 'Half-term', 'Dates vary by council. Days out, camps, Halloween events'),
  ('10-29', 'Diwali', 'Sweets, restaurants, gifts, jewellery'),
  ('10-31', 'Halloween', 'Costumes, kids, a themed menu. The clocks go back that morning')],
 [('11-05', 'Bonfire Night', 'Hot food, toffee apples, family evenings. Take bookings from early October'),
  ('11 and 14 Nov', 'Armistice Day and Remembrance Sunday', 'Pause scheduled offers for the morning', [('11-11', '11-11'), ('11-14', '11-14')]),
  ('11-26', 'Black Friday', BF), ('11-29', 'Cyber Monday', 'Online shops'),
  ('11-30', 'St Andrew\'s Day', 'Bank holiday in Scotland')],
 [('12-04', 'Small Business Saturday', 'Your day. Show the people behind the counter'),
  ('mid-December', 'Last posting dates', 'Royal Mail publishes them in autumn. Tell customers your own last order date'),
  R('18 to 24 Dec', '12-18', '12-24', 'Last-minute gifts', EV),
  R('27 and 28 Dec', '12-27', '12-28', 'Bank holidays', 'Christmas Day is a Saturday and Boxing Day a Sunday, so Monday and Tuesday are off'),
  ('12-31', 'New Year\'s Eve and Hogmanay', SIL)]]

CA = [
 [('01-01', 'New Year\'s Day', 'A day off in every province. One thing you will do differently this year'),
  ('all month', 'Deep winter', 'Snow clearing, boot repair, ski trips, hot soup'), LEV],
 [('02-06', 'Lunar New Year', 'Restaurants, bakeries, gifts. Big in Vancouver and Toronto'),
  ('02-09', 'Pancake Tuesday', 'Cafes, breakfast places, families'),
  ('02-14', 'Valentine\'s Day', 'Gift cards from February 1, tables from late January'),
  ('02-15', 'Family Day', 'A long weekend in most provinces, under different names. Skating, brunch, short trips')],
 [('03-01', 'RRSP deadline', 'Accountants and advisers. Start reminding people in January'),
  ('03-08', 'International Women\'s Day', WD),
  ('mid-March', 'March break', 'Dates vary by province and school board. Camps, indoor fun, family trips'),
  ('03-17', 'St. Patrick\'s Day', 'Bars and restaurants'),
  R('Mar 26 to 29', '03-26', '03-29', 'Easter weekend', 'Good Friday is a day off almost everywhere. In Quebec the employer chooses Friday or Monday')],
 [('04-01', 'April Fools\' Day', 'Only if you have a really good idea'),
  ('04-22', 'Earth Day', 'Repair instead of replace'),
  ('all month', 'Tire change', 'Garages, detailers, bike shops'),
  ('04-30', 'Tax deadline', 'Accountants, and anyone who sells what people buy with a refund')],
 [('05-09', 'Mother\'s Day', 'One of the strongest gift card dates. Start on April 20'),
  ('05-24', 'Victoria Day', 'The first long weekend of the season: cottages, patios, garden centres. In Quebec it is National Patriots\' Day'),
  ('all month', 'Weddings and graduations', 'Hair, makeup, flowers, photos')],
 [('06-20', 'Father\'s Day', 'Tools, experiences, cars, barbecues'),
  ('06-21', 'National Indigenous Peoples Day', 'A day to listen and to highlight Indigenous makers, not to run a sale'),
  ('06-24', 'Saint-Jean-Baptiste Day', 'The national holiday of Quebec. Most stores there close'),
  ('late June', 'School is out', 'Camps, family trips, ice cream')],
 [('07-01', 'Canada Day', 'Red and white, barbecues, opening hours. In Quebec it is also moving day'),
  ('in July', 'Calgary Stampede', 'Pancake breakfasts, boots, bars across Alberta'),
  ('all month', 'Vacation season', 'Film extra videos now and you’ll be glad in August')],
 [('08-02', 'Civic holiday', 'A long weekend in most provinces, under many names'),
  ('08-26', 'International Dog Day', 'A photo of the shop dog'),
  ('all month', 'Back to school', 'Classes, haircuts, eye exams')],
 [('09-06', 'Labour Day', 'The last long weekend of summer'),
  ('09-30', 'National Day for Truth and Reconciliation', 'Not a day for selling. Many offices are closed'),
  ('all month', 'New routines', 'Gyms, courses, clubs')],
 [('10-01', 'International Coffee Day', 'Cafes and bakeries'),
  ('10-11', 'Thanksgiving', 'Pre-orders from mid-September. It is six weeks earlier than in the US'),
  ('10-29', 'Diwali', 'Sweets, restaurants, gifts'),
  ('10-31', 'Halloween', 'Costumes, kids, a themed menu'),
  ('all month', 'Winter tires', 'Quebec requires them from December 1, so people book now')],
 [('11-11', 'Remembrance Day', 'A day off in many provinces, not in Ontario or Quebec. No offers that morning'),
  ('11-26', 'Black Friday', BF), ('11-29', 'Cyber Monday', 'Online stores')],
 [('mid-December', 'Last orders', 'Canada Post publishes its dates in the fall. Give customers your own'),
  R('Dec 18 to 24', '12-18', '12-24', 'Last-minute gifts', EV),
  ('12-26', 'Boxing Day', 'People still expect deals. Many stores stretch it to a week'),
  ('12-31', 'New Year\'s Eve', SIL)]]

AU = [
 [('01-01', 'New Year\'s Day', 'Public holiday. On the coast it is the busiest time of the year'),
  ('01-26', 'Australia Day', 'Public holiday. People feel differently about the date, so many businesses only post their opening hours'),
  ('late January', 'Back to school', 'Uniforms, haircuts, eye tests, lunch boxes'), LEV],
 [('02-06', 'Lunar New Year', 'Restaurants, bakeries, gifts. Big in Sydney and Melbourne'),
  ('02-09', 'Pancake Day', 'Cafés and families'),
  ('02-14', 'Valentine\'s Day', 'Gift cards from 1 February, tables from late January')],
 [('03-01', 'Labour Day in WA', 'A long weekend. Say whether you are open'),
  ('03-08', 'Long weekend in Victoria, Tasmania, SA and the ACT', 'Labour Day, Eight Hours Day, Adelaide Cup and Canberra Day. International Women\'s Day falls on it too'),
  ('03-17', 'St Patrick\'s Day', 'Pubs and restaurants'),
  R('26 to 29 Mar', '03-26', '03-29', 'Easter long weekend', 'Good Friday to Easter Monday, early this year. Seafood, hot cross buns, camping')],
 [('04-01', 'April Fools\' Day', 'Only with a really good idea'),
  ('04-22', 'Earth Day', 'Repair instead of replace'),
  ('04-25', 'Anzac Day', 'No promotions, and you need permission to use the word Anzac in advertising. It is a Sunday, so check whether your state adds Monday')],
 [('05-03', 'Labour Day in Queensland, May Day in the NT', 'A long weekend. Say whether you are open'),
  ('05-09', 'Mother\'s Day', 'Chrysanthemums, breakfasts, gift cards. Start on 20 April'),
  ('from mid-May', 'Offers for businesses', 'Budgets close on 30 June. Show the tools, computers and services a business can still buy this year')],
 [('06-01', 'First day of winter', 'Heating, soups, ski trips'),
  ('06-07', 'WA Day', 'A long weekend in Western Australia'),
  ('06-14', 'King\'s Birthday', 'A long weekend everywhere except Queensland and WA. The snow season opens'),
  R('until 30 Jun', '06-30', '06-30', 'End of financial year', 'EOFY sales. Say exactly when an order has to be in')],
 [('07-01', 'New financial year', 'Accountants: what to have ready for the tax return'),
  R('4 to 11 Jul', '07-04', '07-11', 'NAIDOC Week', 'Share the work of Aboriginal and Torres Strait Islander businesses near you'),
  ('early July', 'Winter school holidays', 'Dates vary by state. Snow, camps, indoor fun')],
 [('mid-August', 'Father\'s Day ads', 'Father\'s Day is on 5 September here, so start now'),
  ('08-26', 'International Dog Day', 'A photo of the shop dog'),
  ('all month', 'Quieter weeks', 'Film extra videos for spring')],
 [('09-01', 'First day of spring', 'Gardens, pools, cleaning, air conditioning checks'),
  ('09-05', 'Father\'s Day', 'Tools, experiences, breakfasts, barbecues'),
  ('all month', 'AFL and NRL finals', 'Pubs, catering, butchers. Victoria has the Friday before the AFL Grand Final off')],
 [('10-01', 'International Coffee Day', 'Cafés and roasters'),
  R('1\u00a0Oct to 13\u00a0Nov', '10-01', '11-13', 'Men\'s Rugby World Cup', 'Played in Australia. Hotels, pubs and restaurants in the host cities. The official name and logo are protected, so ask before you use them in ads'),
  ('10-04', 'Long weekend in NSW, the ACT, SA and Queensland', 'Labour Day, in Queensland the King\'s Birthday'),
  ('10-29', 'Diwali', 'Sweets, restaurants, gifts, jewellery'),
  ('10-31', 'Halloween', 'Costumes, kids, a themed menu')],
 [('11-02', 'Melbourne Cup', 'Lunches, hats, hair and make-up. Take bookings from early October'),
  ('11-11', 'Remembrance Day', 'Pause scheduled offers for the morning'),
  ('11-26', 'Black Friday', BF), ('11-29', 'Cyber Monday', 'Online shops')],
 [('12-01', 'First day of summer', 'Pools, barbecues, beach towns'),
  ('mid-December', 'Last orders', 'Australia Post publishes its dates in spring. Regional addresses and WA take longer'),
  R('18 to 24 Dec', '12-18', '12-24', 'Last-minute gifts', EV),
  ('12-26', 'Boxing Day sales', 'Clearance, queues, cricket'),
  R('27 and 28 Dec', '12-27', '12-28', 'Public holidays', 'Christmas Day is a Saturday and Boxing Day a Sunday, so Monday and Tuesday are off'),
  ('12-31', 'New Year\'s Eve', SIL)]]


def tabulky(zeme, slug, ks, americky=False):
    """Tabulky po měsících a k nim soubor .ics."""
    def kdy(t):
        if not (len(t) == 5 and t[2] == '-'): return t
        d = K.den(t); w, m = K.DNY['en'][d.weekday()], K.MES[d.month - 1]; m = m if americky or m != 'Sep' else 'Sept'
        return f'{w}, {m} {d.day}' if americky else f'{w} {d.day} {m}'
    rad = [(a, b, r[1], r[2]) for ms in ks for r in ms for a, b in (r[3] if len(r) > 3 else [(r[0], r[0])] if len(r[0]) == 5 and r[0][2] == '-' else [])]
    K.soubor(zeme, 'en', rad, f'{K.SITE}/en/{slug}/')
    return K.ramecek(zeme, 'en', slug) + kal([(m, [(kdy(r[0]), r[1], r[2]) for r in ms]) for m, ms in zip(M, ks)], False)


KDY = '''<h2>When to start preparing</h2>
<ul><li><b>Six weeks before:</b> decide on the offer and film. {priklad}</li><li><b>Three weeks before:</b> launch the first ad and let it run for a few days.</li><li><b>Two weeks before:</b> add more videos and budget.</li><li><b>The last three days:</b> just a reminder of when orders close.</li></ul>
<p>Ordinary posts can go out much earlier. Christmas content does best in October, as our <a href="/en/when-to-start-posting-christmas-content/">study of holiday posts</a> shows.</p>
<p>We have ideas on what to film for <a href="/en/valentines-day-marketing-ideas/">Valentine's Day</a>, <a href="/en/easter-marketing-ideas/">Easter</a>, <a href="/en/mothers-day-marketing-ideas/">Mother's Day</a> and <a href="/en/christmas-marketing-ideas/">Christmas</a>.</p>'''
UKS, CAS, AUS, USS = 'marketing-calendar-2027-uk', 'marketing-calendar-2027-canada', 'marketing-calendar-2027-australia', 'social-media-calendar-2027'
BFQ = ('When is Black Friday 2027?', 'Friday 26 November.')

page(UKS, 'Marketing Calendar 2027 UK: Bank Holidays and Key Dates | Reklo',
     'A free 2027 marketing calendar for small businesses in the UK and Ireland: bank holidays, Mother\'s Day on 7 March, key dates and when to start each campaign.',
     'Marketing calendar 2027 for the UK and Ireland', 'Every date in 2027 that helps a small business in the UK or Ireland, with the weekday and what to do with it. Be careful with calendars made for the US: there Mother\'s Day is in May, here it is on 7 March, three weeks before Easter.',
     tabulky('uk', UKS, UK) + KDY.format(priklad='For Mother\'s Day that means the last week of January.') + '''<h2>Do not copy a US calendar</h2>
<p>Most free templates online are American. Here Mother's Day comes two months earlier, there is no Thanksgiving, the long weekends are in May and August, and the clocks change on 28 March and 31 October. The <a href="/en/social-media-calendar-2027/">US version</a> is on its own page if you sell there too.</p>
<h2>Pick four to six dates</h2>
<p>A florist lives on Valentine's Day and Mother's Day. A pub has Burns Night, St Patrick's Day, the bank holidays and Christmas parties. A garage has the new plates in March and September. Nobody misses a Pancake Day post from an accountant.</p>''',
     [('When is Mother\'s Day 2027 in the UK?', 'Sunday 7 March, in Ireland too. It is always three weeks before Easter, so the date moves every year.'),
      ('When are the bank holidays in 2027?', 'In England and Wales on 1 January, 26 and 29 March, 3 and 31 May, 30 August, 27 and 28 December. Scotland has 4 January, 2 August and 30 November instead of Easter Monday and 30 August. Northern Ireland adds 17 March and 12 July.'),
      ('When is Father\'s Day 2027?', 'Sunday 20 June, the same day as in the US.'), BFQ],
     videos=[], kind='seznam', label='Calendar 2027: UK and Ireland', updated=U, published='2026-12-24', lang='en', oblast='en-GB', rel=[USS, CAS, AUS, 'when-to-start-posting-christmas-content', 'valentines-day-marketing-ideas'])

page(CAS, 'Marketing Calendar 2027 Canada: Holidays and Key Dates | Reklo',
     'A free 2027 marketing calendar for small businesses in Canada: holidays by province, Thanksgiving on October 11, key dates and when to start each campaign.',
     'Marketing calendar 2027 for Canada', 'Every date in 2027 that helps a small business in Canada, with the weekday and what to do with it. American calendars put Thanksgiving in November. Here it is on October 11, and several of the long weekends depend on your province.',
     tabulky('canada', CAS, CA, True) + KDY.format(priklad='For Mother\'s Day that means the last week of March.') + '''<h2>Holidays depend on the province</h2>
<p>Family Day, the August holiday and Remembrance Day are not days off everywhere, and June 24 is a holiday only in Quebec. Check your province before you post that you are closed. If you sell in Quebec, look up the language rules as well: advertising there has to be available in French.</p>
<h2>Pick four to six dates</h2>
<p>A florist has Valentine's Day, Mother's Day and Thanksgiving. A garage has the tire change in April and in October. A cottage rental has every long weekend from Victoria Day to Labour Day. Nobody misses a Pancake Tuesday post from an accountant. The <a href="/en/social-media-calendar-2027/">US calendar</a> is on its own page if you sell across the border.</p>''',
     [('When is Thanksgiving 2027 in Canada?', 'Monday, October 11. It is always the second Monday in October.'),
      ('When is Family Day 2027?', 'Monday, February 15 in British Columbia, Alberta, Saskatchewan, Ontario and New Brunswick. Manitoba, Nova Scotia and Prince Edward Island have the same day off under another name.'),
      ('When is Mother\'s Day 2027 in Canada?', 'Sunday, May 9. Gift cards and flowers are worth promoting from April 20.'), ('When is Black Friday 2027?', 'Friday, November 26.')],
     videos=[], kind='seznam', label='Calendar 2027: Canada', updated=U, published='2026-12-24', lang='en', oblast='en-CA', rel=[USS, UKS, AUS, 'when-to-start-posting-christmas-content', 'valentines-day-marketing-ideas'])

page(AUS, 'Marketing Calendar 2027 Australia: Holidays and Key Dates | Reklo',
     'A free 2027 marketing calendar for small businesses in Australia: public holidays by state, EOFY, Father\'s Day on 5 September and when to start each campaign.',
     'Marketing calendar 2027 for Australia', 'Every date in 2027 that helps a small business in Australia, with the weekday and what to do with it. Calendars from overseas have it backwards: here summer is in January, the financial year ends on 30 June and Father\'s Day is in September.',
     tabulky('australia', AUS, AU) + KDY.format(priklad='For Father\'s Day that means the last week of July.') + '''<h2>Public holidays depend on the state</h2>
<p>Labour Day alone falls on four different dates: 1 March in WA, 8 March in Victoria and Tasmania, 3 May in Queensland and the NT, and 4 October in NSW, the ACT and SA. Check your state before you post that you are closed, and say it at least three days ahead.</p>
<h2>Pick four to six dates</h2>
<p>A florist has Valentine's Day and Mother's Day. A pub has the finals, the Melbourne Cup and Christmas parties. A tool shop has EOFY and Father's Day. Nobody misses a Pancake Day post from an accountant.</p>''',
     [('When is Father\'s Day 2027 in Australia?', 'Sunday 5 September, the first Sunday of the month. In the US, the UK and Canada it is on 20 June.'),
      ('When is Mother\'s Day 2027 in Australia?', 'Sunday 9 May. Gift cards and flowers are worth promoting from 20 April.'),
      ('When does the financial year end?', 'On Wednesday 30 June 2027. Offers for businesses are worth starting in mid-May.'),
      ('When is the Melbourne Cup 2027?', 'Tuesday 2 November.'), BFQ],
     videos=[], kind='seznam', label='Calendar 2027: Australia', updated=U, published='2026-12-24', lang='en', oblast='en-AU', rel=[USS, UKS, CAS, 'when-to-start-posting-christmas-content', 'christmas-marketing-ideas'])
