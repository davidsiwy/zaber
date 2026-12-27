"""Návody k reklamě v páru česky a anglicky: text reklamy, začátky videí, titulky, recenze, malé firmy, vyhodnocení, testy, Reels nebo TikTok."""
from kusy import calc, copylist, bars2
from pages import ul, ol, page
from pojmy import tab, U, PUB


def n(lang, slug, title, desc, h1, lead, body, faq, short=None, label=None, rel=(), alt=None, videos=(), kind='navod'):
    page(slug, title, desc, h1, lead, body + ('\n<!--videa-->' if videos and '<!--videa-->' not in body else ''), faq, videos=list(videos), kind=kind, label=label or h1, updated=U, published=PUB, lang=lang, alt=alt, short=short, rel=list(rel))


# ------------------------------------------------------------------ Text k reklamě
PRED = [('Nabízíme široký sortiment kvalitních produktů.', 'Máme čtrnáct druhů chleba. Žitný bývá pryč do devíti.'), ('Jsme tým profesionálů s mnohaletou zkušeností.', 'Kotle opravujeme jedenáctou zimu.'), ('Zákazník je u nás na prvním místě.', 'Když to nesedne, přijedeme znovu a zadarmo.'), ('Neváhejte nás kontaktovat.', 'Pošlete fotku, cenu řekneme do hodiny.'), ('Užijte si nezapomenutelný relax.', 'Dvě hodiny, dva lidé, vířivka 38 stupňů. Telefon se nechává v šatně.')]
n('cs', 'jak-napsat-text-k-reklame-na-facebooku', 'Jak napsat text k reklamě na Facebooku: 8 hotových příkladů | Reklo',
  'Jak napsat text k reklamě na Facebooku a Instagramu: první řádek, délka, osm příkladů ke zkopírování, pravidla copywritingu a kolik stojí copywriter.',
  'Jak napsat text k reklamě na Facebooku',
  'Text u videa nečte každý, ale koho nabídka zajímá, ten v něm hledá podrobnosti. Jednou jsme pustili stejné video s několika texty. Ten s konkrétním přínosem dostal od Mety 73 procent rozpočtu, ten s obecnou větou 14 a ten s otázkou míň než 10.',
  f'''<h2>První řádek rozhoduje</h2>
<p>Facebook i Instagram ukážou z textu jen začátek, zbytek se schová za „Zobrazit více“. Do prvních deseti slov proto patří to nejkonkrétnější, co máte.</p>
{tab(('Místo tohohle', 'Napište tohle'), [('Jsme rodinná firma s dlouholetou tradicí.', 'Kotel opravíme do 24 hodin. V Kladně a okolí.'), ('Hledáte ideální dárek?', 'Masáž pro dva i s vířivkou, voucher přijde e-mailem hned.'), ('Nabízíme kurzy angličtiny pro všechny úrovně.', 'Po deseti lekcích si v Londýně objednáte večeři.')])}
<h2>Osm příkladů ke zkopírování</h2>
<p>Přepište si místo, čas a číslo. Zbytek může zůstat.</p>
{copylist(['Osm hodin u počítače a záda jako prkno. Padesát minut, jeden masér, žádné řeči kolem. Ve středu a ve čtvrtek máme volno od čtyř.', 'Středeční oběd za 189 Kč. Polévka, hlavní jídlo, káva. Vaříme od šesti od rána a kolem jedné bývá vyprodáno.', 'Koupelna za tři týdny a cena, která se cestou nezmění. Pošlete nám fotku, do dvou dnů víte, na čem jste.', 'Děti mají prázdniny, vy ne. Tábor v Řevnicích, devět termínů, oběd a svačina v ceně. Na první dva zbývá sedm míst.', 'Barva drží osm týdnů. Když ne, opravíme ji zadarmo. Nové klientky bereme jen v úterý.', 'Tenhle batoh má jedenáct kapes a pořád se vejde pod sedačku v letadle. Tři barvy, posíláme ještě dnes.', 'Prodáváte byt po rodičích a nevíte, kde začít? Projdeme papíry za vás. První schůzka je u vás v kuchyni a zdarma.', 'Příští pátek hrajeme do desíti a kuchyň vaří do jedenácti. Stůl si schováte jednou zprávou.'], 'cs')}
<h2>Jak dlouhý má být</h2>
<p>U jednoduchých věcí stačí jedna až tři věty. U dražších služeb klidně víc, pokud každá věta přidá něco, co čtenář nevěděl: co přesně dostane, kolik to stojí, jak dlouho to trvá, co když to nevyjde.</p>
<h2>Stavba, která drží pohromadě</h2>
{ol(['<b>Situace nebo nejkonkrétnější přínos.</b>', '<b>Co přesně nabízíte.</b> Jednou větou.', '<b>Důkaz.</b> Číslo, čas, záruka, skutečná zkušenost.', '<b>Jeden krok.</b> Rezervovat, napsat, nebo koupit. Příklady jsou na stránce <a href="/call-to-action/">call to action</a>.'])}
<p>Známé zkratky říkají totéž jinak. PAS je problém, co způsobuje, a řešení. AIDA je pozornost, zájem, touha a krok. Kdo má co říct, obejde se bez nich.</p>
<h2>Copywriting: pět pravidel pro každý text</h2>
<p>Copywriting je psaní textů, po kterých se má něco stát: člověk zavolá, objedná, přijde. Platí pro reklamu, web, e-mail i popisek na Instagramu.</p>
{ol(['<b>Pište o tom, co se dá ověřit.</b> Číslo, jméno, čas, místo. „Žitný bývá pryč do devíti“ je silnější než „čerstvý chléb“.', '<b>Začněte situací čtenáře.</b> „Kotel klepe a venku je minus deset“ zastaví toho, koho se to týká.', '<b>Jedna věta, jedna myšlenka.</b> Když je v ní „a zároveň“, rozdělte ji.', '<b>Škrtněte první větu.</b> Většinou se jen rozepisujete a text začíná až druhou.', '<b>Přečtěte to nahlas.</b> Co byste neřekli zákazníkovi do očí, do textu nepatří.'])}
{tab(('Takhle ne', 'Takhle ano'), PRED)}
<p>Vlevo je věta, kterou by mohla mít na webu kterákoli firma. Vpravo něco, co může říct jen jedna.</p>
<h2>Kdy si najmout copywritera</h2>
<p>Vyplatí se u textů, které vydrží roky: hlavní stránka webu, popis služby, e-maily po objednávce. Agentury účtují za hodinu copywritera v průměru 2 526 Kč (průzkum AKA, 2026), lidé na volné noze míň. U popisků na Instagram, kterých potřebujete každý týden pár, to nedává smysl. Reklo ke každému videu napíše text samo a vychází z toho, co opravdu máte na webu.</p>
<h2>Co Meta nepustí</h2>
{ul(['Sliby výsledku u zdraví, hubnutí a výdělku.', 'Oslovení, které prozradí, že o člověku něco víte: „Vy s cukrovkou“, „Jste zadlužení?“', 'Fotky před a po, hlavně u hubnutí a estetických zákroků.'])}
<p>Text a video musí říkat totéž. Když video ukazuje vánoční voucher, nemluvte pod ním o firemních akcích.</p>''',
  [('Jak dlouhý má být text reklamy?', 'Jedna až tři věty u jednoduché nabídky. U dražších služeb klidně deset, pokud každá přináší konkrétní informaci.'), ('Mám používat emoji?', 'Jedno nebo dvě nevadí. Řada emoji působí lacině a nic nevysvětlí.'), ('Kolik textů mám zkoušet?', 'Dva až tři k jednomu videu, každý s jiným přínosem. Meta sama ukáže, který lidé berou.'), ('Jaký je rozdíl mezi copywritingem a copyrightem?', 'Copywriting je psaní textů. Copyright je autorské právo. Kromě podobného slova nemají nic společného.'), ('Může psát texty umělá inteligence?', 'Může, když jí dáte fakta: ceny, časy, místo, co děláte jinak. Bez nich napíše přesně ty věty z levého sloupce tabulky.')],
  ['Do prvních deseti slov dejte nejkonkrétnější přínos.', 'Číslo, místo a čas mluví líp než přídavná jména.', 'Jedna reklama, jedna nabídka, jeden krok.'], 'Text k reklamě', ('call-to-action', 'jak-udelat-reklamu-na-facebooku', 'popisky-na-instagram'), 'en/ad-copy-examples', ('vouchery', 'tasker-auto'))
