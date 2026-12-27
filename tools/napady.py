"""Nápady na příspěvky a Reels, kalendář na rok 2027 a rozměry."""
from pages import page, ul, ol
from kusy import esc, sablona
from kalendar_ics import z_tabulky

U, PUB = '2026-12-26', '2026-12-23'


def skupiny(gs):
    """[(nadpis, úvod, [(nápad, jak)])] -> nadpisy a číslované nápady průběžně."""
    n = 0; o = ''
    for h, p, items in gs:
        o += f'<h2>{h}</h2>' + (f'<p>{p}</p>' if p else '') + f'<ol style="counter-reset:n {n}">' + ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in items) + '</ol>'; n += len(items)
    return o


PCS = [('Odpovědi na dotazy', 'V našich datech mají o 12 procent víc zhlédnutí než ostatní příspěvky stejného profilu, u místních firem dokonce o 27 procent.', [
    ('Poslední dotaz ze zpráv.', 'Vyfoťte ho nebo opište na obrazovku a odpovězte.'), ('„Kolik to stojí?“', 'Řekněte cenu a rozepište, co je v ní.'), ('„Jak dlouho to trvá?“', 'Ukažte celý postup s časy.'), ('„Dá se to opravit?“', 'Na skutečném kusu, který vám někdo přinesl.'),
    ('„V čem je rozdíl?“', 'Dva podobné výrobky nebo služby vedle sebe.'), ('„Bolí to? Je to těžké? Zvládnu to?“', 'Poctivá odpověď na obavu, kterou má každý nový zákazník.'), ('Dotaz, který dostáváte pořád dokola.', 'Karusel, na který pak můžete odkazovat.')]),
    ('Jak to vzniká', 'Lidé rádi vidí práci, které nerozumí. Ukažte postup, ne jen výsledek.', [
    ('Od ranního otevření po první zákaznici.', 'Pět záběrů po dvou vteřinách.'), ('Jedna věc od začátku do konce.', 'Dort, stůl, střih, montáž. Výsledek až na poslední záběr.'), ('Krok, který nikdo nevidí.', 'Broušení, kynutí, balení, ladění.'), ('Nástroj, bez kterého byste nemohli dělat.', 'Co umí a kolik let ho máte.'),
    ('Kolik toho za den projde.', 'Tři sta housek, čtyřicet kol, dvanáct hlav. Číslo a obraz.'), ('Chyba a jak jste ji napravili.', 'Lidé si pamatují poctivost.'), ('Porovnání: levně, a pořádně.', 'Bez jmen konkurence, jen co je vidět.')]),
    ('Proměny a výsledky', '', [
    ('Před a po ze stejného místa.', 'Stejný úhel, stejné světlo.'), ('Nejhorší stav, jaký vám kdy přišel.', 'A jak to dopadlo.'), ('Výsledek po roce.', 'Jak to drží, jak to zestárlo.'), ('Zakázka v pěti fotkách.', 'Karusel, kde každý obrázek posune děj.'), ('Reakce zákazníka.', 'Jen se souhlasem a bez hraní.')]),
    ('Rady, které si lidé uloží', 'Návody si lidé v našich datech ukládají o 37 procent častěji než ostatní příspěvky stejného profilu, recepty o 54 procent.', [
    ('Tři věci, než zavoláte odborníka.', 'Ušetříte lidem peníze a oni si vás zapamatují.'), ('Jak to vydrží déle.', 'Péče o vlasy, boty, dřevo, kávovar.'), ('Jak poznat dobrou práci od špatné.', 'Na co se podívat, když nejste z oboru.'), ('Co si připravit předem.', 'Před svatbou, před rekonstrukcí, před první návštěvou.'),
    ('Slovník oboru.', 'Pět slov, která zákazníci slyší a nerozumí jim.'), ('Seznam na sezónu.', 'Co udělat na jaře, před zimou, před dovolenou.')]),
    ('Lidé a místo', 'Tvář firmy, kterou si lidé spojí se jménem.', [
    ('Kdo u nás pracuje.', 'Jméno, co dělá a jedna věc, kterou o něm hosté nevědí.'), ('Stálý zákazník.', 'Proč chodí a co si dává.'), ('První den.', 'Fotka z otevření a stejné místo dnes.'), ('Co je za rohem.', 'Kam zajít před návštěvou nebo po ní.'), ('Nejhezčí hodina u vás.', 'Kdy přijít, když chce mít člověk klid.'), ('Věc, které se v práci smějete.', 'Skutečná příhoda, ne sehraná scénka.')]),
    ('Nabídka, aniž byste tlačili', 'Příspěvky se slevou nebo výzvou k nákupu mívají méně zhlédnutí, u místních firem se to ale neprokázalo. Prodávat jde i jinak.', [
    ('Uvolnil se termín.', 'Kdy a na co. Nejlépe do příběhu.'), ('Poslední kusy.', 'Kolik jich zbývá a jestli ještě budou.'), ('Pro koho to není.', 'Upřímnost, která přivede ty správné.'), ('Co je v ceně.', 'Rozložte balíček na stůl a pojmenujte každou věc.'), ('Nejčastější objednávka.', 'A proč zrovna ta.')])]
