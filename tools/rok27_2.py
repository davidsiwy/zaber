"""Kalendář 2027: sledující, shadowban, obsahový plán, hudba. Čísla: vyzkum/seo/plan27 (f.json zhlédnutí, f2.log sdílení a ukládání, serie.json slabé série, g.json hudba)."""
from kusy import bars2, copylist, num, tab, tiles
from pages import page, ul, ol
from rok27 import A, mer, nastroj, plan_data

STAV_IG = 'https://help.instagram.com/653964212890722'
PUVODNI = 'https://creators.instagram.com/blog/rewarding-original-creators-on-instagram'
ZVUKY_META = 'https://help.instagram.com/402084904469945'
ZVUKY_TT = 'https://ads.tiktok.com/help/article/commercial-music-library'

# ------------------------------------------------------------------ sledující
CIZI = [('První díl seriálu', 'The first part of a series', 23, 3), ('Vlastní zvuk místo písničky', 'Your own sound instead of a song', 17, 1), ('Vtip', 'A joke', 14, 1), ('Návod, jak na to', 'A how-to', 13, 1), ('Odpověď na dotaz', 'An answer to a question', 12, 1), ('Tip, kam jít', 'Places to go', 11, 3), ('„Sledujte nás“', '"Follow us"', -12, 2), ('Soutěž o ceny', 'A giveaway', -14, 4)]
DAL = [('Otevření nového místa', 'A new place opening', 46, 3), ('„Pošlete to někomu“', '"Send this to someone"', 33, 3), ('Tip, kam jít', 'Places to go', 29, 2), ('Vtip', 'A joke', 23, 2), ('Recept', 'A recipe', 20, 3), ('Akce, koncert, vstupenky', 'Events and tickets', 18, 2), ('Cena v popisku', 'A price in the caption', 13, 1), ('Zvíře', 'An animal', 12, 3), ('Návod', 'A how-to', 9, 1), ('Odpověď na dotaz', 'An answer to a question', -11, 1)]
R = lambda X, l: [(x[0] if l == 'cs' else x[1], x[2], f'± {x[3]}', x[3]) for x in X]
SDIL = {'cs': 'O kolik častěji lidé příspěvek posílají dál, na stejný počet zhlédnutí a proti ostatním příspěvkům téhož profilu. Příspěvky s aspoň dvěma tisíci zhlédnutími, TikTok v USA.', 'en': 'How much more often people share the post, per view and compared with other posts of the same profile. Posts with at least 2,000 views, TikTok in the US.'}
ZHL = {'cs': 'Zhlédnutí proti ostatním příspěvkům téhož profilu, 4,5 milionu příspěvků z TikToku v USA. Čísla ukazují souvislost, ne příčinu.', 'en': 'Views compared with other posts of the same profile, 4.5 million TikTok posts from the US. The numbers show a connection, not a cause.'}

