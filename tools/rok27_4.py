"""Kalendář 2027, podzim: sleva nebo cena, Black Friday, Thanksgiving a Small Business Saturday, Silvestr a leden, poukazy. Čísla: vyzkum/seo/plan27/d.json (témata) a h.json (svátky)."""
from kusy import bars2, copylist, tab
from napady import reely
from pages import page, ul, ol
from rok27 import A, UKAZKY, mer, nastroj
from rok27_3 import slova
from svatky_stranky import hity

COI = 'https://coi.gov.cz/'
KARTY = 'https://www.consumerfinance.gov/about-us/blog/giving-or-receiving-gift-cards-know-the-terms-and-avoid-surprises/'

# ------------------------------------------------------------------ sleva, nebo cena
SLEVY = [('Konkrétní částka', 'A price in dollars', 6.9, 1.5, 81302), ('Happy hour', 'Happy hour', 6.9, 6.9, 3678), ('„Ušetřete“, „výhodně“', '"Save", "deal"', -1.7, 2.6, 19403), ('Výprodej, akce', '"Sale", "clearance"', -5.1, 2.5, 20441), ('Zdarma', '"Free"', -8.2, 1.6, 56324), ('Jen dnes, poslední šance', '"Today only", "last chance"', -10.9, 3.9, 6807),
         ('1+1 zdarma', 'Buy one, get one', -16.6, 12.0, 773), ('Procenta slevy', 'Percent off', -25.6, 4.0, 12713), ('Slevový kód', 'A promo code', -28.5, 4.2, 15431)]
SL = lambda l: bars2([(a if l == 'cs' else b, v, f'± {c:.0f}', c) for a, b, v, c, n in SLEVY], l, 'Zhlédnutí proti ostatním příspěvkům téhož profilu, běžné příspěvky na TikToku v USA, ne placená reklama. Slevový kód jsme našli v 15 431 příspěvcích, procenta v 12 713, cenu v 81 302.' if l == 'cs' else 'Views compared with other posts of the same profile. Regular TikTok posts from the US, not paid ads. Promo codes appeared in 15,431 posts, percentages in 12,713 and prices in 81,302.')

