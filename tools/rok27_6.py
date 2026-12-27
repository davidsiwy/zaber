"""Kalendář 2027, léto až zima: rozmazané video, nábor, otevření, co lidé posílají dál a ukládají, výročí firmy. Čísla: vyzkum/seo/plan27/c.json (kvalita obrazu), i.json (otevření, nábor, výročí), f2.json (sdílení a uložení)."""
import json, os
from kusy import bars2, copylist, tab
from napady import reely
from pages import page, ul, ol
from rok27 import A, UKAZKY, nastroj, zdroj_jinak
from rok27_3 import slova
from svatky_stranky import hity

IG_KVALITA = 'https://help.instagram.com/1038071743007909'
META_PRAVIDLA = 'https://transparency.meta.com/en-gb/policies/ad-standards'

# ------------------------------------------------------------------ rozmazané video
for _s in ('rozmazane-video', 'en/why-are-my-instagram-videos-blurry'):   # Mosseri tu mluví o kvalitě přehrávání, ne o algoritmu
    zdroj_jinak(_s, 'Adam Mosseri', 'https://techcrunch.com/2024/10/27/instagram-is-lowering-video-quality-for-unpopular-videos/')
KVAL = [('pod 45', 'below 45', -21), ('45 až 50', '45 to 50', -17), ('50 až 55', '50 to 55', -11), ('55 až 60', '55 to 60', -6), ('60 až 65', '60 to 65', -2), ('65 až 70', '65 to 70', 1), ('70 až 75', '70 to 75', 4), ('nad 75', 'over 75', 4)]

page('rozmazane-video',
     'Rozmazané video na Instagramu: proč a jak to opravit | Reklo',
     'Proč je video na Instagramu rozmazané, když v telefonu je ostré? Devět příčin s opravou, nastavení telefonu a kolik zhlédnutí horší obraz opravdu stojí.',
     'Rozmazané video na Instagramu a jak ho opravit',
     'Většinou za to nemůže telefon, ale cesta, kterou video prošlo. Někdo ho poslal přes WhatsApp, bylo naležato, nebo ho Instagram nahrál v úsporné kvalitě. Najděte si v tabulce svůj případ. A protože se tím dá strávit celé odpoledne, změřili jsme i to, jestli na tom vůbec záleží.',
     f'''<h2>Proč je rozmazané</h2>
{tab(('Co vidíte', 'Čím to je', 'Co s tím'), [('V telefonu ostré, na Instagramu ne', 'Aplikace nahrává v úsporné kvalitě', 'V nastavení otevřete Využití dat a kvalita médií a zapněte nahrávání v nejvyšší kvalitě'), ('Rozmazané už v telefonu', 'Přišlo přes WhatsApp nebo Messenger, ty video zmenší', 'Nechte si ho poslat jako dokument nebo přes sdílený disk'), ('Na počítači dobré, na výšku ne', 'Bylo naležato a zvětšilo se', 'Točte rovnou na výšku, 1080 krát 1920 bodů'), ('Rozmazané jen chvíli po zveřejnění', 'Instagram ho ještě zpracovává', 'Počkejte a otevřete ho za hodinu'), ('Rozmazané při pohybu', 'Málo světla, telefon snímá pomaleji', 'Jděte k oknu nebo přidejte lampu'), ('Ostré pozadí, rozmazaný člověk', 'Telefon zaostřil jinam', 'Podržte prst na obličeji, dokud se ostření nezamkne'), ('Mlha přes celý obraz', 'Špinavý objektiv', 'Otřete ho tričkem. Vážně'), ('Vybledlé nebo přepálené', 'Video je v HDR', 'V nastavení fotoaparátu vypněte video HDR'), ('Rozmazané titulky', 'Přidali jste je až po zmenšení', 'Titulky vkládejte do originálu a uložte ho v 1080p')])}
<p>Jedna příčina se opravit nedá. Šéf Instagramu Adam Mosseri v roce 2024 potvrdil, že videa, na která se skoro nikdo nedívá, přehrává aplikace v nižší kvalitě. Staré video tak může vypadat hůř než v den, kdy jste ho přidali. Když ho lidé začnou zase pouštět, ostrost se vrátí.</p>
<h2>Kolik zhlédnutí to stojí</h2>
{bars2([(a, v, '') for a, b, v in KVAL], 'cs', 'Zhlédnutí proti ostatním příspěvkům téhož profilu, 4,2 milionu videí z TikToku v USA. TikTok dává obrazu každého videa vlastní známku, jak ji počítá, nezveřejňuje. Polovina videí má 66 a víc.')}
<p>Opravdu špatný obraz znamená o pětinu míň zhlédnutí. Od průměrné kvality výš už se ale skoro nic nezmění: mezi běžným a špičkovým obrazem jsou čtyři procenta. Pár set korun za lampičku se tedy vyplatí, nový telefon kvůli Reels ne.</p>
<p>Berte to jako souvislost. Kdo si dá záležet na obraze, dá si nejspíš záležet i na tom, co točí.</p>
<h2>Nastavení, které stačí udělat jednou</h2>
{ol(['<b>Fotoaparát</b> nastavte na 1080p a 30 snímků za vteřinu. Instagram víc než 1080p stejně neukáže a menší soubor se nahraje spolehlivěji.', '<b>Video HDR</b> vypněte. Po nahrání se barvy často rozjedou.', '<b>Mřížku</b> zapněte, pomůže držet telefon rovně.', '<b>V Instagramu</b> zapněte nahrávání v nejvyšší kvalitě a nahrávejte přes wifi.', f'<b>Poměr stran</b> nechte 9 ku 16. Instagram chce {A(IG_KVALITA, "aspoň 30 snímků a 720 bodů")} na šířku, víc podrobností je v přehledu <a href="/rozmery-na-instagram-facebook-a-tiktok/">rozměrů</a>.'])}
<h2>Jak zaostřit video, které už máte</h2>
<p>Poctivě, moc to nejde. Rozmazaný pohyb nebo špatně zaostřený záběr žádná aplikace nevrátí, jen přidá kontrast na hranách. Umělá inteligence si detaily domyslí a u obličejů to bývá vidět. Zkuste tohle, v tomhle pořadí.</p>
{ol(['Sežeňte originál od toho, kdo točil. Vyřeší to víc případů než jakákoli aplikace.', 'V editoru přidejte doostření do dvaceti procent. Víc už dělá šum.', 'Záběr zmenšete a dejte ho do rámečku, pod něj nadpis. Malý obraz vypadá ostřeji.', 'Použijte z něj jednu nebo dvě vteřiny mezi dobrými záběry.', 'Když je to pořád bída, natočte to znovu. Trvá to kratší dobu než oprava.'])}
<h2>Jak točit, aby to bylo ostré</h2>
{ul(['Okno mějte za zády vy, ne ten, koho točíte.', 'Telefon opřete. Hrnek stačí, stativ je lepší.', 'Nezvětšujte prsty, udělejte dva kroky dopředu.', 'Přední kamera bývá horší než zadní. Otočte telefon a nechte se natočit.', 'Nahrajte si před záběrem tři vteřiny navíc, telefon mezitím zaostří.'])}''',
     [('Proč je moje video na Instagramu rozmazané, i když je v telefonu ostré?', 'Nejčastěji proto, že ho aplikace nahrála v úsporné kvalitě. Zapněte v nastavení nahrávání v nejvyšší kvalitě a nahrajte ho znovu přes wifi.'),
      ('Jaké rozlišení má mít Reel?', '1080 krát 1920 bodů, tedy na výšku, a aspoň 30 snímků za vteřinu.'),
      ('Vyplatí se točit ve 4K?', 'Jen když budete záběr ve střihu zvětšovat. Instagram ho stejně zmenší na 1080p.'),
      ('Jak zaostřit rozmazané video zdarma?', 'Doostření má každý editor v telefonu, zázrak ale nečekejte. Rozmazaný pohyb nespraví nic, pomůže jen originál nebo nový záběr.'),
      ('Ztratím s horší kvalitou dosah?', 'S opravdu špatnou ano, v datech asi o pětinu. Mezi běžným a špičkovým obrazem je rozdíl jen pár procent.')],
     videos=[], kind='navod', label='Rozmazané video', publish='2027-11-02', alt='en/why-are-my-instagram-videos-blurry',
     short=['Nejčastější příčina je úsporné nahrávání nebo video poslané přes WhatsApp.', 'Točte na výšku v 1080p, 30 snímků a bez HDR.', 'Špatný obraz stojí pětinu zhlédnutí, špičkový proti běžnému přidá čtyři procenta.', 'Rozmazaný pohyb nespraví žádná aplikace, sežeňte originál.'],
     rel=['rozmery-na-instagram-facebook-a-tiktok', 'jak-natocit-reklamu-na-mobil', 'jak-natocit-reels'])