page('jak-ziskat-sledujici-na-instagramu',
     'Jak získat sledující na Instagramu zdarma a bez podvodů | Reklo',
     'Jak získat sledující na Instagramu firmy: která videa vidí lidé, kteří vás neznají, co posílají dál, jak upravit profil a proč sledující nekupovat.',
     'Jak získat sledující na Instagramu',
     'Nové sledující přivede video, které uvidí někdo, kdo o vás nikdy neslyšel. Která to bývají, jsme změřili na 4,5 milionu příspěvků. K tomu patří profil, ze kterého je za tři vteřiny jasné, proč zůstat. Kupovat sledující se nevyplatí ani za pár korun.',
     f'''<h2>Která videa se dostanou k cizím lidem</h2>
<p>Sledující přibývají tehdy, když se příspěvek ukazuje i mimo okruh lidí, kteří vás znají. Tohle zhlédnutí přidávalo a ubíralo:</p>
{bars2(R(CIZI, 'cs'), 'cs', ZHL['cs'])}
<p>Věta „sledujte nás“ je dole. Nikdo nezačne sledovat firmu proto, že ho o to požádá. Začne kvůli tomu, že chce vidět, jak to dopadne příště. Proto funguje první díl: opravujeme starý mlýn, zařizujeme kavárnu, učíme se péct croissant.</p>
<h2>Co lidé posílají dál</h2>
<p>Když někdo pošle vaše video kamarádce, uvidí ho člověk, ke kterému byste se jinak nedostali.</p>
{bars2(R(DAL, 'cs'), 'cs', SDIL['cs'])}
<p>Všimněte si odpovědí na dotazy. Mají víc zhlédnutí, ale dál je lidé posílají míň. Střídejte obojí: jednou týdně odpověď, jednou týdně něco, co stojí za to přeposlat.</p>
<h2>Profil, na kterém člověk zůstane</h2>
{ol(['<b>Jméno, které řekne, co děláte.</b> „Truhlářství Novák, Olomouc“ najde i ten, kdo vás nezná a píše do hledání truhlář Olomouc.',
     '<b>Jedna věta pod jménem.</b> Pro koho to je a kde vás najde. Otevírací doba nebo telefon, žádné motto.',
     '<b>Tři připnuté příspěvky.</b> Nejlepší video, co stojí vaše práce a kdo za tím je.',
     '<b>Výběry z příběhů.</b> Ceník, ukázky, jak se objednat. To, na co se lidé ptají nejčastěji.',
     '<b>Devět posledních příspěvků vedle sebe.</b> Má z nich být poznat, čím se živíte. Když tam jsou jen přání ke svátkům, poznat to není.'])}
<h2>Sledující, které už skoro máte</h2>
{ul(['<b>Lidé u pokladny.</b> Kartička s QR kódem a jedním důvodem: „Každý čtvrtek sem dáváme volné termíny.“', '<b>Zákazníci, kteří se fotí.</b> Přepošlete jejich příběh do svého a poděkujte jménem.', '<b>Sousedi.</b> Natočte s květinářkou odvedle jedno video a přidejte ho jako společný příspěvek. Uvidí ho její i vaši lidé.', '<b>E-maily a faktury.</b> Odkaz na profil do podpisu, stačí jednou nastavit.'])}
<h2>Když to má jít rychleji</h2>
<p>Zaplaťte reklamu na video, které se už rozjelo samo. Okruh nastavte na místa, odkud k vám lidé opravdu dojedou, a cíl na zprávy nebo návštěvu webu. Sledující přibudou sami, a hlavně to budou lidé, kteří u vás můžou nakoupit. Jak na to, je v návodu na <a href="/reklama-na-instagramu/">reklamu na Instagramu</a>.</p>
<h2>Proč sledující nekupovat</h2>
<p>Tisíc sledujících za pár stovek jsou prázdné účty. Nic nekoupí, nic nekomentují a vaše příspěvky pak vypadají, že nikoho nezajímají. Aplikace, které slibují sledující zdarma, si za to často vezmou přístup k vašemu účtu. Heslo jim nedávejte.</p>
<h2>Kolik jich vlastně potřebujete</h2>
<p>Míň, než se zdá. Videa se dnes ukazují hlavně podle toho, koho baví, ne podle počtu sledujících. V našich datech měl příspěvek s milionem zhlédnutí i jeden z dvanácti profilů, které běžně mívají tři až deset tisíc. Kadeřnici stačí dvě stě lidí z okolí, kteří se objednají.</p>''',
     [('Jak získat sledující na Instagramu zdarma?', 'Videi pro lidi, kteří vás neznají: návod, odpověď na dotaz, vtip z práce nebo začátek seriálu. K tomu jasný profil a QR kód u pokladny.'),
      ('Kolik sledujících potřebuje malá firma?', 'Tolik, kolik jich k vám může přijít. Dvě stě lidí z města je víc než deset tisíc z celého světa.'),
      ('Pomáhá sledovat ostatní, aby sledovali mě?', 'Číslo tím naroste, zákazníci ne. Lepší je napsat užitečný komentář tam, kde vaši zákazníci čtou.'),
      ('Ztrácím sledující, dělám něco špatně?', 'Pár odchodů po každém příspěvku je normální, nejčastěji po soutěžích. Dívejte se na měsíc, ne na den.'),
      ('Pomůže mi Reklo?', 'S videi ano. Z adresy webu nebo vašich záběrů udělá reely a karusely a ke každému dá skóre, než ho zveřejníte. Sledující neprodáváme.')],
     videos=[], kind='navod', label='Jak získat sledující', publish='2027-02-02', alt='en/how-to-get-more-followers-for-business',
     short=['Sledující přivedou videa, která uvidí lidé mimo váš okruh: první díl, návod, vtip, odpověď.', 'Prosba „sledujte nás“ zhlédnutí ubírá.', 'Profil musí za tři vteřiny říct, co děláte a kde.', 'Koupení sledující nic nekoupí.'],
     rel=['jak-casto-pridavat-prispevky', 'co-zvysuje-dosah-na-instagramu-a-tiktoku', 'napady-na-reels'])