PEN = [('Answers to questions', 'In our data they get 12 percent more views than the other posts of the same profile, and for local businesses 27 percent more.', [
    ('The last question in your inbox.', 'Put it on screen and answer it.'), ('"How much is it?"', 'Say the price and break down what is in it.'), ('"How long does it take?"', 'Show the whole process with times.'), ('"Can it be fixed?"', 'On a real thing someone brought you.'),
    ('"What is the difference?"', 'Two similar products or services side by side.'), ('"Does it hurt? Is it hard? Can I do it?"', 'An honest answer to the worry every new customer has.'), ('The question you get all the time.', 'Make a carousel you can point people to.')]),
    ('How it is made', 'People love watching work they do not understand. Show the process, not just the result.', [
    ('From opening up to the first customer.', 'Five shots of two seconds.'), ('One thing from start to finish.', 'A cake, a table, a haircut. The result comes last.'), ('The step nobody sees.', 'Sanding, proofing, packing, tuning.'), ('The tool you could not work without.', 'What it does and how old it is.'),
    ('How much goes through in a day.', 'Three hundred rolls, forty wheels, twelve heads. A number and a picture.'), ('A mistake and how you fixed it.', 'People remember honesty.'), ('Cheap versus done right.', 'No competitor names, just what anyone can see.')]),
    ('Transformations and results', '', [
    ('Before and after from the same spot.', 'Same angle, same light.'), ('The worst case you ever got.', 'And how it turned out.'), ('The result a year later.', 'How it holds up.'), ('A job in five photos.', 'A carousel where every picture moves the story.'), ('A customer\'s reaction.', 'Only with permission and no acting.')]),
    ('Tips people save', 'In our data people save how-to posts 37 percent more often than other posts of the same profile, and recipes 54 percent more often.', [
    ('Three things to try before you call a professional.', 'You save people money and they remember you.'), ('How to make it last.', 'Hair, shoes, wood, a coffee machine.'), ('How to tell good work from bad.', 'What to look at when you are not in the trade.'), ('What to prepare.', 'Before a wedding, a renovation, a first visit.'),
    ('A glossary of your trade.', 'Five words customers hear and do not understand.'), ('A seasonal checklist.', 'What to do in spring, before winter, before a trip.')]),
    ('People and place', 'The face people connect with your name.', [
    ('Who works here.', 'A name, what they do and one thing guests do not know.'), ('A regular.', 'Why they come and what they order.'), ('Day one.', 'A photo from the opening and the same spot today.'), ('What is around the corner.', 'Where to go before or after a visit.'), ('Your best hour.', 'When to come if you want it quiet.'), ('The thing you laugh about at work.', 'A real story, not a sketch.')]),
    ('An offer without pushing', 'Posts with discounts and calls to buy tend to get fewer views. You can sell in other ways.', [
    ('A slot has opened.', 'When and for what. Best in a story.'), ('The last few.', 'How many are left and whether there will be more.'), ('Who it is not for.', 'Honesty brings the right people.'), ('What the price includes.', 'Lay it out on a table and name each thing.'), ('The most common order.', 'And why that one.')])]

page('napady-na-prispevky-na-instagram', 'Nápady na příspěvky na Instagram pro firmy: 36 konkrétních | Reklo',
     'Co přidat na Instagram, když nevíte co? 36 konkrétních nápadů pro malé firmy, od odpovědí na dotazy po nabídku bez tlačení. Všechny zvládnete telefonem.',
     'Nápady na příspěvky na Instagram', 'Při třech příspěvcích týdně vám nápady vydrží skoro na čtvrt roku. Žádné citáty a „krásné pondělí“, jen věci, které natočíte nebo vyfotíte telefonem během práce. Začínáme odpověďmi na dotazy, protože ty mají v datech ze 4,5 milionu příspěvků prokazatelně víc zhlédnutí. Zbytek je náš výběr, ne pořadí podle čísel.',
     skupiny(PCS) + '''<h2>Jak si z toho udělat plán na měsíc</h2>
<ol><li>Vyberte <b>jeden dotaz, jeden postup a jednu proměnu</b> na každý týden.</li><li>Jednou týdně si vyhraďte hodinu a natočte všechno naráz.</li><li>Zveřejňujte v pevné dny. <a href="/kdy-pridavat-prispevky-na-instagram-a-tiktok/">Na hodině skoro nezáleží</a>.</li><li>Co mělo nejvíc zhlédnutí, tomu natočte druhý díl. Druhý a další díl mívá asi o 7 procent víc zhlédnutí než běžný příspěvek.</li></ol>
<p>Když nemáte co vyfotit, zkuste <a href="/#start">Reklo</a>. Z vašeho webu si vezme fotky i to, co prodáváte, a udělá z nich reel nebo karusel i s popiskem.</p>''',
     [('Kolik příspěvků týdně má malá firma dávat?', 'Dva až tři, které zvládnete celý rok. Je to lepší než dva týdny přidávat denně a pak mlčet.'), ('Co přidat, když se u nás nic neděje?', 'Odpovězte na dotaz. Ty přicházejí i v klidném týdnu a odpověď na ně patří k příspěvkům, které mají v datech víc zhlédnutí.'), ('Je lepší fotka, karusel, nebo Reels?', 'Reels najdou nové lidi, karusely si lidé ukládají a příběhy vidí ti, kdo vás už sledují. Střídejte je podle toho, co máte v ruce.')],
     videos=[], kind='seznam', label='Nápady na příspěvky', updated=U, published=PUB, alt='en/instagram-post-ideas-for-business', rel=['napady-na-reels', 'marketingovy-kalendar-2027', 'popisky-na-instagram'])
page('instagram-post-ideas-for-business', 'Instagram Post Ideas for Business: 36 You Can Film Today | Reklo',
     'What to post when you have no idea? 36 Instagram post ideas for small businesses, from answering questions to a soft offer. You can film them all on a phone.',
     'Instagram post ideas for business', 'Three ideas a week will last you a quarter. No quotes and no "happy Monday", just things you can film or photograph on your phone while you work. We start with answers to questions, because they get more views in our data from 4.5 million posts. The rest is our pick, not a ranking.',
     skupiny(PEN) + '''<h2>Turn it into a monthly plan</h2>
<ol><li>Pick <b>one question, one process and one transformation</b> for every week.</li><li>Set aside one hour a week and film everything at once.</li><li>Publish on fixed days. <a href="/en/best-time-to-post-on-tiktok-and-instagram/">The hour hardly matters</a>.</li><li>Film part two of whatever got the most views. Part two and later parts get about 7 percent more views than a usual post.</li></ol>
<p>Nothing to photograph? Try <a href="/en/#start">Reklo</a>. It takes the photos and what you sell from your website and makes a reel or a carousel with a caption.</p>''',
     [('How often should a small business post?', 'Two or three times a week, at a pace you can keep all year. That is easier to sustain than two weeks of daily posts followed by silence.'), ('What should I post when nothing is happening?', 'Answer a question. They come even in a quiet week, and answers are among the posts that get more views in our data.'), ('Photo, carousel or Reel?', 'Reels find new people, carousels get saved, and stories reach those who already follow you. Mix them by what you have at hand.')],
     videos=[], kind='seznam', label='Post ideas', updated=U, published=PUB, lang='en', alt='napady-na-prispevky-na-instagram', rel=['reels-ideas-for-business', 'social-media-calendar-2027', 'instagram-captions-for-business'])


