"""Kalendář 2027, jaro a léto: firemní Instagram, videa bez obličeje, stejné video podruhé, propagace akce. Čísla: vyzkum/seo/plan27/b.json (opakovaná videa), i.json (akce), temata.json (místní firmy) a 2 469 videí ze Snapchatu."""
from kusy import bars2, copylist, tab
from napady import reely
from pages import page, ul, ol
from rok27 import A, UKAZKY, nastroj
from rok27_3 import slova
from svatky_stranky import hity

IG_UCET = 'https://help.instagram.com/502981923235522'
IG_PUVODNI = 'https://creators.instagram.com/blog/rewarding-original-creators-on-instagram'
IG_ZKUSEBNI = 'https://help.instagram.com/1013292530224018'

# ------------------------------------------------------------------ firemní Instagram
page('firemni-instagram',
     'Firemní Instagram: jak ho založit, nastavit a rozjet | Reklo',
     'Jak založit firemní účet na Instagramu, propojit ho s Facebookem a co přidat první měsíc. Bio vám napíše generátor a prvních devět příspěvků máte v seznamu.',
     'Firemní Instagram: založení, nastavení a první měsíc',
     'Založit účet zabere deset minut. Víc rozhoduje, jestli z profilu člověk na první pohled pozná, co děláte, kde jste a jak se objednat. Níž vám generátor napíše bio, účet si krok za krokem nastavíte a dostanete seznam prvních devíti příspěvků.',
     f'''<h2>Jak založit firemní účet</h2>
{ol(['<b>Použijte firemní e-mail.</b> Když účet visí na soukromém e-mailu brigádníka, odejde jednou s ním.', '<b>Název účtu ať je jméno firmy.</b> Krátké, bez teček a čísel, když to jde.', '<b>Přepněte ho na profesionální.</b> Je to v nastavení v části Typ účtu a nástroje, zdarma a na dvě klepnutí. Potom vyberte obor a možnost Firma.', '<b>Doplňte telefon, e-mail a adresu.</b> Na profilu z nich budou tlačítka.', '<b>Zapněte dvoufázové ověření.</b> Ukradený účet se vrací těžko a dlouho.', '<b>Dejte přístup ještě někomu.</b> Přes stránku na Facebooku, ne tak, že mu řeknete heslo.'])}
<p>Máte už osobní účet, na kterém vás lidé znají? Klidně přepněte ten. Jen počítejte s tím, že {A(IG_UCET, 'soukromý účet se tím otevře všem')} a čekající žádosti o sledování se samy schválí.</p>
<h2>Firma, tvůrce, nebo osobní účet</h2>
{tab(('', 'Firma', 'Tvůrce', 'Osobní'), [('Pro koho', 'Provozovna, obchod, služby', 'Člověk, který je sám značkou: trenérka, fotograf', 'Rodinné fotky'), ('Statistiky', 'ano', 'ano', 'ne'), ('Reklama', 'ano', 'ano', 'ne'), ('Hudba', 'jen skladby povolené pro firmy', 'větší výběr, v placené reklamě ale stejná omezení', 'jen pro soukromé použití')])}
<p>Na dosah nemá typ účtu podle Instagramu vliv. Kdo váhá, ať vezme firmu. Kvůli písničkám na tvůrce nepřecházejte, <a href="/hudba-do-videa-pro-firmy/">hudba je u firem stejně ožehavá</a> a vlastní zvuk má v datech víc zhlédnutí.</p>
<h2>Bio, ze kterého je všechno jasné</h2>
{nastroj('bio', 'cs')}
<p>Heslo typu kvalita a tradice si odpusťte, má ho v biu každý druhý. Lepší je jedna věc, kterou o sobě soused říct nemůže. A do jména na profilu patří obor i město, podle něj vás najde člověk, který hledá kadeřnictví a vás ještě nezná.</p>
<h2>Jak propojit Instagram s Facebookem</h2>
{ol(['Na profilu klepněte na <b>Upravit profil</b>.', 'V části s veřejnými údaji o firmě vyberte <b>Stránka</b>.', 'Zvolte svoji stránku na Facebooku, nebo si tam rovnou založte novou.', 'Hotovo. Z počítače se to samé dělá na business.facebook.com.'])}
<p>Získáte tím jednu schránku na zprávy z obou sítí, příspěvky na dvě místa najednou a možnost pouštět reklamu ze Správce reklam. Co kde najdete, popisuje návod na <a href="/meta-business-suite/">Meta Business Suite</a>.</p>
<h2>Prvních devět příspěvků</h2>
<p>Devět proto, že zhruba tolik jich člověk uvidí najednou, když si profil otevře. Čísla u některých říkají, o kolik víc zhlédnutí měly takové příspěvky u <a href="/co-funguje-mistnim-firmam-na-socialnich-sitich/">4 198 místních firem</a>.</p>
{ol(['<b>Kdo jste.</b> Jeden záběr, jedna věta, žádný slogan.', '<b>Nejčastější zakázka i s cenou.</b> Cena zhlédnutí nebere, to jsme ověřovali.', '<b>Odpověď na dotaz, který slyšíte každý den.</b> O 27 procent víc.', '<b>Zvuk vaší práce.</b> Bez písničky, jen nůžky, pánev nebo hoblík. Vlastní zvuk přidává 18 procent.', '<b>Chyba, kterou zákazníci dělají.</b> O 14 procent víc.', '<b>Jedna rada zadarmo.</b> Taky o 14 procent víc.', '<b>Cesta od dveří k pultu.</b> Ať člověk ví, kam jde.', '<b>Co řekl zákazník.</b> Přečtěte recenzi nahlas, nebo ho natočte, když souhlasí.', '<b>Jak se objednat.</b> Tři kroky na obrazovce. Tenhle příspěvek připněte nahoru.'])}
<h2>První měsíc</h2>
{tab(('Kdy', 'Co udělat'), [('1. až 3. den', 'Profilová fotka, která je čitelná i malá, bio a tři výběry z příběhů: ceník, ukázky, objednání'), ('4. až 10. den', 'Devět prvních příspěvků, klidně dva denně'), ('3. a 4. týden', 'Dva až tři příspěvky týdně a odpověď na každou zprávu'), ('po celou dobu', 'QR kód u pokladny a odkaz v podpisu e-mailu'), ('30. den', 'Spočítejte zprávy a objednávky, ne srdíčka')])}
<p>Neděste se, když první videa uvidí pár desítek lidí. Prvního úspěchu, tedy aspoň pětinásobku obvyklých zhlédnutí, se mezi prvními pěti příspěvky dočkalo 57 procent profilů, mezi prvními dvaceti 92 procent. Celé měření je u článku o tom, <a href="/jak-casto-pridavat-prispevky/">jak často přidávat</a>.</p>
<h2>Chyby, které vidíme nejčastěji</h2>
{ul(['Na profilu chybí město, takže nikdo neví, jestli má smysl volat.', 'Všech devět příspěvků jsou letáky s textem.', 'Odkaz vede na úvodní stránku webu, kde se nedá nic objednat.', 'Na zprávu přijde odpověď za tři dny.', 'Účet má heslo jen u jednoho člověka.'])}''',
     [('Kolik stojí firemní účet na Instagramu?', 'Nic. Platí se až reklama, a tu nemusíte pouštět vůbec.'),
      ('Můžu mít osobní i firemní účet?', 'Ano. V jedné aplikaci jich může být víc a přepínáte mezi nimi podržením profilové fotky.'),
      ('Musím mít kvůli Instagramu stránku na Facebooku?', 'Na samotný účet ne. Hodí se ale, když chcete dát přístup kolegům nebo pouštět reklamu ze Správce reklam.'),
      ('Jak přepnout osobní účet na firemní?', 'V nastavení otevřete Typ účtu a nástroje a klepněte na Přepnout na profesionální účet. Příspěvky i sledující vám zůstanou.'),
      ('Snižuje firemní účet dosah?', 'Nic takového se neprokázalo. Dosah stojí na tom, jestli video lidi dokoukají a pošlou dál.')],
     videos=[], kind='navod', label='Firemní Instagram', publish='2027-04-20',
     short=['Účet založte na firemní e-mail a přepněte na profesionální, je to zdarma.', 'V biu má být obor, město, jedna věc, kterou jinde nemají, a jak se objednat.', 'Začněte devíti příspěvky, první ať řekne, kdo jste, a poslední, jak se objednat.', 'Po měsíci počítejte zprávy a objednávky, ne srdíčka.'],
     rel=['jak-ziskat-sledujici-na-instagramu', 'jak-casto-pridavat-prispevky', 'napady-na-prispevky-na-instagram'])

