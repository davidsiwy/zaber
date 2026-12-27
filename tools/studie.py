"""Studie na vlastních datech: kdy zveřejňovat, co zvyšuje dosah, délka videa. Čísla počítá vyzkum/seo/oprava26a.py (očištěná o stáří při měření), tady jsou v tools/data."""
from pages import page, ul, ol
from kusy import data, heat, bars2, tiles, pct, num

U, P = '2026-12-26', '2026-12-23'
V = data('vlivy'); S = data('slova'); C = data('casy')


def zdroj(cs, kolik):
    if cs:
        return f'''<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné databáze TikTok-10M: deset milionů příspěvků z let 2022 až 2025, u kterých autor označil místo ve Spojených státech. Nechali jsme si profily, od kterých je v ní aspoň deset příspěvků, a vyřadili placené reklamy. Zbylo {kolik}.</p>
<p>Každý příspěvek jsme porovnali jen s ostatními příspěvky téhož profilu. Velký profil tak nepřebije malý a výsledek říká, o kolik víc nebo míň lidí uvidí <b>váš</b> příspěvek než ten, který dáváte běžně. Pracujeme s logaritmem zhlédnutí, aby výsledek nezkreslilo pár virálních videí. Odečetli jsme i týden zveřejnění a to, jak starý příspěvek byl, když se jeho zhlédnutí zaznamenala.</p>
<p>Co data neumí: ukazují souvislost, ne příčinu. Jsou z TikToku a z Ameriky, Instagram takhle velkou databázi nemá. A jsou v nich jen příspěvky s aspoň 22 lajky, úplně slabé tedy chybí. Víc je na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>. Na vlastním profilu to poznáte až po desítkách příspěvků, dejte tomu aspoň pár měsíců.</p>'''
    return f'''<h2>How we measured it</h2>
<p>We used the public TikTok-10M database: ten million posts from 2022 to 2025 whose authors tagged a place in the United States. We kept profiles with at least ten posts in it and dropped paid ads. That left {kolik}.</p>
<p>Each post was compared only with other posts of the same profile. Big accounts do not drown out small ones, and the result tells you how many more or fewer people see <b>your</b> post compared with what you usually publish. We work with the logarithm of views so that a handful of viral videos cannot distort the picture. We also removed the effect of the week a post went out and of how old it was when its views were recorded.</p>
<p>What the data cannot do: it shows a link, not a cause. It comes from TikTok, because there’s no public database of this size for Instagram. And it only holds posts with at least 22 likes, so the weakest ones are missing. There is more on the page about <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>. Check it on your own profile after two or three months.</p>'''