def reely(rs, cs):
    h = ('První dvě vteřiny', 'Co se děje', 'Konec') if cs else ('First two seconds', 'What happens', 'The end')
    return '<div class="tw"><table><thead><tr><th>' + ('Nápad' if cs else 'Idea') + '</th>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rs) + '</tbody></table></div>'


RCS = [('Pro místa, kam se chodí', [('Tohle je v (vaše město)', 'Nejhezčí záběr a titulek „Tohle je v Brně.“', 'Čtyři až šest věcí, které tam člověk zažije', 'Jméno a ulice'), ('Stůl, o kterém se neví', 'Ruka odsune závěs nebo otevře dveře', 'Kde stůl je a co je z něj vidět', 'Kdy bývá volný'), ('Snídaně za dvě minuty', 'Prázdný pult', 'Zrychleně, jak se plní', 'Celý pult a hodina otevření'), ('Co si dávají stálí hosté', '„Pan Novák chodí každou středu.“', 'Příprava jeho objednávky', 'Talíř na jeho stole')]),
       ('Pro řemeslo a servis', [('Co bylo uvnitř', 'Odšroubovaný kryt nebo sundaná dlažba', 'Hledání příčiny', 'Hotová oprava'), ('Proměna místnosti', 'Nejhorší roh zblízka', 'Tři záběry práce', 'Stejný roh hotový, dvě vteřiny ticha'), ('Proč to stojí tolik', '„Proč stojí tahle deska osm tisíc?“', 'Kroky, které laik nevidí', 'Hotová deska'), ('Zkuste nejdřív tohle', '„Než zavoláte topenáře.“', 'Tři rady s rukama v záběru', 'Topení hřeje')]),
       ('Pro salony a péči', [('Přišla jen zkrátit konečky', 'Zadní pohled na vlasy před', 'Střih a barva v detailech', 'Otočení k zrcadlu'), ('Chyba, kterou dělá skoro každý', 'Detail špatného postupu', 'Jak to dělat správně', 'Rozdíl vedle sebe'), ('Bolí to?', 'Otázka zákaznice na obrazovce', 'Ošetření a poctivý komentář', 'Její výraz po něm')]),
       ('Pro e-shopy a výrobu', [('Balíme objednávku', 'Jméno města na štítku', 'Co a jak do krabice jde', 'Zalepená krabice'), ('Zkusili jsme čtrnáct odstínů', 'Všechny vzorky vedle sebe', 'Proč které neprošly', 'Vítěz v ruce'), ('Vydrží to?', 'Výrobek těsně před zkouškou', 'Pád, voda, pračka', 'Jak vypadá po ní')]),
       ('Pro služby a kanceláře', [('Otázka z pátečního telefonátu', '„Můžu dát výpověď e-mailem?“', 'Odpověď ve třech větách', 'Co z toho plyne'), ('Tři papíry, které lidem chybí', 'Prázdné desky', 'Jeden papír po druhém', 'Kompletní desky'), ('První schůzka', 'Kliknutí dveří, pohled na stůl', 'Co se na ní děje a na co se ptáte', 'Co má klient, když odchází')])]
REN = [('Places people visit', [('This is in (your city)', 'Your best shot and the title "This is in Austin."', 'Four to six things people can enjoy there', 'Name and street'), ('The table nobody knows about', 'A hand moves a curtain or opens a door', 'Where the table is and what you see from it', 'When it is usually free'), ('Breakfast in two minutes', 'An empty counter', 'Time-lapse of it filling up', 'The full counter and opening hours'), ('What the regulars order', '"Mr. Lee comes every Wednesday."', 'His order being made', 'The plate on his table')]),
       ('Trades and repair', [('What was inside', 'A cover coming off or tiles being lifted', 'Looking for the cause', 'The finished repair'), ('A room transformed', 'The worst corner up close', 'Three shots of work', 'The same corner finished, two quiet seconds'), ('Why it costs that much', '"Why does this board cost $400?"', 'The steps nobody sees', 'The finished board'), ('Try this first', '"Before you call a plumber."', 'Three tips with hands in frame', 'It works')]),
       ('Salons and care', [('She only came for a trim', 'The back view before', 'Cut and color in close-ups', 'The turn to the mirror'), ('A mistake almost everyone makes', 'A close-up of doing it wrong', 'How to do it right', 'The two side by side'), ('Does it hurt?', 'The client\'s question on screen', 'The treatment with an honest comment', 'Her face afterward')]),
       ('Online stores and makers', [('Packing an order', 'The town on the label', 'What goes in the box and how', 'The sealed box'), ('We tried fourteen shades', 'All the samples together', 'Why most of them failed', 'The winner in a hand'), ('Will it survive?', 'The product right before the test', 'A drop, water, a wash', 'What it looks like after')]),
       ('Services and offices', [('A question from Friday\'s call', '"Can I give notice by email?"', 'The answer in three sentences', 'What it means for you'), ('Three papers people forget', 'An empty folder', 'One paper after another', 'The complete folder'), ('The first meeting', 'A door handle, a look at the desk', 'What happens and what you ask', 'What the client leaves with')])]

