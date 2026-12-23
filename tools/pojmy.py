"""Pojmy a návody, které lidé hledají nejčastěji: UGC, KPI, lead, výzva k akci, remarketing, pixel, algoritmus, dosah."""
from pages import page, ul, ol
from kusy import calc, copylist, bars2, data, num

U = '2026-12-23'


def p(lang, slug, title, desc, h1, lead, body, faq, short=None, label=None, rel=(), alt=None, kind='slovnik'):
    page(slug, title, desc, h1, lead, body, faq, videos=[], kind=kind, label=label or h1, updated=U, published=U, lang=lang, alt=alt, short=short, rel=list(rel))


def tab(head, rows):
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'


# ------------------------------------------------------------------ UGC
p('cs', 'ugc', 'UGC: co to je, kolik stojí a jak získat UGC videa | Reklo',
  'UGC je obsah, který o firmě natočí zákazník nebo najatý tvůrce, ne firma sama. Kolik UGC video stojí v Česku, jak napsat zadání a na co si dát pozor.',
  'UGC: co to je a jak ho použít v reklamě',
  'UGC (user generated content) je obsah, který o firmě vytvořil někdo jiný než firma sama: recenze, fotka zákaznice v nových šatech, video s rozbalováním krabice. V reklamě se tak dnes říká i videím, která na objednávku natočí najatý tvůrce a vypadají jako od běžného člověka.',
  f'''<h2>Tři druhy UGC</h2>
{tab(('Druh', 'Kdo ho točí', 'Cena', 'Kdy se hodí'), [
    ('Od zákazníků', 'Lidé, kteří u vás opravdu nakoupili', 'zdarma nebo za malou odměnu', 'Recenze, důvěra, příběhy na Instagramu'),
    ('Od najatých tvůrců', 'Tvůrce, který točí na zakázku a na svůj profil nic nedává', 'zhruba 500 až 2 000 Kč za video přímo, 5 000 až 6 500 Kč přes agenturu', 'Reklamy, když potřebujete víc tváří'),
    ('Od lidí ve firmě', 'Vy, kuchař, kadeřnice, skladník', 'čas', 'Skoro vždycky. Nikdo nezná vaši práci líp'),
])}
<p class="src">Ceny v Česku podle přehledu Loudavým krokem. V USA uvádí Influee medián 175 dolarů za video.</p>
<h2>Proč UGC v reklamě funguje</h2>
<p>Lidé na telefonu přeskakují to, co na první pohled vypadá jako reklama. Video natočené v kuchyni jim chvíli trvá zařadit. Druhý důvod je praktičtější: Meta potřebuje dostávat videa, která se od sebe opravdu liší, a pět různých lidí udělá pět různých videí samo od sebe.</p>
<h2>Jak získat UGC od zákazníků</h2>
{ol(['<b>Řekněte si o něj ve správnou chvíli.</b> Tři dny po doručení nebo hned po povedené službě.', '<b>Chtějte jednu konkrétní věc.</b> „Natočte patnáct vteřin, jak vypadá pokoj s novou lampou“ dostanete spíš než „pošlete nám video“.', '<b>Nabídněte drobnost.</b> Slevu na příště nebo kávu. U recenze nesmí být odměna podmíněná tím, že bude dobrá.', '<b>Nechte si potvrdit souhlas.</b> Stačí zpráva, ale musí být jasné, že video použijete i v reklamě.'])}
<h3>Zpráva ke zkopírování</h3>
{copylist(['Dobrý den, moc děkujeme za objednávku. Natočil(a) byste nám patnáct vteřin, jak to u vás doma vypadá? Na výšku, telefonem, klidně bez mluvení. Za video Vám pošleme slevu 200 Kč na příště.', 'Děkujeme, video je moc hezké. Souhlasíte s tím, že ho použijeme na našem webu, na Instagramu a v placené reklamě? Stačí odepsat ano.'], 'cs')}
<h2>Zadání pro tvůrce</h2>
<p>Dobré zadání má půl stránky. Tohle v něm má být:</p>
{ul(['<b>První dvě vteřiny.</b> Co je vidět a co zazní. Zbytek si tvůrce poskládá.', '<b>Jedna věc, kterou si má člověk zapamatovat.</b> Ne pět výhod.', '<b>Co se nesmí říct.</b> Hlavně u kosmetiky, doplňků stravy a zdraví.', '<b>Tři různé začátky.</b> Zbytek videa může být stejný. Levně tak získáte tři reklamy.', '<b>Práva.</b> Kde a jak dlouho smíte video používat. Placená reklama se často účtuje zvlášť.'])}
<h2>Umělý zákazník není UGC</h2>
<p>Nástroje dnes vyrobí mluvícího člověka, který nikdy neexistoval. Jako herec v reklamě může být v pořádku. Jakmile ale tvrdí, že si výrobek koupil a je nadšený, je to falešná recenze, a ta je v Evropě i v USA zakázaná. Od srpna 2026 navíc v EU platí povinnost označit záběry z umělé inteligence, které by divák pokládal za skutečné.</p>
<p>Reklo si proto zákazníky nevymýšlí. Pracuje s vašimi skutečnými záběry a fotkami.</p>''',
  [('Co znamená zkratka UGC?', 'User generated content, česky obsah vytvořený uživateli. Patří sem recenze, fotky, videa i komentáře zákazníků.'), ('Kolik stojí UGC video?', 'V Česku zhruba 500 až 2 000 Kč při přímé domluvě s tvůrcem. Přes agenturu, která dodá i scénář a střih, 5 000 až 6 500 Kč.'), ('Jaký je rozdíl mezi UGC tvůrcem a influencerem?', 'Influencerovi platíte za to, že video uvidí jeho sledující. UGC tvůrci jen za video, které pak použijete sami. Sledující mít nemusí.'), ('Musí se UGC označit jako reklama?', 'Když tvůrce video zveřejní na svém profilu za odměnu, ano. Když ho pustíte jako placenou reklamu z účtu firmy, označí ho síť sama.')],
  ['UGC je obsah od zákazníků nebo najatých tvůrců, ne od firmy.', 'Video od tvůrce stojí v Česku zhruba 500 až 2 000 Kč.', 'Chtějte tři různé začátky a jeden zbytek, získáte tři reklamy.', 'Vymyšlený zákazník je falešná recenze.'], 'UGC', ('jak-natocit-recenzi-zakaznika', 'influencer', 'co-prodava-ve-video-reklamach'), 'en/what-is-ugc')