n('en', 'ad-copy-examples', 'Ad Copy Examples: 8 Facebook Ads You Can Rewrite | Reklo',
  'Facebook and Instagram ad copy examples for eight kinds of small business, plus how to write the first line, how long to make it and what Meta rejects.',
  'Ad copy examples for Facebook and Instagram',
  'Not everyone reads the text above an ad, but people who like the offer look there for details. We once ran the same video with several versions of the ad copy. The one with a concrete benefit got 73 percent of the budget from Meta, the one with a general line 14 and the one with a question less than 10.',
  f'''<h2>The first line decides</h2>
<p>Facebook and Instagram show only the beginning and hide the rest behind "See more". Put the most specific thing you have into the first ten words.</p>
{tab(('Instead of this', 'Write this'), [('We are a family business with a long tradition.', 'We fix your furnace within 24 hours. Denver and nearby.'), ('Looking for the perfect gift?', 'A massage for two with a hot tub. The gift card arrives by email right away.'), ('We offer Spanish classes for all levels.', 'After ten lessons you will order dinner in Madrid.')])}
<h2>Eight examples to copy</h2>
<p>Change the place, the time and the number. The rest can stay.</p>
{copylist(['Eight hours at a desk and your back is stiff as a board. Fifty minutes, one therapist, no small talk. Wednesday and Thursday are open from four.', 'Wednesday lunch for $14. Soup, main, coffee. We start cooking at six and usually sell out around one.', 'A bathroom in three weeks and a price that does not change along the way. Send a photo, get a quote in two days.', 'The kids are on break, you are not. Nine weeks of day camp, lunch and snack included. Seven spots left in the first two.', 'The color lasts eight weeks. If it does not, we fix it for free. New clients on Tuesdays only.', 'This backpack has eleven pockets and still fits under an airplane seat. Three colors, ships today.', 'Selling your parents\' house and not sure where to start? We go through the paperwork for you. The first meeting is in your kitchen and free.', 'Live music until ten next Friday, and the kitchen stays open until eleven. One message saves you a table.'], 'en')}
<h2>How long it should be</h2>
<p>One to three sentences for simple things. More for pricier services, as long as each sentence adds something the reader did not know: what exactly they get, what it costs, how long it takes and what happens if it goes wrong.</p>
<h2>A structure that holds together</h2>
{ol(['<b>A situation or the most concrete benefit.</b>', '<b>What exactly you offer.</b> In one sentence.', '<b>Proof.</b> A number, a time, a guarantee, a real experience.', '<b>One step.</b> Book, message or buy. See the <a href="/en/call-to-action-examples/">call to action examples</a>.'])}
<h2>What Meta rejects</h2>
{ul(['Promised results in health, weight loss and income.', 'Lines that show you know something personal: “Do you have diabetes?” or “Are you in debt?”', 'Before-and-after pictures of bodies and faces, for example for weight loss or cosmetic procedures.'])}
<p>The text and the video must say the same thing. If the video shows a holiday gift card, do not talk about corporate events under it.</p>''',
  [('How long should Facebook ad copy be?', 'One to three sentences for a simple offer. Ten are fine for an expensive service if each one says something specific.'), ('Should I use emoji?', 'One or two do no harm. A row of them looks cheap and explains nothing.'), ('How many versions should I test?', 'Two or three per video, each with a different benefit. Meta will show you which one people respond to.')],
  ['Put the most concrete benefit into the first ten words.', 'A number, a place and a time say more than adjectives.', 'One ad, one offer, one step.'], 'Ad copy examples', ('call-to-action-examples', 'video-ad-hooks', 'how-to-make-a-facebook-ad'), 'jak-napsat-text-k-reklame-na-facebooku', ('vouchery', 'tasker-auto'))

# ------------------------------------------------------------------ Začátky
HC = [('Otázka, kterou má v hlavě zákazník', ['Kolik to vlastně stojí?', 'Proč po umytí zase vypadají mastně?', 'Dá se tohle ještě zachránit?', 'Co se děje, když auto takhle zavyje?']), ('Něco je špatně', ['Tohle spadlo ze stropu.', 'Zavolala nám v pátek v deset večer.', 'Tenhle dort měl být modrý.', 'Už ho opravovali třikrát.']),
      ('Rovnou uprostřed děje', ['Teď to rozříznu.', 'Zbývá jedenáct dní.', 'Ještě nikdy jsem to nezkoušel.', 'Drž to, prosím.']), ('Pro koho to je', ['Pokud jezdíte na rezervu, dívejte se.', 'Tohle je pro mámy, které jedí ve stoje.', 'Komu padají vlasy, ať zkusí tohle.', 'Máte starý barák a mokrou zeď?']),
      ('Číslo', ['Čtyři hodiny práce ve dvaceti vteřinách.', 'Jedenáct kapes. Jeden batoh.', 'Tři sta rohlíků před šestou ráno.', 'Tenhle stůl vydržel čtyři děti.'])]
HE = [('A question your customer has', ['What does it really cost?', 'Why is your hair greasy again the next day?', 'Can this still be saved?', 'What does it mean when your car howls like that?']), ('Something is wrong', ['This fell out of the ceiling.', 'She called us on Friday at ten at night.', 'This cake was supposed to be blue.', 'It has been repaired three times already.']),
      ('Straight into the action', ['I am going to cut it open now.', 'Eleven days left.', 'I have never tried this before.', 'Hold this for me.']), ('Who it is for', ['If you always drive on empty, watch this.', 'For moms who eat standing up.', 'For anyone who keeps finding hair in the shower drain.', 'Old house and a damp wall?']),
      ('A number', ['Four hours of work in twenty seconds.', 'Eleven pockets. One backpack.', 'Three hundred rolls before six in the morning.', 'This table survived four kids.'])]
n('cs', 'jak-zacit-reklamni-video', 'Jak začít reklamní video: 20 háčků, které zastaví palec | Reklo',
  'Jak začít reklamní video nebo Reels, aby ho lidé nepřejeli: 20 prvních vět ke zkopírování, co má být vidět v první vteřině a co lidi odrazuje.',
  'Jak začít reklamní video',
  'Kdo přejede první vteřinu, zbytek neuvidí. Tady je dvacet prvních vět, které si přepíšete na svoje, a pravidla, co má být v tu chvíli vidět.',
  f'''<h2>Dvacet prvních vět</h2>
{''.join(f'<h3>{h}</h3>' + copylist(x, 'cs') for h, x in HC)}
<h2>Co má být vidět</h2>
{ul(['<b>Pohyb.</b> Ruce při práci, otevírání, krájení, nalévání. Nehybný záběr lidé přejedou.', '<b>Jedna věc.</b> Oko si musí během půl vteřiny vybrat, kam koukat.', '<b>Něco nedokončeného.</b> Rozebraný motor, vlasy půl na půl. Mozek chce vědět, jak to dopadne.'])}
<h2>Co odrazuje</h2>
{ul(['Logo, název firmy a pozdrav.', 'Usměvavý člověk, který teprve nasává vzduch.', 'Text přes celou obrazovku.', 'U reklamy hudba naplno od první vteřiny. U Reels na profil naopak zvuk hrát má.'])}
<h2>Rozdíl mezi reklamou a Reels</h2>
<p>V Reels můžete odpověď odkládat až na konec, protože lidé se přišli bavit. V reklamě musí být zhruba do třetiny videa jasné, co nabízíte. Jinak zastavíte spoustu lidí, kteří nikdy nic nekoupí.</p>
<h2>Jak zjistit, který začátek je lepší</h2>
<p>Natočte jedno video a tři začátky. Po pár dnech porovnejte <a href="/hook-rate/">hook rate</a>, tedy kolik lidí vydrželo tři vteřiny. Pozor ale na poslední slovo: začátek rozhoduje o tom, kolik lidí se zastaví. O tom, jestli koupí, rozhoduje nabídka a správně nastavená kampaň.</p>''',
  [('Co je háček ve videu?', 'První vteřina až dvě, které mají člověka zastavit. Obraz, věta nebo zvuk, který vyvolá otázku.'), ('Musí být v první vteřině text?', 'Pomáhá krátký titulek do sedmi slov. Velký nápis přes obličej nebo celou obrazovku ne.'), ('Jak dlouhý má háček být?', 'Do dvou vteřin. Pak už musí začít děj.')],
  ['Začněte pohybem a něčím nedokončeným.', 'Žádné logo, pozdrav ani nádech.', 'Natočte jedno video a tři začátky.', 'Začátek zastaví, prodává až nabídka.'], 'Jak začít reklamní video', ('hook-rate', 'napady-na-reels', 'co-prodava-ve-video-reklamach'), 'en/video-ad-hooks', ('tasker-detaily', 'vouchery'))