page('why-are-my-instagram-videos-blurry',
     'Why Are My Instagram Videos Blurry? 9 Causes and Fixes | Reklo',
     'Your video is sharp on the phone but blurry on Instagram? Nine causes with fixes, the settings to change once, and what bad picture quality costs in views.',
     'Why are my Instagram videos blurry?',
     'It is usually not the phone, it is the road the video took. Somebody sent it through WhatsApp, it was horizontal, or Instagram uploaded it in data saver quality. Find your case in the table. And since this can eat a whole afternoon, we also measured whether it matters.',
     f'''<h2>What makes it blurry</h2>
{tab(('What you see', 'Why', 'What to do'), [('Sharp on the phone, blurry on Instagram', 'The app uploads in a lower quality', 'In settings open Data usage and media quality and turn on Upload at highest quality'), ('Blurry on the phone already', 'It came through WhatsApp or Messenger, which shrink videos', 'Ask for it as a document or through a shared drive'), ('Fine on a computer, bad when vertical', 'It was horizontal and got enlarged', 'Film vertically, 1080 by 1920 pixels'), ('Blurry only right after posting', 'Instagram is still processing it', 'Wait and open it in an hour'), ('Blurry when things move', 'Not enough light, so the phone shoots slower', 'Move to a window or add a lamp'), ('Sharp background, blurry person', 'The phone focused on the wrong thing', 'Hold your finger on the face until the focus locks'), ('Fog over everything', 'A dirty lens', 'Wipe it with your shirt. Really'), ('Washed out or too bright', 'The video is in HDR', 'Turn off HDR video in your camera settings'), ('Blurry captions', 'You added them after shrinking the video', 'Add them to the original and export in 1080p')])}
<p>One cause you cannot fix. In 2024 Instagram's head Adam Mosseri confirmed that the app plays videos that hardly anyone watches in lower quality. An old video may look worse than on the day you posted it. If people start watching it again, the sharpness comes back.</p>
<h2>What it costs in views</h2>
{bars2([(b, v, '') for a, b, v in KVAL], 'en', 'Views compared with other posts of the same profile, 4.2 million TikTok videos from the US. TikTok gives the picture of every video its own score and does not say how. Half of all videos score 66 or more.')}
<p>A really bad picture means a fifth fewer views. From average quality up, though, almost nothing changes: normal and excellent are four percent apart. A cheap lamp pays off, a new phone just for Reels does not.</p>
<p>Read this as a connection. People who care about the picture probably care about what they film, too.</p>
<h2>Settings you change once</h2>
{ol(['<b>Camera.</b> 1080p at 30 frames per second. Instagram does not show more than 1080p, and a smaller file uploads more reliably.', '<b>HDR video.</b> Off. Colors often go wrong after the upload.', '<b>Grid.</b> On, it helps you hold the phone straight.', '<b>Instagram.</b> Turn on Upload at highest quality and upload over Wi-Fi.', f'<b>Aspect ratio.</b> 9 by 16. Instagram asks for {A(IG_KVALITA, "at least 30 frames and 720 pixels")}, and our <a href="/en/social-media-image-sizes/">size guide</a> has the rest.'])}
<h2>Can you fix a blurry video?</h2>
<p>Honestly, not much. No app can bring back motion blur or a shot that was out of focus, it only adds contrast to the edges. AI tools guess the missing detail, and on faces it shows. Try this, in this order.</p>
{ol(['Get the original from whoever filmed it. That solves more cases than any app.', 'Add up to twenty percent sharpening in an editor. More than that turns into noise.', 'Make the shot smaller, put it in a frame and add a title below. A small picture looks sharper.', 'Use one or two seconds of it between good shots.', 'Still bad? Film it again. It takes less time than the repair.'])}
<h2>How to film it sharp</h2>
{ul(['Keep the window behind you, not behind the person you film.', 'Lean the phone on something. A mug works, a tripod is better.', 'Do not pinch to zoom, take two steps forward.', 'The front camera is usually worse than the back one. Turn the phone around and let someone film you.', 'Record three extra seconds before the action so the phone can focus.'])}''',
     [('Why is my Reel blurry on Instagram but clear on my phone?', 'Most often the app uploaded it in a lower quality. Turn on Upload at highest quality in settings and upload it again over Wi-Fi.'),
      ('What resolution should a Reel be?', '1080 by 1920 pixels, vertical, with at least 30 frames per second.'),
      ('Should I film in 4K?', 'Only if you plan to zoom in while editing. Instagram shrinks it to 1080p anyway.'),
      ('Why do my videos look blurry after a few months?', 'Instagram plays videos that few people watch in lower quality. Your file is fine, and the quality returns if the views do.'),
      ('Does bad quality hurt my reach?', 'Really bad quality does, by about a fifth in our data. Between a normal and an excellent picture the gap is a few percent.')],
     videos=[], kind='navod', label='Blurry videos', publish='2027-07-27', lang='en', alt='rozmazane-video',
     short=['The usual cause is a low upload quality or a video sent through WhatsApp.', 'Film vertically in 1080p, 30 frames, HDR off.', 'A bad picture costs a fifth of the views, an excellent one adds four percent.', 'No app fixes motion blur, so get the original.'],
     rel=['social-media-image-sizes', 'how-to-film-an-ad-on-your-phone', 'how-to-make-reels-for-business'])

# ------------------------------------------------------------------ nábor
NABOR = [('Něco vtipného', 'Something funny', 26, 30), ('Napsaný plat', 'The pay', 6, 17), ('Brigáda, studenti', 'Students, summer jobs', 0, 30), ('Otázka', 'A question', -4, 15), ('Výhody', 'Benefits', -10, 25), ('Jak se přihlásit', 'How to apply', -13, 16), ('„Náš tým“, „jsme rodina“', '"Our team", "we are family"', -17, 16)]

