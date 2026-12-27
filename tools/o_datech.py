"""Odkud máme čísla: co je v databázích, co v nich chybí a jak počítáme. Odkazuje na ni každá stránka s vlastními daty."""
from pages import page, ul

U = '2026-12-26'
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
CIZI = [('WordStream', 'https://www.wordstream.com/blog/facebook-ads-benchmarks-2026', 'ceny a prokliky kampaní na Facebooku a Instagramu v USA', 'costs and click-through rates of Facebook and Instagram campaigns in the US'),
        ('Billo', 'https://billo.app/creative-insider/data-insights/hook-rate-benchmarks-h1-2026/', 'kolik lidí se zastaví u video reklam, 88 tisíc reklam', 'how many people stop at video ads, 88,000 ads'),
        ('Littledata', 'https://www.littledata.io/ecommerce-conversion-rate', 'konverzní poměr obchodů na Shopify', 'conversion rates of Shopify stores'),
        ('Lebesgue', 'https://lebesgue.io/facebook-ads/facebook-cpm-by-country', 'cena za tisíc zobrazení podle zemí', 'cost per thousand impressions by country'),
        ('Gupta Media', 'https://guptamedia.com/insights/instagram-ads-cost', 'ceny reklamy v Reels a Stories', 'ad prices in Reels and Stories'),
        ('AKA a MediaGuru', 'https://www.mediaguru.cz/sazby-agentur-se-letos-zvysily-o-6-nejvic-u-specializovanych-a-digitalnich-pozic', 'hodinové sazby českých agentur 2026', 'hourly rates of Czech agencies in 2026'),
        ('Influee', 'https://influee.co/blog/ugc-price', 'ceny videí od tvůrců', 'prices of creator videos')]

page('odkud-mame-cisla',
     'Odkud máme čísla: naše data a co v nich chybí | Reklo',
     'Na čem stojí čísla na našem webu: 90 vlastních reklam, deset milionů příspěvků z TikToku a videa ze Snapchatu. Jak počítáme a co z dat vyčíst nejde.',
     'Odkud máme čísla',
     'Na webu ukazujeme hodně čísel. Tady je, z čeho jsou, jak jsme je spočítali a hlavně co z nich vyčíst nejde.',
     f'''<h2>90 vlastních reklam</h2>
<p>Do reklam Vista Resortu, Taskeru a e-shopu Magu šlo dohromady přes 300 milionů korun. Do detailu jsme z nich rozebrali 90 videí: 42 z Magu, 31 z Vista Resortu a 17 z Taskeru. Každé porovnáváme jen s videi téže značky a za změřené pravidlo bereme jen to, co vyšlo stejným směrem u všech tří. Tabulka je ve studii o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.</p>
<p>Co to neříká: je to vzorek tří firem, ne celého trhu, a souvislost, ne příčina.</p>
<h2>Deset milionů příspěvků z TikToku</h2>
<p>Studie o zhlédnutích a stránky podle oborů stojí na veřejné databázi {A('https://huggingface.co/datasets/The-data-company/TikTok-10M', 'TikTok-10M')}. Jsou v ní příspěvky z let 2022 až 2025, ke kterým autor připojil místo ve Spojených státech.</p>
{ul(['<b>Je to TikTok, ne Instagram.</b> Instagram takovou databázi nedává. Reels se ale také ukazují hlavně lidem, kteří vás nesledují, takže čekáme podobný obraz.',
     '<b>Jsou to americké příspěvky.</b> Z českých firem v ní skoro nic není. Berte čísla jako vodítko a ověřte si je na svém profilu.',
     '<b>Nejslabší příspěvky v ní nejsou.</b> Databáze bere jen příspěvky s aspoň 22 lajky a z každého profilu má zhruba polovinu příspěvků. Proto neuvádíme, kolik zhlédnutí je „normální“, a ukazujeme jen rozdíly proti ostatním příspěvkům téhož profilu. U malých účtů můžou být ve skutečnosti větší.',
     '<b>Nejvíc příspěvků je z první půlky roku 2025.</b> Je jich 57 procent a pětina všech se počítala do tří dnů od zveřejnění, kdy zhlédnutí ještě rostla. Stáří příspěvku proto odečítáme.',
     '<b>Téma poznáme podle popisku.</b> Když někdo o ceně mluví ve videu a do popisku ji nenapíše, nevíme o ní.'])}
<h2>Jak počítáme</h2>
<p>Každý příspěvek porovnáváme s ostatními příspěvky téhož profilu, takže velký účet nepřebije malý. Odečítáme i týden, kdy příspěvek vyšel, a kolik dní měl na to, aby zhlédnutí nasbíral. Dny a hodiny počítáme jen z příspěvků starších dvou měsíců. Pracujeme s logaritmem, aby výsledek netáhlo pár virálních videí, a odchylku počítáme po profilech. V grafech je šedě to, co mohla způsobit náhoda. U oborů ukazujeme jen rozdíly, které jsou v jejich vlastních datech jisté aspoň na 90 procent. Jejich velikost mírníme podle ostatních oborů (4 198 místních firem, 104 000 příspěvků), aby ji nenafouklo pár virálních videí.</p>
<h2>Jak dlouho se lidé dívají</h2>
<p>Dobu sledování TikTok ani Instagram nezveřejňují. Rady o tom, co lidi udrží, proto stojí na 2 469 krátkých videích ze Snapchatu: na třetině, kterou lidé sledovali nejdéle, a na třetině, kterou sledovali nejkratší dobu. Všechna měla přes dva tisíce zhlédnutí, úplně nesledovaná videa v nich tedy nejsou.</p>
<h2>Cizí čísla</h2>
<p>Když uvádíme cizí číslo, píšeme odkud. Nejčastěji jde o tyhle zdroje:</p>
{ul([f'{A(u, n)}: {c}' for n, u, c, e in CIZI])}
<h2>Našli jste chybu?</h2>
<p>Napište nám na <a href="mailto:info@reklo.cz">info@reklo.cz</a>. Číslo ověříme a stránku opravíme. Naposledy jsme takhle všechny stránky prošli 26. prosince 2026: přepočítali jsme obory, vyřadili firmy, které do nich nepatřily, a stáhli závěry, které v datech jednoho oboru neobstály.</p>''',
     [], kind='studie', label='Odkud máme čísla', updated=U, published=U, alt='en/where-our-numbers-come-from', short=None, rel=['co-prodava-ve-video-reklamach', 'co-funguje-mistnim-firmam-na-socialnich-sitich', 'co-zvysuje-dosah-na-instagramu-a-tiktoku'])

