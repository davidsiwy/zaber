"""Valentýn a Vánoce: nápady, skutečné příspěvky firem, popisky a reklama. Čísla o načasování jsou ze studie (data/svatky.json)."""
from kusy import copylist, examples
from napady import reely
from pages import page, ul

U, PUB = '2026-12-26', '2026-12-23'


def tab(head, rows):
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'


def hity(g, l, bloky):
    return ''.join(f'<h3>{h}</h3><p>{p}</p>{examples(g, ix, l)}' for h, p, ix in bloky)


# ------------------------------------------------------------------ Valentýn
page('valentyn-na-instagramu',
     'Valentýn 2027: nápady na příspěvky a reklamu pro firmy | Reklo',
     'Valentýn 2027 je v neděli. Nápady na videa podle oboru, popisky ke zkopírování, co se rozjelo jiným firmám, kdy začít a jak prodat vouchery a stoly.',
     'Valentýn 2027: nápady pro malé firmy',
     'V roce 2027 vychází čtrnáctý únor na neděli, slavit se tedy bude od pátku. Příspěvky ale začněte přidávat hned po Vánocích. V našich datech mají valentýnské nejvíc zhlédnutí šest až osm týdnů předem a v samotný den zapadnou.',
     f'''<h2>Kdy co udělat</h2>
{tab(('Kdy', 'Co', 'Proč zrovna tehdy'), [('do 17. ledna', 'První videa, tipy na dárek, příprava', 'Valentýnské příspěvky mají v téhle době o 23 až 60 procent víc zhlédnutí než běžné'), ('od 25. ledna', 'Reklama na vouchery, pobyty a stoly', 'Lidé začínají vybírat a vy ještě stihnete vyměnit video, které nefunguje'), ('8. až 12. února', 'Připomínka, dokdy se dá objednat', 'Napište přesný den a hodinu, ne „co nejdřív“'), ('13. a 14. února', 'Příběhy s volnými místy, voucher do e-mailu', 'Běžný příspěvek má v ten den o pětinu méně zhlédnutí')])}
<p>Odkud ta čísla jsou, najdete ve studii o tom, <a href="/kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky/">kdy začít s příspěvky ke svátkům</a>.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>Tohle jsou skutečné příspěvky místních firem. Číslo říká, kolikrát víc zhlédnutí měly, než je u nich obvyklé.</p>
{hity('valentyn', 'cs', [('Dárek, který nikdo nečekal', 'Prodejce aut podá do kamery klíče a k tomu titulek „Co koupit příteli na Valentýna“. Kvůli tomu si auto nikdo nekoupí, ale poslat to někomu dál je lákavé.', [0, 1]), ('Jedna věc jen na ten týden', 'Kukuřičné placky ve tvaru srdce, koktejl s plátkem cheesecaku, pečené žebro, které se vrátilo na lístek.', [2, 3, 8]), ('Zvíře, které taky někoho hledá', 'Houser ze zahradnictví shání novou partnerku. U okénka pizzerie čekají psi na pamlsek. Muzeum nabízí k symbolické adopci pulce ropuchy.', [4, 5, 6]), ('Jak to vzniká', 'Valentýnské karty mizely rychle, a tak je muzeum dotisklo na starém lisu. Přes minutu jen ruce a stroj.', [7])])}
<h2>Videa podle oboru</h2>
{reely([('Restaurace: komu zbývá stůl', 'Kniha rezervací a prst na neděli', 'Kolik stolů je volných v pátek, v sobotu a v neděli v poledne', 'Telefon a otázka na alergie'), ('Cukrárna: co si lidé nechávají napsat', 'Prázdný dort a cukrářský sáček', 'Tři skutečné nápisy, beze jmen', 'Dokdy se dá objednat'), ('Květinářství: za pět set a za dva tisíce', 'Dvě kytice vedle sebe', 'Čím se liší, stonek po stonku', 'Kterou by si vybrala květinářka'), ('Masáže a salony: „Řekl, že nic nechce“', 'Titulek a zavřené dveře', 'Jak vypadá hodina, kterou dostane', 'Voucher v telefonu'), ('Hotel: jedna noc bez dětí', 'Klíč na pultu a tichá chodba', 'Pokoj, večeře, snídaně do jedenácti', 'Volné noci kolem Valentýna'), ('Šperky: jak zjistit velikost prstenu', 'Prsten položený na papíře', 'Obkreslit, změřit, porovnat s tabulkou', 'Co když se netrefíte'), ('Fitness: trénink pro dva', 'Jedna guma, čtyři ruce', 'Tři cviky, které sami neuděláte', 'Den a hodina, druhý zdarma'), ('Obchod: dárek do tří set', 'Tři věci na pultu', 'Pro koho se která hodí', 'Zabalená taška')], True)}
<h2>Popisky ke zkopírování</h2>
<p>Čísla a dny přepište podle sebe.</p>
{copylist(['Na neděli 14. února zbývají tři stoly. V sobotu je jich šest.', 'Objednávky dortů na Valentýna bereme do středy 10. února.', 'Voucher přijde e-mailem hned a platí rok.', 'Růže máme, ale tulipány letos vypadají líp.', 'Prsten vyměníme, když nesedí. Počítáme s tím.', 'Masáž pro dva v jedné místnosti. Poslední volná hodina je v sobotu v pět.', 'Kuchyně jede do desíti, stihnete to i po kině.', 'Není to romantické. Je to teplé, měkké a má to kapsy.'], 'cs')}
<h2>Co dát do reklamy</h2>
<p>Dárek kupuje někdo jiný než ten, kdo ho dostane. Mluvte k tomu, kdo vybírá: co to je, kolik to stojí, kdy to přijde a co když se netrefí. Cílem kampaně ať je nákup nebo zpráva, ne zhlédnutí.</p>
{ul(['<b>Voucher.</b> Ukažte, co za něj člověk zažije, a napište, že přijde e-mailem. Dá se prodávat do poslední chvíle.', '<b>Stůl nebo pobyt.</b> Cena za dva a konkrétní dny. Kdo klikne, má hned vidět volné termíny.', '<b>Zboží.</b> Datum poslední objednávky patří přímo do videa, ne jen na web.', '<b>Pozor na oslovení.</b> Věty jako „Jste sama?“ Meta zamítá, protože naznačují, že o čtenáři něco víte.'])}
<h2>Když se k vám Valentýn nehodí</h2>
<p>Účetní ani instalatér nemusí přidávat nic. Jeden poctivý příspěvek o práci udělá víc než srdíčko přes logo.</p>''',
     [('Kdy je Valentýn 2027?', 'V neděli 14. února 2027.'),
      ('Kdy začít s valentýnskou reklamou?', 'Kolem 25. ledna, tedy zhruba tři týdny předem. Běžné příspěvky přidávejte dřív, nejlépe do poloviny ledna.'),
      ('Co nabídnout lidem, kteří nikoho nemají?', 'Dárek pro kamarádku, večer pro partu, masáž jen pro sebe. V reklamě ale nepište, že jsou sami, neprošla by.'),
      ('Vyplatí se na Valentýna sleva?', 'Spíš ne. Kdo kupuje dárek, bojí se hlavně, že se netrefí. Radši přidejte něco navíc: balení, přání nebo výměnu.')],
     videos=[], kind='seznam', label='Valentýn 2027', updated=U, published=PUB, alt='en/valentines-day-marketing-ideas',
     short=['Valentýn 2027 je v neděli 14. února.', 'Příspěvky přidávejte do poloviny ledna, reklamu spusťte kolem 25. ledna.', 'Nejvíc se rozjely nečekané dárky, jedna věc jen na ten týden a zvířata.', 'V reklamě mluvte k tomu, kdo dárek kupuje.'],
     rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'marketingovy-kalendar-2027', 'napady-na-prispevky-na-instagram'])