p('en', 'what-is-ugc', 'What Is UGC? Meaning, Rates and How to Get It | Reklo',
  'UGC is content about a business made by customers or hired creators instead of the brand. What it costs in 2026, how to get it, a brief template and the rules.',
  'What is UGC?',
  'UGC stands for user-generated content: anything about a business that the business did not make itself. A review, a photo of a customer in her new dress, an unboxing. In advertising the word now also covers videos that brands order from creators and that look like they came from a regular person.',
  f'''<h2>Three kinds of UGC</h2>
{tab(('Kind', 'Who films it', 'Cost', 'Good for'), [
    ('From customers', 'People who really bought from you', 'free or a small thank-you', 'Reviews, trust, stories'),
    ('From UGC creators', 'Someone who films to order and posts nothing on their own profile', '$150 to $300 per video, median about $175', 'Ads, when you need more faces'),
    ('From your team', 'You, the chef, the stylist, the person in the warehouse', 'time', 'Almost always. Nobody knows your work better'),
])}
<p class="src">Creator rates: Influee, 2026. Collabstr reports an average of $154 per UGC project.</p>
<h2>Why UGC works in ads</h2>
<p>People skip whatever looks like an ad at first glance. A video shot in a kitchen takes them a moment to place. The second reason is more practical: Meta needs videos that are really different from each other, and five different people make five different videos on their own.</p>
<h2>How to get UGC from customers</h2>
{ol(['<b>Ask at the right moment.</b> Three days after delivery, or right after a job went well.', '<b>Ask for one specific thing.</b> "Film fifteen seconds of the lamp in your room" gets more answers than "send us a video".', '<b>Offer something small.</b> A discount or a coffee. For a review, the reward must not depend on the review being good.', '<b>Get permission in writing.</b> A message is enough, but it has to say that you will use the video in ads too.'])}
<h3>Messages to copy</h3>
{copylist(['Hi, thank you so much for your order! Would you film fifteen seconds of how it looks at your place? Vertical, on your phone, no talking needed. We will send you $10 off your next order.', 'Thank you, the video is lovely. Are you OK with us using it on our website, on Instagram and in paid ads? Just reply yes.'], 'en')}
<h2>A brief that creators can use</h2>
<p>A good brief is half a page. It should include:</p>
{ul(['<b>The first two seconds.</b> What we see and what we hear. The creator can build the rest.', '<b>One thing to remember.</b> Not five benefits.', '<b>What must not be said.</b> Especially for cosmetics, supplements and health.', '<b>Three different openings.</b> The rest can stay the same. It is the cheapest way to get three ads.', '<b>Rights.</b> Where and for how long you can use it. Paid use is often charged extra, typically 30 to 50 percent.'])}
<h2>An AI customer is not UGC</h2>
<p>Tools can now generate a talking person who never existed. As an actor in an ad that can be fine. The moment that person claims to have bought the product and loved it, it is a fake testimonial. The FTC rule that took effect in October 2024 bans those, including AI-generated ones, with fines per violation.</p>
<p>That is why Reklo does not invent customers. It works with your real footage and photos.</p>''',
  [('What does UGC stand for?', 'User-generated content. It covers reviews, photos, videos and comments made by customers instead of the brand.'), ('How much does a UGC video cost?', 'Most creators charge $150 to $300 for a short video. Beginners start around $50 to $100 and experienced creators ask $500 or more.'), ('What is a UGC creator?', 'Someone who films videos for brands to use in their own ads and profiles. Unlike an influencer, a UGC creator does not need followers, because you pay for the video and not for the audience.'), ('Do I have to disclose UGC?', 'If a creator posts it on their own profile and was paid or got a free product, yes. Ads you run from your own account are labeled by the platform.')],
  ['UGC is content made by customers or hired creators, not by the brand.', 'A creator video costs about $150 to $300 in 2026.', 'Order three openings and one body, and you get three ads.', 'An invented AI customer is a fake review and is banned by the FTC.'], 'What is UGC', ('how-to-film-a-customer-testimonial', 'ad-copy-examples', 'what-sells-in-video-ads'), 'ugc')