page('napady-na-reels', 'Nápady na Reels pro firmy: 17 i s prvním záběrem | Reklo',
     'Nápady na Reels pro malé firmy podle oboru. U každého přesně víte, co má být v prvních dvou vteřinách, co se děje potom a čím video skončí.',
     'Nápady na Reels pro firmy', 'Nápad „ukažte zákulisí“ vám nepomůže, dokud nevíte, co natočit jako první. Tady má každý nápad začátek, děj a konec. Stačí telefon a pár minut během práce.',
     ''.join(f'<h2>{h}</h2>{reely(r, True)}' for h, r in RCS) + '''<h2>Čtyři pravidla pro každý z nich</h2>
<ol><li><b>Titulek do sedmi slov.</b> Normální věta, jakou byste napsali kamarádovi.</li><li><b>Zvuk od první vteřiny.</b> Hlas, nástroj, voda. V tichu se nikdo neotočí.</li><li><b>Výsledek nechte na konec.</b> Kdo ho uvidí hned, nemá na co čekat.</li><li><b>Žádná výzva.</b> Příspěvky se „sledujte nás“ a „označte kamaráda“ mají méně zhlédnutí.</li></ol>
<p>Proč zrovna tahle: podrobnosti jsou v návodu, <a href="/jak-natocit-reels/">jak natočit Reels pro firmu</a>, a ve studii o tom, <a href="/co-zvysuje-dosah-na-instagramu-a-tiktoku/">co opravdu zvyšuje dosah</a>.</p>''',
     [('Musím v Reels mluvit?', 'Ne. Když je vidět, co se děje, stačí titulek a zvuk místa. Hlas přidejte, když máte co vysvětlit.'), ('Mám použít trendy hudbu?', 'Nemusíte. Na 4,5 milionu příspěvků z TikToku měla videa s vlastním zvukem dokonce o 17 procent víc zhlédnutí. Firemní účty navíc nesmějí používat všechny známé skladby.'), ('Kolik Reels týdně?', 'Dva stačí, když je zvládnete celý rok. Raději jeden s dějem než pět sestřihů.')],
     videos=[], kind='seznam', label='Nápady na Reels', updated=U, published=PUB, alt='en/reels-ideas-for-business', rel=['jak-natocit-reels', 'napady-na-prispevky-na-instagram', 'jak-dlouhy-ma-byt-reel'])
page('reels-ideas-for-business', 'Reels Ideas for Business: 17 Ideas and How Each One Opens | Reklo',
     'Reels ideas for small businesses by industry. For each one you know what goes in the first two seconds, what happens next and how the video ends.',
     'Reels ideas for business', '"Show behind the scenes" does not help until you know what to film first. Here every idea has a beginning, a middle and an end. A phone and a few minutes during work are enough.',
     ''.join(f'<h2>{h}</h2>{reely(r, False)}' for h, r in REN) + '''<h2>Four rules for all of them</h2>
<ol><li><b>A title of up to seven words.</b> A normal sentence, the way you would text a friend.</li><li><b>Sound from the first second.</b> A voice, a tool, water. Silence does not make anyone look up.</li><li><b>Keep the result for the end.</b> If people see it right away, there is nothing to wait for.</li><li><b>No call to action.</b> "Follow us" and "link in bio" take views away.</li></ol>
<p>The reasons are in our guide on <a href="/en/how-to-make-reels-for-business/">how to make Reels for business</a> and our study on <a href="/en/what-gets-more-views-on-tiktok-and-instagram/">what actually gets more views</a>.</p>''',
     [('Do I have to talk in a Reel?', 'No. When people can see what is happening, a title and the sound of the place are enough. Add a voice when you have something to explain.'), ('Should I use trending music?', 'You do not have to. Across 4.5 million TikTok posts, videos with original sound even got 17 percent more views. Business accounts also cannot use every popular song.'), ('How many Reels a week?', 'Two are enough if you can keep it up all year. One with a story beats five montages.')],
     videos=[], kind='seznam', label='Reels ideas', updated=U, published=PUB, lang='en', alt='napady-na-reels', rel=['how-to-make-reels-for-business', 'instagram-post-ideas-for-business', 'how-long-should-a-reel-be'])

# ---------------------------------------------------------------- kalendář
KCS = [('Leden', [('1. 1. pátek', 'Nový rok', 'Jedna věc, kterou letos uděláte jinak'), ('6. 1. středa', 'Tři králové', 'Konec svátečního provozu, normální otevírací doba'), ('celý měsíc', 'Levná reklama', 'Po svátcích inzeruje méně firem. Dobrý čas zkoušet nová videa')]),
       ('Únor', [('9. 2. úterý', 'Den pizzy', 'Pro gastro'), ('14. 2. neděle', 'Valentýn', 'Vouchery, pobyty i stoly nabízejte od 25. ledna'), ('únor a březen', 'Jarní prázdniny', 'Termíny se liší podle okresů')]),
       ('Březen', [('8. 3. pondělí', 'Mezinárodní den žen', 'Květinářství, salony, kavárny'), ('20. 3. sobota', 'První jarní den', 'Zahrádky, kola, úklid, pneuservis'), ('26. až 29. 3.', 'Velikonoce', 'Letos už v březnu. Natočte v únoru, reklamu pusťte od 8. března')]),
       ('Duben', [('1. 4. čtvrtek', 'Apríl', 'Jen pokud vás opravdu něco napadne'), ('22. 4. čtvrtek', 'Den Země', 'Oprava místo vyhození'), ('30. 4. pátek', 'Pálení čarodějnic', 'Akce v okolí, dlouhý večer')]),
       ('Květen', [('1. 5. sobota', 'První máj', 'Páry, květiny, výlety'), ('9. 5. neděle', 'Den matek', 'Jedna z nejsilnějších příležitostí na vouchery. Začněte 20. dubna'), ('celý měsíc', 'Svatby a maturity', 'Účesy, líčení, květiny, focení')]),
       ('Červen', [('1. 6. úterý', 'Den dětí', 'Rodinné akce, kroužky'), ('20. 6. neděle', 'Den otců', 'Nářadí, zážitky, auto'), ('30. 6. středa', 'Vysvědčení', 'Zmrzlina za jedničky, začátek prázdnin')]),
       ('Červenec', [('5. a 6. 7.', 'Státní svátky', 'Pondělí a úterý, prodloužený víkend. Napište, jestli máte otevřeno'), ('celý měsíc', 'Dovolené', 'Točte do zásoby, v srpnu to oceníte')]),
       ('Srpen', [('26. 8. čtvrtek', 'Mezinárodní den psů', 'Fotka firemního psa'), ('od poloviny', 'Zpátky do školy', 'Kroužky, kurzy, střihy, oční vyšetření')]),
       ('Září', [('1. 9. středa', 'Začátek školy', 'Lidé si zařizují nový režim a hledají nové služby'), ('28. 9. úterý', 'Den české státnosti', 'Volno, výlety, vinobraní')]),
       ('Říjen', [('1. 10. pátek', 'Mezinárodní den kávy', 'Kavárny a pekárny'), ('28. 10. čtvrtek', 'Vznik Československa', 'Čtyřdenní víkend s jedním dnem volna'), ('31. 10. neděle', 'Halloween', 'Dýně, děti, tematické menu')]),
       ('Listopad', [('11. 11. čtvrtek', 'Svatý Martin', 'Husa a víno, rezervace od poloviny října'), ('17. 11. středa', 'Den boje za svobodu', 'Volno uprostřed týdne'), ('26. 11. pátek', 'Black Friday', 'Kolem něj bývá reklama nejdražší. Bez silné nabídky raději vynechte'), ('28. 11. neděle', 'První adventní neděle', 'Trhy a věnce. Vánoční vouchery už mají být dva týdny v prodeji')]),
       ('Prosinec', [('5. 12. neděle', 'Mikuláš', 'Rodiny s dětmi'), ('do 17. 12.', 'Poslední objednávky', 'Napište přesné datum, do kdy stihnete doručit'), ('18. až 24. 12.', 'Dárek na poslední chvíli', 'Elektronický voucher se dá prodávat až do Štědrého dne'), ('31. 12. pátek', 'Silvestr', 'Provozní doba a poděkování, nic víc')])]