page('nabor-na-socialnich-sitich',
     'Nábor přes Facebook a Instagram: texty, videa a reklama | Reklo',
     'Jak hledat zaměstnance přes Facebook a Instagram. Generátor textu, sedm videí, která natočíte za odpoledne, nastavení reklamy a co říká 1 792 příspěvků.',
     'Nábor zaměstnanců přes Facebook a Instagram',
     'Dobrý kuchař inzeráty nečte, protože práci má. Na Instagramu ale večer je. Ukažte mu, kolik bude na výplatě, kdy bude doma a s kým stráví den. Text vám napíše generátor, videa natočíte za jedno odpoledne.',
     f'''<h2>Text náborového příspěvku</h2>
{nastroj('nabor', 'cs')}
<h2>Co v náboru zajímá lidi</h2>
{slova('cs', 1792, 849, *NABOR)}
<p>Náborových příspěvků je v datech málo, většina rozdílů proto může být náhoda. Jistý je jediný: řeči o skvělém týmu a druhé rodině zhlédnutí ubírají. Slyšel je každý a v každé práci. Napište radši něco, co jde ověřit.</p>
<h2>Co má příspěvek obsahovat</h2>
{tab(('Otázka', 'Slabá odpověď', 'Lepší odpověď'), [('Kolik', 'Atraktivní ohodnocení', '42 000 Kč čistého, výplata desátého'), ('Kdy', 'Pružná pracovní doba', 'Po až pá od sedmi do tří, víkendy volné'), ('Co', 'Rozmanitá práce', 'Snídaně pro padesát lidí a polední menu'), ('S kým', 'Mladý kolektiv', 'Tři lidé v kuchyni, šéfkuchař je tu osm let'), ('Jak se ozvat', 'Životopis a motivační dopis', 'Napište sem „kuchyň“, zavoláme')])}
<p>Životopis chtějte až potom. Kdo se dívá na telefonu v tramvaji, ten ho po ruce nemá a zítra už na vás zapomene.</p>
<h2>Sedm videí za jedno odpoledne</h2>
{reely([('Výplata na obrazovce', 'Částka velkým písmem', 'Co za ni člověk dělá, tři záběry', 'Kam napsat'), ('Směna za třicet vteřin', 'Klíč v zámku v sedm ráno', 'Pět okamžiků ze dne', 'Zhasnuto a hodina odchodu'), ('Proč jsem zůstal', 'Kolega a kolik let tu je', 'Jedna historka, žádná chvála', 'Volné místo vedle něj'), ('Co u nás nenajdete', '„Přesčasy bez zaplacení.“', 'Tři věci, které ostatní dělají a vy ne', 'Koho hledáte'), ('Prázdné místo', 'Zástěra na věšáku', 'Kdo ji nosil a proč odešel', 'Komu by slušela'), ('První den', 'Nový člověk ve dveřích', 'Co se naučil do oběda', 'Oběd s ostatními'), ('Cedule v ruce', 'Dva lidé a papír', 'Co hledáte, pár slov', 'Druhý papír s platem')], True)}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('nabor', 'cs', [('Papír a fixa', 'Dva lidé z tetovacího studia drží v ruce cedule s tím, koho hledají. Sedm vteřin a dva miliony zhlédnutí.', [0]), ('Mluví vážně, vzadu se děje něco jiného', 'Vedoucí kina čte z desek, koho nabírá. Personál se za ním zatím šermuje košťaty.', [1]), ('Vtip na videu, nábor v popisku', 'Dva lidé z prodejny zmrzliny drží cedule s nápisy „momentálně jsme“ a „nezadaní“. O volném místě mluví až popisek.', [2])])}
<h2>Reklama na nábor</h2>
{ul(['<b>Okruh, ze kterého se dá dojíždět.</b> Deset až patnáct kilometrů, ve městě míň.', '<b>Cíl zprávy nebo krátký formulář.</b> Jméno, telefon, odkdy můžete. Víc ne.', '<b>Dvě stě korun denně a dva týdny.</b> Potom porovnejte, kolik vás stála jedna odpověď a kolik by stál inzerát na pracovním portálu.', f'<b>Zvláštní kategorie.</b> Pracovní nabídky mají u Mety {A(META_PRAVIDLA, "přísnější pravidla")}. V USA, Kanadě a části Evropy se musí označit a potom nejde cílit podle věku ani pohlaví.', '<b>Nikoho nevylučujte.</b> Inzerát nesmí hledat ženu do třiceti. Zákon o zaměstnanosti to zakazuje a hrozí za to pokuta.'])}
<p>Jak kampaň založit, popisuje návod na <a href="/jak-udelat-reklamu-na-facebooku/">reklamu na Facebooku</a>.</p>
<h2>Koho oslovit zadarmo</h2>
{ol(['<b>Stálé zákazníky.</b> Příběh „znáte někoho?“ a odměna, když ho přivedou.', '<b>Bývalé kolegy.</b> Napište jim. Kdo odešel v dobrém, ten se někdy i vrátí, nebo o někom ví.', '<b>Místní skupiny.</b> Jeden příspěvek s platem, pod ním odpovídejte na všechno.', '<b>Dveře.</b> Cedule s QR kódem, který otevře zprávu, ne web.'])}
<!--videa-->''',
     [('Mám do náboru napsat plat?', 'Ano. Ušetříte si pohovory s lidmi, kterým by nestačil, a ozvou se ti, kteří mají dnes míň.'),
      ('Jak hledat zaměstnance na Facebooku zdarma?', 'Přes stálé zákazníky, místní skupiny a vlastní profil. Příspěvek s platem a jednou větou, jak se ozvat, stačí.'),
      ('Kolik stojí náborová reklama?', 'Začněte s dvěma stovkami denně na čtrnáct dní. Cena za jednoho zájemce se podle oboru a města hodně liší, spočítejte si ji z vlastních čísel.'),
      ('Funguje nábor na TikToku?', 'Na brigády a místa pro mladší lidi ano, na TikToku je v Česku přes dva miliony dospělých. Video může být stejné jako na Instagram.')],
     videos=['nabor'], kind='navod', label='Nábor na sítích', publish='2027-10-19', alt='en/were-hiring-post',
     short=['Napište plat, směny a jak se ozvat. Životopis až potom.', 'Řeči o skvělém týmu zhlédnutí ubírají.', 'Natočte skutečnou směnu za třicet vteřin.', 'Reklamu pusťte na okruh, ze kterého se dá dojíždět.'],
     rel=['scenar-k-reklame', 'jak-udelat-reklamu-na-facebooku', 'reklama-na-instagramu'])

