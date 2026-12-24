"""Slovník: pojmy z reklamy s kalkulačkou a příkladem. Každý pojem česky i anglicky."""
from pages import page, ul, ol
from kusy import calc, bench, tiles, num, data

U = '2026-12-23'


def dvojice(cs, en):
    """cs a en: (slug, title, desc, h1, lead, body, faq, short, label, rel)."""
    for lang, x, other in (('cs', cs, 'en/' + en[0]), ('en', en, cs[0])):
        slug, title, desc, h1, lead, body, faq, short, label, rel = x
        page(slug, title, desc, h1, lead, body, faq, videos=[], kind='slovnik', label=label, updated=U, published=U, lang=lang, alt=other, short=short, rel=rel)


dvojice(
    ('roas', 'ROAS: co to je, výpočet a kalkulačka | Reklo', 'ROAS říká, kolik korun tržeb přinese koruna v reklamě. Vzorec, kalkulačka i s marží, jaký ROAS je dobrý a kdy vás číslo ošálí.',
     'ROAS: co to je a jak ho spočítat', 'ROAS (return on ad spend) říká, kolik korun tržeb vám vrátila jedna koruna utracená v reklamě. Když za 10 000 Kč reklamy prodáte za 40 000 Kč, ROAS je 4.',
     f'''<h2>Kalkulačka ROAS</h2>
{calc('roas', 'cs')}
<h2>Vzorec</h2>
<p><b>ROAS = tržby z reklamy ÷ útrata za reklamu.</b> Někdy se píše v procentech: ROAS 4 je totéž co 400 %.</p>
<h2>Jaký ROAS je dobrý</h2>
<p>Záleží na marži, ne na průměru trhu. Hranici, kde jste na nule, spočítáte jednoduše: 100 děleno marží v procentech.</p>
<div class="tw"><table><thead><tr><th>Marže před reklamou</th><th>Na nule jste při</th><th>Co to znamená</th></tr></thead><tbody>
<tr><th>20 %</th><td>ROAS 5</td><td>Elektronika, zboží jiných značek. Z první objednávky se reklama zaplatí málokdy.</td></tr>
<tr><th>40 %</th><td>ROAS 2,5</td><td>Běžný e-shop s vlastní nákupní cenou.</td></tr>
<tr><th>60 %</th><td>ROAS 1,7</td><td>Vlastní výroba, kosmetika, doplňky.</td></tr>
<tr><th>80 %</th><td>ROAS 1,25</td><td>Služby, vouchery, kurzy.</td></tr>
</tbody></table></div>
<p>Podle přehledu WebFX dosahují reklamy na Facebooku v průměru ROAS 2,79. E-shop s marží 20 % by na takovém čísle prodělával, salon s marží 80 % by vydělal víc než dvojnásobek útraty.</p>
<h2>Kdy vás ROAS ošálí</h2>
{ul(['<b>Vracející se zákazníci.</b> Kdo by nakoupil i bez reklamy, číslo nafoukne. Sledujte zvlášť nové zákazníky.', '<b>Opakované nákupy.</b> U kávy nebo salonu první objednávka reklamu zaplatit nemusí, vydělá až třetí návštěva.', '<b>Malý rozpočet.</b> ROAS 12 při útratě 500 Kč je jedna šťastná objednávka, ne výsledek.', '<b>Meta počítá po svém.</b> Připíše si i nákup do dne po zhlédnutí. Porovnejte součet s tím, co opravdu přišlo na účet.'])}
<h2>Jak ROAS zvednout</h2>
{ol(['<b>Zkontrolujte cíl kampaně.</b> Největší rozdíl, jaký jsme kdy naměřili: u jednoho e-shopu vyšel nákup z kampaně nastavené na přidání do košíku pětkrát dráž než z kampaně nastavené na nákup.', '<b>Přidejte různá videa.</b> Meta rozdělí rozpočet sama. Lepší video poznáte podle toho, kolik peněz unese, než začne nákup zdražovat. Co mají ta nejsilnější společného, je v článku o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.', '<b>Zvedněte průměrnou objednávku.</b> Doprava zdarma od určité částky nebo výhodný set zvednou ROAS bez jediné změny v reklamě.', '<b>Vraťte zákazníky.</b> Druhý nákup po e-mailu nestojí v reklamě nic.'])}''',
     [('Jaký je rozdíl mezi ROAS a ROI?', 'ROAS porovnává útratu za reklamu s tržbami. ROI počítá se ziskem po odečtení všech nákladů. Reklama s ROAS 3 může mít záporné ROI, když je marže nízká.'), ('Co je PNO?', 'Podíl nákladů na obratu, opačný pohled na totéž. ROAS 4 odpovídá PNO 25 %. V Česku ho používá hlavně Sklik a Heureka.'), ('Jaký ROAS nastavit jako cíl v Metě?', 'Začněte o něco pod hranicí, kde jste na nule. Příliš vysoký cíl kampaň udusí, protože Meta nenajde dost lidí, kteří ho splní.')],
     ['ROAS = tržby z reklamy děleno útratou.', 'Na nule jste při ROAS 100 ÷ marže v procentech.', 'ROAS 4 je totéž co PNO 25 %.', 'Sledujte zvlášť nové zákazníky, jinak vás číslo ošálí.'], 'ROAS', ['cpa', 'konverzni-pomer', 'co-prodava-ve-video-reklamach']),
    ('roas-calculator', 'ROAS Calculator and Formula (With Break-Even) | Reklo', 'Calculate ROAS and see whether you actually make money. Free calculator with margin, the formula, what a good ROAS is and when the number misleads.',
     'ROAS calculator', 'ROAS (return on ad spend) tells you how many dollars of revenue one dollar of advertising brought back. Spend $1,000, sell $4,000, and your ROAS is 4. Add your margin and the calculator shows whether you kept anything.',
     f'''<h2>Calculate your ROAS</h2>
{calc('roas', 'en')}
<h2>The ROAS formula</h2>
<p><b>ROAS = revenue from ads ÷ ad spend.</b> It is sometimes written as a percentage: a ROAS of 4 equals 400%.</p>
<h2>What is a good ROAS</h2>
<p>It depends on your margin, not on the market average. Your break-even point is simple to work out: 100 divided by your margin in percent.</p>
<div class="tw"><table><thead><tr><th>Margin before ads</th><th>Break-even</th><th>What it means</th></tr></thead><tbody>
<tr><th>20%</th><td>ROAS 5</td><td>Electronics, other people's brands. The first order rarely pays for the ad.</td></tr>
<tr><th>40%</th><td>ROAS 2.5</td><td>A typical online store with its own buying price.</td></tr>
<tr><th>60%</th><td>ROAS 1.7</td><td>Your own products, cosmetics, accessories.</td></tr>
<tr><th>80%</th><td>ROAS 1.25</td><td>Services, vouchers, courses.</td></tr>
</tbody></table></div>
<p>According to WebFX, Facebook ads average a ROAS of 2.79. A store with a 20% margin would lose money at that number, while a salon with an 80% margin would make more than twice what it spent.</p>
<h2>When ROAS misleads you</h2>
{ul(['<b>Returning customers.</b> People who would have bought anyway inflate the number. Track new customers separately.', '<b>Repeat purchases.</b> For coffee or a salon the first order may not pay for the ad. The third visit does.', '<b>A small budget.</b> A ROAS of 12 on $30 of spend is one lucky order, not a result.', '<b>Meta counts its own way.</b> It also claims purchases made within a day of seeing an ad. Compare the total with what really arrived in your account.'])}
<h2>How to raise it</h2>
{ol(['<b>Check the campaign objective.</b> The biggest gap we ever measured: for one online store, a purchase from a campaign set to add to cart cost five times more than from a campaign set to purchases.', '<b>Add different videos.</b> Meta splits the budget itself. A better video shows in how much money it can take before purchases get more expensive. What the strongest ones have in common is in our article on <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.', '<b>Raise the average order.</b> Free shipping from a certain amount or a bundle lifts ROAS without touching the ad.', '<b>Bring customers back.</b> A second purchase after an e-mail costs nothing in ads.'])}''',
     [('What is the difference between ROAS and ROI?', 'ROAS compares ad spend with revenue. ROI looks at profit after all costs. An ad with a ROAS of 3 can have a negative ROI if the margin is thin.'), ('How do I calculate break-even ROAS?', 'Divide 100 by your margin in percent. With a 40% margin you break even at 100 ÷ 40 = 2.5.'), ('What target ROAS should I set in Meta?', 'Start slightly below your break-even point. A target that is too high chokes the campaign, because Meta cannot find enough people to meet it.')],
     ['ROAS = revenue from ads divided by ad spend.', 'You break even at a ROAS of 100 ÷ margin in percent.', 'Facebook ads average 2.79 across industries (WebFX).', 'Track new customers separately, or the number will fool you.'], 'ROAS calculator', ['cost-per-acquisition', 'conversion-rate-calculator', 'what-sells-in-video-ads']))