page('how-to-get-more-followers-for-business',
     'How to Get More Followers on Instagram for Business | Reklo',
     'How to get more followers for a business: which videos reach people who do not know you, what they share, how to fix the profile and why buying never pays.',
     'How to get more followers for your business',
     'New followers come from videos seen by people who have never heard of you. We measured which ones those are in 4.5 million posts. The other half is a profile that explains in three seconds why it is worth staying. Buying followers is a waste even when it is cheap.',
     f'''<h2>Videos that reach strangers</h2>
<p>Followers grow when a post travels beyond the people who know you. This is what added views and what took them away:</p>
{bars2(R(CIZI, 'en'), 'en', ZHL['en'])}
<p>"Follow us" sits at the bottom. Nobody follows a business because it asked. They follow because they want to see what happens next. That is why the first part of a series works: we are restoring an old mill, we are opening a cafe, we are learning to make croissants.</p>
<h2>What people pass on</h2>
<p>When somebody sends your video to a friend, it reaches a person you had no other way to reach.</p>
{bars2(R(DAL, 'en'), 'en', SDIL['en'])}
<p>Look at the answers to questions. They get more views, but people share them less. Do both: one answer a week and one thing worth sending.</p>
<h2>A profile people stay on</h2>
{ol(['<b>A name that says what you do.</b> "Miller Woodworks, Denver" can be found by someone who has never heard of you and types woodworker Denver.',
     '<b>One line under the name.</b> Who it is for and where you are. Opening hours or a phone number, no motto.',
     '<b>Three pinned posts.</b> Your best video, what your work costs and who is behind it.',
     '<b>Highlights.</b> Prices, examples, how to book. Whatever people ask about most.',
     '<b>The last nine posts side by side.</b> They should show what you do for a living. Nine holiday greetings do not.'])}
<h2>Followers you almost have</h2>
{ul(['<b>People at the register.</b> A card with a QR code and one reason: "We post open slots here every Thursday."', '<b>Customers who take photos.</b> Share their story in yours and thank them by name.', '<b>Neighbors.</b> Film one video with the florist next door and publish it as a collab. Both your audiences see it.', '<b>Emails and invoices.</b> Put the link in your signature once and forget about it.'])}
<h2>When you want it faster</h2>
<p>Pay to promote a video that already took off on its own. Keep the area to places people really come from, and aim for messages or website visits. Followers will come along, and they will be people who can buy from you. The steps are in <a href="/en/how-to-make-a-facebook-ad/">how to make a Facebook or Instagram ad</a>.</p>
<h2>Why you should not buy followers</h2>
<p>A thousand followers for a few dollars are empty accounts. They never buy or comment, and they make your posts look boring. Apps that promise free followers often take access to your account in return. Do not give them your password.</p>
<h2>How many do you need?</h2>
<p>Fewer than you think. Videos are now shown by interest, not by follower count. In our data one in twelve profiles that usually get 3,000 to 10,000 views had a post with a million. A hairdresser is fine with two hundred people from the neighborhood who book.</p>''',
     [('How can I get followers for free?', 'With videos for people who do not know you: a how-to, an answer, a joke from work or the start of a series. Add a clear profile and a QR code at the register.'),
      ('How many followers does a small business need?', 'As many as can actually come to you. Two hundred locals beat ten thousand strangers.'),
      ('Does follow for follow work?', 'It raises the number, not the sales. A useful comment where your customers read does more.'),
      ('Why am I losing followers?', 'A few people leave after every post, most often after a giveaway. Look at the month, not the day.'),
      ('Can Reklo get me followers?', 'It helps with the videos. Reklo turns your website or clips into reels and carousels and scores each one before you post it. We do not sell followers.')],
     videos=[], kind='navod', label='Getting followers', publish='2027-12-28', lang='en', alt='jak-ziskat-sledujici-na-instagramu',
     short=['Followers come from videos strangers see: a first part, a how-to, a joke, an answer.', 'Asking people to follow lowers views.', 'Your profile has three seconds to say what you do and where.', 'Bought followers never buy anything.'],
     rel=['how-often-should-you-post', 'what-gets-more-views-on-tiktok-and-instagram', 'reels-ideas-for-business'])

# ------------------------------------------------------------------ shadowban
SERIE = lambda l: tab(('Slabé příspěvky za sebou', 'Kolik profilů to potká během padesáti příspěvků') if l == 'cs' else ('Weak posts in a row', 'Profiles it happens to within fifty posts'),
                      [(a, b + ('\u00a0%' if l == 'cs' else '%')) for a, b in [('3', '83'), ('4', '57'), ('5', '35'), ('6', '21'), ('7', '13'), ('8', '8'), ('10', '4')]])