# ------------------------------------------------------------------ KPI
KPT = [('Noví zákazníci', '<a href="/cpa/">CPA</a>', 'útrata ÷ počet nových zákazníků', 'méně, než na zákazníkovi vyděláte'), ('Tržby e-shopu', '<a href="/roas/">ROAS</a>', 'tržby z reklamy ÷ útrata', 'víc než 100 ÷ marže v procentech'), ('Poptávky', '<a href="/lead/">cena za poptávku</a>', 'útrata ÷ počet poptávek', 'podle toho, kolik jich proměníte v zakázku'),
       ('Zaujmout na první pohled', '<a href="/hook-rate/">hook rate</a>', '3 vteřiny zhlédnutí ÷ zobrazení', '30 % a víc'), ('Lidé na webu', '<a href="/ctr/">CTR</a>', 'kliknutí ÷ zobrazení', 'kolem 1 až 2 %'), ('Web prodává', '<a href="/konverzni-pomer/">konverzní poměr</a>', 'objednávky ÷ návštěvy', 'medián e-shopů na Shopify je 1,4 %'),
       ('Běžné příspěvky baví', '<a href="/engagement-rate/">engagement rate</a>', 'reakce ÷ zhlédnutí', '4 až 5 % u místních firem')]
p('cs', 'kpi', 'KPI: co to je a které sledovat u reklamy a sítí | Reklo',
  'KPI jsou čísla, podle kterých poznáte, že se blížíte k cíli. Co zkratka znamená, sedm KPI pro reklamu a sociální sítě i s dobrou hodnotou a příklady.',
  'KPI: co to je a která čísla má sledovat malá firma',
  'KPI (key performance indicator, klíčový ukazatel výkonnosti) je číslo, podle kterého poznáte, jestli se blížíte k cíli. Malé firmě stačí dvě nebo tři. Tady je, jak je vybrat a jaká hodnota je dobrá.',
  f'''<h2>Čím se KPI liší od obyčejného čísla</h2>
<p>Instagram vám ukáže desítky čísel. KPI je jen to, podle kterého se <b>něco rozhodnete</b>. Když klesne počet sledujících a vy kvůli tomu neuděláte nic, není to KPI. Když stoupne cena za zákazníka a vy vypnete reklamu, je.</p>
<h2>Sedm KPI pro reklamu a sociální sítě</h2>
{tab(('Co chcete', 'KPI', 'Jak ho spočítat', 'Dobrá hodnota'), KPT)}
<h2>Jak si vybrat svoje dvě</h2>
{ol(['<b>Napište cíl jednou větou.</b> „V lednu chci dvacet nových klientek na barvení.“', '<b>Najděte číslo nejblíž penězům.</b> Tady je to cena za novou klientku, ne počet lajků.', '<b>Přidejte jedno číslo, které varuje dřív.</b> Třeba cenu za rezervaci online. Pohne se o týden dřív než tržby.', '<b>Určete hranici, za kterou něco uděláte.</b> „Když klientka stojí víc než 400 Kč, měním video.“'])}
<h2>Příklady pro tři firmy</h2>
{tab(('Firma', 'Hlavní KPI', 'Včasné varování'), [('Kadeřnictví', 'cena za novou klientku', 'počet dotazů na termín za týden'), ('E-shop', 'ROAS u nových zákazníků', 'cena za přidání do košíku'), ('Penzion', 'přímé rezervace za měsíc', 'návštěvy stránky s pokoji')])}
<h2>Čísla, která za KPI jen vypadají</h2>
{ul(['<b>Počet sledujících.</b> Na dosah má dnes malý vliv. Instagram ukazuje Reels hlavně lidem, kteří vás nesledují.', '<b>Lajky.</b> Příjemné, ale faktury z nich nezaplatíte.', '<b>Dosah bez cíle.</b> Sto tisíc lidí z druhého konce republiky kavárně nepomůže.'])}''',
  [('Co znamená zkratka KPI?', 'Key performance indicator, česky klíčový ukazatel výkonnosti.'), ('Kolik KPI mám mít?', 'Dvě až tři na jeden cíl. Když jich sledujete patnáct, nesledujete žádné.'), ('Jaký je rozdíl mezi KPI a cílem?', 'Cíl říká, kam chcete dojít: dvacet nových klientek. KPI je číslo, které průběžně ukazuje, jestli se tam dostanete.'), ('Jak často KPI kontrolovat?', 'U reklamy jednou týdně. Denní čísla skáčou náhodou a svádějí ke zbytečným změnám.')],
  ['KPI je číslo, podle kterého se něco rozhodnete.', 'Malé firmě stačí dvě: jedno blízko penězům a jedno, které varuje dřív.', 'Sledující a lajky KPI většinou nejsou.', 'Kontrolujte jednou týdně, ne denně.'], 'KPI', ('cpa', 'roas', 'engagement-rate'), 'en/social-media-kpis')