KEN = [('January', [('Fri, Jan 1', 'New Year\'s Day', 'One thing you will do differently this year'), ('Mon, Jan 18', 'Martin Luther King Jr. Day', 'Opening hours, a day of service'), ('all month', 'Cheaper ads', 'Fewer companies advertise after the holidays. A good time to test new videos')]),
       ('February', [('Sat, Feb 6', 'Lunar New Year', 'Restaurants, bakeries, gift shops'), ('Tue, Feb 9', 'National Pizza Day', 'Restaurants'), ('Sun, Feb 14', 'Super Bowl LXI', 'Wings, trays and drinks to go. Write "the big game" in ads, the name is a trademark'), ('Sun, Feb 14', 'Valentine\'s Day', 'The same Sunday, so sell dinners for Friday and Saturday. Start ads on January 25'), ('Mon, Feb 15', 'Presidents\' Day', 'A long weekend, short trips')]),
       ('March', [('Mon, Mar 8', 'International Women\'s Day', 'Florists, salons, cafes'), ('Sun, Mar 14', 'Daylight saving time starts', 'Longer evenings, patios, sleep and smoke alarm batteries'), ('Wed, Mar 17', 'St. Patrick\'s Day', 'Bars and restaurants'), ('Sat, Mar 20', 'First day of spring', 'Patios, bikes, cleaning, tires'), ('Sun, Mar 28', 'Easter', 'Early this year. Film in February, start ads on March 8')]),
       ('April', [('Thu, Apr 1', 'April Fools\' Day', 'Only if you have a really good idea'), ('Thu, Apr 15', 'Tax Day', 'Accountants in March, a small treat for everyone else that day'), ('Wed, Apr 21', 'Passover begins at sundown', 'Bakeries, groceries, catering'), ('Thu, Apr 22', 'Earth Day', 'Repair instead of replace')]),
       ('May', [('May 3 to 7', 'Teacher Appreciation Week', 'Small gifts and gift cards, families pay for them together'), ('Wed, May 5', 'Cinco de Mayo', 'Restaurants and bars'), ('Sun, May 9', 'Mother\'s Day', 'One of the strongest gift card dates. Start on April 20'), ('Mon, May 31', 'Memorial Day', 'The start of summer'), ('all month', 'Weddings and graduations', 'Hair, makeup, flowers, photos')]),
       ('June', [('Sat, Jun 19', 'Juneteenth', 'A federal holiday, observed on Friday, June 18. Say whether you are open'), ('Sun, Jun 20', 'Father\'s Day', 'Tools, experiences, cars'), ('late May to late June', 'School is out', 'Camps, family trips, ice cream')]),
       ('July', [('Sun, Jul 4', 'Independence Day', 'Observed on Monday, July 5. Say whether you are open'), ('all month', 'Vacation season', 'Film extra videos now and you’ll be glad in August')]),
       ('August', [('Thu, Aug 26', 'International Dog Day', 'A photo of the shop dog'), ('all month', 'Back to school', 'Classes, haircuts, eye exams')]),
       ('September', [('Mon, Sep 6', 'Labor Day', 'The last summer weekend'), ('all month', 'New routines', 'Gyms, courses, planners')]),
       ('October', [('Fri, Oct 1', 'International Coffee Day', 'Cafes and bakeries'), ('Mon, Oct 11', 'Columbus Day and Indigenous Peoples\' Day', 'A long weekend, fall trips'), ('Fri, Oct 29', 'Diwali', 'Restaurants, sweets, jewelry'), ('Sun, Oct 31', 'Halloween', 'Costumes, kids, a themed menu. Posts do best from mid-August to early October')]),
       ('November', [('Sun, Nov 7', 'Daylight saving time ends', 'Dark evenings: lighting, tires, cozy places'), ('Thu, Nov 11', 'Veterans Day', 'A thank you, not a sale'), ('Thu, Nov 25', 'Thanksgiving', 'Pre-orders from early November'), ('Fri, Nov 26', 'Black Friday', 'Ads tend to cost the most around it. Skip it unless your offer is strong'), ('Sat, Nov 27', 'Small Business Saturday', 'Your day. Show the people behind the counter'), ('Mon, Nov 29', 'Cyber Monday', 'Online stores')]),
       ('December', [('until Dec 17', 'Last orders', 'Give the exact date you can still deliver by'), ('Dec 18 to 24', 'Last-minute gifts', 'A digital gift card sells right up to Christmas Eve'), ('Fri, Dec 24', 'Hanukkah begins at sundown', 'It runs until January 1'), ('Sat, Dec 25', 'Christmas Day', 'Observed on Friday, December 24. Post your hours a week ahead'), ('Fri, Dec 31', 'New Year\'s Eve', 'Opening hours and a thank you, nothing more')])]