page('shadowban',
     'Shadowban na Instagramu a TikToku: test a co s tím | Reklo',
     'Máte shadowban, nebo jen smůlu? Vložte zhlédnutí posledních příspěvků a uvidíte, jak častá je taková série. A kde vám Instagram a TikTok řeknou pravdu.',
     'Shadowban: jak poznat, jestli ho máte',
     'Většina shadowbanů je obyčejná smůla. Pět slabých příspěvků za sebou potká během padesáti příspěvků každý třetí profil. Skutečné omezení se dá zjistit přímo v aplikaci, Instagram i TikTok na to mají stránku.',
     f'''<h2>Smůla, nebo problém?</h2>
{nastroj('serie', 'cs')}
<p>Slabý znamená, že má míň než polovinu zhlédnutí, která jsou u vás běžná. V našich datech takhle dopadne každý třetí příspěvek.</p>
<h2>Jak dlouhá série je ještě normální</h2>
{SERIE('cs')}
<p>Počítali jsme to na 10 981 profilech z TikToku, od kterých máme aspoň padesát příspěvků. Úplně beze stopy dlouhá série není. Po pěti slabých příspěvcích je slabý i další v 56 případech ze sta, jinak jen v 28. Lidé se přejedí téhož. Zároveň ale po pěti slabých měl každý sedmý další příspěvek aspoň trojnásobek obvyklých zhlédnutí.</p>
<h2>Co to doopravdy je</h2>
<p>Slovo shadowban žádná ze sítí nepoužívá. Existuje ale něco podobného. Když příspěvek nebo celý účet nesplní pravidla pro doporučování, přestane se ukazovat lidem, kteří vás nesledují. Vaši sledující ho vidí dál, takže si toho všimnete jen podle čísel.</p>
<h2>Kde to zjistíte</h2>
{tab(('Síť', 'Cesta v aplikaci', 'Co tam uvidíte'), [('Instagram', 'Profil, tři čárky vpravo nahoře, Stav účtu', 'Jestli se váš obsah může doporučovat a který příspěvek vadí. Potřebujete firemní nebo tvůrčí účet.'), ('TikTok', 'Profil, tři čárky, TikTok Studio, Kontrola účtu', 'Omezení účtu. U jednotlivého videa to najdete v jeho statistikách.')])}
<p>Popis od Instagramu je na stránce o tom, {A(STAV_IG, 'jak stav účtu funguje')}. Weby, které slibují test shadowbanu, do vašeho účtu nevidí. Umějí nanejvýš zjistit, že je profil veřejný, a některé po vás budou chtít heslo.</p>
<h2>Co dělat, když je účet opravdu omezený</h2>
{ol(['<b>Najděte, co vadí.</b> Aplikace ukáže konkrétní příspěvek nebo část profilu.', '<b>Odvolejte se, nebo to smažte.</b> Když jste nic neporušili, požádejte o nové posouzení. Po úspěšném odvolání se příspěvek do doporučování vrátí.', '<b>Přestaňte přebírat cizí videa a fotky.</b> Od dubna 2026 Instagram ' + A(PUVODNI, 'nedoporučuje účty, které hlavně nahrávají práci ostatních') + '. Hodnotí posledních třicet dnů, takže se to dá napravit.', '<b>Zveřejněte pár vlastních věcí.</b> Natočených u vás, s vaším hlasem.'])}
<h2>Co dělat, když je to jen smůla</h2>
{ul(['<b>Změňte první dvě vteřiny, ne hodinu zveřejnění.</b> Ta <a href="/kdy-pridavat-prispevky-na-instagram-a-tiktok/">skoro nic nedělá</a>.', '<b>Odpovězte na dotaz zákazníka.</b> Takové příspěvky mívají o 12 procent víc zhlédnutí.', '<b>Natočte pokračování</b> toho, co se u vás už jednou povedlo.', '<b>Slabé příspěvky nemažte.</b> Nic se tím nespraví a část zhlédnutí často přijde až později.'])}''',
     [('Jak zjistím, jestli mám shadowban na Instagramu?', 'Otevřete profil, menu a Stav účtu. Když je u doporučování vše v pořádku, shadowban nemáte a slabá čísla mají jiný důvod.'),
      ('Jak poznám shadowban na TikToku?', 'V TikTok Studiu otevřete Kontrolu účtu a pak statistiky posledních videí. Když video nemůže do stránky Pro tebe, je to u něj napsané.'),
      ('Jak dlouho shadowban trvá?', 'Pevnou dobu sítě neuvádějí. U účtů, které přebírají cizí obsah, počítá Instagram posledních třicet dnů.'),
      ('Můžou za to hashtagy?', 'Samotný počet hashtagů zhlédnutí v našich datech skoro nemění. Dejte jich pár, které popisují, co na videu je.'),
      ('Pomůže založit nový účet?', 'Málokdy. Přijdete o sledující i historii a stejný obsah dopadne na novém účtu stejně.')],
     videos=[], kind='navod', label='Shadowban', publish='2027-02-16', alt='en/am-i-shadowbanned',
     short=['Pět slabých příspěvků za sebou potká během padesáti příspěvků každý třetí profil.', 'Pravdu řekne jen Stav účtu na Instagramu a Kontrola účtu na TikToku.', 'Omezený obsah dál vidí vaši sledující, ale ne lidé, kteří vás neznají.', 'Když je účet čistý, změňte začátek videa nebo téma.'],
     rel=['jak-casto-pridavat-prispevky', 'co-zvysuje-dosah-na-instagramu-a-tiktoku', 'algoritmus-instagramu'])

page('am-i-shadowbanned',
     'Am I Shadowbanned? Test for Instagram and TikTok | Reklo',
     'Shadowban or just bad luck? Paste the views of your latest posts and see how common the streak is, then check the two screens where the apps tell the truth.',
     'Am I shadowbanned, or just unlucky?',
     'Most shadowbans are plain bad luck. Five weak posts in a row happen to one profile in three within fifty posts. A real restriction can be checked inside the app, because both Instagram and TikTok have a page for it.',
     f'''<h2>Bad luck or a problem?</h2>
{nastroj('serie', 'en')}
<p>Weak means less than half of the views you usually get. In our data one post in three ends up there.</p>
<h2>How long a streak is still normal</h2>
{SERIE('en')}
<p>We counted this on 10,981 TikTok profiles with at least fifty posts each. A long streak does mean something. After five weak posts the next one is weak 56 times out of a hundred, otherwise only 28 times. People get tired of the same thing. Then again, after five weak posts one in seven got at least three times the usual views on the next try.</p>
<h2>What it really is</h2>
<p>Neither app uses the word shadowban. Something similar does exist, though. When a post or a whole account breaks the rules for recommendations, it is no longer shown to people who do not follow you. Your followers still see it, so the only sign is in the numbers.</p>
<h2>Where to check</h2>
{tab(('App', 'Where to tap', 'What it shows'), [('Instagram', 'Profile, the menu in the top right, Account Status', 'Whether your content can be recommended and which post is the problem. You need a business or creator account.'), ('TikTok', 'Profile, the menu, TikTok Studio, Account check', 'Restrictions on the account. For a single video, look in its analytics.')])}
<p>Instagram explains it on its page about {A(STAV_IG, 'how account status works')}. Websites that offer a shadowban test cannot see into your account. At best they can tell that your profile is public, and some of them ask for your password.</p>
<h2>What to do when the account is limited</h2>
{ol(['<b>Find the cause.</b> The app points to a post or to a part of your profile.', '<b>Appeal it or delete it.</b> If you did nothing wrong, ask for another review. After a successful appeal the post can be recommended again.', '<b>Stop using other people’s videos and photos.</b> Since April 2026 Instagram ' + A(PUVODNI, 'does not recommend accounts that mostly re-upload other people’s work') + '. It looks at the last thirty days, so you can fix it.', '<b>Post a few things of your own.</b> Filmed at your place, with your voice.'])}
<h2>What to do when it is just bad luck</h2>
{ul(['<b>Change the first two seconds, not the time of posting.</b> The time <a href="/en/best-time-to-post-on-tiktok-and-instagram/">hardly matters</a>.', '<b>Answer a customer’s question.</b> Those posts tend to get 12 percent more views.', '<b>Film part two</b> of something that worked for you before.', '<b>Do not delete weak posts.</b> It fixes nothing, and some of the views often come later.'])}''',
     [('How do I know if I am shadowbanned on Instagram?', 'Open your profile, the menu and Account Status. If recommendations are fine there, you are not shadowbanned and the weak numbers have another reason.'),
      ('How do I check for a TikTok shadowban?', 'Open Account check in TikTok Studio, then the analytics of your latest videos. If a video cannot appear in the For You feed, it says so.'),
      ('How long does a shadowban last?', 'The apps do not give a fixed time. For accounts that repost other people’s work, Instagram looks at the last thirty days.'),
      ('Do hashtags cause it?', 'The number of hashtags hardly changes views in our data. Use a few that describe what is in the video.'),
      ('Should I start a new account?', 'Rarely. You lose your followers and history, and the same content does just as badly on a new account.')],
     videos=[], kind='navod', label='Shadowban test', publish='2027-02-23', lang='en', alt='shadowban',
     short=['Five weak posts in a row happen to one profile in three within fifty posts.', 'Only Account Status on Instagram and Account check on TikTok tell the truth.', 'Your followers still see limited content, strangers do not.', 'If the account is clean, change the opening or the topic.'],
     rel=['how-often-should-you-post', 'what-gets-more-views-on-tiktok-and-instagram', 'how-to-make-reels-for-business'])