# ------------------------------------------------------------------ bez obličeje
OBLICEJ = [('Tvář a mluvené slovo', 'A face and speech', 58, 4, 624), ('Bez tváře, ale někdo mluví', 'No face, but someone talks', 53, 7, 225), ('Tvář, nikdo nemluví', 'A face, nobody talks', 43, 6, 265), ('Bez tváře a beze slov', 'No face and no words', 37, 6, 230)]

page('videa-bez-obliceje',
     'Videa bez obličeje: 14 nápadů a co o nich říkají data | Reklo',
     'Nechcete před kameru? Ve 2 469 videích rozhodoval víc hlas než tvář. 14 nápadů na Reels bez obličeje pro firmy a jak nahrát hlas, který se dá poslouchat.',
     'Videa bez obličeje',
     'Před kameru nemusíte. Změřili jsme videa, u kterých je známo, jak dlouho je lidé sledovali, a hlas v nich znamenal víc než tvář. Video bez obličeje, ve kterém někdo mluví, si vedlo skoro stejně dobře jako člověk před kamerou. Nejhůř dopadly němé záběry bez lidí.',
     f'''<h2>Tvář, nebo hlas?</h2>
<p>Porovnali jsme třetinu videí, u kterých lidé vydrželi nejdéle, s třetinou, u které vydrželi nejkratší dobu. Číslo říká, kolik videí z každé skupiny patřilo do té lepší. Kdyby na tom nezáleželo, vyšlo by všude padesát.</p>
{tab(('Co je ve videu', 'Do lepší třetiny patřilo', 'Kolik videí'), [(a, f'{v} % (± {c})', str(n)) for a, b, v, c, n in OBLICEJ])}
<p class="note">Krátká videa ze Snapchatu s aspoň dvěma tisíci zhlédnutími. Tvář jsme hledali na všech 2 469, řeč rozpoznávali u 1 344 z nich. Instagram ani TikTok dobu sledování nezveřejňují, na jejich videích se to změřit nedá.</p>
<p>První dva řádky dělí pět bodů a to je v mezích chyby. Mezi mluveným a němým videem bez tváře je jich šestnáct a to už náhoda nebude. Komu se nechce před kameru, ať tedy aspoň mluví.</p>
<h2>Co ukazovat místo tváře</h2>
{tab(('Co je vidět', 'Kolik videí lidi udrželo'), [('Dílna, stavba, řemeslo', '73 %'), ('Před a po', '65 %'), ('Vaření, úklid', '60 %'), ('Ruce, které něco vyrábějí', '53 %'), ('Hotové jídlo zblízka', '37 %'), ('Selfie', '29 %'), ('Krajina a výhledy', '23 %')])}
<p>V každém řádku je 41 až 84 videí, berte to tedy jako směr. Selfie je mezi nejslabšími, takže ani tvář sama nikoho neudrží. Rozhoduje, jestli se na obrazovce něco mění.</p>
<p>K podobnému závěru vedou i zhlédnutí na TikToku. Videa o zvuku práce, která mají v popisku ASMR nebo „satisfying“, jich měla o 19 procent víc než ostatní příspěvky stejného profilu. Návody o 13 procent víc a lidé si je o 37 procent častěji ukládali.</p>
<h2>14 nápadů na Reels bez obličeje</h2>
<h3>Ruce a práce</h3>
{reely([('Od nuly do hotového', 'Prázdný stůl a první kus materiálu', 'Pět kroků, každý dvě vteřiny', 'Hotová věc a kolik stála'), ('Zvuk dílny', 'Hoblík, pánev nebo nůžky hodně zblízka', 'Tři různé zvuky, žádná hudba', 'Ticho a hotová práce'), ('Oprava, kterou nikdo nechtěl', 'Rozbitá věc v ruce', 'Co bylo uvnitř a proč to nešlo', 'Zapnuto a funguje'), ('Balení objednávky', 'Štítek se jménem města', 'Co do krabice jde a proč', 'Zalepeno, odnáší se')], True)}
<h3>Věci a místa</h3>
{reely([('Cesta ke stolu', 'Klika a dveře', 'Pohled vašima očima od vchodu až k oknu', 'Sednete si a přijde káva'), ('Jedno místo celý den', 'Prázdno v sedm ráno', 'Stejný záběr každé dvě hodiny', 'Plno a zase prázdno'), ('Levné proti pořádnému', 'Dvě stejné věci vedle sebe', 'Ohnout, polít, zatížit', 'Která vydržela'), ('Co je v ceně', 'Prázdný stůl a částka', 'Věci přibývají jedna po druhé', 'Všechno pohromadě')], True)}
<h3>Jen hlas</h3>
{reely([('Dotaz ze zprávy', 'Snímek dotazu bez jména', 'Vaše odpověď, na obraze ukazujete, o čem mluvíte', 'Jedna věta, co má udělat'), ('Tři věci, než zavoláte', '„Než zavoláte topenáře.“', 'Ruce ukazují každou z nich', 'Kdy už volat máte'), ('Příběh jedné zakázky', 'Nejhorší fotka, kterou vám kdo poslal', 'Vyprávíte, co následovalo', 'Fotka po')], True)}
<h3>Text a papír</h3>
{reely([('Ruka píše', 'Fixa a první slovo', 'Odpověď ve třech řádcích', 'Podtržený výsledek'), ('Účet pod lupou', 'Skutečný účet, jména zakrytá', 'Co která položka znamená', 'Kolik z toho vám zůstane'), ('Pravda, nebo ne', 'Tvrzení, které všichni znají', 'Zkouška před kamerou', 'Verdikt jedním slovem')], True)}
<h2>Jak nahrát hlas</h2>
{ul(['Nahrávejte telefonem dvacet centimetrů od úst, v autě nebo ve skříni s oblečením. Tam se to neozývá.', 'Neříkejte to z papíru. Přečtěte si větu, zvedněte oči a řekněte ji znovu po svém.', 'První věta začne hned s obrazem. Žádné dobrý den.', 'Nechte pod hlasem slabě znít i místo, kde to točíte.', 'Přidejte titulky, spousta lidí se dívá potichu.', 'Umělý hlas zkuste až potom. Vlastní zvuk je to nejjistější, co jsme místním firmám naměřili, a stojí nula korun.'])}
<h2>Co se rozjelo jiným firmám bez tváře</h2>
<p>{UKAZKY['cs']}</p>
{hity('novyrok', 'cs', [('Jen výrobek, nebo jen místnost', 'Horká čokoláda s opečeným marshmallow, osm vteřin. A pomalý záběr prázdné posilovny, u kterého všechno podstatné stojí v popisku.', [0, 1])])}
{hity('poukaz', 'cs', [('Jídlo zblízka', 'Burger s cibulovými kroužky a nic jiného. Čtrnáct vteřin a odkaz na dárkové poukazy.', [1])])}
{hity('akce', 'cs', [('Kotě na podložce', 'Útulek zval na jógu s koťaty. Cena a čas stojí v popisku, na videu jsou jen nohy na podložce a kotě.', [0])])}
<h2>Kdy tvář přece jen pomůže</h2>
<p>Tam, kde si lidé kupují vás. Makléř, trenérka, kadeřnice nebo zubař prodávají důvěru a tu ruce nepředají. Nemusíte hned mluvit do kamery. Začněte rukama, potom přidejte hlas, potom záběr zezadu při práci a jednou se na vteřinu otočte. Víc než vteřinu na první pokus nikdo nechce.</p>''',
     [('Můžou být videa bez obličeje úspěšná?', 'Ano. Když v nich někdo mluví, udržela lidi v našem měření skoro stejně často jako videa s tváří.'),
      ('Je lepší mluvit, nebo psát text na obraz?', 'Obojí. Hlas drží pozornost a krátký titulek chytí ty, kdo mají vypnutý zvuk.'),
      ('Můžu použít umělý hlas?', 'Můžete, na většině sítí ale zní stejně jako tisíc dalších videí. Zkuste nejdřív svůj.'),
      ('Musím mít souhlas lidí, kteří se mihnou v záběru?', 'Když je jde poznat, zeptejte se jich. U videí bez tváří tahle starost odpadá, to je další jejich výhoda.')],
     videos=[], kind='seznam', label='Videa bez obličeje', publish='2027-05-04', alt='en/faceless-reels',
     short=['Důležitější než tvář je hlas: němá videa bez lidí dopadla nejhůř.', 'Ukazujte práci, při které se něco mění. Selfie ani výhled lidi neudrží.', 'Hlas nahrajte telefonem v autě, bez papíru a bez pozdravu.', 'Tvář se vyplatí tam, kde si lidé kupují přímo vás.'],
     rel=['jak-natocit-reels', 'napady-na-reels', 'jak-zacit-reklamni-video'])

