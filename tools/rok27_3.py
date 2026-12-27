"""Kalendář 2027, sezona: Den otců, 4. červenec, škola, Halloween. Čísla o svátcích: vyzkum/seo/plan27/h.json. Ukázky přehrané 26. 12. 2026."""
from kusy import bars2, copylist, tab
from napady import reely
from pages import page, ul, ol
from rok27 import UKAZKY, mer
from svatky_stranky import hity


def slova(l, n, p, *x):
    """x: (česky, anglicky, rozdíl v %, odchylka)"""
    return bars2([(a if l == 'cs' else b, v, f'± {c}', c) for a, b, v, c in x], l, mer(l, n, p))


# ------------------------------------------------------------------ Den otců
OTCOVE = [('Vyrobit dárek sám', 'Making the gift yourself', 34, 29), ('Něco vtipného', 'Something funny', 26, 20), ('Nářadí a auta', 'Tools and cars', 9, 40), ('Děti', 'Kids', 7, 22), ('Sleva', 'A discount', 0, 26), ('Přání k svátku', '"Happy Father\'s Day"', -1, 12), ('Tip na dárek', 'A gift idea', -5, 15), ('Jídlo a gril', 'Food and grilling', -6, 25), ('Dort a pečení', 'Cakes and baking', -22, 30)]

page('den-otcu-na-instagramu',
     'Den otců 2027: nápady na příspěvky a reklamu pro firmy | Reklo',
     'Den otců 2027 je v neděli 20. června. Co natočit podle oboru, popisky ke zkopírování, co se rozjelo jiným firmám a jak prodat dárek muži, který nic nechce.',
     'Den otců 2027: nápady pro malé firmy',
     'V roce 2027 vychází Den otců na neděli 20. června. Dárek nevybírá táta, ale partnerka nebo děti, a většinou na poslední chvíli. Prošli jsme 3 093 příspěvků k tomuhle svátku a nejlíp dopadly věci vyrobené doma, vtipy a videa do deseti vteřin.',
     f'''<h2>Kdy co udělat</h2>
{tab(('Kdy', 'Co', 'Proč'), [('do 25. května', 'Rozhodněte, co nabídnete, a natočte to', 'Zbude čas na druhou verzi videa'), ('od 1. června', 'Reklama na poukazy, zážitky a věci na zakázku', 'Lidé mají skoro tři týdny na rozmyšlenou'), ('do 14. června', 'Poslední objednávky s gravírováním nebo jménem', 'Do videa patří datum, ne „co nejdřív“'), ('17. až 19. června', 'Poukaz do e-mailu a co máte skladem', 'Teď kupují ti, kdo na svátek zapomněli'), ('20. června', 'Příběhy s volnými stoly', 'Běžný příspěvek už nic neprodá')])}
<p>U Valentýna a Vánoc mají časné příspěvky víc zhlédnutí. U Dne otců se to v datech neukázalo, den zveřejnění skoro nehraje roli. Začněte včas kvůli objednávkám, ne kvůli dosahu.</p>
<h2>Co lidi zajímalo</h2>
{slova('cs', 3093, 2472, *OTCOVE)}
<p>Jisté jsou jen první dva rozdíly. Zbytek je šedý, protože příspěvků ke Dni otců je mnohem míň než ke Dni matek. Videa do deseti vteřin měla o 24 procent víc zhlédnutí než ostatní.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('otcove', 'cs', [('Výroba bez jediného slova', 'Muzeum tiskne přání na malém ručním lisu. Přes minutu jsou vidět jen ruce, barva a papír.', [0]), ('Péče, kterou by si sám nekoupil', 'Salon ukázal sedm vteřin pěny na vousech. Titulek řekne, že jde o ošetření pro pány, a víc není potřeba.', [2]), ('Něco, co si táta umí představit na stole', 'Řezník nese bednu steaků s kostí a vypráví, co s nimi. Muž v zástěře je na videu důvěryhodnější než hotové jídlo.', [3]), ('Sleva jen pro něj', 'Zábavní park se skutečnými bagry dal tátům o čtvrtinu levnější vstup. Na videu je bagr, ne procento.', [1])])}
<h2>Videa podle oboru</h2>
{reely([('Řeznictví: co hodit na gril v neděli', 'Nůž nad flákem masa', 'Tři kusy a kolik minut který potřebuje', 'Balíček pro čtyři a cena'), ('Barbershop: první holení s tátou', 'Dvě křesla vedle sebe', 'Syn dělá všechno, co táta', 'Oba se otočí k zrcadlu'), ('Pivovar nebo vinárna: táta naslepo', 'Tři sklenice bez etiket', 'Hádá, která je která', 'Správná odpověď a dárkové balení'), ('Autoservis: co všechno vozí v kufru', 'Otevřený kufr', 'Vyndávání věc po věci', 'Čisté auto a poukaz na úklid interiéru'), ('Truhlář nebo e-shop: jméno na dřevě', 'Holé prkénko', 'Vypalování písmen se zvukem', 'Dokdy se dá objednat'), ('Restaurace: oběd, u kterého nemusí stát u grilu', 'Prázdná zástěra na háčku', 'Kuchař griluje za něj', 'Kolik stolů zbývá'), ('Masáže: „Já to nepotřebuju“', 'Titulek a zatnutá ramena', 'Dvacet vteřin práce na zádech', 'Usne na lehátku'), ('Kadeřnictví, květinářství, papírnictví: přání od dětí', 'Pastelky a papír', 'Děti kreslí tátu', 'Hotové kresby vedle sebe')], True)}
<h2>Popisky ke zkopírování</h2>
{copylist(['Táta řekl, že nic nechce. Tak jsme mu nic nezabalili hezky.', 'Poukaz přijde e-mailem hned. Že jste si vzpomněli v sobotu, nepoznáme ani my.', 'Jméno na prkénko vypálíme do středy 16. června.', 'Balíček na gril pro čtyři. Uhlí má doma, to víme.', 'Hodina, kdy po něm nikdo nechce, aby něco opravil.', 'V neděli máme poslední dva stoly. Grilujeme my.', 'Holení pro dva. Jednomu je čtyřicet, druhému pět.', 'Ponožky už má.'], 'cs')}
<h2>Co dát do reklamy</h2>
<p>Mluvte k tomu, kdo platí. Partnerka a děti chtějí vědět, jestli se mu to bude líbit, kdy to přijde a co když ne. Odpovězte na to hned ve videu.</p>
{ul(['<b>Zážitek na poukaz.</b> Jízda, degustace, masáž, oběd. Dá se prodat i v sobotu večer.', '<b>Věc se jménem.</b> Prodává osobní vztah, proto ukažte výrobu, ne katalogovou fotku.', '<b>Hotový balíček.</b> Kdo neví, co vybrat, ocení, že to někdo vybral za něj. Tři varianty stačí.', '<b>Cena ve videu.</b> Kdo vybírá dárek, má v hlavě částku.'])}
<h2>Když ten den není pro každého</h2>
<p>Někdo o tátu přišel, někdo ho nikdy nepoznal. V newsletteru nabídněte, že o Dni otců psát nebudete. Stojí to jednu větu a lidé si ji pamatují.</p>''',
     [('Kdy je Den otců 2027?', 'V neděli 20. června 2027. V Česku i ve většině světa je to třetí červnová neděle.'),
      ('Kdy začít s reklamou na Den otců?', 'Na začátku června, tedy necelé tři týdny předem. U věcí na zakázku klidně o týden dřív.'),
      ('Co koupit tátovi, který nic nechce?', 'Něco, co spotřebuje nebo zažije: maso na gril, láhev, masáž, jízdu. Přesně tak to natočte i v reklamě.'),
      ('Má smysl Den otců, když neprodávám dárky?', 'Vyfoťte tátu někoho z týmu a napište, co ho naučil. Víc není potřeba.')],
     videos=[], kind='seznam', label='Den otců 2027', publish='2027-04-06', alt='en/fathers-day-marketing-ideas',
     short=['Den otců 2027 je v neděli 20. června.', 'Nejlíp vycházejí ručně vyrobené dárky, vtipy a videa do deseti vteřin.', 'Reklamu pusťte na začátku června, poukazy prodávejte až do soboty večer.', 'Mluvte k partnerce a dětem, ne k tátovi.'],
     rel=['den-matek-na-instagramu', 'marketingovy-kalendar-2027', 'napady-na-reels'])