# ------------------------------------------------------------------ obsahový plán
page('obsahovy-plan-na-socialni-site',
     'Obsahový plán na sociální sítě: vzor za minutu ke stažení | Reklo',
     'Vyberte obor a jak často přidáváte a máte obsahový plán na měsíc, i s tím, jak každý příspěvek natočit. Zkopírujete ho do Excelu nebo do kalendáře.',
     'Obsahový plán na sociální sítě',
     'Vyberte obor a kolikrát týdně chcete přidávat. Ke každému dni dostanete nápad a tři záběry, které k němu stačí, a před svátky připomínku, kdy začít. Plán zkopírujete do tabulky nebo stáhnete do kalendáře v telefonu.',
     f'''<h2>Poskládejte si plán</h2>
{nastroj('plan', 'cs', plan_data('cs'))}
<h2>Z čeho je složený</h2>
<p>Nápady k oborům vznikly podle příspěvků, které se ve stejném oboru opravdu rozjely. Střídají se čtyři druhy a každý má v týdnu jinou práci.</p>
{tab(('Druh', 'K čemu je', 'Co říkají naše data'), [('Odpověď na dotaz', 'Přivede lidi, kteří řeší totéž', 'O 12 procent víc zhlédnutí'), ('Video z vašeho oboru', 'Ukáže, co umíte', 'Vychází z toho, co se v oboru rozjelo'), ('Postup, proměna, rada', 'Lidé si ji uloží na později', 'Návody si ukládají o 37 procent častěji'), ('Nabídka', 'Kvůli ní to celé děláte', 'Příspěvky se slevou mívají o 16 procent míň zhlédnutí, proto je v plánu nejvýš jedna za týden')])}
<h2>Jak plán stihnout za hodinu týdně</h2>
{ol(['V pondělí si přečtěte, co vás čeká, a dejte telefon tam, kde se to bude dít.', 'Natočte všechno naráz. Záběry máte v plánu napsané, zbytek vyplyne z práce.', 'Video sestříhejte na patnáct vteřin a popisek napište jednou větou.', 'Naplánujte zveřejnění dopředu, ať na to nemusíte myslet.', 'Na konci měsíce se podívejte, co mělo nejvíc zhlédnutí, a natočte pokračování.'])}
<p>Den můžete posunout, <a href="/kdy-pridavat-prispevky-na-instagram-a-tiktok/">na hodině ani dni skoro nezáleží</a>. Kolik příspěvků zvládnete, je důležitější než kolik by jich mělo být, víc o tom je na stránce o tom, <a href="/jak-casto-pridavat-prispevky/">jak často přidávat</a>.</p>
<h2>Co do plánu nepatří</h2>
{ul(['Světový den čehokoli, co s vámi nesouvisí.', 'Citáty a přání hezkého víkendu.', 'Pět příspěvků na jeden den, protože se zrovna něco dělo. Rozložte je.', 'Něco, co musí schvalovat tři lidé. Než to projde, je po sezoně.'])}
<h2>Když nemáte co natočit</h2>
<p>Řádek z plánu může být i karusel nebo reel z fotek, které už na webu máte. Reklo si z adresy vašeho webu vezme fotky i to, co prodáváte, a první video a karusel udělá zdarma.</p>''',
     [('Co má obsahový plán obsahovat?', 'Datum, nápad, první záběr a kdo to natočí. Víc sloupců lidé vyplňují jen první týden.'),
      ('Na jak dlouho dopředu plánovat?', 'Na měsíc. Delší plán nestihne to, co se u vás opravdu děje. Výjimkou jsou svátky, ty si zapište na celý rok.'),
      ('Jak plán dostanu do Excelu nebo Tabulek Google?', 'Klikněte na Zkopírovat do tabulky, otevřete prázdný list a vložte. Sloupce se rozdělí samy.'),
      ('Potřebuju jiný plán pro Facebook, Instagram a TikTok?', 'Ne. Stejné svislé video funguje na všech třech. Na Facebook přidejte víc pozvánek a praktických informací.'),
      ('Je plán zdarma?', 'Ano a bez přihlášení. Nic neukládáme, plán vzniká přímo ve vašem prohlížeči.')],
     videos=[], kind='seznam', label='Obsahový plán', publish='2027-03-02', alt='en/social-media-content-plan',
     short=['Vyberete obor a frekvenci a plán je hotový, i s tím, co natočit.', 'Střídá odpovědi na dotazy, videa z oboru, rady a nejvýš jednu nabídku týdně.', 'Svátky připomene včas, třeba Halloween osm týdnů předem.', 'Zkopírujete ho do tabulky nebo stáhnete do kalendáře.'],
     rel=['jak-casto-pridavat-prispevky', 'napady-na-prispevky-na-instagram', 'marketingovy-kalendar-2027'])

