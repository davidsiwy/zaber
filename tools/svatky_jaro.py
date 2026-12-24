"""Den matek a Velikonoce: vlastní čísla (vyzkum/seo/svatky_slova.py, data/svatky.json), skutečné příspěvky firem, videa podle oboru, popisky a reklama."""
from kusy import bars2, copylist
from napady import reely
from pages import page, ul
from svatky_stranky import hity, tab

U = '2026-12-24'
MERENO = {
    'cs': 'Počítáno z {n} příspěvků od {p} tvůrců na TikToku, převážně z USA, z let 2022 až 2025. Od zhlédnutí jsme odečetli, co je pro daný profil a týden obvyklé. Jsou to všichni tvůrci, nejen firmy, a čísla ukazují souvislost, ne příčinu.',
    'en': 'Based on {n} posts by {p} creators on TikTok, mostly in the US, from 2022 to 2025. We took out what is usual for each profile and week. These are all creators, not only businesses, and the numbers show a connection, not a cause.'}

# ------------------------------------------------------------------ Den matek
page('den-matek-na-instagramu',
     'Den matek 2027: nápady na příspěvky a reklamu pro firmy | Reklo',
     'Den matek 2027 je v neděli 9. května. Kdy začít, co funguje podle 8 474 příspěvků, videa podle oboru, popisky ke zkopírování a jak prodat vouchery.',
     'Den matek 2027: nápady pro malé firmy',
     'V roce 2027 vychází Den matek na neděli 9. května. Prošli jsme 8 474 příspěvků, které o něm byly, a jedna věc vyčnívá: když ukážete, jak dárek vyrobit, uvidí to o 62 procent víc lidí. Pozvánky na brunch naopak zapadnou.',
     f'''<h2>Kdy co udělat</h2>
{tab(('Kdy', 'Co', 'Proč zrovna tehdy'), [('konec března', 'Rozhodněte, co nabídnete, a natočte to', 'Šest týdnů předem je čas video ještě předělat'), ('od 20. dubna', 'První reklama na vouchery, květiny a dorty', 'Lidé začínají vybírat a vy do týdne poznáte, které video prodává'), ('26. dubna až 5. května', 'Rozpočet přidejte tomu nejlepšímu, k tomu běžné příspěvky', 'Na dni zveřejnění u Dne matek skoro nezáleží, hlavně ať jsou venku včas'), ('6. až 8. května', 'Připomínka, dokdy se dá objednat, a vouchery do e-mailu', 'Napište přesný den a hodinu'), ('9. května', 'Příběhy s volnými stoly a poděkování', 'Den poté zhlédnutí spadnou o pětinu')])}
<h2>Co funguje podle čísel</h2>
<p>Porovnali jsme příspěvky ke Dni matek mezi sebou. Číslo říká, o kolik víc nebo míň zhlédnutí mají ty, které mluví o dané věci, než ostatní. Šedé rozdíly jsou menší než odchylka, na ty nespoléhejte.</p>
{bars2([('Vyrobit dárek sám', 62, '± 19', 19), ('Něco vtipného', 20, '± 15', 15), ('Tip na dárek', 5, '± 10', 10), ('Dort a pečení', 4, '± 17', 17), ('Květiny', 0, '± 10', 10), ('Sleva', 0, '± 14', 14), ('„Všechno nejlepší, mami“', -5, '± 7', 7), ('Snídaně a brunch', -21, '± 17', 17)], 'cs', MERENO['cs'].format(n='8 474', p='6 177'))}
<p>Kratší videa jsou na tom trochu líp: ta do deseti vteřin mají o 16 procent víc zhlédnutí než delší.</p>
<p>Květinářství si z toho může vzít, že má ukázat, jak svázat kytici doma. Cukrárna, jak ozdobit koupený korpus. Kdo to zkusí, zjistí, kolik je s tím práce, a příště si objedná u vás.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>Skutečné příspěvky místních firem. Číslo říká, kolikrát víc zhlédnutí měly, než je u nich obvyklé.</p>
{hity('dentmatek', 'cs', [('Scénka, kterou si lidé posílají', 'Tetovací studio zachraňuje unavenou mámu jako na pohotovosti. Na tričku má dětskou přesnídávku a kávu, personál kroutí hlavou a muž v bílém plášti nakonec prohlásí, že nové tetování jí možná zachrání život. Dál to poslalo přes 120 tisíc lidí.', [0]), ('Dárek zblízka', 'Cukrárna otevře krabici se čtyřmi dorty v kelímku a z každého nabere lžíci. Muzeum tiskne přáníčka na ručním lisu.', [1, 2]), ('Někdo, komu to věříte', 'Farma posadí za stůl usměvavou mámu s pizzou a titulkem, že tohle je to znamení vzít ji na večeři. Majitel obchodu s dárky stojí před stěnou žádaných hraček a prodává je ten den jen maminkám, každé jednu.', [3, 4]), ('Ukázka měsíc předem', 'Čajovna představila talíř ke Dni matek už v půlce dubna.', [5])])}
<h2>Videa podle oboru</h2>
{reely([('Květinářství: kytice, kterou zvládnete doma', 'Pět stonků a gumička na stole', 'Jak je svázat ve třech krocích', 'Stejná kytice od vás, hotová za minutu'), ('Cukrárna: dort, který si ozdobíte sami', 'Holý korpus a tři věci vedle něj', 'Krém, ovoce, nápis', 'Dokdy se dá korpus objednat'), ('Masáže a salony: hodina, kdy ji nikdo nevolá', 'Prst vypíná telefon', 'Co se za tu hodinu děje', 'Voucher v mobilu'), ('Restaurace: kuchařova máma', 'Máma a syn u jednoho hrnce', 'Co ho naučila a co je díky tomu na lístku', 'Kolik stolů zbývá na neděli'), ('Fotograf: fotka, na které máma konečně je', 'Album, kde všude chybí, protože fotila', 'Pět minut před objektivem s dětmi', 'Hotová fotka a volné termíny'), ('Obchod: dárek do pěti set', 'Tři věci na pultu', 'Pro jakou mámu se která hodí', 'Zabalená taška'), ('Hotel: ráno bez budíku', 'Závěsy, které nikdo neroztahuje', 'Snídaně v jedenáct, bazén, ticho', 'Volné termíny v květnu')], True)}
<h2>Popisky ke zkopírování</h2>
<p>Čísla a dny přepište podle sebe.</p>
{copylist(['Máma řekla, že nic nechce. Jako každý rok.', 'Kytice na neděli 9. května bereme do čtvrtka.', 'Voucher přijde e-mailem hned. Nikdo nepozná, že jste si vzpomněli v sobotu.', 'Zbývá šest dortů na sobotní vyzvednutí.', 'Přáníčko napíšeme rukou. Pošlete nám, co v něm má být.', 'Hodina, kdy ji nikdo nevolá. Od 900 korun.', 'Na neděli máme poslední dva stoly, oba u okna.', 'Nejlepší dárek je ten, o kterém mluvila v březnu.'], 'cs')}
<h2>Co dát do reklamy</h2>
<p>Dárek kupují děti a partneři, ne maminka. Mluvte k nim: kolik to stojí, kdy to přijde a co když se netrefí.</p>
{ul(['<b>Voucher.</b> Ukažte hodinu nebo den, který za něj máma dostane, a napište, že přijde e-mailem.', '<b>Květiny a dorty.</b> Cena, den vyzvednutí a jestli je dovezete i mámě do jiného města.', '<b>Stoly.</b> Kolik jich zbývá a na kdy. Samotná pozvánka na brunch v datech prohrává.', '<b>Myslete i na ty, pro které je to těžký den.</b> Kdo rozesílá newsletter, může nabídnout, že o Dni matek psát nebude. Lidé si to pamatují.'])}
<h2>A co MDŽ</h2>
<p>Mezinárodní den žen je v pondělí 8. března. Květinářstvím a salonům funguje podobně, jen lidé nakupují až v ten den cestou z práce. Ostatním stačí ukázat, kdo u nich pracuje. Sleva k tomu být nemusí.</p>''',
     [('Kdy je Den matek 2027?', 'V neděli 9. května 2027. V Česku je to vždycky druhá květnová neděle.'),
      ('Kdy začít s reklamou na Den matek?', 'Kolem 20. dubna, tedy necelé tři týdny předem. Natočeno mějte už na konci března.'),
      ('Funguje na Den matek sleva?', 'V našich datech nepomáhá ani neškodí. Příspěvky se slevou měly stejně zhlédnutí jako ostatní ke Dni matek.'),
      ('Co přidat, když neprodávám dárky?', 'Fotku mámy někoho z týmu a jednu větu o tom, co ho naučila. Víc není potřeba.')],
     videos=[], kind='seznam', label='Den matek 2027', updated=U, published=U, alt='en/mothers-day-marketing-ideas',
     short=['Den matek 2027 je v neděli 9. května.', 'Videa, jak dárek vyrobit, mají o 62 % víc zhlédnutí, pozvánky na brunch o 21 % míň.', 'Natočte na konci března, reklamu spusťte kolem 20. dubna.', 'Mluvte k dětem a partnerům, dárek kupují oni.'],
     rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'marketingovy-kalendar-2027', 'velikonoce-na-instagramu', 'valentyn-na-instagramu'])

