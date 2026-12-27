"""Kalkulačky a slovník: ROAS, čísla reklamy na jedné stránce (CPM, CTR, CPC, konverzní poměr, CPA), engagement rate a hook rate. Každá stránka česky i anglicky.
CPM, CTR, CPC a konverzní poměr měly do 26. 12. 2026 vlastní stránky. Teď jsou oddíly stránky cpa, staré adresy na ně přesměrují (data/slouceno.json)."""
from pages import page, ul, ol
from kusy import calc, bench, num, data

U, PUB = '2026-12-26', '2026-12-23'


def dvojice(cs, en):
    """cs a en: (slug, title, desc, h1, lead, body, faq, short, label, rel)."""
    for lang, x, other in (('cs', cs, 'en/' + en[0]), ('en', en, cs[0])):
        slug, title, desc, h1, lead, body, faq, short, label, rel = x
        page(slug, title, desc, h1, lead, body, faq, videos=[], kind='slovnik', label=label, updated=U, published=PUB, lang=lang, alt=other, short=short, rel=rel)


def tab(head, rows):
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'


dvojice(
    ('roas', 'ROAS: co to je, výpočet a kalkulačka | Reklo', 'ROAS říká, kolik korun tržeb přinese koruna v reklamě. Vzorec, kalkulačka i s marží, jaký ROAS je dobrý a kdy vás číslo ošálí.',
     'ROAS: co to je a jak ho spočítat', 'ROAS (return on ad spend) říká, kolik korun tržeb vám vrátila jedna koruna utracená v reklamě. Když za 10 000 Kč reklamy prodáte za 40 000 Kč, ROAS je 4.',
     f'''<h2>Kalkulačka ROAS</h2>
{calc('roas', 'cs')}
<h2>Vzorec</h2>
<p><b>ROAS = tržby z reklamy ÷ útrata za reklamu.</b> Někdy se píše v procentech: ROAS 4 je totéž co 400 %.</p>
<h2>Jaký ROAS je dobrý</h2>
<p>Záleží na marži, ne na průměru trhu. Hranici, kde jste na nule, spočítáte jednoduše: 100 děleno marží v procentech.</p>
{tab(('Marže před reklamou', 'Na nule jste při', 'Kde to tak bývá'), [('20 %', 'ROAS 5', 'Elektronika, zboží jiných značek'), ('40 %', 'ROAS 2,5', 'E-shop, který nakupuje přímo od výrobce'), ('60 %', 'ROAS 1,7', 'Vlastní výroba, kosmetika, doplňky'), ('80 %', 'ROAS 1,25', 'Služby, vouchery, kurzy')])}
<p>Podle přehledu WebFX dosahují reklamy na Facebooku v průměru ROAS 2,79. E-shop s marží 20 % by na takovém čísle prodělával. Salonu s marží 80 % by po zaplacení reklamy zbylo ještě asi 1,2násobek toho, co do ní dal.</p>
<h2>Kdy vás ROAS ošálí</h2>
{ul(['<b>Vracející se zákazníci.</b> Kdo by nakoupil i bez reklamy, číslo nafoukne. Sledujte zvlášť nové zákazníky.', '<b>Opakované nákupy.</b> U kávy nebo salonu první objednávka reklamu zaplatit nemusí, vydělá až třetí návštěva.', '<b>Malý rozpočet.</b> ROAS 12 při útratě 500 Kč je jedna šťastná objednávka, ne výsledek.', '<b>Meta počítá po svém.</b> Připíše si i nákup do dne po zhlédnutí. Porovnejte součet s tím, co opravdu přišlo na účet.'])}
<h2>Jak ROAS zvednout</h2>
{ol(['<b>Zkontrolujte cíl kampaně.</b> U jednoho e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi na přidání do košíku, dohromady přes dva tisíce nákupů. Nákup z těch druhých vyšel pětkrát dráž.', '<b>Přidejte různá videa.</b> Meta rozdělí rozpočet sama. Lepší video poznáte podle toho, kolik peněz unese, než začne nákup zdražovat. Co mají ta nejsilnější společného, je v článku o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.', '<b>Zvedněte průměrnou objednávku.</b> Doprava zdarma od určité částky nebo výhodný set zvednou ROAS bez jediné změny v reklamě.', '<b>Vraťte zákazníky.</b> Druhý nákup po e-mailu nestojí v reklamě nic.'])}''',
     [('Jaký je rozdíl mezi ROAS a ROI?', 'ROAS porovnává útratu za reklamu s tržbami. ROI počítá se ziskem po odečtení všech nákladů. Reklama s ROAS 3 může mít záporné ROI, když je marže nízká.'), ('Co je PNO?', 'Podíl nákladů na obratu, opačný pohled na totéž. ROAS 4 odpovídá PNO 25 %. V Česku ho uvidíte hlavně ve Skliku a na Heurece.'), ('Jaký ROAS nastavit jako cíl v Metě?', 'Začněte na hranici, kde jste na nule, nebo těsně nad ní, a zvedejte ho po krocích. Když ho nastavíte rovnou vysoko, Meta nenajde dost lidí a kampaň přestane utrácet.')],
     ['ROAS = tržby z reklamy děleno útratou.', 'Na nule jste při ROAS 100 ÷ marže v procentech.', 'ROAS 4 je totéž co PNO 25 %.', 'Sledujte zvlášť nové zákazníky, jinak vás číslo ošálí.'], 'ROAS', ['cpa', 'kolik-stoji-reklama-na-facebooku', 'co-prodava-ve-video-reklamach']),
    ('roas-calculator', 'ROAS Calculator and Formula (With Break-Even) | Reklo', 'Calculate ROAS and see whether you actually make money. Free calculator with margin, the formula, what a good ROAS is and when the number misleads.',
     'ROAS calculator', 'ROAS (return on ad spend) tells you how many dollars of revenue one dollar of advertising brought back. Spend $1,000, sell $4,000, and your ROAS is 4. Add your margin and the calculator shows whether you kept anything.',
     f'''<h2>Calculate your ROAS</h2>
{calc('roas', 'en')}
<h2>The ROAS formula</h2>
<p><b>ROAS = revenue from ads ÷ ad spend.</b> It is sometimes written as a percentage: a ROAS of 4 equals 400%.</p>
<h2>What is a good ROAS</h2>
<p>It depends on your margin, not on the market average. Your break-even point is simple to work out: 100 divided by your margin in percent.</p>
{tab(('Margin before ads', 'Break-even', 'Where you see it'), [('20%', 'ROAS 5', "Electronics, other people's brands"), ('40%', 'ROAS 2.5', 'An online store that buys at wholesale prices'), ('60%', 'ROAS 1.7', 'Your own products, cosmetics, accessories'), ('80%', 'ROAS 1.25', 'Services, gift cards, courses')])}
<p>According to WebFX, Facebook ads average a ROAS of 2.79. A store with a 20% margin would lose money at that number. A salon with an 80% margin would still keep about 1.2 times what it spent after paying for the ads.</p>
<h2>When ROAS misleads you</h2>
{ul(['<b>Returning customers.</b> People who would have bought anyway inflate the number. Track new customers separately.', '<b>Repeat purchases.</b> For coffee or a salon the first order may not pay for the ad. The third visit does.', '<b>A small budget.</b> A ROAS of 12 on $30 of spend is one lucky order, not a result.', '<b>Meta counts its own way.</b> It also claims purchases made within a day of seeing an ad. Compare the total with what really arrived in your account.'])}
<h2>How to raise it</h2>
{ol(['<b>Check the campaign objective.</b> For one online store we compared campaigns set to purchases with campaigns set to add to cart in the same months, more than 2,000 purchases in total. A purchase from the latter cost five times as much.', '<b>Add different videos.</b> Meta splits the budget itself. A better video shows in how much money it can take before purchases get more expensive. What the strongest ones have in common is in our article on <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.', '<b>Raise the average order.</b> Free shipping from a certain amount or a bundle lifts ROAS without touching the ad.', '<b>Bring customers back.</b> A second purchase after an email costs nothing in ads.'])}''',
     [('What is the difference between ROAS and ROI?', 'ROAS compares ad spend with revenue. ROI looks at profit after all costs. An ad with a ROAS of 3 can have a negative ROI if the margin is thin.'), ('How do I calculate break-even ROAS?', 'Divide 100 by your margin in percent. With a 40% margin you break even at 100 ÷ 40 = 2.5.'), ('What target ROAS should I set in Meta?', 'Start at your break-even point or just above it and raise it step by step. If you set it high right away, Meta cannot find enough people and the campaign stops spending.')],
     ['ROAS = revenue from ads divided by ad spend.', 'You break even at a ROAS of 100 ÷ margin in percent.', 'Facebook ads average 2.79 across industries (WebFX).', 'Track new customers separately, or the number will fool you.'], 'ROAS calculator', ['cost-per-acquisition', 'instagram-ads-cost', 'what-sells-in-video-ads']))