page('faceless-reels',
     'Faceless Reels for Business: 14 Ideas and What Data Says | Reklo',
     'Hate being on camera? In 2,469 videos, a voice mattered more than a face. 14 faceless Reels ideas for small businesses, plus how to record a voiceover.',
     'Faceless Reels for business',
     'You do not have to be on camera. We measured videos with known watch time, and a voice meant more than a face. A faceless video with someone talking did almost as well as a person on camera. Silent shots with nobody in them did worst.',
     f'''<h2>A face or a voice?</h2>
<p>We compared the third of videos people watched longest with the third they left fastest. The number shows how many videos in each group belonged to the better third. If it made no difference, every row would say fifty.</p>
{tab(('What is in the video', 'In the better third', 'Videos'), [(b, f'{v}% (± {c})', str(n)) for a, b, v, c, n in OBLICEJ])}
<p class="note">Short Snapchat videos with at least two thousand views. We looked for a face in all 2,469 and for speech in 1,344 of them. Instagram and TikTok do not publish watch time, so it cannot be measured there.</p>
<p>The first two rows are five points apart, which is within the margin of error. Talking and silent faceless videos are sixteen apart, and that is hardly luck. If you do not want to be seen, at least be heard.</p>
<h2>What to show instead of a face</h2>
{tab(('What people see', 'Videos that kept them watching'), [('Workshop, construction, trades', '73%'), ('Before and after', '65%'), ('Cooking, cleaning', '60%'), ('Hands making something', '53%'), ('Finished food up close', '37%'), ('Selfies', '29%'), ('Landscapes and views', '23%')])}
<p>Each row holds 41 to 84 videos, so read it as a direction. Selfies are near the bottom, which means a face alone keeps nobody. What counts is whether something changes on screen.</p>
<p>TikTok views point the same way. Videos about the sound of work, with ASMR or "satisfying" in the caption, got 19 percent more views than other posts of the same profile. How-to videos got 13 percent more, and people saved them 37 percent more often.</p>
<h2>14 faceless Reels ideas</h2>
<h3>Hands and work</h3>
{reely([('From nothing to done', 'An empty table and the first piece of material', 'Five steps, two seconds each', 'The finished thing and what it cost'), ('The sound of the shop', 'A plane, a pan or scissors, very close', 'Three different sounds, no music', 'Silence and the finished job'), ('The repair nobody wanted', 'A broken thing in your hand', 'What was inside and why it failed', 'It turns on'), ('Packing an order', 'A label with a city name', 'What goes in the box and why', 'Taped up and carried out')], False)}
<h3>Things and places</h3>
{reely([('The walk to your table', 'A handle and a door', 'Through your eyes from the entrance to the window', 'You sit down and coffee arrives'), ('One spot, all day', 'Empty at seven in the morning', 'The same shot every two hours', 'Full, then empty again'), ('Cheap versus proper', 'Two of the same thing side by side', 'Bend it, soak it, load it', 'Which one survived'), ('What the price includes', 'An empty table and a number', 'Things appear one by one', 'Everything together')], False)}
<h3>Just a voice</h3>
{reely([('A question from your inbox', 'The message without the name', 'You answer and show what you mean', 'One sentence on what to do'), ('Three things before you call', '"Before you call a plumber."', 'Hands show each of them', 'When you really should call'), ('The story of one job', 'The worst photo anyone ever sent you', 'You tell what happened next', 'The photo after')], False)}
<h3>Text and paper</h3>
{reely([('A hand with a marker', 'The first word on paper', 'The answer in three lines', 'The result, underlined'), ('A bill explained', 'A real bill, names covered', 'What each line means', 'What you get to keep'), ('True or not', 'A claim everybody knows', 'You test it on camera', 'The verdict in one word')], False)}
<h2>How to record a voiceover</h2>
{ul(['Hold the phone eight inches from your mouth, in a car or a closet full of clothes. No echo there.', 'Do not read it out. Look at the sentence, look up and say it your way.', 'The first sentence starts with the picture. No hello.', 'Leave the sound of the place quietly under your voice.', 'Add captions, many people watch with the sound off.', 'Try an AI voice last. Original sound is the safest win we measured for local businesses, and it costs nothing.'])}
<h2>Faceless posts that took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('novyrok', 'en', [('Just the product, just the room', 'A s\'more hot chocolate, eight seconds. And a slow shot of an empty gym with everything important in the caption.', [0, 1])])}
{hity('poukaz', 'en', [('Food up close', 'A burger with onion rings and nothing else. Fourteen seconds and a pointer to gift cards.', [1])])}
{hity('akce', 'en', [('A kitten on a mat', 'A shelter invited people to kitten yoga. The price and time are in the caption, the video only shows feet on a mat and a kitten.', [0])])}
<h2>When a face does help</h2>
<p>When people are buying you. Agents, trainers, stylists and dentists sell trust, and hands cannot carry that. You do not have to talk to the camera right away. Start with your hands, add your voice, then a shot from behind while you work, and one day turn around for a second.</p>''',
     [('Can faceless Reels be successful?', 'Yes. With someone talking, they kept people watching almost as often as videos with a face in our measurement.'),
      ('Is it better to talk or to put text on screen?', 'Do both. A voice holds attention and a short title catches people who watch on mute.'),
      ('Can I use an AI voice?', 'You can, but it sounds like a thousand other videos. Try your own first.'),
      ('What do I need to film faceless videos?', 'A phone, a window for light and something to lean the phone on. A mug works.')],
     videos=[], kind='seznam', label='Faceless Reels', publish='2027-05-11', lang='en', alt='videa-bez-obliceje',
     short=['A voice matters more than a face: silent videos without people did worst.', 'Show work where something changes. Selfies and views keep nobody.', 'Record your voice in the car, without a script and without a hello.', 'Show your face where people are buying you.'],
     rel=['how-to-make-reels-for-business', 'reels-ideas-for-business', 'video-ad-hooks'])