page('were-hiring-post',
     'We’re Hiring Post: Examples, Captions and a Free Generator | Reklo',
     'Write a "we’re hiring" post in a minute with a free generator. Real examples that took off, seven video ideas, captions to copy and what 1,792 posts show.',
     '"We’re hiring" posts that people answer',
     'A good cook does not read job ads, because she has a job. She does scroll Instagram at night. Show her what lands in her account, when she gets home and who she will spend the day with. The generator writes the text, and you can film the videos in one afternoon.',
     f'''<h2>Write your hiring post</h2>
{nastroj('nabor', 'en')}
<h2>What people care about</h2>
{slova('en', 1792, 849, *NABOR)}
<p>There are few hiring posts in the data, so most of these gaps could be luck. One is not: talk about a great team and a second family costs views. Everybody has heard it at every job. Say something people can check instead.</p>
<h2>What the post should say</h2>
{tab(('Question', 'Weak answer', 'Better answer'), [('How much', 'Competitive pay', '$22 an hour plus tips, paid every Friday'), ('When', 'Flexible schedule', 'Monday to Friday, 7 to 3, weekends off'), ('What', 'A fast-paced environment', 'Breakfast for fifty and a short lunch menu'), ('Who with', 'A great team', 'Three people in the kitchen, the chef has been here eight years'), ('How to apply', 'Resume and cover letter', 'Send us the word "kitchen" and we will call')])}
<p>Ask for the resume later. Someone watching on the bus does not have it at hand and will forget you by tomorrow. Some states, including California, Colorado, Illinois and New York, also require a pay range in many job ads, so check yours.</p>
<h2>Seven videos in one afternoon</h2>
{reely([('The pay on screen', 'The number in big type', 'What people do for it, three shots', 'Where to write'), ('A shift in thirty seconds', 'A key in the lock at seven', 'Five moments of the day', 'Lights off and the time you leave'), ('Why I stayed', 'A coworker and how long they have been here', 'One story, no praise', 'The empty spot next to them'), ('What you won\'t find here', '"Unpaid overtime."', 'Three things others do and you don\'t', 'Who you need'), ('The empty spot', 'An apron on a hook', 'Who wore it and why they left', 'Who it might fit'), ('Day one', 'A new person at the door', 'What they learned before lunch', 'Lunch with everybody'), ('A sign in your hand', 'Two people and a sheet of paper', 'What you need, a few words', 'A second sheet with the pay')], False)}
<h2>Hiring posts that took off</h2>
<p>{UKAZKY['en']}</p>
{hity('nabor', 'en', [('Paper and a marker', 'Two people from a tattoo shop hold up signs saying who they need. Seven seconds and two million views.', [0]), ('Serious in front, chaos behind', 'A movie theater manager reads the opening from a clipboard while the staff fights with brooms behind him.', [1]), ('A joke on video, the job in the caption', 'Two ice cream servers hold signs that read "We are currently" and "single". Only the caption mentions the job.', [2])])}
<h2>Captions to copy</h2>
{copylist(['Line cook, $22 an hour, weekends off. The hard part is the coffee machine.', 'We need one more person who shows up on time and laughs at bad jokes.', 'Our dishwasher got into college. We are proud and we are panicking.', 'Know someone who hates their job? Send them this.', 'Monday to Friday, 7 to 3. You will be home before the kids.', 'No cover letter. Send us the word "job" and we will call you.', 'Part-time, Thursday to Saturday, 5 to 10 PM, tips the same night.', 'We trained our last three people from zero. You could be the fourth.'], 'en')}
<h2>Ads for hiring</h2>
{ul(['<b>A radius people can commute from.</b> Ten miles, less in a city.', '<b>Messages or a short form.</b> Name, phone, start date. Nothing else.', '<b>$10 a day for two weeks.</b> Then compare what one reply cost with the price of a job board.', f'<b>The special category.</b> In the US and Canada, Meta makes you {A(META_PRAVIDLA, "mark job ads")}, and you cannot target by age or gender. That is also what the law expects.'])}
<p>Our guide on <a href="/en/how-to-make-a-facebook-ad/">making a Facebook ad</a> shows how to set it up.</p>''',
     [('How do you write a we’re hiring post?', 'Say who you need, the pay, the hours and one way to reach you. Add one thing other employers do not offer. The generator above does it for you.'),
      ('Should I put the pay in the post?', 'Yes. You skip interviews with people it would not suit, and some states require it.'),
      ('Where should a small business post jobs for free?', 'On your own profile, in local Facebook groups and in stories for your regulars, who often know someone.'),
      ('What hashtags should I use for hiring?', 'One with your city and one with the trade are enough. The pay in the first line does more work than any hashtag.')],
     videos=[], kind='navod', label='We’re hiring posts', publish='2027-11-09', lang='en', alt='nabor-na-socialnich-sitich',
     short=['Give the pay, the hours and one way to reach you.', 'Talk about a great team costs views.', 'Film a real shift in thirty seconds.', 'Target ads by commute, not by age.'],
     rel=['instagram-captions-for-business', 'how-to-make-a-facebook-ad', 'video-script-examples'])

# ------------------------------------------------------------------ otevření
OTEV = [('Zkušební provoz, soft opening', 'A soft opening', 25, 12), ('Konkrétní datum', 'The exact date', 17, 9), ('Fronta, plno, vyprodáno', 'A line, packed, sold out', 15, 13), ('Něco vtipného', 'Something funny', 13, 12), ('Cena', 'A price', 12, 9), ('Splněný sen, poděkování', 'A dream come true, thank you', 3, 8), ('„Slavnostní otevření“', '"Grand opening"', 2, 6), ('„Brzy otevíráme“', '"Coming soon"', -1, 5), ('„Už je otevřeno“', '"Now open"', -1, 7), ('Něco zdarma', 'Something free', -7, 9), ('Stavba a příprava', 'Construction', -11, 18), ('„Nová pobočka“', '"New location"', -19, 7), ('Soutěž o ceny', 'A giveaway', -21, 15)]