page('social-media-content-plan',
     'Social Media Content Plan: Free Generator and Template | Reklo',
     'Pick your business and how often you post and get a content plan for the month, with the shots for every post. Copy it to Excel or add it to your calendar.',
     'Social media content plan',
     'Pick your business and how many times a week you want to post. You get an idea and three simple shots for every day, plus a reminder when to start before each holiday. Copy the plan to a spreadsheet or download it to your phone calendar.',
     f'''<h2>Build your plan</h2>
{nastroj('plan', 'en', plan_data('en'))}
<h2>What it is made of</h2>
<p>The ideas for each business come from posts that really took off in the same line of work. Four kinds take turns and each has its own job.</p>
{tab(('Kind', 'What it is for', 'What our data says'), [('An answer to a question', 'Brings people with the same problem', '12 percent more views'), ('A video from your trade', 'Shows what you can do', 'Based on what took off in your industry'), ('A process, a makeover, a tip', 'People save it for later', 'How-tos get saved 37 percent more often'), ('An offer', 'The reason you do all this', 'Posts with a discount tend to get 16 percent fewer views, so there is one a week at most')])}
<h2>How to get it done in an hour a week</h2>
{ol(['On Monday read what is coming and put your phone where it will happen.', 'Film everything in one go. The plan gives you the shots and the work gives you the rest.', 'Cut the video to fifteen seconds and write a one-line caption.', 'Schedule the posts so you can forget about them.', 'At the end of the month check what got the most views and film part two.'])}
<p>Feel free to move a day, because <a href="/en/best-time-to-post-on-tiktok-and-instagram/">the day and hour hardly matter</a>. What you can keep up matters more than an ideal number. More on that in <a href="/en/how-often-should-you-post/">how often you should post</a>.</p>
<h2>What to leave out</h2>
{ul(['World Day of anything that has nothing to do with you.', 'Quotes and happy weekend wishes.', 'Five posts in one day because something happened. Spread them out.', 'Anything three people have to approve. By then the season is over.'])}
<h2>When there is nothing to film</h2>
<p>A line in the plan can also be a carousel or a reel made of photos you already have on your website. Reklo takes the photos and what you sell from your website address and makes the first video and carousel for free.</p>''',
     [('What should a content plan include?', 'The date, the idea, the opening shot and who films it. People fill in more columns for a week and then stop.'),
      ('How far ahead should I plan?', 'A month. A longer plan misses what is really going on at your place. Holidays are the exception, put those down for the whole year.'),
      ('How do I get the plan into Excel or Google Sheets?', 'Press Copy to a spreadsheet, open an empty sheet and paste. The columns split on their own.'),
      ('Do I need a separate plan for Facebook, Instagram and TikTok?', 'No. The same vertical video works on all three. On Facebook add more invitations and practical information.'),
      ('Is it free?', 'Yes, with no sign-up. We store nothing, the plan is made in your browser.')],
     videos=[], kind='seznam', label='Content plan', publish='2027-03-09', lang='en', alt='obsahovy-plan-na-socialni-site',
     short=['Pick your business and pace, and the plan is ready, shots included.', 'It rotates answers, videos from your trade, tips and one offer a week at most.', 'It reminds you of holidays in time, for example Halloween eight weeks ahead.', 'Copy it to a spreadsheet or download it to your calendar.'],
     rel=['how-often-should-you-post', 'instagram-post-ideas-for-business', 'social-media-calendar-2027'])