dvojice(
    ('cpm', 'CPM: co to je, výpočet a kalkulačka | Reklo', 'CPM je cena za tisíc zobrazení reklamy. Vzorec, kalkulačka oběma směry, kolik stojí CPM na Facebooku v Česku a proč ho neladit jako první.',
     'CPM: cena za tisíc zobrazení', 'CPM (cost per mille) říká, kolik zaplatíte za tisíc zobrazení reklamy. Je to cena pozornosti: tolik stojí, že vás Facebook, Instagram nebo TikTok lidem vůbec ukáže.',
     f'''<h2>Kalkulačka CPM</h2>
{calc('cpm', 'cs')}
<h2>Vzorec</h2>
<p><b>CPM = útrata ÷ počet zobrazení × 1 000.</b> Reklama za 5 000 Kč s 60 000 zobrazeními má CPM 83 Kč.</p>
<h2>Kolik zobrazení koupíte za rozpočet</h2>
{calc('cpmi', 'cs')}
<h2>Kolik stojí CPM v Česku</h2>
<p>Podle srovnání Lebesgue za rok 2026 vychází tisíc zobrazení e-shopové reklamy na Facebooku v Česku na 5,70 dolaru, tedy něco přes sto korun. Ve Spojených státech je to 16,08 dolaru. Před Vánoci a na Black Friday cena roste, protože inzerují všichni, v lednu zase klesá.</p>
<h2>Proč nízké CPM nestačí</h2>
<p>Levné zobrazení je k ničemu, když u něj nikdo nezůstane. Reklama s CPM 80 Kč, na kterou klikne jeden člověk z tisíce, je dražší než reklama s CPM 160 Kč, na kterou kliknou čtyři. Proto se CPM čte vždycky spolu s <a href="/ctr/">CTR</a> a s cenou za zákazníka.</p>
<h2>Co CPM snižuje</h2>
{ul(['<b>Reklama, na kterou lidé reagují.</b> Meta dává přednost obsahu, který lidi zajímá, a účtuje za něj méně.', '<b>Širší publikum.</b> Úzké cílení je dražší, protože se o stejné lidi přetahuje víc firem.', '<b>Víc různých videí.</b> Když stejnou reklamu vidí titíž lidé pokolikáté, cena roste.', '<b>Všechna umístění.</b> Reels a Stories bývají levnější než hlavní kanál.'])}''',
     [('Co znamená zkratka CPM?', 'Cost per mille, latinsky mille je tisíc. Jde o cenu za tisíc zobrazení reklamy.'), ('Jaký je rozdíl mezi CPM a CPC?', 'U CPM platíte za zobrazení, u CPC za kliknutí. Facebook a Instagram účtují zobrazení a cenu za kliknutí z ní dopočítají.'), ('Je vysoké CPM špatně?', 'Jen když nepřináší výsledek. Reklama na byty má CPM několikrát vyšší než reklama na trička a může se vyplatit víc.')],
     ['CPM = útrata děleno zobrazeními krát tisíc.', 'V Česku vychází na Facebooku kolem 5,70 dolaru (Lebesgue, 2026).', 'Čtěte ho vždycky s CTR a s cenou za zákazníka.', 'Nejvíc ho snižuje reklama, na kterou lidé reagují.'], 'CPM', ['ctr', 'cpc', 'kolik-stoji-reklama-na-facebooku']),
    ('cpm-calculator', 'CPM Calculator: Cost Per Thousand Impressions | Reklo', 'Free CPM calculator that works both ways: cost per thousand impressions, or how many impressions your budget buys. Formula and 2026 benchmarks.',
     'CPM calculator', 'CPM (cost per mille) is what you pay for a thousand ad impressions. Enter your spend and impressions to get the CPM, or your budget and CPM to see how many impressions it buys.',
     f'''<h2>Calculate CPM</h2>
{calc('cpm', 'en')}
<h2>How many impressions does a budget buy</h2>
{calc('cpmi', 'en')}
<h2>The CPM formula</h2>
<p><b>CPM = spend ÷ impressions × 1,000.</b> An ad that cost $500 and was shown 45,000 times has a CPM of $11.11.</p>
<h2>What is a good CPM</h2>
<p>It depends mostly on the country and the season. In Lebesgue's 2026 comparison of ecommerce accounts, a thousand Facebook impressions cost $16.08 in the United States, $5.70 in the Czech Republic and $1.36 in India. Prices climb before Christmas and on Black Friday, when everyone advertises, and fall again in January.</p>
<h2>Why a low CPM is not enough</h2>
<p>A cheap impression is worthless if nobody stops for it. An ad with an $8 CPM that one person in a thousand clicks is more expensive than an ad with a $16 CPM that gets four clicks. Always read CPM together with the <a href="/en/click-through-rate/">click-through rate</a> and the cost per customer.</p>
<h2>What brings CPM down</h2>
{ul(['<b>An ad people respond to.</b> Meta prefers content that interests people and charges less for it.', '<b>A broader audience.</b> Narrow targeting costs more, because more companies compete for the same people.', '<b>More different videos.</b> When the same people see the same ad again and again, the price goes up.', '<b>All placements.</b> Reels and Stories are usually cheaper than the main feed.'])}''',
     [('What does CPM stand for?', 'Cost per mille. Mille is Latin for a thousand, so it is the cost of a thousand ad impressions.'), ('What is the difference between CPM and CPC?', 'With CPM you pay for impressions, with CPC for clicks. Facebook and Instagram charge for impressions and work out the cost per click from that.'), ('Is a high CPM bad?', 'Only if it brings no results. Ads for homes cost several times more per thousand than ads for T-shirts and can still pay off better.')],
     ['CPM = spend divided by impressions, times 1,000.', 'On Facebook it averages $16.08 in the US and $5.70 in the Czech Republic (Lebesgue, 2026).', 'Read it together with the click-through rate and the cost per customer.', 'Ads people respond to lower it the most.'], 'CPM calculator', ['click-through-rate', 'cost-per-click', 'how-much-do-facebook-ads-cost']))

