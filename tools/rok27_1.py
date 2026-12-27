"""Kalendář 2027, leden a únor: jak často přidávat, soutěž, kolik zhlédnutí je virální. Čísla: vyzkum/seo/plan27 (a.json, d.json, e.json, f2.json)."""
from kusy import bars2, copylist, script, tab, tiles
from pages import page, ul, ol
from rok27 import A, UKAZKY, mer, nastroj, zdroj_jinak
from studie import zdroj
from svatky_stranky import hity

IG_PRAVIDLA = 'https://help.instagram.com/179379842258600'
BUFFER = 'https://buffer.com/resources/how-often-to-post-on-instagram/'
MOSSERI = 'https://www.socialmediaexaminer.com/how-to-determine-your-ideal-instagram-posting-frequency/'
for s in ('jak-casto-pridavat-prispevky', 'en/how-often-should-you-post'): zdroj_jinak(s, r'Adam Mosseri', MOSSERI)

# ------------------------------------------------------------------ jak často přidávat
MEZERA = [('do hodiny', 'under an hour', 3.8, 161), ('1 až 8 hodin', '1 to 8 hours', 4.1, 277), ('8 až 20 hodin', '8 to 20 hours', 2.8, 295), ('asi den', 'about a day', 1.4, 584), ('den a půl až tři dny', 'a day and a half to three days', -.1, 613),
          ('tři dny až týden', 'three days to a week', -1.6, 798), ('týden až dva', 'one to two weeks', -2.3, 561), ('dva týdny až měsíc', 'two weeks to a month', -2.0, 462), ('měsíc a víc', 'a month or more', .5, 545)]
TYDNE = [('žádný', 'none', -1.6, 1568), ('jeden', 'one', -.4, 994), ('dva', 'two', .3, 570), ('tři až čtyři', 'three or four', 1.5, 566), ('pět až sedm', 'five to seven', 2.3, 321), ('osm až čtrnáct', 'eight to fourteen', 4.0, 197), ('patnáct a víc', 'fifteen or more', 5.6, 79)]
sl = lambda R, l: bars2([(r[0] if l == 'cs' else r[1], r[2], f'{r[3] / 1000:.1f}'.replace('.', ',') + ' mil. příspěvků' if l == 'cs' and r[3] >= 1000 else f'{r[3]} tis. příspěvků' if l == 'cs' else f'{r[3] / 1000:.1f}M posts' if r[3] >= 1000 else f'{r[3]}K posts') for r in R], l, None, 1)