KPE = [('New customers', '<a href="/en/cost-per-acquisition/">CPA</a>', 'spend ÷ new customers', 'less than you earn on a customer'), ('Online sales', '<a href="/en/roas-calculator/">ROAS</a>', 'revenue from ads ÷ spend', 'more than 100 ÷ your margin in percent'), ('Leads', '<a href="/en/cost-per-lead-calculator/">cost per lead</a>', 'spend ÷ leads', 'depends on how many you close; US average $27.39'),
       ('A strong opening', '<a href="/en/hook-rate-benchmark/">hook rate</a>', '3-second views ÷ impressions', '30% and up'), ('Visitors', '<a href="/en/click-through-rate/">CTR</a>', 'clicks ÷ impressions', 'about 1 to 2%'), ('A website that sells', '<a href="/en/conversion-rate-calculator/">conversion rate</a>', 'orders ÷ visits', 'Shopify median 1.4%'),
       ('Posts people enjoy', '<a href="/en/engagement-rate-calculator/">engagement rate</a>', 'reactions ÷ views', '4 to 5% for local businesses')]
p('en', 'social-media-kpis', 'Social Media KPIs: 7 That Matter and Good Values | Reklo',
  'Marketing KPIs for a small business: which seven numbers to track in ads and social media, how to calculate them, what a good value is and which to ignore.',
  'Social media and marketing KPIs',
  'A KPI (key performance indicator) is a number that tells you whether you are getting closer to a goal. A small business needs two or three. Here is how to pick them and what a good value looks like.',
  f'''<h2>What makes a number a KPI</h2>
<p>Instagram shows you dozens of numbers. A KPI is only the one that makes you <b>decide something</b>. If your follower count drops and you change nothing, it is not a KPI. If your cost per customer rises and you pause the ad, it is.</p>
<h2>Seven KPIs for ads and social media</h2>
{tab(('What you want', 'KPI', 'How to calculate it', 'Good value'), KPE)}
<p class="src">Sources: WordStream 2026 (CTR, cost per lead), Littledata (conversion rate), our own analysis of 177,000 posts by businesses (engagement).</p>
<h2>How to pick your two</h2>
{ol(['<b>Write the goal in one sentence.</b> "In January I want twenty new color clients."', '<b>Find the number closest to money.</b> Here it is the cost per new client, not likes.', '<b>Add one number that warns you early.</b> The cost per online booking, for example. It moves a week before revenue does.', '<b>Set a line that triggers action.</b> "If a client costs more than $40, I change the video."'])}
<h2>Examples for three businesses</h2>
{tab(('Business', 'Main KPI', 'Early warning'), [('Hair salon', 'cost per new client', 'booking questions per week'), ('Online store', 'ROAS on new customers', 'cost per add to cart'), ('Small hotel', 'direct bookings per month', 'visits to the rooms page')])}
<h2>Numbers that only look like KPIs</h2>
{ul(['<b>Followers.</b> They have little effect on reach today. Reels are shown mostly to people who do not follow you.', '<b>Likes.</b> Pleasant, but they do not pay invoices.', '<b>Reach without a goal.</b> A hundred thousand people in another state will not help a coffee shop.'])}''',
  [('What does KPI stand for?', 'Key performance indicator.'), ('How many KPIs should I track?', 'Two or three per goal. If you track fifteen, you track none.'), ('What is the difference between a KPI and a metric?', 'Every KPI is a metric, but only the metrics you act on are KPIs.'), ('How often should I check them?', 'Once a week for ads. Daily numbers jump around by chance and tempt you into needless changes.')],
  ['A KPI is a number that makes you decide something.', 'Two are enough: one close to money and one that warns you early.', 'Followers and likes are usually not KPIs.', 'Check weekly, not daily.'], 'Social media KPIs', ('cost-per-acquisition', 'roas-calculator', 'engagement-rate-calculator'), 'kpi')

