"""Studie na vlastních datech: kdy zveřejňovat, co zvyšuje dosah, délka videa. Čísla počítá vyzkum/seo, tady jsou v tools/data."""
from pages import page, ul, ol
from kusy import data, heat, bars2, tiles, pct, num

U = '2026-12-23'
V = data('vlivy'); S = {x['name']: x for x in data('slova')}


def zdroj(cs, kolik):
    if cs:
        return f'''<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné datové sady TikTok-10M: deset milionů příspěvků s označeným místem, převážně z USA, zveřejněných od roku 2022 do poloviny roku 2025. Nechali jsme si profily, od kterých je v sadě aspoň deset příspěvků, a vyřadili placené reklamy. Zbylo {kolik}.</p>
<p>Každý příspěvek jsme porovnali jen s ostatními příspěvky téhož profilu. Velký profil tak nepřebije malý a výsledek říká, o kolik víc nebo míň lidí uvidí <b>váš</b> příspěvek než ten, který dáváte běžně. Pracujeme s logaritmem zhlédnutí, aby výsledek nezkreslilo pár virálních videí. Odečetli jsme i to, ve kterém týdnu příspěvek vyšel, protože starší příspěvky měly víc času zhlédnutí nasbírat.</p>
<p>Co data neumí: ukazují souvislost, ne příčinu, a jsou z TikToku. Instagram takhle velkou veřejnou sadu nemá. Reels se ale stejně jako TikTok ukazují hlavně lidem, kteří vás nesledují, takže čekáme podobný obraz. Na vlastním profilu si to ověříte za měsíc.</p>'''
    return f'''<h2>How we measured it</h2>
<p>We used the public TikTok-10M dataset: ten million posts with a tagged place, mostly from the US, published from 2022 to mid-2025. We kept profiles with at least ten posts in the set and dropped paid ads. That left {kolik}.</p>
<p>Each post was compared only with other posts of the same profile. Big accounts do not drown out small ones, and the result tells you how many more or fewer people see <b>your</b> post compared with what you usually publish. We work with the logarithm of views so that a handful of viral videos cannot distort the picture. We also removed the effect of the week a post went out, because older posts had more time to collect views.</p>
<p>What the data cannot do: it shows a link, not a cause, and it comes from TikTok. There is no public dataset of this size for Instagram. Reels, like TikTok, are shown mostly to people who do not follow you, so we expect a similar picture. A month on your own profile will tell you for sure.</p>'''


# ---------------------------------------------------------------- kdy zveřejňovat
DEN = {'cs': ['Sobota', 'Neděle', 'Pátek', 'Čtvrtek', 'Pondělí', 'Středa', 'Úterý'], 'en': ['Saturday', 'Sunday', 'Friday', 'Thursday', 'Monday', 'Wednesday', 'Tuesday']}
DENP = [data('casy')['den'][i] for i in (5, 6, 4, 3, 0, 2, 1)]