page('jak-casto-pridavat-prispevky',
     'Jak často přidávat příspěvky na Instagram a TikTok: data | Reklo',
     'Dva příspěvky týdně, nebo jeden denně? Na 4,5 milionu příspěvků je vidět, že mezera mezi nimi zhlédnutí skoro nemění. Víc pokusů ale přinese víc trefení.',
     'Jak často přidávat příspěvky na Instagram a TikTok',
     'Dva až tři týdně, pokud to vydržíte celý rok. Na 4,5 milionu příspěvků vyšlo, že video přidané druhý den a video přidané po měsíční pauze dopadnou skoro stejně. Častější přidávání pomáhá hlavně tím, že máte víc pokusů na trefu.',
     f'''<h2>Co udělá mezera mezi příspěvky</h2>
<p>Každý příspěvek jsme porovnali s ostatními, které stejný profil přidal ve stejném čtvrtletí. Sloupec říká, o kolik víc nebo míň zhlédnutí měl podle toho, jak dlouho předtím vyšel ten předchozí.</p>
{sl(MEZERA, 'cs')}
<p>Mezi nejlepší a nejhorší mezerou je šest procent. To je rozdíl mezi tisícem zhlédnutí a tisícem a šedesáti. Na vlastním profilu ho nepoznáte, protože jedno vaše video se od druhého běžně liší i desetkrát.</p>
<h2>Kolik příspěvků za týden</h2>
<p>Tady jsme počítali, kolik toho profil přidal v sedmi dnech před daným příspěvkem.</p>
{sl(TYDNE, 'cs')}
<p>Kdo přidává denně, nemá na jednom příspěvku míň zhlédnutí než ten, kdo přidá jednou za čas. Obava, že si vlastní příspěvky navzájem berou diváky, se v datech nepotvrdila. Podobně to vyšlo Bufferu, který prošel {A(BUFFER, '2,1 milionu příspěvků na Instagramu')}: při třech až pěti týdně měl jeden příspěvek o 12 procent větší dosah než při jednom až dvou.</p>
<h2>Proč se vyplatí přidávat víc</h2>
<p>Zhlédnutí nejsou rozdělená rovnoměrně, většinu přinese pár příspěvků. Aspoň pětinásobek obvyklých zhlédnutí měl u větších profilů zhruba každý šestý a dopředu se nepozná, který to bude. Takhle rychle na první takovou trefu došlo:</p>
{tiles([('57 %', 'profilů ji mělo už mezi prvními pěti příspěvky'), ('77 %', 'mezi prvními deseti'), ('92 %', 'mezi prvními dvaceti')])}
{nastroj('trefa', 'cs')}
<h2>Co když máte pauzu</h2>
<p>Nic hrozného. První příspěvek po třiceti a víc dnech ticha měl o půl procenta víc zhlédnutí než ostatní ze stejného čtvrtletí, druhý a třetí asi o dvě procenta víc. U větších profilů byl ten první o dvě procenta níž. Účet není potřeba rozehřívat, stačí začít znovu.</p>
<h2>Kolik toho zvládne malá firma</h2>
{tab(('Čas za týden', 'Co z toho', 'Jak na to'), [('půl hodiny', 'jeden příspěvek a dva příběhy', 'Odpověď na dotaz, natočená telefonem při práci'), ('hodina', 'dva až tři příspěvky', 'Natočte je najednou v klidné dopoledne'), ('dvě až tři hodiny', 'čtyři až pět', 'Střídejte video, karusel a fotku'), ('půl dne a víc', 'každý den', 'Má to smysl, když je co ukazovat, ne kvůli číslu')])}
<p>Podobně mluvil i šéf Instagramu Adam Mosseri: pár příspěvků týdně a pár příběhů denně. Příběhy vidí hlavně lidé, kteří vás už sledují, a můžou být klidně nedotažené.</p>
<h2>Kdy ubrat</h2>
<p>Když kvůli počtu dáváte ven fotku kávy s přáním hezkého pondělí. Takový příspěvek není pokus na trefu, jen práce navíc. Radši vynechte týden a natočte jednu věc, na kterou se vás zákazníci opravdu ptají.</p>
{zdroj(True, '4 469 150 příspěvků od 172 512 profilů. Pravidelnost jsme porovnávali jen uvnitř jednoho čtvrtletí, protože profily, které rostou, zároveň přidávají víc a výsledek by vypadal líp, než je')}''',
     [('Jak často přidávat na Instagram, když mám malou firmu?', 'Dva až tři příspěvky týdně a k tomu pár příběhů. Důležitější než počet je, abyste to vydrželi celý rok.'),
      ('Škodí přidat dva příspěvky za den?', 'Neškodí. Druhý příspěvek téhož dne měl v našich datech asi o tři procenta víc zhlédnutí, než je u stejného profilu běžné.'),
      ('Ztratím dosah, když měsíc nic nepřidám?', 'V datech to vidět není. První příspěvek po pauze dopadl prakticky stejně jako ostatní.'),
      ('Je lepší přidávat denně, nebo jednou týdně pořádně?', 'Na jeden příspěvek vychází skoro stejně zhlédnutí. Denně ale máte sedmkrát víc pokusů. Když kvůli tomu kvalita nespadne, vyhrává denně.'),
      ('Pomůže mi s tím Reklo?', 'Ano. Z adresy webu a vašich záběrů udělá reely, karusely i příběhy a v aplikaci uvidíte celý týden dopředu.')],
     videos=[], kind='studie', label='Jak často přidávat', publish='2027-01-05', alt='en/how-often-should-you-post',
     short=['Pro malou firmu stačí dva až tři příspěvky týdně, hlavně celý rok.', 'Mezera mezi příspěvky mění zhlédnutí nejvýš o šest procent.', 'Víc příspěvků znamená víc pokusů: trefu mezi prvními dvaceti mělo 92 procent profilů.', 'Pauza dosah nezničí, první příspěvek po měsíci dopadl jako každý jiný.'],
     rel=['kdy-pridavat-prispevky-na-instagram-a-tiktok', 'co-zvysuje-dosah-na-instagramu-a-tiktoku', 'napady-na-prispevky-na-instagram'])