page('mothers-day-marketing-ideas',
     "Mother's Day Marketing Ideas for Small Business 2027 | Reklo",
     "Mother's Day 2027 is on May 9. When to start, what worked across 8,474 posts, videos by industry, captions to copy and how to sell gift cards.",
     "Mother's Day marketing ideas for small businesses",
     "In 2027, Mother's Day is on Sunday, May 9. We went through 8,474 posts about it and one thing stands out: show how to make the gift and 62 percent more people see it. Invitations to brunch get lost.",
     f'''<h2>What to do and when</h2>
{tab(('When', 'What', 'Why then'), [('late March', 'Decide what you offer and film it', 'Six weeks ahead you still have time to redo a video'), ('from April 20', 'The first ad for gift cards, flowers and cakes', 'People start choosing, and within a week you know which video sells'), ('April 26 to May 5', 'Give the best one more budget and add ordinary posts', "The day you post barely matters for Mother's Day, as long as it is out in time"), ('May 6 to 8', 'A reminder of the order deadline and gift cards by e-mail', 'Give the exact day and hour'), ('May 9', 'Stories with open tables and a thank you', 'The day after, views drop by a fifth')])}
<h2>What the numbers say</h2>
<p>We compared Mother's Day posts with each other. The number shows how many more or fewer views posts about each thing get than the rest. Gray ones are within the margin of error, so do not rely on them.</p>
{bars2([('Making the gift yourself', 62, '± 19', 19), ('Something funny', 20, '± 15', 15), ('A gift idea', 5, '± 10', 10), ('Cakes and baking', 4, '± 17', 17), ('Flowers', 0, '± 10', 10), ('A discount', 0, '± 14', 14), ('"Happy Mother\'s Day"', -5, '± 7', 7), ('Breakfast and brunch', -21, '± 17', 17)], 'en', MERENO['en'].format(n='8,474', p='6,177'))}
<p>Short videos do slightly better: those up to ten seconds get 16 percent more views than longer ones.</p>
<p>So a florist can show how to tie a bouquet at home. A bakery can show how to decorate a plain cake. Whoever tries it finds out how much work it is and orders from you next time.</p>
<h2>What took off for other businesses</h2>
<p>Real posts by local businesses. The number shows how many times more views they got than usual.</p>
{hity('dentmatek', 'en', [('A sketch people send to each other', 'A tattoo studio rescues a tired mom like an emergency room. There is baby food and coffee on her shirt, the staff shake their heads, and a man in a white coat announces that a new tattoo might just save her life. More than 120,000 people shared it.', [0]), ('The gift up close', 'A bakery opens a box with four cakes in cups and takes a spoonful of each. A museum prints greeting cards on a hand press.', [1, 2]), ('Someone you believe', 'A farm puts a smiling mom behind a pizza with the title that this is your sign to take her to dinner. A gift shop owner stands in front of a wall of sought-after toys and sells them only to moms that day, one each.', [3, 4]), ('A preview a month ahead', "A tea house introduced its Mother's Day plate in the middle of April.", [5])])}
<h2>Videos by industry</h2>
{reely([('Florist: a bouquet you can make at home', 'Five stems and a rubber band on a table', 'How to tie them in three steps', 'The same bouquet from you, done in a minute'), ('Bakery: a cake you decorate yourself', 'A plain cake and three things next to it', 'Frosting, fruit, a message', 'The last day to order the cake'), ('Massage and salons: an hour when nobody calls her', 'A finger switching off a phone', 'What happens during that hour', 'The gift card on a phone'), ("Restaurant: the chef's mom", 'Mom and son at one pot', 'What she taught him and what is on the menu because of it', 'How many tables are left for Sunday'), ('Photographer: a photo she is finally in', 'An album where she is missing, because she took the pictures', 'Five minutes in front of the camera with the kids', 'The finished photo and open dates'), ('Store: a gift under $25', 'Three things on the counter', 'What kind of mom each one is for', 'A wrapped bag'), ('Hotel: a morning without an alarm', 'Curtains nobody opens', 'Breakfast at eleven, the pool, quiet', 'Open dates in May')], False)}
<h2>Captions to copy</h2>
<p>Change the numbers and days to match yours.</p>
{copylist(['Mom said she does not want anything. Same as every year.', "We take bouquet orders for Sunday, May 9 until Thursday.", 'The gift card arrives by e-mail right away. Nobody will know you remembered on Saturday.', 'Six cakes left for Saturday pickup.', 'We write the card by hand. Just send us what it should say.', 'An hour when nobody calls her. From $60.', 'Two tables left for Sunday, both by the window.', 'The best gift is the one she mentioned in March.'], 'en')}
<h2>What to put in an ad</h2>
<p>The gift is bought by kids and partners, not by mom. Talk to them: what it costs, when it arrives and what happens if it is the wrong one.</p>
{ul(['<b>A gift card.</b> Show the hour or the day she gets for it and say that it comes by e-mail.', '<b>Flowers and cakes.</b> The price, the pickup day and whether you deliver to a mom in another town.', '<b>Tables.</b> How many are left and for when. A plain brunch invitation loses in the data.', "<b>Think of people for whom the day is hard.</b> If you send a newsletter, you can offer to skip the Mother's Day e-mails. People remember that."])}
<h2>And International Women's Day</h2>
<p>March 8 is a Monday in 2027. It works in a similar way for florists and salons, except that people buy on the day itself, on the way home from work. Everyone else can simply show who works with them. It does not need a discount.</p>''',
     [("When is Mother's Day 2027?", 'Sunday, May 9, 2027. In the US it is always the second Sunday in May.'),
      ("When should I start advertising for Mother's Day?", 'Around April 20, a little under three weeks ahead. Have the videos ready by late March.'),
      ("Does a Mother's Day discount work?", "In our data it neither helps nor hurts. Posts with a discount got the same views as other Mother's Day posts."),
      ('What can I post if I do not sell gifts?', 'A photo of a mom of someone on your team and one sentence about what she taught them. Nothing more is needed.')],
     videos=[], kind='seznam', label="Mother's Day 2027", updated=U, published=U, lang='en', alt='den-matek-na-instagramu',
     short=["Mother's Day 2027 is on Sunday, May 9.", 'Videos that show how to make a gift get 62% more views, brunch invitations 21% fewer.', 'Film in late March and start ads around April 20.', 'Talk to kids and partners, they buy the gift.'],
     rel=['when-to-start-posting-christmas-content', 'social-media-calendar-2027', 'easter-marketing-ideas', 'valentines-day-marketing-ideas'])