# ------------------------------------------------------------------ Lead
p('cs', 'lead', 'Lead: co to je v marketingu a kolik stojí (kalkulačka) | Reklo',
  'Lead je člověk, který vám nechal kontakt nebo poslal poptávku. Kolik stojí, jak spočítat, kolik za něj smíte dát, a proč levný lead často vyjde draho.',
  'Lead: co to je a kolik za něj můžete zaplatit',
  'Lead (česky poptávka nebo kontakt) je člověk, který projevil zájem a nechal vám na sebe spojení: vyplnil formulář, zavolal, napsal do zpráv. Ještě není zákazník. Kolik smí stát, záleží na tom, kolik takových lidí proměníte v zakázku.',
  f'''<h2>Kalkulačka ceny za lead</h2>
{calc('lead', 'cs')}
<h2>Kolik lead stojí</h2>
<p>V USA vychází podle přehledu WordStream 2026 průměrná poptávka z reklamy na Facebooku a Instagramu na 27,39 dolaru, tedy necelých 600 Kč. V Česku bývá levnější, protože je u nás levnější samotné zobrazení reklamy. Rozdíl mezi obory je ale mnohem větší než mezi zeměmi: přihláška na zkušební lekci stojí desetinu toho, co poptávka na rekonstrukci.</p>
<h2>Proč levný lead často vyjde draho</h2>
{tab(('', 'Rychlý formulář', 'Formulář na webu'), [('Útrata', '10 000 Kč', '10 000 Kč'), ('Poptávek', '50', '20'), ('Cena za poptávku', '200 Kč', '500 Kč'), ('Kolik z nich koupí', '4 %, tedy 2', '25 %, tedy 5'), ('Cena za zákazníka', '5 000 Kč', '2 000 Kč')])}
<p>Vymyšlený příklad, ale tenhle poměr zná každý, kdo zkoušel obojí. Formulář přímo na Facebooku se vyplní na dvě klepnutí a část lidí za hodinu neví, že něco vyplnila.</p>
<h2>Jak z leadů udělat zákazníky</h2>
{ol(['<b>Ozvěte se do hodiny.</b> Kdo poptává, píše třem firmám. Vyhrává ta, která odpoví první.', '<b>Přidejte jednu otázku navíc.</b> „Kdy by se Vám to hodilo?“ odradí ty, kdo jen klikali.', '<b>Pošlete něco konkrétního.</b> Termín a cenu od do, ne katalog.', '<b>Připomeňte se jednou.</b> Za tři dny, krátce a bez výčitek.'])}
<h2>Co natočit, když chcete poptávky</h2>
<p>U služeb fungují videa, kde konkrétní člověk pojmenuje situaci zákazníka a řekne, co se stane po odeslání formuláře. „Do hodiny zavoláme, přijedeme se podívat a cenu znáte ten samý den“ sníží strach víc než seznam výhod. Přesně podle toho staví Reklo reklamy, které mají přivést poptávky.</p>''',
  [('Co znamená lead generation?', 'Získávání kontaktů na lidi, kteří mají o vaši službu zájem. Dělá se reklamou s formulářem, stránkou s poptávkou nebo telefonem.'), ('Jaký je rozdíl mezi leadem a zákazníkem?', 'Lead projevil zájem, zákazník zaplatil. Mezi nimi je vaše odpověď, nabídka a termín.'), ('Je lepší formulář na Facebooku, nebo na webu?', 'Formulář na Facebooku přinese víc kontaktů, ten na webu obvykle lepší. Zkuste oba a porovnejte cenu za zákazníka, ne za kontakt.')],
  ['Lead je kontakt na člověka, který projevil zájem.', 'Smí stát tolik, kolik na zákazníkovi vyděláte, krát podíl těch, kdo koupí.', 'Levný kontakt bez zájmu je dražší než dražší kontakt se zájmem.', 'Kdo se ozve první, vyhrává.'], 'Lead', ('cpa', 'call-to-action', 'kolik-stoji-reklama-na-facebooku'), 'en/cost-per-lead-calculator')