dvojice(
    ('cpa', 'CPM, CTR, CPC a CPA: výpočet, kalkulačky a dobré hodnoty | Reklo', 'Co znamenají CPM, CTR, CPC, konverzní poměr a CPA, jak je spočítat a jaká hodnota je dobrá. Sedm kalkulaček a příklad od zobrazení až po zákazníka.',
     'CPM, CTR, CPC a CPA: co znamenají a jak je spočítat', 'Každá reklama je řada čtyř kroků: někdo ji uvidí, klikne, prohlédne si web a nakoupí. Každý krok má svoje číslo a poslední z nich, cena za zákazníka, rozhoduje, jestli reklamu nechat běžet.',
     f'''<h2>Od zobrazení k zákazníkovi</h2>
{tab(('Číslo', 'Co říká', 'Vzorec', 'Obvyklá hodnota'), [('CPM', 'Cena za tisíc zobrazení', 'útrata ÷ zobrazení × 1 000', 'v Česku asi 130 Kč'), ('CTR', 'Kolik lidí ze sta klikne', 'kliknutí ÷ zobrazení × 100', '1,93 % kampaně na návštěvnost, 2,70 % na poptávky'), ('CPC', 'Cena za jedno kliknutí', 'útrata ÷ kliknutí', '0,60 dolaru, asi 14 Kč'), ('Konverzní poměr', 'Kolik lidí ze sta na webu nakoupí', 'objednávky ÷ návštěvy × 100', 'polovina e-shopů má víc než 1,5 %'), ('CPA', 'Cena za jednoho zákazníka', 'útrata ÷ noví zákazníci', 'méně, než na něm vyděláte')])}
<p class="src">CPM: Lebesgue 2026, reklama e-shopů na Facebooku. CTR a CPC: WordStream 2026, údaje z USA. Konverzní poměr: Littledata, 530 e-shopů, 2026. Dolary přepočtené kurzem ČNB z prosince 2026.</p>
<p>Příklad s deseti tisíci korun. Při CPM 130 Kč za ně koupíte 77 tisíc zobrazení. Když klikne jedno procento, přijde na web 770 lidí, takže jeden stál 13 Kč. Když nakoupí dva ze sta, máte 15 zákazníků a každý vyšel asi na 670 Kč.</p>
<h2>Kalkulačka: vyplácí se vám reklama?</h2>
{calc('cpa', 'cs')}
<p>CPA (cost per acquisition) je pro malou firmu nejdůležitější číslo z celé reklamy. Počítejte jen lidi, kteří opravdu přišli z reklamy, a každého jednou. A dívejte se na celý rok, ne na první nákup. Když klientka salonu přijde čtyřikrát a pokaždé na ní vyděláte 400 Kč, má hodnotu 1 600 Kč. Když vás její získání stojí 500 Kč, je to dobrý obchod, i když na první návštěvě proděláte.</p>
<h2>Rozpočet podle počtu zákazníků</h2>
{calc('budget', 'cs')}
<h2>CPM: cena za tisíc zobrazení</h2>
{calc('cpm', 'cs')}
<p>CPM (cost per mille, latinsky mille je tisíc) je cena pozornosti. Tolik stojí, že vás Facebook, Instagram nebo TikTok lidem vůbec ukáže. V Česku vychází tisíc zobrazení e-shopové reklamy na Facebooku na 5,70 dolaru, ve Spojených státech na 16,08. Před Vánoci a kolem Black Friday bývá dráž, protože inzerují všichni.</p>
<p>Levné zobrazení je k ničemu, když u něj nikdo nezůstane. Reklama s CPM 80 Kč, na kterou klikne jeden člověk z tisíce, je dražší než reklama s CPM 160 Kč, na kterou kliknou čtyři. Cenu srazí hlavně reklama, na kterou lidé reagují, širší publikum a víc různých videí. Kolik zobrazení koupíte za svůj rozpočet:</p>
{calc('cpmi', 'cs')}
<h2>CTR: kolik lidí klikne</h2>
{calc('ctr', 'cs')}
<p>CTR (click-through rate, míra prokliku) je nejrychlejší zkouška, jestli reklama někoho zajímá. Ve Správci reklam si dejte pozor na dva sloupce. „CTR (vše)“ počítá i kliknutí na profil nebo na „zobrazit víc“. Pro rozhodování používejte „CTR (míra prokliku odkazu)“. U našich vlastních 90 reklam byl střed kolem 1,5 procenta a nejlepší čtvrtina začínala na 2,3.</p>
<p>V našich kampaních s lepším proklikem souvisel příběh s posunem, živý hlas a člověk, který mluví z vlastní zkušenosti. S horším proklikem souvisel tvrdý reklamní kontrast. Když lidé klikají a nenakupují, reklama slíbila něco jiného, než našli na webu.</p>
<h2>CPC: cena za kliknutí</h2>
{calc('cpc', 'cs')}
<p>CPC (cost per click) samo o sobě moc neřekne. Cenu zákazníka dostanete, až když ho vydělíte konverzním poměrem: při CPC 7 Kč a konverzním poměru 2 % stojí zákazník 350 Kč. Za klik přitom na Facebooku neplatíte přímo, Meta účtuje zobrazení a cenu kliknutí z nich dopočítá.</p>
<p>Nehoňte nejlevnější proklik. Meta umí najít lidi, kteří rádi klikají, a prodá vám je levně, jenže klikají na všechno a nekoupí nic. Když chcete objednávky, zvolte ve Správci reklam cíl Prodeje, ne Návštěvnost. Proklik zdraží a zákazník zlevní.</p>
<h2>Konverzní poměr: kolik lidí na webu nakoupí</h2>
{calc('cr', 'cs')}
<p>Polovina e-shopů, které měří Littledata, má víc než 1,5 procenta, nejlepší pětina přes 3,2 a nejlepší desetina přes 4,8. U služeb bývá číslo vyšší, protože poslat poptávku nic nestojí: kampaně na poptávky na Facebooku mají v USA průměr 8,54 procenta (WordStream). Lidé z reklamy nakupují méně často než ti, kteří vás hledali jménem, porovnávejte proto každý zdroj zvlášť.</p>
{ul(['<b>Stejný slib.</b> Stránka začíná tím, o čem mluvila reklama.', '<b>Cena bez hledání.</b> Kdo ji nenajde do pár vteřin, odejde.', '<b>Rychlost na mobilu.</b> Otevřete svůj web na telefonu mimo wifi a počítejte.', '<b>Skutečné fotky a video.</b> Zboží v ruce řekne víc než výřez na bílém pozadí.', '<b>Méně polí ve formuláři.</b> Jméno, telefon, hotovo.', '<b>Odpověď na nejčastější obavu.</b> Doprava, vrácení, co když mi to nesedne.'])}
<h2>Jak cenu za zákazníka snížit</h2>
{ol(['<b>Nastavte správný cíl.</b> Nákup, rezervaci nebo poptávku, ne návštěvnost ani košík. U jednoho e-shopu jsme ve stejných měsících porovnali kampaně na nákup a na košík, dohromady přes dva tisíce nákupů. Z košíkových kampaní vyšel nákup pětkrát dráž.', '<b>Pusťte tři až pět různých videí.</b> Meta dá peníze tomu, které je unese.', '<b>Zkraťte cestu.</b> Z reklamy rovnou na stránku s jednou nabídkou a jedním tlačítkem.', '<b>Odpovídejte do hodiny.</b> Poptávka, na kterou odpovíte druhý den, je často ztracená.', '<b>Vypínejte podle CPA, ne podle lajků.</b> Reklama se stovkou lajků a bez objednávky je drahá.'])}
<p>Nevíte, ve kterém z těch kroků lidi ztrácíte? Opište si čtyři čísla do kalkulačky v návodu, <a href="/proc-reklama-na-facebooku-nefunguje/">proč reklama na Facebooku nefunguje</a>.</p>''',
     [('Co znamenají zkratky CPM, CTR, CPC a CPA?', 'CPM je cena za tisíc zobrazení, CTR podíl lidí, kteří kliknou, CPC cena za jedno kliknutí a CPA cena za jednoho získaného zákazníka.'), ('Je CTR 1 % málo?', 'U kampaně na návštěvnost webu je to pod průměrem, u reklamy na nákupy může být v pořádku. Rozhoduje, kolik stojí jeden zákazník.'), ('Jaký je rozdíl mezi CPC a PPC?', 'PPC (pay per click) je způsob reklamy, kde platíte za kliknutí, třeba Sklik nebo Google Ads. CPC je cena toho jednoho kliknutí.'), ('Jaký je rozdíl mezi CPA a CAC?', 'CPA počítá jen útratu za reklamu. CAC (customer acquisition cost) přidává i práci, nástroje a agenturu. Pro malou firmu stačí začít s CPA.'), ('Kolik zákazníků potřebuji, abych číslu věřil?', 'Aspoň dvacet až třicet na jednu reklamu. Tři objednávky jsou náhoda. U konverzního poměru počkejte na tisíc návštěv.'), ('Co když se platí v hotovosti na místě?', 'Ptejte se každého nového zákazníka, odkud o vás ví, a zapisujte si to. Měsíc čárek na papíře dá přesnější číslo než žádné měření.')],
     ['CPM je cena za tisíc zobrazení, v Česku na Facebooku asi 130 Kč.', 'CTR je podíl lidí, kteří kliknou, obvykle 1 až 3 %.', 'CPC je cena kliknutí a konverzní poměr podíl lidí, kteří pak nakoupí.', 'CPA je cena za zákazníka. Porovnávejte ji s tím, co vám zákazník vydělá za rok.'], 'CPM, CTR, CPC a CPA', ['roas', 'kolik-stoji-reklama-na-facebooku', 'proc-reklama-na-facebooku-nefunguje']),
    ('cost-per-acquisition', 'CPA, CPC, CPM and CTR Calculators With 2026 Benchmarks | Reklo', 'What CPM, CTR, CPC, conversion rate, cost per lead and CPA mean, how to calculate them and what a good value is. Eight free calculators and one example.',
     'Ad cost calculators: CPM, CTR, CPC, cost per lead and CPA', 'Every ad is a chain of four steps: someone sees it, clicks, looks at your website and buys. Each step has its own number, and the last one, the cost per customer, decides whether to keep the ad running.',
     f'''<h2>From an impression to a customer</h2>
{tab(('Number', 'What it tells you', 'Formula', 'Usual value'), [('CPM', 'Cost of a thousand impressions', 'spend ÷ impressions × 1,000', '$16.08 in the US'), ('CTR', 'How many people in a hundred click', 'clicks ÷ impressions × 100', '1.93% for traffic campaigns, 2.70% for leads'), ('CPC', 'Cost of one click', 'spend ÷ clicks', '$0.60 for traffic, $1.80 for lead campaigns'), ('Conversion rate', 'How many visitors in a hundred buy', 'orders ÷ visits × 100', 'half of online stores are above 1.5%'), ('Cost per lead', 'Cost of one contact', 'spend ÷ leads', '$27.39'), ('CPA', 'Cost of one customer', 'spend ÷ new customers', 'less than you earn on them')])}
<p class="src">CPM: Lebesgue 2026, Facebook ads of online stores. CTR, CPC and cost per lead: WordStream 2026, US. Conversion rate: Littledata, 530 stores, 2026.</p>
<p>An example with $1,000. At a $16 CPM it buys 62,500 impressions. If one percent click, 625 people come to your website and each cost $1.60. If two in a hundred buy, you have about 12 customers at roughly $80 each.</p>
<h2>Calculator: do your ads pay off?</h2>
{calc('cpa', 'en')}
<p>CPA (cost per acquisition) is the most important number in advertising for a small business. Count only people who really came from the ad, and count each of them once. And look at the whole year, not at the first purchase. A salon client who earns you $40 and comes four times is worth $160. If winning her costs $50, that is a good deal, even though the first visit loses money.</p>
<h2>A budget based on customers</h2>
{calc('budget', 'en')}
<h2>CPM calculator: cost per thousand impressions</h2>
{calc('cpm', 'en')}
<p>CPM (cost per mille, Latin for a thousand) is the price of attention: what it costs to be shown at all. A thousand Facebook impressions for online stores cost $16.08 in the United States, $5.70 in the Czech Republic and $1.36 in India. Prices tend to climb before Christmas and around Black Friday, when everyone advertises.</p>
<p>A cheap impression is worthless if nobody stops for it. An ad with an $8 CPM that one person in a thousand clicks is more expensive than an ad with a $16 CPM that gets four clicks. What brings the price down is an ad people respond to, a broader audience and a wider variety of videos. How many impressions your budget buys:</p>
{calc('cpmi', 'en')}
<h2>CTR calculator: how many people click</h2>
{calc('ctr', 'en')}
<p>CTR (click-through rate) is the fastest test of whether an ad interests anyone. Mind the two columns in Ads Manager. "CTR (all)" also counts clicks on your profile or on "see more". Use "CTR (link click-through rate)" for decisions. For our own 90 ads the middle was around 1.5 percent, and the best quarter started at 2.3.</p>
<p>In our campaigns, click-through went up with a story that has a turn, a person speaking from experience and a lively voice. Hard, ad-like contrast lowered it. When people click but do not buy, the ad promised something they did not find on the website.</p>
<h2>CPC calculator: cost per click</h2>
{calc('cpc', 'en')}
<p>CPC (cost per click) says little on its own. Divide it by your conversion rate and you get the cost of a customer: with a $0.70 CPC and a 2 percent conversion rate, a customer costs $35. You do not pay for the click itself on Facebook. Meta charges for impressions and works the cost per click out of that.</p>
<p>Do not chase the cheapest click. Meta knows who likes to click and will sell you those people cheaply, but they click on everything and buy nothing. If you want orders, choose the Sales objective in Ads Manager, not Traffic. Clicks get more expensive and customers get cheaper.</p>
<h2>Conversion rate calculator: how many visitors buy</h2>
{calc('cr', 'en')}
<p>Half of the online stores measured by Littledata convert more than 1.5 percent of visits, the best fifth more than 3.2 and the best tenth more than 4.8. Services usually score higher, because sending an inquiry costs nothing: Facebook lead campaigns average 8.54 percent in the US (WordStream). People who come from ads buy less often than those who searched for you by name, so compare each source on its own.</p>
{ul(['<b>The same promise.</b> The page opens with what the ad talked about.', '<b>A price without searching.</b> People who cannot find it in a few seconds leave.', '<b>Speed on a phone.</b> Open your site on mobile data and count.', '<b>Real photos and video.</b> A product in someone\'s hand says more than a cut-out on white.', '<b>Fewer form fields.</b> Name, phone, done.', '<b>An answer to the most common worry.</b> Shipping, returns, what if it does not fit.'])}
<h2>Cost per lead calculator: how much a contact may cost</h2>
{calc('lead', 'en')}
<p>A lead is someone who showed interest and left you a way to reach them: a form, a call, a message. The average lead from Facebook and Instagram ads in the US costs $27.39. A sign-up for a trial class costs far less than a request for a kitchen remodel, so compare yourself with your own numbers.</p>
<p>A cheap lead is not always a good one. Say $1,000 brings 50 contacts from an instant form and 4 percent of them buy. That is two customers at $500 each. The same money brings 20 contacts from a form on your website and a quarter of them buy, which is five customers at $200. The numbers are made up and only show the calculation, so put in your own.</p>
<h2>How to bring the cost per customer down</h2>
{ol(['<b>Set the right objective.</b> Purchases, bookings or leads, not traffic or add to cart. For one online store we compared campaigns set to purchases and to add to cart in the same months, more than 2,000 purchases in total. From the add-to-cart campaigns a purchase cost five times as much.', '<b>Run three to five different videos.</b> Meta gives most of the money to the one that keeps bringing results at a steady cost.', '<b>Shorten the path.</b> From the ad straight to a page with one offer and one button.', '<b>Answer within the hour.</b> A lead you answer tomorrow is often lost.', '<b>Switch ads off by CPA, not by likes.</b> An ad with a hundred likes and no order is expensive.'])}
<p>Not sure which step loses people? Copy four numbers into the calculator on the page about <a href="/en/why-facebook-ads-are-not-working/">why Facebook ads are not working</a>.</p>''',
     [('What do CPM, CTR, CPC and CPA stand for?', 'CPM is the cost per thousand impressions, CTR the share of people who click, CPC the cost of one click and CPA the cost of one customer you win.'), ('What is a good cost per lead?', 'One where the customer still pays off. If you earn $400 on a customer and close one lead in five, you break even at $80 per lead.'), ('Is a 1% CTR low?', 'For a traffic campaign it is below average, but for a sales campaign it can be fine. What matters is the cost of one customer.'), ('What is the difference between CPA and CAC?', 'CPA counts only ad spend. CAC (customer acquisition cost) also includes labor, tools and agency fees. A small business can start with CPA.'), ('How many customers do I need before I trust the number?', 'At least twenty to thirty per ad. Three orders are luck. For the conversion rate, wait for a thousand visits.'), ('What if people pay in cash on site?', 'Ask every new customer how they found you and write it down. A month of tally marks on paper beats no tracking at all.')],
     ['CPM is the cost of a thousand impressions, $16.08 on average for US stores on Facebook.', 'CTR is the share of people who click, usually 1 to 3%.', 'CPC is the cost of a click, and the conversion rate shows how many visitors buy.', 'CPA is the cost of a customer. Compare it with what they earn you in a year.'], 'CPM, CTR, CPC and CPA', ['roas-calculator', 'instagram-ads-cost', 'why-facebook-ads-are-not-working']))