def pevne(t):
    """Datum se v úzkém sloupci nezalomí uprostřed."""
    return t.replace(' ', '\u00a0') if len(t) <= 14 and any(z.isdigit() for z in t) else t


def kal(ks, cs):
    h = ('Kdy', 'Co', 'K čemu to využít') if cs else ('When', 'What', 'How to use it')
    return ''.join(f'<h2>{m}{" 2027" if cs else " 2027"}</h2><div class="tw"><table><thead><tr>{"".join(f"<th>{x}</th>" for x in h)}</tr></thead><tbody>{"".join(f"<tr><td>{pevne(a)}</td><th>{b}</th><td>{c}</td></tr>" for a, b, c in r)}</tbody></table></div>' for m, r in ks)


page('marketingovy-kalendar-2027', 'Marketingový kalendář 2027 ke stažení: svátky a kdy začít | Reklo',
     'Marketingový kalendář 2027 zdarma: svátky, Velikonoce, Den matek i Black Friday, kdy s kterým začít. Jedním kliknutím ho máte v telefonu.',
     'Marketingový kalendář 2027', 'Hlavní dny roku 2027, které se malé firmě hodí, i s dnem v týdnu a s tím, kdy na ně začít myslet. Voucher ke Dni matek začněte nabízet tři týdny předem, ne v sobotu večer.',
     z_tabulky('cs', 'cs', KCS, 'marketingovy-kalendar-2027') + kal(KCS, True) + '''<h2>Kdy začít s přípravou</h2>
<ul><li><b>Běžné příspěvky co nejdřív:</b> vánoční mají nejvíc zhlédnutí v říjnu, valentýnské hned po Vánocích. Čísla jsou ve studii o tom, <a href="/kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky/">kdy začít se svátky</a>.</li><li><b>Šest týdnů předem:</b> rozhodněte, co nabídnete, a natočte záběry.</li><li><b>Tři týdny předem:</b> spusťte první reklamu a nechte ji pár dní běžet.</li><li><b>Dva týdny předem:</b> přidejte další videa a rozpočet.</li><li><b>Poslední tři dny:</b> jen připomínka, dokdy se dá objednat.</li></ul>
<p>Co natočit, máme připravené pro <a href="/valentyn-na-instagramu/">Valentýna</a>, <a href="/velikonoce-na-instagramu/">Velikonoce</a>, <a href="/den-matek-na-instagramu/">Den matek</a> a <a href="/vanocni-reklama-na-facebooku/">Vánoce</a>.</p>
<h2>Nemusíte využít všechno</h2>
<p>Vyberte si čtyři až šest dní, které k vám opravdu patří. Květinářství má Den žen, Valentýna a Den matek. Autoservis má jarní a podzimní přezouvání. Příspěvek ke Dni pizzy od účetní nikomu nechybí.</p>''',
     [('Kdy jsou Velikonoce 2027?', 'Velký pátek 26. března, Velikonoční pondělí 29. března. Je to nezvykle brzy, natočeno mějte už v únoru.'), ('Kdy je Den matek 2027?', 'V neděli 9. května. Vouchery a květiny se vyplatí nabízet od 20. dubna.'), ('Kdy je Black Friday 2027?', 'V pátek 26. listopadu.')],
     videos=[], kind='seznam', label='Marketingový kalendář 2027', updated=U, published=PUB, alt='en/social-media-calendar-2027', rel=['kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky', 'valentyn-na-instagramu', 'vanocni-reklama-na-facebooku'])
page('social-media-calendar-2027', 'Social Media and Marketing Calendar 2027: Free Download | Reklo',
     'Free 2027 social media and marketing calendar for small businesses: US holidays with weekdays, when to start each campaign, ready for Google and Apple.',
     'Social media calendar 2027', 'The main dates in 2027 for a small business in the US, with the weekday and when to start thinking about them. In 2027 Valentine’s Day and the Super Bowl share one Sunday, and Easter comes early.',
     z_tabulky('us', 'en', KEN, 'en/social-media-calendar-2027') + kal(KEN, False) + '''<h2>When to start preparing</h2>
<ul><li><b>Ordinary posts as early as you can:</b> Christmas content gets the most views in October, Valentine's right after Christmas. The numbers are in our study on <a href="/en/when-to-start-posting-christmas-content/">when to start posting for holidays</a>.</li><li><b>Six weeks before:</b> decide on the offer and film.</li><li><b>Three weeks before:</b> launch the first ad and let it run for a few days.</li><li><b>Two weeks before:</b> add more videos and budget.</li><li><b>The last three days:</b> just a reminder of the order deadline.</li></ul>
<p>We have ideas on what to film for <a href="/en/valentines-day-marketing-ideas/">Valentine's Day</a>, <a href="/en/easter-marketing-ideas/">Easter</a>, <a href="/en/mothers-day-marketing-ideas/">Mother's Day</a> and <a href="/en/christmas-marketing-ideas/">Christmas</a>.</p>
<h2>You do not need all of them</h2>
<p>Pick four to six dates that really belong to you. A florist has Valentine’s Day, Easter and Mother’s Day. An auto shop has tire season in spring and fall. Nobody misses a Pizza Day post from an accountant.</p>
<h2>Not in the US?</h2>
<p>In the UK, Mother's Day is already on March 7, and in Australia, Father's Day is not until September 5. Take the calendar for your country: <a href="/en/marketing-calendar-2027-uk/">the UK and Ireland</a>, <a href="/en/marketing-calendar-2027-canada/">Canada</a> or <a href="/en/marketing-calendar-2027-australia/">Australia</a>.</p>''',
     [('When is Easter 2027?', 'Sunday, March 28. That is unusually early, so have your videos ready in February.'), ('When is Mother\'s Day 2027?', 'Sunday, May 9 in the US. Gift cards and flowers are worth promoting from April 20.'), ('When is Black Friday 2027?', 'Friday, November 26.'), ('What are the US federal holidays in 2027?', 'January 1 (New Year\'s Day), January 18 (Martin Luther King Jr. Day), February 15 (Presidents\' Day), May 31 (Memorial Day), June 19 (Juneteenth, observed June 18), July 4 (observed July 5), September 6 (Labor Day), October 11 (Columbus Day), November 11 (Veterans Day), November 25 (Thanksgiving) and December 25 (observed December 24).')],
     videos=[], kind='seznam', label='Calendar 2027: US', updated=U, published=PUB, lang='en', alt='marketingovy-kalendar-2027', rel=['when-to-start-posting-christmas-content', 'valentines-day-marketing-ideas', 'christmas-marketing-ideas'])