dvojice(
    ('ctr', 'CTR: co to je, výpočet a jaké je dobré | Reklo', 'CTR říká, kolik procent lidí na reklamu klikne. Vzorec, kalkulačka, průměrné CTR na Facebooku v roce 2026 a co ho v našich kampaních zvedalo.',
     'CTR: míra prokliku', 'CTR (click-through rate) říká, kolik lidí ze sta na reklamu klikne, když ji uvidí. Je to nejrychlejší zkouška, jestli reklama někoho zajímá.',
     f'''<h2>Kalkulačka CTR</h2>
{calc('ctr', 'cs')}
<h2>Vzorec</h2>
<p><b>CTR = kliknutí ÷ zobrazení × 100.</b> Ve Správci reklam si dejte pozor na dva sloupce: „CTR (vše)“ počítá i kliknutí na profil nebo na „zobrazit víc“. Pro rozhodování používejte „CTR (míra prokliku odkazu)“.</p>
<h2>Jaké CTR je dobré</h2>
{tiles([('1,93 %', 'průměr kampaní na návštěvnost webu na Facebooku'), ('2,70 %', 'průměr kampaní na poptávky')])}
<p class="src">WordStream by LocaliQ, Facebook Ads Benchmarks 2026, údaje z USA.</p>
<p>U placeného vyhledávání bývá CTR vyšší, protože člověk zrovna něco hledá. Na Facebooku a Instagramu ho vyrušujete, takže se čísla porovnávat nedají.</p>
<h2>Co CTR v našich kampaních zvedalo</h2>
{ul(['<b>Člověk, který mluví z vlastní zkušenosti.</b> Věty jako „u nás“ nebo „já jsem“ zvedaly proklik u všech tří značek.', '<b>Jeden konkrétní přínos.</b> Stejné video s konkrétním přínosem v textu dostalo 73 % rozpočtu, s obecnou větou 14 %.', '<b>První vteřina v pohybu.</b> Ruce, jídlo, nástroj. Předvádění produktu lidi nezastavilo.', '<b>Měkké světlo a skutečné prostředí.</b> Tvrdý kontrast a vyleštěný obraz proklik snižovaly.'])}
<h2>Vysoké CTR a žádné objednávky</h2>
<p>Když lidé klikají a nenakupují, reklama slíbila něco jiného, než našli na webu. Zkontrolujte, jestli stránka otevře totéž, o čem video mluvilo: stejný produkt, stejnou cenu, stejná slova. Pak se podívejte na <a href="/konverzni-pomer/">konverzní poměr</a>.</p>''',
     [('Je CTR 1 % málo?', 'U kampaně na návštěvnost webu je to pod průměrem, u reklamy na nákupy může být v pořádku. Rozhoduje, kolik stojí jeden zákazník.'), ('Proč CTR po týdnu klesá?', 'Stejní lidé vidí stejnou reklamu opakovaně. Přidejte další video s jiným začátkem.'), ('Zvýší CTR tlačítko nebo emoji?', 'Málo. O kliknutí rozhodne první věta a obraz, ne tlačítko.')],
     ['CTR = kliknutí děleno zobrazeními krát sto.', 'Průměr na Facebooku je 1,93 % u návštěvnosti a 2,70 % u poptávek.', 'Sledujte proklik odkazu, ne „CTR (vše)“.', 'Vysoké CTR bez objednávek ukazuje na problém na webu.'], 'CTR', ['cpc', 'cpm', 'co-prodava-ve-video-reklamach']),
    ('click-through-rate', 'Click-Through Rate (CTR): Calculator and Benchmarks | Reklo', 'CTR is the share of people who click an ad when they see it. Calculator, formula, 2026 Facebook benchmarks and what raised it in our own campaigns.',
     'Click-through rate (CTR)', 'CTR tells you how many people out of a hundred click an ad when they see it. It is the fastest test of whether the ad interests anyone.',
     f'''<h2>CTR calculator</h2>
{calc('ctr', 'en')}
<h2>The formula</h2>
<p><b>CTR = clicks ÷ impressions × 100.</b> Mind the two columns in Ads Manager: "CTR (all)" also counts clicks on your profile or on "see more". Use "CTR (link click-through rate)" for decisions.</p>
<h2>What is a good CTR</h2>
{tiles([('1.93%', 'average for Facebook traffic campaigns'), ('2.70%', 'average for lead campaigns')])}
<p class="src">WordStream by LocaliQ, Facebook Ads Benchmarks 2026, US data.</p>
<p>Paid search usually has a higher CTR, because people are looking for something. On Facebook and Instagram you interrupt them, so the two cannot be compared.</p>
<h2>What raised CTR in our campaigns</h2>
{ul(['<b>A person speaking from experience.</b> Lines like "at our place" or "I did this" lifted click-through for all three brands.', '<b>One concrete benefit.</b> With a concrete benefit in the text the same video got 73% of the budget, with a general line 14%.', '<b>The first second in motion.</b> Hands, food, a tool. Simply presenting the product did not stop people.', '<b>Soft light and a real place.</b> Hard contrast and a polished picture lowered click-through.'])}
<h2>A high CTR and no orders</h2>
<p>When people click but do not buy, the ad promised something they did not find on the website. Check that the page opens on what the video talked about: the same product, the same price, the same words. Then look at your <a href="/en/conversion-rate-calculator/">conversion rate</a>.</p>''',
     [('Is a 1% CTR low?', 'For a traffic campaign it is below average, for a sales campaign it can be fine. What matters is the cost of one customer.'), ('Why does CTR drop after a week?', 'The same people keep seeing the same ad. Add another video with a different opening.'), ('Will a button or emoji raise CTR?', 'Hardly. The first line and the picture decide, not the button.')],
     ['CTR = clicks divided by impressions, times 100.', 'Facebook averages 1.93% for traffic and 2.70% for lead campaigns.', 'Watch the link click-through rate, not "CTR (all)".', 'A high CTR without orders points to a problem on the website.'], 'Click-through rate', ['cost-per-click', 'cpm-calculator', 'what-sells-in-video-ads']))