# ---------------------------------------------------------------- zapojení
from obory_nazvy import OB


def tab_zapojeni(cs):
    b = bench('cs'); r = sorted(OB, key=lambda g: -b[g][1]); l = 'cs' if cs else 'en'; p = '\u00a0%' if cs else '%'
    h = ('Obor', 'Obvyklé', 'Lepší čtvrtina od', 'Nejlepší desetina od', 'Příspěvků') if cs else ('Industry', 'Typical', 'Top quarter from', 'Top tenth from', 'Posts')
    return ('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{OB[g][0 if cs else 1]}</th><td>{num(b[g][1], l, 1)}{p}</td><td>{num(b[g][2], l, 1)}{p}</td><td>{num(b[g][3], l, 1)}{p}</td><td>{num(b[g][4], l)}</td></tr>' for g in r) + '</tbody></table></div>')


B = {g: v for g, v in bench('cs').items() if g in OB}
N = sum(v[4] for v in B.values()); NF = sum(v[5] for v in B.values())
CTV = (min(v[2] for v in B.values()), max(v[2] for v in B.values()))   # kde podle oboru začíná lepší čtvrtina
dvojice(
    ('engagement-rate', 'Engagement rate: kalkulačka a běžné hodnoty podle oboru | Reklo', f'Spočítejte si engagement rate a porovnejte ho se svým oborem. Kalkulačka s hodnotami z {N // 1000} tisíc příspěvků firem v {len(OB)} oborech.',
     'Engagement rate: kalkulačka a běžné hodnoty', 'Engagement rate (míra zapojení) říká, kolik lidí ze sta, kteří příspěvek viděli, na něj nějak zareagovalo. Tady si ho spočítáte a rovnou uvidíte, jak na tom je váš obor.',
     f'''<h2>Kalkulačka</h2>
{calc('er', 'cs', b={g: v[:4] for g, v in B.items()}, n={g: OB[g][0] for g in OB}, d='restaurace')}
<h2>Vzorec</h2>
<p><b>Engagement rate = (lajky + komentáře + sdílení + uložení) ÷ zhlédnutí × 100.</b> Někdo místo zhlédnutí dosazuje počet sledujících. To dávalo smysl dřív, když příspěvky viděli hlavně oni. Dnes sítě videa ukazují hodně i lidem, kteří vás nesledují, a číslo podle sledujících proto neříká skoro nic.</p>
<h2>Běžné hodnoty podle oboru</h2>
<p>Hodnoty z {num(N, 'cs')} příspěvků od {num(NF, 'cs')} firem a profilů z oboru na TikToku v USA. „Obvyklé“ znamená, že polovina příspěvků má víc a polovina míň.</p>
{tab_zapojeni(True)}
<p class="src">TikTok-10M, hlavně roky 2023 až 2025, bez placených reklam. Počítáme jen příspěvky s aspoň 5 000 zhlédnutími. Databáze totiž obsahuje jen příspěvky s aspoň 22 lajky, takže u málo sledovaných videí by zapojení vyšlo vyšší, než je. Víc na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>.</p>
<h2>Co z čísla vyčtete</h2>
{ul(['<b>Lajk je nejslabší reakce.</b> Pochválí, ale nikam video neposune.', '<b>Sdílení a uložení</b> jsou cennější. Kdo video pošle kamarádovi, přivede vám dalšího diváka zadarmo.', '<b>Vysoké zapojení a málo zhlédnutí</b> může znamenat, že obsah je dobrý, ale začátek nezastaví nové lidi. Zkuste stejné video s jinou první vteřinou.', '<b>Hodně zhlédnutí a nízké zapojení</b> bývá u videí, která viděli cizí lidé. To je v pořádku, dosah roste právě tak.'])}''',
     [('Jaký engagement rate je dobrý?', f'Ze zhlédnutí obvykle 3 až 6 procent. Lepší čtvrtina příspěvků firem začíná podle oboru mezi {num(CTV[0], "cs", 1)} a {num(CTV[1], "cs", 1)} procenta.'), ('Proč mi klesá, když mám víc zhlédnutí?', 'Protože video vidí i lidé, kteří vás neznají, a ti reagují méně než sledující. Pokles při rostoucích zhlédnutích je dobrá zpráva.'), ('Platí hodnoty i pro Instagram?', 'Berte je jako orientační. Data jsou z TikToku v USA, Instagram taková čísla nedává. U videí s pár stovkami zhlédnutí bývá zapojení vyšší než v tabulce.')],
     ['Engagement rate = všechny reakce děleno zhlédnutími krát sto.', 'Počítejte ho ze zhlédnutí, ne ze sledujících.', 'Obvyklá hodnota firem je 3 až 6 %.', 'Sdílení a uložení mají větší cenu než lajky.'], 'Engagement rate', ['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'hook-rate', 'jak-natocit-reels']),
    ('engagement-rate-calculator', 'Engagement Rate Calculator With Industry Benchmarks | Reklo', f'Calculate your engagement rate and compare it with your industry. Benchmarks from {N // 1000},000 posts by businesses in {len(OB)} industries.',
     'Engagement rate calculator', f'Enter the numbers of a post and see its engagement rate next to typical values for your industry. The benchmarks come from {N // 1000},000 posts by businesses.',
     f'''<h2>Calculate your engagement rate</h2>
{calc('er', 'en', b={g: v[:4] for g, v in B.items()}, n={g: OB[g][1] for g in OB}, d='restaurace')}
<h2>The formula</h2>
<p><b>Engagement rate = (likes + comments + shares + saves) ÷ views × 100.</b> Some people divide by followers instead of views. That made sense when followers were the ones who saw your posts. Today the apps also show videos to many people who do not follow you, so a rate based on followers says very little.</p>
<h2>Typical values by industry</h2>
<p>Based on {num(N, 'en')} TikTok posts by {num(NF, 'en')} businesses and professionals in the US. "Typical" means half of the posts score higher and half lower.</p>
{tab_zapojeni(False)}
<p class="src">TikTok-10M, mostly 2023 to 2025, paid ads excluded. We only count posts with at least 5,000 views. The database holds only posts with at least 22 likes, so for rarely seen videos the rate would come out higher than it is. More on <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>.</p>
<h2>How to read the number</h2>
{ul(['<b>A like is the weakest signal.</b> It is a compliment, but it takes the video nowhere.', '<b>Shares and saves</b> are worth more. Someone who sends your video to a friend brings you another viewer for free.', '<b>High engagement and few views</b> can mean the content is good but the opening does not stop new people. Try the same video with a different first second.', '<b>Many views and low engagement</b> are common for videos seen by strangers. That’s fine. This is how reach grows.'])}''',
     [('What is a good engagement rate?', f'Measured by views, 3 to 6 percent is typical. The top quarter of business posts starts between {num(CTV[0], "en", 1)} and {num(CTV[1], "en", 1)} percent depending on the industry.'), ('Why does it drop when I get more views?', 'Because the video reaches people who do not know you, and they react less than followers. A lower rate with growing views is good news.'), ('Do the benchmarks apply to Instagram?', 'Treat them as a guide. The data comes from TikTok in the US, and Instagram does not publish numbers like this. Videos with a few hundred views usually score higher than the table.')],
     ['Engagement rate = all reactions divided by views, times 100.', 'Use views, not followers.', 'A typical value for businesses is 3 to 6%.', 'Shares and saves are worth more than likes.'], 'Engagement rate calculator', ['what-gets-more-views-on-tiktok-and-instagram', 'hook-rate-benchmark', 'how-to-make-reels-for-business']))

BILLO = [('Firmy a podnikání', 'Business', 28.7), ('Zdraví a krása', 'Health and beauty', 28.1), ('Sport a fitness', 'Sports and fitness', 26.9), ('Jídlo a pití', 'Food and drink', 26.1), ('Dům a zahrada', 'Home and garden', 25.1), ('Služby', 'Services', 23.9), ('Móda', 'Apparel', 22.9), ('Zvířata', 'Pets', 21.3)]
dvojice(
    ('hook-rate', 'Hook rate a hold rate: výpočet a dobré hodnoty | Reklo', 'Hook rate říká, kolik lidí reklama zastaví, hold rate, kolik jich vydrží. Vzorce, průměry podle oboru, kde čísla najít a jak zlepšit začátek videa.',
     'Hook rate a hold rate: co znamenají a kolik je dobře', 'Hook rate říká, kolik lidí ze sta video zastaví aspoň na tři vteřiny. Hold rate, kolik z nich vydrží dál. Dohromady ukážou, jestli je problém na začátku, nebo uprostřed.',
     f'''<h2>Vzorce</h2>
<p><b>Hook rate = přehrání aspoň 3 vteřiny ÷ zobrazení × 100.</b><br><b>Hold rate = přehrání do konce nebo aspoň 15 vteřin (ThruPlay) ÷ přehrání aspoň 3 vteřiny × 100.</b></p>
<p>Ve Správci reklam je hotové nenajdete. Vytvořte si vlastní metriku: Sloupce, Přizpůsobit sloupce, Vytvořit vlastní metriku. Do čitatele dejte „Přehrání videa po 3 sekundách“, do jmenovatele „Imprese“.</p>
<h2>Jaké hodnoty jsou dobré</h2>
{tab(('Kde se měřilo', 'Hook rate'), [('Průměr 88 329 reklam na Metě (Billo, první pololetí 2026)', '25,4 %'), ('Střed našich vlastních 90 reklam', 'asi 20 %'), ('Lepší čtvrtina našich reklam', 'od 25 %'), ('Nejlepší desetina našich reklam', 'od 29 %')])}
<p>Pod 15 procenty tedy vyměňte první vteřinu. Přes 25 procent je začátek dobrý a řešte, co je za ním. Porovnávejte hlavně vlastní videa mezi sebou, protože číslo hodně závisí na tom, komu je Meta ukazuje.</p>
<h2>Průměr podle oboru</h2>
{tab(('Obor', 'Hook rate'), [(a, num(v, 'cs', 1) + ' %') for a, _, v in BILLO])}
<p class="src">Billo, první pololetí 2026, reklamy na Metě.</p>
<h2>Nízký hook rate: začátek nezastaví</h2>
{ul(['Začněte uprostřed děje, ne příchodem ani logem.', 'Ukažte ruce, jídlo, nástroj nebo tvář zblízka.', 'Titulek do sedmi slov, který řekne něco, co člověk nečeká.', 'U organických Reels ať je hned slyšet zvuk nebo hlas.'])}
<h2>Dobrý hook rate a nízký hold rate: začátek slíbil víc, než video dává</h2>
{ul(['Hned druhý záběr musí pokračovat v tom, co první otevřel.', 'Vystřihněte představování a obecné věty.', 'Dejte divákovi na co čekat: výsledek, odpověď, cenu.'])}
<h2>Hook rate není všechno</h2>
<p>V našich datech samotná schopnost zastavit s cenou nákupu skoro nesouvisela. Video, u kterého se zastaví každý, přivede i lidi, kteří nic nekoupí. Berte ho jako první filtr. Rozhodujte podle <a href="/cpa/">ceny za zákazníka</a>.</p>''',
     [('Čím se liší hook rate a CTR?', 'Hook rate měří, jestli se člověk zastaví, CTR, jestli klikne. Video může mít výborný hook a nikdo na něj neklikne, protože není jasné, co nabízí.'), ('Dá se hook rate změřit u organických Reels?', 'Instagram u Reels ukazuje, kolik lidí video přeskočilo hned na začátku a jak dlouho se v průměru dívali. Použijte ta čísla místo něj.')],
     ['Hook rate = třívteřinová přehrání děleno zobrazeními.', 'Průměr reklam na Metě je 25 % (Billo, 2026), střed našich asi 20 %.', 'Nízký hook opravíte první vteřinou, nízký hold střihem uprostřed.', 'O penězích rozhoduje cena zákazníka, ne hook.'], 'Hook rate', ['cpa', 'jak-zacit-reklamni-video', 'co-prodava-ve-video-reklamach']),
    ('hook-rate-benchmark', 'Hook Rate Benchmark 2026: Formula and Averages | Reklo', 'Hook rate shows how many people an ad stops, hold rate how many stay. Formulas, 2026 averages by industry, how to add them in Ads Manager and fixes.',
     'Hook rate and hold rate: what they mean and what is good', 'Hook rate tells you how many people out of a hundred a video stops for at least three seconds. Hold rate tells you how many of them stay. Together they show whether the problem is the opening or the middle.',
     f'''<h2>The formulas</h2>
<p><b>Hook rate = 3-second video plays ÷ impressions × 100.</b><br><b>Hold rate = ThruPlays (15 seconds, or the whole video if it is shorter) ÷ 3-second plays × 100.</b></p>
<p>Ads Manager does not show them ready-made. Create a custom metric: Columns, Customize columns, Create custom metric. Put "3-second video plays" on top and "Impressions" below.</p>
<h2>What is a good hook rate</h2>
{tab(('Where it was measured', 'Hook rate'), [('Average of 88,329 Meta ads (Billo, first half of 2026)', '25.4%'), ('The middle of our own 90 ads', 'about 20%'), ('The best quarter of our ads', 'from 25%'), ('The best tenth of our ads', 'from 29%')])}
<p>So below 15 percent, replace the first second. Above 25 percent the opening is good and you should look at what comes after it. Compare your own videos with each other first, because the number depends a lot on who Meta shows them to.</p>
<h2>Average hook rate by industry</h2>
{tab(('Industry', 'Hook rate'), [(b, num(v, 'en', 1) + '%') for _, b, v in BILLO])}
<p class="src">Billo, first half of 2026, Meta ads.</p>
<h2>Low hook rate: the opening does not stop anyone</h2>
{ul(['Start in the middle of the action, not with an arrival or a logo.', 'Show hands, food, a tool or a face up close.', 'A title of up to seven words that says something people do not expect.', 'In organic Reels, let people hear sound or a voice right away.'])}
<h2>Good hook rate, low hold rate: the opening promised more than the video delivers</h2>
{ul(['The second shot has to continue what the first one opened.', 'Cut introductions and general sentences.', 'Give people something to wait for: a result, an answer, a price.'])}
<h2>Hook rate is not everything</h2>
<p>In our data, the ability to stop people had almost nothing to do with the cost of a purchase. A video that stops everyone also brings people who will never buy. Treat it as the first filter and decide by the <a href="/en/cost-per-acquisition/">cost per customer</a>.</p>''',
     [('What is the difference between hook rate and CTR?', 'Hook rate measures whether people stop, CTR whether they click. A video can have a great hook and no clicks because nobody understands what it offers.'), ('Can I measure hook rate for organic Reels?', 'Instagram shows how many people skipped a Reel at the start and the average watch time. Use those instead.')],
     ['Hook rate = 3-second plays divided by impressions.', 'Meta ads average 25% (Billo, 2026), while the middle of our own ads is about 20%.', 'Fix a low hook in the first second and a low hold with cuts in the middle.', 'Decide where your money goes by cost per customer, not by hook rate.'], 'Hook rate', ['cost-per-acquisition', 'video-ad-hooks', 'what-sells-in-video-ads']))