# ------------------------------------------------------------------ Velikonoce
page('velikonoce-na-instagramu',
     'Velikonoce 2027: nápady na příspěvky a reklamu pro firmy | Reklo',
     'Velikonoce 2027 jsou už 28. března. Co funguje podle 8 958 příspěvků, proč nestačí čokoláda, videa podle oboru, popisky ke zkopírování a kdy začít.',
     'Velikonoce 2027: nápady pro malé firmy',
     'Velikonoce jsou v roce 2027 neobvykle brzy, neděle připadá na 28. března. Prošli jsme 8 958 velikonočních příspěvků. Nejlíp vycházejí recepty a příspěvky z neděle samotné, nejhůř čokoláda a sladkosti.',
     f'''<h2>Kdy co udělat</h2>
{tab(('Kdy', 'Co', 'Proč zrovna tehdy'), [('do 21. února', 'Rozhodněte, co nabídnete, a natočte to', 'V únoru na Velikonoce ještě nikdo nemyslí, letos ale přijdou brzy'), ('od 8. března', 'Reklama na pobyty, stoly a objednávky', 'Lidé plánují prodloužený víkend'), ('15. až 24. března', 'Dokdy se dá objednat beránek, mazanec nebo maso', 'Napište přesný den a hodinu'), ('od 22. března', 'Otevírací doba na všechny čtyři dny', 'Pátek a pondělí jsou svátky a nikdo neví, kdo má otevřeno'), ('neděle 28. března', 'Obyčejný příspěvek z práce nebo od stolu', 'Velikonoční příspěvky z neděle mají o 28 procent víc zhlédnutí než běžné')])}
<h2>Co funguje podle čísel</h2>
<p>Porovnali jsme velikonoční příspěvky mezi sebou. Číslo říká, o kolik víc nebo míň zhlédnutí mají ty, které mluví o dané věci, než ostatní. Šedé rozdíly jsou menší než odchylka, na ty nespoléhejte.</p>
{bars2([('Recept', 22, '± 14', 14), ('Něco vtipného', 20, '± 14', 14), ('Oběd nebo brunch', 13, '± 14', 14), ('„Veselé Velikonoce“', 3, '± 8', 8), ('Vajíčka', -3, '± 10', 10), ('Zajíček', -5, '± 10', 10), ('Výzdoba', -11, '± 13', 13), ('Čokoláda a sladkosti', -24, '± 13', 13)], 'cs', MERENO['cs'].format(n='8 958', p='6 229'))}
<p>Čokoládové vajíčko má před Velikonoci v kanálu každý, a tak ho nikdo nevnímá. Ukažte radši, co se z něj dá udělat, nebo jídlo, které si lidé uvaří sami. Týden po svátcích už je pozdě, zhlédnutí spadnou o 18 procent.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>Skutečné příspěvky místních firem. Číslo říká, kolikrát víc zhlédnutí měly, než je u nich obvyklé.</p>
{hity('velikonoce', 'cs', [('Vajíčko, které jste ještě neviděli', 'Zmrzlinárna rozřízne velké čokoládové vejce, naplní ho zmrzlinou a zase přiklopí. Třináct vteřin. Samotná čokoláda by nikoho nezajímala, tohle ano.', [0]), ('Odpověď na komentář', 'Zákaznice napsala, že sem musí vzít mámu. Nehtové studio jí odpovědělo procházkou salonem, kde od stropu visí vajíčka a květiny.', [1]), ('Práce, která má svůj rytmus', 'Tři chlapi v potravinách skládají plata vajec a nejstarší je učí, že co je vysoko, to se prodá.', [2]), ('Malý příběh', 'Prodavačka ukáže plyšového králíka, kterého někdo vrátil, protože prý vnučce nesedl. A řeší, jestli si ho nevezme domů sama.', [3]), ('Jedna sezónní věc', 'V dezertním baru skládají do kelímku mrkvový dort se zmrzlinou.', [4])])}
<h2>Videa podle oboru</h2>
{reely([('Pekárna: beránek od formy po cukr', 'Prázdná forma', 'Těsto, pečení, vyklopení', 'Dokdy objednat a kolik jich zbývá'), ('Řeznictví: maso na neděli', 'Nůž a celá kýta', 'Jak ji doma upéct, aby nebyla suchá', 'Den vyzvednutí'), ('Květinářství: zelená mísa na stůl', 'Miska s hlínou a osením', 'Co do ní dát a jak ji udržet do pondělí', 'Hotová na stole'), ('Restaurace: kdo má otevřeno', 'Prázdná ulice na Velký pátek', 'Vaše rozsvícená okna a plný stůl', 'Otevírací doba na všechny čtyři dny'), ('Hotel: čtyři dny bez auta', 'Klíče hozené do šuplíku', 'Snídaně, procházka, bazén', 'Volné termíny a cena za dva'), ('Zahradnictví: co zasadit o víkendu', 'Tři sazenice na dlani', 'Kam, jak hluboko, kolik vody', 'Co se ještě sázet nemá'), ('Autoservis: než vyrazíte k babičce', 'Kontrolka na palubce', 'Tlak, olej a světla za tři minuty', 'Volné termíny do čtvrtka')], True)}
<h2>Popisky ke zkopírování</h2>
<p>Čísla a dny přepište podle sebe.</p>
{copylist(['Beránky bereme do středy 24. března. Potom už jen to, co zbude na pultu.', 'Na Velký pátek máme otevřeno do dvou. V pondělí spíme.', 'Recept na nádivku po babičce. Kopřivy nejsou povinné.', 'Zbývají dva pokoje na celý víkend. Zajíce v parku nezaručujeme.', 'Vajíčka od našich slepic. Barvy si obstarejte sami.', 'Kdo přijde v sobotu do deseti, dostane mazanec ještě teplý.', 'V pondělí otevíráme v poledne, až bude po pomlázce.', 'Zelené pivo čepujeme od čtvrtka.'], 'cs')}
<h2>Co dát do reklamy</h2>
<p>Na Velikonoce se nekupují dárky jako na Vánoce. Kupuje se jídlo, výlet a čas s rodinou. Reklamu má smysl platit tam, kde se dá něco objednat nebo rezervovat.</p>
{ul(['<b>Pobyt.</b> Cena za dva na celý víkend a volné termíny hned po kliknutí.', '<b>Jídlo na objednávku.</b> Dokdy objednat, kdy vyzvednout a kolik kusů zbývá.', '<b>Program pro děti.</b> Místo, čas a co bude, když začne pršet.', '<b>Okolí.</b> Cílení do patnácti kilometrů stačí, na oběd nikdo dál nejede.'])}
<h2>Když Velikonoce nejsou pro vás</h2>
<p>Napište jen, kdy máte otevřeno. Zákazníkům to pomůže víc než obrázek s kuřátkem.</p>''',
     [('Kdy jsou Velikonoce 2027?', 'Velký pátek je 26. března, velikonoční neděle 28. března a Velikonoční pondělí 29. března.'),
      ('Kdy začít s velikonoční reklamou?', 'Kolem 8. března, tedy tři týdny předem. Natočeno mějte už v únoru, protože jsou letos Velikonoce brzy.'),
      ('Má cenu přidávat příspěvek v neděli?', 'Ano. Velikonoční příspěvky z neděle mají o 28 procent víc zhlédnutí, než je u stejných profilů obvyklé. Týden po svátcích je to naopak o 18 procent míň.'),
      ('Musí mít obchody na Velikonoce zavřeno?', 'Prodejny nad 200 metrů čtverečních mají zavřeno na Velikonoční pondělí. Na Velký pátek otevřít můžou. Menších prodejen se zákaz netýká.')],
     videos=[], kind='seznam', label='Velikonoce 2027', updated=U, published=U, alt='en/easter-marketing-ideas',
     short=['Velikonoční neděle je v roce 2027 už 28. března.', 'Recepty mají o 22 % víc zhlédnutí, čokoláda a sladkosti o 24 % míň.', 'Nejlepší den na příspěvek je neděle, týden poté už je pozdě.', 'Hlavně napište, kdy máte otevřeno.'],
     rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'marketingovy-kalendar-2027', 'den-matek-na-instagramu', 'valentyn-na-instagramu'])