n('en', 'video-ad-hooks', 'Hook Examples for Videos: 20 Opening Lines to Copy | Reklo',
  '20 hook examples for video ads and Reels that you can rewrite for your business, what to show in the first second and what makes people scroll past.',
  'Hook examples for videos and ads',
  'People who scroll past the first second never see the rest. Here are twenty opening lines you can rewrite for your business, and the rules for what should be on screen at that moment.',
  f'''<h2>Twenty opening lines</h2>
{''.join(f'<h3>{h}</h3>' + copylist(x, 'en') for h, x in HE)}
<h2>What to show</h2>
{ul(['<b>Motion.</b> Hands at work, opening, slicing, pouring. People scroll past a still frame.', '<b>One thing.</b> The eye has half a second to decide where to look.', '<b>Something unfinished.</b> An engine in pieces, hair half done. The brain wants to know how it ends.'])}
<h2>What makes people leave</h2>
{ul(['A logo, a company name, a greeting.', 'A smiling person who is still breathing in.', 'Text across the whole screen.', 'In an ad, music at full volume from the first second. In a Reel for your profile, sound should play.'])}
<h2>Ads and Reels are different</h2>
<p>In a Reel you can hold the answer until the end, because people came to be entertained. In an ad, viewers must know what you offer about a third of the way in. Otherwise you stop a lot of people who will never buy.</p>
<h2>How to find out which hook is better</h2>
<p>Film one video and three openings. After a few days compare the <a href="/en/hook-rate-benchmark/">hook rate</a>, the share of people who stayed for three seconds. One warning: the hook decides how many people stop. Whether they buy depends on the offer and on a campaign that is set up for purchases.</p>''',
  [('What is a hook in a video?', 'The first one or two seconds that are meant to stop people: an image, a sentence or a sound that raises a question.'), ('Do I need text in the first second?', 'A short title of up to seven words helps. Big text over a face or the whole screen does not.'), ('How long should a hook be?', 'Two seconds at most. Then the story has to start.')],
  ['Open with motion and something unfinished.', 'Skip the logo and the hello, and cut the breath before your first word.', 'Film one video and three openings.', 'The hook stops people, the offer sells.'], 'Hook examples', ('hook-rate-benchmark', 'reels-ideas-for-business', 'what-sells-in-video-ads'), 'jak-zacit-reklamni-video', ('tasker-detaily', 'vouchery'))

# ------------------------------------------------------------------ Titulky
n('cs', 'titulky-do-videa', 'Titulky do videa: jak je přidat zdarma a kam je dát | Reklo',
  'Jak přidat titulky do videa v CapCutu, na Instagramu a na TikToku, jak mají být velké, kam je umístit, aby je nezakryla tlačítka, a pět nejčastějších chyb.',
  'Titulky do videa: jak je přidat a jak mají vypadat',
  'Hodně lidí pouští videa v telefonu bez zvuku. Když někdo mluví a titulky chybí, jedou dál. Přidat je dnes trvá minutu a jde to zdarma.',
  f'''<h2>Jak je přidat</h2>
{tab(('Kde', 'Postup', 'Na co myslet'), [('CapCut', 'Text, potom Automatické titulky a jazyk řeči', 'Část je jen v placené verzi, vyzkoušejte to dřív, než začnete'), ('TikTok', 'Po natočení klepněte na Titulky v pravém sloupci', 'Zkontrolujte jazyk, jinak přepíše nesmysly'), ('Instagram', 'Při úpravě Reels otevřete Nálepky a vyberte Titulky', 'Nabídka jazyků je užší. Když vám češtinu nenabídne, přidejte titulky jinde'), ('Reklo', 'Přidá je samo podle toho, co ve videu zazní', 'Česky i anglicky')])}
<h2>Jak mají vypadat</h2>
{ul(['<b>Dvě až pět slov najednou.</b> Celá věta přes tři řádky se nedá stihnout.', '<b>Velikost kolem 60 až 75 bodů</b> ve videu 1080 × 1920. Zkouška: přečtete je na délku natažené paže?', '<b>Bílé písmo s jemným stínem</b> nebo na tmavém podkladu. Duha a poskakující slova působí dětsky.', '<b>Jeden zvýrazněný výraz</b> na větu, nejvýš.', '<b>Přesně to, co zaznělo.</b> Jen vyházejte „ehm“ a „jakoby“.'])}
<h2>Kam je dát</h2>
<p>Ve videu 1080 × 1920 leží přes spodních zhruba 670 pixelů popisek a tlačítka Instagramu. Titulky patří těsně nad ně, tedy mírně pod střed obrazu. Nikdy přes pusu ani přes oči. Všechny rozměry najdete v <a href="/rozmery-na-instagram-facebook-a-tiktok/">přehledu rozměrů</a>.</p>
<h2>Pět nejčastějších chyb</h2>
{ol(['Neopravená jména, ulice a ceny.', 'Titulky opožděné o půl vteřiny. Působí to jako špatný dabing.', 'Titulky a velký nápis zároveň. Člověk nečte ani jedno.', 'Titulky v místě, kde je překryje popisek.', 'Titulky u videa, kde nikdo nemluví. Tam stačí jeden krátký nadpis.'])}
<h2>Titulky, nebo dabing?</h2>
<p>Když točíte pro Čechy i cizince, nechte české mluvené slovo a dejte anglické titulky. Umělý dabing je dnes použitelný, ale u malé firmy ruší to hlavní, tedy skutečný hlas skutečného člověka.</p>''',
  [('Jak přidat titulky do videa zdarma?', 'Nejjednodušeji v CapCutu nebo na TikToku. Přepíšou řeč samy, jen vyberte jazyk a opravte chyby.'), ('Jak velké mají být titulky?', 'Tak, abyste je přečetli na délku natažené paže. Ve videu 1080 × 1920 je to zhruba 60 až 75 bodů.'), ('Musí mít titulky každé video?', 'Každé, ve kterém někdo mluví. Video bez řeči potřebuje jen krátký nadpis.')],
  ['CapCut a TikTok přepíšou řeč samy, jen vyberte jazyk.', 'Dvě až pět slov najednou, mírně pod středem obrazu.', 'Vždy opravte jména, ceny a čísla.'], 'Titulky do videa', ('rozmery-na-instagram-facebook-a-tiktok', 'jak-natocit-reklamu-na-mobil', 'jak-natocit-reels'), 'en/how-to-add-captions-to-video', ('magu-julie', 'tasker-auto'))
n('en', 'how-to-add-captions-to-video', 'How to Add Captions to a Video for Free, and Where | Reklo',
  'How to add captions to a video on Instagram, TikTok and in CapCut, how big they should be, where to place them so buttons do not cover them and what to avoid.',
  'How to add captions to a video',
  'Many people watch on their phone with the sound off. When someone is talking and there are no captions, they scroll on. Adding them takes a minute and costs nothing.',
  f'''<h2>How to add them</h2>
{tab(('Where', 'Steps', 'Good to know'), [('Instagram', 'While editing a Reel, open Stickers and choose Captions', 'Free. Check names'), ('TikTok', 'After recording, tap Captions in the right column', 'Free'), ('CapCut', 'Text, then Auto captions', 'Partly paid, so check before you start'), ('Reklo', 'Adds them by itself from what is said in the video', 'Czech and English')])}
<h2>What they should look like</h2>
{ul(['<b>Two to five words at a time.</b> Nobody can keep up with a full sentence on three lines.', '<b>About 60 to 75 points</b> in a 1080 × 1920 video. The test: can you read them at arm\'s length?', '<b>White type with a soft shadow</b> or on a dark strip. Rainbow colors and bouncing words look childish.', '<b>One highlighted word</b> per sentence at most.', '<b>Exactly what was said.</b> Just take out the ums.'])}
<h2>Where to put them</h2>
<p>In a 1080 × 1920 video, Instagram covers roughly the bottom 670 pixels with the caption and buttons. Your captions belong right above that, slightly below the middle. Never over the mouth or the eyes. All the numbers are in the <a href="/en/social-media-image-sizes/">size guide</a>.</p>
<h2>Five common mistakes</h2>
{ol(['Names, streets and prices left uncorrected.', 'Captions half a second late. It feels like bad dubbing.', 'Captions and a big title at the same time. People read neither.', 'Captions in the area that gets covered.', 'Captions on a video where nobody talks. One short title is enough there.'])}
<h2>Closed captions or subtitles?</h2>
<p>Captions repeat what is said in the same language, subtitles translate it. For a mixed audience keep the original voice and add translated subtitles. AI dubbing is usable now, but for a small business it removes the main thing: the real voice of a real person.</p>''',
  [('How do I add captions to a video for free?', 'Directly in Instagram or TikTok. Both transcribe speech on their own at no cost.'), ('How big should captions be?', 'Big enough to read at arm\'s length, about 60 to 75 points in a 1080 × 1920 video.'), ('Does every video need captions?', 'Every video where someone talks. A video without speech only needs a short title.')],
  ['Instagram, TikTok and CapCut transcribe speech for you.', 'Two to five words at a time, slightly below the middle.', 'Always correct names, prices and numbers.'], 'Captions for video', ('social-media-image-sizes', 'how-to-film-an-ad-on-your-phone', 'how-to-make-reels-for-business'), 'titulky-do-videa', ('magu-julie', 'tasker-auto'))