page('otevreni-provozovny',
     'Otevření provozovny: jak na sebe upozornit a co psát | Reklo',
     'Plán propagace otevření podle data ke stažení, co podle 14 781 příspěvků přidává zhlédnutí, nápady na první týden a texty ke zkopírování. Bez soutěží.',
     'Otevření provozovny: jak o sobě dát vědět',
     'Otevíráte jen jednou a nová místa lidi zajímají, příspěvky o nich posílají dál o 46 procent častěji než ostatní. Pozornost přidá datum, cena a fronta před dveřmi, ne soutěž o ceny. Zadejte, kdy otevíráte, a dostanete plán.',
     f'''<h2>Plán podle data otevření</h2>
{nastroj('akce', 'cs', {'t': 'otevreni'})}
<h2>O čem psát před otevřením a po něm</h2>
{slova('cs', 14781, 8736, *OTEV)}
<p>Nejvíc táhne zkušební provoz. Lidé rádi vidí něco dřív než ostatní a vy za ten večer zjistíte, že nestíhá myčka. Slova nová pobočka naopak zajímají hlavně vás. Pro člověka ze sousedství to není pobočka, je to nová kavárna v jeho ulici.</p>
<h2>Než odemknete</h2>
{ol(['<b>Mapy Google a Firmy.cz.</b> Založte firmu, jakmile máte adresu, a zadejte datum otevření. Ověření někdy trvá i týdny. Z Firmy.cz se ukážete i na Mapy.com.', '<b>Instagram a Facebook.</b> Devět příspěvků předem, ať profil nevypadá prázdně. Jak na to, je u <a href="/firemni-instagram/">firemního Instagramu</a>.', '<b>Výloha.</b> Datum, co tu bude, a QR kód. Kolem chodí víc lidí, než uvidí vaše první video.', '<b>Sousedi.</b> Obejděte je osobně a pozvěte na zkušební večer.', '<b>Zkušební provoz.</b> Dvacet lidí, zkrácená nabídka, natočte jejich první sousto nebo první účes.'])}
<h2>Co točit</h2>
{reely([('Co tu bývalo', 'Fotka místa před rokem', 'Vyklizení, malování, první stůl', 'Dveře a datum'), ('Klíče', 'Ruka a zámek', 'První pohled dovnitř', 'Rozsvítí se'), ('Kolik to stálo nervů', 'Účet nebo výkres', 'Tři věci, které se pokazily', 'Stejně otevíráme v pátek'), ('Co si dáte první', 'Prázdný pult', 'Tři věci z nabídky s cenou', 'Pult plný'), ('První zákazník', 'Dveře zevnitř', 'Kdo přišel a co si dal', 'Účtenka číslo jedna'), ('Fronta', 'Pohled z okna', 'Tváře čekajících, když souhlasí', 'Kdy bývá klid')], True)}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('otevreni', 'cs', [('Vejděte dovnitř', 'Holičství v Houstonu ukázalo, jaké to je projít dveřmi. V popisku nabídlo novým zákazníkům střih zdarma v úterý a ve středu, tedy ve dnech, kdy bývá prázdno.', [0]), ('Pojďte si sednout ven', 'Bar v růžovém domě oznámil, že otevírá venkovní stoly. Třináct vteřin a žádné přání k jaru.', [1]), ('Kebab za dolar', 'Jedna cena na jeden den. Celá pozvánka je v ní.', [2])])}
<h2>Reklama na otevření</h2>
{ul(['<b>Okruh dva až pět kilometrů.</b> Na nové místo se nejezdí přes půl města, chodí se tam z práce.', '<b>Začněte tři týdny předem</b> a nejvíc utraťte v posledním a prvním týdnu.', '<b>Nešetřete na druhém týdnu.</b> Zvědavci přijdou sami, ti ostatní potřebují připomenout.', '<b>Slevu na první nákup dejte jen tam, kde se lidé vracejí.</b> Kolik vás stojí, ukáže <a href="/sleva-nebo-cena-v-reklame/">kalkulačka slev</a>.'])}
<h2>Texty ke zkopírování</h2>
{copylist(['Otevíráme v pátek v osm. Kafe bude, na lampy ještě čekáme.', 'Bývala tu trafika. Od středy tu bude chleba.', 'Dneska zkoušíme nanečisto. Kdo jde kolem, ať zaklepe.', 'První zákazník: pan Dvořák, dvě housky a rada, ať přitlačíme na sůl.', 'Otevřeno od úterý do soboty, 9 až 18. V pondělí spíme.', 'Slíbili jsme září. Je říjen. Ale podlaha je krásná.', 'Vchod je z boku, nápis přijde příští týden.', 'Děkujeme za první týden. Došly nám hrnky.'], 'cs')}
<h2>Když se otevření posune</h2>
<p>Posune se skoro vždycky, tak s tím počítejte. Datum zveřejněte až ve chvíli, kdy máte povolení a hotovou elektřinu. A když to nevyjde, řekněte proč. Video o tom, že hygiena chce ještě jedno umyvadlo, bude mít víc sympatií než slavnostní stříhání pásky.</p>''',
     [('Kdy začít s propagací nové provozovny?', 'Šest týdnů předem založte profily a mapy, čtyři týdny předem dejte první video a tři týdny předem pusťte reklamu.'),
      ('Vyplatí se soutěž k otevření?', 'Podle dat spíš ne. Příspěvky o otevření se soutěží měly o pětinu míň zhlédnutí než ostatní a přilákají lidi, kteří chtějí jen výhru.'),
      ('Co je zkušební provoz?', 'Jeden nebo dva večery před otevřením pro pozvané, se zkrácenou nabídkou. Vyzkoušíte si provoz a máte co natočit.'),
      ('Kolik dát do reklamy na otevření?', 'Na okolí stačí dvě stě až tři sta korun denně od třetího týdne před otevřením do druhého týdne po něm.')],
     videos=[], kind='navod', label='Otevření provozovny', publish='2027-11-16', alt='en/grand-opening-marketing-ideas',
     short=['Nová místa lidé posílají dál o 46 procent častěji.', 'Zhlédnutí přidává zkušební provoz, datum, fronta a cena. Soutěž ubírá.', 'Mapy a profily založte šest týdnů předem.', 'Na druhém týdnu nešetřete, zvědavci přijdou i bez reklamy.'],
     rel=['firemni-instagram', 'jak-propagovat-udalost', 'co-funguje-mistnim-firmam-na-socialnich-sitich'])

page('grand-opening-marketing-ideas',
     'Grand Opening Marketing Ideas and a Plan by Date | Reklo',
     'Enter your opening date and get a promotion plan. What 14,781 opening posts show, six videos to film, captions to copy and why a giveaway is a weak idea.',
     'Grand opening marketing ideas',
     'You only open once, and people love new places. They share posts about them 46 percent more often than other posts. What brings attention is a date, a price and a line at the door, not a giveaway. Enter your opening date and you get a plan.',
     f'''<h2>Your plan by opening date</h2>
{nastroj('akce', 'en', {'t': 'otevreni'})}
<h2>What to talk about</h2>
{slova('en', 14781, 8736, *OTEV)}
<p>A soft opening pulls the most. People love to see something before everyone else, and you find out that night that the dishwasher cannot keep up. The words "new location" mostly matter to you. For someone around the corner it is not a location, it is a new cafe on their street.</p>
<h2>Before you unlock the door</h2>
{ol(['<b>Google Maps.</b> Create your Business Profile as soon as you have an address and set the opening date. Verification can take weeks.', '<b>Instagram and Facebook.</b> Post nine times before you open, so the profile does not look empty.', '<b>The window.</b> The date, what is coming and a QR code. More people walk past than will see your first video.', '<b>The neighbors.</b> Visit them in person and invite them to a trial night.', '<b>The soft opening.</b> Twenty people, a short menu, and you film their first bite or first haircut.'])}
<h2>What to film</h2>
{reely([('What it used to be', 'A photo of the place a year ago', 'Clearing out, painting, the first table', 'The door and the date'), ('The keys', 'A hand and a lock', 'The first look inside', 'The lights come on'), ('What went wrong', 'A bill or a floor plan', 'Three things that broke', 'We open on Friday anyway'), ('What to order first', 'An empty counter', 'Three items with prices', 'A full counter'), ('Customer number one', 'The door from inside', 'Who came and what they got', 'Receipt 0001'), ('The line', 'The view from the window', 'Faces of people waiting, if they agree', 'When it is quiet')], False)}
<h2>What took off for other businesses</h2>
<p>{UKAZKY['en']}</p>
{hity('otevreni', 'en', [('Walk through the door', 'A Houston barbershop showed what it is like to walk in. The caption offers new clients free haircuts on Tuesdays and Wednesdays, the days when chairs are empty.', [0]), ('Come and sit outside', 'A bar in a pink house announced its outdoor seating. Thirteen seconds and no greeting for the season.', [1]), ('A one-dollar kebab', 'One price on one day. That is the whole invitation.', [2])])}
<h2>Ads for a grand opening</h2>
{ul(['<b>One to three miles.</b> Nobody crosses town for a new place, they stop by on the way home.', '<b>Start three weeks ahead</b> and spend the most in the last week before and the first week after.', '<b>Keep money for week two.</b> The curious come on their own, everyone else needs a reminder.', '<b>A first-visit discount only works where people come back.</b> Our <a href="/en/how-to-announce-a-sale-on-social-media/">discount calculator</a> shows what it costs.'])}
<h2>Captions to copy</h2>
{copylist(['We open Friday at 8. The coffee is ready, the lamps are still in a truck.', 'This used to be a phone store. Starting Wednesday, it is bread.', 'Trial run today. If you walk by, knock.', 'Customer number one: Mr. Diaz, two rolls and a note to use more salt.', 'Tuesday to Saturday, 9 to 6. On Mondays we sleep.', 'We promised September. It is October. The floor is beautiful, though.', 'The entrance is on the side, the sign comes next week.', 'Thank you for week one. We ran out of mugs.'], 'en')}
<h2>When the opening slips</h2>
<p>It almost always does, so plan for it. Publish the date only when you have your permits and working power. If it still slips, say why. A video about the inspector who wants one more sink will win more hearts than a ribbon cutting.</p>''',
     [('How do I promote a grand opening?', 'Set up maps and profiles six weeks ahead, post the first video four weeks ahead, run ads three weeks ahead and invite the neighbors to a soft opening.'),
      ('Is a grand opening giveaway worth it?', 'Probably not. Opening posts with a giveaway got a fifth fewer views than the rest, and they attract people who only want the prize.'),
      ('What is a soft opening?', 'One or two evenings before the real one, for invited guests and with a short menu. You test everything and get something to film.'),
      ('How much should I spend on ads?', 'For a neighborhood place, $10 to $15 a day from three weeks before to two weeks after is a sensible start.')],
     videos=[], kind='navod', label='Grand opening', publish='2027-11-23', lang='en', alt='otevreni-provozovny',
     short=['People share posts about new places 46 percent more often.', 'A soft opening, a date, a line and a price add views. A giveaway takes them away.', 'Set up maps and profiles six weeks ahead.', 'Save part of the budget for week two.'],
     rel=['how-to-promote-an-event-on-social-media', 'instagram-post-ideas-for-business', 'what-works-for-local-businesses-on-social-media'])