page('easter-marketing-ideas',
     'Easter Marketing Ideas for Small Business 2027 | Reklo',
     'Easter 2027 is early, on March 28. What worked across 8,958 posts, why chocolate is not enough, videos by industry, captions to copy and when to start.',
     'Easter marketing ideas for small businesses',
     'Easter comes unusually early in 2027, on Sunday, March 28. We went through 8,958 Easter posts. Recipes and posts from the Sunday itself do best, chocolate and candy do worst.',
     f'''<h2>What to do and when</h2>
{tab(('When', 'What', 'Why then'), [('until February 21', 'Decide what you offer and film it', 'Nobody thinks about Easter in February, but this year it comes early'), ('from March 8', 'Ads for stays, tables and orders', 'People are planning the long weekend'), ('March 15 to 24', 'The last day to order a cake, a ham or a basket', 'Give the exact day and hour'), ('from March 22', 'Opening hours for all four days', 'Nobody knows who is open on Friday and on Sunday'), ('Sunday, March 28', 'An ordinary post from work or from the table', 'Easter posts from the Sunday get 28 percent more views than usual')])}
<h2>What the numbers say</h2>
<p>We compared Easter posts with each other. The number shows how many more or fewer views posts about each thing get than the rest. Gray ones are within the margin of error, so do not rely on them.</p>
{bars2([('A recipe', 22, '± 14', 14), ('Something funny', 20, '± 14', 14), ('Lunch, dinner or brunch', 13, '± 14', 14), ('"Happy Easter"', 3, '± 8', 8), ('Eggs', -3, '± 10', 10), ('The bunny', -5, '± 10', 10), ('Decorations', -11, '± 13', 13), ('Chocolate and candy', -24, '± 13', 13)], 'en', MERENO['en'].format(n='8,958', p='6,229'))}
<p>Everyone has a chocolate egg in their feed before Easter, so nobody notices it. Show what you can make out of it instead, or a dish people can cook at home. A week after the holiday it is too late and views drop by 18 percent.</p>
<h2>What took off for other businesses</h2>
<p>Real posts by local businesses. The number shows how many times more views they got than usual.</p>
{hity('velikonoce', 'en', [('An egg you have not seen yet', 'An ice cream shop cuts a big chocolate egg open, fills it with ice cream and puts the top back on. Thirteen seconds. Chocolate alone would not interest anyone, this does.', [0]), ('An answer to a comment', 'A customer wrote that she has to bring her mom. The nail salon answered with a walk through the shop, where eggs and flowers hang from the ceiling.', [1]), ('Work with a rhythm', 'Three men at a grocery store stack cartons of eggs, and the oldest one teaches the others that what is up high sells.', [2]), ('A small story', 'A shop assistant shows a plush bunny somebody returned because she was not the right fit for a granddaughter. Then she wonders whether to take the bunny home herself.', [3]), ('One seasonal thing', 'A dessert bar layers carrot cake and ice cream in a cup.', [4])])}
<h2>Videos by industry</h2>
{reely([('Bakery: a lamb cake from the pan to the sugar', 'An empty pan', 'Batter, baking, turning it out', 'The last day to order and how many are left'), ('Butcher: the Sunday ham', 'A knife and a whole ham', 'How to bake it at home so it does not dry out', 'The pickup day'), ('Florist: a green bowl for the table', 'A bowl with soil and wheat grass', 'What to put in and how to keep it until Monday', 'Finished on the table'), ('Restaurant: who is open', 'An empty street on Sunday morning', 'Your lit windows and a full table', 'Opening hours for all four days'), ('Hotel: four days without the car', 'Keys dropped into a drawer', 'Breakfast, a walk, the pool', 'Open dates and the price for two'), ('Garden store: what to plant this weekend', 'Three seedlings on a palm', 'Where, how deep, how much water', 'What you should not plant yet'), ("Garage: before you drive to grandma's", 'A warning light on the dashboard', 'Pressure, oil and lights in three minutes', 'Open slots until Thursday')], False)}
<h2>Captions to copy</h2>
<p>Change the numbers and days to match yours.</p>
{copylist(['We take lamb cake orders until Wednesday, March 24. After that, whatever is left on the counter.', 'Open until two on Good Friday. On Monday we sleep.', "Grandma's deviled eggs, the whole recipe. No secrets this year.", 'Two rooms left for the whole weekend. We cannot promise a bunny in the garden.', 'Eggs from our own hens. Bring your own colors.', 'Come before ten on Saturday and the bread is still warm.', 'On Sunday we open at noon, after the egg hunt.', 'Brunch is full. Three tables left for a late lunch.'], 'en')}
<h2>What to put in an ad</h2>
<p>People do not buy gifts for Easter the way they do for Christmas. They buy food, a trip and time with the family. Paying for ads makes sense where something can be ordered or booked.</p>
{ul(['<b>A stay.</b> The price for two for the whole weekend and open dates right after the click.', '<b>Food to order.</b> The last day to order, the pickup time and how many are left.', '<b>Something for kids.</b> The place, the time and what happens if it rains.', '<b>The neighborhood.</b> Ten miles around you are enough, nobody drives farther for lunch.'])}
<h2>If Easter is not for you</h2>
<p>Just say when you are open. It helps your customers more than a picture of a chick.</p>''',
     [('When is Easter 2027?', 'Easter Sunday is March 28, 2027. Good Friday is March 26 and Easter Monday is March 29.'),
      ('When should I start Easter marketing?', 'Around March 8, three weeks ahead. Have the videos ready in February, because Easter is early this year.'),
      ('Is it worth posting on Easter Sunday?', 'Yes. Easter posts from the Sunday get 28 percent more views than is usual for the same profiles. A week later it is 18 percent fewer.'),
      ('Is Easter a public holiday in the US?', 'Easter always falls on a Sunday, and neither Good Friday nor Easter Monday is a federal holiday. Some states give Good Friday off and many big stores close on Sunday, so say clearly when you are open.')],
     videos=[], kind='seznam', label='Easter 2027', updated=U, published=U, lang='en', alt='velikonoce-na-instagramu',
     short=['Easter Sunday 2027 is already on March 28.', 'Recipes get 22% more views, chocolate and candy 24% fewer.', 'The best day to post is Sunday, a week later is too late.', 'Above all, say when you are open.'],
     rel=['when-to-start-posting-christmas-content', 'social-media-calendar-2027', 'mothers-day-marketing-ideas', 'valentines-day-marketing-ideas'])