# ------------------------------------------------------------------ Recenze
n('cs', 'jak-natocit-recenzi-zakaznika', 'Jak natočit video recenzi zákazníka: otázky a postup | Reklo',
  'Jak natočit video recenzi spokojeného zákazníka telefonem: osm otázek, na které se dobře odpovídá, jak ho posadit, vzor souhlasu a sestřih do reklamy.',
  'Jak natočit video recenzi zákazníka',
  'Jedna věta spokojeného zákazníka má větší váhu než deset vašich. Problém je, že před kamerou většina lidí řekne „jsem velmi spokojená, mohu doporučit“. Tady je, jak z nich dostat větu, která za to stojí.',
  f'''<h2>Osm otázek</h2>
<p>Neptejte se na spokojenost, ptejte se na to, co se stalo.</p>
{copylist(['Co se dělo, než jste nám poprvé zavolala?', 'Co jste zkoušela předtím a proč to nestačilo?', 'Čeho jste se nejvíc bála?', 'Vzpomenete si, co jste si řekla, když jste to viděla hotové?', 'Co Vás překvapilo?', 'Co teď děláte jinak?', 'Kdo z Vašich známých by to potřeboval a proč?', 'Co byste nám vytkla?'], 'cs')}
<p>Poslední otázka je nejdůležitější. Recenze s drobnou výhradou („čekala jsem o týden déle, ale stálo to za to“) je mnohem uvěřitelnější než samá chvála.</p>
<h2>Jak natáčet</h2>
{ol(['<b>Telefon na výšku ve výšce očí</b>, metr a půl od člověka.', '<b>Čelem k oknu</b>, vy stojíte hned vedle telefonu. Zákazník mluví na vás, ne do objektivu.', '<b>Mikrofon blízko.</b> Stačí druhý telefon položený v klíně, který zvuk nahraje zvlášť.', '<b>Nechte ticho.</b> Po odpovědi počkejte tři vteřiny. Nejlepší věta přijde většinou až potom.', '<b>Natočte důkaz.</b> Kuchyň, vlasy, zahradu. Bez toho je to jen mluvící hlava.'])}
<h2>Jak z toho udělat dvacetivteřinovou reklamu</h2>
{tab(('Čas', 'Obraz', 'Zvuk'), [('0 až 2 s', 'výsledek zblízka', 'nejsilnější věta zákaznice'), ('2 až 8 s', 'zákaznice mluví', 'co bylo předtím'), ('8 až 15 s', 'práce a detaily', 'její hlas pokračuje'), ('15 až 20 s', 'celý výsledek', 'jedna výzva, co má divák udělat')])}
<h2>Souhlas</h2>
{copylist(['Souhlasím, aby firma (název) použila video, které se mnou natočila dne (datum), na svém webu, na sociálních sítích a v placené reklamě, a to do odvolání.'], 'cs')}
<p>Stačí zprávou nebo e-mailem. Když si to člověk rozmyslí, video stáhněte.</p>''',
  [('Musí zákazník mluvit do kamery?', 'Ne. Stačí jeho hlas a záběry výsledku. Spousta lidí se díky tomu nechá přemluvit.'), ('Můžu zákazníkovi za recenzi zaplatit?', 'Poděkovat můžete, ale nesmíte podmínit odměnu tím, že bude kladná. Když odměnu dostal, má to být u videa uvedené.'), ('Jak dlouhá má recenze být?', 'V reklamě patnáct až dvacet pět vteřin. Na web může jít celá.')],
  ['Ptejte se, co se stalo, ne jestli je spokojený.', 'Drobná výhrada recenzi pomáhá.', 'Natočte i výsledek, o kterém mluví.', 'Vždy mějte souhlas i pro placenou reklamu.'], 'Video recenze zákazníka', ('ugc', 'co-prodava-ve-video-reklamach', 'jak-natocit-reklamu-na-mobil'), 'en/how-to-film-a-customer-testimonial', ('tasker-recenze', 'magu-nikola'))
n('en', 'how-to-film-a-customer-testimonial', 'Customer Testimonial Video: 8 Questions and a Script | Reklo',
  'How to film a customer testimonial video on your phone: eight questions people answer well, how to set it up, a consent template and a 20-second edit plan.',
  'How to film a customer testimonial video',
  'One sentence from a happy customer carries more weight than ten of yours. The trouble is that on camera most people say "I am very satisfied and can recommend them". Here is how to get a sentence worth using.',
  f'''<h2>Eight questions</h2>
<p>Do not ask whether they are satisfied. Ask what happened.</p>
{copylist(['What was going on before you first called us?', 'What had you tried, and why was it not enough?', 'What worried you the most?', 'Do you remember what you said when you saw it finished?', 'What surprised you?', 'What do you do differently now?', 'Which of your friends needs this, and why?', 'What would you criticize?'], 'en')}
<p>The last one matters most. A testimonial with a small complaint ("it took a week longer, but it was worth it") is far more believable than pure praise.</p>
<h2>How to film</h2>
{ol(['<b>Phone vertical, at eye level</b>, five feet from the person.', '<b>Facing a window</b>, with you standing right next to the phone. They talk to you, not to the lens.', '<b>Microphone close.</b> A second phone in their lap recording sound is enough.', '<b>Leave silence.</b> Wait three seconds after an answer. The best line usually comes then.', '<b>Film the proof.</b> The kitchen, the hair, the yard. Without it you only have a talking head.'])}
<h2>Turning it into a twenty-second ad</h2>
{tab(('Time', 'Picture', 'Sound'), [('0 to 2 s', 'the result up close', 'the customer\'s strongest sentence'), ('2 to 8 s', 'the customer talking', 'what it was like before'), ('8 to 15 s', 'work and details', 'her voice goes on'), ('15 to 20 s', 'the whole result', 'one call to action')])}
<h2>Consent</h2>
{copylist(['I agree that (business name) may use the video of me filmed on (date) on its website, on social media and in paid ads until I withdraw this consent.'], 'en')}
<p>A message or an e-mail is enough. If the person changes their mind, take the video down.</p>''',
  [('Does the customer have to look into the camera?', 'No. Their voice over shots of the result works too, and many people agree more easily that way.'), ('Can I pay for a testimonial?', 'You can say thank you, but the reward must not depend on the review being positive, and you must disclose it. In the US the FTC enforces this.'), ('How long should a testimonial video be?', 'Fifteen to twenty-five seconds in an ad. The full version can go on your website.')],
  ['Ask what happened, not whether they are satisfied.', 'A small complaint makes it believable.', 'Film the result they are talking about.', 'Get consent that covers paid ads.'], 'Customer testimonials', ('what-is-ugc', 'what-sells-in-video-ads', 'how-to-film-an-ad-on-your-phone'), 'jak-natocit-recenzi-zakaznika', ('tasker-recenze', 'magu-nikola'))