page('kdy-pridavat-prispevky-na-instagram-a-tiktok',
     'Kdy přidávat příspěvky na Instagram a TikTok (1,2 mil. příspěvků)',
     'Změřili jsme 1,2 milionu příspěvků. Hodina mění zhlédnutí přes den nejvýš o čtyři procenta, sobota jich přidá přes desetinu. A kdy na čase opravdu záleží.',
     'Kdy přidávat příspěvky na Instagram a TikTok',
     'Rady typu „v úterý v 19:00“ znějí přesně, jenže data je nepotvrzují. Změřili jsme 1,2 milionu příspěvků a hodina zveřejnění zhlédnutí skoro nemění. Víkend pomáhá. O zbytku rozhoduje obsah.',
     f'''<h2>Celý týden v jedné tabulce</h2>
<p>Každé políčko říká, o kolik víc nebo míň zhlédnutí měl příspěvek zveřejněný v daný den a hodinu proti tomu, co stejný profil dostává běžně. Časy jsou místní.</p>
{heat('cs')}
<p>Barvy tvoří vodorovné pruhy, ne svislé. Řádek (den) je poznat, sloupec (hodina) skoro ne. Mezi sedmou ráno a jedenáctou večer se hodiny liší nejvýš o čtyři procenta zhlédnutí. To je rozdíl mezi tisícem a tisíci čtyřiceti lidmi.</p>
<h2>Který den je nejlepší</h2>
{bars2([(DEN['cs'][i], DENP[i]) for i in range(7)], 'cs', 'Zhlédnutí proti obvyklému příspěvku téhož profilu.', 1)}
<p>Sobota vychází nejlíp, začátek týdne nejhůř. Pokud vám o víkendu něco vzniká, nenechávejte si to na úterý.</p>
<h2>Proč na hodině skoro nezáleží</h2>
<p>Dřív sítě řadily příspěvky podle času, takže kdo zveřejnil v poledne, toho večer nikdo neviděl. Dnes je řadí podle zájmu. Video, které lidi baví, se ukazuje hodiny i dny po zveřejnění, a jestli odešlo v sedm, nebo v devět, je druhý den jedno.</p>
<p>Pro představu: den a hodina dohromady vysvětlí 0,2 procenta rozdílů mezi příspěvky jednoho profilu. Obsah je důležitější o několik řádů. Každý desátý příspěvek má víc než desetkrát tolik zhlédnutí co obvykle a na čase to není.</p>
<h2>Kdy na čase přece jen záleží</h2>
{ul(['<b>Obsah, který rychle vyprší.</b> Polední menu dejte ráno mezi devátou a desátou, volný termín na dnešek hned, jak vznikne, pozvánku na sobotu ve čtvrtek.',
     '<b>Příběhy (Stories).</b> Zmizí za 24 hodin a vidí je hlavně vaši sledující. Tady se vyplatí trefit dobu, kdy bývají na telefonu.',
     '<b>Živé vysílání.</b> Potřebuje lidi právě teď.',
     '<b>Komentáře.</b> Zveřejněte, když budete mít další hodinu čas odpovídat. Kdo se zeptá na cenu a dostane odpověď druhý den, už nakoupil jinde.'])}
<h2>Jak si tedy vybrat čas</h2>
{ol(['Vyberte si dva až tři pevné dny v týdnu, které zvládnete dodržet, a aspoň jeden z nich o víkendu.',
     'Hodinu zvolte podle sebe: kdy máte příspěvek hotový a kdy stihnete odpovídat.',
     'Po měsíci porovnejte víkend a všední dny na vlastním profilu. V Přehledech na Instagramu i v TikTok Studiu uvidíte zhlédnutí každého příspěvku.',
     'Čas, který jste ušetřili hledáním ideální hodiny, dejte do prvních dvou vteřin videa.'])}
{zdroj(True, '1,2 milionu příspěvků od 117 794 profilů, u kterých známe místní čas')}''',
     [('Kdy je nejlepší čas přidat příspěvek na Instagram?', 'Žádná hodina zhlédnutí výrazně nezvedá. V našich datech se hodiny mezi sedmou ráno a jedenáctou večer liší jen o čtyři procenta. Vyberte si čas, který dokážete dodržet a kdy stihnete odpovídat na komentáře.'),
      ('Je lepší přidávat ráno, nebo večer?', 'Vyjde to skoro stejně. Dopoledne má asi o tři procenta víc zhlédnutí než pozdní večer, což na jednom příspěvku nepoznáte.'),
      ('Který den je na příspěvky nejhorší?', 'Úterý. Příspěvky mají asi o šest procent méně zhlédnutí než obvykle, v sobotu jich mají přes jedenáct procent navíc.'),
      ('Jak často mám přidávat?', 'Tolik, kolik vydržíte celý rok. Pro malou firmu jsou rozumné dva až tři příspěvky týdně. Lepší dva dobré než pět do počtu.'),
      ('Navrhne mi Reklo čas zveřejnění?', 'Ano. Ke každému příspěvku dostanete den a hodinu a v aplikaci uvidíte celý týden dopředu. Čas berte jako pohodlný rozvrh, zhlédnutí přinese obsah.')],
     videos=[], kind='studie', dataset='den-a-hodina.csv', label='Kdy přidávat příspěvky', updated=U, published=U, alt='en/best-time-to-post-on-tiktok-and-instagram',
     short=['Mezi sedmou ráno a jedenáctou večer se hodiny liší jen o čtyři procenta.', 'Nejlepší den je sobota (+11 %), nejslabší úterý (−6 %).', 'Den i hodina dohromady vysvětlí jen 0,2 % rozdílů mezi příspěvky téhož profilu.', 'Přesný čas řešte jen u obsahu, který rychle vyprší: polední menu, volný termín, pozvánka.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'jak-dlouhy-ma-byt-reel', 'jak-natocit-reels'])

page('best-time-to-post-on-tiktok-and-instagram',
     'Best Time to Post on TikTok and Instagram: 1.2M Posts Measured',
     'We measured 1.2 million posts. During the day the hour changes views by 4% at most, while Saturday adds over 10%. And the cases when timing really matters.',
     'The best time to post on TikTok and Instagram',
     'Advice like "Tuesday at 7 PM" sounds precise, but the data does not back it up. We measured 1.2 million posts and the hour barely changes views. Weekends help. The rest is the content.',
     f'''<h2>The whole week in one chart</h2>
<p>Each cell shows how many more or fewer views a post got on that day and hour compared with what the same profile usually gets. Times are local.</p>
{heat('en')}
<p>The colors form rows, not columns. You can tell the days apart, but not the hours. Between seven in the morning and eleven at night, the hours are at most four percent of views apart. That is the difference between a thousand people and a thousand and forty.</p>
<h2>Which day is best</h2>
{bars2([(DEN['en'][i], DENP[i]) for i in range(7)], 'en', 'Views compared with the usual post of the same profile.', 1)}
<p>Saturday comes out best and the start of the week worst. If you make something over the weekend, do not save it for Tuesday.</p>
<h2>Why the hour hardly matters</h2>
<p>Feeds used to be sorted by time, so whatever you posted at noon was buried by the evening. Today they are sorted by interest. A video people enjoy keeps being shown for hours and days, and by the next morning it no longer matters whether it went out at seven or at nine.</p>
<p>To put a number on it: day and hour together explain 0.2 percent of the differences between posts of one profile. One post in ten gets more than ten times the usual views, and timing is not the reason.</p>
<h2>When timing does matter</h2>
{ul(['<b>Content that expires.</b> Post the lunch menu between nine and ten in the morning, an open slot for today as soon as it opens, and a Saturday invitation on Thursday.',
     '<b>Stories.</b> They disappear in 24 hours and mostly reach your followers, so it pays to catch the time they are on their phones.',
     '<b>Live video.</b> It needs people right now.',
     '<b>Comments.</b> Publish when you have the next hour free to answer. Someone who asks for a price and hears back tomorrow has already bought elsewhere.'])}
<h2>So how do you pick a time</h2>
{ol(['Choose two or three fixed days a week that you can keep, with at least one of them on the weekend.',
     'Choose the hour that suits you: when the post is ready and when you can answer comments.',
     'After a month, compare weekends with weekdays on your own profile. Instagram Insights and TikTok Studio show the views of every post.',
     'Put the time you saved on hunting for the perfect hour into the first two seconds of the video.'])}
{zdroj(False, '1.2 million posts from 117,794 profiles whose local time we know')}''',
     [('What is the best time to post on Instagram?', 'No hour lifts views in a way you would notice. In our data the hours between 7 AM and 11 PM are only four percent apart. Pick a time you can keep and when you are free to answer comments.'),
      ('What is the best time to post on TikTok?', 'Saturday is the strongest day, over eleven percent above the usual post. Between 7 AM and 11 PM, the hour changes views by four percent at most.'),
      ('Is it better to post in the morning or in the evening?', 'It comes out almost the same. Mornings get about three percent more views than late evenings, which you cannot see on a single post.'),
      ('What is the worst day to post?', 'Tuesday. Posts get about six percent fewer views than usual, while on Saturday they get over eleven percent more.'),
      ('How often should I post?', 'As often as you can keep up for a year. For a small business, two to three posts a week is reasonable. Two good ones beat five fillers.')],
     videos=[], kind='studie', dataset='den-a-hodina.csv', label='Best time to post', updated=U, published=U, lang='en', alt='kdy-pridavat-prispevky-na-instagram-a-tiktok',
     short=['Between 7 AM and 11 PM, the hours are just four percent of views apart.', 'Saturday is the best day (+11%), Tuesday the weakest (−6%).', 'Day and hour together explain just 0.2% of the differences between posts of one profile.', 'Care about the exact time only for content that expires: a lunch menu, an open slot, an invitation.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'how-long-should-a-reel-be', 'how-to-make-reels-for-business'])


# ---------------------------------------------------------------- co zvyšuje dosah
def sl(cs):
    P = [('reply / odpověď', 'Odpověď na komentář nebo dotaz', 'Reply to a comment or question'), ('part 2 / díl', 'Pokračování, „2. díl“', 'A series, "part 2"'), ('wait / čekej', '„Počkejte do konce“', '"Wait for it"'),
         ('jak / how to', 'Jak na to', 'How to'), ('recipe', 'Recept', 'Recipe'), ('funny', 'Něco vtipného', 'Something funny'), ('tip / tips', 'Tip, rada', 'Tips'), ('cena $', 'Cena v popisku', 'A price in the caption'),
         ('#viral', 'Hashtag #viral', 'The #viral hashtag'), ('#fyp / #foryou', 'Hashtag #fyp', 'The #fyp hashtag'), ('otázka', 'Otázka v popisku', 'A question in the caption'), ('#trending', 'Hashtag #trending', 'The #trending hashtag'),
         ('love', 'Slovo „miluju“', 'The word "love"'), ('new', 'Slovo „nové“', 'The word "new"'), ('comment / tag a friend', '„Napište, označte kamaráda“', '"Comment", "tag a friend"'), ('follow', '„Sledujte nás“', '"Follow us"'),
         ('book / order now', '„Objednejte, rezervujte“', '"Book now", "order now"'), ('link in bio', '„Odkaz v profilu“', '"Link in bio"'), ('behind the scenes', '„Zákulisí“', '"Behind the scenes"'), ('sleva / off / sale', 'Sleva', 'A discount'),
         ('day in the life', '„Den se mnou“', '"A day in my life"'), ('giveaway', 'Soutěž o ceny', 'A giveaway')]
    w = 'příspěvků' if cs else 'posts'
    return [(c if cs else e, S[k]['r'], f"{num(S[k]['n'], 'cs' if cs else 'en')} {w}") for k, c, e in P]


page('co-zvysuje-dosah-na-instagramu-a-tiktoku',
     'Co opravdu zvyšuje dosah: 4,5 milionu příspěvků | Reklo',
     'Změřili jsme 4,5 milionu příspěvků ze 172 tisíc profilů. Odpověď na komentář přidá 13 % zhlédnutí, soutěž jich sedminu ubere. A na čem skoro nezáleží.',
     'Co opravdu zvyšuje dosah příspěvků',
     'Nejlepší hodina, správná délka, třicet hashtagů. Změřili jsme 4,5 milionu příspěvků, abychom zjistili, kolik na tom záleží. Krátká odpověď: skoro vůbec. Zato je dobře vidět, na jaký obsah lidé reagují.',
     f'''<h2>Na čem skoro nezáleží</h2>
<p>Příspěvky jednoho profilu se od sebe liší obrovsky. Desetina má víc než desetkrát tolik zhlédnutí co obvykle, desetina méně než čtvrtinu. Spočítali jsme, jakou část těch rozdílů vysvětlí věci, které se nejčastěji radí ladit:</p>
{tiles([('0,004 %', 'hodina zveřejnění'), ('0,14 %', 'den v týdnu'), ('0,12 %', 'délka videa'), ('0,04 %', 'počet hashtagů'), ('0,01 %', 'délka popisku'), ('0,13 %', 'vlastní zvuk, nebo hudba z knihovny')])}
<p>Všechno dohromady nedá ani půl procenta. Zbytek je to, co ve videu je a jestli to někoho zajímá.</p>
<h2>Co zhlédnutí přidává a co ubírá</h2>
<p>Popisek prozradí, o čem příspěvek je. Porovnali jsme proto příspěvky, ve kterých se dané slovo nebo formát objeví, s ostatními příspěvky stejných profilů.</p>
{bars2(sl(True), 'cs', 'Rozdíl ve zhlédnutí proti ostatním příspěvkům téhož profilu. Odchylka je do tří procent, u zákulisí, soutěží, „den se mnou“ a „počkejte do konce“ kolem pěti.', 0)}
<h2>Co z toho plyne</h2>
<p><b>Lidé chtějí odpovědi.</b> Hodně přidává video, které odpovídá na konkrétní dotaz z komentářů. Tazatel dostane odpověď, ostatní vidí, že se ptát mají, a vy nemusíte vymýšlet téma. Podobně funguje návod nebo recept, který si lidé navíc o polovinu častěji ukládají.</p>
<p><b>Cena neodrazuje.</b> Příspěvky s cenou v popisku mají o desetinu víc zhlédnutí. Sleva je přitom na opačném konci: lidi zajímá, kolik věc stojí, ne o kolik jste ji zlevnili.</p>
<p><b>Pokračování drží.</b> Druhý díl mívá o šestinu víc zhlédnutí. Vzniká totiž jen z věcí, které lidi zaujaly už poprvé.</p>
<p><b>Kdo něco chce, ztrácí.</b> Sledujte nás, objednejte, odkaz v profilu, označte kamaráda, sleva, soutěž: všechno to, čím firma o něco žádá, zhlédnutí ubírá. Neznamená to, že nemáte prodávat. Jen to dělejte v reklamě, kde si zobrazení koupíte, a organický příspěvek nechte něco dát.</p>
<p><b>Nálepka nestačí.</b> „Zákulisí“ a „den se mnou“ patří k nejčastějším radám a přitom vycházejí podprůměrně. Pokud v zákulisí něco zajímavého vzniká, řekněte rovnou co: „Takhle se plní tři sta makronek před svatbou.“</p>
<h2>Pět příspěvků na příští týden</h2>
{ol(['Vezměte poslední dotaz od zákazníka a odpovězte na něj videem. Dotaz napište na obrazovku.', 'Najděte příspěvek, který měl u vás nejvíc zhlédnutí, a natočte k němu druhý díl.', 'Ukažte jeden postup, který děláte každý den, od začátku do hotového výsledku.', 'Řekněte, kolik něco stojí a co za to člověk dostane.', 'Natočte věc, které se v práci smějete. Skutečnou, ne sehranou.'])}
<p>Nemáte čas točit? <a href="/#start">Reklo udělá příspěvky z toho, co už máte na webu</a> nebo v telefonu, a ke každému napíše popisek podle těchhle pravidel.</p>
{zdroj(True, '4 468 730 příspěvků od 172 512 profilů')}''',
     [('Pomáhá hashtag #fyp?', 'Skoro ne. Příspěvky s #fyp nebo #foryou mají o dvě procenta víc zhlédnutí než ostatní příspěvky stejných profilů, ty s #trending o tři až čtyři a ty s #viral o šest.'),
      ('Mám psát do popisku výzvu ke komentování?', 'U organického příspěvku raději ne. Výzvy typu „napište do komentářů“ nebo „označte kamaráda“ jdou ruku v ruce s menším počtem zhlédnutí, zhruba o šest procent. Lepší je odpovědět na komentář, který už přišel.'),
      ('Proč soutěže snižují dosah?', 'Soutěž zajímá hlavně lidi, kteří chtějí výhru, ne ty, které zajímá váš obor. Zhlédnutí mají takové příspěvky o sedminu méně, i když se skoro dvakrát častěji sdílejí.'),
      ('Platí to i pro reklamy?', 'Ne. V placené reklamě výzva a nabídka být mají. Tam za zobrazení platíte a potřebujete, aby člověk něco udělal. Pravidla pro reklamy máme zvlášť.')],
     videos=[], kind='studie', dataset='co-zvysuje-dosah.csv', label='Co zvyšuje dosah', updated=U, published=U, alt='en/what-gets-more-views-on-tiktok-and-instagram',
     short=['Hodina, délka, hashtagy a délka popisku dohromady vysvětlí méně než půl procenta rozdílů.', 'Pokračování má o 17 % víc zhlédnutí, odpověď na komentář o 13 %, něco vtipného o 12 %, cena v popisku o 10 %.', 'Soutěž i sleva ubírají sedminu, „sledujte nás“ a „odkaz v profilu“ desetinu.', 'Hashtag #fyp ani otázka v popisku nic podstatného nezmění.'],
     rel=['kdy-pridavat-prispevky-na-instagram-a-tiktok', 'jak-natocit-reels', 'jak-dlouhy-ma-byt-reel'])

page('what-gets-more-views-on-tiktok-and-instagram',
     'What Actually Gets More Views: 4.5 Million Posts Measured | Reklo',
     'We measured 4.5 million posts from 172,000 profiles. Replying to a comment adds 13% views, a giveaway takes a seventh away. And what hardly matters.',
     'What actually gets more views',
     'The best hour, the right length, thirty hashtags. We measured 4.5 million posts to find out how much any of it matters. The short answer: hardly at all. What does show up clearly is the kind of content people respond to.',
     f'''<h2>What hardly matters</h2>
<p>Posts of one profile differ enormously. One in ten gets more than ten times the usual views, one in ten less than a quarter. We worked out how much of those differences is explained by the things people are most often told to optimize:</p>
{tiles([('0.004%', 'hour of posting'), ('0.14%', 'day of the week'), ('0.12%', 'video length'), ('0.04%', 'number of hashtags'), ('0.01%', 'caption length'), ('0.13%', 'original sound or library music')])}
<p>All of it together does not reach half a percent. The rest is what is in the video and whether anyone cares.</p>
<h2>What adds views and what takes them away</h2>
<p>A caption gives away what a post is about. So we compared posts containing a given word or format with other posts of the same profiles.</p>
{bars2(sl(False), 'en', 'Difference in views compared with the other posts of the same profile. The margin is within three percent, and about five for "behind the scenes", giveaways, "a day in my life" and "wait for it".', 0)}
<h2>What to make of it</h2>
<p><b>People want answers.</b> One of the biggest lifts comes from a video that answers a real question from the comments. The person gets an answer, others see that asking pays off, and you do not have to invent a topic. How-to videos and recipes work in a similar way, and people save them about half as often again.</p>
<p><b>A price does not put people off.</b> Posts with a price in the caption get a tenth more views. A discount sits at the opposite end: people want to know what a thing costs, not how much you took off.</p>
<p><b>Sequels hold attention.</b> A second part gets about a sixth more views, because it only gets made when the first one caught on.</p>
<p><b>Whoever asks for something loses.</b> Follow us, order now, link in bio, tag a friend, a discount, a giveaway: everything a business uses to ask for something takes views away. That does not mean you should not sell. Sell in ads, where you pay for the views, and let organic posts give something.</p>
<p><b>A label is not enough.</b> "Behind the scenes" and "a day in my life" are among the most common tips, yet they come out below average. If something interesting happens behind the scenes, say what it is: "This is how we fill three hundred macarons before a wedding."</p>
<h2>Five posts for next week</h2>
{ol(['Take the last question a customer asked and answer it on video. Put the question on screen.', 'Find your most watched post and film part two.', 'Show one thing you do every day, from the start to the finished result.', 'Say what something costs and what people get for it.', 'Film the thing you laugh about at work. A real one, not a sketch.'])}
<p>No time to film? <a href="/en/#start">Reklo makes posts from what is already on your website</a> or on your phone and writes each caption by these rules.</p>
{zdroj(False, '4,468,730 posts from 172,512 profiles')}''',
     [('Does the #fyp hashtag work?', 'Barely. Posts with #fyp or #foryou get about two percent more views than other posts of the same profiles, those with #trending three to four percent and those with #viral six.'),
      ('Should I ask people to comment?', 'Better not in an organic post. Lines like "comment below" or "tag a friend" go hand in hand with about six percent fewer views. Answer a comment you already have instead.'),
      ('Why do giveaways lower reach?', 'A giveaway interests people who want the prize, not people who care about what you do. Such posts get about a seventh fewer views, even though they are shared almost twice as often.'),
      ('Is it the same for ads?', 'No. A paid ad should have an offer and a call to action. There you pay for the views and need people to do something. We keep separate rules for ads.')],
     videos=[], kind='studie', dataset='co-zvysuje-dosah.csv', label='What gets more views', updated=U, published=U, lang='en', alt='co-zvysuje-dosah-na-instagramu-a-tiktoku',
     short=['Hour, length, hashtags and caption length together explain less than half a percent of the differences.', 'A sequel brings 17% more views, a reply to a comment 13%, something funny 12%, a price in the caption 10%.', 'A giveaway and a discount each cost a seventh of views, "follow us" and "link in bio" a tenth.', 'Neither #fyp nor a question in the caption changes anything worth noticing.'],
     rel=['best-time-to-post-on-tiktok-and-instagram', 'how-to-make-reels-for-business', 'how-long-should-a-reel-be'])


# ---------------------------------------------------------------- délka
def dl(cs):
    N = {'01 1-5': ('do 5 s', 'up to 5 s'), '02 6-10': ('6 až 10 s', '6–10 s'), '03 11-15': ('11 až 15 s', '11–15 s'), '04 16-20': ('16 až 20 s', '16–20 s'), '05 21-30': ('21 až 30 s', '21–30 s'), '06 31-45': ('31 až 45 s', '31–45 s'), '07 46-60': ('46 až 60 s', '46–60 s'),
         '08 61-90': ('1 až 1,5 min', '1–1.5 min'), '09 91-120': ('1,5 až 2 min', '1.5–2 min'), '10 121-180': ('2 až 3 min', '2–3 min'), '11 181-300': ('3 až 5 min', '3–5 min'), '12 300+': ('přes 5 min', 'over 5 min')}
    return [(N[r['b']][0 if cs else 1], r['pct'], (num(r['n'], 'cs' if cs else 'en') + (' příspěvků' if cs else ' posts'))) for r in V['dur'] if r['b'] in N]


page('jak-dlouhy-ma-byt-reel',
     'Jak dlouhý má být Reel a TikTok: 4,5 milionu videí | Reklo',
     'Jak dlouhý má být Reel nebo TikTok? Podle 4,5 milionu videí délka zhlédnutí skoro nemění. Limity Instagramu a TikToku a jak délku zvolit podle obsahu.',
     'Jak dlouhý má být Reel a TikTok',
     'Sedm vteřin, patnáct, nebo minuta? Na 4,5 milionu videí je vidět, že správná délka neexistuje. Rozhoduje, jestli se po celou dobu něco děje.',
     f'''<h2>Zhlédnutí podle délky</h2>
{bars2(dl(True), 'cs', 'TikTok, zhlédnutí proti obvyklému příspěvku téhož profilu.', 0)}
<p>Od deseti vteřin do dvou minut je křivka skoro rovná. Nahoru jdou jen okraje: videa do deseti vteřin a videa nad tři minuty. Ta krátká si lidé pustí několikrát dokola, ta dlouhá zveřejňuje jen ten, kdo má opravdu co vyprávět.</p>
<h2>Kolik lidí vydrží do konce</h2>
<p>U druhé sady, 2 469 krátkých videí ze Snapchatu, známe i skutečnou dobu sledování. Videa do sedmi vteřin lidi udržela ve 43 procentech případů, videa od 35 vteřin do minuty v 55 procentech. Krátké video tedy není pojistka. Když se v něm nic nestane, přejedou ho lidé stejně.</p>
<h2>Jak délku zvolit</h2>
{ul(['<b>Jeden obraz nebo vtip:</b> 5 až 10 vteřin. Skončete hned po pointě.', '<b>Místo, kam jít:</b> 10 až 15 vteřin, čtyři až šest záběrů.', '<b>Proměna před a po:</b> 10 až 20 vteřin, výsledek až na konci.', '<b>Odpověď na jednu otázku:</b> 15 až 30 vteřin.', '<b>Postup nebo příběh s hlasem:</b> 30 až 70 vteřin, klidně víc, když každý krok přidá něco nového.'])}
<p>Zkouška, která funguje vždycky: pusťte si video a zastavte v každé třetí vteřině. Když nevíte, proč by tam člověk měl zůstat, ten kus vystřihněte.</p>
<h2>Limity sítí</h2>
<div class="tw"><table><thead><tr><th>Síť</th><th>Nejvýš</th><th>Na co myslet</th></tr></thead><tbody>
<tr><th>Instagram Reels</th><td>20 minut</td><td>Reels delší než 3 minuty Instagram nedoporučuje lidem, kteří vás nesledují</td></tr>
<tr><th>TikTok</th><td>10 minut z aplikace, 60 minut nahraného videa</td><td>Dlouhá videa potřebují hlas a děj</td></tr>
<tr><th>YouTube Shorts</th><td>3 minuty</td><td>Delší video se zařadí mezi běžná</td></tr>
<tr><th>Facebook Reels</th><td>bez pevného limitu</td><td>Všechna videa se dnes zveřejňují jako Reels</td></tr>
</tbody></table></div>
<p class="src">Limity podle nápovědy sítí a přehledu Buffer, stav prosinec 2026.</p>
<h2>Reklama je jiná</h2>
<p>V placené reklamě máme čísla přímo z nákupů: nejlíp vycházela videa mezi 12 a 25 vteřinami. Rozepsané je to v článku o tom, <a href="/jak-dlouhe-ma-byt-reklamni-video/">jak dlouhé má být reklamní video</a>.</p>
{zdroj(True, '4 468 730 příspěvků od 172 512 profilů')}''',
     [('Jak dlouhý může být Reel na Instagramu?', 'Až 20 minut. Lidem, kteří vás nesledují, ale Instagram doporučuje jen Reels do tří minut.'),
      ('Jsou kratší videa lepší?', 'Ne automaticky. Od deseti vteřin do dvou minut se zhlédnutí podle délky skoro neliší. Kratší video je lepší jen tehdy, když v něm nic nechybí.'),
      ('Kolik vteřin mám na zaujetí?', 'Zhruba první dvě. V nich musí být vidět něco, u čeho se člověk zastaví, a slyšet zvuk.'),
      ('Pozná Reklo správnou délku samo?', 'Ano. Délku volí podle toho, co se v záběrech děje: hluchá místa vystřihne a skončí hned po výsledku.')],
     videos=[], kind='studie', dataset='delka-videa.csv', label='Jak dlouhý má být Reel', updated=U, published=U, alt='en/how-long-should-a-reel-be',
     short=['Mezi deseti vteřinami a dvěma minutami délka zhlédnutí skoro nemění.', 'Líp vycházejí videa do 10 vteřin (+8 až 21 %) a nad 3 minuty (+14 až 26 %).', 'Reels delší než 3 minuty Instagram nedoporučuje lidem, kteří vás nesledují.', 'Délku určuje obsah: skončete hned po výsledku.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'jak-dlouhe-ma-byt-reklamni-video', 'jak-natocit-reels'])

page('how-long-should-a-reel-be',
     'How Long Should a Reel or TikTok Be? 4.5M Videos Measured | Reklo',
     'How long should a Reel or TikTok be? Across 4.5 million videos, length hardly changes views. Current limits and how to choose a length for your content.',
     'How long should a Reel or TikTok be',
     'Seven seconds, fifteen, or a minute? Across 4.5 million videos there is no right length. What decides is whether something keeps happening.',
     f'''<h2>Views by length</h2>
{bars2(dl(False), 'en', 'TikTok, views compared with the usual post of the same profile.', 0)}
<p>From ten seconds to two minutes the curve is almost flat. Only the ends go up: videos under ten seconds and videos over three minutes. People loop the short ones, and only those with a real story to tell publish the long ones.</p>
<h2>How many people stay to the end</h2>
<p>For a second set, 2,469 short Snapchat videos, we know the real watch time. Videos under seven seconds held people in 43 percent of cases, videos between 35 seconds and a minute in 55 percent. Short is not a safety net. If nothing happens, people scroll past it just the same.</p>
<h2>How to choose a length</h2>
{ul(['<b>One picture or a joke:</b> 5 to 10 seconds. Stop right after the point.', '<b>A place to go:</b> 10 to 15 seconds, four to six shots.', '<b>Before and after:</b> 10 to 20 seconds, with the result at the end.', '<b>An answer to one question:</b> 15 to 30 seconds.', '<b>A process or a story with a voice:</b> 30 to 70 seconds, or more if every step adds something new.'])}
<p>A test that always works: play the video and pause every three seconds. If you cannot say why someone would stay at that moment, cut it.</p>
<h2>Platform limits</h2>
<div class="tw"><table><thead><tr><th>Platform</th><th>Maximum</th><th>Keep in mind</th></tr></thead><tbody>
<tr><th>Instagram Reels</th><td>20 minutes</td><td>Reels over 3 minutes are not recommended to people who do not follow you</td></tr>
<tr><th>TikTok</th><td>10 minutes in the app, 60 minutes uploaded</td><td>Long videos need a voice and a story</td></tr>
<tr><th>YouTube Shorts</th><td>3 minutes</td><td>Anything longer becomes a regular video</td></tr>
<tr><th>Facebook Reels</th><td>no fixed limit</td><td>All videos are now published as Reels</td></tr>
</tbody></table></div>
<p class="src">Limits from the platforms' help pages and Buffer, as of December 2026.</p>
<h2>Ads are different</h2>
<p>For paid ads we have numbers straight from purchases: videos between 12 and 25 seconds did best. The details are in our article on <a href="/en/how-long-should-a-video-ad-be/">how long a video ad should be</a>.</p>
{zdroj(False, '4,468,730 posts from 172,512 profiles')}''',
     [('How long can an Instagram Reel be?', 'Up to 20 minutes. But Instagram recommends only Reels of up to three minutes to people who do not follow you.'),
      ('Are shorter videos better?', 'Not automatically. Between ten seconds and two minutes, views hardly change with length. Shorter is better only when nothing is missing.'),
      ('How many seconds do I have to catch attention?', 'About two. They need something people stop for and sound.'),
      ('Does Reklo choose the length?', 'Yes. It goes by what happens in the footage, cuts the dead spots and ends right after the result.')],
     videos=[], kind='studie', dataset='delka-videa.csv', label='How long should a Reel be', updated=U, published=U, lang='en', alt='jak-dlouhy-ma-byt-reel',
     short=['Between ten seconds and two minutes, length hardly changes views.', 'Videos under 10 seconds (+8 to 21%) and over 3 minutes (+14 to 26%) come out ahead.', 'Instagram does not recommend Reels over 3 minutes to people who do not follow you.', 'Let the content set the length: stop right after the result.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'how-long-should-a-video-ad-be', 'how-to-make-reels-for-business'])