dvojice(
    ('cpc', 'CPC: cena za proklik, výpočet a kalkulačka | Reklo', 'CPC je cena za jedno kliknutí na reklamu. Vzorec, kalkulačka, která rovnou spočítá i cenu zákazníka, a průměrné CPC na Facebooku v roce 2026.',
     'CPC: cena za proklik', 'CPC (cost per click) říká, kolik vás stojí jeden člověk, který z reklamy klikne na web. Samo o sobě moc neřekne. Zajímavé začne být, až k němu přidáte, kolik lidí z webu nakoupí.',
     f'''<h2>Kalkulačka CPC a ceny zákazníka</h2>
{calc('cpc', 'cs')}
<h2>Vzorec</h2>
<p><b>CPC = útrata ÷ počet kliknutí.</b> Cenu jednoho zákazníka dostanete, když CPC vydělíte konverzním poměrem webu. Při CPC 7 Kč a konverzním poměru 2 % stojí zákazník 350 Kč.</p>
<h2>Kolik stojí proklik</h2>
<p>V kampaních na návštěvnost webu na Facebooku byl v roce 2026 průměr 0,60 dolaru za kliknutí, o rok dřív 0,70 (WordStream, údaje z USA). V Česku bývá proklik levnější, protože je levnější i <a href="/cpm/">zobrazení</a>. Ve vyhledávání Googlu se cena liší podle slova: za „reklamní agenturu“ dá konkurence stovky, za „recept na bábovku“ korunu.</p>
<h2>Proč nehonit nejlevnější proklik</h2>
<p>Meta umí najít lidi, kteří rádi klikají, a prodá vám je levně. Jenže klikají na všechno a nekoupí nic. Když chcete objednávky, zvolte ve Správci reklam cíl Prodeje, ne Návštěvnost. Proklik zdraží a zákazník zlevní.</p>
<h2>Co proklik zlevní</h2>
{ul(['<b>Vyšší CTR.</b> Když ze stejných zobrazení klikne dvakrát víc lidí, je proklik poloviční. Pomáhá silnější první vteřina a konkrétní text.', '<b>Víc verzí reklamy.</b> Pusťte tři až pět různých videí a rozpočet nechte téhle soutěži.', '<b>Klidnější období.</b> V lednu a únoru je pozornost levnější než v listopadu.'])}''',
     [('Jaké CPC je dobré?', 'Takové, při kterém vás zákazník stojí míň, než vám vydělá. Pro salon s ziskem 1 600 Kč na zákaznici ročně může být i 20 Kč za klik výborných.'), ('Platím na Facebooku za kliknutí?', 'Obvykle za zobrazení. Cena za proklik je dopočítaná. Platbu za kliknutí jde nastavit jen u některých cílů.'), ('Čím se liší CPC a PPC?', 'PPC (pay per click) je způsob reklamy, kde platíte za kliknutí, třeba Sklik nebo Google Ads. CPC je cena toho jednoho kliknutí.')],
     ['CPC = útrata děleno počtem kliknutí.', 'Cena zákazníka = CPC děleno konverzním poměrem.', 'Průměr na Facebooku v USA je 0,60 dolaru (2026).', 'Nejlevnější kliknutí často přivedou lidi, kteří nekoupí.'], 'CPC', ['ctr', 'cpa', 'ppc-reklama']),
    ('cost-per-click', 'Cost Per Click (CPC): Calculator and 2026 Averages | Reklo', 'CPC is the price of one click on your ad. Calculator that also shows the cost of a customer, the formula and average Facebook CPC in 2026.',
     'Cost per click (CPC)', 'CPC tells you what one visitor from an ad costs. On its own it says little. It gets interesting once you add how many of those visitors buy.',
     f'''<h2>CPC and cost per customer calculator</h2>
{calc('cpc', 'en')}
<h2>The formula</h2>
<p><b>CPC = spend ÷ clicks.</b> Divide it by your website's conversion rate and you get the cost of one customer. With a $0.70 CPC and a 2% conversion rate, a customer costs $35.</p>
<h2>What a click costs</h2>
<p>For Facebook traffic campaigns the 2026 average is $0.60 a click, down from $0.70 a year earlier (WordStream, US data). In Google search the price depends on the word: competitors pay tens of dollars for "personal injury lawyer" and cents for "banana bread recipe".</p>
<h2>Why not to chase the cheapest click</h2>
<p>Meta knows who likes to click and will sell you those people cheaply. The trouble is they click on everything and buy nothing. If you want orders, choose the Sales objective in Ads Manager, not Traffic. Clicks get more expensive and customers get cheaper.</p>
<h2>What makes clicks cheaper</h2>
{ul(['<b>A higher CTR.</b> When twice as many people click out of the same impressions, a click costs half. A stronger first second and a concrete text help.', '<b>More versions of the ad.</b> Run three to five different videos and let the budget follow the winner.', '<b>A quieter season.</b> Attention is cheaper in January and February than in November.'])}''',
     [('What is a good CPC?', 'One at which a customer costs you less than they earn you. For a salon that makes $160 a year per client, even $1 a click can be excellent.'), ('Do I pay per click on Facebook?', 'Usually you pay for impressions and the cost per click is worked out from that. Paying per click is available only for some objectives.'), ('What is the difference between CPC and PPC?', 'PPC (pay per click) is a type of advertising where you pay for clicks, such as Google Ads. CPC is the price of that one click.')],
     ['CPC = spend divided by clicks.', 'Cost per customer = CPC divided by conversion rate.', 'The 2026 Facebook average is $0.60 for traffic campaigns in the US.', 'The cheapest clicks often bring people who do not buy.'], 'Cost per click', ['click-through-rate', 'cost-per-acquisition', 'how-much-do-facebook-ads-cost']))