# ---------------------------------------------------------------- rozměry
page('rozmery-na-instagram-facebook-a-tiktok', 'Rozměry na Instagram, Facebook a TikTok 2027: přehled | Reklo',
     'Rozměry příspěvků, Reels, Stories, úvodní fotky na Facebook a videa na TikTok v pixelech. S ořezem fotek, šablonami a místy, kam nepatří text.',
     'Rozměry na Instagram, Facebook a TikTok', 'Dva formáty vám pokryjí skoro všechno: 1080 × 1920 pro Reels, Stories a TikTok a 1080 × 1350 pro příspěvky. Tady je celý přehled i s místy, kam nepatří text.',
     '''<h2>Instagram</h2>
<div class="tw"><table><thead><tr><th>Kam</th><th>Rozměr v pixelech</th><th>Poměr</th><th>Na co myslet</th></tr></thead><tbody>
<tr><th>Příspěvek na výšku</th><td>1080 × 1350</td><td>4:5</td><td>Nejjistější volba i pro reklamu</td></tr>
<tr><th>Příspěvek na výšku, vyšší</th><td>1080 × 1440</td><td>3:4</td><td>Přesně odpovídá náhledu v profilu</td></tr>
<tr><th>Čtverec</th><td>1080 × 1080</td><td>1:1</td><td>V profilu se ořízne</td></tr>
<tr><th>Reels a Stories</th><td>1080 × 1920</td><td>9:16</td><td>Text držte uprostřed</td></tr>
<tr><th>Karusel</th><td>1080 × 1350</td><td>4:5</td><td>Všechny obrázky stejný poměr</td></tr>
<tr><th>Profilová fotka</th><td>320 × 320</td><td>1:1</td><td>Zobrazí se v kruhu</td></tr>
</tbody></table></div>
<p>Náhledy v profilu mají od roku 2025 poměr 3:4. Z příspěvku 4:5 se tedy na každé straně schová asi 34 pixelů a z Reels zůstane prostřední část. Nadpis na úvodním obrázku patří doprostřed.</p>
<h2>Facebook</h2>
<div class="tw"><table><thead><tr><th>Kam</th><th>Rozměr v pixelech</th><th>Poměr</th></tr></thead><tbody>
<tr><th>Příspěvek na výšku</th><td>1080 × 1350</td><td>4:5</td></tr><tr><th>Reels a Stories</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>Úvodní fotka stránky i profilu</th><td>1640 × 624</td><td>na mobilu zbude prostředních 1100</td></tr><tr><th>Úvodní fotka skupiny</th><td>1640 × 856</td><td>na mobilu se kraje oříznou</td></tr><tr><th>Obrázek události</th><td>1920 × 1005</td><td>1,91:1</td></tr><tr><th>Obrázek u odkazu</th><td>1200 × 630</td><td>1,91:1</td></tr><tr><th>Profilová fotka</th><td>320 × 320</td><td>1:1</td></tr></tbody></table></div>
<h2>TikTok a YouTube Shorts</h2>
<div class="tw"><table><thead><tr><th>Kam</th><th>Rozměr v pixelech</th><th>Poměr</th></tr></thead><tbody><tr><th>TikTok video</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>TikTok fotky</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>YouTube Shorts</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>Náhled videa na YouTube</th><td>1280 × 720</td><td>16:9</td></tr></tbody></table></div>
<h2>Kam nedávat text</h2>
<p>Přes video na výšku leží jméno profilu, popisek a tlačítka. Ve formátu 1080 × 1920 proto nechte bez textu:</p>
<div class="tw"><table><thead><tr><th></th><th>Nahoře</th><th>Dole</th><th>Po stranách</th></tr></thead><tbody><tr><th>Stories</th><td>270 pixelů</td><td>380 pixelů</td><td>65 pixelů</td></tr><tr><th>Reels a reklama v Reels</th><td>270 pixelů</td><td>670 pixelů</td><td>65 pixelů</td></tr></tbody></table></div>
<p>Zbude pás uprostřed, vysoký asi jako čtverec. Titulky patří do jeho spodní části, ne na úplný okraj videa. Kdo je dá dolů, tomu je zakryje vlastní popisek.</p>''' + sablona('sablona-reels-a-stories.png', 'Šablona pro Reels a Stories 1080 × 1920 pixelů s vyznačeným místem pro text a titulky', 'Stáhnout šablonu', 1080, 1920, '<b>Šablona pro Reels a Stories</b><p>Položte ji v Canvě nebo CapCutu jako horní vrstvu a text dejte do světlého obdélníku. Před stažením videa ji zase vypněte.</p>') + '''
<h2>Nejčastější chyby</h2>
<ul><li><b>Video na šířku s černými pruhy.</b> Natočte ho na výšku, nebo ho ořízněte na jednu osobu.</li><li><b>Fotka stažená z WhatsAppu.</b> Je zmenšená. Nahrávejte originál z telefonu.</li><li><b>Různé poměry v karuselu.</b> Všechny se oříznou podle prvního obrázku.</li></ul>
<p>Reklo dělá reklamy rovnou v 9:16 i 4:5 a karusely ve 4:5, takže nic neořezáváte.</p>''',
     [('Jaké rozměry má příspěvek na Instagram?', '1080 × 1350 pixelů, poměr 4:5. Pokud chcete, aby v profilu nic nezmizelo, použijte 1080 × 1440.'), ('Jaké rozměry má Reels?', '1080 × 1920 pixelů, poměr 9:16. V kanálu se někdy ukáže ořez 4:5 a v profilu 3:4, důležité věci proto dejte doprostřed.'), ('Jaké rozměry má úvodní fotka na Facebooku?', 'Připravte ji v 1640 × 624 pixelech a text držte ve středních 1100, na mobilu se kraje oříznou.')],
     videos=[], kind='delka', label='Rozměry na sítě', updated=U, published=PUB, alt='en/social-media-image-sizes',
     short=['Reels, Stories, TikTok a Shorts: 1080 × 1920.', 'Příspěvky a karusely: 1080 × 1350.', 'Náhled v profilu na Instagramu má poměr 3:4, nadpis dejte doprostřed.', 'U Reels nedávejte text do horních 270 a spodních 670 pixelů.'], rel=['jak-dlouhy-ma-byt-reel', 'titulky-do-videa', 'jak-natocit-reklamu-na-mobil'])