p('en', 'cost-per-lead-calculator', 'Cost Per Lead Calculator: How Much Can You Pay? | Reklo',
  'Calculate your cost per lead and per customer and see the most you can pay. Includes 2026 benchmarks and why a cheap lead often turns out expensive.',
  'Cost per lead calculator',
  'A lead is someone who showed interest and left you a way to reach them: a form, a call, a message. What a lead may cost depends on how many of them you turn into customers. Enter your numbers and see your limit.',
  f'''<h2>Calculate your cost per lead</h2>
{calc('lead', 'en')}
<h2>What a lead costs on average</h2>
<p>According to WordStream 2026, the average lead from Facebook and Instagram ads in the US costs $27.39, with a conversion rate of 8.54 percent. The gap between industries is far bigger than any average: a sign-up for a trial class costs a tenth of a kitchen remodel request.</p>
<h2>Why a cheap lead is often expensive</h2>
{tab(('', 'Instant form', 'Form on your website'), [('Spend', '$1,000', '$1,000'), ('Leads', '50', '20'), ('Cost per lead', '$20', '$50'), ('Share who buy', '4%, so 2', '25%, so 5'), ('Cost per customer', '$500', '$200')])}
<p>The numbers are made up, but everyone who has tried both knows the pattern. An instant form takes two taps, and an hour later some people no longer know they filled it in.</p>
<h2>How to turn leads into customers</h2>
{ol(['<b>Reply within the hour.</b> People who ask for a quote write to three companies. The first answer wins.', '<b>Add one more question.</b> "When would you like it done?" filters out people who were only tapping.', '<b>Send something specific.</b> A date and a price range, not a brochure.', '<b>Follow up once.</b> After three days, short and without blame.'])}
<h2>What to film when you want leads</h2>
<p>For services, the videos that work have a real person who names the customer's situation and says what happens after the form is sent. "We call within an hour, come and look, and you know the price the same day" removes more fear than a list of benefits. That is how Reklo builds ads that are meant to bring leads.</p>''',
  [('How do I calculate cost per lead?', 'Divide ad spend by the number of leads. $1,000 and 40 leads means $25 per lead.'), ('What is a good cost per lead?', 'One where the customer still pays off. If you earn $400 on a customer and close one lead in five, you break even at $80 per lead.'), ('Are Facebook lead forms worth it?', 'They bring more contacts, a form on your website usually brings better ones. Try both and compare the cost per customer, not per lead.')],
  ['Cost per lead = ad spend divided by leads.', 'Your limit is the profit per customer times the share of leads that buy.', 'The US average on Meta is $27.39 (WordStream 2026).', 'A cheap lead without interest costs more than an expensive one with it.'], 'Cost per lead', ('cost-per-acquisition', 'how-much-do-facebook-ads-cost', 'call-to-action-examples'), 'lead')