dvojice(
    ('cpa', 'CPA: cena za zákazníka, výpočet a kalkulačka | Reklo', 'CPA je cena, za kterou vám reklama přivede jednoho zákazníka. Kalkulačka spočítá, jestli se reklama vyplácí, i když zákazník přijde víckrát.',
     'CPA: cena za jednoho zákazníka', 'CPA (cost per acquisition) říká, kolik vás stojí jeden nový zákazník, poptávka nebo rezervace. Pro malou firmu je to nejdůležitější číslo z celé reklamy.',
     f'''<h2>Kalkulačka: vyplácí se vám reklama?</h2>
{calc('cpa', 'cs')}
<h2>Vzorec</h2>
<p><b>CPA = útrata ÷ počet nových zákazníků.</b> Počítejte jen ty, kteří opravdu přišli z reklamy, a jen jednou.</p>
<h2>Kolik si můžete dovolit</h2>
<p>Většina firem počítá se ziskem z první objednávky a reklamu vypne moc brzo. Podívejte se na celý rok. Klientka salonu, na které vyděláte 400 Kč a přijde čtyřikrát, má hodnotu 1 600 Kč. Když vás její získání stojí 500 Kč, je to skvělý obchod, i když na první návštěvě proděláte.</p>
<p>Pro srovnání: jeden kontakt z kampaní na poptávky na Facebooku stál v roce 2026 v USA průměrně 27,39 dolaru (WordStream).</p>
<h2>Rozpočet podle počtu zákazníků</h2>
{calc('budget', 'cs')}
<h2>Jak cenu za zákazníka snížit</h2>
{ol(['<b>Nastavte správný cíl.</b> Nákup, rezervaci nebo poptávku, ne návštěvnost ani košík. U jednoho e-shopu jsme mezi nákupem a košíkem naměřili pětinásobný rozdíl v ceně zákazníka.', '<b>Pusťte tři až pět různých videí.</b> Meta dá peníze tomu, které je unese, a cena drží déle.', '<b>Zkraťte cestu.</b> Z reklamy rovnou na stránku s jednou nabídkou a jedním tlačítkem.', '<b>Odpovídejte do hodiny.</b> Poptávka, na kterou odpovíte druhý den, je často ztracená.', '<b>Vypínejte podle CPA, ne podle lajků.</b> Reklama se stovkou lajků a bez objednávky je drahá.'])}''',
     [('Jaký je rozdíl mezi CPA a CAC?', 'CPA počítá jen útratu za reklamu. CAC (customer acquisition cost) přidává i práci, nástroje a agenturu. Pro malou firmu stačí začít s CPA.'), ('Kolik zákazníků potřebuji, abych číslu věřil?', 'Aspoň dvacet až třicet na jednu reklamu. Tři objednávky jsou náhoda.'), ('Co když se platí v hotovosti na místě?', 'Ptejte se každého nového zákazníka, odkud o vás ví, a zapisujte si to. Měsíc čárek na papíře dá přesnější číslo než žádné měření.')],
     ['CPA = útrata děleno počtem nových zákazníků.', 'Porovnávejte ho s tím, co zákazník vydělá za rok, ne za první nákup.', 'Pod dvacet zákazníků na reklamu je výsledek spíš náhoda.', 'Nejvíc ho změní cíl kampaně: nákup, ne košík ani návštěvnost.'], 'CPA', ['roas', 'cpc', 'kolik-stoji-reklama-na-facebooku']),
    ('cost-per-acquisition', 'Cost Per Acquisition (CPA) Calculator | Reklo', 'CPA is what one new customer from ads costs you. The calculator shows whether your ads pay off, including repeat visits, and how to bring the cost down.',
     'Cost per acquisition (CPA)', 'CPA tells you what one new customer, lead or booking costs. For a small business it is the most important number in advertising.',
     f'''<h2>Calculator: do your ads pay off?</h2>
{calc('cpa', 'en')}
<h2>The formula</h2>
<p><b>CPA = spend ÷ new customers.</b> Count only those who really came from the ad, and count them once.</p>
<h2>How much can you afford</h2>
<p>Most businesses look at the profit from the first order and switch the ad off too early. Look at the whole year. A salon client who earns you $40 and comes four times is worth $160. If winning her costs $50, that is a great deal, even though the first visit loses money.</p>
<p>For comparison: one lead from Facebook lead campaigns cost $27.39 on average in the US in 2026 (WordStream).</p>
<h2>A budget based on customers</h2>
{calc('budget', 'en')}
<h2>How to bring the cost down</h2>
{ol(['<b>Set the right objective.</b> Purchases, bookings or leads, not traffic or add to cart. For one online store we measured a fivefold difference between purchases and add to cart.', '<b>Run three to five different videos.</b> Meta gives the money to the one that can take it and the price holds longer.', '<b>Shorten the path.</b> From the ad straight to a page with one offer and one button.', '<b>Answer within the hour.</b> A lead you answer tomorrow is often lost.', '<b>Switch ads off by CPA, not by likes.</b> An ad with a hundred likes and no order is expensive.'])}''',
     [('What is the difference between CPA and CAC?', 'CPA counts only ad spend. CAC (customer acquisition cost) also includes work, tools and agency fees. A small business can start with CPA.'), ('How many customers do I need before I trust the number?', 'At least twenty to thirty per ad. Three orders are luck.'), ('What if people pay in cash on site?', 'Ask every new customer how they found you and write it down. A month of tally marks on paper beats no tracking at all.')],
     ['CPA = spend divided by new customers.', 'Compare it with what a customer earns you in a year, not on the first purchase.', 'With fewer than twenty customers per ad the result is mostly luck.', 'The campaign objective changes it most: purchases, not traffic or add to cart.'], 'Cost per acquisition', ['roas-calculator', 'cost-per-click', 'how-much-do-facebook-ads-cost']))