page('how-often-should-you-post',
     'How Often Should You Post on Instagram and TikTok? Data | Reklo',
     'Twice a week or every day? In 4.5 million posts the gap between posts hardly changes views, but more tries bring more hits. See when your first one should come.',
     'How often should you post on Instagram and TikTok?',
     'Two or three times a week, if you can keep it up all year. In 4.5 million posts, a video posted the next day and a video posted after a month of silence did almost equally well. Posting more helps mainly because you get more tries at a hit.',
     f'''<h2>What the gap between posts does</h2>
<p>We compared every post with the others the same profile published in the same quarter. The bar shows how many more or fewer views it got depending on how long before it the previous one went out.</p>
{sl(MEZERA, 'en')}
<p>Six percent separates the best gap from the worst. That is the difference between 1,000 views and 1,060. You will never see it on your own profile, because two of your videos can easily be ten times apart.</p>
<h2>How many posts a week</h2>
<p>Here we counted how many posts the profile had published in the seven days before.</p>
{sl(TYDNE, 'en')}
<p>People who post daily do not get fewer views per post than people who post once in a while. The fear that your posts compete with each other does not show up in the data. Buffer found something similar in {A(BUFFER, '2.1 million Instagram posts')}: at three to five a week, one post reached 12 percent more people than at one or two.</p>
<h2>Why more posts still pay off</h2>
<p>Views are not spread evenly, a few posts bring most of them. On larger profiles about one post in six got at least five times the usual views, and nobody can tell in advance which one. This is how fast the first hit came:</p>
{tiles([('57%', 'of profiles had one within their first five posts'), ('77%', 'within the first ten'), ('92%', 'within the first twenty')])}
{nastroj('trefa', 'en')}
<h2>What a break does</h2>
<p>Very little. The first post after thirty or more quiet days got half a percent more views than others from the same quarter, the second and third about two percent more. On larger profiles the first one was two percent lower. There is no account to warm up, just start again.</p>
<h2>What a small business can manage</h2>
{tab(('Time per week', 'What you get', 'How'), [('30 minutes', 'one post and two stories', 'Answer a question, filmed on your phone while you work'), ('an hour', 'two or three posts', 'Film them all in one quiet morning'), ('two or three hours', 'four or five', 'Mix video, carousels and photos'), ('half a day or more', 'daily', 'Worth it when you have things to show, not for the number')])}
<p>Instagram's head Adam Mosseri once gave similar advice: a couple of posts a week and a couple of stories a day. Stories are mostly seen by people who already follow you, so they can be rough.</p>
<h2>When to post less</h2>
<p>When you post a coffee cup with "Happy Monday" just to keep the count. That is not a try at a hit, only extra work. Skip a week and film one thing customers really ask you about.</p>
{zdroj(False, '4,469,150 posts by 172,512 profiles. We compared frequency only within one quarter, because growing profiles also post more and the result would look better than it is')}''',
     [('How often should a small business post on Instagram?', 'Two or three posts a week plus a few stories. Keeping it up all year matters more than the number.'),
      ('Is it bad to post twice a day?', 'No. The second post of a day got about three percent more views in our data than is usual for the same profile.'),
      ('Will I lose reach if I stop posting for a month?', 'The data does not show it. The first post after a break did practically as well as any other.'),
      ('How often should you post on TikTok?', 'Our data comes from TikTok, so the same answer applies: two or three a week is enough, and more posts mean more tries.'),
      ('Can Reklo help me keep up?', 'Yes. It turns your website and your clips into reels, carousels and stories, and the app shows the whole week ahead.')],
     videos=[], kind='studie', label='How often to post', publish='2027-01-12', lang='en', alt='jak-casto-pridavat-prispevky',
     short=['Two or three posts a week are enough for a small business, as long as it lasts all year.', 'The gap between posts changes views by six percent at most.', 'More posts mean more tries: 92 percent of profiles had a hit within twenty posts.', 'A break does not ruin your reach. The first post after a month did as well as any other.'],
     rel=['best-time-to-post-on-tiktok-and-instagram', 'what-gets-more-views-on-tiktok-and-instagram', 'instagram-post-ideas-for-business'])

# ------------------------------------------------------------------ soutěž
SOUTEZ = lambda l: bars2([('Zhlédnutí' if l == 'cs' else 'Views', -14, '± 4', 4), ('Počet komentářů' if l == 'cs' else 'Number of comments', 27, '± 5', 5)], l, mer(l, 7079, 4469))