# ---------------------------------------------------------------- kdy zveřejňovat
DNY = {'cs': ['Pondělí', 'Úterý', 'Středa', 'Čtvrtek', 'Pátek', 'Sobota', 'Neděle'], 'en': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']}
dny = lambda l: [(DNY[l][i], C['den'][i], None, C['den_ci'][i]) for i in range(7)]

page('kdy-pridavat-prispevky-na-instagram-a-tiktok',
     'Kdy přidávat příspěvky na Instagram a TikTok: změřeno | Reklo',
     'Hledáte nejlepší čas na příspěvek? Na 566 tisících příspěvků je vidět, že hodina zhlédnutí skoro nemění a víkend přidá tři procenta. A kdy na čase záleží.',
     'Kdy přidávat příspěvky na Instagram a TikTok',
     'Rady typu „v úterý v 19:00“ znějí přesně, jenže data je nepotvrzují. Na 566 tisících příspěvků vyšlo, že hodina zveřejnění zhlédnutí skoro nemění. Víkend jich přidá asi tři procenta, a to na jednom příspěvku nepoznáte.',
     f'''<h2>Celý týden v jedné tabulce</h2>
<p>Každé políčko říká, o kolik víc nebo míň zhlédnutí měl příspěvek zveřejněný v daný den a dobu proti tomu, co stejný profil dostává běžně. Časy jsou místní.</p>
{heat('cs')}
<p>Žádná doba nevyčnívá. Rozdíl do tří procent může být náhoda a větší má jen asi čtvrtina políček, nejčastěji o víkendu. Mezi sedmou ráno a jedenáctou večer se jednotlivé hodiny liší nejvýš o čtyři procenta. To je rozdíl mezi tisícem a tisíci čtyřiceti lidmi.</p>
<h2>Který den je nejlepší</h2>
{bars2(dny('cs'), 'cs', 'Zhlédnutí proti obvyklému příspěvku téhož profilu. Odchylka je zhruba 1,3 procenta. Šedá znamená, že rozdíl může být náhoda.', 1)}
<p>Sobota a neděle vycházejí o tři procenta líp, od pondělí do čtvrtka je to o procento až dvě horší. Pokud vám o víkendu něco vzniká, nenechávejte si to na úterý. Kvůli třem procentům ale nemusíte v neděli do práce.</p>
<h2>Proč na hodině skoro nezáleží</h2>
<p>Dřív sítě řadily příspěvky podle času, takže kdo zveřejnil v poledne, toho večer nikdo neviděl. Dnes je řadí podle zájmu. Video, které lidi baví, se ukazuje hodiny i dny po zveřejnění, a jestli odešlo v sedm, nebo v devět, je druhý den jedno.</p>
<p>Příspěvky jednoho profilu se přitom liší obrovsky, každý desátý má víc než desetkrát tolik zhlédnutí co obvykle. Den a hodina z těch rozdílů nevysvětlí ani desetinu procenta.</p>
<h2>Kdy na čase přece jen záleží</h2>
{ul(['<b>Obsah, který rychle vyprší.</b> Polední menu dejte ráno mezi devátou a desátou, volný termín na dnešek hned, jak vznikne, pozvánku na sobotu ve čtvrtek.',
     '<b>Příběhy (Stories).</b> Zmizí za 24 hodin a vidí je hlavně vaši sledující. Tady se vyplatí trefit dobu, kdy bývají na telefonu.',
     '<b>Živé vysílání.</b> Potřebuje lidi právě teď.',
     '<b>Komentáře.</b> Zveřejněte, když budete mít další hodinu čas odpovídat. Kdo se zeptá na cenu a dostane odpověď druhý den, mohl už nakoupit jinde.'])}
<h2>Proč jinde najdete přesné hodiny</h2>
<p>Hodně přehledů porovnává průměry všech profilů dohromady. Když pak velké profily přidávají večer, vyjde jako nejlepší večer, i když za tím stojí velikost profilu. My porovnáváme každý profil jen s ním samotným. A počítáme jen s příspěvky starými aspoň dva měsíce. Než jsme to začali dělat, vycházela nám sobota skoro o dvanáct procent líp, jenže za tím bylo hlavně to, že se zhlédnutí víkendových příspěvků zapisovala později.</p>
<h2>Jak si tedy vybrat čas</h2>
{ol(['Vyberte si dva až tři pevné dny v týdnu, které zvládnete dodržet.',
     'Hodinu zvolte podle sebe: kdy máte příspěvek hotový a kdy stihnete odpovídat.',
     'Po dvou měsících porovnejte víkend a všední dny na vlastním profilu. V Přehledech na Instagramu i v TikTok Studiu uvidíte zhlédnutí každého příspěvku.',
     'Čas, který byste strávili hledáním ideální hodiny, dejte radši do prvních dvou vteřin videa.'])}
{zdroj(True, '1,2 milionu příspěvků, u kterých známe místní čas. Den a hodinu počítáme jen z příspěvků, které byly v době měření staré aspoň dva měsíce. Je jich 566 569 od 86 610 profilů')}''',
     [('Kdy je nejlepší čas přidat příspěvek na Instagram?', 'Žádná hodina zhlédnutí výrazně nezvedá. V našich datech z TikToku se hodiny mezi sedmou ráno a jedenáctou večer liší jen o čtyři procenta. Vyberte si čas, který dokážete dodržet a kdy stihnete odpovídat na komentáře.'),
      ('Je lepší přidávat ráno, nebo večer?', 'Vyjde to stejně. Rozdíl mezi dopolednem a večerem je menší než odchylka měření.'),
      ('Který den je na příspěvky nejhorší?', 'Od pondělí do čtvrtka mají příspěvky o procento až dvě méně zhlédnutí, o víkendu o tři víc. Na jednom příspěvku to nepoznáte.'),
      ('Jak často mám přidávat?', 'Tolik, kolik vydržíte celý rok. Pro malou firmu jsou rozumné dva až tři příspěvky týdně. Lepší dva dobré než pět do počtu.'),
      ('Navrhne mi Reklo čas zveřejnění?', 'Ano. Ke každému příspěvku dostanete den a hodinu a v aplikaci uvidíte celý týden dopředu. Čas berte jako pohodlný rozvrh, o zhlédnutích rozhodují jiné věci.')],
     videos=[], kind='studie', dataset='den-a-hodina.csv', label='Kdy přidávat příspěvky', updated=U, published=P, alt='en/best-time-to-post-on-tiktok-and-instagram',
     short=['Mezi sedmou ráno a jedenáctou večer se hodiny liší jen o čtyři procenta.', 'Víkend má asi o 3 % víc zhlédnutí, pondělí až čtvrtek o 1 až 2 % míň.', 'Den i hodina dohromady vysvětlí méně než desetinu procenta rozdílů mezi příspěvky téhož profilu.', 'Přesný čas řešte jen u obsahu, který rychle vyprší: polední menu, volný termín, pozvánka.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'jak-dlouhy-ma-byt-reel', 'jak-natocit-reels'])

page('best-time-to-post-on-tiktok-and-instagram',
     'Best Time to Post on TikTok and Instagram, Measured | Reklo',
     'Looking for the best time to post? Across 566,000 posts the hour hardly changes views and the weekend adds three percent. Plus the cases when timing matters.',
     'The best time to post on TikTok and Instagram',
     'Advice like "Tuesday at 7 PM" sounds precise, but the data does not back it up. Across 566,000 posts, the hour barely changes views. The weekend adds about three percent, and you will not notice that on a single post.',
     f'''<h2>The whole week in one chart</h2>
<p>Each cell shows how many more or fewer views a post got on that day and at that time compared with what the same profile usually gets. Times are local.</p>
{heat('en')}
<p>No time stands out. A difference of up to three percent may be luck, and about a quarter of the cells go beyond that, most of them on the weekend. Between 7 AM and 11 PM, single hours are at most four percent apart. That is the difference between 1,000 people and 1,040.</p>
<h2>Which day is best</h2>
{bars2(dny('en'), 'en', 'Views compared with the usual post of the same profile. The margin is about 1.3 percent. Gray means the difference may be luck.', 1)}
<p>Saturday and Sunday come out three percent ahead, Monday through Thursday one to two percent behind. If you make something over the weekend, do not save it for Tuesday. But three percent is no reason to work on a Sunday.</p>
<h2>Why the hour hardly matters</h2>
<p>Feeds used to be sorted by time, so whatever you posted at noon was buried by the evening. Today they are sorted by interest. A video people enjoy keeps being shown for hours and days, and by the next morning it no longer matters whether it went out at seven or at nine.</p>
<p>Posts of one profile differ enormously: one in ten gets more than ten times the usual views. Day and hour together explain less than a tenth of a percent of those differences.</p>
<h2>When timing does matter</h2>
{ul(['<b>Content that expires.</b> Post the lunch menu between nine and ten in the morning, an open slot for today as soon as it opens, and a Saturday invitation on Thursday.',
     '<b>Stories.</b> They disappear in 24 hours and mostly reach your followers, so it pays to catch the time they are on their phones.',
     '<b>Live video.</b> It needs people right now.',
     '<b>Comments.</b> Publish when you have the next hour free to answer. Someone who asks for a price and hears back tomorrow may have bought elsewhere.'])}
<h2>Why other guides give you exact hours</h2>
<p>Many overviews compare averages across all profiles. If big accounts happen to post in the evening, the evening wins, even though the size of the account is behind it. We compare every profile only with itself. We also count only posts that are at least two months old. Before we did that, Saturday came out almost twelve percent ahead, but mostly because the views of weekend posts had been recorded later.</p>
<h2>So how do you pick a time?</h2>
{ol(['Choose two or three fixed days a week that you can keep.',
     'Choose the hour that suits you: when the post is ready and when you can answer comments.',
     'After two months, compare weekends with weekdays on your own profile. Instagram Insights and TikTok Studio show the views of every post.',
     'Put the time you would have spent hunting for the perfect hour into the first two seconds of the video.'])}
{zdroj(False, '1.2 million posts whose local time we know. Days and hours are counted on 566,569 of them from 86,610 profiles, all at least two months old when measured')}''',
     [('What is the best time to post on Instagram?', 'No hour lifts views in a way you would notice. In our TikTok data the hours between 7 AM and 11 PM are only four percent apart. Pick a time you can stick to, when you’re also free to answer comments.'),
      ('What is the best time to post on TikTok?', 'Any time you can keep. Saturday and Sunday get about three percent more views than your usual post, and during the day the hour changes views by four percent at most.'),
      ('Is it better to post in the morning or in the evening?', 'It comes out the same. The gap between morning and evening is smaller than the margin of the measurement.'),
      ('What is the worst day to post?', 'Monday through Thursday get one to two percent fewer views, the weekend three percent more. You will not notice it on a single post.'),
      ('How often should I post?', 'As often as you can keep up for a year. For a small business, two to three posts a week is reasonable. Two good ones beat five fillers.')],
     videos=[], kind='studie', dataset='den-a-hodina.csv', label='Best time to post', updated=U, published=P, lang='en', alt='kdy-pridavat-prispevky-na-instagram-a-tiktok',
     short=['Between 7 AM and 11 PM, the hours are just four percent of views apart.', 'Weekends get about 3% more views, Monday through Thursday 1 to 2% fewer.', 'Day and hour together explain less than a tenth of a percent of the differences between posts of one profile.', 'Care about the exact time only for content that expires: a lunch menu, an open slot, an invitation.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'how-long-should-a-reel-be', 'how-to-make-reels-for-business'])

# ---------------------------------------------------------------- co zvyšuje dosah
def sl(cs):
    P = [('dil1', 'První díl seriálu, „1. díl“', 'The first part of a series'), ('zvuk', 'Vlastní zvuk místo písničky z knihovny', 'Your own sound instead of a library song'), ('vtip', 'Něco vtipného', 'Something funny'), ('navod', 'Návod, jak na to', 'A how-to or tutorial'),
         ('odpoved', 'Odpověď na komentář nebo dotaz', 'A reply to a comment or question'), ('cekejte', '„Počkejte do konce“', '"Wait for it"'), ('dil2', 'Druhý a další díl', 'The second and later parts'), ('cena', 'Cena v popisku', 'A price in the caption'),
         ('viral', 'Hashtag #viral', 'The #viral hashtag'), ('trending', 'Hashtag #trending', 'The #trending hashtag'), ('fyp', 'Hashtag #fyp', 'The #fyp hashtag'), ('recept', 'Recept', 'A recipe'), ('otazka', 'Otázka v popisku', 'A question in the caption'),
         ('promena', 'Proměna před a po', 'Before and after'), ('tip', 'Tip, rada', 'A tip'), ('new', 'Slovo „nové“', 'The word "new"'), ('love', 'Slovo „miluju“', 'The word "love"'), ('komentujte', '„Napište, označte kamaráda“', '"Comment", "tag a friend"'),
         ('objednejte', '„Objednejte, rezervujte“', '"Book now", "order now"'), ('odkaz', '„Odkaz v profilu“', '"Link in bio"'), ('sledujte', '„Sledujte nás“', '"Follow us"'), ('soutez', 'Soutěž o ceny', 'A giveaway'),
         ('zakulisi', '„Zákulisí“', '"Behind the scenes"'), ('sleva', 'Sleva', 'A discount'), ('den', '„Den se mnou“', '"A day in my life"')]
    w = 'příspěvků' if cs else 'posts'; l = 'cs' if cs else 'en'; Z = V['zvuk']['vse']
    X = lambda k: (Z[1], Z[0], Z[2]) if k == 'zvuk' else (S[k]['r'], S[k]['n'], S[k]['ci'])
    return [(c if cs else e, X(k)[0], f'{num(X(k)[1], l)} {w}', X(k)[2]) for k, c, e in P]


page('co-zvysuje-dosah-na-instagramu-a-tiktoku',
     'Co opravdu zvyšuje dosah: 4,5 milionu příspěvků | Reklo',
     'Změřili jsme 4,5 milionu příspěvků z TikToku. Vlastní zvuk přidá 17 % zhlédnutí, návod 13 %, sleva jich 16 % ubere. A na čem skoro nezáleží.',
     'Co opravdu zvyšuje dosah příspěvků',
     'Nejlepší hodina, správná délka, třicet hashtagů. Změřili jsme 4,5 milionu příspěvků, abychom zjistili, kolik na tom záleží. Krátká odpověď: skoro vůbec. Zato je dobře vidět, na jaký obsah lidé reagují a který je odrazuje.',
     f'''<h2>Na čem skoro nezáleží</h2>
<p>Příspěvky jednoho profilu se od sebe liší obrovsky. Desetina má víc než desetkrát tolik zhlédnutí co obvykle, desetina méně než pětinu. Spočítali jsme, jakou část těch rozdílů vysvětlí věci, které se nejčastěji radí ladit:</p>
{tiles([('0,008 %', 'hodina zveřejnění'), ('0,015 %', 'den v týdnu'), ('0,12 %', 'délka videa'), ('0,02 %', 'počet hashtagů'), ('0,01 %', 'délka popisku'), ('0,17 %', 'vlastní zvuk, nebo písnička z knihovny')])}
<p>Všechno dohromady nedá ani půl procenta. Čím to je u zbytku, z těchhle dat vyčíst nejde: je v něm samotné video, náhoda i to, komu ho síť ukáže jako prvnímu.</p>
<h2>Co zhlédnutí přidává a co ubírá</h2>
<p>Popisek prozradí, o čem příspěvek je. Porovnali jsme proto příspěvky, ve kterých se dané slovo nebo formát objeví, s ostatními příspěvky stejných profilů. Na jednom příspěvku takový rozdíl nepoznáte, na stovce ano.</p>
{bars2(sl(True), 'cs', 'Rozdíl ve zhlédnutí proti ostatním příspěvkům téhož profilu. Odchylka je většinou do tří procent, u „počkejte do konce“, soutěží, zákulisí a „den se mnou“ kolem pěti. Šedá znamená, že rozdíl může být náhoda.', 0)}
<h2>Co z toho plyne</h2>
<p><b>Nechte znít vlastní zvuk.</b> Hlas, práce nebo ruch místa mají proti písničce z knihovny o 17 procent víc zhlédnutí. Je to nejlevnější úprava ze všech a drží u malých i velkých profilů.</p>
<p><b>Lidé chtějí odpovědi a návody.</b> Hodně přidává video, které odpovídá na konkrétní dotaz z komentářů, a video, které ukáže, jak na to. Návody si lidé navíc o třetinu až polovinu častěji ukládají.</p>
<p><b>Cena neodrazuje, sleva ano.</b> Příspěvky s cenou v popisku mají o sedm procent víc zhlédnutí, příspěvky se slevou o šestnáct procent méně. Lidi zajímá, kolik věc stojí, ne o kolik jste ji zlevnili.</p>
<p><b>Kdo něco chce, ztrácí.</b> Sledujte nás, objednejte, odkaz v profilu, označte kamaráda, sleva, soutěž: všechno to, čím firma o něco žádá, zhlédnutí ubírá. Neznamená to, že nemáte prodávat. Jen to dělejte v reklamě, kde si zobrazení koupíte, a běžný příspěvek nechte něco dát.</p>
<p><b>Nálepka nestačí.</b> „Zákulisí“ a „den se mnou“ patří k nejčastějším radám, a přitom vycházejí nejhůř. Pokud v zákulisí něco zajímavého vzniká, řekněte rovnou co: „Takhle se plní tři sta makronek před svatbou.“</p>
<h2>Kolik záleží na jednom povedeném příspěvku</h2>
{tiles([('60 %', 'všech zhlédnutí přinese typickému profilu nejlepší desetina příspěvků'), ('5 %', 'zbude na celou slabší polovinu'), ('+40 %', 'mají příspěvky těsně před trhákem a hned po něm')])}
<p>Většina příspěvků zůstane nenápadná, i když děláte všechno dobře. Vezměte osm po sobě jdoucích příspěvků místní firmy a zhruba v každém třetím případě mezi nimi nebude ani jeden s pětinásobkem jejích obvyklých zhlédnutí. Nehodnoťte proto po třech pokusech, ale po dvaceti.</p>
<p>Když se ale jeden povede, zvedne i sousedy. Příspěvek, který vyšel těsně před ním, má asi o 40 procent víc zhlédnutí než ostatní, stejně jako ten hned po něm. Není to jen dobré období: příspěvky změřené ještě předtím, než trhák vyšel, žádnou výhodu neměly. Lidé tedy nejspíš přijdou na profil a pustí si i starší videa. Mějte tam co pustit a po trháku několik dní nepřestávejte, výhoda se vytrácí zhruba po deseti příspěvcích.</p>
<h2>Pět příspěvků na příští dva týdny</h2>
{ol(['Vezměte poslední dotaz od zákazníka a odpovězte na něj videem. Dotaz napište na obrazovku.', 'Ukažte jeden postup, který děláte každý den, od začátku do hotového výsledku, a nechte slyšet práci.', 'Najděte příspěvek, který měl u vás nejvíc zhlédnutí, a natočte k němu druhý díl.', 'Řekněte, kolik něco stojí a co za to člověk dostane.', 'Natočte věc, které se v práci smějete. Skutečnou, ne sehranou.'])}
<p>Nemáte čas točit? <a href="/#start">Reklo udělá příspěvky z toho, co už máte na webu</a> nebo v telefonu, a ke každému napíše popisek podle těchhle pravidel.</p>
{zdroj(True, '4,47 milionu příspěvků od 172 512 profilů')}''',
     [('Pomáhá hashtag #fyp?', 'Skoro ne. Příspěvky s #fyp nebo #foryou mají o tři procenta víc zhlédnutí než ostatní příspěvky stejných profilů, ty s #trending o čtyři a ty s #viral o šest.'),
      ('Mám psát do popisku výzvu ke komentování?', 'U běžného příspěvku raději ne. Výzvy typu „napište do komentářů“ nebo „označte kamaráda“ jdou ruku v ruce s menším počtem zhlédnutí, zhruba o osm procent. Lepší je odpovědět na komentář, který už přišel.'),
      ('Proč soutěže snižují dosah?', 'Soutěž zajímá hlavně lidi, kteří chtějí výhru, ne ty, které zajímá váš obor. Zhlédnutí mají takové příspěvky asi o 14 procent méně, i když se častěji sdílejí.'),
      ('Platí to i pro reklamy?', 'Ne. V placené reklamě výzva a nabídka být mají. Tam za zobrazení platíte a potřebujete, aby člověk něco udělal. Pravidla pro reklamy máme zvlášť.')],
     videos=[], kind='studie', dataset='co-zvysuje-dosah.csv', label='Co zvyšuje dosah', updated=U, published=P, alt='en/what-gets-more-views-on-tiktok-and-instagram',
     short=['Hodina, den, délka, hashtagy a zvuk dohromady vysvětlí méně než půl procenta rozdílů.', 'Přidává vlastní zvuk (+17 %), vtip (+14 %), návod (+13 %), odpověď na komentář (+12 %) a cena v popisku (+7 %).', 'Ubírá sleva (−16 %), soutěž (−14 %), „sledujte nás“ (−12 %) a „odkaz v profilu“ (−11 %).', 'Jeden povedený příspěvek zvedne asi o 40 % i ty, které vyšly těsně před ním a po něm.'],
     rel=['kdy-pridavat-prispevky-na-instagram-a-tiktok', 'jak-natocit-reels', 'jak-dlouhy-ma-byt-reel'])

page('what-gets-more-views-on-tiktok-and-instagram',
     'What Actually Gets More Views: 4.5 Million Posts Measured | Reklo',
     'We measured 4.5 million TikTok posts. Your own sound adds 17% more views, a how-to 13%, a discount takes 16% away. Plus what Instagram says about its algorithm.',
     'What actually gets more views',
     'The best hour, the right length, thirty hashtags. We measured 4.5 million posts to find out how much any of it matters. The short answer: hardly at all. What does show up clearly is the kind of content people respond to, and the kind that puts them off.',
     f'''<h2>What hardly matters</h2>
<p>Posts of one profile differ enormously. One in ten gets more than ten times the usual views, one in ten less than a fifth of them. We worked out how much of those differences is explained by the things people are most often told to optimize:</p>
{tiles([('0.008%', 'hour of posting'), ('0.015%', 'day of the week'), ('0.12%', 'video length'), ('0.02%', 'number of hashtags'), ('0.01%', 'caption length'), ('0.17%', 'your own sound or a library song')])}
<p>All of it together does not reach half a percent. This data can’t say what is behind the rest, but it’s most likely the video itself, luck and who the app shows it to first.</p>
<h2>What adds views and what takes them away</h2>
<p>A caption gives away what a post is about. So we compared posts containing a given word or format with other posts of the same profiles. You won’t notice such a difference on one post, but you will on a hundred.</p>
{bars2(sl(False), 'en', 'Difference in views compared with the other posts of the same profile. The margin is mostly within three percent, and about five for "wait for it", giveaways, "behind the scenes" and "a day in my life". Gray means the difference may be luck.', 0)}
<h2>What to make of it</h2>
<p><b>Keep your own sound.</b> A voice, the work itself or the noise of the place gets 17 percent more views than a song from the library. It is the cheapest change of all, and it holds for small and large profiles.</p>
<p><b>People want answers and how-tos.</b> A video that answers a real question from the comments adds a lot, and so does one that shows how to do something. People also save how-tos about a third to a half more often.</p>
<p><b>A price does not put people off, a discount does.</b> Posts with a price in the caption get seven percent more views, posts with a discount sixteen percent fewer. People want to know what a thing costs, not how much you took off.</p>
<p><b>Whoever asks for something loses.</b> Follow us, order now, link in bio, tag a friend, a discount, a giveaway: everything a business uses to ask for something goes with fewer views. That does not mean you should not sell. Sell in ads, where you pay for the views, and let ordinary posts give something.</p>
<p><b>A label is not enough.</b> "Behind the scenes" and "a day in my life" are among the most common tips, yet they come out worst. If something interesting happens behind the scenes, say what it is: "This is how we fill three hundred macarons before a wedding."</p>
<h2>How much one good post matters</h2>
{tiles([('60%', 'of all views on a typical profile come from the best tenth of its posts'), ('5%', 'are left for the whole weaker half'), ('+40%', 'more views for the posts right before and right after a hit')])}
<p>Most posts stay quiet even when you do everything right. Take eight posts in a row from a local business, and in about one case in three none of them will reach five times its usual views. So judge after twenty tries, not after three.</p>
<p>When one does take off, it lifts its neighbors too. The post published right before it gets about 40 percent more views than the rest, and so does the one right after. It is not just a good period: posts measured before the hit went out showed no lift at all. Most likely people come to the profile and watch older videos too. So have something there to watch, and keep posting for a while after a hit. The lift fades after about ten posts.</p>
<h2>What Instagram says about its algorithm</h2>
<p>Instagram does not publish data like this, but its head Adam Mosseri said in January 2025 which three signals matter most: how long people watch, how many of them like the post and how many send it to someone. Sends count most with people who do not follow you. The app ranks each place separately: Reels are shown mostly to people who do not know you, Stories mostly to your followers, and the feed mixes both.</p>
<p>So a Reel for new people needs a reason to send it to somebody. A tip on where to go, an answer to a question many people have, or something funny from work does that better than a pretty shot.</p>
<h2>Five posts for the next two weeks</h2>
{ol(['Take the last question a customer asked and answer it on video. Put the question on screen.', 'Show one thing you do every day, from the start to the finished result, and let people hear the work.', 'Find your most watched post and film part two.', 'Say what something costs and what people get for it.', 'Film the thing you laugh about at work. A real one, not a sketch.'])}
<p>No time to film? <a href="/en/#start">Reklo makes posts from what is already on your website</a> or on your phone and writes each caption by these rules.</p>
{zdroj(False, '4.47 million posts from 172,512 profiles')}''',
     [('Does the #fyp hashtag work?', 'Barely. Posts with #fyp or #foryou get about three percent more views than other posts of the same profiles, those with #trending four percent and those with #viral six.'),
      ('How does the Instagram algorithm work in 2027?', 'It ranks every place separately. According to Instagram, the three strongest signals are watch time, likes and sends, and sends matter most with people who do not follow you yet.'),
      ('Should I ask people to comment?', 'Better not in an ordinary post. Lines like "comment below" or "tag a friend" go hand in hand with about eight percent fewer views. Answer a comment you already have instead.'),
      ('Why do giveaways lower reach?', 'A giveaway interests people who want the prize, not people who care about what you do. Such posts get about 14 percent fewer views, even though they are shared more often.'),
      ('Is it the same for ads?', 'No. A paid ad should have an offer and a call to action. There you pay for the views and need people to do something. We keep separate rules for ads.')],
     videos=[], kind='studie', dataset='co-zvysuje-dosah.csv', label='What gets more views', updated=U, published=P, lang='en', alt='co-zvysuje-dosah-na-instagramu-a-tiktoku',
     short=['Hour, day, length and hashtags together explain less than half a percent of the differences.', 'What adds views: your own sound (+17%), humor (+14%), a how-to (+13%), a reply to a comment (+12%) and a price in the caption (+7%).', 'What costs views: a discount (−16%), a giveaway (−14%), "follow us" (−12%) and "link in bio" (−11%).', 'One hit also lifts the posts right before and after it, by about 40%.'],
     rel=['best-time-to-post-on-tiktok-and-instagram', 'how-to-make-reels-for-business', 'how-long-should-a-reel-be'])


# ---------------------------------------------------------------- délka
def dl(cs, k):
    N = {'01 1-5': ('do 5 s', 'up to 5 s'), '02 6-10': ('6 až 10 s', '6–10 s'), '03 11-15': ('11 až 15 s', '11–15 s'), '04 16-20': ('16 až 20 s', '16–20 s'), '05 21-30': ('21 až 30 s', '21–30 s'), '06 31-45': ('31 až 45 s', '31–45 s'), '07 46-60': ('46 až 60 s', '46–60 s'),
         '08 61-90': ('1 až 1,5 min', '1–1.5 min'), '09 91-120': ('1,5 až 2 min', '1.5–2 min'), '10 121-180': ('2 až 3 min', '2–3 min'), '11 181-300': ('3 až 5 min', '3–5 min'), '12 300+': ('přes 5 min', 'over 5 min')}
    return [(N[r['b']][0 if cs else 1], r['pct'], (num(r['n'], 'cs' if cs else 'en') + (' příspěvků' if cs else ' posts')), 2) for r in V[k] if r['b'] in N]


page('jak-dlouhy-ma-byt-reel',
     'Jak dlouhý má být Reel, TikTok a reklamní video | Reklo',
     'Jak dlouhý má být Reel nebo TikTok? Změřeno na 4,5 milionu videí: u malých a velkých profilů to vychází opačně. Limity sítí a délka reklamního videa.',
     'Jak dlouhý má být Reel, TikTok a reklama',
     'Sedm vteřin, patnáct, nebo minuta? Na 4,5 milionu videí je vidět, že jedna správná délka neexistuje. Malým profilům vycházejí líp krátká videa, velkým dlouhá, a ani jedno nerozhodne tolik jako to, jestli se ve videu pořád něco děje.',
     f'''<h2>Zhlédnutí podle délky</h2>
<p>Profily, které obvykle sbírají aspoň 500 lajků:</p>
{bars2(dl(True, 'dur2'), 'cs', None, 0)}
<p>Profily, které obvykle sbírají méně než 150 lajků:</p>
{bars2(dl(True, 'dur3'), 'cs', 'TikTok, zhlédnutí proti obvyklému příspěvku téhož profilu. U malých profilů berte čísla s rezervou: příspěvky s méně než 22 lajky v databázi chybí a u nich to zkresluje nejvíc.', 0)}
<p>Kdo má publikum, tomu se vyplácí dlouhé video, u kterého lidé vydrží. Kdo začíná, má to snazší s videem do deseti vteřin. Nejslabší je prostředek: u velkých profilů zhruba od dvaceti vteřin do minuty, u malých od tři čtvrtě minuty do tří minut. Pozor ale na příčinu: dlouhé video většinou zveřejní jen ten, kdo má co vyprávět.</p>
<h2>Drží krátká videa líp?</h2>
<p>Ne. U 2 469 krátkých videí ze Snapchatu známe i skutečnou dobu sledování. Porovnali jsme třetinu, u které lidé zůstali nejdéle, s třetinou, u které zůstali nejkratší dobu. Prostřední třetinu jsme vynechali. Kdyby na délce nezáleželo, patřila by do té lepší polovina videí každé délky. Z videí do sedmi vteřin jich do ní patřilo 43 procent, z videí od 35 vteřin do minuty 55 procent. Krátké video tedy není pojistka. Když se v něm nic nestane, přejedou ho lidé stejně.</p>
<h2>Jak délku zvolit</h2>
{ul(['<b>Jeden obraz nebo vtip:</b> 5 až 10 vteřin. Skončete hned po pointě.', '<b>Místo, kam jít:</b> 10 až 15 vteřin, čtyři až šest záběrů.', '<b>Proměna před a po:</b> 10 až 20 vteřin, výsledek až na konci.', '<b>Odpověď na jednu otázku:</b> 15 až 30 vteřin.', '<b>Postup nebo příběh s hlasem:</b> 30 až 70 vteřin, klidně víc, když každý krok přidá něco nového.'])}
<p>Jednoduchá zkouška: pusťte si video a každé tři vteřiny ho zastavte. Když nevíte, proč by tam člověk měl zůstat, ten kus vystřihněte.</p>
<h2>Jak dlouhé má být reklamní video</h2>
<p>Reklamy pro Vista Resort, Tasker a Magu stříháme na 12 až 25 vteřin. Je to zkušenost, ne změřená hranice: kratší nestihne ukázat situaci, změnu a výsledek, a právě příběh s posunem lidi v našich {'<a href="/co-prodava-ve-video-reklamach/">90 rozebraných reklamách</a>'} zastavoval nejvíc. Co se do půl minuty nevejde, patří do druhé reklamy s jiným úhlem.</p>
<p>Firmy na TikToku točí delší. Obvyklá placená reklama tam má 34 vteřin, u prodejců s obchodem přímo na TikToku 24. Spočítali jsme to z 69 284 reklam od 32 tisíc účtů.</p>
{ol(['0 až 1 s: detail v pohybu nebo člověk uprostřed děje, bez loga.', '1 až 6 s: situace nebo problém, který zákazník zná.', '6 až 8 s: co mu nabízíte.', '8 až 18 s: ukázka, jak to vypadá ve skutečnosti.', '18 až 20 s: jedna věta, co má udělat.'])}
<h2>Limity sítí</h2>
<div class="tw"><table><thead><tr><th>Síť</th><th>Nejvýš</th><th>Na co myslet</th></tr></thead><tbody>
<tr><th>Instagram Reels</th><td>20 minut</td><td>Reels delší než 3 minuty Instagram nedoporučuje lidem, kteří vás nesledují</td></tr>
<tr><th>TikTok</th><td>10 minut z aplikace, 60 minut nahraného videa</td><td>Dlouhá videa potřebují hlas a děj</td></tr>
<tr><th>YouTube Shorts</th><td>3 minuty</td><td>Delší video se zařadí mezi běžná</td></tr>
<tr><th>Facebook Reels</th><td>bez pevného limitu</td><td>Všechna videa se dnes zveřejňují jako Reels</td></tr>
</tbody></table></div>
<p class="src">Limity podle nápovědy sítí a přehledu Buffer, stav prosinec 2026.</p>
{zdroj(True, '4,47 milionu příspěvků od 172 512 profilů')}''',
     [('Jak dlouhý může být Reel na Instagramu?', 'Až 20 minut. Lidem, kteří vás nesledují, ale Instagram doporučuje jen Reels do tří minut.'),
      ('Jak dlouhé má být reklamní video?', 'My stříháme na 12 až 25 vteřin, ať se do nich vejde situace, změna a nabídka. Přesnou hranici změřenou nemáme. Obvyklá reklama na TikToku má 34 vteřin.'),
      ('Jsou kratší videa lepší?', 'Jen u malých profilů. Videa do pěti vteřin tam mají o 39 procent víc zhlédnutí, berte to ale s rezervou. Větším profilům vycházejí líp videa nad minutu. Zkracujte, jen dokud ve videu nic nechybí.'),
      ('Kdy v reklamě říct cenu?', 'Až po problému, zhruba v šesté až osmé vteřině. Videa, která s nabídkou začínala, zastavila v našich datech míň lidí.'),
      ('Kolik vteřin mám na zaujetí?', 'Zhruba první dvě. V nich musí být vidět něco, u čeho se člověk zastaví, a slyšet zvuk.')],
     videos=[], kind='studie', dataset='delka-videa.csv', label='Jak dlouhý má být Reel a reklama', updated=U, published=P, alt='en/how-long-should-a-reel-be',
     short=['Větším profilům vycházejí líp videa nad minutu, malým videa do deseti vteřin.', 'Nejslabší je prostředek: u větších profilů 20 vteřin až minuta, u malých 45 vteřin až 3 minuty.', 'Reels delší než 3 minuty Instagram nedoporučuje lidem, kteří vás nesledují.', 'Reklamy stříháme na 12 až 25 vteřin, obvyklá reklama na TikToku má 34.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'co-prodava-ve-video-reklamach', 'jak-natocit-reels'])

page('how-long-should-a-reel-be',
     'How Long Should a Reel, TikTok or Video Ad Be? | Reklo',
     'How long should a Reel, a TikTok or a video ad be? Measured on 4.5 million videos: small and large profiles see the opposite. Plus current platform limits.',
     'How long should a Reel, a TikTok or a video ad be?',
     'Seven seconds, fifteen, or a minute? Across 4.5 million videos there is no single right length. Small profiles do better with short videos, large ones with long videos, and neither matters as much as whether something keeps happening.',
     f'''<h2>Views by length</h2>
<p>Profiles that usually get at least 500 likes:</p>
{bars2(dl(False, 'dur2'), 'en', None, 0)}
<p>Profiles that usually get fewer than 150 likes:</p>
{bars2(dl(False, 'dur3'), 'en', 'TikTok, views compared with the usual post of the same profile. Take the numbers for small profiles with caution: posts with fewer than 22 likes are missing from the database, and that distorts small profiles the most.', 0)}
<p>If you have an audience, a long video that people stay with pays off. If you are starting out, a video of up to ten seconds is the easier way. For large profiles the weakest stretch is from about twenty seconds to a minute, for small ones from about 45 seconds to three minutes. Mind the cause though: a long video mostly gets published by someone who has a story to tell.</p>
<h2>Do short videos hold people better?</h2>
<p>No. For 2,469 short Snapchat videos we also know the real watch time. We compared the third people stayed with longest and the third they stayed with least. We left out the middle third, so if length didn’t matter, half of the videos of any length would come from the better one. Of videos under seven seconds, 43 percent did. Of videos between 35 seconds and a minute, 55 percent did. So short is not a safety net. If nothing happens, people scroll past it just the same.</p>
<h2>How to choose a length</h2>
{ul(['<b>One picture or a joke:</b> 5 to 10 seconds. Stop right after the point.', '<b>A place to go:</b> 10 to 15 seconds, four to six shots.', '<b>Before and after:</b> 10 to 20 seconds, with the result at the end.', '<b>An answer to one question:</b> 15 to 30 seconds.', '<b>A process or a story with a voice:</b> 30 to 70 seconds, or more if every step adds something new.'])}
<p>Here is a simple test: play the video and pause every three seconds. If you cannot say why someone would stay at that moment, cut it.</p>
<h2>How long a video ad should be</h2>
<p>We cut ads for Vista Resort, Tasker and Magu to 12 to 25 seconds. That is experience, not a measured limit: a shorter ad has no time to show a situation, a change and a result, and a story with a turn is what stopped people most in the {'<a href="/en/what-sells-in-video-ads/">90 ads we took apart</a>'}. Whatever does not fit into half a minute belongs in a second ad with a different angle.</p>
<p>Companies on TikTok go longer. The usual paid ad there runs 34 seconds, and 24 for sellers with a TikTok Shop. We counted that on 69,284 ads from 32,000 accounts.</p>
{ol(['0 to 1 s: a detail in motion or a person in the middle of something, no logo.', '1 to 6 s: a situation or a problem the customer knows.', '6 to 8 s: what you offer.', '8 to 18 s: show what it really looks like.', '18 to 20 s: one line on what to do.'])}
<h2>Platform limits</h2>
<div class="tw"><table><thead><tr><th>Platform</th><th>Maximum</th><th>Keep in mind</th></tr></thead><tbody>
<tr><th>Instagram Reels</th><td>20 minutes</td><td>Reels over 3 minutes are not recommended to people who do not follow you</td></tr>
<tr><th>TikTok</th><td>10 minutes in the app, 60 minutes uploaded</td><td>Long videos need a voice and a story</td></tr>
<tr><th>YouTube Shorts</th><td>3 minutes</td><td>Anything longer becomes a regular video</td></tr>
<tr><th>Facebook Reels</th><td>no fixed limit</td><td>All videos are now published as Reels</td></tr>
</tbody></table></div>
<p class="src">Limits from the platforms' help pages and Buffer, as of December 2026.</p>
{zdroj(False, '4.47 million posts from 172,512 profiles')}''',
     [('How long can an Instagram Reel be?', 'Up to 20 minutes. But Instagram recommends only Reels of up to three minutes to people who do not follow you.'),
      ('How long should a video ad be?', 'We cut ads to 12 to 25 seconds so that a situation, a change and an offer fit in. We have not measured an exact limit. The usual ad on TikTok runs 34 seconds.'),
      ('Are shorter videos better?', 'Only for small profiles, where videos of up to 5 seconds get 39 percent more views and those of 6 to 10 seconds 18 percent more. Larger profiles do better with videos over a minute. If you can cut something and nobody would miss it, cut it.'),
      ('When should I mention the price in an ad?', 'After the problem, around the sixth to eighth second. Videos that opened with the offer stopped fewer people in our data.'),
      ('How many seconds do I have to catch attention?', 'About two. Those two seconds need sound and something worth stopping for.')],
     videos=[], kind='studie', dataset='delka-videa.csv', label='How long a Reel or an ad should be', updated=U, published=P, lang='en', alt='jak-dlouhy-ma-byt-reel',
     short=['Larger profiles do better with videos over a minute, small ones with videos of up to ten seconds.', 'For large profiles, roughly 20 seconds to a minute is the weakest length.', 'Instagram does not recommend Reels over 3 minutes to people who do not follow you.', 'We cut ads to 12 to 25 seconds. The usual ad on TikTok runs 34.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'what-sells-in-video-ads', 'how-to-make-reels-for-business'])