page('sleva-nebo-cena-v-reklame',
     'Sleva, nebo cena? Co napsat do příspěvku a do reklamy | Reklo',
     'Příspěvky s procenty slevy měly o 26 % míň zhlédnutí, příspěvky s cenou o 7 % víc. Kalkulačka, kolik vás sleva stojí, a co nabídnout místo ní.',
     'Sleva, nebo cena?',
     'Napište cenu. Příspěvky, ve kterých byla konkrétní částka, měly v našich datech o 7 procent víc zhlédnutí než ostatní příspěvky stejného profilu. Ty s procenty slevy o 26 procent míň a se slevovým kódem ještě míň. A sleva navíc stojí víc, než se zdá.',
     f'''<h2>Co ukazují data</h2>
{SL('cs')}
<p>U místních firem samotných je příspěvků se slevou na jistý závěr málo, směr je ale stejný. Slevu dneska hlásí každý a člověk ji pozná dřív, než dočte větu. „Kabát za 1 990 korun“ je informace, se kterou se dá něco dělat.</p>
<h2>Kolik vás sleva opravdu stojí</h2>
{nastroj('sleva', 'cs')}
<p>Při marži 40 procent znamená dvacetiprocentní sleva polovinu zisku z každého kusu. Musíte tedy prodat dvakrát tolik, a to se povede málokomu.</p>
<h2>Jak to napsat</h2>
{tab(('Místo', 'Zkuste'), [('20 % na všechno', 'Zimní kabát za 1 990 Kč, do neděle'), ('Slevový kód JARO15', 'Prvních třicet objednávek má dopravu od nás'), ('Akce na masáže', 'Hodina za 900 Kč, v úterý a ve středu dopoledne'), ('1+1 zdarma', 'Oběd pro dva za 390 Kč'), ('Výhodné balíčky', 'Střih, barva a foukaná za 2 400 Kč, trvá to tři hodiny')])}
<h2>Co přidat místo slevy</h2>
<p>Slevou dáváte peníze i těm, kdo by koupili tak jako tak. Radši zvedněte hodnotu, ať cena obstojí sama.</p>
{ul(['<b>Něco navíc, co vás stojí málo.</b> Zabalení, ukázková hodina, láhev k pokoji, druhý hrnek kávy.', '<b>Jistota.</b> „Když nesedne, vyměníme.“ Strach z omylu brzdí víc než sto korun.', '<b>Méně práce.</b> Přivezeme, namontujeme, staré odvezeme.', '<b>Skutečný důvod spěchat.</b> Tři poslední kusy, volné úterý, konec sezony. Musí to být pravda.', '<b>Tři možnosti.</b> Základ, nejčastější volba a všechno dohromady. Hodně lidí si vybere prostřední.'])}
<h2>Kdy se sleva hodí</h2>
{ul(['Potřebujete vyprodat sezonu nebo místo ve skladu.', 'Odměňujete stálé zákazníky, a to zprávou nebo e-mailem, ne veřejně.', 'Zlevníte první návštěvu, protože se lidé vracejí. Spočítejte si, kolikrát.'])}
<h2>Co se rozjelo firmám, které řekly cenu</h2>
<p>{UKAZKY['cs']}</p>
{hity('cena', 'cs', [('Scénka na videu, cena v popisku', 'Dva číšníci v pizzerii se dohadují, kdo komu věří. Popisek k tomu říká jen to, že ve středu jsou těstoviny, kolik sníte, za 7,95 dolaru.', [0]), ('Cena jako titulek', 'Zábavní park oznámil začátek prázdnin a tři atrakce za 49 dolarů. Herna napsala přes obraz dny, hodiny a patnáct dolarů pro jedno dítě a jednoho dospělého.', [1, 2])])}
<h2>Když už slevu píšete, počítejte ji správně</h2>
<p>U zboží musíte v Česku uvést nejnižší cenu za posledních třicet dnů před slevou a z ní se počítá i procento. Hlídá to {A(COI, 'Česká obchodní inspekce')} v obchodech, na webu i v reklamě a při kontrolách tu chyby opravdu nachází. Zdražit týden předem a pak zlevnit tedy nejde.</p>''',
     [('Mám do reklamy napsat cenu?', 'Když je vaše cena normální nebo dobrá, tak ano. Odradí lidi, kteří by stejně nekoupili, a zbytek klikne s jasnou představou.'),
      ('Funguje slevový kód?', 'Hodí se na měření, odkud zákazník přišel. Zájem u běžných příspěvků ale nezvedá, v datech měly nejmíň zhlédnutí ze všeho, co jsme porovnávali.'),
      ('Jak spočítat, kolik musím ve slevě prodat?', 'Vydělte zisk z kusu bez slevy ziskem z kusu ve slevě. Udělá to za vás kalkulačka na téhle stránce.'),
      ('Z čeho se počítá sleva podle zákona?', 'U zboží z nejnižší ceny, za kterou jste ho prodávali v posledních třiceti dnech před slevou.'),
      ('Platí to i pro placené reklamy?', 'Tahle data jsou z běžných příspěvků. V našich vlastních reklamách ale taky vyhrával konkrétní přínos nad obecnou větou, dostal 73 procent rozpočtu.')],
     videos=[], kind='studie', label='Sleva, nebo cena', publish='2027-08-03', alt='en/how-to-announce-a-sale-on-social-media',
     short=['Příspěvky s cenou měly o 7 procent víc zhlédnutí, s procenty slevy o 26 procent míň.', 'Při marži 40 procent musíte s dvacetiprocentní slevou prodat dvakrát tolik.', 'Místo slevy přidejte něco, co vás stojí málo a zákazníkovi ušetří starost.', 'Procento se u zboží počítá z nejnižší ceny za posledních 30 dnů.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'jak-napsat-text-k-reklame-na-facebooku', 'co-prodava-ve-video-reklamach'])

page('how-to-announce-a-sale-on-social-media',
     'How to Announce a Sale on Social Media: Captions and Data | Reklo',
     'Posts with "percent off" got 26 percent fewer views, posts with a price 7 percent more. Sale captions to copy, a discount calculator and what to offer instead.',
     'How to announce a sale on social media',
     'Lead with the price, not the percentage. In our data, posts that named a price got 7 percent more views than other posts of the same profile. Posts with "percent off" got 26 percent fewer, and promo codes did even worse. Here is how to word it and what the discount really costs you.',
     f'''<h2>What the data shows</h2>
{SL('en')}
<p>For local businesses alone there are too few discount posts for a firm answer, but the direction is the same. Everybody shouts about a sale, and people recognize it before they finish the sentence. "This coat is $79" is something they can act on.</p>
<h2>Sale captions to copy</h2>
{copylist(['The green coat is $79 until Sunday. We have eleven.', 'Lunch for two, $18. Tuesday and Wednesday, 11 to 2.', 'Summer dresses are $35 because we need the hangers.', 'We ordered too many mugs. $6 each while they last.', 'Cut, color and blowout for $140. Bring a book, it takes three hours.', 'Last weekend of patio furniture. The table in the video is $210.', 'First massage is $49. The second one is full price and people still come back.', 'Three attractions for $49, all week. Kids know which three.', 'No code, no catch. It is $20 until Friday.', 'The sale ends Sunday at 6, when we lock the door.'], 'en')}
<h2>What the discount really costs</h2>
{nastroj('sleva', 'en')}
<p>With a 40 percent margin, 20 percent off takes half the profit from every item. You have to sell twice as many just to stand still, and few businesses manage that.</p>
<h2>Say it differently</h2>
{tab(('Instead of', 'Try'), [('20% off everything', 'Winter coats for $79 until Sunday'), ('Code SPRING15', 'Free shipping on the first thirty orders'), ('Massage special', 'One hour for $65, Tuesday and Wednesday mornings'), ('Buy one, get one', 'Lunch for two for $18'), ('Great bundles', 'Cut, color and blowout for $140, three hours')])}
<h2>What to add instead of a discount</h2>
<p>A discount also goes to people who would have bought anyway. Raise the value so the price holds up on its own.</p>
{ul(['<b>Something extra that costs you little.</b> Gift wrap, a trial class, a bottle in the room, a second coffee.', '<b>Safety.</b> "If it does not fit, we swap it." Fear of a mistake stops people more than five dollars.', '<b>Less work.</b> We deliver, install and take the old one away.', '<b>A real reason to hurry.</b> The last three, an empty Tuesday, the end of the season. It has to be true.', '<b>Three options.</b> A basic one, the popular one and everything together. Many people take the middle.'])}
<h2>When a sale makes sense</h2>
{ul(['You need to clear a season or make room.', 'You reward regulars, by message or email rather than in public.', 'You discount the first visit because people come back. Count how often.'])}
<h2>What took off for businesses that named the price</h2>
<p>{UKAZKY['en']}</p>
{hity('cena', 'en', [('A sketch on video, the price in the caption', 'Two servers at a pizza place argue about trusting each other. The caption only says that pasta is all you can eat on Wednesdays for $7.95.', [0]), ('The price as the headline', 'An amusement park announced the end of school and three attractions for $49. A playground put the days, the hours and a $15 ticket for one child and one adult right on the screen.', [1, 2])])}''',
     [('How do you announce a sale on Instagram?', 'Show one item, say its price and when it ends. Put the rest on your website or in stories.'),
      ('What should I write for a sale caption?', 'One thing, one price, one deadline. If you can add why it is on sale, people believe it more.'),
      ('Do promo codes work?', 'They are good for tracking where a customer came from. They do not raise interest: posts with a code got the fewest views of everything we compared.'),
      ('How many more do I have to sell at a discount?', 'Divide your profit per item at full price by the profit at the sale price. The calculator on this page does it for you.'),
      ('Is this true for paid ads too?', 'This data is about regular posts. In our own ads a concrete benefit also beat a general line and got 73 percent of the budget.')],
     videos=[], kind='studie', label='Announcing a sale', publish='2027-08-10', lang='en', alt='sleva-nebo-cena-v-reklame',
     short=['Posts with a price got 7 percent more views, "percent off" 26 percent fewer.', 'With a 40 percent margin, 20 percent off means selling twice as many.', 'One thing, one price, one deadline is enough for a caption.', 'Add value that costs you little before you cut the price.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'ad-copy-examples', 'instagram-captions-for-business'])

# ------------------------------------------------------------------ Black Friday
KDY_BF = [('9 až 13 týdnů předem', '9 to 13 weeks before', 3, 44), ('4 až 8 týdnů předem', '4 to 8 weeks before', -13, 20), ('2 až 4 týdny předem', '2 to 4 weeks before', -15, 14), ('1 až 2 týdny předem', '1 to 2 weeks before', -17, 14), ('poslední týden', 'the last week', -13, 10), ('v pátek', 'on Friday', 0, 15), ('týden poté', 'the week after', -22, 15), ('druhý a třetí týden poté', 'the second and third week after', -35, 27)]
BF = [('Dav, fronta, personál', 'The crowd, the line, the staff', 67, 36), ('Odpověď na komentář', 'A reply to a comment', 44, 39), ('Konkrétní cena', 'A price in dollars', 26, 22), ('Nákup, úlovky', 'A haul', 18, 16), ('Jen dnes, končí', '"Today only", "ends"', 13, 26), ('Tip na dárek', 'A gift idea', 0, 19), ('Slovo sleva', 'The word "sale"', -3, 12), ('Procenta slevy', 'Percent off', -14, 18)]

page('black-friday-reklama',
     'Black Friday 2027 v malé firmě: jak na něj a kdy ho vynechat | Reklo',
     'Black Friday 2027 je 26. listopadu. Co ukazuje 3 102 příspěvků, kolik vás sleva stojí, plán po dnech, co nabídnout místo procent a na co se dívá inspekce.',
     'Black Friday 2027 pro malé firmy',
     'Black Friday vychází v roce 2027 na pátek 26. listopadu. Příspěvky o něm mají v průměru o 14 procent míň zhlédnutí než běžné a reklama bývá v tom týdnu nejdražší z celého roku. Malá firma na něm vydělá, jen když má vlastní důvod. Tady je, jak ho poznat a co s ním.',
     f'''<h2>Máte se do toho vůbec pouštět?</h2>
{ul(['<b>Ano</b>, když máte sklad, který potřebujete prodat, a zlevněný kus vám pořád vydělá.', '<b>Ano</b>, když prodáváte poukazy a dárky. Lidé tenhle týden kupují na Vánoce tak jako tak.', '<b>Ne</b>, když byste zlevnili to, co lidé za dva týdny koupí za plnou cenu.', '<b>Ne</b>, když je vaše práce omezená časem. Kadeřnice s plným diářem slevou jen míň vydělá.'])}
{nastroj('sleva', 'cs')}
<h2>Co lidi zajímá</h2>
{slova('cs', 3102, 2230, *BF)}
<p>Nejvíc táhne to, co se děje kolem: plný obchod, balení do noci, prodavačka po šichtě. Hned potom skutečná cena jedné věci. Procenta a slovo sleva nikomu nepomohla.</p>
<h2>Kdy přidávat</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in KDY_BF], 'cs')}
<p>Lepší termín neexistuje, po pátku ale zájem rychle padá. Přesto to spousta firem nevypne. Když jsme 22. prosince 2026 hledali v knihovně reklam Meta, mělo v Česku pořád zapnutou reklamu se slovy Black Friday zhruba dva tisíce inzerátů. Dejte si do kalendáře den, kdy ji zastavíte.</p>
<h2>Plán po dnech</h2>
{tab(('Kdy', 'Co udělat'), [('do 27. října', 'Rozhodněte, co zlevníte, a od té doby na to nesahejte. Kvůli pravidlu třiceti dnů'), ('1. až 12. listopadu', 'Natočte tři videa: jednu věc s cenou, zákulisí a odpověď na dotaz'), ('15. listopadu', 'Napište stálým zákazníkům, že budou mít den náskok'), ('22. listopadu', 'Pusťte reklamu lidem, kteří u vás už byli, ti jsou v tom týdnu nejlevnější'), ('26. listopadu', 'Příběhy: kolik kusů zbývá, jak to u vás vypadá'), ('29. listopadu', 'Všechno vypněte a přejděte na dárky a poukazy')])}
<h2>Co nabídnout místo procent</h2>
{ul(['<b>Jednu věc za jednu cenu.</b> „Tenhle hrnec za 990, máme jich čtyřicet.“', '<b>Balíček, který jindy nemáte.</b> Nejde ho porovnat s konkurencí.', '<b>Poukaz s něčím navíc.</b> K poukazu za 2 000 káva a zákusek. Peníze máte teď, práci v lednu.', '<b>Opravy místo nových věcí.</b> „Black Friday? Radši vám to spravíme.“ Pro servis a krejčí nejlepší reklama roku.'])}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('blackfriday', 'cs', [('Jedna cena na cedulce', 'Zaměstnanec obchodu s oblečením natočil stěnu džín a cedulku s číslem 25. Devět vteřin a žádná procenta.', [0]), ('Cena, která každý den klesá', 'Outlet ukazuje dav kolem beden a v popisku ceník: ve čtvrtek deset dolarů za kus, v pátek osm, v sobotu šest.', [1]), ('Vtip z druhé strany pultu', 'Dva zaměstnanci dětské herny sehráli scénku, že zrovna není Black Friday, devět hodin a dvě minuty. Měla přes pět milionů zhlédnutí a nic neprodávala.', [2])])}
<h2>Texty ke zkopírování</h2>
{copylist(['Nezlevňujeme všechno. Zlevnili jsme tenhle svetr, stojí 890 a máme jich čtrnáct.', 'Black Friday u nás: otevřeno do osmi a káva pro ty, co čekají.', 'Poukazy na masáž beze slevy, zato s čajem a tichem.', 'Do pátku opravíme zip za 150. Bunda nepotřebuje slevu, potřebuje jezdce.', 'Kdo u nás nakoupil letos, má náskok už ve čtvrtek. Stačí říct jméno.', 'Skončilo to v neděli v šest. Teď zase normální ceny a míň nervů.'], 'cs')}
<h2>Na co se dívá inspekce</h2>
<p>U zboží musí být u slevy nejnižší cena za posledních třicet dnů a procento se počítá z ní. Platí to v obchodě, na webu i v reklamě a dohlíží na to {A(COI, 'Česká obchodní inspekce')}. „Původní cena“, za kterou jste nikdy neprodávali, je nejrychlejší cesta k pokutě.</p>''',
     [('Kdy je Black Friday 2027?', 'V pátek 26. listopadu 2027, den po americkém Dni díkůvzdání. Cyber Monday je v pondělí 29. listopadu.'),
      ('Vyplatí se Black Friday malé firmě?', 'Jen když zlevněný kus pořád vydělá a neprodáváte tím to, co by lidé koupili tak jako tak. Spočítá to kalkulačka výš.'),
      ('Kdy pustit reklamu na Black Friday?', 'V pondělí toho týdne, a hlavně lidem, kteří už u vás byli. V neděli večer ji vypněte.'),
      ('Můžu Black Friday úplně vynechat?', 'Můžete a hodně firem na to vydělá víc. Řekněte to nahlas: žádná sleva, normální cena, žádné fronty.')],
     videos=[], kind='navod', label='Black Friday 2027', publish='2027-08-17', alt='en/black-friday-marketing-ideas',
     short=['Black Friday 2027 je v pátek 26. listopadu.', 'Zlevňujte jen to, co vydělá i ve slevě a co by lidé jinak nekoupili.', 'Táhne konkrétní cena a dění kolem, procenta ne.', 'V neděli 28. listopadu reklamu vypněte, zájem hned padá.'],
     rel=['sleva-nebo-cena-v-reklame', 'vanocni-reklama-na-facebooku', 'marketingovy-kalendar-2027'])

page('black-friday-marketing-ideas',
     'Black Friday Marketing Ideas for Small Business 2027 | Reklo',
     'Black Friday 2027 is November 26. What 3,102 posts show, what a discount costs you, a day-by-day plan, offers beyond percent off and captions to copy.',
     'Black Friday marketing ideas for small businesses',
     'In 2027 Black Friday falls on November 26. Posts about it get about 14 percent fewer views than usual, and ads tend to cost the most that week. A small business wins only with a reason of its own. Here is how to find one and what to do with it.',
     f'''<h2>Should you do it at all?</h2>
{ul(['<b>Yes</b>, if you have stock to clear and the discounted item still earns money.', '<b>Yes</b>, if you sell gift cards and presents. People are shopping for Christmas that week anyway.', '<b>No</b>, if you would discount what people buy at full price two weeks later.', '<b>No</b>, if your time is the limit. A stylist with a full calendar just earns less.'])}
{nastroj('sleva', 'en')}
<h2>What people care about</h2>
{slova('en', 3102, 2230, *BF)}
<p>What happens around the sale pulls the most: a packed store, packing until midnight, an employee after the shift. Next comes the real price of one thing. Percentages and the word sale helped nobody.</p>
<h2>When to post</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in KDY_BF], 'en')}
<p>No date stands out, but interest drops fast after Friday. Many companies never switch their ads off. When we searched Meta's ad library on December 22, 2026, more than 50,000 ads with the words Black Friday were still on in the UK alone. Put the day you will stop into your calendar.</p>
<h2>A day-by-day plan</h2>
{tab(('When', 'What to do'), [('by November 1', 'Decide on one or two offers and do the math'), ('November 1 to 12', 'Film three videos: one item with a price, behind the scenes, an answer to a question'), ('November 15', 'Tell your regulars they get a day’s head start'), ('November 22', 'Run ads to people who have already bought or visited, the cheapest audience that week'), ('November 26', 'Stories: how many are left and what your place looks like'), ('November 27', 'Small Business Saturday, your day. Show the people'), ('November 29', 'Switch it all off and move on to gifts')])}
<h2>Offers beyond percent off</h2>
{ul(['<b>One thing, one price.</b> "This pan is $39 and we have forty."', '<b>A bundle you never sell otherwise.</b> Nobody can compare it with the store next door.', '<b>A gift card with something extra.</b> Coffee and cake with a $100 card. You get the money now and do the work in January.', '<b>Repairs instead of new things.</b> "Black Friday? We would rather fix yours." For a tailor or a repair shop it is the best ad of the year.'])}
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('blackfriday', 'en', [('One price on a sign', 'An employee at a clothing store filmed a wall of jeans and a sign that says $25. Nine seconds, no percentages.', [0]), ('A price that drops every day', 'An outlet shows the crowd around its bins. The caption is a price list: $10 on Thursday, $8 on Friday, $6 on Saturday.', [1]), ('A joke from behind the counter', 'The team at an indoor playground acted out a scene in which it is not 9:02 on Black Friday. It got over five million views and sold nothing.', [2])])}
<h2>Captions to copy</h2>
{copylist(['We did not discount everything. We discounted this sweater, it is $39 and there are fourteen.', 'Black Friday here: open until 8 and coffee for everyone in line.', 'Massage gift cards, no discount. They come with tea and silence.', 'We fix zippers for $8 until Friday. Your jacket does not need a sale.', 'Bought from us this year? You start on Thursday. Just say your name.', 'It ended Sunday at 6. Back to normal prices and normal blood pressure.'], 'en')}''',
     [('When is Black Friday 2027?', 'Friday, November 26, 2027. Small Business Saturday is on the 27th and Cyber Monday on the 29th.'),
      ('Is Black Friday worth it for a small business?', 'Only if the discounted item still earns money and you are not giving away sales you would have had anyway. The calculator above shows it.'),
      ('When should I start Black Friday ads?', 'On the Monday of that week, mostly to people who already know you. Switch them off on Sunday night.'),
      ('Can I skip Black Friday?', 'Yes, and many businesses earn more that way. Say it out loud: no sale, normal prices, no lines.')],
     videos=[], kind='navod', label='Black Friday 2027', publish='2027-08-24', lang='en', alt='black-friday-reklama',
     short=['Black Friday 2027 is on November 26.', 'Discount only what still earns money and would not sell otherwise.', 'A real price and life behind the counter pull people in, percentages do not.', 'Switch the ads off on Sunday night.'],
     rel=['how-to-announce-a-sale-on-social-media', 'christmas-marketing-ideas', 'social-media-calendar-2027'])

# ------------------------------------------------------------------ Thanksgiving a Small Business Saturday
page('small-business-saturday-marketing-ideas',
     'Small Business Saturday 2027: Marketing Ideas and Captions | Reklo',
     'Small Business Saturday 2027 is November 27, two days after Thanksgiving. A plan for the whole week, what 4,857 posts say about timing, and captions to copy.',
     'Small Business Saturday and Thanksgiving marketing ideas',
     'Small Business Saturday falls on November 27, 2027, two days after Thanksgiving and one after Black Friday. The hashtag alone will not bring anyone in. Thanksgiving posts from two to four weeks ahead, though, got over 50 percent more views than usual in our data. So win the week before it starts.',
     f'''<h2>When to post about Thanksgiving</h2>
{bars2([('6 to 13 weeks before', 4, '± 23', 23), ('4 to 6 weeks before', 20, '± 25', 25), ('3 to 4 weeks before', 56, '± 22', 22), ('2 to 3 weeks before', 74, '± 18', 18), ('1 to 2 weeks before', 18, '± 13', 13), ('the last week', 19, '± 9', 9), ('on Thanksgiving', -8, '± 10', 10), ('the week after', -5, '± 12', 12)], 'en', mer('en', 4857, 3594))}
<p>In early November people plan the table, the trip and the guests. Get your pre-orders, menus and hours out between November 1 and 14.</p>
<h2>What to talk about</h2>
{bars2([('Open or closed, opening hours', 50, '± 27', 27), ('A recipe', 22, '± 12', 12), ('Something funny', 17, '± 17', 17), ('Turkey', 7, '± 14', 14), ('Dessert', -2, '± 18', 18), ('Table decorations', -5, '± 15', 15), ('"Happy Thanksgiving"', -21, '± 13', 13), ('Thankful, grateful, blessed', -29, '± 17', 17)], 'en')}
<p>The most useful thing you can post is also the dullest: when you are open. Thank-you posts are kind, but nobody shares them. Say thanks in person or in an email.</p>
<h2>How to make Saturday yours</h2>
<p>We found only 106 posts with the name of the day, and they got about half the usual views. People do not search for the day, they search for a gift or a place to go. Give them that.</p>
{ol(['<b>Show who gets the money.</b> Your team, two sentences, first names. This is the one day when people want to hear it.', '<b>Team up with the shops on your street.</b> One video, five doors, one map. Publish it as a collab so all of your followers see it.', '<b>Give a reason to come in person.</b> Coffee, gift wrap, a maker at work. Free shipping is what the big stores do.', '<b>Sell gift cards.</b> People who cannot decide leave with one and come back in January.', '<b>Say the hours and the parking.</b> Really.'])}
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('dikuvzdani', 'en', [('Something nobody has seen', 'A Florida bakery hides a whole pie inside a cheesecake and slices it on camera. The caption asks for pre-orders three weeks before the holiday.', [0]), ('Yes, we are open', 'A Chinatown bakery filmed its display case, prices included, and wrote that it is open all week, Thanksgiving too.', [1])])}
{hity('poukaz', 'en', [('A burger that sells gift cards', 'A lakeside restaurant showed a burger with onion rings for fourteen seconds on Shop Local Saturday and sent people to buy gift cards for the holidays.', [1])])}
<h2>A plan for the week</h2>
{tab(('When', 'What'), [('November 1 to 14', 'Pre-orders, menu, opening hours, the map with your neighbors'), ('November 22 and 23', 'Last call for orders, with the exact hour'), ('Thursday, November 25', 'Nothing, or a story of the team eating'), ('Friday, November 26', 'Behind the counter. Skip the shouting'), ('Saturday, November 27', 'Who works here, what is on the counter, how long you are open'), ('Sunday, November 28', 'Thank the people who came, with a photo of the empty shelves')])}
<h2>Captions to copy</h2>
{copylist(['Open today until 6. Maria will wrap it, she is faster than us.', 'Five shops, one street, one map. Start wherever you smell coffee.', 'We are three people and a dog. You just paid for his dinner.', 'Pie orders close Monday at noon. The oven has a limit.', 'Closed Thursday. Friday from 8 with leftovers and coffee.', 'Can’t decide? A gift card fits everyone and never needs returning.', 'We do not have a doorbuster. The door just sticks a little.', 'Thank you. We sold out of the blue ones at 11.'], 'en')}''',
     [('When is Small Business Saturday 2027?', 'Saturday, November 27, 2027, the day after Black Friday.'),
      ('Who started Small Business Saturday?', 'American Express, in 2010. You do not need to be a partner to take part.'),
      ('Should I offer a discount?', 'You do not have to. People come to support you, so gift wrap, coffee and a chat fit the day better.'),
      ('When should I post about Thanksgiving?', 'Two to four weeks ahead. Posts from that time got over 50 percent more views than usual.')],
     videos=[], kind='seznam', label='Small Business Saturday', publish='2027-09-28', lang='en', alt=None,
     short=['Small Business Saturday 2027 is on November 27.', 'Thanksgiving posts work best two to four weeks ahead.', 'Opening hours beat thank-you posts by a wide margin.', 'Team up with your street and show who gets the money.'],
     rel=['black-friday-marketing-ideas', 'christmas-marketing-ideas', 'what-works-for-local-businesses-on-social-media'])

# ------------------------------------------------------------------ Silvestr a leden
KDY_NR = [('6 až 8 týdnů předem', '6 to 8 weeks before', 44, 28), ('4 až 6 týdnů předem', '4 to 6 weeks before', -2, 23), ('2 až 4 týdny předem', '2 to 4 weeks before', 14, 16), ('1 až 2 týdny předem', '1 to 2 weeks before', 3, 17), ('poslední týden roku', 'the last week of the year', -5, 6), ('1. ledna', 'January 1', -13, 8), ('první týden ledna', 'the first week of January', -16, 7), ('druhý a třetí týden ledna', 'the second and third week', -11, 11)]
NR = [('Konkrétní cena', 'A price', 39, 29), ('Silvestr a ohňostroj', 'New Year\'s Eve and fireworks', 27, 12), ('Oblečení a nehty', 'Outfits and nails', 18, 16), ('Něco vtipného', 'Something funny', 1, 16), ('Cvičení', 'Workouts', -8, 20), ('Sleva', 'A discount', -9, 26), ('Všechno nejlepší do nového roku', '"Happy New Year"', -12, 9), ('Úklid a pořádek', 'Cleaning and organizing', -14, 21), ('Předsevzetí a cíle', 'Resolutions and goals', -23, 13)]

page('silvestr-a-leden-na-instagramu',
     'Silvestr a leden na Instagramu: co přidat místo přání | Reklo',
     'Přání do nového roku a předsevzetí mají míň zhlédnutí. Co podle 7 480 příspěvků funguje na Silvestra a jak v lednu získat zákazníky, když všichni mlčí.',
     'Silvestr a leden: co přidat místo přání',
     'Mezi svátky posílají firmy přání a v lednu předsevzetí. Obojí v našich datech zapadlo, předsevzetí měla dokonce o 23 procent míň zhlédnutí než ostatní příspěvky o novém roce. Zato Silvestr, konkrétní cena a leden bez konkurence se vyplatí. Tady je, co s nimi.',
     f'''<h2>O čem mluvit</h2>
{slova('cs', 7480, 5892, *NR)}
<p>„PF 2028“ s logem pošlete stálým zákazníkům e-mailem nebo na papíře, tam potěší. Na sítích ho dá ten samý den celá republika.</p>
<h2>Kdy přidávat</h2>
{bars2([(a, v, f'± {c}', c) for a, b, v, c in KDY_NR], 'cs')}
<p>Nejvíc zhlédnutí měly příspěvky z listopadu, kdy lidé plánují. Silvestrovské menu, pobyty a účesy tedy ukažte tehdy. Po Novém roce už o nich nikdo slyšet nechce.</p>
<h2>Silvestr pro místa, kam se chodí</h2>
{ol(['<b>V půlce listopadu</b> napište, co se u vás bude dít a kolik to stojí. Cena v popisku tady pomáhala nejvíc.', '<b>V prosinci</b> ukazujte, kolik míst zbývá. Stoly, pokoje, volné hodiny na účes.', '<b>30. a 31. prosince</b> dejte do příběhů otevírací dobu. Je to nejčastější dotaz celého týdne.', '<b>1. ledna</b> stačí jedno video z rána po: uklizený sál, káva, zbytky chlebíčků.'])}
<h2>Leden, kdy ostatní mlčí</h2>
<p>Po svátcích inzeruje míň firem a reklama bývá levnější. Lidé přitom řeší věci, které odkládali. Kdo má v lednu volno, ať ho nabídne.</p>
{tab(('Obor', 'Co lidé v lednu řeší', 'Co nabídnout'), [('Fitness, jóga', 'Chtějí začít, ale stydí se', 'První hodinu pro úplné začátečníky, s datem'), ('Účetní', 'Papíry za loňský rok', 'Seznam, co přinést, a volné termíny'), ('Restaurace', 'Klid po svátcích', 'Oběd pro dva ve všední den za jednu cenu'), ('Masáže a wellness', 'Dostali poukaz', 'Připomínku, ať si vyberou termín dřív, než bude plno'), ('Řemesla', 'Plánují jarní práce', 'Prohlídku a cenu teď, práci v březnu'), ('E-shop', 'Vrácené dárky a výměny', 'Snadnou výměnu a doplňky k tomu, co dostali')])}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('novyrok', 'cs', [('Výrobek na videu, otevírací doba v popisku', 'Čajovna v Kalifornii natočila horkou čokoládu s opečeným marshmallow a k tomu napsala, že je na Silvestra otevřeno od dvanácti do devíti.', [0]), ('Seznam místo hesla', 'Posilovna ukázala prázdný sál a do popisku dala návod, jak si vytvořit zvyk. Krok za krokem, bez slibů o nové postavě.', [1])])}
<h2>Texty ke zkopírování</h2>
{copylist(['31. prosince máme otevřeno do čtyř. Pak už jen chlebíčky.', 'Silvestr u nás: pět chodů, muzika a taxi na telefonu. 1 890 na osobu.', 'Dostali jste od nás poukaz? V lednu je klid a vyberete si termín.', 'Žádná předsevzetí. Jen začátečnická hodina ve čtvrtek v šest.', 'Vyměníme dárek i bez krabice. Babička se to nedozví.', 'V březnu bude plno. Teď máme čas přijít se podívat.', 'Ráno po Silvestru. Dva hrnky zmizely, jedny brýle přibyly.', 'Leden je u nás nejtišší měsíc. Kdo má rád klid, ať přijde.'], 'cs')}''',
     [('Kdy začít s reklamou na Silvestra?', 'V půlce listopadu. Příspěvky přidané šest až osm týdnů předem měly nejvíc zhlédnutí, na začátku ledna nejmíň.'),
      ('Mám na sítě dát PF?', 'Klidně, ale nečekejte od něj nic. Osobní přání stálým zákazníkům udělá víc.'),
      ('Je v lednu reklama levnější?', 'Obvykle ano, protože po Vánocích inzeruje míň firem. Je to dobrý měsíc na vyzkoušení nových videí.'),
      ('Co dělat v lednu, když nikdo nenakupuje?', 'Připomeňte se lidem s poukazem, domluvte jarní zakázky a natočte videa do zásoby.')],
     videos=['novorocni'], kind='seznam', label='Silvestr a leden', publish='2027-10-05', alt='en/new-year-marketing-ideas',
     short=['Přání a předsevzetí zapadnou, předsevzetí mají o 23 procent míň zhlédnutí.', 'Na Silvestra lákejte v listopadu a s cenou.', 'Mezi svátky je nejužitečnější otevírací doba.', 'V lednu bývá reklama levnější a lidé si vybírají poukazy.'],
     rel=['vanocni-reklama-na-facebooku', 'marketingovy-kalendar-2027', 'valentyn-na-instagramu'])

page('new-year-marketing-ideas',
     'New Year Marketing Ideas for Small Business 2028 | Reklo',
     'Resolutions and Happy New Year posts get fewer views. What 7,480 posts say about New Year\'s Eve, prices and timing, plus how to fill a quiet January.',
     'New Year marketing ideas for small businesses',
     'Between the holidays businesses post greetings, and in January resolutions. Both got lost in our data: resolution posts had 23 percent fewer views than other posts about the new year. New Year\'s Eve, a real price and a January without competition are worth your time instead.',
     f'''<h2>What to talk about</h2>
{slova('en', 7480, 5892, *NR)}
<p>Send your season's greetings to regulars by email or on paper, where they are welcome. On social media everyone posts one on the same day.</p>
<h2>When to post</h2>
{bars2([(b, v, f'± {c}', c) for a, b, v, c in KDY_NR], 'en')}
<p>Posts from November got the most views, because that is when people plan. So show New Year's Eve menus, stays and hair appointments then. After January 1 nobody wants to hear about them.</p>
<h2>New Year's Eve for places people visit</h2>
{ol(['<b>In mid-November</b> say what is happening and what it costs. A price helped more than anything else here.', '<b>In December</b> show how many spots are left. Tables, rooms, appointments.', '<b>On December 30 and 31</b> put your hours in stories. It is the question of the week.', '<b>On January 1</b> one video of the morning after is enough: a clean room, coffee, leftovers.'])}
<h2>January, when everyone else is quiet</h2>
<p>Fewer companies advertise after the holidays, so ads tend to cost less. Meanwhile, people deal with things they put off. If you have room in January, offer it.</p>
{tab(('Business', 'What people want in January', 'What to offer'), [('Gym, yoga', 'To start without feeling embarrassed', 'A first class for total beginners, with a date'), ('Accountant', 'Last year\'s paperwork', 'A list of what to bring and open slots'), ('Restaurant', 'Quiet after the holidays', 'Lunch for two on a weekday for one price'), ('Spa and massage', 'They got a gift card', 'A reminder to book before it fills up'), ('Contractor', 'Plans for spring', 'A visit and a quote now, the work in March'), ('Online store', 'Returns and exchanges', 'An easy exchange and extras for what they got')])}
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('novyrok', 'en', [('The product on video, the hours in the caption', 'A tea shop in California filmed a s\'more hot chocolate being made and wrote that it is open on New Year\'s Eve from noon to nine.', [0]), ('A list instead of a slogan', 'A gym showed its empty floor and put a habit checklist in the caption. Step by step, with no promise of a new body.', [1])])}
<h2>Captions to copy</h2>
{copylist(['We close at 4 on the 31st. After that it is just us and the leftovers.', 'New Year\'s Eve: five courses, live music, we call the cab. $95 a person.', 'Got one of our gift cards? January is quiet and you can pick your day.', 'No resolutions. Just a beginner class on Thursday at 6.', 'We take gifts back without the box. Grandma will never know.', 'March will be packed. We have time to come and look now.', 'The morning after. Two mugs missing, one pair of glasses gained.', 'January is our quietest month. If you like quiet, come in.'], 'en')}''',
     [('When should I advertise New Year\'s Eve?', 'From mid-November. Posts from six to eight weeks ahead got the most views and those from early January the fewest.'),
      ('What should I post on New Year\'s Day?', 'Something small and real from your place. Greetings got 12 percent fewer views than other posts about the holiday.'),
      ('Are ads cheaper in January?', 'Usually, because fewer companies advertise after Christmas. It is a good month to test new videos.'),
      ('How do I get customers in a slow January?', 'Remind people with gift cards, book spring work and offer quiet weekdays for one clear price.')],
     videos=[], kind='seznam', label='New Year 2028', publish='2027-10-26', lang='en', alt='silvestr-a-leden-na-instagramu',
     short=['Greetings and resolutions get lost, resolutions by 23 percent.', 'Promote New Year\'s Eve in November and name the price.', 'Between the holidays, opening hours are the most useful post.', 'Ads tend to be cheaper in January, and people use their gift cards.'],
     rel=['christmas-marketing-ideas', 'social-media-calendar-2027', 'gym-marketing-ideas'])

# ------------------------------------------------------------------ poukazy
page('darkove-poukazy',
     'Dárkové poukazy: jak je prodávat přes Instagram a web | Reklo',
     'Jak prodávat dárkové poukazy: částka, nebo zážitek, co na nich má být, kdy pustit reklamu, co natočit a jak je poslat e-mailem i na Štědrý den.',
     'Jak prodávat dárkové poukazy',
     'Poukaz jsou peníze teď a práce až v lednu. Příspěvek, který ho jen ukáže, ale nikoho nezajímá, v našich datech měly takové o desetinu míň zhlédnutí. Prodává ho to, co za něj člověk zažije. Tady je, jak poukaz postavit, natočit a prodávat až do Štědrého večera.',
     f'''<h2>Částka, nebo zážitek?</h2>
{tab(('', 'Poukaz na částku', 'Poukaz na zážitek'), [('Komu se hodí', 'Obchod, restaurace, salon s mnoha službami', 'Masáž, večeře, pobyt, kurz, jízda'), ('Proč ho lidé koupí', 'Nevědí, co vybrat', 'Je vidět, co dávají, a nevypadá to jako peníze v obálce'), ('Na co myslet', 'Tři hodnoty stačí, prostřední ať je ta, kterou chcete prodávat', 'Napište, co je v ceně a kolik času to zabere')])}
<p>Nejlíp fungují obě dohromady: tři zážitky a vedle nich částka pro ty, kdo si nejsou jistí.</p>
<h2>Co má na poukazu být</h2>
{ul(['Co přesně za něj člověk dostane, nebo hodnota v korunách.', 'Do kdy platí. Rok je běžný, kratší doba budí hádky.', 'Číslo, podle kterého poznáte, že je pravý a ještě nebyl použitý.', 'Jak se objednat: telefon, web, adresa.', 'Místo na jméno a pár slov od toho, kdo ho dává.', 'Jestli se dá použít na víckrát a co se zbytkem.'])}
<p>Zeptejte se účetní, jestli je váš poukaz jednoúčelový, nebo víceúčelový. Podle toho se pozná, jestli se DPH odvádí při prodeji, nebo až při použití.</p>
<h2>Kdy je prodávat</h2>
{tab(('Příležitost', 'Reklama od', 'Poslední den'), [('Vánoce', '15. listopadu', '24. prosince, když přijde e-mailem'), ('Valentýn', '25. ledna', '14. února'), ('Den matek', '20. dubna', 'druhá květnová neděle'), ('Den otců', '1. června', 'třetí červnová neděle'), ('Konec školy a svatby', 'polovina května', 'celé léto'), ('Narozeniny', 'pořád', 'nikdy')])}
<p>Na narozeniny se zapomíná. Přitom je má někdo každý den, a tak mějte malou reklamu na poukazy zapnutou celý rok.</p>
<h2>Co natočit</h2>
{reely([('Hodina, kterou dostane', 'Prst vypíná telefon', 'Co se během ní děje, bez mluvení', 'Poukaz v mobilu a cena'), ('„Už má všechno“', 'Plná skříň', 'Jedna věc, která se do ní nedá dát', 'Vaše místo a člověk, který si ho užívá'), ('Pět minut před večeří', 'Panika a prázdná taška', 'Objednávka na telefonu, e-mail pípne', 'Vytištěný poukaz v obálce'), ('Kdo ho loni dostal', 'Skutečný zákazník u vás', 'Od koho byl a co si vybral', 'Jak se dá objednat'), ('Co je uvnitř', 'Obálka na stole', 'Ruce ji otevřou, uvnitř je klíč, menu, ručník', 'Tři varianty a jejich ceny')], True)}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('poukaz', 'cs', [('Scénka, kterou si lidé posílají', 'Tetovací studio zachraňuje vyčerpanou mámu jako na pohotovosti. O poukazu je jen jedna věta v popisku. Video lidé přeposlali víc než 120 tisíckrát.', [0]), ('Jídlo místo papíru', 'Restaurace u jezera ukázala burger s cibulovými kroužky a v popisku poslala lidi pro poukazy.', [1])])}
<h2>Prodej přes web</h2>
{ol(['<b>Vlastní stránka jen pro poukazy.</b> Reklama vede na ni, ne na úvodní stranu.', '<b>Platba kartou a e-mail hned.</b> Kdo kupuje 24. prosince v devět večer, nebude čekat na převod.', '<b>Možnost vytisknout.</b> Hodně lidí chce mít co dát pod stromek.', '<b>Tři kroky.</b> Vybrat, napsat věnování, zaplatit. Registrace je krok navíc, na kterém lidé odejdou.', '<b>Připomínka před koncem platnosti.</b> Zákazník bude rád a vy ho uvidíte. Nevybraný poukaz je ztracený host.'])}
<h2>Jak na reklamu</h2>
<p>Poukaz kupuje někdo jiný než ten, kdo ho použije. Mluvte tedy k dětem, partnerům a kolegům. Okruh nastavte podle toho, odkud k vám lidé přijedou, a cíl na nákup. Vista Resort takhle před Vánoci prodává wellness poukazy, jednu z těch reklam máte níž.</p>
<!--videa-->''',
     [('Jak dlouho má dárkový poukaz platit?', 'Rok je v Česku běžný a zákazníci ho čekají. Kratší platnost napište velkým písmem, ať není zle.'),
      ('Je lepší sleva na poukaz, nebo něco navíc?', 'Něco navíc. Zlevněný dárek vypadá zlevněně. Káva, zákusek nebo hodina navíc potěší oba.'),
      ('Dá se poukaz prodat na poslední chvíli?', 'Ano, když přijde automaticky e-mailem. Napište to přímo do videa.'),
      ('Co když ho nikdo nevyužije?', 'Peníze vám zůstanou, zákazník ale ne. Měsíc před koncem platnosti mu napište.')],
     videos=['vouchery'], kind='navod', label='Dárkové poukazy', publish='2027-09-21', alt='en/gift-card-promotion-ideas',
     short=['Ukazujte, co člověk zažije, ne papír s mašlí.', 'Nabídněte tři zážitky a k nim jednu částku.', 'Poukaz do e-mailu prodáte i na Štědrý den večer.', 'Místo slevy přidejte něco navíc.'],
     rel=['vanocni-reklama-na-facebooku', 'den-matek-na-instagramu', 'reklamni-videa-pro-hotely'])

page('gift-card-promotion-ideas',
     'Gift Card Promotion Ideas for Small Business | Reklo',
     'Gift card promotion ideas that sell: an amount or an experience, what to put on the card, when to run ads, five video ideas and the five-year rule in the US.',
     'Gift card promotion ideas for small businesses',
     'A gift card is money now and work in January. But a post that only shows the card interests nobody: in our data those got a tenth fewer views. What sells it is the thing people will do with it. Here is how to build it, film it and sell it right up to Christmas Eve.',
     f'''<h2>An amount or an experience?</h2>
{tab(('', 'Card with an amount', 'Card for an experience'), [('Good for', 'Stores, restaurants, salons with many services', 'A massage, dinner, a stay, a class, a ride'), ('Why people buy it', 'They do not know what to pick', 'You can see what you are giving, and it does not look like cash'), ('Keep in mind', 'Three values are enough, and the middle one is what you want to sell', 'Say what is included and how long it takes')])}
<p>Both together work best: three experiences and an amount for people who are not sure.</p>
<h2>Promotions that do not cost you much</h2>
{ul(['<b>Something on top, not off.</b> A $10 bonus card with every $100 bought in December, valid from January. It fills your slow months.', '<b>A small gift for the buyer.</b> Coffee and cake while we wrap it.', '<b>A better envelope.</b> People give the envelope first. Make it one they want to hand over.', '<b>Company orders.</b> Ten cards for a team, one invoice. Call the offices around you in November.', '<b>Teachers in May, graduates in June.</b> Families chip in together, so offer round amounts.'])}
<h2>When to promote them</h2>
{tab(('Occasion', 'Ads from', 'Last day'), [('Christmas', 'November 15', 'December 24, if it arrives by email'), ('Valentine\'s Day', 'January 25', 'February 14'), ('Mother\'s Day', 'April 20', 'the second Sunday in May'), ('Teachers and graduation', 'May 1', 'mid-June'), ('Father\'s Day', 'June 1', 'the third Sunday in June'), ('Birthdays', 'always', 'never')])}
<p>Birthdays get forgotten, even though somebody has one every day. Keep a small gift card ad running all year.</p>
<h2>What to film</h2>
{reely([('The hour they get', 'A finger turns off a phone', 'What happens in that hour, no talking', 'The card on a screen and the price'), ('"She has everything"', 'A packed closet', 'The one thing that does not fit in it', 'Your place and someone enjoying it'), ('Five minutes to dinner', 'Panic and an empty gift bag', 'An order on the phone, the email arrives', 'A printed card in an envelope'), ('Who got one last year', 'A real customer at your place', 'Who gave it and what they picked', 'How to order'), ('What is inside', 'An envelope on a table', 'Hands open it: a key, a menu, a towel', 'Three options and their prices')], False)}
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('poukaz', 'en', [('A sketch people send to each other', 'A tattoo studio rescues an exhausted mom like an emergency room. The gift certificate is one sentence in the caption. People shared the video more than 120,000 times.', [0]), ('Food instead of paper', 'A lakeside restaurant showed a burger with onion rings and used the caption to send people for gift cards.', [1])])}
<h2>Selling them online</h2>
{ol(['<b>A page just for gift cards.</b> Ads lead there, not to your homepage.', '<b>Card payment and instant email.</b> Nobody waits at 9 PM on December 24.', '<b>A version to print.</b> Many people want something to put under the tree.', '<b>Three steps.</b> Choose, write a note, pay. An account is one step too many.', '<b>A reminder.</b> Write to people who have not used theirs. An unused card is a lost guest.'])}
<h2>The rules in the US</h2>
<p>A gift card that people buy cannot expire in less than five years, says the {A(KARTY, 'Consumer Financial Protection Bureau')}. Some states ban expiry dates altogether. Bonus cards you give away for free can have a shorter date, as long as it is printed on them. We are not lawyers, so check the rules in your state.</p>''',
     [('How do I promote gift cards on social media?', 'Show what people get for it: an hour, a dinner, a room. Say the price and that it arrives by email. The card itself can be the last second.'),
      ('How long must a gift card be valid?', 'In the US at least five years when it is sold. Free bonus cards can expire sooner if they say so.'),
      ('Should I discount gift cards?', 'Add something instead. A discounted gift looks discounted. A bonus card for January brings people back.'),
      ('Can I sell gift cards on the last day?', 'Yes, if they arrive by email automatically. Say it in the video.')],
     videos=[], kind='navod', label='Gift card promotions', publish='2027-10-12', lang='en', alt='darkove-poukazy',
     short=['Show the experience, not a card with a ribbon.', 'Offer three experiences and one amount.', 'A bonus card for January beats a discount.', 'In the US, cards you sell must last at least five years.'],
     rel=['christmas-marketing-ideas', 'mothers-day-marketing-ideas', 'massage-and-spa-marketing-ideas'])

# ------------------------------------------------------------------ kalendáře 2028 (den v týdnu si stránka počítá sama)
import datetime as _D
DN = {'cs': ['pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle'], 'en': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']}
MN = {'cs': ['Leden', 'Únor', 'Březen', 'Duben', 'Květen', 'Červen', 'Červenec', 'Srpen', 'Září', 'Říjen', 'Listopad', 'Prosinec'], 'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
# (měsíc, den nebo text, co, k čemu, 1 = velký den s připomínkami předem)
K28 = {'cs': [
    (1, 1, 'Nový rok', 'Otevírací doba a jedna věc, kterou letos uděláte jinak', 0), (1, 6, 'Tři králové', 'Konec svátečního provozu', 0), (1, 'celý měsíc', 'Levnější reklama', 'Po svátcích inzeruje míň firem, vyzkoušejte nová videa', 0),
    (2, 9, 'Den pizzy', 'Pro gastro', 0), (2, 14, 'Valentýn', 'Je v pondělí, večeře a pobyty proto prodávejte na víkend od 11. února', 1), (2, 29, 'Přestupný den', 'Přijde jednou za čtyři roky. Něco, co jindy neděláte', 0), (2, 'únor a březen', 'Jarní prázdniny', 'Termíny se liší podle okresů', 0),
    (3, 8, 'Mezinárodní den žen', 'Květinářství, salony, kavárny', 1), (3, 20, 'První jarní den', 'Zahrádky, kola, úklid, pneuservis', 0), (3, 26, 'Začátek letního času', 'O hodinu delší večery', 0), (3, 28, 'Den učitelů', 'Malé dárky a květiny', 0),
    (4, 14, 'Velký pátek', 'Začátek čtyř volných dní', 0), (4, 16, 'Velikonoční neděle', 'Točte v březnu, reklamu pusťte 27. března', 1), (4, 17, 'Velikonoční pondělí', 'Napište, jestli máte otevřeno', 0), (4, 22, 'Den Země', 'Oprava místo vyhození', 0), (4, 30, 'Pálení čarodějnic', 'Neděle a zítra volno, takže se bude slavit dlouho', 0),
    (5, 1, 'První máj', 'Páry, květiny, výlety', 0), (5, 8, 'Den vítězství', 'Druhý prodloužený víkend za sebou', 0), (5, 14, 'Den matek', 'Poukazy, květiny, snídaně. Reklama od 25. dubna', 1), (5, 'celý měsíc', 'Svatby a maturity', 'Účesy, líčení, květiny, focení', 0),
    (6, 1, 'Den dětí', 'Rodinné akce, kroužky', 0), (6, 9, 'Začátek mistrovství Evropy ve fotbale', 'Hraje se do 9. července. Hospody, donáška, velká obrazovka', 0), (6, 18, 'Den otců', 'Nářadí, zážitky, auto', 1), (6, 30, 'Vysvědčení', 'Zmrzlina za jedničky, začátek prázdnin', 0),
    (7, 5, 'Cyril a Metoděj', 'Středa, zítra taky volno', 0), (7, 6, 'Mistr Jan Hus', 'S volným pátkem je z toho pět dní', 0), (7, 14, 'Začátek olympiády v Los Angeles', 'Končí 30. července, soutěží se hlavně večer a v noci našeho času', 0), (7, 'první polovina', 'Zpátky do školy', 'Příspěvky z té doby měly nejvíc zhlédnutí', 0),
    (8, 26, 'Mezinárodní den psů', 'Fotka firemního psa', 0), (8, 'celý měsíc', 'Zápisy do kroužků', 'Den, hodina, věk a kolik je volných míst', 0),
    (9, 'začátek měsíce', 'Začátek školy', 'Nový režim, lidé hledají nové služby', 0), (9, 28, 'Den české státnosti', 'Čtvrtek, vinobraní a hory', 0),
    (10, 1, 'Mezinárodní den kávy', 'Kavárny a pekárny', 0), (10, 28, 'Vznik Československa', 'Je v sobotu, volno navíc nebude', 0), (10, 29, 'Konec letního času', 'Brzy tma: světla, gumy, teplá místa', 0), (10, 31, 'Halloween', 'Dýně, děti, tematické menu. Příspěvky už od srpna', 0),
    (11, 2, 'Dušičky', 'Květinářství. Žádné vtipy', 0), (11, 11, 'Svatý Martin', 'Husa a víno v sobotu, rezervace od začátku října', 0), (11, 17, 'Den boje za svobodu', 'Pátek, prodloužený víkend', 0), (11, 24, 'Black Friday', 'Jen když máte co nabídnout', 1),
    (12, 3, 'První adventní neděle', 'Trhy a věnce. Poukazy už mají být dva týdny v prodeji', 0), (12, 5, 'Mikuláš', 'Rodiny s dětmi', 0), (12, 18, 'Poslední objednávky', 'Přesné datum si ověřte u dopravce', 0), (12, 24, 'Štědrý den', 'Je v neděli. Elektronický poukaz se dá prodat až do večera', 1), (12, 31, 'Silvestr', 'Provozní doba a poděkování', 0)],
 'en': [
    (1, 1, 'New Year’s Day', 'Your hours and one thing you will do differently', 0), (1, 17, 'Martin Luther King Jr. Day', 'Opening hours, a day of service', 0), (1, 26, 'Lunar New Year', 'Restaurants, bakeries, gift shops', 0), (1, 'all month', 'Cheaper ads', 'Fewer companies advertise after the holidays, so test new videos', 0),
    (2, 9, 'National Pizza Day', 'Restaurants', 0), (2, 13, 'Super Bowl LXII', 'Wings, trays and drinks to go. Write "the big game" in ads, the name is a trademark', 0), (2, 14, 'Valentine’s Day', 'A Monday, so sell dinners for the weekend before', 1), (2, 21, 'Presidents’ Day', 'A long weekend, short trips', 0), (2, 29, 'Leap Day', 'Once in four years. Do something you never do', 0),
    (3, 8, 'International Women’s Day', 'Florists, salons, cafes', 0), (3, 12, 'Daylight saving time starts', 'Longer evenings, patios', 0), (3, 17, 'St. Patrick’s Day', 'On a Friday this time. Bars and restaurants', 0), (3, 19, 'First day of spring', 'Patios, bikes, cleaning, tires', 0),
    (4, 1, 'April Fools’ Day', 'Only if you have a really good idea', 0), (4, 10, 'Passover begins at sundown', 'Bakeries, groceries, catering', 0), (4, 16, 'Easter', 'Film in March, start ads on March 27', 1), (4, 18, 'Tax Day', 'The 15th is a Saturday and Monday is a holiday in Washington, so it moves to Tuesday', 0), (4, 22, 'Earth Day', 'Repair instead of replace', 0),
    (5, 5, 'Cinco de Mayo', 'On a Friday. Restaurants and bars', 0), (5, 8, 'Teacher Appreciation Week', 'Small gifts and gift cards, families pay together. Until the 12th', 0), (5, 14, 'Mother’s Day', 'Gift cards, flowers, brunch. Ads from April 25', 1), (5, 29, 'Memorial Day', 'The start of summer', 0), (5, 'all month', 'Weddings and graduations', 'Hair, makeup, flowers, photos', 0),
    (6, 18, 'Father’s Day', 'Tools, experiences, cars', 1), (6, 19, 'Juneteenth', 'A Monday, right after Father’s Day. Say whether you are open', 0), (6, 'early June', 'School is out', 'Camps, family trips, ice cream', 0),
    (7, 4, 'Independence Day', 'A Tuesday, so many people take Monday off', 0), (7, 14, 'The Olympics open in Los Angeles', 'Until July 30. Bars, delivery, anything in Southern California', 0), (7, 'all month', 'Back to school', 'Posts from late June and early July did best in our data', 0),
    (8, 26, 'International Dog Day', 'A photo of the shop dog', 0), (8, 'from mid-August', 'Halloween', 'Posts from now until early October do best', 0),
    (9, 4, 'Labor Day', 'The last summer weekend', 0), (9, 'all month', 'New routines', 'Gyms, courses, planners', 0),
    (10, 1, 'International Coffee Day', 'Cafes and bakeries', 0), (10, 9, 'Columbus Day and Indigenous Peoples’ Day', 'A long weekend, fall trips', 0), (10, 17, 'Diwali', 'Restaurants, sweets, jewelry', 0), (10, 31, 'Halloween', 'Costumes, kids, a themed menu', 1),
    (11, 5, 'Daylight saving time ends', 'Dark evenings: lighting, tires, cozy places', 0), (11, 7, 'Election Day', 'Campaigns buy a lot of ads before it. Plan your big push for another week', 0), (11, 11, 'Veterans Day', 'Observed on Friday, November 10. A thank you, not a sale', 0), (11, 23, 'Thanksgiving', 'Pre-orders from late October', 1), (11, 24, 'Black Friday', 'Skip it unless your offer is strong', 1), (11, 25, 'Small Business Saturday', 'Your day. Show the people behind the counter', 0), (11, 27, 'Cyber Monday', 'Online stores', 0),
    (12, 12, 'Hanukkah begins at sundown', 'It runs until December 20', 0), (12, 18, 'Last orders', 'Check the exact date with your carrier', 0), (12, 25, 'Christmas Day', 'A Monday. A digital gift card sells right up to Sunday night', 1), (12, 31, 'New Year’s Eve', 'Opening hours and a thank you', 0)]}


def _datum(l, m, d):
    x = _D.date(2028, m, d)
    return f'{d}. {m}. {DN[l][x.weekday()]}' if l == 'cs' else f'{DN[l][x.weekday()]}, {MN[l][m - 1][:3]} {d}'


def rok28(l):
    """Měsíce pod sebou: vlevo den, vpravo co a k čemu. Na telefonu poloviční výška proti tabulce."""
    o = []
    for m in range(1, 13):
        r = [(_datum(l, m, d) if isinstance(d, int) else d, n, t) for a, d, n, t, v in K28[l] if a == m]
        o.append(f'<h3>{MN[l][m - 1]} 2028</h3><div class="mk">' + ''.join(f'<div><span>{a}</span><div><b>{n}</b><i>{t}</i></div></div>' for a, n, t in r) + '</div>')
    return ''.join(o)


def soubor28(l):
    return nastroj('kalendar', l, {'rok': 2028, 'r': [[f'2028-{m:02d}-{d:02d}', n, t] + ([1] if v else []) for m, d, n, t, v in K28[l] if isinstance(d, int)]})


page('marketingovy-kalendar-2028',
     'Marketingový kalendář 2028 ke stažení: svátky a volné dny | Reklo',
     'Marketingový kalendář 2028 zdarma do telefonu i do tabulky. Svátky s dnem v týdnu, prodloužené víkendy a kdy podle dat začít s příspěvky a s reklamou.',
     'Marketingový kalendář 2028',
     'Valentýn bude v roce 2028 v pondělí, Velikonoce až v půlce dubna a v květnu přijdou dva prodloužené víkendy hned po sobě. Tady je celý rok pohromadě. Jedním klepnutím si ho stáhnete do telefonu a ten vám největší dny připomene šest a tři týdny předem.',
     f'''{soubor28('cs')}
<h2>Co bude v roce 2028 jinak</h2>
{ul(['<b>Valentýn je v pondělí.</b> Večeře, pobyty a masáže proto prodávejte na víkend od 11. do 13. února.', '<b>Velikonoce jsou až 16. dubna.</b> Je to skoro o tři týdny později než v roce 2027, máte víc času i lepší počasí.', '<b>Květen je nabitý.</b> Dva volné pondělky po sobě a hned další neděli Den matek.', '<b>28. října vychází na sobotu.</b> Volný den navíc nebude. Zato 17. listopad je v pátek.', '<b>V létě se hraje.</b> Mistrovství Evropy ve fotbale od 9. června do 9. července, olympiáda v Los Angeles od 14. do 30. července. Slovo olympiáda ani pět kruhů do reklamy nedávejte, v Česku je chrání zvláštní zákon.'])}
<h2>Prodloužené víkendy 2028</h2>
{tab(('Kdy', 'Volno', 'Komu se hodí'), [('14. až 17. dubna', 'čtyři dny, Velikonoce', 'Pobyty, restaurace, zahradnictví'), ('29. dubna až 1. května', 'tři dny', 'Výlety, kavárny, čarodějnice'), ('6. až 8. května', 'tři dny', 'Hotely, půjčovny kol, zahrada'), ('5. až 9. července', 'pět dní, když si vezmete pátek', 'Dovolené a opravy, na které jindy není čas'), ('28. září až 1. října', 'čtyři dny s volným pátkem', 'Vinobraní, hory, wellness'), ('17. až 19. listopadu', 'tři dny', 'Wellness a první vánoční poukazy'), ('23. až 26. prosince', 'čtyři dny', 'Napište, kdy máte zavřeno')])}
<h2>Kdy začít s příspěvky a kdy s reklamou</h2>
<p>Běžné příspěvky potřebují náskok, protože blízko svátku jich je na síti moc. Reklamu si platíte, tu pusťte tehdy, když lidé kupují. Náskok bereme z toho, co ukázalo přes sto tisíc příspěvků ke svátkům.</p>
{tab(('Svátek', 'Příspěvky', 'Reklama', 'Co říkají data'), [('Valentýn', 'od Vánoc do 17. ledna', 'od 24. ledna', 'V samotný den o pětinu míň zhlédnutí'), ('Velikonoce', 'od začátku dubna', 'od 27. března', 'Žádná doba není lepší, rozhoduje nákup'), ('Den matek', 'od začátku dubna', 'od 25. dubna', 'Na době skoro nezáleží, v samotný den už je pozdě'), ('Zpátky do školy', 'první polovina července', 'od poloviny srpna', 'Poslední dva týdny o 14 procent míň'), ('Halloween', 'od poloviny srpna do začátku října', 'od 9. října', 'V srpnu a září o 21 až 42 procent víc'), ('Black Friday', 'kdykoli v listopadu', 'od 20. listopadu', 'Po pátku zájem hned padá'), ('Vánoce', 'od října do poloviny listopadu', 'od 13. listopadu', 'V říjnu o 66 procent víc'), ('Silvestr', '6. až 19. listopadu', 'od poloviny listopadu', 'V prvním týdnu ledna o 16 procent míň')])}
<p>Odkud čísla jsou, popisuje studie o tom, <a href="/kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky/">kdy začít s příspěvky ke svátkům</a>.</p>
<h2>Rok 2028 měsíc po měsíci</h2>
{rok28('cs')}
<h2>Vyberte si šest dní</h2>
<p>Víc jich malá firma dobře nezvládne a ani nemusí. Projděte loňské tržby, najděte šest nejsilnějších týdnů a k nim přiřaďte nejbližší svátek nebo volno. Zbytek roku vyplní běžné příspěvky, na ty vám udělá rozvrh <a href="/obsahovy-plan-na-socialni-site/">obsahový plán</a>.</p>''',
     [('Kdy jsou Velikonoce 2028?', 'Velký pátek je 14. dubna, Velikonoční neděle 16. dubna a pondělí 17. dubna.'),
      ('Kdy je Den matek 2028?', 'V neděli 14. května, týden po druhém květnovém prodlouženém víkendu.'),
      ('Kdy je Black Friday 2028?', 'V pátek 24. listopadu 2028.'),
      ('Jak si kalendář dostanu do telefonu?', 'Klepněte na Stáhnout do telefonu a otevřete stažený soubor. iPhone i Android nabídnou přidání do kalendáře. Do tabulky ho dostanete druhým tlačítkem.'),
      ('Můžu si kalendář upravit?', 'Ano. Zkopírujte ho do Excelu nebo do Tabulek Google a smažte, co k vám nepatří.')],
     videos=[], kind='seznam', label='Marketingový kalendář 2028', publish='2027-09-07', alt='en/social-media-calendar-2028',
     short=['Celý rok si stáhnete do telefonu i s připomínkami šest a tři týdny předem.', 'Valentýn je v pondělí, Velikonoce 16. dubna, Den matek 14. května, Black Friday 24. listopadu.', 'Prodloužených víkendů vychází pět a u dalších dvou stačí vzít si volný pátek.', 'Vyberte si šest dní, které k vám patří, a zbytek vynechte.'],
     rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'obsahovy-plan-na-socialni-site', 'marketingovy-kalendar-2027'])

page('social-media-calendar-2028',
     'Social Media Calendar 2028: Holidays You Can Download | Reklo',
     'A free 2028 social media calendar for small businesses. Download US holidays to your phone or spreadsheet, with the dates to start posting and advertising.',
     'Social media calendar 2028',
     'In 2028 Valentine\'s Day is a Monday, Easter lands in mid-April and the summer brings the Olympics to Los Angeles. This is the whole year in one place. Download it to your phone and it reminds you of the biggest dates six and three weeks ahead.',
     f'''{soubor28('en')}
<h2>What is different in 2028</h2>
{ul(['<b>Valentine\'s Day is a Monday,</b> one day after the Super Bowl. Sell dinners and stays for Friday and Saturday.', '<b>Easter is on April 16,</b> almost three weeks later than in 2027. More time to prepare and better weather.', '<b>Tax Day moves to April 18.</b> The 15th is a Saturday and Monday is a holiday in Washington, D.C.', '<b>St. Patrick\'s Day and Cinco de Mayo are Fridays.</b> Restaurants and bars, book your staff early.', '<b>July 4 is a Tuesday.</b> Many people will take four days off.', '<b>The Olympics run from July 14 to 30.</b> Keep the name and the rings out of your ads, US law protects them.', '<b>It is an election year.</b> Campaigns flood the feeds before November 7.'])}
<h2>When to post and when to advertise</h2>
<p>Regular posts need a head start because feeds fill up close to a holiday. Ads are paid, so run them when people buy. The head starts below come from more than 100,000 holiday posts.</p>
{tab(('Holiday', 'Posts', 'Ads', 'What the data says'), [('Valentine\'s Day', 'December 26 to January 17', 'from January 24', 'A fifth fewer views on the day itself'), ('Easter', 'from early April', 'from March 27', 'No date is better, follow the shopping'), ('Mother\'s Day', 'from early April', 'from April 25', 'Timing hardly matters, but the day itself is too late'), ('Back to school', 'late June and early July', 'from late July', '14 percent fewer views in the last two weeks'), ('Halloween', 'mid-August to early October', 'from October 9', '21 to 42 percent more views in August and September'), ('Thanksgiving', 'October 26 to November 8', 'from November 6', 'Over 50 percent more views two to four weeks ahead'), ('Black Friday', 'any time in November', 'from November 20', 'Interest drops right after Friday'), ('Christmas', 'October to mid-November', 'from November 13', '66 percent more views in October'), ('New Year\'s Eve', 'November 6 to 19', 'from mid-November', '16 percent fewer views in the first week of January')])}
<p>The method is in our study on <a href="/en/when-to-start-posting-christmas-content/">when to start posting holiday content</a>.</p>
<h2>2028 month by month</h2>
{rok28('en')}
<h2>Pick six dates</h2>
<p>A small business cannot do more of them well, and it does not have to. Find the six strongest weeks in last year\'s sales and match each one with the nearest holiday or long weekend. Regular posts fill the rest of the year, and our <a href="/en/social-media-content-plan/">content plan</a> gives you a schedule for those.</p>''',
     [('When is Easter 2028?', 'Easter Sunday is April 16, 2028, and Good Friday is April 14.'),
      ('When is Mother\'s Day 2028?', 'Sunday, May 14, 2028. Father\'s Day is June 18.'),
      ('When are Thanksgiving and Black Friday 2028?', 'Thanksgiving is November 23 and Black Friday November 24. Small Business Saturday follows on the 25th.'),
      ('How do I get the calendar on my phone?', 'Tap Download to my phone and open the file. iPhone and Android will offer to add the dates. The other button copies them for a spreadsheet.')],
     videos=[], kind='seznam', label='Social media calendar 2028', publish='2027-09-14', lang='en', alt='marketingovy-kalendar-2028',
     short=['Download the whole year with reminders six and three weeks ahead.', 'Easter is April 16, Mother\'s Day May 14, Thanksgiving November 23.', 'Valentine\'s Day is a Monday and July 4 a Tuesday.', 'Pick six dates that fit you and skip the rest.'],
     rel=['when-to-start-posting-christmas-content', 'social-media-content-plan', 'social-media-calendar-2027'])