page('soutez-na-instagramu',
     'Soutěž na Instagramu: pravidla ke zkopírování a losování | Reklo',
     'Jak udělat soutěž na Instagramu: vzor pravidel, který si doplníte a zkopírujete, losování výherce zdarma, hotové texty a co od soutěže čekat podle dat.',
     'Soutěž na Instagramu: pravidla, losování a co čekat',
     'Soutěž přinese komentáře, ale nové lidi moc ne. V našich datech měly soutěžní příspěvky o čtvrtinu víc komentářů a o 14 procent míň zhlédnutí než ostatní. Tady jsou pravidla k doplnění, losování a věci, které je dobré ohlídat.',
     f'''<h2>Co od soutěže čekat</h2>
{SOUTEZ('cs')}
<p>Komentují hlavně ti, kdo vás už znají. Pro ně je soutěž milé připomenutí a vy se dozvíte, co by si vybrali. Nové zákazníky přivede spíš jiný příspěvek, třeba <a href="/napady-na-prispevky-na-instagram/">odpověď na dotaz nebo návod</a>.</p>
<p>Podmínka „označ kamaráda“ sdílení opravdu zvedá, o třetinu. Příspěvky s takovou výzvou ale mají asi o desetinu míň zhlédnutí. Radši vymyslete výhru, kterou lidem stojí za to někomu poslat i bez pokynu.</p>
<h2>Pravidla k doplnění</h2>
<p>Vyplňte políčka a text si zkopírujte. Do příspěvku stačí krátké podmínky, celá pravidla dejte na web nebo do zvýrazněných příběhů, aby byla po celou dobu soutěže k nalezení.</p>
{nastroj('pravidla', 'cs')}
<p>Nejsme právníci a tohle je vzor pro malou soutěž o dort nebo voucher. U dražší výhry nebo losování mezi účtenkami nechte pravidla projít někým, kdo se tím živí, a účetní se zeptejte na daň.</p>
<h2>Co chce Instagram a co česká pravidla</h2>
{ul([f'<b>Zbavit Instagram odpovědnosti.</b> V pravidlech musí být, že soutěž nijak nesponzoruje ani neorganizuje. Je to v {A(IG_PRAVIDLA, "pravidlech Instagramu pro propagační akce")} a vzor výš to obsahuje.',
     '<b>Nechtít nepravdivé označení.</b> Nemůžete po lidech chtít, aby někoho označili na fotce, na které není.',
     '<b>Nechtít vklad.</b> Jakmile člověk platí jen za šanci vyhrát, může jít o hazard, a na ten je potřeba povolení. Losovat mezi zákazníky, kteří si koupili zboží za běžnou cenu, je něco jiného.',
     '<b>Notář být nemusí.</b> Výherce si vylosujete sami, jen si nechte záznam.',
     '<b>Osobní údaje.</b> Chtějte jen to, co potřebujete k předání výhry, a pak je smažte.'])}
<h2>Vylosujte výherce</h2>
<p>Losuje se přímo ve vašem prohlížeči a seznam nikam neodchází. Komentáře zkopírujte nebo opište jména.</p>
{nastroj('los', 'cs')}
<p>Na internetu najdete i nástroje, které si komentáře stáhnou samy. Žádnému z nich nedávejte heslo k účtu.</p>
<h2>Jak má soutěžní příspěvek vypadat</h2>
<p>{UKAZKY['cs']}</p>
{hity('soutez', 'cs', [('Výhra hned v prvním záběru', 'Hala dává lístky na koncert a v obraze to stojí velkým písmem od první vteřiny. Pod videem je skoro dva tisíce komentářů. Dětská herna losuje rodinné vstupné a místo textu ukazuje prostor, do kterého se půjde.', [0, 1])])}
{ul(['<b>Jedna podmínka.</b> Napsat komentář. Sledovat, lajkovat, sdílet a označit tři přátele udělá jen ten, kdo soutěží všude.', '<b>Výhra od vás.</b> O telefon soutěží lidé, kteří k vám nikdy nepřijdou. O dort od vás ti, kdo mají rádi dorty a bydlí poblíž.', '<b>Otázka, na kterou se dobře odpovídá.</b> „Jaký dort byste si objednali?“ vám řekne víc než srdíčko.', '<b>Konec za týden.</b> Den a hodina patří do videa i do popisku.'])}
<h2>Texty ke zkopírování</h2>
{copylist(['Dáváme dort podle vašeho přání. Napište do komentáře, jaký byste chtěli, v neděli večer vybereme jeden.', 'Voucher na masáž pro toho, kdo nejlíp popíše, proč ho bolí záda. Do pátku.', 'Konec soutěže je dnes ve 23:59. Výherce napíšeme zítra sem do komentářů.', 'Vyhrává @jmeno a její medovník s malinami. Napište nám prosím zprávu.', 'Pozor na falešné profily. Výherci píšeme jen odsud a nikdy nechceme číslo karty.', 'Kdo nevyhrál, má do konce týdne kávu k zákusku zdarma. Stačí ukázat komentář.'], 'cs')}
<h2>Až soutěž skončí</h2>
<p>Pod soutěžemi se objevují podvodníci, kteří si založí skoro stejný profil a píšou lidem, že vyhráli. Napište předem, odkud výherci píšete a že nikdy nechcete platbu. Výhru pak předejte na videu. Příspěvek se šťastnou výherkyní řekne o vás víc než soutěž sama.</p>''',
     [('Musím mít u soutěže na Instagramu pravidla?', 'Ano. Chce to Instagram a pomůžou i vám, když se někdo ozve, že to nebylo fér. Pro malou soutěž stačí jedna strana.'),
      ('Můžu výherce prostě vybrat?', 'Můžete, když to v pravidlech napíšete. Porota, která hledá nejlepší odpověď, je v pořádku stejně jako los.'),
      ('Jak vylosovat výherce na Instagramu?', 'Zkopírujte jména z komentářů do losování na téhle stránce a výsledek vyfoťte. Každého počítá jen jednou.'),
      ('Může být podmínkou sledování profilu?', 'Instagram to výslovně nezakazuje. Čekejte ale, že část lidí po vyhlášení zase odejde.'),
      ('Jak často soutěžit?', 'Dvakrát až třikrát do roka, třeba k narozeninám firmy a před Vánoci. Kdo soutěží pořád, naučí lidi čekat na dárek.')],
     videos=[], kind='navod', label='Soutěž na Instagramu', publish='2027-01-19', alt='en/instagram-giveaway-rules',
     short=['Soutěžní příspěvky mají o čtvrtinu víc komentářů, ale o 14 procent míň zhlédnutí.', 'Pravidla musí zbavit Instagram odpovědnosti a být po celou dobu k nalezení.', 'Za účast nechtějte peníze, jinak může jít o hazard.', 'Dávejte výhru, o kterou stojí vaši zákazníci, ne telefon.'],
     rel=['napady-na-prispevky-na-instagram', 'popisky-na-instagram', 'co-zvysuje-dosah-na-instagramu-a-tiktoku'])