page('valentines-day-marketing-ideas',
     "Valentine's Day Marketing Ideas for Small Business 2027 | Reklo",
     "Valentine's Day 2027 is also Super Bowl Sunday. How to plan around it, video ideas by industry, captions to copy, when to start and what to advertise.",
     "Valentine's Day marketing ideas for small businesses",
     "In 2027, February 14 is a Sunday, and it is Super Bowl Sunday too. Most couples will go out on Friday or Saturday, and on Sunday evening the game takes over. Plan your offer around that and start posting right after Christmas. In our data, Valentine's posts get the most views six to eight weeks ahead and get lost on the day itself.",
     f'''<h2>Valentine's Day and the Super Bowl on one Sunday</h2>
<p>Super Bowl LXI kicks off on Sunday evening, February 14, and Monday is Presidents' Day. That changes what sells on which day:</p>
{tab(('Day', 'What people want', 'What to offer'), [('Friday, February 12', 'Dinner for two after work', 'A set menu with a fixed price, flowers for pickup until seven'), ('Saturday, February 13', 'The main Valentine evening', 'Two seatings, a couples massage, a one-night stay'), ('Sunday, February 14, daytime', 'Brunch, flowers, a quiet afternoon', 'Brunch for two, last-minute gift cards, spa hours that end by four'), ('Sunday evening', 'The game', 'Wings and party trays to go, heart-shaped pizza at halftime, or simply close early'), ("Monday, Presidents' Day", 'A slow morning off', 'A third night at half price, late checkout')])}
<p>Say "the big game" in your ads. The name Super Bowl is a trademark, and the NFL does not let businesses use it to advertise.</p>
<h2>What to do and when</h2>
{tab(('When', 'What', 'Why then'), [('until January 17', 'First videos, gift ideas, preparations', "At this time Valentine's posts get 23 to 60 percent more views than usual"), ('from January 25', 'Ads for gift cards, stays and Friday and Saturday tables', 'People start choosing, and you still have time to replace a video that does not work'), ('February 8 to 11', 'A reminder of the order deadline', 'Give the exact day and hour, not "as soon as possible"'), ('February 12 to 14', 'Stories with open tables, gift cards by email', 'An ordinary post gets about 20 percent fewer views on the day')])}
<p>The numbers come from our study on <a href="/en/when-to-start-posting-christmas-content/">when to start posting for holidays</a>.</p>
<h2>What took off for other businesses</h2>
<p>These are real posts by local businesses. The number shows how many times more views they got than usual.</p>
{hity('valentyn', 'en', [('A gift nobody expected', 'A car dealer hands the camera a key with the title "Things to buy your boyfriend for Valentine\'s Day". Nobody buys a car because of that, but it is hard not to send it to someone.', [0, 1]), ('One thing for that week only', 'Heart-shaped gorditas, a shake with a slice of cheesecake on top, prime rib back on the menu.', [2, 3, 8]), ('An animal looking for love', 'A gander at a garden store needs a new partner. Dogs wait for a treat at a pizzeria window. A museum offers toad tadpoles for symbolic adoption.', [4, 5, 6]), ('How it is made', 'Valentine\'s cards were selling fast, so a museum printed more on an old press. Over a minute of nothing but hands and a machine.', [7])])}
<h2>Videos by industry</h2>
{reely([('Restaurant: dinner before the game', 'The reservation book and a finger on Saturday', 'How many tables are open on Friday, Saturday and for Sunday brunch', 'The phone number'), ('Bakery: what people want written', 'A blank cake and a piping bag', 'Three real messages, no names', 'The order deadline'), ('Florist: $30 and $90', 'Two bouquets side by side', 'What the difference is, stem by stem', 'The one the florist would pick'), ('Massage and salons: "He said he wants nothing"', 'The title and a closed door', 'What the hour he gets looks like', 'The gift card on a phone'), ('Hotel: one night without the kids', 'A key on the desk and a quiet hallway', 'The room, dinner, breakfast until eleven', 'Open nights and whether the bar shows the game'), ('Jewelry: how to find out a ring size', 'A ring on a sheet of paper', 'Trace it, measure it, check the chart', 'What if it does not fit'), ('Gym: a workout for two', 'One band, four hands', 'Three moves you cannot do alone', 'The day and hour, and that your partner gets in free'), ('Store: a gift under $15', 'Three things on the counter', 'Who each one is for', 'A wrapped bag')], False)}
<h2>Captions to copy</h2>
<p>Change the numbers and days to match yours.</p>
{copylist(['Three tables left for Saturday, February 13. Sunday brunch is wide open.', 'We close at five on Sunday. You know why.', "We take Valentine's cake orders until Wednesday, February 10.", 'The gift card arrives by email right away and does not expire.', 'We have roses, but the tulips look better this year.', 'If the ring does not fit, we exchange it. We plan for it.', 'A massage for two in one room. The last open hour is Saturday at five.', 'The kitchen is open until ten, so you can make it after the movie.', 'It is not romantic. It is warm, soft and has pockets.'], 'en')}
<h2>What to put in an ad</h2>
<p>The person who buys the gift is not the one who gets it. Talk to the one who chooses: what it is, what it costs, when it arrives and what happens if it is the wrong one. Set the campaign to sales or messages, not views.</p>
{ul(['<b>A gift card.</b> Show what the person will experience and say that it comes by email. You can sell it until the last minute.', '<b>A table or a stay.</b> The price for two and specific days. People who click should see open dates right away.', '<b>Products.</b> Put the order deadline in the video itself, not just on your website.', '<b>Mind the wording.</b> Meta can reject lines like “Are you single?” because they suggest you know something about the reader.'])}
<h2>If Valentine's Day is not for you</h2>
<p>An accountant or a plumber does not have to post anything. One honest post about work does more than a heart over the logo.</p>''',
     [("What day is Valentine's Day 2027?", "Sunday, February 14, 2027. It is also Super Bowl Sunday, and the next day is Presidents' Day."),
      ('What can a restaurant do when the Super Bowl is on Valentine\'s Day?', 'Move the romantic dinners to Friday and Saturday, offer a brunch for two on Sunday and sell trays to go for the evening. In ads, write "the big game" instead of the trademarked name.'),
      ("When should I start Valentine's Day marketing?", 'Post from right after Christmas to mid-January, when views are highest, and start ads around January 25, about three weeks ahead.'),
      ('What can I offer people who are single?', 'A gift for a friend, a night for a group, a massage just for themselves. Don’t mention in the ad that they are single, because Meta may reject lines that sound too personal.'),
      ("Should I run a Valentine's Day discount?", 'Probably not. Someone buying a gift is mostly afraid of getting it wrong. Add something instead: wrapping, a card or an easy exchange.')],
     videos=[], kind='seznam', label="Valentine's Day 2027", updated=U, published=PUB, lang='en', alt='valentyn-na-instagramu',
     short=["Valentine's Day 2027 is Super Bowl Sunday, so plan dinners for Friday and Saturday.", 'Post until mid-January and start ads around January 25.', 'What took off: unexpected gifts, one thing for that week only and animals.', 'In ads, talk to the person who buys the gift.'],
     rel=['when-to-start-posting-christmas-content', 'social-media-calendar-2027', 'instagram-post-ideas-for-business'])