# ------------------------------------------------------------------ stejné video podruhé
OPAK = [('tentýž den', 'the same day', -3, -9, 51, 1557), ('do týdne', 'within a week', 16, 0, 45, 3286), ('týden až měsíc', 'a week to a month', 13, -3, 45, 3056), ('1 až 3 měsíce', '1 to 3 months', 45, -11, 37, 1320), ('3 až 12 měsíců', '3 to 12 months', 91, -2, 22, 479)]
PRVNI = [('míň než polovina obvyklých', 'less than half of the usual', -24, 67), ('polovina až obvyklé', 'half to the usual', -15, 49), ('obvyklé až dvojnásobek', 'the usual to double', 0, 36), ('dvakrát až pětkrát víc', 'two to five times more', 9, 25), ('víc než pětkrát', 'over five times more', 26, 8)]
zn = lambda v, l: (f'{v:+d}'.replace('-', '−') if v else '0') + (' %' if l == 'cs' else '%')

page('stejne-video-znovu',
     'Můžu dát stejné video na Instagram dvakrát? Data | Reklo',
     'Můžu přidat stejné video dvakrát? V 10 704 případech dopadl druhý pokus jako běžný příspěvek. Kalkulačka, co čekat, kdy video opakovat a co na něm změnit.',
     'Můžu přidat stejné video podruhé?',
     'Můžete a nic se nestane. Našli jsme 10 704 případů, kdy stejný profil přidal stejné video dvakrát, a druhý pokus většinou dopadl jako jeho běžný příspěvek. Hit se ale nezopakoval skoro nikomu. Spočítejte si, co čekat od toho vašeho.',
     f'''<h2>Co čekat podruhé</h2>
{nastroj('znovu', 'cs')}
<h2>Jak dopadly dvojice podle odstupu</h2>
{tab(('Kdy znovu', 'Poprvé', 'Podruhé', 'Podruhé líp', 'Dvojic'), [(a, zn(x, 'cs'), zn(y, 'cs'), f'{p} %', f'{n:,}'.replace(',', ' ')) for a, b, x, y, p, n in OPAK])}
<p class="note">Zhlédnutí proti tomu, co je pro stejný profil obvyklé. Za stejné video považujeme příspěvek téhož profilu se shodným popiskem a stejnou délkou. Data jsou z TikToku.</p>
<p>Po měsících vypadá druhý pokus jako propad, to ale klame. Po půl roce lidé vytahují hlavně to, co se jim tehdy povedlo. Část každého hitu je štěstí a to se na druhý pokus nesejde. Za opakování se tedy netrestá, jen se nedá opakovat náhoda.</p>
<h2>Záleží na tom, jak dopadlo poprvé</h2>
{tab(('Poprvé mělo', 'Podruhé proti běžnému příspěvku', 'Podruhé víc než poprvé'), [(a, zn(y, 'cs'), f'{p} %') for a, b, y, p in PRVNI])}
<p>Dvojice s odstupem aspoň týdne. Propadák má tedy dvě šance ze tří, že podruhé dopadne líp, i když na běžný příspěvek většinou nedosáhne. Video, které mělo pětinásobek, se zlepšilo jen v osmi případech ze sta.</p>
<h2>Kdy video pustit znovu</h2>
{ul(['<b>Poprvé vás sledovalo dvě stě lidí a dneska dva tisíce.</b> Skoro nikdo z nich ho neviděl.', '<b>Věc platí pořád.</b> Odpověď na dotaz, návod, jak se objednat.', '<b>Vrátila se sezona.</b> Loňské video o zimních gumách je letos zase aktuální.', '<b>Slabý začátek, dobrý zbytek.</b> Vyměňte první dvě vteřiny a zkuste to znovu.', '<b>Nemáte co přidat.</b> Osvědčené video je lepší než přání hezkého pondělí.'])}
<h2>Co na něm změnit</h2>
{ol(['<b>První dvě vteřiny.</b> Začněte záběrem, který byl původně uprostřed.', '<b>Nadpis.</b> Místo tvrzení otázka, nebo naopak.', '<b>Délka.</b> Vystřihněte jeden záběr, který nikomu nebude chybět.', '<b>Popisek a úvodní obrázek.</b> Ať stálí sledující nemají pocit, že jste se spletli.'])}
<p>Úplně stejnou kopii radši nedávejte. Instagram v roce 2024 oznámil, že z totožných příspěvků doporučuje cizím lidem jen ten původní. Míří tím na účty, které přebírají cizí videa, a ty od dubna 2026 {A(IG_PUVODNI, 'nedoporučuje vůbec')}. Upravenou verzí mu nedáte důvod se plést.</p>
<h2>Stejné video na Instagram, TikTok i Facebook</h2>
<p>Tam opakování nevadí vůbec, diváci jsou z velké části jiní. Nahrajte ale všude původní soubor. Video stažené z TikToku má v rohu jeho značku a Instagram takové dál moc nenabízí. Popisek a zvuk vyberte v každé aplikaci zvlášť.</p>
<h2>Vyzkoušejte dvě verze na cizích lidech</h2>
<p>Instagram má {A(IG_ZKUSEBNI, 'zkušební Reels')}. Uvidí je jen lidé, kteří vás nesledují, takže stálé zákazníky stejným videem neobtěžujete. S profesionálním účtem k tomu potřebujete aspoň dvě stě sledujících, s osobním tisíc. Pusťte dvě verze s jiným začátkem a tu lepší potom ukažte všem.</p>
<h2>Když se video povedlo</h2>
<p>Nekopírujte ho, pokračujte v něm. Druhý a další díl má v našich datech o 7 procent víc zhlédnutí než běžný příspěvek. Odpovězte videem na nejlepší komentář, ukažte, co se stalo potom, nebo natočte totéž s jiným zákazníkem.</p>''',
     [('Trestá Instagram za stejné video dvakrát?', 'V datech žádný trest vidět není, druhé pokusy dopadly zhruba jako běžné příspěvky. Cizím lidem ale Instagram z totožných příspěvků nabízí jen původní, proto něco změňte.'),
      ('Za jak dlouho můžu video přidat znovu?', 'Klidně za týden. Čísla se mezi týdnem a měsícem skoro neliší. Kvůli stálým sledujícím bývá příjemnější počkat aspoň měsíc.'),
      ('Mám smazat staré video, než přidám nové?', 'Nemusíte. Smazáním přijdete o zhlédnutí, komentáře a uložení, která už máte.'),
      ('Můžu stejné video dát do reklamy?', 'Ano a u videa, které se povedlo, to je nejlepší nápad. V reklamě si diváky platíte, na štěstí tam tolik nezáleží.')],
     videos=[], kind='studie', label='Stejné video podruhé', publish='2027-05-18', alt='en/repost-the-same-video',
     short=['Druhý pokus dopadne většinou jako běžný příspěvek, za opakování se netrestá.', 'Hit se nezopakuje: videa s pětinásobkem se zlepšila jen v 8 případech ze 100.', 'Změňte první dvě vteřiny, nadpis a délku.', 'Místo kopie hitu natočte druhý díl, ten má o 7 procent víc.'],
     rel=['shadowban', 'jak-casto-pridavat-prispevky', 'jak-zacit-reklamni-video'])