page('instagram-giveaway-rules',
     'Instagram Giveaway Rules: Copy, Paste and Draw a Winner | Reklo',
     'Instagram giveaway rules you can fill in and copy, a free winner picker, captions, and what a giveaway really brings according to 7,079 posts we measured.',
     'Instagram giveaway rules, a winner picker and what to expect',
     'A giveaway brings comments, not many new people. In our data giveaway posts got a quarter more comments and 14 percent fewer views than other posts. Here are rules to fill in, a free picker and the things worth checking first.',
     f'''<h2>What to expect from a giveaway</h2>
{SOUTEZ('en')}
<p>Most comments come from people who already know you. For them it is a nice reminder, and you learn what they would pick. New customers are more likely to come from something else, such as <a href="/en/instagram-post-ideas-for-business/">an answer to a question or a how-to</a>.</p>
<p>Asking people to tag a friend does raise shares, by a third. But posts with that request get about a tenth fewer views. Think of a prize people want to send to someone without being told.</p>
<h2>Rules to fill in and copy</h2>
<p>Fill in the boxes and copy the text. Keep the short version in the caption and put the full rules on your website or in a highlighted story, where people can find them the whole time.</p>
{nastroj('pravidla', 'en')}
<p>We are not lawyers, and this template is for a small giveaway of a cake or a gift card. For anything bigger, have a lawyer look at it.</p>
<h2>What Instagram and the law ask for</h2>
{ul([f'<b>Release Instagram.</b> The rules must say Instagram does not sponsor, endorse or run the giveaway. That comes from {A(IG_PRAVIDLA, "Instagram’s promotion guidelines")}, and the template above includes it.',
     '<b>No false tags.</b> You cannot ask people to tag someone in a photo they are not in.',
     '<b>No purchase necessary.</b> In the US a random draw that people have to pay to enter is a lottery, and private companies cannot run one. If buyers get an entry, there has to be a free way in too.',
     '<b>Watch the value.</b> New York and Florida want you to register the giveaway and post a bond when the prizes are worth more than $5,000 in total. Smaller ones do not need it.',
     '<b>Personal data.</b> Ask only for what you need to deliver the prize, then delete it.'])}
<h2>Draw the winner</h2>
<p>The draw happens in your browser and the list never leaves it. Copy the comments or type the names.</p>
{nastroj('los', 'en')}
<p>Some tools download the comments for you. Never give any of them your account password.</p>
<h2>What a giveaway post should look like</h2>
<p>{UKAZKY['en']}</p>
{hity('soutez', 'en', [('The prize in the first shot', 'An arena gives away concert tickets and says so in big letters from the first second. The post has almost two thousand comments. An indoor playground raffles family passes and shows the space instead of a wall of text.', [0, 1])])}
{ul(['<b>One condition.</b> A comment. Following, liking, sharing and tagging three friends is something only professional contest hunters do.', '<b>A prize from you.</b> A phone attracts people who will never visit. A cake from your bakery attracts people who like cake and live nearby.', '<b>A question that is easy to answer.</b> "Which cake would you order?" tells you more than a heart.', '<b>One week.</b> The day and hour belong in the video and in the caption.'])}
<h2>Texts to copy</h2>
{copylist(['We are making one custom cake for free. Tell us in the comments which one you want. We pick on Sunday night.', 'A massage gift card for the best reason your back hurts. Ends Friday.', 'The giveaway ends tonight at 11:59. We will post the winner here tomorrow.', 'The winner is @name and her raspberry honey cake. Please send us a message.', 'Watch out for fake profiles. We only message winners from this account and never ask for a card number.', 'Did not win? Show us your comment by Sunday and the coffee with your cake is on us.'], 'en')}
<h2>When it is over</h2>
<p>Scammers love giveaways. They copy your profile and tell people they have won. Say in advance which account you write from and that you never ask for money. Then hand over the prize on camera. A post with a happy winner says more about you than the giveaway did.</p>''',
     [('Do I need official rules for an Instagram giveaway?', 'Yes. Instagram asks for them, and they protect you when someone says it was not fair. One page is enough for a small one.'),
      ('Can I just pick the winner I like?', 'You can if the rules say so. Judges choosing the best answer are as fine as a random draw.'),
      ('How do I pick a random winner from Instagram comments?', 'Copy the names into the picker on this page and take a screenshot of the result. It counts each person once.'),
      ('Can I require people to follow me?', 'Instagram does not ban it outright. Expect some of them to leave after the draw.'),
      ('How often should I run a giveaway?', 'Two or three times a year, for example on your anniversary and before Christmas. Do it all the time and people only wait for gifts.')],
     videos=[], kind='navod', label='Giveaway rules', publish='2027-02-09', lang='en', alt='soutez-na-instagramu',
     short=['Giveaway posts get a quarter more comments but 14 percent fewer views.', 'The rules must release Instagram and stay easy to find the whole time.', 'In the US, entry must be free: no purchase necessary.', 'Give away something your customers want, not a phone.'],
     rel=['instagram-post-ideas-for-business', 'instagram-captions-for-business', 'what-gets-more-views-on-tiktok-and-instagram'])