page('fathers-day-marketing-ideas',
     "Father's Day Marketing Ideas for Small Business 2027 | Reklo",
     "Father's Day 2027 is on Sunday, June 20. When to start, what worked across 3,093 posts, video ideas by business, captions to copy and what to advertise.",
     "Father's Day marketing ideas for small businesses",
     "In 2027, Father's Day is on Sunday, June 20. Dad does not pick the gift. His partner or the kids do, usually at the last minute. We went through 3,093 posts about the day, and handmade gifts, jokes and videos under ten seconds did best.",
     f'''<h2>What to do and when</h2>
{tab(('When', 'What', 'Why'), [('by May 25', 'Decide what you offer and film it', 'You still have time for a second version'), ('from June 1', 'Ads for gift cards, experiences and custom items', 'People have almost three weeks to choose'), ('by June 14', 'Last orders for engraving or names', 'Put the date in the video, not "order soon"'), ('June 17 to 19', 'Gift cards by email and whatever is in stock', 'These are the people who forgot'), ('June 20', 'Stories with open tables', 'A regular post sells nothing by now')])}
<p>For Valentine's Day and Christmas, early posts get more views. For Father's Day the data shows no such thing, and the day you post hardly matters. Start early because of the orders, not because of reach.</p>
<h2>What people cared about</h2>
{slova('en', 3093, 2472, *OTCOVE)}
<p>Only the first two are certain. The rest is gray because there are far fewer posts about Father's Day than about Mother's Day. Videos under ten seconds got 24 percent more views than the others.</p>
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('otcove', 'en', [('Making it without a word', 'A museum prints cards on a small hand press. For over a minute you see only hands, ink and paper.', [0]), ('Care he would never buy himself', 'A spa showed seven seconds of foam on a beard. The title says it is a facial for men, and nothing else is needed.', [2]), ('Something he can picture on the table', 'A butcher carries a tub of bone-in ribeyes and talks about them. A man in an apron is more convincing than a finished dish.', [3]), ('A discount just for him', 'A theme park with real excavators gave dads 25 percent off. The video shows a digger, not a percentage.', [1])])}
<h2>Video ideas by business</h2>
{reely([('Butcher: what goes on the grill on Sunday', 'A knife over a piece of meat', 'Three cuts and how many minutes each needs', 'A box for four and its price'), ('Barbershop: first shave with dad', 'Two chairs side by side', 'The son copies everything dad does', 'Both turn to the mirror'), ('Brewery or wine bar: dad goes blind', 'Three glasses, no labels', 'He guesses which is which', 'The right answer and a gift box'), ('Auto detailing: what lives in his trunk', 'An open trunk', 'Things come out one by one', 'A clean car and a gift card'), ('Woodworker or online store: a name on wood', 'A bare cutting board', 'Letters burned in, with sound', 'The last day to order'), ('Restaurant: a lunch where he does not cook', 'An empty apron on a hook', 'Your cook grills for him', 'How many tables are left'), ('Massage: "I don\'t need that"', 'The title and tight shoulders', 'Twenty seconds of work on his back', 'He falls asleep'), ('Any shop: drawings by the kids', 'Crayons and paper', 'Kids draw their dads', 'The drawings side by side')], False)}
<h2>Captions to copy</h2>
{copylist(['Dad said he wants nothing. So we wrapped nothing really nicely.', 'The gift card arrives by email right away. Nobody will know you remembered on Saturday.', 'We burn names into cutting boards until Wednesday, June 16.', 'A grill box for four. He already has the charcoal.', 'One hour when nobody asks him to fix anything.', 'Two tables left on Sunday. We do the grilling.', 'A shave for two. One is forty, the other is five.', 'He has enough socks.'], 'en')}
<h2>What to advertise</h2>
<p>Talk to the person who pays. A partner or a child wants to know if he will like it, when it arrives and what happens if he does not. Answer that in the video.</p>
{ul(['<b>An experience as a gift card.</b> A drive, a tasting, a massage, a lunch. You can sell it on Saturday night.', '<b>Something with his name.</b> It sells the relationship, so show the making, not a catalog photo.', '<b>A ready-made box.</b> People who have no idea are glad somebody chose for them. Three options are enough.', '<b>The price in the video.</b> Anyone buying a gift has a number in mind.'])}
<h2>When it is a hard day</h2>
<p>Some people lost their father and some never met him. Let newsletter readers skip Father's Day emails. It takes one sentence and they remember it.</p>''',
     [("When is Father's Day 2027?", "Sunday, June 20, 2027. It is always the third Sunday in June."),
      ("When should I start Father's Day ads?", 'At the beginning of June, a little under three weeks ahead. For custom items start a week earlier.'),
      ('What do you sell to a dad who wants nothing?', 'Something he uses up or experiences: steaks, a bottle, a massage, a drive. Film it that way too.'),
      ("What if I don't sell gifts?", "Photograph the father of somebody on your team and write what he taught them. That is enough.")],
     videos=[], kind='seznam', label="Father's Day 2027", publish='2027-04-13', lang='en', alt='den-otcu-na-instagramu',
     short=["Father's Day 2027 is on Sunday, June 20.", 'Handmade gifts, jokes and videos under ten seconds did best.', 'Start ads at the beginning of June and sell gift cards until Saturday night.', 'Talk to the partner and the kids, not to dad.'],
     rel=['mothers-day-marketing-ideas', 'social-media-calendar-2027', 'reels-ideas-for-business'])