dvojice(
    ('konverzni-pomer', 'Konverzní poměr: výpočet, kalkulačka a dobrá hodnota | Reklo', 'Konverzní poměr říká, kolik návštěvníků webu nakoupí. Vzorec, kalkulačka, obvyklé hodnoty e-shopů v roce 2026 a šest věcí, které ho zvednou.',
     'Konverzní poměr', 'Konverzní poměr říká, kolik lidí ze sta návštěvníků webu udělá to, co od nich chcete: nakoupí, objedná se nebo pošle poptávku.',
     f'''<h2>Kalkulačka konverzního poměru</h2>
{calc('cr', 'cs')}
<h2>Vzorec</h2>
<p><b>Konverzní poměr = objednávky ÷ návštěvy × 100.</b> Používejte pořád stejný základ. Když jednou dělíte návštěvami a jindy návštěvníky, čísla se srovnat nedají.</p>
<h2>Jaký konverzní poměr je dobrý</h2>
{tiles([('1,4 %', 'medián obchodů na Shopify'), ('4 %', 'nejlepších deset procent obchodů')])}
<p class="src">Littledata, červenec až říjen 2026.</p>
<p>U služeb bývá číslo vyšší, protože poslat poptávku nic nestojí. Kampaně na poptávky na Facebooku mají v USA průměr 8,54 % (WordStream, 2026). Lidé z reklamy na sítích nakupují méně často než ti, kteří vás hledali jménem, a na mobilu méně než na počítači. Porovnávejte proto každý zdroj zvlášť.</p>
<h2>Šest věcí, které ho zvednou</h2>
{ol(['<b>Stejný slib.</b> Stránka začíná tím, o čem mluvila reklama.', '<b>Cena bez hledání.</b> Kdo ji nenajde do pár vteřin, odejde.', '<b>Rychlost na mobilu.</b> Otevřete svůj web na telefonu mimo wifi a počítejte.', '<b>Skutečné fotky a video.</b> Zboží v ruce řekne víc než výřez na bílém pozadí.', '<b>Méně polí ve formuláři.</b> Jméno, telefon, hotovo.', '<b>Odpověď na nejčastější obavu.</b> Doprava, vrácení, co když mi to nesedne.'])}''',
     [('Co je konverze?', 'Akce, kterou chcete, aby návštěvník udělal. V e-shopu nákup, u salonu rezervace, u řemeslníka poptávka nebo telefonát.'), ('Kolik návštěv potřebuji, abych číslu věřil?', 'Aspoň tisíc. Při stovce návštěv udělá jediná objednávka celý procentní bod.'), ('Mám ladit web, nebo reklamu?', 'Když lidé klikají a nenakupují, začněte webem. Když neklikají, začněte reklamou.')],
     ['Konverzní poměr = objednávky děleno návštěvami krát sto.', 'Polovina obchodů na Shopify má méně než 1,4 %, nejlepší desetina přes 4 %.', 'Pod tisíc návštěv číslu moc nevěřte.', 'Nejčastější chyba: stránka mluví o něčem jiném než reklama.'], 'Konverzní poměr', ['cpc', 'cpa', 'roas']),
    ('conversion-rate-calculator', 'Conversion Rate Calculator and Benchmarks | Reklo', 'Calculate your conversion rate and see what half a point more would earn you. Formula, 2026 online store benchmarks and six ways to raise it.',
     'Conversion rate calculator', 'The conversion rate tells you how many visitors out of a hundred do what you want: buy, book or send an enquiry. The calculator also shows what a small improvement is worth.',
     f'''<h2>Calculate your conversion rate</h2>
{calc('cr', 'en')}
<h2>The formula</h2>
<p><b>Conversion rate = orders ÷ visits × 100.</b> Always use the same base. If you divide by visits once and by visitors the next time, the numbers cannot be compared.</p>
<h2>What is a good conversion rate</h2>
{tiles([('1.4%', 'median Shopify store'), ('4%', 'top ten percent of stores')])}
<p class="src">Littledata, July to October 2026.</p>
<p>Services usually score higher, because sending an enquiry costs nothing. Facebook lead campaigns average 8.54% in the US (WordStream, 2026). People who come from social ads buy less often than those who searched for you by name, and less on a phone than on a computer, so compare each source on its own.</p>
<h2>Six things that raise it</h2>
{ol(['<b>The same promise.</b> The page opens with what the ad talked about.', '<b>A price without searching.</b> People who cannot find it in a few seconds leave.', '<b>Speed on a phone.</b> Open your site on mobile data and count.', '<b>Real photos and video.</b> A product in someone\'s hand says more than a cut-out on white.', '<b>Fewer form fields.</b> Name, phone, done.', '<b>An answer to the most common worry.</b> Shipping, returns, what if it does not fit.'])}''',
     [('What counts as a conversion?', 'The action you want a visitor to take. In a store it is a purchase, for a salon a booking, for a contractor an enquiry or a call.'), ('How many visits do I need before I trust the number?', 'At least a thousand. With a hundred visits, a single order makes a whole percentage point.'), ('Should I fix the website or the ad?', 'If people click but do not buy, start with the website. If they do not click, start with the ad.')],
     ['Conversion rate = orders divided by visits, times 100.', 'Half of Shopify stores are below 1.4%, the top tenth is above 4%.', 'Do not trust the number below a thousand visits.', 'The most common mistake: the page talks about something else than the ad.'], 'Conversion rate calculator', ['cost-per-click', 'cost-per-acquisition', 'roas-calculator']))


# ---------------------------------------------------------------- zapojení
from obory_nazvy import OB


def tab_zapojeni(cs):
    b = bench('cs'); r = sorted(OB, key=lambda g: -b[g][1]); l = 'cs' if cs else 'en'; p = '\u00a0%' if cs else '%'
    h = ('Obor', 'Obvyklé', 'Lepší čtvrtina od', 'Nejlepší desetina od', 'Příspěvků') if cs else ('Industry', 'Typical', 'Top quarter from', 'Top tenth from', 'Posts')
    return ('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{OB[g][0 if cs else 1]}</th><td>{num(b[g][1], l, 1)}{p}</td><td>{num(b[g][2], l, 1)}{p}</td><td>{num(b[g][3], l, 1)}{p}</td><td>{num(b[g][4], l)}</td></tr>' for g in r) + '</tbody></table></div>')