# ------------------------------------------------------------------ kolik zhlédnutí je virální
NAS = lambda l: tab(('Kolikrát víc než obvykle', 'Jak často se to povede', 'Jak tomu říkáme') if l == 'cs' else ('Compared with your usual', 'How often it happens', 'What we call it'),
                    [('2×', '31 %', 'dobrý den'), ('5×', 'každý šestý', 'trefa'), ('10×', 'každý jedenáctý', 'virální u vás'), ('20×', 'každý dvacátý', 'budou o něm mluvit i známí'), ('50×', 'jeden z 55', 'přijdou lidé, které jste nikdy neviděli'), ('100×', 'jeden ze 135', 'jednou za rok, když přidáváte pořád')] if l == 'cs' else
                    [('2×', '31%', 'a good day'), ('5×', 'one in six', 'a hit'), ('10×', 'one in eleven', 'viral for you'), ('20×', 'one in twenty', 'friends will mention it'), ('50×', 'one in 55', 'people you have never seen show up'), ('100×', 'one in 135', 'once a year if you post a lot')])
MILION = lambda l: tab(('Co profil běžně mívá', 'Aspoň jednou 100 tisíc', 'Aspoň jednou milion') if l == 'cs' else ('Usual views of the profile', '100K at least once', '1M at least once'),
                       [('3 až 10 tisíc', '39 %', '8 %'), ('10 až 30 tisíc', '70 %', '16 %'), ('30 až 100 tisíc', '89 %', '33 %'), ('přes 100 tisíc', '98 %', '72 %')] if l == 'cs' else
                       [('3K to 10K', '39%', '8%'), ('10K to 30K', '70%', '16%'), ('30K to 100K', '89%', '33%'), ('over 100K', '98%', '72%')])