page('repost-the-same-video',
     'Can You Repost the Same Reel or TikTok? 10,704 Cases | Reklo',
     'Yes, you can repost the same Reel. We found 10,704 videos posted twice and the second one usually did like a normal post. What to expect and what to change.',
     'Can you repost the same video on Instagram or TikTok?',
     'You can, and nothing bad happens. We found 10,704 cases where a profile posted the same video twice, and the second one usually did like any normal post. Almost nobody repeated a hit, though. See what to expect from yours.',
     f'''<h2>What to expect the second time</h2>
{nastroj('znovu', 'en')}
<h2>Results by the time between posts</h2>
{tab(('Posted again', 'First time', 'Second time', 'Second did better', 'Pairs'), [(b, zn(x, 'en'), zn(y, 'en'), f'{p}%', f'{n:,}') for a, b, x, y, p, n in OPAK])}
<p class="note">Views compared with what is usual for the same profile. We count two posts as the same video when the profile, the caption and the length match. The data is from TikTok.</p>
<p>After a few months the second try looks like a crash, but that is misleading. Half a year later people mostly bring back what worked. Part of every hit is luck, and luck does not show up twice. You are not punished for repeating, you just cannot repeat chance.</p>
<h2>It depends on how the first one did</h2>
{tab(('The first one got', 'The second against a usual post', 'Second beat the first'), [(b, zn(y, 'en'), f'{p}%') for a, b, y, p in PRVNI])}
<p>Pairs at least a week apart. A flop has two chances in three of doing better the second time, even if it rarely reaches a normal post. Videos with over five times the usual views improved only eight times in a hundred.</p>
<h2>When to post it again</h2>
{ul(['<b>You had two hundred followers then and two thousand now.</b> Almost none of them saw it.', '<b>It is still true.</b> An answer, a how-to, how to book.', '<b>The season is back.</b> Last year\'s video about winter tires is news again.', '<b>A weak start, a good rest.</b> Swap the first two seconds and try again.', '<b>You have nothing to post.</b> A proven video beats "Happy Monday".'])}
<h2>What to change</h2>
{ol(['<b>The first two seconds.</b> Open with a shot that used to be in the middle.', '<b>The title.</b> Turn a statement into a question, or the other way around.', '<b>The length.</b> Cut one shot nobody will miss.', '<b>The caption and the cover.</b> So your regulars do not think you made a mistake.'])}
<p>Do not post an exact copy. In 2024 Instagram announced that out of identical posts it recommends only the original to new people. The target is accounts that take videos from others, and since April 2026 it {A(IG_PUVODNI, 'does not recommend those at all')}. An edited version gives it no reason to get confused.</p>
<h2>The same video on Instagram, TikTok and Facebook</h2>
<p>That is no problem at all, because the viewers are mostly different. Upload the original file everywhere, though. A video downloaded from TikTok carries its logo, and Instagram shows those to fewer people. Pick the caption and the sound in each app.</p>
<h2>Test two versions on strangers</h2>
<p>Instagram has {A(IG_ZKUSEBNI, 'trial Reels')}. Only people who do not follow you see them, so your regulars do not get the same video twice. A professional account needs at least two hundred followers for that, a personal one a thousand. Run two versions with different openings and share the better one with everybody.</p>
<h2>When a video did well</h2>
<p>Do not copy it, continue it. Part two and later parts get 7 percent more views than a usual post in our data. Reply to the best comment with a video, show what happened next or film the same thing with another customer.</p>''',
     [('Does Instagram punish you for reposting the same Reel?', 'We see no penalty in the data, second tries did about as well as normal posts. Instagram does recommend only the original of two identical posts, so change something.'),
      ('How long should I wait before reposting?', 'A week is fine. The numbers barely differ between a week and a month. Waiting a month is nicer to your regulars.'),
      ('Should I delete the old Reel first?', 'No need. You would lose the views, comments and saves it already has.'),
      ('Can I use the same video as an ad?', 'Yes, and for a video that did well it is the best idea of all. In ads you pay for the viewers, so luck matters less.')],
     videos=[], kind='studie', label='Reposting the same video', publish='2027-05-25', lang='en', alt='stejne-video-znovu',
     short=['A second try usually does like a normal post, there is no penalty.', 'Hits do not repeat: videos with five times the usual views improved in only 8 cases of 100.', 'Change the first two seconds, the title and the length.', 'Film part two instead of copying a hit, it gets 7 percent more views.'],
     rel=['am-i-shadowbanned', 'how-often-should-you-post', 'video-ad-hooks'])