# ------------------------------------------------------------------ 4. července
page('4th-of-july-marketing-ideas',
     '4th of July Marketing Ideas for Small Business 2027 | Reklo',
     'July 4, 2027 is a Sunday. What worked across 1,437 posts, why greetings on the day get lost, video ideas by business, captions to copy and a simple schedule.',
     '4th of July marketing ideas for small businesses',
     'In 2027 the 4th of July falls on a Sunday, so many people are off on Monday, July 5. Skip the flag with "Happy 4th". In our data greetings got about a quarter fewer views and so did posts published on the day itself. Tell people something they need for the long weekend instead.',
     f'''<h2>When to post</h2>
<p>Views of 4th of July posts compared with what the same profile usually gets, by the time they went out:</p>
{bars2([('6 to 13 weeks before', -9, '± 15', 15), ('4 to 6 weeks before', 15, '± 24', 24), ('2 to 4 weeks before', -6, '± 23', 23), ('1 to 2 weeks before', 7, '± 33', 33), ('the week before', -10, '± 16', 16), ('on July 4', -29, '± 17', 17), ('the week after', -27, '± 23', 23)], 'en', mer('en', 1437, 1213))}
<p>Everyone posts on the 4th and nobody is looking for a plumber. Get everything out by Friday, July 2, and use stories on the day.</p>
<h2>What to talk about</h2>
{bars2([('Food and grilling', 27, '± 27', 27), ('A recipe', 24, '± 31', 31), ('Outfits and nails', -4, '± 24', 24), ('Fireworks', -17, '± 22', 22), ('Travel and hotels', -17, '± 26', 26), ('"Happy 4th of July"', -24, '± 22', 22)], 'en')}
<p>Food comes out on top, though with this few posts it is a hint rather than proof. The loss for plain greetings is clear.</p>
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('ctvrteho', 'en', [('One small thing made for the day', 'Dolphins in the Florida Keys got an American flag made of colored gelatin. Nobody explains anything, you just watch them.', [0]), ('Where to go', 'Hot springs in Colorado filmed the pool with mountains behind it and wrote one line: come soak, swim and celebrate.', [1]), ('A person and a smoker', 'A man in a red apron stands by the smoker at a barbecue place in Las Vegas and welcomes you to the Road Kill Grill.', [2])])}
<h2>Video ideas by business</h2>
{reely([('Butcher or grocery: the list for ten people', 'An empty table and a pen', 'What to buy and how much of it', 'The full bag and the total'), ('Bakery: red, white and blue without food coloring', 'Strawberries, cream, blueberries', 'Building one cake', 'The last day to order'), ('Auto shop: five minutes before the road trip', 'A hand on a tire', 'Pressure, fluids, wipers', 'Hours on Friday'), ('Pet store or vet: a dog and fireworks', 'A dog under a bed', 'Three things that help', 'Who to call that night'), ('Hotel or campground: Monday is off too', 'An empty hammock', 'What the third day costs', 'Rooms left'), ('Salon: nails that survive the lake', 'Hands on a cooler', 'What holds and what chips', 'Open slots by Friday'), ('Hardware store: what everyone forgets', 'A cart with one item', 'Ice, lighter, batteries, chairs', 'When you close on Saturday')], False)}
<h2>Captions to copy</h2>
{copylist(['We are open Saturday until 6. On Sunday we grill like everyone else.', 'Ribs for ten. You bring the ice.', 'Your dog does not know it is a holiday. Three tips for tonight.', 'Pies are ready for pickup Saturday from 8 to noon.', 'Leaving on Friday? Bring the car by Wednesday.', 'Two rooms left, and Monday is off too.', 'Closed on the 4th. Back Tuesday with leftovers.', 'Yes, we have propane.'], 'en')}
<h2>What to advertise</h2>
{ul(['<b>Things people need by Saturday</b>: food, ice, a haircut, a car check. Run the ads from June 24 to July 2.', '<b>The long weekend</b>: rooms, boats, tours. Start four weeks ahead and show what is still open.', '<b>Opening hours</b>: a short video that says when you are open beats a discount.', '<b>Leave the flag out of the ad.</b> Show the thing you sell. The date does the rest.'])}''',
     [('What day is the 4th of July in 2027?', 'A Sunday. The federal holiday is observed on Monday, July 5.'),
      ('When should I start 4th of July marketing?', 'Two to three weeks ahead for food and services, four or more for travel. Stop on July 2.'),
      ('Should I run a 4th of July sale?', 'Only if you have a real reason. Discount posts tend to get fewer views, and people are busy buying food.'),
      ('What should I post on the 4th itself?', 'Stories: your team, your grill, your dog. Save the good video for another day.')],
     videos=[], kind='seznam', label='4th of July 2027', publish='2027-04-27', lang='en', alt=None,
     short=['July 4, 2027 is a Sunday and Monday, July 5 is the day off.', 'Greetings get 24 percent fewer views, posts on the day 29 percent fewer.', 'Get everything out by Friday, July 2.', 'Tell people what they need for the weekend, starting with food.'],
     rel=['fathers-day-marketing-ideas', 'social-media-calendar-2027', 'instagram-captions-for-business'])