# ------------------------------------------------------------------ co lidé posílají dál a ukládají
F2 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'sdileni.json'), encoding='utf-8'))
TM = {'navod': ('Návod, jak na to', 'How-to'), 'recept': ('Recept', 'Recipe'), 'tip': ('Tip', 'Tip'), 'odpoved': ('Odpověď na komentář', 'Reply to a comment'), 'vtip': ('Vtip', 'Joke'), 'seznam': ('Seznam, pět věcí', 'List, five things'), 'kam_jit': ('Tip, kam jít', 'Where to go'), 'otevreni': ('Otevření nového místa', 'A new place opening'), 'cena': ('Cena v popisku', 'A price in the caption'), 'vztahy': ('Partner, máma, kamarádka', 'Partner, mom, best friend'), 'otazka': ('Otázka', 'Question'), 'soutez': ('Soutěž o ceny', 'Giveaway'), 'tag': ('„Pošlete to někomu“', '"Send this to someone"'), 'ulozte': ('„Uložte si to“', '"Save this"'), 'zvire': ('Zvíře', 'Pets'), 'deti': ('Děti', 'Kids'), 'pribeh': ('Vyprávění', 'Storytime'), 'emoce': ('Pláč, hrdost, dojetí', 'Tears, pride'), 'sleva': ('Sleva', 'Discount'), 'varovani': ('Varování', 'Warning'), 'asmr': ('Zvuk práce, ASMR', 'ASMR, satisfying'), 'cviceni': ('Cvičení', 'Workout'), 'pred_po': ('Proměna před a po', 'Before and after'), 'sledujte': ('„Sledujte nás“', '"Follow us"'), 'vyroci': ('Výročí', 'Anniversary'), 'akce': ('Akce, vstupenky', 'Events, tickets')}


def zeb(l, co, kolik=99, jen=None):
    r = sorted(((TM[k][0 if l == 'cs' else 1], F2[k][co][0], f'± {F2[k][co][1]}', F2[k][co][1]) for k in TM if not jen or k in jen), key=lambda x: -x[1])
    return bars2(r[:kolik] if kolik > 0 else r[kolik:], l)


def dvoje(l, co, nahore, dole):
    r = sorted(((TM[k][0 if l == 'cs' else 1], F2[k][co][0], f'± {F2[k][co][1]}', F2[k][co][1]) for k in TM), key=lambda x: -x[1])
    return bars2(r[:nahore] + r[-dole:], l)