# ------------------------------------------------------------------ Vánoce
page('vanocni-reklama-na-facebooku',
     'Vánoční reklama na Facebooku a Instagramu: kdy a co | Reklo',
     'Vánoční reklama pro malou firmu: kdy ji spustit, co natočit, jak prodat vouchery a dárky a co se rozjelo jiným. S plánem od října do Štědrého dne.',
     'Vánoční reklama na Facebooku a Instagramu',
     'Před Vánoci inzerují všichni a pozornost je dražší než jindy. Vyhrává ten, kdo má videa hotová v říjnu, začátkem listopadu zjistí, které z nich prodává, a od poloviny měsíce jen přidává rozpočet.',
     f'''<h2>Plán od října do Štědrého dne</h2>
{tab(('Kdy', 'Co udělat', 'Na co myslet'), [('říjen', 'Natočte tři až pět videí a začněte s běžnými vánočními příspěvky', 'Vánoční příspěvky z října mají o 66 procent víc zhlédnutí než běžné'), ('první polovina listopadu', 'Pusťte všechna videa v jedné kampani s malým rozpočtem', 'Za dva týdny uvidíte, které prodává'), ('polovina listopadu až 10. prosince', 'Nejlepšímu přidejte rozpočet, slabá vypněte a další dvě mějte připravená', 'Kolem Black Friday bývá reklama nejdražší, bez silné nabídky ten týden přečkejte'), ('do posledního dne doručení', 'Datum poslední objednávky do videa i do textu', 'Přesný den si ověřte u dopravce'), ('potom až do 24. prosince', 'Už jen vouchery, které přijdou e-mailem', 'Mluvte k těm, kdo dárek ještě nemají')])}
<p>Proč začínat s příspěvky tak brzy, ukazuje naše <a href="/kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky/">studie na 98 tisících příspěvcích</a>. V posledním týdnu před svátky mají vánoční příspěvky naopak o 17 procent méně zhlédnutí než obvykle, proto v prosinci spoléhejte na placenou reklamu.</p>
<h2>Co se rozjelo jiným firmám</h2>
<p>Skutečné vánoční příspěvky místních firem. Číslo říká, kolikrát víc zhlédnutí měly, než je u nich obvyklé.</p>
{hity('vanoce', 'cs', [('Místo, kam se dá přijet', 'Tunel ze světýlek a potemnělá jídelna s krbem a ozdobami. Obojí je hned tip na výlet.', [1, 3]), ('Sezónní jídlo', 'Zelené palačinky a oznámení, že jsou zase zpátky.', [2]), ('Co se děje po Vánocích', 'Zahradník v lednu vyhazuje neprodané vánoční hvězdy. Popisek říká jen to, že ztráty je někdy potřeba odepsat.', [4])])}
<h2>Co natočit</h2>
{reely([('Dokdy to stihnete', 'Kalendář a prst na datu', 'Co se do té doby musí stát: výroba, balení, cesta', 'Den poslední objednávky'), ('Dárek pro člověka, který všechno má', 'Titulek a prázdná krabice', 'Co do ní dáte a proč', 'Zabalená, s cenou'), ('Stá krabice dneska', 'Hromada zásilek ráno', 'Ruce balí, lepí, píšou jména měst', 'Prázdný stůl večer'), ('Co za ten voucher dostane', 'Voucher položený na stole', 'Hodina, večeře nebo noc, kterou zaplatí', 'Jak rychle přijde'), ('Nevíte velikost?', 'Dva kusy vedle sebe', 'Jak ji zjistit a dokdy se dá vyměnit', 'Datum výměny po svátcích')], True)}
<h2>Co prodává vouchery</h2>
<p>Voucher je papír. Ukažte proto, co se za ním skrývá: teplou vodu, prostřený stůl, hodinu, kdy nikdo nevolá. Napište tři věci, které kupujícího zajímají: za kolik je, jak dlouho platí a že přijde do e-mailu hned po zaplacení. Poslední týden před Štědrým dnem je to jediný dárek, který se nemusí stihnout doručit.</p>
<h2>Čtyři chyby, které stojí nejvíc</h2>
{ul(['<b>Reklama až v prosinci.</b> Meta se potřebuje pár dní učit a vy nemáte čas ji opravit.', '<b>Jedno video na celou sezónu.</b> Za tři týdny ho okolí vidělo a cena začne růst. Mějte připravené aspoň tři.', '<b>Cíl kampaně na zhlédnutí.</b> Kdo chce prodávat dárky, nastaví prodej a měří objednávky.', '<b>Sleva místo důvodu.</b> Slevu mají před Vánoci všichni. Tip na dárek pro konkrétního člověka má málokdo.'])}
<h2>A co leden</h2>
<p>Po svátcích inzeruje míň firem a reklama bývá levnější. Kdo má co nabídnout po Novém roce, třeba kurzy, fitness, úklid nebo rekonstrukce, ať nevypíná. Hned potom přichází <a href="/valentyn-na-instagramu/">Valentýn</a>.</p>''',
     [('Kdy spustit vánoční reklamu?', 'První videa vyzkoušejte na začátku listopadu s malým rozpočtem. Hlavní část pusťte od poloviny listopadu do 10. prosince, potom už jen vouchery do e-mailu.'),
      ('Kolik na vánoční reklamu dát?', 'Tolik, kolik vydrží běžet aspoň dva týdny. Kolik zákazníků za to přijde, spočítáte v <a href="/kolik-stoji-reklama-na-facebooku/">kalkulačce rozpočtu</a>.'),
      ('Má smysl inzerovat, když jsou ceny vyšší?', 'Ano, když prodáváte dárky. Zobrazení je dražší, ale víc lidí zrovna nakupuje. Kdo dárky neprodává, ať si peníze nechá na leden.'),
      ('Dají se vouchery prodávat i na Štědrý den?', 'Ano, pokud přijdou e-mailem automaticky. Napište to do reklamy, ať lidé vědí, že nečekají na poštu.')],
     videos=['vouchery'], kind='navod', label='Vánoční reklama', updated=U, published=PUB, alt='en/christmas-marketing-ideas',
     short=['Videa natočte v říjnu, vyzkoušejte začátkem listopadu, rozpočet přidejte od poloviny listopadu.', 'Vánoční příspěvky z října mají o 66 % víc zhlédnutí, z posledního týdne o 17 % méně než běžné.', 'Datum poslední objednávky patří do videa.', 'Od konce doručování do Štědrého dne prodávejte vouchery do e-mailu.'],
     rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'valentyn-na-instagramu', 'marketingovy-kalendar-2027'])