# ------------------------------------------------------------------ škola
SKOLA = [('Učitelky a učitelé', 'Teachers', 20, 20), ('Nákup a úlovky', 'Shopping hauls', 19, 19), ('Vlasy a účes', 'Hair', 16, 31), ('Svačina', 'Lunch and snacks', 10, 32), ('Oblečení', 'Outfits', -4, 23), ('Sleva', 'A discount', -17, 34)]
KDY_SKOLA = [('9 až 13 týdnů předem', '9 to 13 weeks before', 10, 23), ('6 až 8 týdnů předem', '6 to 8 weeks before', 141, 40), ('4 až 6 týdnů předem', '4 to 6 weeks before', 18, 25), ('2 až 4 týdny předem', '2 to 4 weeks before', 7, 15), ('poslední dva týdny', 'the last two weeks', -14, 12), ('první týden školy', 'the first week of school', 7, 22), ('druhý a třetí týden školy', 'the second and third week', -21, 18)]

page('zpatky-do-skoly',
     'Zpátky do školy 2027: nápady pro obchody, kroužky i služby | Reklo',
     'Školní rok 2027 začíná ve středu 1. září. Kdy začít s reklamou, nápady na videa pro obchody, kroužky, kadeřnictví i optiky a popisky ke zkopírování.',
     'Zpátky do školy: nápady pro malé firmy',
     'Školní rok začíná ve středu 1. září 2027 a rodiče nakupují a zapisují děti celé léto. V datech měly nejvíc zhlédnutí příspěvky přidané šest až osm týdnů předem, tedy v první půlce července. V posledních dvou týdnech už zapadly.',
     f'''<h2>Kdy začít</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in KDY_SKOLA], 'cs', mer('cs', 1940, 1284) + ' Za začátek školy jsme vzali 20. srpna, v Americe se začíná dřív. Příspěvků šest až osm týdnů předem je jen 62, velikost náskoku proto berte s rezervou.')}
{tab(('Kdy', 'Co'), [('do poloviny července', 'První videa: seznam věcí, zápis do kroužků, nové rozvrhy'), ('od 1. srpna', 'Reklama na aktovky, boty, kroužky a prohlídky'), ('od 16. srpna', 'Co máte skladem a kolik volných míst zbývá'), ('od 1. září', 'Kroužky, doučování a to, na co rodiče zapomněli')])}
<h2>O čem mluvit</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in SKOLA], 'cs')}
<p>Víc než barva penálu lidi zajímají ti, kdo ve škole pracují. Zeptejte se učitelky, co děti v září nejčastěji nemají, a máte video, které rodiče pošlou dál.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('skola', 'cs', [('Pohyb místo police', 'Obchodní centrum představilo nové batohy tak, že je slečna chytá do rukou. Osm vteřin a žádné vysvětlování.', [0]), ('Prodavačka ukáže, co se tam vejde', 'Zaměstnankyně obchodu s kabelkami bere tašku do ruky a ukazuje ji zevnitř. Minuta poctivého předvádění měla sedmkrát víc zhlédnutí, než je u ní obvyklé.', [1])])}
<h2>Videa podle oboru</h2>
{reely([('Papírnictví: celý seznam za pět set', 'Seznam od učitelky a prázdný košík', 'Věc po věci s cenou', 'Účtenka'), ('Obuv: kolik centimetrů navíc', 'Prst v botě', 'Jak změřit nohu doma', 'Kdy přijít, aby nebyla fronta'), ('Kroužek: první hodina očima dítěte', 'Dveře do tělocvičny', 'Co se děje prvních deset minut', 'Dny, hodiny a volná místa'), ('Kadeřnictví: účes, který přežije tělocvik', 'Rozcuchaný cop ve tři odpoledne', 'Jak ho udělat za dvě minuty', 'Stejný cop po škole'), ('Optika: jak poznat, že dítě špatně vidí', 'Dítě mhouří oči na tabuli', 'Tři znaky pro rodiče', 'Volné termíny v srpnu'), ('Cukrárna: kornout pro prvňáka', 'Prázdný papírový kornout', 'Co do něj patří a co ne', 'Dokdy se dá objednat'), ('Doučování: jedna slovní úloha', 'Úloha, kterou nespočítal ani táta', 'Řešení ve třech krocích', 'Kolik míst je volných'), ('Zubař a dětská ordinace: prohlídka, než začne škola', 'Kalendář plný kroužků', 'Kolik minut to trvá', 'Telefon na objednání')], True)}
<h2>Popisky ke zkopírování</h2>
{copylist(['Aktovku si má vyzkoušet dítě, ne babička. Přijďte spolu.', 'Do kroužku keramiky zbývají tři místa. Úterý od čtyř.', 'Podepsali jsme už 214 tužek. Vaše příjmení zvládneme taky.', 'Boty do tělocviku: dvě do velikosti 30, zbytek máme.', 'Seznam od paní učitelky nám pošlete, zabalíme a připravíme k vyzvednutí.', 'Prohlídka zraku trvá dvacet minut. V září na ni nebude čas.', 'První hodina je na zkoušku. Kdo nebude chtít, nemusí.', 'Prázdniny nám ještě tři týdny vydrží. Penál už máme nabalený.'], 'cs')}
<h2>Co dát do reklamy</h2>
<p>Platí rodič, vybírá dítě. V reklamě mluvte k rodiči a řešte, co ho trápí: aby toho nemusel objíždět víc, aby to vydrželo a aby na dítě zbylo místo.</p>
{ul(['<b>Kroužky a kurzy.</b> Den, hodina, věk a kolik míst zbývá. Víc než popis činnosti.', '<b>Zboží podle seznamu.</b> „Pošlete seznam, připravíme“ prodá víc než sleva na sešity.', '<b>Prohlídky a služby.</b> Srpen je volný, v září se do rozvrhu nevejdou.', '<b>Okruh.</b> Kroužek a kadeřnictví stačí ukazovat lidem do pěti kilometrů.'])}''',
     [('Kdy začíná škola v roce 2027?', 'Ve středu 1. září 2027.'),
      ('Kdy začít s reklamou na školní potřeby?', 'Na začátku srpna, první příspěvky dejte ven už v červenci. V posledním týdnu lidé kupují to, co je po ruce.'),
      ('Jak naplnit kroužky?', 'Ukažte první hodinu a napište den, čas, věk a počet volných míst. Zkušební hodina rodičům pomůže se rozhodnout.'),
      ('Můžu ve videu ukázat děti?', 'Jen se souhlasem rodičů, nejlépe písemným. Často stačí ruce, záda nebo aktovka.')],
     videos=[], kind='seznam', label='Zpátky do školy', publish='2027-06-01', alt='en/back-to-school-marketing-ideas',
     short=['Škola začíná ve středu 1. září 2027.', 'Příspěvky přidávejte od začátku července, v posledních dvou týdnech zapadnou.', 'Zajímají lidé ze školy a skutečné nákupy, ne sleva.', 'U kroužků napište den, hodinu, věk a volná místa.'],
     rel=['marketingovy-kalendar-2027', 'sportovni-klub-na-instagramu', 'kurzy-na-instagramu'])