page('co-lide-sdileji-a-ukladaji',
     'Co lidé na sítích posílají dál a co si ukládají: změřeno | Reklo',
     'Na 2,5 milionu příspěvků jsme změřili, co lidé posílají dál, co si ukládají a co komentují. Otevření nového místa +46 % sdílení, recept +54 % uložení.',
     'Co lidé posílají dál a co si ukládají',
     'Srdíčko nic nestojí. Když ale někdo vaše video pošle kamarádce, získáte nového diváka, a když si ho uloží, vrátí se k němu. Změřili jsme 2,5 milionu příspěvků a vyšlo, že jsou to dvě úplně jiné věci. Recepty si lidé ukládají, vtipy posílají a na soutěž se přijdou jen podepsat.',
     f'''<h2>Co lidé posílají dál</h2>
{dvoje('cs', 'sdil', 9, 4)}
<p>Vedou věci, které má smysl udělat ve dvou: jít do nového podniku, na koncert, zasmát se stejnému vtipu. Věta „pošlete to někomu“ pomáhá taky, jenže zároveň stojí dosah, příspěvky s ní měly o desetinu míň zhlédnutí. Lepší je natočit něco, u čeho si člověk na někoho vzpomene sám.</p>
<h2>Co si ukládají</h2>
{dvoje('cs', 'uloz', 9, 4)}
<p>Tady rozhoduje, jestli se to bude hodit později. Recept, návod, seznam míst na víkend. Zvláštní případ jsou videa o zvuku práce. Mají o 19 procent víc zhlédnutí než jiné příspěvky, ale lidé se podívají a jdou dál.</p>
<h2>Co komentují</h2>
{dvoje('cs', 'kom', 7, 4)}
<p>Soutěž komentáře nasbírá, protože je to podmínka. Mnohem cennější jsou ty pod odpovědí na dotaz nebo pod osobním příběhem, tam si lidé opravdu povídají. U tipů, kam jít, a u návodů bývá ticho a nevadí to, místo komentáře si je lidé uložili.</p>
<h2>Co s tím</h2>
{tab(('Co potřebujete', 'Co točit', 'Čeho si všímat'), [('Nové lidi', 'Nové místo, akce, vtip z oboru, tip na výlet s vámi uprostřed', 'Počtu odeslání'), ('Aby se vrátili', 'Návod, recept, seznam, ceník, co si připravit', 'Počtu uložení'), ('Rozhovor a důvěru', 'Odpověď na dotaz, příběh zakázky, otázku, na kterou jde odpovědět slovem', 'Zpráv a komentářů'), ('Objednávky', 'Cenu a jak se objednat, nejlíp jako reklamu', 'Kliknutí a tržeb')])}
<h2>Jak to napsat, aby to šlo uložit</h2>
{ul(['<b>Vejde se to na jednu obrazovku.</b> Poslední záběr ať je celý seznam pohromadě.', '<b>Číslo v titulku.</b> „Pět věcí, které si vzít k zubaři.“', '<b>Karusel místo videa.</b> V receptu se listuje líp, než se přetáčí.', '<b>Jedna věta na konci.</b> „Uložte si to na jaro.“ Uložení přidá skoro polovinu a zhlédnutí nesebere.'])}
<h2>Jak to napsat, aby to šlo poslat</h2>
{ul(['<b>Oslovte dvojici.</b> „Tohle udělá ten, kdo vždycky chodí pozdě.“', '<b>Dejte důvod se sejít.</b> Místo, den a kolik to stojí.', '<b>Dvacet vteřin stačí.</b> Dlouhé video nikdo neposílá s poznámkou, ať vydrží do konce.', '<b>První záběr musí dávat smysl i bez zvuku.</b> Ve zprávě se otevře potichu.'])}
<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné databáze TikTok-10M, tedy z příspěvků z let 2022 až 2025, u kterých autor označil místo ve Spojených státech. Nechali jsme si ty s aspoň dvěma tisíci zhlédnutími, starší než týden a od profilů, které jich mají nejméně osm. Zbylo 2 498 343 příspěvků od 107 079 profilů.</p>
<p>U každého jsme spočítali uložení, odeslání a komentáře na jedno zhlédnutí. Příspěvky na dané téma jsme potom porovnali s ostatními příspěvky téhož profilu, aby velké účty nepřebily malé. Téma poznáme podle slov v popisku.</p>
<p>Čísla ukazují souvislost, ne příčinu. Jsou z TikToku a z Ameriky, Instagram takhle velkou databázi nemá. Víc je na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>.</p>''',
     [('Co je důležitější, sdílení, nebo uložení?', 'Záleží, co chcete. Odeslání přivede nové lidi, uložení vrátí ty, kdo vás už viděli. Srdíčka říkají ze všeho nejmíň.'),
      ('Pomáhají uložení dosahu?', 'Instagram je mezi signály uvádí. Nejvíc ale podle svého šéfa hledí na dobu sledování, srdíčka a u cizích lidí na odeslání.'),
      ('Kolik sdílení je hodně?', 'Podívejte se na svoje poslední příspěvky a spočítejte, kolik jich připadá na tisíc zhlédnutí. Dobrý je dvojnásobek toho, co míváte.'),
      ('Mám psát „pošlete to kamarádovi“?', 'Jen občas. Sdílení to zvedne asi o třetinu, zhlédnutí ale ubere desetinu.')],
     videos=[], kind='studie', label='Co lidé sdílejí a ukládají', publish='2027-12-07', alt='en/what-people-share-and-save',
     short=['Dál lidé posílají nová místa, vtipy, akce a tipy, kam jít.', 'Ukládají si recepty, návody, seznamy a místa na později.', 'Soutěž nasbírá komentáře, ale ne zájem.', 'Rozhodněte se předem, co z toho má příspěvek přinést.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'algoritmus-instagramu', 'karusel-na-instagramu'])

page('what-people-share-and-save',
     'What People Share and Save on Social Media: 2.5M Posts | Reklo',
     'We measured 2.5 million posts to see what people share, save and comment on. New places get 46 percent more shares, recipes 54 percent more saves.',
     'What people share and what they save',
     'A like costs nothing. But when someone sends your video to a friend you get a new viewer, and when they save it they come back. We measured 2.5 million posts, and these turned out to be two different things. People save recipes, share jokes and comment on giveaways only because they have to.',
     f'''<h2>What people share</h2>
{dvoje('en', 'sdil', 9, 4)}
<p>Things that take two win: going to a new place or a concert, laughing at the same joke. The line "send this to someone" helps too, but it costs reach, since posts with it got a tenth fewer views. Better to film something that makes people think of a friend on their own.</p>
<h2>What people save</h2>
{dvoje('en', 'uloz', 9, 4)}
<p>Here it matters whether it will be useful later. A recipe, a how-to, a list of places for the weekend. Videos about the sound of work are a special case. They get 19 percent more views than other posts, but people watch and move on.</p>
<h2>What people comment on</h2>
{dvoje('en', 'kom', 7, 4)}
<p>A giveaway collects comments because the rules ask for them. The ones under an answer or a personal story are worth far more, because people really talk there. Posts about where to go and how-tos are quiet, and that is fine. People saved them instead.</p>
<h2>What to do with it</h2>
{tab(('What you need', 'What to film', 'What to watch'), [('New people', 'A new place, an event, a joke about your trade, a trip with you in the middle', 'Shares'), ('People coming back', 'A how-to, a recipe, a list, prices, what to prepare', 'Saves'), ('Trust and conversation', 'An answer, the story of a job, a question people can answer in a word', 'Messages and comments'), ('Orders', 'The price and how to order, best as an ad', 'Clicks and sales')])}
<h2>How to make it worth saving</h2>
{ul(['<b>Fit it on one screen.</b> End with the whole list together.', '<b>Put a number in the title.</b> "Five things to bring to the dentist."', '<b>Use a carousel instead of a video.</b> Swiping through a recipe beats rewinding it.', '<b>One line at the end.</b> "Save this for spring." It adds almost half as many saves and takes no views away.'])}
<h2>How to make it worth sharing</h2>
{ul(['<b>Talk to a pair.</b> "This is what the friend who is always late does."', '<b>Give people a reason to meet.</b> A place, a day and a price.', '<b>Twenty seconds is enough.</b> Nobody sends a long video with a note to hang in there.', '<b>Make the first shot work on mute.</b> In a message it opens silently.'])}
<h2>How we measured it</h2>
<p>We used the public TikTok-10M database: posts from 2022 to 2025 whose authors tagged a place in the United States. We kept those with at least two thousand views, older than a week and from profiles with eight or more of them. That left 2,498,343 posts from 107,079 profiles.</p>
<p>For each post we counted saves, shares and comments per view. Then we compared posts on a topic with other posts of the same profile, so big accounts do not drown out small ones. We recognize the topic by words in the caption.</p>
<p>The numbers show a connection, not a cause. They come from TikTok in the US, because there is no public Instagram database of this size. There is more on the page about <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>.</p>''',
     [('What matters more, shares or saves?', 'It depends on what you want. Shares bring new people, saves bring back those who have seen you. Likes tell you the least.'),
      ('Do saves help reach?', 'Instagram lists them among its signals. According to its head, watch time and likes matter most, and shares when it shows a post to strangers.'),
      ('How many shares is a lot?', 'Look at your recent posts and count shares per thousand views. Twice your usual number is good.'),
      ('Should I write "send this to a friend"?', 'Once in a while. It raises shares by about a third but costs a tenth of the views.')],
     videos=[], kind='studie', label='What people share and save', publish='2027-12-14', lang='en', alt='co-lide-sdileji-a-ukladaji',
     short=['People share new places, jokes, events and tips on where to go.', 'They save recipes, how-tos, lists and places for later.', 'A giveaway collects comments, not interest.', 'Decide in advance what a post should bring you.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'instagram-carousel', 'instagram-post-ideas-for-business'])

# ------------------------------------------------------------------ výročí firmy
page('vyroci-firmy',
     'Výročí firmy: nápady na oslavu, texty a co dát na sítě | Reklo',
     'Výročí firmy pro malé podniky: plán oslavy podle data, texty na pozvánku a příspěvek k 5, 10, 20 i 30 letům, dárky pro zákazníky a co podle dat zapadne.',
     'Výročí firmy: jak ho oslavit a co o něm napsat',
     'Kulaté výročí zajímá hlavně ty, kdo vás už znají. Příspěvky s poděkováním a výročím měly u místních firem o 12 procent míň zhlédnutí než ostatní. Nečekejte tedy od něj nové zákazníky. Je to ale nejlepší záminka, jak poděkovat těm stálým a pozvat je zpátky.',
     f'''<h2>Plán podle data</h2>
{nastroj('akce', 'cs', {'t': 'vyroci'})}
<h2>Co ukazují data</h2>
<p>Zhlédnutí výročí ubírá, zato srdíček dostává o 6 procent a komentářů o 10 procent víc. Vidí ho tedy míň cizích lidí a víc těch, kteří vás mají rádi. Podle toho ho pište: osobně, konkrétně a bez korporátního „u příležitosti významného jubilea“.</p>
<p class="note">Zhlédnutí u 3 121 příspěvků od 1 247 místních firem, srdíčka a komentáře u 7 604 příspěvků všech tvůrců, na stejný počet zhlédnutí. TikTok v USA, 2022 až 2025. Mezi všemi tvůrci jsou i výročí párů.</p>
<h2>Nápady na oslavu, které zvládne malá firma</h2>
{tab(('Co', 'Kolik to stojí', 'Proč to lidi potěší'), [('Ceny z prvního dne', 'Rozdíl v marži za jeden den', 'Pamětníci je poznají a mladší nevěří vlastním očím'), ('Zeď fotek zákazníků', 'Tisk fotek', 'Každý se přijde najít'), ('První účtenka v rámečku', 'Nic', 'Je na ní, za kolik byl tenkrát rohlík'), ('Káva pro každého, kdo řekne, odkdy k vám chodí', 'Jedna káva', 'Získáte historky na celý rok'), ('Den otevřených dveří', 'Půl dne práce', 'Lidé uvidí, kam se běžně nesmí'), ('Dárek pro toho, kdo je tu nejdéle', 'Podle vás', 'Kolega i zákazník, oba si to zaslouží')])}
<h2>Co natočit</h2>
{reely([('Stejné místo, jiný rok', 'Fotka z prvního dne', 'Stejný záběr dnes', 'Co zůstalo na svém místě'), ('Čísla, která jste nečekali', 'Číslo velkým písmem', 'Kolik rohlíků, kilometrů, účesů to bylo', 'Co přijde dál'), ('Nejhorší den', '„V roce 2020 jsme málem zavřeli.“', 'Co se stalo a kdo pomohl', 'Poděkování jménem'), ('Kdo tu je od začátku', 'Kolegyně u svého stolu', 'Co si pamatuje z prvního týdne', 'Její hrnek'), ('Dopis z první zakázky', 'Papír v ruce', 'Co v něm stojí a jak to dopadlo', 'Zákazník dnes, když souhlasí')], True)}
<h2>Co se rozjelo jiným firmám</h2>
<p>{UKAZKY['cs']}</p>
{hity('vyroci', 'cs', [('Oslava člověka, ne firmy', 'Zubní ordinace slavila dvacet let kolegyně Dany a ortodontisti patnáct let DeeLynn. V obou videích je důležitější člověk než logo.', [0, 1]), ('Řekli nám, že do roka zavřeme', 'Mexická restaurace si vzpomněla na posměšky ze začátku a ukázala, jak vypadá po pěti letech.', [2])])}
<h2>Texty na příspěvek</h2>
{copylist(['5 let. Prvního zákazníka známe dodnes jménem a pořád si dává to samé.', '10 let. Přestěhovali jsme se dvakrát, kávovar je původní.', '15 let. Děti, které k nám chodily pro zmrzlinu, už u nás platí svou kartou.', '20 let. Tři podlahy, dvě krize a jedna paní Marie, která to celé drží.', '30 let. Začínalo se v garáži a v zimě v čepici.', 'Děkujeme těm, kdo přišli první den, když jsme ještě neměli ani ceník.', 'V sobotu ceny z roku 2007. Jen v sobotu a jen dokud nedojdou zásoby.', 'Nechceme dárky. Přijďte a řekněte, co jste si u nás dali poprvé.'], 'cs')}
<h2>Texty na pozvánku</h2>
{copylist(['Je nám deset let a bez Vás by to bylo sotva pět. Přijďte v sobotu 12. června od dvou na dvorek, občerstvení je na nás.', 'Zveme Vás na oslavu dvaceti let naší dílny. Projev bude mít tři minuty, guláš bude do vyčerpání zásob.', 'Slavíme třicet let. Rádi bychom ten večer strávili s lidmi, díky kterým tu jsme. Dejte nám prosím vědět do konce května, jestli přijdete.'], 'cs')}
<p>Na pozvánku patří den, hodina, místo, jestli je jídlo v ceně a dokdy dát vědět. Obchodním partnerům ji pošlete šest týdnů předem, zákazníkům stačí tři.</p>
<h2>Dárky pro zákazníky a partnery</h2>
{ul(['<b>Něco, co vyrábíte vy.</b> Dárkový koš z velkoobchodu pošle každý.', '<b>Poukaz na příští návštěvu.</b> Vrátí je k vám, a to je na výročí to nejlepší. Jak ho postavit, je u <a href="/darkove-poukazy/">dárkových poukazů</a>.', '<b>Rukou psaná karta.</b> Na třicet stálých zákazníků stačí jeden večer.', '<b>Příspěvek na dobrou věc v okolí.</b> Místo balonků nová lavička před školou. Bude tam stát dalších deset let.'])}
<h2>Kdy to využít v reklamě</h2>
<p>Jen když má výročí pro lidi nějaký následek: ceny z prvního dne, otevřené dveře, koncert na dvorku. Samotné číslo v reklamě nic neprodá. Výjimka je řemeslo a stavba, kde třicet let na trhu znamená, že vám firma nezmizí i se zálohou.</p>''',
     [('Jaké výročí firmy se slaví?', 'Pět, deset a potom každých pět let. Klidně ale oslavte i první rok, ten bývá nejtěžší a lidé to vědí.'),
      ('Co napsat k výročí firmy?', 'Jednu konkrétní vzpomínku, jméno člověka, který u toho byl, a co z toho má zákazník. Vynechte jubileum, milník a společnou cestu.'),
      ('Co dát zákazníkům k výročí?', 'Něco z vlastní výroby, poukaz na příští návštěvu nebo ceny z prvního dne. Nemusí to být drahé, musí to být od vás.'),
      ('Kdy začít s přípravou?', 'Šest týdnů předem pozvánky a program, čtyři týdny předem první video. Přesná data vám dá plán na téhle stránce.')],
     videos=[], kind='navod', label='Výročí firmy', publish='2027-12-21',
     short=['Výročí zajímá ty, kdo vás znají. Nové zákazníky od něj nečekejte.', 'Slavte lidi, ne logo.', 'Ceny z prvního dne nebo otevřené dveře fungují líp než číslo v kruhu.', 'Pozvánky pošlete šest týdnů předem.'],
     rel=['jak-propagovat-udalost', 'darkove-poukazy', 'storytelling'])