# ------------------------------------------------------------------ CTA
VY = [('rez', 'Rezervace', ['Vyberte si termín', 'Zarezervujte stůl na pátek', 'Podívejte se na volné pokoje', 'Napište nám, ve čtvrtek máme volno', 'Domluvte si zkušební hodinu']), ('nakup', 'Nákup', ['Vyberte si velikost', 'Podívejte se na všechny barvy', 'Objednejte do čtvrtka, přijde do pátku', 'Vyzkoušejte jednu láhev', 'Sestavte si vlastní balíček']),
      ('popt', 'Poptávka', ['Pošlete nám fotku, cenu řekneme do hodiny', 'Zjistěte cenu pro svůj byt', 'Zavoláme Vám zítra dopoledne', 'Spočítejte si, kolik by to stálo', 'Domluvte si prohlídku']), ('rada', 'Vyzkoušení zdarma', ['Vyzkoušejte první lekci zdarma', 'Stáhněte si vzor smlouvy', 'Zeptejte se, odpovíme dnes', 'Podívejte se, jak to vypadá uvnitř'])]
CE = [('book', 'Bookings', ['Pick a time', 'Book a table for Friday', 'See available rooms', 'Text us, Thursday is open', 'Book a trial class']), ('buy', 'Sales', ['Find your size', 'See every color', 'Order by Thursday, get it Friday', 'Try one bottle', 'Build your own box']),
      ('lead', 'Quotes and leads', ['Send a photo, get a price within the hour', 'Get the price for your home', 'We will call you tomorrow morning', 'See what it would cost', 'Schedule a visit']), ('try', 'Free first step', ['Try the first class free', 'Download the checklist', 'Ask us, we answer today', 'Take a look inside'])]


def cta_list(xs, lang):
    from seznamy import vyber
    return vyber('p1', [(k, n, copylist(x, lang)) for k, n, x in xs])


p('cs', 'call-to-action', 'Call to action (výzva k akci): 19 příkladů a pravidla | Reklo',
  'Call to action je věta, která říká, co má člověk udělat dál. 19 příkladů ke zkopírování, kdy výzva pomáhá a kdy podle dat ubírá zhlédnutí.',
  'Call to action: příklady výzvy k akci',
  'Call to action (CTA, výzva k akci) je krátká věta, která řekne, co má člověk udělat teď. V reklamě ji potřebujete vždycky. V běžném příspěvku většinou škodí, a máme na to čísla.',
  f'''<h2>Příklady ke zkopírování</h2>
<p>Dobrá výzva slibuje malý, jasný krok a říká, co se stane potom.</p>
{cta_list(VY, 'cs')}
<h2>Čtyři pravidla</h2>
{ol(['<b>Jedna výzva na jednu reklamu.</b> Kdo má na výběr mezi webem, telefonem a zprávou, nevybere nic.', '<b>Sloveso a výsledek.</b> „Zjistěte cenu“ je lepší než „Více informací“.', '<b>Malý první krok.</b> „Vyberte si termín“ děsí méně než „Objednejte rekonstrukci“.', '<b>Ukažte, že je to snadné.</b> „Stačí poslat fotku“ odstraní nejčastější důvod, proč lidé nic neudělají.'])}
<h2>Kde má výzva být</h2>
<p>Ve videu na konci, ústy i textem na obrazovce, zhruba poslední tři vteřiny. V popisku reklamy hned v prvním řádku, protože zbytek se schová. A na stránce, kam reklama vede, musí být na první obrazovce tatáž věc, kterou jste slíbili.</p>
<h2>V běžných příspěvcích výzvy škodí</h2>
<p>Porovnali jsme 4,5 milionu příspěvků na TikToku, vždy s ostatními příspěvky téhož profilu:</p>
{bars2([('označte kamaráda', -5.7), ('objednejte hned', -7.8), ('odkaz v profilu', -10.1), ('sledujte nás', -10.6), ('sleva', -13.8), ('soutěž', -14.6)], 'cs', 'Zhlédnutí příspěvků s danou výzvou proti obvyklému příspěvku stejného profilu, 172 tisíc profilů.', 0)}
<p>Neznamená to, že zhlédnutí ubírá samotná věta. Příspěvky, které něco chtějí, bývají prostě méně zajímavé. Rozdělte si proto práci: příspěvky baví a pomáhají, reklama prodává.</p>
<h2>Které tlačítko vybrat v reklamě</h2>
{tab(('Chcete', 'Tlačítko', 'Proč'), [('Nákup na e-shopu', 'Nakoupit', 'Klikne ten, kdo opravdu chce nakupovat'), ('Rezervaci', 'Rezervovat', 'Řekne předem, co na stránce čeká'), ('Poptávku', 'Získat nabídku', 'Slibuje cenu, ne čtení'), ('Zprávu', 'Poslat zprávu', 'Nejnižší práh, ale musíte rychle odpovídat')])}''',
  [('Co znamená zkratka CTA?', 'Call to action, česky výzva k akci. Věta nebo tlačítko, které říká, co má člověk udělat.'), ('Jaký je příklad dobré výzvy k akci?', '„Pošlete nám fotku, cenu řekneme do hodiny.“ Krok je malý, výsledek jasný a je vidět, jak dlouho to trvá.'), ('Má mít každý příspěvek výzvu?', 'Ne. V datech ze 4,5 milionu příspěvků mají ty s výzvou méně zhlédnutí. Nechte si ji do reklamy a příběhů.')],
  ['V reklamě jedna výzva, na konci videa a v prvním řádku textu.', 'Sloveso a výsledek: „Zjistěte cenu“, ne „Více informací“.', 'V běžných příspěvcích jdou výzvy ruku v ruce s menším počtem zhlédnutí, o 6 až 15 %.'], 'Call to action', ('jak-napsat-text-k-reklame-na-facebooku', 'co-zvysuje-dosah-na-instagramu-a-tiktoku', 'ctr'), 'en/call-to-action-examples')