# ------------------------------------------------------------------ propagace akce
AKCE = [('Jídlo a pití', 'Food and drinks', 17, 6), ('Děti a rodina', 'Kids and family', 15, 7), ('Konkrétní cena', 'A price', 14, 8), ('„Dnes večer“', '"Tonight"', 9, 12), ('Živá hudba', 'Live music', 8, 9), ('Zdarma', '"Free"', 6, 7), ('Vstupenky', 'Tickets', 3, 6), ('„Zítra“', '"Tomorrow"', 2, 11), ('„Tento víkend“', '"This weekend"', -8, 7), ('Odkaz v biu', '"Link in bio"', -10, 10), ('„Přijďte“, „přidejte se“', '"Join us", "come out"', -25, 7), ('Ohlédnutí za akcí', 'A recap', -25, 21)]

page('jak-propagovat-udalost',
     'Jak propagovat událost na Facebooku a Instagramu: plán | Reklo',
     'Plán propagace akce podle data ke stažení. Jak založit událost na Facebooku, kdy pustit reklamu a o čem psát podle 12 469 příspěvků. Výzva přijďte škodí.',
     'Jak propagovat akci na Facebooku a Instagramu',
     'Nepište lidem, ať přijdou. Napište, co si dají, co to stojí a co tam budou dělat děti. Ve 12 469 příspěvcích o akcích měly tyhle tři věci nejvíc zhlédnutí, zatímco výzva „přijďte“ jich čtvrtinu ubrala. Zadejte datum a dostanete plán, co kdy udělat.',
     f'''<h2>Plán propagace podle data</h2>
{nastroj('akce', 'cs')}
<h2>O čem psát, aby si toho lidé všimli</h2>
{slova('cs', 12469, 6134, *AKCE)}
<p>„Přijďte mezi nás“ zajímá pořadatele. Člověka zajímá, jestli se tam nají, jestli může vzít děti a kolik ho to bude stát. Nejkratším videím, do deseti vteřin, se navíc dařilo o 12 procent líp, než je u akcí průměr.</p>
<p>Akce mají ještě jednu výhodu. Lidé je o 18 procent častěji posílají dál, protože nikdo nechce jít sám. Dejte jim tedy něco, co se dá přeposlat: krátké video s datem na obrazovce.</p>
<h2>Jak založit událost na Facebooku</h2>
{ol(['Přepněte se na firemní stránku, ne na svůj osobní profil.', 'Otevřete <b>Události</b> a klepněte na <b>Vytvořit událost</b>.', 'Vyplňte název, začátek, konec a přesnou adresu. Název krátký, bez vykřičníků.', 'Do popisu dejte na první řádek cenu a pro koho to je. Zbytek si rozklikne málokdo.', 'Přidejte <b>spolupořadatele</b>: kapelu, sál, sousední kavárnu. Událost se objeví i jim.', 'Vložte odkaz na vstupenky nebo telefon na rezervaci.', 'Nahrajte místo letáku fotku nebo video z minula.'])}
<p>Potom ji už jen živte. Na nové příspěvky v události Facebook upozorní ty, kdo dali, že přijdou nebo že je to zajímá.</p>
<h2>Reklama na akci</h2>
{ul(['<b>Tři týdny předem.</b> Dřív si lidé nic neplánují, později už něco mají.', '<b>Okruh podle toho, odkud opravdu dojedou.</b> Na koncert třicet kilometrů, na dětské dopoledne pět.', '<b>Cíl podle toho, co chcete.</b> Prodej vstupenek, zprávy, nebo zájem o událost. Pouhá zhlédnutí sál nezaplní.', '<b>Dvě videa, ne jedno.</b> Jedno o jídle a jedno o programu. Po čtyřech dnech nechte běžet to, na které lidé klikají.', '<b>Poslední tři dny</b> přidejte rozpočet a na obraz dejte, kolik zbývá míst.'])}
<p>Jak reklamu nastavit, máme v návodu na <a href="/jak-udelat-reklamu-na-facebooku/">reklamu na Facebooku</a>. Tlačítko Propagovat událost je rychlejší, nastavit se v něm ale dá míň věcí.</p>
<h2>Co musí být v každé pozvánce</h2>
{tab(('Otázka', 'Takhle'), [('Kdy', 'Sobota 21. srpna od dvou do osmi'), ('Kde', 'Dvorek za hospodou U Lípy, vchod z Dlouhé'), ('Za kolik', 'Vstup volný, klobása 95 Kč'), ('Pro koho', 'Pro rodiny, skákací hrad do čtyř'), ('Co když', 'Když bude pršet, jsme uvnitř')])}
<h2>Co se rozjelo jiným</h2>
<p>{UKAZKY['cs']}</p>
{hity('akce', 'cs', [('Kotě místo plakátu', 'Útulek v Tacomě pořádal jógu s koťaty. Sedm vteřin, jedno kotě na podložce a lidé to poslali dál devadesáttisíckrát.', [0]), ('Zákaznice s obřím hrnkem', 'Zmrzlinárna vyhlásila večer, kdy vám zmrzlinou naplní váš vlastní hrnek. Na videu je jen to, jak ho plní. Den a čas stojí v popisku.', [1])])}
<h2>Texty ke zkopírování</h2>
{copylist(['Sobota od dvou. Klobása 95, limonáda 40, skákací hrad zdarma.', 'Kapela začíná v osm, kuchyň zavírá v deset. Plánujte podle hladu.', 'Zbývá čtrnáct míst a dva z nich jsou u okna.', 'Psi vítáni, kočky spíš ne.', 'Kdyby pršelo, jsme uvnitř a je tam tepleji.', 'Zaparkujete u hřiště, odtud je to tři minuty pěšky.', 'Dílna pro děti od šesti let. Vyrobí si ptačí budku a odnesou si ji domů.', 'Letos naposledy venku. Potom zase až v květnu.'], 'cs')}
<h2>Den po akci</h2>
<p>Fotky z akce potěší ty, kdo tam byli, nové lidi moc nezajímají. V datech měla ohlédnutí o čtvrtinu míň zhlédnutí. Dejte je tedy do příběhů a do události, poděkujte jménem těm, kdo pomohli, a hned napište datum příště. Na místě vyvěste, že se fotí, a u dětí se zeptejte rodičů.</p>''',
     [('Jak dlouho předem propagovat akci?', 'Událost založte šest týdnů předem, první video dejte čtyři týdny předem a reklamu pusťte tři týdny předem. Přesná data vám dá plán na téhle stránce.'),
      ('Kolik stojí propagace události na Facebooku?', 'Založení nic. Na reklamu pro malou místní akci počítejte aspoň dvě stě korun denně po tři týdny, míň se na okolí sotva projeví.'),
      ('Kolik lidí ze zájemců doopravdy přijde?', 'Méně, než kolik jich klikne. Zájem není slib. Přesnější číslo dá prodej vstupenek nebo rezervace.'),
      ('Je lepší událost, nebo obyčejný příspěvek?', 'Obojí. Událost připomene datum těm, kdo se přihlásili. Nové lidi přivede video.')],
     videos=[], kind='navod', label='Propagace akce', publish='2027-06-15', alt='en/how-to-promote-an-event-on-social-media',
     short=['Mluvte o jídle, dětech a ceně. Výzva „přijďte“ ubrala čtvrtinu zhlédnutí.', 'Událost šest týdnů předem, první video čtyři a reklama tři.', 'Přidejte spolupořadatele, ať pozvánku uvidí i jejich lidé.', 'Poslední dny ukazujte, kolik zbývá míst.'],
     rel=['jak-udelat-reklamu-na-facebooku', 'propagovat-prispevek', 'bar-na-instagramu'])