N = sum(v[4] for g, v in bench('cs').items() if g in OB); NF = sum(v[5] for g, v in bench('cs').items() if g in OB)
dvojice(
    ('engagement-rate', 'Engagement rate: kalkulačka a běžné hodnoty podle oboru | Reklo', f'Spočítejte si engagement rate a porovnejte ho se svým oborem. Kalkulačka s hodnotami ze {N // 1000} tisíc příspěvků firem v {len(OB)} oborech.',
     'Engagement rate: kalkulačka a běžné hodnoty', 'Engagement rate (míra zapojení) říká, kolik lidí ze sta, kteří příspěvek viděli, na něj nějak zareagovalo. Tady si ho spočítáte a rovnou uvidíte, jak na tom je váš obor.',
     f'''<h2>Kalkulačka</h2>
{calc('er', 'cs', b={g: v[:4] for g, v in bench('cs').items() if g in OB}, n={g: OB[g][0] for g in OB}, d='restaurace')}
<h2>Vzorec</h2>
<p><b>Engagement rate = (lajky + komentáře + sdílení + uložení) ÷ zhlédnutí × 100.</b> Někdo místo zhlédnutí dosazuje počet sledujících. To dávalo smysl dřív, když příspěvky viděli hlavně oni. Dnes je většina zhlédnutí od lidí, kteří vás nesledují, a číslo podle sledujících proto neříká skoro nic.</p>
<h2>Běžné hodnoty podle oboru</h2>
<p>Hodnoty z {num(N, 'cs')} příspěvků od {num(NF, 'cs')} firem a profilů z oboru na TikToku, převážně z USA. „Obvyklé“ znamená, že polovina příspěvků má víc a polovina míň.</p>
{tab_zapojeni(True)}
<p class="src">TikTok-10M, příspěvky z let 2022 až 2025, bez placených reklam. Vlastní výpočet Reklo.</p>
<h2>Co z čísla vyčtete</h2>
{ul(['<b>Lajk je nejslabší reakce.</b> Pochválí, ale nikam video neposune.', '<b>Sdílení a uložení</b> jsou cennější. Kdo video pošle kamarádovi, přivede vám dalšího diváka zadarmo.', '<b>Vysoké zapojení a málo zhlédnutí</b> znamená, že obsah je dobrý, ale začátek nezastaví nové lidi. Zkuste stejné video s jinou první vteřinou.', '<b>Hodně zhlédnutí a nízké zapojení</b> bývá u videí, která viděli cizí lidé. To je v pořádku, dosah roste právě tak.'])}''',
     [('Jaký engagement rate je dobrý?', 'Ze zhlédnutí obvykle 4 až 6 procent. Nejlepší čtvrtina příspěvků firem začíná podle oboru mezi 5 a 12 procenty.'), ('Proč mi klesá, když mám víc zhlédnutí?', 'Protože video vidí i lidé, kteří vás neznají, a ti reagují méně než sledující. Pokles při rostoucích zhlédnutích je dobrá zpráva.'), ('Platí hodnoty i pro Instagram?', 'Přibližně. Data jsou z TikToku. Reels se šíří podobně, proto je berte jako orientační srovnání.')],
     ['Engagement rate = všechny reakce děleno zhlédnutími krát sto.', 'Počítejte ho ze zhlédnutí, ne ze sledujících.', 'Obvyklá hodnota firem je 4 až 6 %.', 'Sdílení a uložení mají větší cenu než lajky.'], 'Engagement rate', ['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'hook-rate', 'jak-natocit-reels']),
    ('engagement-rate-calculator', 'Engagement Rate Calculator With Industry Benchmarks | Reklo', f'Calculate your engagement rate and compare it with your industry. Benchmarks from {N // 1000},000 posts by businesses in {len(OB)} industries.',
     'Engagement rate calculator', 'Enter the numbers of a post and see its engagement rate next to typical values for your industry. The benchmarks come from more than 170,000 posts by businesses.',
     f'''<h2>Calculate your engagement rate</h2>
{calc('er', 'en', b={g: v[:4] for g, v in bench('en').items() if g in OB}, n={g: OB[g][1] for g in OB}, d='restaurace')}
<h2>The formula</h2>
<p><b>Engagement rate = (likes + comments + shares + saves) ÷ views × 100.</b> Some people divide by followers instead of views. That made sense when followers were the ones who saw your posts. Today most views come from people who do not follow you, so a rate based on followers says very little.</p>
<h2>Typical values by industry</h2>
<p>Based on {num(N, 'en')} TikTok posts by {num(NF, 'en')} businesses and professionals, mostly in the US. "Typical" means half of the posts score higher and half lower.</p>
{tab_zapojeni(False)}
<p class="src">TikTok-10M, posts from 2022 to 2025, paid ads excluded. Calculated by Reklo.</p>
<h2>How to read the number</h2>
{ul(['<b>A like is the weakest signal.</b> It is a compliment, but it takes the video nowhere.', '<b>Shares and saves</b> are worth more. Someone who sends your video to a friend brings you another viewer for free.', '<b>High engagement and few views</b> mean the content is good but the opening does not stop new people. Try the same video with a different first second.', '<b>Many views and low engagement</b> are common for videos seen by strangers. That is fine, this is how reach grows.'])}''',
     [('What is a good engagement rate?', 'Measured by views, 4 to 6 percent is typical. The top quarter of business posts starts between 5 and 12 percent depending on the industry.'), ('Why does it drop when I get more views?', 'Because the video reaches people who do not know you, and they react less than followers. A lower rate with growing views is good news.'), ('Do the benchmarks apply to Instagram?', 'Roughly. The data comes from TikTok. Reels spread in a similar way, so treat them as a guide.')],
     ['Engagement rate = all reactions divided by views, times 100.', 'Use views, not followers.', 'A typical value for businesses is 4 to 6%.', 'Shares and saves are worth more than likes.'], 'Engagement rate calculator', ['what-gets-more-views-on-tiktok-and-instagram', 'hook-rate-benchmark', 'how-to-make-reels-for-business']))

dvojice(
    ('hook-rate', 'Hook rate a hold rate: výpočet a dobré hodnoty | Reklo', 'Hook rate říká, kolik lidí reklama zastaví, hold rate, kolik jich vydrží. Vzorce, kde čísla najít ve Správci reklam a jak zlepšit začátek videa.',
     'Hook rate a hold rate', 'Hook rate říká, kolik lidí ze sta video zastaví aspoň na tři vteřiny. Hold rate, kolik z nich vydrží dál. Dohromady ukážou, jestli je problém na začátku, nebo uprostřed.',
     f'''<h2>Vzorce</h2>
<p><b>Hook rate = přehrání aspoň 3 vteřiny ÷ zobrazení × 100.</b><br><b>Hold rate = přehrání aspoň 15 vteřin (ThruPlay) ÷ přehrání aspoň 3 vteřiny × 100.</b></p>
<p>Ve Správci reklam je hotové nenajdete. Vytvořte si vlastní metriku: Sloupce, Přizpůsobit sloupce, Vytvořit vlastní metriku. Do čitatele dejte „Přehrání videa po 3 sekundách“, do jmenovatele „Imprese“.</p>
<h2>Jaké hodnoty jsou dobré</h2>
<div class="tw"><table><thead><tr><th>Hook rate</th><th>Co znamená</th></tr></thead><tbody><tr><th>pod 15 %</th><td>Lidé jedou dál. Vyměňte první vteřinu.</td></tr><tr><th>15 až 25 %</th><td>Obvyklá reklama malé firmy.</td></tr><tr><th>25 až 35 %</th><td>Silný začátek.</td></tr><tr><th>nad 35 %</th><td>Výjimečné. Udělejte další verze se stejným začátkem.</td></tr></tbody></table></div>
<p class="src">Orientační hodnoty z reklam firem naší skupiny. V každém oboru se trochu liší, porovnávejte hlavně vlastní videa mezi sebou.</p>
<h2>Nízký hook rate: začátek nezastaví</h2>
{ul(['Začněte uprostřed děje, ne příchodem ani logem.', 'Ukažte ruce, jídlo, nástroj nebo tvář zblízka.', 'Titulek do sedmi slov, který řekne něco, co člověk nečeká.', 'U organických Reels ať je hned slyšet zvuk nebo hlas.'])}
<h2>Dobrý hook rate a nízký hold rate: začátek slíbil víc, než video dává</h2>
{ul(['Hned druhý záběr musí pokračovat v tom, co první otevřel.', 'Vystřihněte představování a obecné věty.', 'Dejte divákovi na co čekat: výsledek, odpověď, cenu.'])}
<h2>Hook rate není všechno</h2>
<p>V našich datech samotná schopnost zastavit s cenou nákupu skoro nesouvisela. Video, u kterého se zastaví každý, přivede i lidi, kteří nic nekoupí. Berte ho jako první filtr. Rozhodujte podle <a href="/cpa/">ceny za zákazníka</a>.</p>''',
     [('Čím se liší hook rate a CTR?', 'Hook rate měří, jestli se člověk zastaví, CTR, jestli klikne. Video může mít výborný hook a nikdo na něj neklikne, protože není jasné, co nabízí.'), ('Dá se hook rate změřit u organických Reels?', 'Instagram u Reels ukazuje, kolik lidí video přeskočilo hned na začátku a jak dlouho se v průměru dívali. Použijte ta čísla místo něj.')],
     ['Hook rate = třívteřinová přehrání děleno zobrazeními.', 'Obvyklá reklama malé firmy má 15 až 25 %.', 'Nízký hook opravíte první vteřinou, nízký hold střihem uprostřed.', 'O penězích rozhoduje cena zákazníka, ne hook.'], 'Hook rate', ['ctr', 'jak-zacit-reklamni-video', 'co-prodava-ve-video-reklamach']),
    ('hook-rate-benchmark', 'Hook Rate and Hold Rate: Formula and Benchmarks | Reklo', 'Hook rate shows how many people an ad stops, hold rate how many stay. Formulas, how to add them in Ads Manager, benchmarks and fixes.',
     'Hook rate and hold rate', 'Hook rate tells you how many people out of a hundred a video stops for at least three seconds. Hold rate tells you how many of them stay. Together they show whether the problem is the opening or the middle.',
     f'''<h2>The formulas</h2>
<p><b>Hook rate = 3-second video plays ÷ impressions × 100.</b><br><b>Hold rate = ThruPlays (15 seconds) ÷ 3-second plays × 100.</b></p>
<p>Ads Manager does not show them ready-made. Create a custom metric: Columns, Customize columns, Create custom metric. Put "3-second video plays" on top and "Impressions" below.</p>
<h2>What is a good hook rate</h2>
<div class="tw"><table><thead><tr><th>Hook rate</th><th>What it means</th></tr></thead><tbody><tr><th>under 15%</th><td>People keep scrolling. Replace the first second.</td></tr><tr><th>15 to 25%</th><td>A usual small business ad.</td></tr><tr><th>25 to 35%</th><td>A strong opening.</td></tr><tr><th>over 35%</th><td>Exceptional. Make more versions with the same opening.</td></tr></tbody></table></div>
<p class="src">Rough values from the ads of our own companies. They differ by industry, so compare your own videos with each other first.</p>
<h2>Low hook rate: the opening does not stop anyone</h2>
{ul(['Start in the middle of the action, not with an arrival or a logo.', 'Show hands, food, a tool or a face up close.', 'A title of up to seven words that says something people do not expect.', 'In organic Reels, let people hear sound or a voice right away.'])}
<h2>Good hook rate, low hold rate: the opening promised more than the video delivers</h2>
{ul(['The second shot has to continue what the first one opened.', 'Cut introductions and general sentences.', 'Give people something to wait for: a result, an answer, a price.'])}
<h2>Hook rate is not everything</h2>
<p>In our data, the ability to stop people had almost nothing to do with the cost of a purchase. A video that stops everyone also brings people who will never buy. Treat it as the first filter and decide by the <a href="/en/cost-per-acquisition/">cost per customer</a>.</p>''',
     [('What is the difference between hook rate and CTR?', 'Hook rate measures whether people stop, CTR whether they click. A video can have a great hook and no clicks because nobody understands what it offers.'), ('Can I measure hook rate for organic Reels?', 'Instagram shows how many people skipped a Reel at the start and the average watch time. Use those instead.')],
     ['Hook rate = 3-second plays divided by impressions.', 'A usual small business ad gets 15 to 25%.', 'Fix a low hook in the first second and a low hold with cuts in the middle.', 'Money is decided by the cost per customer, not by the hook.'], 'Hook rate', ['click-through-rate', 'video-ad-hooks', 'what-sells-in-video-ads']))