# ------------------------------------------------------------------ Malé firmy
n('cs', 'reklama-pro-male-firmy', 'Online marketing pro malé firmy: plán a rozpočet na 3 měsíce | Reklo',
  'Online marketing pro malou firmu bez agentury: co udělat první, druhý a třetí měsíc, jak rozdělit 5, 15 a 30 tisíc korun a na co se vykašlat.',
  'Online marketing pro malé firmy',
  'Malá firma nemá čas dělat všechno. Tady je pořadí, ve kterém věci dávají smysl, a kolik do čeho dát, když máte na marketing pět, patnáct nebo třicet tisíc korun měsíčně.',
  f'''<h2>První měsíc: ať vás lidé najdou</h2>
{ol(['<b>Firemní profil na Googlu a zápis na Firmy.cz.</b> Fotky, otevírací doba, telefon. Zdarma a u místní firmy nejlepší investovaná hodina.', '<b>Pět recenzí.</b> Napište pěti spokojeným zákazníkům a pošlete jim přímý odkaz.', '<b>Web, který na první obrazovce řekne co, kde a za kolik.</b> S telefonem, na který jde klepnout.', '<b>Měření.</b> <a href="/facebook-pixel/">Pixel</a> a jedno číslo, které budete sledovat, třeba <a href="/cpa/">cenu za zákazníka</a>.'])}
<h2>Druhý měsíc: ať o vás vědí</h2>
{ul(['Dva příspěvky týdně. Jedna odpověď na dotaz, jedna ukázka práce. Zásobu máte v <a href="/napady-na-prispevky-na-instagram/">36 nápadech na příspěvky</a>.', 'První reklama na jednu službu, ne na celou firmu.', 'Tři různá videa, protože dopředu nikdo neví, které lidé vezmou.'])}
<h2>Třetí měsíc: přidejte na tom, co jde</h2>
{ul(['Vypněte, co stojí víc, než vydělá.', 'Rozpočet zvedejte po pětině, ne na dvojnásobek.', 'Vyměňte video, jakmile cena za zákazníka týden v kuse roste.', 'Vraťte staré zákazníky. Jedna zpráva s volným termínem často vydělá víc než reklama.'])}
<h2>Jak rozdělit rozpočet</h2>
{tab(('Měsíčně', 'Reklama', 'Videa a příspěvky', 'Rezerva'), [('5 000 Kč', '3 000 Kč', '2 000 Kč', '0 Kč'), ('15 000 Kč', '10 000 Kč', '4 000 Kč', '1 000 Kč'), ('30 000 Kč', '22 000 Kč', '6 000 Kč', '2 000 Kč')])}
<p>Pod pět tisíc celkem dejte všechno do reklamy v okruhu pár kilometrů a videa natočte telefonem sami.</p>
<h2>Na co se můžete vykašlat</h2>
{ul(['Pět sítí najednou. Jedna pořádně stačí.', 'Denní příspěvky.', 'Nové logo před první reklamou.', 'Nákup sledujících. Nekoupí nic a zkazí vám čísla, podle kterých poznáte, co lidi zajímá.'])}
<p>Na videa a texty většinou nezbyde večer. Kvůli tomu vzniklo Reklo: z adresy webu udělá reklamy, Reels, karusely i popisky na celý měsíc.</p>''',
  [('Kolik má malá firma dávat do marketingu?', 'Počítejte od zákazníků, ne od procenta z tržeb. Když smí jeden nový zákazník stát 500 Kč a chcete jich dvacet měsíčně, potřebujete 10 000 Kč.'), ('Co je pro malou firmu nejlepší reklama?', 'Když lidé vaši službu hledají, Google. Když ji musí nejdřív vidět, Instagram a Facebook.'), ('Zvládnu marketing bez agentury?', 'Do zhruba patnácti tisíc korun měsíčně většinou ano. Agentura by si vzala polovinu rozpočtu nebo víc.')],
  ['Nejdřív Google profil, recenze a web, teprve potom reklama.', 'Dva příspěvky týdně a jedna reklama na jednu službu.', 'Zvedejte rozpočet po pětině a jen tam, kde se to vyplácí.'], 'Online marketing pro malé firmy', ('kolik-stoji-reklama-na-facebooku', 'ppc-reklama', 'sprava-socialnich-siti-cena'), 'en/social-media-marketing-for-small-business', ('tasker-auto', 'vouchery'))
n('en', 'social-media-marketing-for-small-business', 'Social Media Marketing for Small Business: 3-Month Plan | Reklo',
  'A three-month plan for social media marketing in a small business: what to do first, how to split $300, $1,000 or $2,000 a month and what to skip.',
  'Social media marketing for small business',
  'A small business has no time to do everything. Here is the order that makes sense, and how much to put where when you have $300, $1,000 or $2,000 a month.',
  f'''<h2>Month one: let people find you</h2>
{ol(['<b>A Google Business Profile.</b> Photos, hours, phone. It is free, and for a local business it is the best hour you can invest.', '<b>Five reviews.</b> Write to five happy customers and send them the direct link.', '<b>A website whose first screen says what, where and how much.</b> With a phone number people can tap.', '<b>Tracking.</b> The <a href="/en/meta-pixel/">pixel</a> and one number to watch, such as your <a href="/en/cost-per-acquisition/">cost per customer</a>.'])}
<h2>Month two: let them know about you</h2>
{ul(['Two posts a week. One answer to a question, one look at your work. There are <a href="/en/instagram-post-ideas-for-business/">36 post ideas</a> to pick from.', 'Your first ad, for one service and not for the whole business.', 'Three different videos, because nobody knows in advance which one people will like.'])}
<h2>Month three: do more of what works</h2>
{ul(['Turn off whatever costs more than it earns.', 'Raise the budget 20% at a time. Do not double it.', 'Change the video once your cost per customer has been climbing for a week.', 'Bring back old customers. One message with a free slot often earns more than an ad.'])}
<h2>How to split the budget</h2>
{tab(('Per month', 'Ads', 'Videos and posts', 'Reserve'), [('$300', '$210', '$90', '$0'), ('$1,000', '$750', '$190', '$60'), ('$2,000', '$1,500', '$350', '$150')])}
<p>Below $300 in total, put everything into ads within a few miles and film the videos yourself.</p>
<h2>What you can skip</h2>
{ul(['Five platforms at once. One done well is enough.', 'Posting daily.', 'A new logo before your first ad.', 'Buying followers. They buy nothing and ruin the numbers that tell you what people like.'])}
<p>Most owners have no evening left for videos and captions. That is why Reklo exists: from your website address it makes ads, Reels, carousels and captions for the whole month.</p>''',
  [('How much should a small business spend on marketing?', 'Start from customers, not from a percentage of revenue. If a new customer may cost you $50 and you want twenty a month, you need $1,000.'), ('Which social media platform is best for a small business?', 'For most local businesses Instagram together with Facebook, because one ad runs on both. Add TikTok once you have videos people finish.'), ('Can I do it without an agency?', 'Up to about $1,000 a month, usually yes. An agency would take half of that budget or more.')],
  ['First your Google profile, reviews and website, then ads.', 'Two posts a week and one ad for one service.', 'Raise the budget by a fifth, and only where it pays off.'], 'Marketing for small business', ('how-much-do-facebook-ads-cost', 'instagram-post-ideas-for-business', 'how-to-make-a-facebook-ad'), 'reklama-pro-male-firmy', ('tasker-auto', 'vouchery'))