page('back-to-school-marketing-ideas',
     'Back to School Marketing Ideas for Small Business 2027 | Reklo',
     'Back to school 2027: posts from early July did best and the last two weeks got lost. Video ideas for shops, salons, classes and dentists, plus captions to copy.',
     'Back to school marketing ideas for small businesses',
     'Parents shop and sign kids up all summer long. In our data, back to school posts published six to eight weeks ahead got the most views. By the last two weeks people had scrolled past enough of them.',
     f'''<h2>When to start</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in KDY_SKOLA], 'en', mer('en', 1940, 1284) + ' We counted from August 20. Only 62 posts are from six to eight weeks ahead, so take the size of that lead with a grain of salt.')}
{tab(('When', 'What'), [('early July', 'First videos: the supply list, class sign-ups, new schedules'), ('mid-July to early August', 'Ads for backpacks, shoes, classes and checkups'), ('the last two weeks', 'What is in stock and how many spots are left'), ('after school starts', 'Tutoring, activities and whatever parents forgot')])}
<p>Schools in the South often open in the first week of August, in the Northeast after Labor Day. Go by your district, not by the national ads.</p>
<h2>What to talk about</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in SKOLA], 'en')}
<p>People care about those who work at school more than about the color of a pencil case. Ask a teacher what kids most often do not have in September and you have a video parents will send around.</p>
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('skola', 'en', [('Movement instead of a shelf', 'A mall showed new backpacks by having a woman catch them. Eight seconds, no explaining.', [0]), ('An employee shows what fits', 'Someone who works at a bag outlet opens a tote and shows the inside. A minute of honest demonstration got seven times her usual views.', [1])])}
<h2>Video ideas by business</h2>
{reely([('Stationery store: the whole list for $30', 'A teacher\'s list and an empty basket', 'Item by item with prices', 'The receipt'), ('Shoe store: how much room to leave', 'A thumb in a shoe', 'How to measure a foot at home', 'When to come to skip the line'), ('Classes: the first lesson through a kid\'s eyes', 'The door to the gym', 'What happens in the first ten minutes', 'Days, hours and open spots'), ('Hair salon: a braid that survives recess', 'A messy braid at 3 PM', 'How to do it in two minutes', 'The same braid after school'), ('Optician: signs a child cannot see the board', 'A kid squinting', 'Three signs for parents', 'Open slots in August'), ('Bakery: a thank-you box for teachers', 'An empty box', 'What goes in and why', 'How to order for the whole class'), ('Tutor: one word problem', 'A problem dad could not solve', 'The answer in three steps', 'How many spots are left'), ('Dentist: the checkup before the rush', 'A calendar full of activities', 'How many minutes it takes', 'The phone number')], False)}
<h2>Captions to copy</h2>
{copylist(['The backpack should be tried on by the kid, not by grandma. Come together.', 'Three spots left in pottery class. Tuesdays at 4.', 'We have already labeled 214 pencils. We can do yours too.', 'Gym shoes: two pairs left in size 12, plenty of the rest.', 'Send us the teacher\'s list. We pack it and you pick it up.', 'An eye exam takes twenty minutes. In September you will not have them.', 'The first class is a trial. If they hate it, no hard feelings.', 'Three more weeks of summer. The pencil case is packed anyway.'], 'en')}
<h2>What to advertise</h2>
<p>The parent pays, the kid chooses. Talk to the parent and solve what bothers them: fewer stops, things that last, a spot in the class.</p>
{ul(['<b>Classes.</b> Day, hour, age and how many spots are left. More useful than describing the activity.', '<b>Supplies by the list.</b> "Send the list, we pack it" sells more than money off notebooks.', '<b>Checkups and services.</b> August is open, September will not be.', '<b>Radius.</b> A class or a salon only needs people within a few miles.'])}''',
     [('When should back to school marketing start?', 'Early July for posts, mid-July for ads. In the last week parents buy whatever is closest.'),
      ('Who can use back to school besides stores?', 'Anyone a family needs in the fall: salons, opticians, dentists, tutors, sports clubs, photographers, bakeries.'),
      ('How do I fill my classes?', 'Show the first lesson and give the day, time, age and number of open spots. A trial class makes the decision easier.'),
      ('Can I show children in my videos?', 'Only with a parent\'s consent, best in writing. Hands, backs and backpacks often tell the story just as well.')],
     videos=[], kind='seznam', label='Back to school', publish='2027-06-08', lang='en', alt='zpatky-do-skoly',
     short=['Posts from six to eight weeks ahead got the most views.', 'The last two weeks before school are too late for new content.', 'Teachers and real shopping trips interest people more than discounts.', 'For classes, give the day, hour, age and open spots.'],
     rel=['social-media-calendar-2027', 'sports-club-marketing-ideas', 'fathers-day-marketing-ideas'])