page('christmas-marketing-ideas',
     'Christmas Marketing Ideas for Small Business: When and What | Reklo',
     'Christmas marketing for a small business: when to start, what to film, how to sell gift cards and which posts took off. With a plan from October to Christmas Eve.',
     'Christmas marketing ideas for small businesses',
     'Before Christmas everyone advertises and attention costs more than usual. The winners have their videos ready in October, find out in early November which one sells, and then just add budget.',
     f'''<h2>A plan from October to Christmas Eve</h2>
{tab(('When', 'What to do', 'Keep in mind'), [('October', 'Film three to five videos and start posting ordinary Christmas content', 'Christmas posts from October get 66 percent more views than usual'), ('first half of November', 'Run all the videos in one campaign on a small budget', 'In two weeks you will see which one sells'), ('mid-November to December 10', 'Give the winner more budget and switch the others off', 'Around Black Friday ads tend to cost the most, so sit that week out unless your offer is strong'), ('until the last delivery day', 'Put the order deadline in the video and in the text', 'Check the exact day with your carrier'), ('then until December 24', 'Only gift cards that arrive by email', 'Talk to people who still have no gift')])}
<p>Our <a href="/en/when-to-start-posting-christmas-content/">study of 98,000 posts</a> shows why it pays to post so early. In the last week before the holiday, Christmas posts get 17 percent fewer views than usual, so rely on paid ads in December.</p>
<h2>What took off for other businesses</h2>
<p>Real Christmas posts by local businesses. The number shows how many times more views they got than usual.</p>
{hity('vanoce', 'en', [('A place you can visit', 'A tunnel of lights and a dim dining room with a fireplace and decorations. Both give people a reason to go out.', [1, 3]), ('Seasonal food', 'Green pancakes and the news that they are back.', [2]), ('What happens after Christmas', 'In January a gardener throws out unsold poinsettias. The caption just says that sometimes you have to cut your losses.', [4])])}
<h2>What to film</h2>
{reely([('Can you still make it?', 'A calendar and a finger on the date', 'What has to happen by then: making, packing, shipping', 'The last order day'), ('A gift for someone who has everything', 'The title and an empty box', 'What goes in and why', 'The wrapped box with the price'), ('Box number one hundred today', 'A pile of parcels in the morning', 'Hands packing, taping, writing city names', 'An empty table at night'), ('What the gift card buys', 'A gift card on a table', 'The hour, dinner or night it pays for', 'How fast it arrives'), ('Not sure about the size?', 'Two pieces side by side', 'How to find out and how long you can exchange it', 'The exchange deadline')], False)}
<h2>What sells gift cards</h2>
<p>A gift card is a piece of paper. So show what is behind it: warm water, a set table, an hour when nobody calls. Say the three things the buyer wants to know: the price, whether it expires and that it lands in their inbox right after payment. In the US a gift card may not expire for at least five years. In the last week before Christmas Eve it is the only gift that cannot arrive late.</p>
<h2>Four mistakes that cost the most</h2>
{ul(['<b>Starting ads in December.</b> Meta needs a few days to learn and you have no time to fix anything.', '<b>One video for the whole season.</b> After three weeks people around you have seen it and the cost starts to rise. Have at least three ready.', '<b>A campaign set to views.</b> If you want to sell gifts, choose sales and measure orders.', '<b>A discount instead of a reason.</b> Everyone has a discount before Christmas. Few have a gift that is just right for one particular person.'])}
<h2>And January</h2>
<p>After the holidays fewer businesses advertise and ads tend to be cheaper. If you have something for the new year, such as classes, a gym, cleaning or remodeling, do not switch off. <a href="/en/valentines-day-marketing-ideas/">Valentine's Day</a> comes right after.</p>''',
     [('When should I start Christmas marketing?', 'Post Christmas content from early October. Test ads at the start of November on a small budget, run most of the budget from mid-November to December 10, and after the last delivery day sell only gift cards by email.'),
      ('How much should I spend on Christmas ads?', 'Enough to run for at least two weeks. The <a href="/en/how-much-do-facebook-ads-cost/">budget calculator</a> shows how many customers that can bring.'),
      ('Are ads worth it when prices are higher?', 'Yes, if you sell gifts. Impressions cost more, but more people are buying right now. If you do not sell gifts, keep the money for January.'),
      ('Can I sell gift cards on Christmas Eve?', 'Yes, if they are emailed automatically. Say so in the ad, because by then people no longer trust delivery.')],
     videos=['vouchery'], kind='navod', label='Christmas marketing', updated=U, published=PUB, lang='en', alt='vanocni-reklama-na-facebooku',
     short=['Film in October, test in early November, add budget from mid-November.', 'Christmas posts from October get 66% more views than usual, those from the last week 17% fewer.', 'Put the order deadline in the video.', 'Between the last delivery day and Christmas Eve, sell gift cards by email.'],
     rel=['when-to-start-posting-christmas-content', 'valentines-day-marketing-ideas', 'social-media-calendar-2027'])