# ------------------------------------------------------------------ A/B test
n('cs', 'ab-testovani-reklam', 'A/B testování reklam: kalkulačka a jak na to | Reklo',
  'Kalkulačka A/B testu ukáže, jestli je rozdíl mezi dvěma reklamami skutečný, nebo náhoda. Co testovat jako první, kolik verzí a jak dlouho.',
  'A/B testování reklam: kalkulačka a postup',
  'Reklama A přinesla 12 nákupů, reklama B 17. Je B lepší, nebo měla štěstí? Zadejte čísla do kalkulačky a uvidíte, jestli už se podle nich dá rozhodnout.',
  f'''<h2>Kalkulačka A/B testu</h2>
{calc('ab', 'cs')}
<p>Místo kliknutí můžete zadat zobrazení a místo nákupů kliknutí, když porovnáváte, na kterou reklamu lidé klikají víc.</p>
<h2>Co testovat a v jakém pořadí</h2>
{ol(['<b>Nabídku.</b> Voucher, nebo pobyt? Testujte dva opravdu různé nápady, ne drobnost.', '<b>Úhel.</b> Problém, radost, nebo příležitost. „Záda jako prkno“ proti „Hodina, kdy vás nikdo nenajde“.', '<b>Člověka a prostředí.</b>', '<b>Začátek videa.</b>', '<b>Text a tlačítko.</b> Až nakonec, nejdřív musí sedět nabídka a video.'])}
<h2>Jak test nastavit</h2>
{ul(['<b>Jedna sada reklam, tři až pět videí.</b> Meta rozdělí rozpočet sama. Které video dostane nejvíc peněz a udrží cenu, to je vítěz.', '<b>Měňte jednu věc.</b> Jinak nebudete vědět, co pomohlo.', '<b>Nesahejte na to aspoň týden.</b> Každá větší změna učení vrátí na začátek.'])}
<h2>Proč nemusí jít o rovné rozdělení</h2>
<p>V běžné kampani Meta peníze nerozdělí napůl. Video, které jí přijde slabší, dostane drobné a vy se o něm skoro nic nedozvíte. Když potřebujete čisté srovnání, zapněte ve Správci reklam A/B test, který rozdělí lidi na dvě stejné skupiny. U malého rozpočtu to ale většinou nestojí za to. Nechte rozhodnout Metu a kontrolujte cenu za zákazníka.</p>''',
  [('Kolik verzí mám testovat?', 'Tři až pět. Víc videí rozpočet rozdrobí a ani jedno nenasbírá dost výsledků.'), ('Jak dlouho má test běžet?', 'Aspoň týden, aby se vystřídaly všechny dny, a ideálně do dvaceti výsledků u každé verze.'), ('Co znamená jistota 95 procent?', 'Že kdyby byly obě reklamy stejně dobré, takhle velký rozdíl by náhodou vyšel jen v pěti případech ze sta.')],
  ['Rozdíl pár nákupů bývá náhoda, ověřte ho v kalkulačce.', 'Nejdřív testujte nabídku a úhel, texty až nakonec.', 'Tři až pět videí v jedné sadě, týden bez zásahu.'], 'A/B testování reklam', ('proc-reklama-na-facebooku-nefunguje', 'cpa', 'jak-zacit-reklamni-video'), 'en/ab-test-calculator', ('vecirek', 'restaurace', 'novorocni'))
n('en', 'ab-test-calculator', 'A/B Test Calculator for Ads: Is the Difference Real? | Reklo',
  'Free A/B test calculator: enter clicks and purchases for two ads and see whether the difference is real or luck. Plus what to test first and for how long.',
  'A/B test calculator',
  'Ad A brought 12 purchases and ad B brought 17. Is B better, or was it lucky? Enter the numbers and see whether you can decide yet.',
  f'''<h2>Compare two ads</h2>
{calc('ab', 'en')}
<p>You can also enter impressions instead of clicks, and clicks instead of purchases, to compare which ad people click more.</p>
<h2>What to test, and in which order</h2>
{ol(['<b>The offer.</b> A gift card or a weekend stay? Test two really different ideas, not a detail.', '<b>The angle.</b> A problem, a joy or an occasion. “A back as stiff as a board” versus “An hour when nobody can find you”.', '<b>The person and the place.</b>', '<b>The opening of the video.</b>', '<b>Text and button.</b> Last, because the differences are small.'])}
<h2>How to set it up on Meta</h2>
{ul(['<b>One ad set, three to five videos.</b> Meta splits the budget itself. The winner is the video that gets the most money while its cost per customer holds steady.', '<b>Change one thing.</b> Otherwise you will not know what helped.', '<b>Hands off for at least a week.</b> Any significant change restarts Meta’s learning phase.'])}
<h2>Why the split may not be even</h2>
<p>In a regular campaign Meta does not divide money in half. A video it considers weaker gets small change, and you learn almost nothing about it. For a clean comparison turn on the A/B test in Ads Manager, which splits people into two equal groups. On a small budget it is rarely worth it. Let Meta decide and watch the cost per customer.</p>''',
  [('How many versions should I test?', 'Three to five. More of them split the budget so thin that none collects enough results.'), ('How long should an A/B test run?', 'At least a week, so that every weekday is included, and ideally until each version has twenty results.'), ('What does 95% confidence mean?', 'If both ads were equally good, a gap this large would appear by chance in only five cases out of a hundred.')],
  ['A gap of a few purchases is often luck, so check it first.', 'Test the offer and the angle first, wording last.', 'Three to five videos in one ad set, and a week without changes.'], 'A/B test calculator', ('why-facebook-ads-are-not-working', 'cost-per-acquisition', 'video-ad-hooks'), 'ab-testovani-reklam', ('vecirek', 'restaurace', 'novorocni'), kind='slovnik')

# ------------------------------------------------------------------ Proč nefunguje (od 26. 12. 2026 i s obsahem stránky „jak poznat, že reklama funguje“)
ZDROJ_T = {'cs': '<p class="src">Obvyklé hodnoty: první vteřiny podle Billo (88 tisíc reklam na Metě, první pololetí 2026), nákupy na webu podle Littledata (530 e-shopů, 2026). U kliknutí je 1,5 procenta střed našich vlastních 90 reklam, WordStream uvádí u kampaní na návštěvnost průměr 1,93 procenta.</p>',
           'en': '<p class="src">Usual values: first seconds from Billo (88,000 Meta ads, first half of 2026), purchases on the website from Littledata (530 stores, 2026). For clicks, 1.5 percent is the middle of our own 90 ads, while WordStream gives an average of 1.93 percent for traffic campaigns.</p>'}