# ------------------------------------------------------------------ Halloween
KDY_HAL = [('9 až 13 týdnů předem', '9 to 13 weeks before', 42, 9), ('6 až 8 týdnů předem', '6 to 8 weeks before', 29, 9), ('4 až 6 týdnů předem', '4 to 6 weeks before', 21, 8), ('3 až 4 týdny předem', '3 to 4 weeks before', 3, 8), ('1 až 3 týdny předem', '1 to 3 weeks before', -2, 6), ('poslední týden', 'the last week', -11, 6), ('v den Halloweenu', 'on Halloween', -13, 9), ('týden poté', 'the week after', -11, 11)]
HAL = [('Odpověď na komentář', 'A reply to a comment', 56, 15), ('Cena ve videu nebo popisku', 'A price', 31, 18), ('Kostým', 'A costume', 18, 8), ('Něco vtipného', 'Something funny', 16, 11), ('Vyrobit sám', 'DIY', 15, 14), ('Strašidelné', 'Scary and spooky', 2, 6), ('Výzdoba', 'Decorations', -8, 10), ('Sladkosti', 'Candy', -15, 10), ('Veselý Halloween!', '"Happy Halloween"', -22, 11), ('Pečení', 'Baking', -23, 15)]

page('halloween-marketing-ideas',
     'Halloween Marketing Ideas for Small Business 2027 | Reklo',
     'Halloween marketing ideas from 15,115 posts: August posts got 42 percent more views, the last week got lost. Videos by business, captions and what to advertise.',
     'Halloween marketing ideas for small businesses',
     'Halloween 2027 is on a Sunday, but its audience shows up in August. Across 15,115 posts, the ones published nine to thirteen weeks ahead got 42 percent more views than usual, and the last week before the 31st got fewer. Here is what to film and when.',
     f'''<h2>Start in August</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in KDY_HAL], 'en', mer('en', 15115, 8123))}
<p>People who love Halloween plan all summer and there is little to watch yet. By late October everybody posts a pumpkin. Put your best video out in August and save the reminders and opening hours for stories.</p>
<h2>What to show</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in HAL], 'en')}
<p>Costumes, jokes and real prices pull people in. Candy, cakes and greetings push them away, simply because there are so many of them. Short works best: videos up to twenty seconds got 12 to 16 percent more views than the rest.</p>
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('halloween', 'en', [('A costume series', 'Two employees of a novelty shop in Louisville walk through the store and act out costumes they want to see this year. This is part five, filmed in August.', [0]), ('An offer that is a game', 'A tattoo studio wraps candy in small designs and lets clients draw one from a cauldron. It costs $60 and the price is in the picture.', [1]), ('The place, transformed', 'A wine bar with cats became a haunted cat cafe for a month. Thirteen seconds, and thousands of people sent it to someone.', [2]), ('A joke only your trade can make', 'A hairdresser cuts long blond hair and the title blames the mother-in-law and the matching family costumes.', [3])])}
<h2>Video ideas by business</h2>
{reely([('Restaurant: the dish we will not explain', 'Something black on a plate', 'The cook smiles and says nothing', 'The date it is on the menu'), ('Bakery: one ugly cookie', 'A perfect cookie gets destroyed', 'How to make a monster in four moves', 'Kits to decorate at home and the price'), ('Salon: a wound in ten minutes', 'A clean arm', 'Makeup step by step', 'Booking for Friday and Saturday'), ('Auto shop: the scariest thing we found', 'A flashlight under a car', 'What was in there', 'What the repair cost'), ('Dentist: what happens to candy', 'A bag of candy on a tray', 'Which kinds stick the most', 'When to come in November'), ('Gym: horror for legs', 'A trainer reads the workout like a ghost story', 'Three exercises', 'Nobody can walk down the stairs'), ('Vet or pet store: a costume the dog agrees with', 'A dog frozen in a hat', 'What it tolerates and what it hates', 'A happy dog without the hat'), ('Hotel: room 13', 'A key without a number', 'A slow walk down the hall', 'The bed and the price for the weekend')], False)}
<h2>Captions to copy</h2>
{copylist(['Part one of costumes we have no business wearing.', 'You draw it, you wear it. Sixty dollars, no trades.', 'We found this under a 2009 sedan. Sleep well.', 'The skeleton works weekends. He is cheap.', 'Decorating kits for six are $18 and somebody will cry.', 'Makeup for Saturday is booked until 5. Sunday still has room.', 'Our dog went as a dog.', 'Open on the 31st until 9. Come in costume and the coffee is on us.'], 'en')}
<h2>What to advertise</h2>
{ul(['<b>Things people book</b>: makeup, haunted tours, parties, tables. Start ads in the middle of September.', '<b>Things people buy</b>: costumes, kits, decorations. Start at the beginning of September and stop when you can no longer deliver.', '<b>Name the price.</b> Posts with a price did well here, and nobody has to ask.', '<b>Do not borrow characters.</b> Film villains and superheroes belong to someone else, so keep them out of paid ads.'])}
<h2>Not every business needs it</h2>
<p>If a skeleton in the waiting room feels wrong for you, skip it. A normal answer to a customer's question will do more for an accountant than a pumpkin on a logo.</p>''',
     [('When should a business start posting about Halloween?', 'In August. Posts from nine to thirteen weeks ahead got 42 percent more views than usual, those from the last week 11 percent fewer.'),
      ('When is Halloween in 2027?', 'On Sunday, October 31, 2027. Parties will mostly happen on Friday and Saturday.'),
      ('What should I post on Halloween itself?', 'Stories with your team in costume and your opening hours. Regular posts get lost on that day.'),
      ('Do Halloween discounts work?', 'We saw no effect either way. A clear price worked better than a percentage.')],
     videos=[], kind='seznam', label='Halloween 2027', publish='2027-07-13', lang='en', alt='halloween-na-instagramu',
     short=['Halloween 2027 is on a Sunday and its season starts in August.', 'Posts from 9 to 13 weeks ahead got 42 percent more views, the last week 11 percent fewer.', 'Replies, prices, costumes and jokes work. Candy, baking and greetings do not.', 'Keep it under twenty seconds.'],
     rel=['back-to-school-marketing-ideas', 'social-media-calendar-2027', 'reels-ideas-for-business'])