page('how-to-promote-an-event-on-social-media',
     'How to Promote an Event on Social Media: Plan and Data | Reklo',
     'Enter your date and get a promotion plan. What to say about an event according to 12,469 posts, how to set up a Facebook event and when to start ads.',
     'How to promote an event on social media',
     'Do not tell people to come. Tell them what they will eat, what it costs and what the kids will do. In 12,469 posts about events those three got the most views, while "join us" cost a quarter of them. Enter your date and get a plan with every step.',
     f'''<h2>Your promotion plan</h2>
{nastroj('akce', 'en')}
<h2>What to talk about</h2>
{slova('en', 12469, 6134, *AKCE)}
<p>"Join us" matters to the organizer. People want to know if there is food, if they can bring the kids and what it will cost them. Very short videos, up to ten seconds, also did 12 percent better than the average event post.</p>
<p>Events have one more advantage. People share them 18 percent more often, because nobody wants to go alone. So give them something easy to send: a short video with the date on the screen.</p>
<h2>How to create a Facebook event</h2>
{ol(['Switch to your business Page, not your personal profile.', 'Open <b>Events</b> and tap <b>Create event</b>.', 'Fill in the name, start, end and exact address. Keep the name short and skip the exclamation marks.', 'Put the price and who it is for in the first line of the description. Few people open the rest.', 'Add <b>co-hosts</b>: the band, the venue, the cafe next door. Their followers will see it too.', 'Add a ticket link or a phone number for reservations.', 'Use a photo or video from last time instead of a flyer.'])}
<p>After that, keep it alive. Facebook notifies people who clicked Going or Interested when you post in the event.</p>
<h2>Ads for an event</h2>
{ul(['<b>Three weeks ahead.</b> Earlier, people do not plan. Later, they have plans.', '<b>A radius people will really travel.</b> Twenty miles for a concert, three for a kids\' morning.', '<b>The goal you need.</b> Ticket sales, messages or event responses. Views alone will not fill a room.', '<b>Two videos, not one.</b> One about the food and one about the program. After four days keep the one people click.', '<b>In the last three days</b> raise the budget and show how many spots are left.'])}
<p>Our guide on <a href="/en/how-to-make-a-facebook-ad/">making a Facebook ad</a> shows the setup. The Boost event button is faster, but it gives you fewer settings.</p>
<h2>What every invitation needs</h2>
{tab(('Question', 'Like this'), [('When', 'Saturday, August 21, 2 to 8 PM'), ('Where', 'The yard behind Miller\'s, enter from Oak Street'), ('How much', 'Free entry, brisket sandwich $11'), ('Who it is for', 'Families, bounce house until 4'), ('What if', 'If it rains, we are inside')])}
<h2>What took off for others</h2>
<p>{UKAZKY['en']}</p>
{hity('akce', 'en', [('A kitten instead of a flyer', 'A shelter in Tacoma hosted kitten yoga. Seven seconds, one kitten on a mat, and people sent it on 90,000 times.', [0]), ('A customer with a giant cup', 'An ice cream shop announced a night when it fills your own cup with ice cream. The video only shows the filling. The day and time are in the caption.', [1])])}
<h2>Captions to copy</h2>
{copylist(['Saturday from 2. Brisket sandwich $11, lemonade $4, bounce house free.', 'The band starts at 8 and the kitchen closes at 10. Plan around your appetite.', 'Fourteen spots left, two of them by the window.', 'Dogs welcome. Cats asked not to come.', 'If it rains we move inside, where it is warmer anyway.', 'Park at the ball field, it is a three-minute walk.', 'Kids six and up build a birdhouse and take it home.', 'Last one outside this year. The next one is in May.'], 'en')}
<h2>The day after</h2>
<p>Photos from the event please people who were there, but new people hardly care. Recaps got a quarter fewer views in our data. Put them in stories and in the event, thank the people who helped by name and announce the next date right away. Post a sign that you are taking photos, and ask parents before you film kids.</p>''',
     [('How far in advance should I promote an event?', 'Create the event six weeks ahead, post the first video four weeks ahead and start ads three weeks ahead. The plan on this page gives you exact dates.'),
      ('How much does it cost to promote a Facebook event?', 'Creating it is free. For ads for a small local event, plan at least $10 a day for three weeks.'),
      ('How many interested people will show up?', 'Fewer than the number that clicked. Interest is not a promise. Tickets or reservations give you a better count.'),
      ('Should I make an event or a regular post?', 'Both. The event reminds people who signed up. The video brings new ones.')],
     videos=[], kind='navod', label='Promoting an event', publish='2027-06-22', lang='en', alt='jak-propagovat-udalost',
     short=['Talk about food, kids and the price. "Join us" cost a quarter of the views.', 'Event six weeks ahead, first video four, ads three.', 'Add co-hosts so their followers see the invitation.', 'In the last days show how many spots are left.'],
     rel=['how-to-make-a-facebook-ad', 'boost-post-vs-ad', 'bar-marketing-ideas'])