n('cs', 'proc-reklama-na-facebooku-nefunguje', 'Proč reklama na Facebooku nefunguje: 8 důvodů a oprava | Reklo',
  'Zjistěte, kde reklama na Facebooku ztrácí lidi: kalkulačka ze čtyř čísel, osm nejčastějších důvodů s opravou a kdy reklamu nechat, přidat nebo vypnout.',
  'Proč reklama na Facebooku nefunguje',
  'Většinou to není rozpočtem. Napřed zjistěte, ve kterém kroku lidi ztrácíte, potom projděte osm důvodů, u každého je i oprava.',
  f"""<h2>Kde přesně lidi ztrácíte</h2>
<p>Opište si čtyři čísla ze Správce reklam. Porovnáme je s obvyklými hodnotami a řekneme, co opravit první.</p>
{calc('trychtyr', 'cs')}
{ZDROJ_T['cs']}
<h2>Osm nejčastějších důvodů</h2>
{tab(('Důvod', 'Jak ho poznáte', 'Oprava'), [('Špatný cíl kampaně', 'cíl je projevený zájem, návštěvnost nebo přidání do košíku', 'Založte kampaň s cílem Prodeje a události Nákup, u služeb Potenciální zákazníci'), ('Chybí měření', 've Správci událostí nejsou nákupy nebo poptávky', 'Nasaďte <a href="/facebook-pixel/">pixel</a> a otestujte ho'), ('Nabídka nikoho nezajímá', 'lidé se dívají, ale neklikají ani se neptají', 'Zkuste jinou službu nebo jiný úhel, ne jiné tlačítko'), ('Web prodej zastaví', 'hodně kliknutí, málo objednávek', 'Projděte nákup na telefonu, dejte cenu a dopravu nahoru'), ('Jedno video běží měsíce', 'roste frekvence i cena', 'Přidejte tři opravdu jiná videa'), ('Video vypadá jako reklama', 'málo lidí vydrží tři vteřiny', 'Bez loga a pozdravu, začněte pohybem'), ('Rozdrobený rozpočet', 'pět kampaní po sto korunách', 'Jedna kampaň, jedna sada, víc videí'), ('Změny každý den', 'u reklamy pořád svítí Učení', 'Týden na ni nesahejte')])}
<h2>Nejdražší chyba, kterou jsme sami naměřili</h2>
<p>U jednoho e-shopu jsme porovnali kampaně ve stejných měsících a na stejné zboží, dohromady přes dva tisíce nákupů. Nákup z kampaní, které měly jako cíl přidání do košíku, vyšel pětkrát dráž než z kampaní nastavených na nákup. Meta vám totiž přivede přesně ty lidi, o které si řeknete. Kdo si řekne o kliknutí, dostane lidi, kteří rádi klikají.</p>
<h2>Čtyři čísla, která stačí hlídat</h2>
{tab(('Číslo', 'Co říká', 'Orientační hodnota'), [('Cena za výsledek', 'kolik stojí zákazník, poptávka nebo rezervace', 'míň, než na něm vyděláte'), ('<a href="/ctr/">CTR</a>', 'jestli lidi nabídka zajímá', '1 až 3 %'), ('<a href="/hook-rate/">Hook rate</a>', 'jestli se u videa zastaví', 'kolem 25 %, pod 15 % vyměňte začátek'), ('Frekvence', 'kolikrát ji viděl jeden člověk', 'do 3 za týden')])}
<h2>Co říkají dohromady</h2>
{tab(('Vidíte', 'Kde je chyba', 'Co udělat'), [('Málo lidí se zastaví', 'první dvě vteřiny', 'Nový začátek, zbytek nechte'), ('Zastaví se, ale neklikají', 'nabídka nebo příliš obecný text', 'Konkrétní přínos do prvního řádku'), ('Klikají, ale nekupují', 'web, cena, doprava, formulář', 'Projděte si nákup na telefonu'), ('Kupují, ale draho', 'malá objednávka nebo špatný cíl kampaně', 'Zkontrolujte, že kampaň cílí na nákup'), ('Cena i frekvence rostou', 'lidé video znají', 'Přidejte jiné, staré vypněte'), ('Všechno sedí', 'nikde', 'Přidejte pětinu rozpočtu')])}
<h2>Je to výsledek, nebo náhoda?</h2>
<p>Dva nákupy nic neznamenají, ani když jsou levné. Počkejte aspoň na dvacet výsledků, u drahých služeb na deset. Do té doby jen kontrolujte, že reklama běží a že web funguje.</p>
{calc('nahoda', 'cs')}
<p>Rozdíl mezi dvěma reklamami si ověříte v <a href="/ab-testovani-reklam/">kalkulačce A/B testu</a>.</p>
<h2>Kdy je opravdu málo rozpočtu</h2>
<p>Když jeden zákazník smí stát 500 Kč a do reklamy dáváte 50 Kč denně, čekáte na první výsledek deset dní a za měsíc jich máte tři. Z toho se nedá nic poznat. Dejte aspoň tolik, aby za týden přišlo pět až deset výsledků, nebo sledujte levnější krok před nákupem, třeba dotaz.</p>
<h2>Kdy reklamu vypnout</h2>
{ul(['Utratila trojnásobek toho, co smí stát jeden zákazník, a žádného nepřivedla.', 'Cena za zákazníka je dva týdny po sobě nad hranicí.', 'Lidé se v komentářích ptají na něco jiného, než prodáváte.'])}
<h2>Meta a účetnictví nikdy nesedí</h2>
<p>Meta si připíše i nákup, který přišel do dne po zhlédnutí reklamy, a naopak neuvidí lidi, kteří odmítli cookies. Jednou měsíčně proto porovnejte celkovou útratu s celkovým počtem nových zákazníků. Tohle číslo vás neošálí.</p>
<h2>Kdy reklama za nic nemůže</h2>
{ul(['Volá se do firmy, kde to nikdo nebere.', 'Na poptávku přijde odpověď za tři dny.', 'Na Googlu máte 3,2 hvězdičky.', 'Konkurence má totéž o třetinu levněji a lidé to vědí.'])}
<p>Video, které už máte, vám zdarma <a href="/hodnoceni-reklamy-zdarma/">ohodnotíme</a> a napíšeme, co na něm opravit.</p>""",
  [('Proč se moje reklama vůbec neukazuje?', 'Nejčastěji je zamítnutá, má moc nízký rozpočet nebo příliš úzký okruh lidí. Ve Správci reklam se podívejte na sloupec Zobrazování.'), ('Za jak dlouho poznám, že reklama funguje?', 'Podle počtu výsledků, ne podle dnů. U e-shopu to bývá do týdne, u drahých služeb do měsíce.'), ('Proč se reklama po pár dnech zhorší?', 'Mírné zhoršení je normální, Meta začíná u lidí, kteří zareagují nejsnáz. Když cena roste dva týdny, je na čase přidat jiné video.'), ('Je chyba v cílení?', 'Dnes málokdy. Meta si lidi najde sama podle toho, kdo na video reaguje. U místní firmy stačí nastavit okruh.'), ('Je hodně lajků dobré znamení?', 'Příjemné, ale o objednávkách neříká skoro nic. Dívejte se na cenu za výsledek.'), ('Mám smazat reklamu a začít znovu?', 'Jen když má špatný cíl. Jinak přidejte do stejné sady nová videa a ta stará nechte doběhnout.')],
  ['Nejdřív zkontrolujte cíl kampaně a měření.', 'Hodně kliknutí a málo objednávek znamená problém na webu.', 'Než něco změníte, počkejte aspoň na dvacet výsledků.', 'Vypněte reklamu, která utratila trojnásobek ceny zákazníka a nikoho nepřivedla.'], 'Proč reklama nefunguje', ('cpa', 'facebook-pixel', 'ab-testovani-reklam', 'hodnoceni-reklamy-zdarma'), 'en/why-facebook-ads-are-not-working', ('tasker-auto', 'vouchery'))
n('en', 'why-facebook-ads-are-not-working', 'Why Are My Facebook Ads Not Working? 8 Reasons and Fixes | Reklo',
  'Find out where your Facebook ads lose people: a calculator that needs four numbers, eight common reasons with fixes, and when to keep, scale or stop an ad.',
  'Why your Facebook ads are not working',
  'Usually it is not the budget. First find the step where you lose people, then go through the eight reasons below. Each one comes with a fix.',
  f"""<h2>Where exactly you lose people</h2>
<p>Copy four numbers from Ads Manager. We compare them with usual values and tell you what to fix first.</p>
{calc('trychtyr', 'en')}
{ZDROJ_T['en']}
<h2>Eight common reasons</h2>
{tab(('Reason', 'How to recognize it', 'Fix'), [('The wrong objective', 'the goal is engagement, traffic or add to cart', 'Create a Sales campaign with the Purchase event, or Leads for services'), ('No tracking', 'Events Manager shows no purchases or leads', 'Install the <a href="/en/meta-pixel/">pixel</a> and test it'), ('Nobody wants the offer', 'people watch but do not click or ask', 'Try another service or another angle, not another button'), ('The website stops the sale', 'many clicks, few orders', 'Go through a purchase on your phone, move price and shipping up'), ('One video running for months', 'frequency and cost both climb', 'Add three videos that are really different'), ('It looks like an ad', 'few people stay for three seconds', 'No logo, no greeting, start with motion'), ('A budget spread too thin', 'five campaigns at $5 each', 'One campaign, one ad set, more videos'), ('Changes every day', 'the ad keeps showing Learning', 'Leave it alone for a week')])}
<h2>The most expensive mistake we measured ourselves</h2>
<p>For one online store we compared campaigns from the same months for the same products, more than 2,000 purchases in total. A purchase from campaigns set to add to cart cost five times as much as one from campaigns set to purchases. Meta brings you exactly the people you ask for. Ask for clicks and you get people who like to click.</p>
<h2>Four numbers worth watching</h2>
{tab(('Number', 'What it tells you', 'Rough value'), [('Cost per result', 'what a customer, a lead or a booking costs', 'less than you earn on it'), ('<a href="/en/click-through-rate/">CTR</a>', 'whether the offer interests people', '1 to 3%'), ('<a href="/en/hook-rate-benchmark/">Hook rate</a>', 'whether they stop at the video', 'around 25%, below 15% change the opening'), ('Frequency', 'how often one person saw it', 'up to 3 a week')])}
<h2>What they say together</h2>
{tab(('You see', 'Where the problem is', 'What to do'), [('Few people stop', 'the first two seconds', 'A new opening, keep the rest'), ('They stop but do not click', 'the offer or a vague text', 'A concrete benefit in the first line'), ('They click but do not buy', 'website, price, shipping, form', 'Go through a purchase on your phone'), ('They buy, but it is expensive', 'small orders or the wrong objective', 'Check that the campaign is set to purchases'), ('Cost and frequency both rise', 'people know the video', 'Add a different one, stop the old one'), ('Everything looks right', 'nowhere', 'Add 20% to the budget')])}
<h2>Is it a result or luck?</h2>
<p>Two purchases mean nothing, even cheap ones. Wait for at least twenty results, or ten for expensive services. Until then only check that the ad runs and the website works.</p>
{calc('nahoda', 'en')}
<p>To compare two ads, use the <a href="/en/ab-test-calculator/">A/B test calculator</a>.</p>
<h2>When the budget really is too small</h2>
<p>If a customer may cost $50 and you spend $5 a day, you wait ten days for the first result and have three in a month. You cannot learn anything from that. Spend enough to get five to ten results a week, or track a cheaper step before the purchase, such as an inquiry.</p>
<h2>When to stop an ad</h2>
{ul(['It has spent three times what a customer may cost and brought none.', 'The cost per customer has been over your limit for two weeks.', 'People in the comments ask about something you do not sell.'])}
<h2>Meta and your books never match</h2>
<p>Meta claims purchases made within a day of seeing an ad, and it misses people who refused tracking. So once a month compare total spend with the total number of new customers. That number will not fool you.</p>
<h2>When the ad is not to blame</h2>
{ul(['The phone rings and nobody picks up.', 'A request gets an answer after three days.', 'You have 3.2 stars on Google.', 'A competitor has the same thing for a third less, and people know it.'])}
<p>We will <a href="/en/free-ad-score/">score a video you already have</a> for free and tell you what to fix.</p>""",
  [('Why are my Facebook ads not delivering?', 'Most often the ad was rejected, the budget is too low or the audience is too narrow. Check the Delivery column in Ads Manager.'), ('How long does it take to know if an ad works?', 'Count results, not days. An online store usually knows within a week, an expensive service within a month.'), ('Why did my ad get worse after a few days?', 'A slight drop is normal, because Meta starts with people who respond most easily. If the cost climbs for two weeks, add a different video.'), ('Is my targeting wrong?', 'Rarely these days. Meta finds people on its own by watching who reacts to the video. A local business only needs to set the radius.'), ('Are many likes a good sign?', 'They are pleasant but say almost nothing about orders. Look at the cost per result.'), ('Should I delete the ad and start over?', 'Only if the objective is wrong. Otherwise add new videos to the same ad set and let the old ones run out.')],
  ['Check the objective and the tracking first.', 'Many clicks and few orders point to the website.', 'Wait for at least twenty results before changing anything.', 'Stop an ad that has spent three times what a customer may cost and brought none.'], 'Why ads are not working', ('cost-per-acquisition', 'meta-pixel', 'ab-test-calculator', 'free-ad-score'), 'proc-reklama-na-facebooku-nefunguje', ('tasker-auto', 'vouchery'))