page('halloween-na-instagramu',
     'Halloween 2027: nápady na příspěvky a akce pro firmy | Reklo',
     'Halloween na Instagramu a TikToku podle 15 115 příspěvků: srpnová videa měla o 42 % víc zhlédnutí. Nápady podle oboru, popisky a co dělat na Dušičky.',
     'Halloween 2027: nápady pro malé firmy',
     'Halloween je v roce 2027 v neděli, ale jeho fanoušci se začínají dívat už v srpnu. Na 15 115 příspěvcích je to vidět dobře: ty přidané devět až třináct týdnů předem měly o 42 procent víc zhlédnutí než obvykle. V posledním týdnu už se ztratily mezi ostatními dýněmi.',
     f'''<h2>Začněte v srpnu</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in KDY_HAL], 'cs', mer('cs', 15115, 8123))}
<p>V Česku je Halloween menší než v Americe, drží ho hlavně rodiny s dětmi, bary a školy. O to spíš se vyplatí být mezi prvními. Nejlepší video dejte ven koncem srpna, akce připomínejte od poloviny října v příbězích.</p>
<h2>Co ukázat</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in HAL], 'cs')}
<p>Táhne kostým, vtip a konkrétní cena. Sladkosti, pečení a přání naopak ubírají, protože je dává každý. Nejlíp vycházela videa do dvaceti vteřin, měla o 12 až 16 procent víc zhlédnutí.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('halloween', 'cs', [('Kostýmy na pokračování', 'Dvě prodavačky z obchodu s maškarními kostýmy procházejí krámem a hrají převleky, které by letos chtěly vidět. Tohle je pátý díl a natočily ho v srpnu.', [0]), ('Nabídka jako hra', 'Tetovací studio balí bonbony do papírků s malými motivy a klienti si jeden vytáhnou z kotlíku. Stojí to šedesát dolarů a cena je rovnou v obraze.', [1]), ('Proměněné místo', 'Vinárna s kočkami se na měsíc změnila ve strašidelnou kavárnu. Třináct vteřin, které tisíce lidí poslaly někomu dál.', [2]), ('Vtip, který umí jen váš obor', 'Kadeřnice stříhá dlouhé blond vlasy a titulek to svádí na tchyni a rodinné kostýmy.', [3])])}
<h2>Videa podle oboru</h2>
{reely([('Restaurace: jídlo, které nevysvětlíme', 'Něco černého na talíři', 'Kuchař se usmívá a mlčí', 'Od kdy do kdy je na lístku'), ('Cukrárna: jedna ošklivá sušenka', 'Dokonalá sušenka, kterou někdo zničí', 'Příšera ve čtyřech krocích', 'Sada na zdobení domů a cena'), ('Kosmetika a líčení: rána za deset minut', 'Čistá ruka', 'Líčení krok za krokem', 'Volné termíny na pátek a sobotu'), ('Autoservis: nejstrašnější věc, co jsme našli', 'Baterka pod autem', 'Co tam bylo', 'Kolik oprava stála'), ('Zahradnictví: dýně, která vydrží do listopadu', 'Shnilá dýně na schodech', 'Jak ji vydlabat, aby neplesnivěla', 'Kolik jich ještě máte'), ('Fitness: horor na nohy', 'Trenér čte trénink jako strašidelný příběh', 'Tři cviky', 'Nikdo nesejde schody'), ('Hotel a penzion: pokoj číslo 13', 'Klíč bez čísla', 'Pomalá chůze chodbou', 'Postel a cena za víkend'), ('Knihovna, dětská herna: průvod', 'Děti si zkoušejí masky', 'Trasa a zastávky', 'Kdy a kde se sejít')], True)}
<h2>Popisky ke zkopírování</h2>
{copylist(['První díl kostýmů, které bychom si neměli brát.', 'Dýně máme velké, větší a jednu, kterou neunesete.', 'Tohle bylo pod fabií z roku 2009. Dobrou noc.', 'Kostlivec u nás pracuje o víkendech. Je levný.', 'Sada na zdobení pro šest dětí za 350 korun. Někdo bude brečet.', 'Líčení na sobotu je do pěti plné. V neděli ještě místo je.', 'Náš pes šel za psa.', 'V neděli 31. máme do devíti. Kdo přijde v masce, má kávu od nás.'], 'cs')}
<h2>Dušičky</h2>
<p>Dva dny po Halloweenu, v úterý 2. listopadu, je Památka zesnulých. Květinářství, svíčky a kamenictví mají svou největší sezonu a lidé jsou v úplně jiné náladě. Tady žádný vtip nepatří. Stačí klidné video, jak vzniká věnec, cena, otevírací doba a jestli ho na hrob dovezete. Kdo prodává obojí, ať to nemíchá v jednom týdnu na jednom profilu.</p>
<h2>Co dát do reklamy</h2>
{ul(['<b>Akce a rezervace.</b> Průvod, večeře, líčení. Reklamu pusťte tři týdny předem.', '<b>Zboží.</b> Kostýmy a sady od poloviny září, dokud je stihnete doručit.', '<b>Cena.</b> Ušetří vám dotazy a v datech pomáhala.', '<b>Cizí postavy ne.</b> Filmoví padouši a superhrdinové někomu patří, do placené reklamy je nedávejte.'])}''',
     [('Kdy začít s Halloweenem na Instagramu?', 'Koncem srpna. Příspěvky přidané devět až třináct týdnů předem měly o 42 procent víc zhlédnutí, ty z posledního týdne o 11 procent míň.'),
      ('Kdy je Halloween 2027?', 'V neděli 31. října 2027. Večírky budou hlavně v pátek a v sobotu.'),
      ('Má Halloween v Česku pro firmu smysl?', 'Když máte rodiny s dětmi, bar, cukrárnu, líčení nebo zážitky, tak ano. Účetní a instalatér ho můžou v klidu vynechat.'),
      ('Funguje na Halloween sleva?', 'Rozdíl jsme neviděli. Jasná cena pomáhala víc než procento.')],
     videos=[], kind='seznam', label='Halloween 2027', publish='2027-07-20', alt='en/halloween-marketing-ideas',
     short=['Halloween 2027 je v neděli 31. října, sezona začíná už v srpnu.', 'Devět až třináct týdnů předem mají příspěvky o 42 procent víc zhlédnutí, v posledním týdnu o 11 míň.', 'Fungují odpovědi, cena, kostýmy a vtip. Sladkosti a přání ne.', 'Dušičky jsou jiný svátek, s vtipy je nemíchejte.'],
     rel=['marketingovy-kalendar-2027', 'napady-na-reels', 'zpatky-do-skoly'])