page('social-media-image-sizes', 'Instagram Reel and Post Size 2027, Plus Facebook and TikTok | Reklo',
     'Instagram Reel size, post size, Stories, Facebook cover and TikTok video dimensions in pixels, plus the safe zones where buttons won’t cover your text.',
     'Instagram, Facebook and TikTok sizes', 'Two formats cover almost everything: 1080 × 1920 for Reels, Stories and TikTok, and 1080 × 1350 for posts. Here is the full list, including the areas where your text would get covered.',
     '''<h2>Instagram Reel size and post size</h2>
<div class="tw"><table><thead><tr><th>Placement</th><th>Size in pixels</th><th>Ratio</th><th>Keep in mind</th></tr></thead><tbody>
<tr><th>Reel and Story</th><td>1080 × 1920</td><td>9:16</td><td>Keep text in the middle</td></tr>
<tr><th>Portrait post</th><td>1080 × 1350</td><td>4:5</td><td>The safest choice, also for ads</td></tr>
<tr><th>Tall portrait post</th><td>1080 × 1440</td><td>3:4</td><td>Matches the profile grid exactly</td></tr>
<tr><th>Square</th><td>1080 × 1080</td><td>1:1</td><td>Gets cropped in the grid</td></tr>
<tr><th>Carousel</th><td>1080 × 1350</td><td>4:5</td><td>Same ratio for every slide</td></tr>
<tr><th>Profile photo</th><td>320 × 320</td><td>1:1</td><td>Shown in a circle</td></tr>
</tbody></table></div>
<p>Since 2025 the profile grid uses a 3:4 ratio. A 4:5 post loses about 34 pixels on each side, and a Reel cover keeps only its middle part. Put the title in the center of the cover.</p>
<h2>Facebook</h2>
<div class="tw"><table><thead><tr><th>Placement</th><th>Size in pixels</th><th>Ratio</th></tr></thead><tbody>
<tr><th>Portrait post</th><td>1080 × 1350</td><td>4:5</td></tr><tr><th>Reels and Stories</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>Cover photo, page and profile</th><td>1640 × 624</td><td>phones show the middle 1100</td></tr><tr><th>Group cover</th><td>1640 × 856</td><td>phones crop the sides</td></tr><tr><th>Event cover</th><td>1920 × 1005</td><td>1.91:1</td></tr><tr><th>Link image</th><td>1200 × 630</td><td>1.91:1</td></tr><tr><th>Profile photo</th><td>320 × 320</td><td>1:1</td></tr></tbody></table></div>
<h2>TikTok and YouTube Shorts</h2>
<div class="tw"><table><thead><tr><th>Placement</th><th>Size in pixels</th><th>Ratio</th></tr></thead><tbody><tr><th>TikTok video</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>TikTok photos</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>YouTube Shorts</th><td>1080 × 1920</td><td>9:16</td></tr><tr><th>YouTube thumbnail</th><td>1280 × 720</td><td>16:9</td></tr></tbody></table></div>
<h2>Safe zones: where not to put text</h2>
<p>The profile name, caption and buttons sit on top of a vertical video. In a 1080 × 1920 frame, keep these areas free of text:</p>
<div class="tw"><table><thead><tr><th></th><th>Top</th><th>Bottom</th><th>Sides</th></tr></thead><tbody><tr><th>Stories</th><td>270 pixels</td><td>380 pixels</td><td>65 pixels</td></tr><tr><th>Reels and Reels ads</th><td>270 pixels</td><td>670 pixels</td><td>65 pixels</td></tr></tbody></table></div>
<p>What remains is a band in the middle, about as tall as a square. Subtitles belong in its lower part, not at the very edge of the video, or your own caption will cover them.</p>''' + sablona('reels-and-stories-template.png', 'Reels and Stories template, 1080 by 1920 pixels, with the area for text and captions marked', 'Download the template', 1080, 1920, '<b>Template for Reels and Stories</b><p>Place it as the top layer in Canva or CapCut and keep your text inside the light rectangle. Hide it before you export the video.</p>') + '''
<h2>Common mistakes</h2>
<ul><li><b>A horizontal video with black bars.</b> Film vertically or crop to one person.</li><li><b>A photo saved from WhatsApp.</b> It is shrunk. Upload the original from the phone.</li><li><b>Mixed ratios in a carousel.</b> All slides get cropped to match the first one.</li></ul>
<p>Reklo makes ads in both 9:16 and 4:5 and carousels in 4:5, so there is nothing to crop.</p>''',
     [('What size is an Instagram Reel?', '1080 × 1920 pixels, a 9:16 ratio. The feed may show a 4:5 crop and the profile a 3:4 crop, so keep the important things in the middle.'), ('What size is an Instagram post?', '1080 × 1350 pixels, a 4:5 ratio. If nothing should be cropped in your grid, use 1080 × 1440.'), ('What is the TikTok video size?', '1080 × 1920 pixels, the same as Reels, so one video works for both.'), ('What size is a Facebook cover photo?', 'Upload it at 1640 × 624 pixels and keep text in the middle 1100, because phones cut the sides.')],
     videos=[], kind='delka', label='Social media sizes', updated=U, published=PUB, lang='en', alt='rozmery-na-instagram-facebook-a-tiktok',
     short=['Reels, Stories, TikTok and Shorts: 1080 × 1920.', 'Posts and carousels: 1080 × 1350.', 'The Instagram grid is 3:4, so center the title on your cover.', 'In a Reel, keep text out of the top 270 and the bottom 670 pixels.'], rel=['how-long-should-a-reel-be', 'how-to-add-captions-to-video', 'how-to-film-an-ad-on-your-phone'])