page('how-many-views-is-viral',
     'How Many Views Is Viral on Instagram and TikTok? | Reklo',
     'A million sounds viral, but for a small profile ten times the usual views is enough. See how often it happens in 1.1 million posts and work out your own number.',
     'How many views is viral?',
     'There is no official number. A bakery with 1,000 views per post goes viral at 10,000, a creator with a million fans needs far more. Ten times your usual views is a fair line, and in our data about one post in eleven crosses it.',
     f'''<h2>Your own number</h2>
{nastroj('viral', 'en')}
<p>The usual number is the one in the middle, not the average. A single hit can double an average, while the middle stays where it is.</p>
<h2>How often a post takes off</h2>
<p>We measured 1,114,500 TikTok posts by 24,664 profiles that usually get at least 300 likes.</p>
{NAS('en')}
<p>The other side is just as normal. Twenty-nine percent of posts get less than half the usual views and one in 25 gets less than a tenth. A flop after a hit is not a punishment, it is how the numbers fall.</p>
<h2>What a million takes</h2>
<p>The bigger the profile, the more often it happens. Still, one in twelve profiles that usually get 3,000 to 10,000 views had a post with a million.</p>
{MILION('en')}
<p>Among the 4,513 local businesses in the data, 61 percent had a post with 100,000 views at least once and 22 percent one with a million. They are American businesses active on TikTok, so take it as a sign that it can be done, not as a promise.</p>
<h2>Does it bring customers?</h2>
<p>Only sometimes. A million people from the other side of the country will not buy your lunch special. What counts is whether the video says where you are and what you do. When one takes off, do three things the same day: pin it to your profile, answer the comments and film part two. Follow-ups got about 7 percent more views than usual posts.</p>
<h2>What viral posts have in common</h2>
{ul(['<b>Tension in the first second</b> and a change right up to the end.', '<b>Something to send to someone.</b> Humor gets shared 23 percent more often than other posts, places to visit 29 percent.', '<b>A question from a comment.</b> Replies got 12 percent more views.', '<b>Your own sound.</b> A voice or the noise of work beats a library song.'])}
<p>The rest is in our study of <a href="/en/what-gets-more-views-on-tiktok-and-instagram/">what gets more views</a>.</p>
<p class="src">Based on TikTok posts from the US, 2022 to 2025. Posts with fewer than 22 likes are missing from the database, so this covers profiles where that hardly matters. Read more about <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>.</p>''',
     [('How many views is viral on TikTok?', 'People usually say a million. For your own profile, ten times the usual views is a better line, and roughly one post in eleven gets there.'),
      ('How many views is viral on Instagram?', 'Instagram does not say either. Use the same rule: compare a Reel with the middle one of your last twenty.'),
      ('Is 10,000 views good?', 'If you usually get 1,000, it is excellent. If you usually get 50,000, it is a weak day.'),
      ('How long does it take for a video to go viral?', 'Often a day or two, sometimes weeks. Do not delete a video just because its first evening was quiet.'),
      ('Can Reklo make a viral video?', 'Nobody can promise that. Reklo makes reels with tension in the first second and a change to the end, scores them before you post, and you get more tries.')],
     videos=[], kind='studie', label='How many views is viral', publish='2027-01-26', lang='en', alt='kolik-zhlednuti-je-viralni',
     short=['Viral for you means about ten times your usual views.', 'One post in eleven gets there, one in 135 gets a hundred times the usual.', 'One in twelve profiles with 3,000 to 10,000 usual views had a post with a million.', 'Views only bring customers when the video says where you are and what you do.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'engagement-rate-calculator', 'how-to-make-reels-for-business'])

page('kolik-zhlednuti-je-viralni',
     'Kolik zhlédnutí je virální na Instagramu a TikToku | Reklo',
     'Milion zní virálně, malému profilu ale stačí desetinásobek toho, co běžně mívá. Jak často se to povede na 1,1 milionu příspěvků a kolik je virální u vás.',
     'Kolik zhlédnutí je virální?',
     'Žádné oficiální číslo neexistuje. Cukrárna, která mívá tisíc zhlédnutí, je virální s deseti tisíci. Tvůrce s milionem fanoušků potřebuje mnohem víc. Rozumná hranice je desetinásobek toho, co běžně máte, a v našich datech ji překročí zhruba každý jedenáctý příspěvek.',
     f'''<h2>Vaše vlastní číslo</h2>
{nastroj('viral', 'cs')}
<p>Obvyklý příspěvek je ten prostřední, ne průměr. Jedna trefa umí průměr zdvojnásobit, prostřední hodnota zůstane na místě.</p>
<h2>Jak často se příspěvek rozjede</h2>
<p>Měřili jsme na 1 114 500 příspěvcích z TikToku od 24 664 profilů, které běžně mívají aspoň 300 lajků.</p>
{NAS('cs')}
<p>Stejně normální je i druhá strana. Míň než polovinu obvyklých zhlédnutí má 29 procent příspěvků a jeden z pětadvaceti nedosáhne ani na desetinu. Propadák po trefě není trest, takhle prostě čísla padají.</p>
<h2>Co je potřeba k milionu</h2>
<p>Čím větší profil, tím častěji se povede. Příspěvek s milionem zhlédnutí měl ale i jeden z dvanácti profilů, které mívají tři až deset tisíc.</p>
{MILION('cs')}
<p>Ze 4 513 místních firem v datech mělo 61 procent aspoň jednou příspěvek se sto tisíci zhlédnutími a 22 procent s milionem. Jsou to americké firmy, které na TikToku něco dělají. Berte to jako důkaz, že to jde, ne jako slib.</p>
<h2>Přivede to zákazníky?</h2>
<p>Jen někdy. Milion lidí z druhého konce republiky si u vás oběd nedá. Záleží, jestli z videa pozná, kde jste a co děláte. Když se nějaké rozjede, udělejte ještě ten den tři věci: připněte ho na profil, odpovězte na komentáře a natočte druhý díl. Pokračování mívají asi o sedm procent víc zhlédnutí než běžné příspěvky.</p>
<h2>Co mají virální příspěvky společné</h2>
{ul(['<b>Napětí v první vteřině</b> a změnu, která vydrží až do konce.', '<b>Něco, co stojí za to poslat dál.</b> Vtipné příspěvky lidé sdílejí o 23 procent častěji než ostatní, tipy, kam jít, o 29 procent.', '<b>Dotaz z komentářů.</b> Odpovědi měly o 12 procent víc zhlédnutí.', '<b>Vlastní zvuk.</b> Hlas nebo zvuk práce vychází líp než písnička z knihovny.'])}
<p>Zbytek je ve studii o tom, <a href="/co-zvysuje-dosah-na-instagramu-a-tiktoku/">co opravdu zvyšuje dosah</a>.</p>
<p class="src">Počítáno z příspěvků na TikToku v USA z let 2022 až 2025. V databázi chybí příspěvky s míň než 22 lajky, proto počítáme jen s profily, u kterých to skoro nevadí. Víc je na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>.</p>''',
     [('Kolik zhlédnutí je virální na TikToku?', 'Lidé obvykle říkají milion. Pro vlastní profil je lepší hranice desetinásobek toho, co běžně máte. Povede se to zhruba každému jedenáctému příspěvku.'),
      ('Kolik zhlédnutí je virální na Instagramu?', 'Instagram to taky nikde neříká. Porovnejte reel s tím prostředním ze svých posledních dvaceti.'),
      ('Je 10 tisíc zhlédnutí hodně?', 'Když jich běžně míváte tisíc, je to skvělé. Když padesát tisíc, byl to slabší den.'),
      ('Za jak dlouho se video rozjede?', 'Často za den nebo dva, někdy až za několik týdnů. Nemažte ho jen proto, že první večer bylo ticho.'),
      ('Udělá mi Reklo virální video?', 'To nikdo poctivý neslíbí. Reklo dělá reely s napětím v první vteřině, dá jim skóre, než je zveřejníte, a vy máte víc pokusů.')],
     videos=[], kind='studie', label='Kolik zhlédnutí je virální', publish='2027-07-06', alt='en/how-many-views-is-viral',
     short=['Virální je u vás zhruba desetinásobek obvyklých zhlédnutí.', 'Povede se to každému jedenáctému příspěvku, stonásobek jednomu ze 135.', 'Milion měl aspoň jednou i každý dvanáctý profil, který běžně mívá tři až deset tisíc.', 'Zákazníky přivede jen video, ze kterého je jasné, kde jste a co děláte.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'engagement-rate', 'jak-natocit-reels'])