p('en', 'call-to-action-examples', 'Call to Action Examples: 19 to Copy, Plus What Data Says | Reklo',
  '19 call to action examples for ads and websites, sorted by goal. The rules behind a good CTA, and why the same words cost you views in an ordinary post.',
  'Call to action examples',
  'A call to action (CTA) is a short line that tells people what to do now. In an ad you always need one. In an ordinary post it usually hurts, and we have the numbers to show it.',
  f'''<h2>Examples to copy</h2>
<p>A good CTA promises a small, clear step and says what happens next.</p>
{cta_list(CE, 'en')}
<h2>Four rules</h2>
{ol(['<b>One CTA per ad.</b> People who can choose between a website, a phone number and a message choose nothing.', '<b>A verb and a result.</b> "Get the price" beats "Learn more".', '<b>A small first step.</b> "Pick a time" is less scary than "Order your renovation".', '<b>Show that it is easy.</b> "Just send a photo" removes the most common reason people do nothing.'])}
<h2>Where to put it</h2>
<p>In a video, at the end, spoken and on screen, for about the last three seconds. In the ad text, in the very first line, because the rest gets hidden. And the page behind the ad must show the same promise on its first screen.</p>
<h2>In ordinary posts, a CTA goes with fewer views</h2>
<p>We compared 4.5 million TikTok posts, each with the other posts of the same profile:</p>
{bars2([('tag a friend', -5.7), ('order now', -7.8), ('link in bio', -10.1), ('follow us', -10.6), ('discount', -13.8), ('giveaway', -14.6)], 'en', 'Views of posts with each call to action compared with the usual post of the same profile, 172,000 profiles.', 0)}
<p>That does not mean the sentence itself takes views away. Posts that want something are simply less interesting. So split the work: posts entertain and help, ads sell.</p>
<h2>Which ad button to choose</h2>
{tab(('You want', 'Button', 'Why'), [('Online sales', 'Shop Now', 'Attracts people who really want to buy'), ('Bookings', 'Book Now', 'Says in advance what the page is for'), ('Leads', 'Get Quote', 'Promises a price, not reading'), ('Messages', 'Send Message', 'The lowest threshold, but you have to answer fast')])}''',
  [('What is a call to action?', 'A sentence or a button that tells people what to do next, such as "Book a table for Friday".'), ('What is a strong CTA example?', '"Send a photo, get a price within the hour." The step is small, the result is clear and you know how long it takes.'), ('Should every social media post have a CTA?', 'No. In our data from 4.5 million posts, those with a CTA get fewer views. Save it for ads and stories.')],
  ['One CTA per ad, at the end of the video and in the first line of the text.', 'Use a verb and a result: "Get the price", not "Learn more".', 'In ordinary posts, CTAs go hand in hand with 6 to 15 percent fewer views.'], 'Call to action examples', ('ad-copy-examples', 'click-through-rate', 'what-gets-more-views-on-tiktok-and-instagram'), 'call-to-action')