# ------------------------------------------------------------------ Reels nebo TikTok
n('cs', 'reels-nebo-tiktok', 'Reels, nebo TikTok: kam s videem pro firmu | Reklo',
  'Instagram Reels, nebo TikTok? Srovnání pro malou firmu: kdo tam je, jak se video šíří, co stojí reklama a jestli jde použít stejné video na obojím.',
  'Reels, nebo TikTok?',
  'Obě sítě chtějí stejná videa: krátká, na výšku, z telefonu. Rozdíl je v tom, kdo se dívá a co se stane potom. Tady je srovnání, podle kterého se rozhodnete za minutu.',
  f'''<h2>Srovnání</h2>
{tab(('', 'Instagram Reels', 'TikTok'), [('Kolik lidí je v Česku', '3,95 milionu', '2,13 milionu dospělých'), ('Kdo se dívá', 'široký záběr', 'spíš mladší'), ('Co následuje', 'profil, zpráva, web, příběhy', 'hlavně další videa'), ('Délka', 'nahrajete až 20 minut, neznámým lidem se ukazuje hlavně do 3 minut', '10 minut v aplikaci, 60 minut nahrané video'), ('Hashtagy', 'nejvýš 5', 'nejvýš 5'), ('Zvuk', 'hodně lidí má vypnutý', 'skoro všichni ho mají zapnutý'), ('Reklama', 'spolu s Facebookem, stačí pár set korun denně', 'vyšší minimální rozpočet'), ('Pro koho', 'služby, gastro, salony, ubytování', 'e-shopy, proměny, zajímavá řemesla')])}
<p class="src">Počty lidí: DataReportal, Digital 2026 Czechia, kolik jich jde oslovit reklamou.</p>
<h2>Jde použít stejné video?</h2>
<p>Ano, a měli byste. Jen ho nahrajte jako čistý soubor, ne staženou verzi s vodoznakem TikToku. Instagram videa s cizím vodoznakem ukazuje méně. Popisek přepište tak, aby v něm bylo, co by lidé hledali.</p>
<h2>Kde začít</h2>
{ol(['<b>Máte místní službu?</b> Instagram. Zákaznice si prohlédne profil, napíše a přijde.', '<b>Prodáváte věc do tisíce korun?</b> TikTok i Instagram zároveň, stejná videa.', '<b>Chcete mladší zaměstnance?</b> TikTok. Potkáte je tam spíš než na pracovních portálech.', '<b>Máte čas jen na jedno?</b> Instagram, protože stejné video pustíte jako reklamu i na Facebooku.'])}
<h2>Co ukazují data</h2>
<p>Na 4,5 milionu příspěvků z TikToku vyšlo, že den, hodina, délka a hashtagy dohromady vysvětlí jen asi dvě desetiny procenta rozdílů ve zhlédnutích. Šéf Instagramu zase mluví o třech věcech: jak dlouho se lidé dívají, jestli video někomu pošlou a jestli dají lajk. Technické rozdíly mezi sítěmi tedy neřešte a nahrajte stejné video na obě.</p>''',
  [('Mám být na obou?', 'S videi ano, nahrát je na druhou síť trvá dvě minuty. Reklamu začněte jen na jedné.'), ('Kde má malý účet větší šanci?', 'Na obou podobnou. TikTok ukazuje cizí videa odjakživa, Instagram dělá u Reels totéž.'), ('Vadí vodoznak z TikToku na Instagramu?', 'Ano. Taková videa Instagram méně doporučuje. Nahrávejte původní soubor z telefonu.')],
  ['Místní službě stačí Instagram, e-shopu se vyplatí obojí.', 'Stejné video použijte na obou, ale bez vodoznaku.', 'Reklamu začněte na Metě, jedna běží na Instagramu i Facebooku.'], 'Reels, nebo TikTok', ('reklama-na-tiktoku', 'reklama-na-instagramu', 'jak-dlouhy-ma-byt-reel'), 'en/reels-vs-tiktok', ('tasker-detaily', 'magu-nikola'), kind='porovnani')
n('en', 'reels-vs-tiktok', 'Instagram Reels vs TikTok for Business: Which One? | Reklo',
  'Instagram Reels vs TikTok for a small business: who is there, how videos spread, what ads cost and whether you can post the same video to both.',
  'Reels vs TikTok',
  'Both want the same videos: short, vertical, shot on a phone. The difference is who watches and what happens next. This comparison helps you decide in a minute.',
  f'''<h2>Side by side</h2>
{tab(('', 'Instagram Reels', 'TikTok'), [('Who watches', 'a wide range of ages', 'younger on average'), ('What happens next', 'profile, message, website, stories', 'mostly more videos'), ('Length', 'up to 20 minutes, but strangers mostly see videos under 3', '10 minutes in the app, 60 minutes uploaded'), ('Hashtags', '5 at most', '5 at most'), ('Sound', 'often off', 'almost always on'), ('Ads', 'together with Facebook, from a few dollars a day', 'a higher minimum budget'), ('Good for', 'services, food, salons, places to stay', 'online stores, transformations, unusual trades')])}
<h2>Can you use the same video?</h2>
<p>Yes, and you should. Just upload the clean file, not a downloaded copy with a TikTok watermark, because Instagram shows videos with someone else's watermark less. Rewrite the caption so that it contains the words people would search for.</p>
<h2>Where to start</h2>
{ol(['<b>A local service?</b> Instagram. A customer looks at your profile, writes and comes in.', '<b>Selling something under $50?</b> Both at once, with the same videos.', '<b>Looking for younger staff?</b> TikTok. You will meet them there sooner than on job boards.', '<b>Time for only one?</b> Instagram, because the same video can run as an ad on Facebook too.'])}
<h2>What the data shows</h2>
<p>Across 4.5 million TikTok posts, the day, the hour, the length and the hashtags together explain only about 0.2 percent of the differences in views. The head of Instagram names three things: how long people watch, whether they send the video to someone and whether they like it. So do not worry about technical differences and post the same video to both.</p>''',
  [('Should my business be on both?', 'With videos, yes. Uploading to the second one takes two minutes. Start ads on one platform only.'), ('Where does a small account have a better chance?', 'It is similar. TikTok has always shown videos from strangers, and Reels do the same.'), ('Does a TikTok watermark hurt on Instagram?', 'Yes. Instagram recommends such videos less. Upload the original file from your phone.')],
  ['A local service is fine with Instagram, an online store should use both.', 'Post the same video to both, without a watermark.', 'Start ads on Meta, where one ad runs on Instagram and Facebook.'], 'Reels vs TikTok', ('tiktok-ads-for-business', 'how-to-make-a-facebook-ad', 'how-long-should-a-reel-be'), 'reels-nebo-tiktok', ('tasker-detaily', 'magu-nikola'), kind='porovnani')