# ------------------------------------------------------------------ hudba
PISNE = [('Vlastní zvuk', 'Own sound', 5.5, 2984), ('Písnička, kterou skoro nikdo nepoužívá', 'A song hardly anyone uses', -11.1, 582), ('použitá 3 až 9krát', 'used 3 to 9 times', -9.4, 281), ('použitá 10 až 49krát', 'used 10 to 49 times', -9.7, 358), ('použitá 50 až 199krát', 'used 50 to 199 times', -10.0, 186), ('trend, použitá 200krát a víc', 'a trend, used 200 times or more', -9.2, 79)]
HUD = lambda l: bars2([(a if l == 'cs' else b, v, (f'{n / 1000:.1f}'.replace('.', ',') + ' mil. příspěvků' if n > 999 else f'{n} tis. příspěvků') if l == 'cs' else f'{n / 1000:.1f}M posts' if n > 999 else f'{n}K posts') for a, b, v, n in PISNE], l,
                      'Zhlédnutí proti obvyklému příspěvku téhož profilu. U písniček počítáme, kolikrát je za posledních 14 dnů použil v databázi někdo jiný.' if l == 'cs' else 'Views compared with the usual post of the same profile. For songs we counted how often somebody else in the database had used them in the last 14 days.')

page('hudba-do-videa-pro-firmy',
     'Hudba do videa pro firmy: co smíte použít a co funguje | Reklo',
     'Firma nesmí do Reels a TikToku dát každou písničku. Kde vzít hudbu zdarma a legálně a proč trendy zvuk zhlédnutí nepřidá, změřeno na 4,5 milionu příspěvků.',
     'Hudba do videa pro firmy',
     'Firma nesmí použít každou písničku, kterou aplikace nabízí ostatním. Obě sítě ale mají knihovny, které jsou pro firmy zdarma. A nejlíp stejně vychází vlastní zvuk. V našich datech měl o 17 procent víc zhlédnutí než písnička a trendy zvuk nepomohl vůbec.',
     f'''<h2>Co smíte použít</h2>
{tab(('Kde', 'Pro firmu v pořádku', 'Pro firmu ne'), [('Instagram a Facebook', 'Zvuková knihovna Meta, přes 14 tisíc skladeb a zvuků, i do reklam', 'Známé písničky z aplikace, ty jsou jen pro osobní použití'), ('TikTok', 'Komerční hudební knihovna, asi milion skladeb, i do reklam', 'Běžná knihovna zvuků, a to ani u neplacených příspěvků'), ('Kdekoli', 'Vlastní zvuk a hudba, ke které máte koupenou licenci', 'Písnička stažená z internetu')])}
<p>Píšou to samy sítě: Instagram u {A(ZVUKY_META, 'přístupu k hudební knihovně')} a TikTok u {A(ZVUKY_TT, 'komerční knihovny')}. Licence přitom končí na hranici aplikace. Skladba z knihovny Meta platí jen na Facebooku a Instagramu, skladba z TikToku jen na TikToku. Když stejné video dáváte na obě sítě, vložte hudbu v každé zvlášť.</p>
<h2>Co hudba udělá se zhlédnutími</h2>
{HUD('cs')}
<p>Mezi písničkami je jedno, jestli právě letí. Ta, kterou za poslední dva týdny použily stovky lidí, dopadla stejně jako ta, kterou nepoužil skoro nikdo. Rada „vezměte trendy zvuk“ se tedy v datech nepotvrdila. Vlastní zvuk vede proto, že je v něm člověk, který něco říká, nebo práce, kterou je radost poslouchat.</p>
<h2>Co je vlastní zvuk</h2>
{ul(['<b>Hlas.</b> Stačí jedna věta na začátku. „Tohle nám včera přinesla paní z Kolína.“', '<b>Zvuk práce.</b> Křupnutí, hoblík, espresso, nůžky. Příspěvky označené jako ASMR měly o 19 procent víc zhlédnutí.', '<b>Místo.</b> Ráno na trhu, plný sál, déšť na střeše skleníku.', '<b>Ticho.</b> Dvě vteřiny ticha před hotovým výsledkem.'])}
<p>Při natáčení vypněte rádio. Aplikace v pozadí pozná známou písničku a zvuk vám může ztlumit.</p>
<h2>Kdy hudbu dát</h2>
{ol(['Pod záběry, které samy žádný zajímavý zvuk nemají.', 'Potichu pod hlas, aby mu bylo rozumět i ze špatného reproduktoru.', 'Až po první vteřině. Když začne naplno hned, působí to jako reklama.', 'Podle střihu. Vyberte skladbu, na jejíž rytmus se dají záběry měnit.'])}
<p>Hodně lidí video pustí bez zvuku. Co je důležité, napište i do <a href="/titulky-do-videa/">titulků</a>.</p>
<h2>Co hrozí, když použijete, co nesmíte</h2>
<p>Nejčastěji zmizí zvuk nebo celé video. Reel se známou písničkou navíc nejde propagovat, takže si zavřete cestu k reklamě zrovna u toho, co se rozjelo. A majitel práv se může ozvat s účtem, u firem to dělá spíš než u lidí.</p>
<h2>Proč po přepnutí na firemní účet písničky zmizely</h2>
<p>Nic se nerozbilo. Aplikace jen firmám ukazuje užší výběr. Přepínat kvůli tomu účet zpátky na osobní nemá smysl, pro propagaci firmy platí stejná pravidla, ať je účet jakýkoli.</p>''',
     [('Kde vzít hudbu do videa bez autorských práv?', 'Ve zvukové knihovně Meta pro Instagram a Facebook a v komerční knihovně TikToku. Obě jsou zdarma. Pro web a YouTube potřebujete hudbu s vlastní licencí.'),
      ('Proč nemám na firemním Instagramu známé písničky?', 'Protože jsou licencované jen pro osobní použití. Firmám zůstává zvuková knihovna Meta.'),
      ('Můžu použít písničku, když ji ztlumím?', 'Hlasitost na právech nic nemění. Radši ji vynechte.'),
      ('Pomáhá trendy zvuk k většímu dosahu?', 'V našich datech ne. Písnička, kterou právě používají stovky lidí, měla stejně zhlédnutí jako neznámá.'),
      ('Jakou hudbu používá Reklo?', 'Do videí dáváme hudbu, která se smí použít i v reklamě, a kde to jde, necháme slyšet váš vlastní zvuk.')],
     videos=[], kind='studie', label='Hudba pro firmy', publish='2027-03-16', alt='en/instagram-business-account-music',
     short=['Firmy smějí používat jen knihovny určené pro ně, na obou sítích jsou zdarma.', 'Vlastní zvuk měl o 17 procent víc zhlédnutí než písnička.', 'Jestli písnička zrovna letí, na zhlédnutích poznat není.', 'Reel se známou písničkou nejde propagovat.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'strih-videa-pro-firmy', 'jak-natocit-reels'])

page('instagram-business-account-music',
     'Instagram Business Account Music: What You Can Use | Reklo',
     'Why music disappears on an Instagram business account, which libraries are free and legal on Instagram and TikTok, and why a trending sound adds no views.',
     'Music for an Instagram business account',
     'A business cannot use every song the app offers other people. Both Instagram and TikTok have libraries that are free for companies, though. And your own sound does best anyway: in our data it got 17 percent more views than a song, while a trending sound did not help at all.',
     f'''<h2>What you can use</h2>
{tab(('Where', 'Fine for a business', 'Not for a business'), [('Instagram and Facebook', 'Meta Sound Collection, over 14,000 songs and sounds, ads included', 'Popular songs in the app, which are for personal use only'), ('TikTok', 'Commercial Music Library, about a million songs, ads included', 'The general sound library, even in unpaid posts'), ('Anywhere', 'Your own sound and music you have a license for', 'A song downloaded from the internet')])}
<p>The apps say so themselves: Instagram in its help on {A(ZVUKY_META, 'access to the music library')}, TikTok in the help on its {A(ZVUKY_TT, 'commercial library')}. The license ends where the app ends. A track from Meta only covers Facebook and Instagram, a track from TikTok only TikTok. If one video goes to both, add the music in each app separately.</p>
<h2>What music does to views</h2>
{HUD('en')}
<p>Among songs, it makes no difference whether one is hot right now. A track used by hundreds of people in the past two weeks did as well as one hardly anybody used. So the advice to "use a trending sound" does not hold up in our data. Your own sound leads because it has a person saying something, or work that is a pleasure to listen to.</p>
<h2>What counts as your own sound</h2>
{ul(['<b>A voice.</b> One line at the start is enough. "A lady from Tulsa brought us this yesterday."', '<b>The sound of work.</b> A crunch, a plane on wood, an espresso machine, scissors. Posts tagged ASMR got 19 percent more views.', '<b>The place.</b> A market in the morning, a full room, rain on a greenhouse.', '<b>Silence.</b> Two quiet seconds before the finished result.'])}
<p>Turn the radio off when you film. The app recognizes a famous song in the background and may mute you.</p>
<h2>When to add music</h2>
{ol(['Under shots that have no interesting sound of their own.', 'Quietly under a voice, so people understand it even on a bad speaker.', 'After the first second. Full volume from the start feels like an ad.', 'To match the cuts. Pick a track with a beat you can cut on.'])}
<p>Many people watch without sound, so put anything important in <a href="/en/how-to-add-captions-to-video/">captions</a> too.</p>
<h2>What happens if you use the wrong song</h2>
<p>Most often the sound or the whole video disappears. A reel with a licensed song also cannot be boosted, so you lose the option to advertise just when something takes off. And rights holders send bills to companies sooner than to people.</p>
<h2>Why the music vanished when you switched to a business account</h2>
<p>Nothing broke. The app simply shows companies a smaller selection. Switching back to a personal account will not help, because the rules for promoting a business are the same on any account.</p>''',
     [('Why can’t I use music on my Instagram business account?', 'Popular songs are licensed for personal use only. Businesses get the Meta Sound Collection instead.'),
      ('Where can I find music a business can use for free?', 'In the Meta Sound Collection for Instagram and Facebook and in the Commercial Music Library on TikTok. For your website and YouTube you need music with its own license.'),
      ('Can I use a song if I turn it down?', 'The volume changes nothing about the rights. Leave it out.'),
      ('Do trending sounds get more views?', 'Not in our data. A song hundreds of people were using got the same views as an unknown one.'),
      ('What music does Reklo use?', 'Tracks that are allowed in ads, and where it works we keep the sound of your own footage.')],
     videos=[], kind='studie', label='Business account music', publish='2027-03-23', lang='en', alt='hudba-do-videa-pro-firmy',
     short=['Businesses can only use the libraries made for them. Both are free.', 'Your own sound got 17 percent more views than a song.', 'Whether a song is trending makes no visible difference.', 'A reel with a licensed song cannot be boosted.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'how-to-make-reels-for-business', 'reels-ideas-for-business'])