page('where-our-numbers-come-from',
     'Where Our Numbers Come From, and What They Miss | Reklo',
     'What the numbers on this site rest on: 90 ads of our own, ten million TikTok posts and videos from Snapchat. How we count and what the data cannot tell you.',
     'Where our numbers come from',
     'We show a lot of numbers on this site. Here is what they are made of, how we got them and, above all, what they cannot tell you.',
     f'''<h2>90 ads of our own</h2>
<p>Vista Resort, Tasker and the Magu online store have put more than $13 million into ads together. We took 90 of the videos apart in detail: 42 from Magu, 31 from Vista Resort and 17 from Tasker. Each is compared only with videos of the same brand, and we call a rule measured only when it pointed the same way for all three. The table is in our study of <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.</p>
<p>What it does not say: this is a sample of three Czech companies, not the whole market, and it shows a link, not a cause.</p>
<h2>Ten million TikTok posts</h2>
<p>Our studies of views and the industry pages use the public {A('https://huggingface.co/datasets/The-data-company/TikTok-10M', 'TikTok-10M')} database. It holds posts from 2022 to 2025 whose authors tagged a place in the United States.</p>
{ul(['<b>It is TikTok, not Instagram.</b> Instagram does not publish anything like it. Reels are also shown mostly to people who do not follow you, so we expect a similar picture.',
     '<b>The weakest posts are not in it.</b> The database only takes posts with at least 22 likes and holds roughly half of what each profile posted. That is why we do not say how many views are "normal" and only show differences from other posts of the same profile. For small accounts the real differences may be bigger.',
     '<b>Most posts are from the first half of 2025.</b> They make up 57 percent, and a fifth of all posts were counted within three days of going out, while views were still climbing. So we remove the effect of age.',
     '<b>We recognize a topic by the caption.</b> If someone mentions a price in the video but not in the caption, we do not know about it.'])}
<h2>How we count</h2>
<p>Every post is compared with other posts of the same profile, so a big account does not drown out a small one. We also remove the effect of the week a post went out and of the number of days it had to collect views. Days and hours are counted only from posts older than two months. We work with logarithms so that a few viral videos cannot drive the result, and the margin is calculated by profile. In the charts, gray means the difference could be luck. On industry pages we show only differences that are at least 90 percent certain in the data of that industry alone, and we say so when a number covers all industries. We also pull each result toward the average of all 4,198 local businesses (104,000 posts), so that a few viral videos cannot inflate it.</p>
<h2>How long people watch</h2>
<p>Neither TikTok nor Instagram publishes watch time. Our advice on what keeps people watching rests on 2,469 short Snapchat videos: the third people watched longest and the third they watched least. All of them had over two thousand views, so videos that nobody watched are not among them.</p>
<h2>Other people's numbers</h2>
<p>When we use a number that is not ours, we say where it is from. Most often these:</p>
{ul([f'{A(u, n.replace(" a ", " and "))}: {e}' for n, u, c, e in CIZI])}
<h2>Found a mistake?</h2>
<p>Write to <a href="mailto:info@reklo.cz">info@reklo.cz</a>. We will check the number and fix the page. We last went through every page this way on December 26, 2026: we recounted the industries, removed businesses that did not belong in them and dropped findings that did not hold in the data of a single industry.</p>''',
     [], kind='studie', label='Where our numbers come from', updated=U, published=U, lang='en', alt='odkud-mame-cisla', rel=['what-sells-in-video-ads', 'what-works-for-local-businesses-on-social-media', 'what-gets-more-views-on-tiktok-and-instagram'])
