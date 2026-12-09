"""Generates the SEO pages of reklo.cz (obory a návody). Run: python3 tools/pages.py"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://reklo.cz'
APP = 'https://app.reklo.cz'

CSS = open(os.path.join(ROOT, 'tools', 'page.css')).read()

NAV = [
    ('/reklamni-videa-pro-restaurace/', 'Restaurace'),
    ('/reklamni-videa-pro-salony/', 'Salony'),
    ('/reklamni-videa-pro-e-shopy/', 'E-shopy'),
    ('/reklamni-videa-pro-remeslniky/', 'Řemeslníci'),
    ('/jak-natocit-reklamu-na-mobil/', 'Jak natočit reklamu na mobil'),
    ('/kolik-stoji-reklamni-video/', 'Kolik stojí reklamní video'),
    ('/jak-dlouhe-ma-byt-reklamni-video/', 'Jak dlouhé má být video'),
    ('/hodnoceni-reklamy-zdarma/', 'Hodnocení reklamy zdarma'),
]


def page(slug, title, desc, h1, lead, body, faq, cta='trial'):
    url = f'{SITE}/{slug}/'
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Reklo", "item": SITE + '/'},
        {"@type": "ListItem", "position": 2, "name": h1, "item": url}]}
    if cta == 'score':
        cta_html = f'<a class="btn" href="{APP}/hodnoceni">Ohodnotit reklamu zdarma</a><span>Stačí e-mail, bez karty.</span>'
    else:
        cta_html = f'<a class="btn" href="{SITE}/#top">Chci video zdarma</a><a class="btn btn-2" href="{APP}/hodnoceni">Ohodnotit reklamu, kterou už mám</a>'
    faq_html = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
    more = ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in NAV if u != f'/{slug}/')
    doc = f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="Reklo">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/media/og.png?v=2">
<meta name="theme-color" content="#000000">
<link rel="preload" href="/fonts/instrument-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/media/icon.svg?v=3" type="image/svg+xml">
<link rel="apple-touch-icon" href="/media/icon.png?v=3">
<script src="/t.js" defer></script>
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="in"><a class="logo" href="/">reklo<i></i></a><a class="login" href="https://app.reklo.cz/">Přihlásit</a><a class="btn btn-s" href="{SITE}/#top">Video zdarma</a></div></header>
<main>
<article class="in">
<nav class="crumbs" aria-label="Drobečková navigace"><a href="/">Reklo</a> <span aria-hidden="true">/</span> <span>{html.escape(h1)}</span></nav>
<h1>{html.escape(h1)}</h1>
<p class="lead">{lead}</p>
<div class="cta">{cta_html}</div>
{body}
<section class="box">
<h2>Vyzkoušejte to na svých záběrech</h2>
<p>Nahrajte pár záběrů z telefonu a za pár minut máte první reklamu zdarma, se skóre a scénářem, co natočit příště. Reklo stříhá podle toho, co nám v kampaních za přes 300 milionů korun skutečně prodávalo.</p>
<div class="cta">{cta_html}</div>
</section>
<section class="faq">
<h2>Časté otázky</h2>
{faq_html}
</section>
<section class="more">
<h2>Další návody a obory</h2>
<ul>{more}</ul>
</section>
</article>
</main>
<footer class="foot"><div class="in"><a href="/">reklo.cz</a><a href="/#cenik">Ceník</a><a href="/podminky.html">Obchodní podmínky</a><a href="/ochrana-udaju.html">Ochrana osobních údajů</a><p>Službu provozuje STRACTLY s.r.o., IČO 08314641, Nad Hliníkem 1202/2, 150 00 Praha 5.</p></div></footer>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, 'index.html'), 'w').write(doc)
    return url


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


RULES = ol([
    '<b>Klidný začátek bez obličeje v první vteřině.</b> Nejlépe fungovalo otevřít detailem nebo prostředím a člověka ukázat až chvíli potom. Hlasité intro a logo na začátku lidé přeskakují.',
    '<b>Člověk, který mluví naživo.</b> Reklamy, kde někdo mluví přímo do kamery, prodávaly víc než video s hudbou a titulky.',
    '<b>Příběh se zvratem.</b> Nejdřív problém nebo situace, pak změna. Bez posunu video působí jako katalog.',
    '<b>Nabídka až po problému.</b> Cena nebo výzva k akci fungovala nejlépe zhruba v šesté až osmé vteřině, ne hned na začátku.',
    '<b>Málo textu na obrazovce.</b> Krátké titulky k tomu, co člověk říká. Odstavce textu přes video sledovanost spíš srážejí.',
    '<b>Přirozené prostředí a teplé světlo.</b> Interiér, okno, měkké světlo. Ateliérový vzhled působí jako reklama a lidé ho rychleji odscrollují.',
])

pages = []

pages.append(page(
    'reklamni-videa-pro-restaurace',
    'Reklamní videa pro restaurace a kavárny | Reklo',
    'Jak natočit reklamu pro restauraci nebo kavárnu, která přivede hosty. Co natočit na telefon, jak dlouhé video udělat a kolik stojí. Video zdarma ze záběrů.',
    'Reklamní videa pro restaurace a kavárny',
    'Plný stůl v pátek večer nezařídí hezká fotka jídla. Zařídí ho video, které za patnáct vteřin ukáže, proč se k vám vyplatí jít právě dnes. Tady je, co natočit a jak z toho udělat reklamu, která přivede hosty.',
    f'''<h2>Co natočit v restauraci na telefon</h2>
{ul(['Kuchaře nebo majitele, jak jednou větou řekne, co dnes vaří a proč je to dobré.', 'Detail servírování: talíř, který právě odchází z pasu, nalévání vína, pára z polévky.', 'Sál nebo zahrádku ve chvíli, kdy se plní. Lidé chodí tam, kde už lidé jsou.', 'Hosta, který ochutná, a jeho reakci. Bez hraní, stačí se zeptat, jak mu chutná.'])}
<p>Točte na výšku, ve dne u okna nebo večer v teplém světle restaurace. Deset krátkých záběrů po pěti až deseti vteřinách stačí na celou sadu reklam.</p>
<h2>Jak má vypadat reklama restaurace, která plní stoly</h2>
<p>Z dat našich kampaní vychází několik pravidel, která platí i pro gastro:</p>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['Denní nebo polední menu pro lidi z okolí kanceláří, s cílením na pár kilometrů kolem.', 'Víkendový brunch nebo degustační večer s rezervací přes web nebo telefon.', 'Dárkové vouchery před Vánoci a Valentýnem.', 'Firemní akce a oslavy, kde jedna rezervace vydělá víc než celý večer běžného provozu.'])}''',
    [('Kolik stojí reklamní video pro restauraci?', 'Se střihačem obvykle tisíce korun za jedno krátké video. V Reklu vyjde reklama v plánu Start zhruba na 233 Kč, první video je zdarma.'),
     ('Musím mít profesionální kameru?', 'Ne. Stačí telefon. Reklamy natočené telefonem v přirozeném světle v našich kampaních fungovaly lépe než vyleštěná produkce.'),
     ('Jak dlouhá má být reklama pro restauraci?', 'Mezi 12 a 25 vteřinami. Organický post na Instagram nebo TikTok kratší, 7 až 15 vteřin.')],
))

pages.append(page(
    'reklamni-videa-pro-salony',
    'Reklamní videa pro kosmetické salony, kadeřnictví a wellness | Reklo',
    'Jak natočit reklamu pro kosmetický salon, kadeřnictví nebo wellness, která zaplní volné termíny. Co natočit na telefon a jak má video vypadat. První video zdarma.',
    'Reklamní videa pro salony, kadeřnictví a wellness',
    'Volný termín ve středu odpoledne je ztracená tržba. Video, které ukáže proměnu a člověka, ke kterému se klientka těší, ho zaplní rychleji než sleva. Tady je, co natočit a jak to sestříhat.',
    f'''<h2>Co natočit v salonu na telefon</h2>
{ul(['Proměnu před a po. Stejný úhel, stejné světlo, ať je rozdíl vidět na první pohled.', 'Detail práce: ruce, nástroj, struktura vlasů nebo pleti zblízka.', 'Vás nebo kolegyni, jak jednou dvěma větami řeknete, pro koho je ošetření a co klientce vyřeší.', 'Prostor salonu a uvítání klientky, ať je jasné, kam přijde.'])}
<p>Točte u okna nebo pod teplým světlem, ne pod zářivkou. Klientku se vždycky zeptejte, jestli ji můžete natáčet.</p>
<h2>Jak má vypadat reklama salonu</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['Volné termíny na tento týden, s cílením na ženy v okolí salonu.', 'Nové ošetření nebo procedura, ukázaná na skutečné klientce.', 'Dárkové poukazy před svátky.', 'Permanentky a balíčky, které vrací klientky pravidelně.'])}''',
    [('Kolik stojí reklamní video pro salon?', 'U střihače obvykle tisíce korun za video. V Reklu vyjde reklama v plánu Start zhruba na 233 Kč a první video je zdarma.'),
     ('Funguje proměna před a po i na Facebooku?', 'Ano, pokud je proměna vidět rychle a obě části jsou natočené ze stejného úhlu. Reklo ji umístí tak, aby divák vydržel až do výsledku.'),
     ('Můžu použít fotky místo videa?', 'Můžete, Reklo umí pracovat i s fotkami. Video s mluvícím člověkem ale v našich datech prodávalo víc.')],
))

pages.append(page(
    'reklamni-videa-pro-e-shopy',
    'Reklamní videa pro e-shopy, která prodávají | Reklo',
    'Jak natočit produktové video pro e-shop, které prodává na Facebooku, Instagramu a TikToku. Zkušenosti z kampaní e-shopu Magu s přes 10 000 objednávkami měsíčně z reklam.',
    'Reklamní videa pro e-shopy',
    'Produkt na bílém pozadí dnes na Instagramu skoro nikoho nezastaví. Prodává člověk, který produkt drží, používá a řekne, proč ho má rád. Tak to dělá i e-shop Magu, který z reklam udělá přes 10 000 objednávek měsíčně.',
    f'''<h2>Co natočit pro e-shop na telefon</h2>
{ul(['Rozbalení balíčku. První dojem, který zákazník zažije, až mu přijde objednávka.', 'Produkt v ruce a při použití, ne položený na stole.', 'Člověka, který jednou větou řekne, jaký problém mu produkt vyřešil.', 'Detail materiálu, chuti nebo funkce, kvůli které se produkt kupuje.'])}
<h2>Jak má vypadat reklama e-shopu</h2>
<p>V reklamách Magu, Taskeru a Vista Resortu se opakuje stejný vzorec:</p>
{RULES}
<h2>Kolik verzí reklamy potřebujete</h2>
<p>Jedna reklama nestačí. Z jednoho natáčení se vyplatí udělat několik verzí s jiným začátkem a jinou nabídkou, pustit je vedle sebe a za pár dní nechat běžet tu, která přináší nákupy. Reklo takové verze udělá automaticky a každou ohodnotí ještě před spuštěním.</p>''',
    [('Kolik stojí produktové video pro e-shop?', 'U střihače nebo agentury tisíce až desítky tisíc korun. V Reklu vyjde reklama v plánu Scale zhruba na 130 Kč, první video je zdarma.'),
     ('Potřebuji influencera?', 'Ne nutně. V našich datech fungoval nejlépe obyčejný člověk, který mluví přirozeně. Klidně majitel nebo kolega.'),
     ('Funguje to i pro TikTok?', 'Ano. Reklo připraví formát 9:16 pro Reels, Stories a TikTok a 4:5 pro feed Facebooku a Instagramu.')],
))

pages.append(page(
    'reklamni-videa-pro-remeslniky',
    'Reklamní videa pro řemeslníky a služby | Reklo',
    'Jak natočit reklamu pro řemeslníky, úklidové a servisní firmy, která přinese poptávky. Co natočit na zakázce a jak video sestříhat. Zkušenosti z kampaní Taskeru.',
    'Reklamní videa pro řemeslníky a služby',
    'Dobrého řemeslníka si lidé vybírají podle toho, jestli mu věří. Video z opravdové zakázky s člověkem, který práci dělá, vybuduje důvěru za patnáct vteřin. Takhle sbírá poptávky i úklidová služba Tasker.',
    f'''<h2>Co natočit na zakázce</h2>
{ul(['Stav před prací a po ní, ze stejného místa.', 'Sebe nebo kolegu při práci a jednu větu do kamery, co právě děláte a proč.', 'Detail řemesla: spoj, povrch, čistý roh, hotový detail.', 'Spokojeného zákazníka, pokud souhlasí. Jedna věta od něj má větší váhu než deset vašich.'])}
<h2>Jak má vypadat reklama, která nosí poptávky</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['Konkrétní službu s cenou od, cílenou na vaše město nebo okres.', 'Sezónní práce: úklid po zimě, příprava zahrady, kontrola topení.', 'Recenze a reference ve formě krátkého videa se zákazníkem.'])}''',
    [('Kolik stojí reklamní video pro řemeslníka?', 'U střihače tisíce korun za video. V Reklu vyjde reklama v plánu Start zhruba na 233 Kč, první video je zdarma.'),
     ('Nemám čas točit. Stačí pár záběrů?', 'Ano. Na první video stačí několik krátkých záběrů z jedné zakázky. Reklo vám pak napíše scénář, co natočit příště.'),
     ('Kam reklamu pustit?', 'Pro místní služby nejlépe Facebook a Instagram s cílením na okolí. Reklo připraví oba formáty.')],
))

pages.append(page(
    'jak-natocit-reklamu-na-mobil',
    'Jak natočit reklamu na mobil: 6 pravidel z kampaní za 300 milionů | Reklo',
    'Návod, jak natočit reklamní video na telefon, které prodává. Pravidla z dat kampaní za přes 300 milionů korun: začátek, mluvící člověk, nabídka, světlo a délka.',
    'Jak natočit reklamu na mobil',
    'Na reklamu, která prodává, nepotřebujete štáb. Potřebujete telefon, deset minut a vědět, co natočit. Tahle pravidla jsme vyčetli z kampaní Vista Resortu, Taskeru a Magu, do kterých šlo přes 300 milionů korun.',
    f'''<h2>Šest pravidel, která v našich datech prodávala</h2>
{RULES}
<h2>Technika: co nastavit na telefonu</h2>
{ul(['Točte na výšku, formát 9:16. Na šířku se reklama na Instagramu a TikToku zmenší na proužek.', 'Otřete čočku. Mastný otisk je nejčastější důvod rozmazaného videa.', 'Stoupněte si čelem k oknu, ne zády. Denní světlo zepředu je nejlevnější osvětlení.', 'Mikrofon blízko pusy. Klidně levné klopové mikrofony, zvuk je důležitější než obraz.', 'Každý záběr pět až deset vteřin a pár vteřin navíc před a po. Při stříhání se hodí.'])}
<h2>Jednoduchý scénář na 20 vteřin</h2>
{ol(['0 až 2 s: detail nebo prostředí, potichu.', '2 až 6 s: člověk řekne problém, který zákazník má.', '6 až 8 s: co mu nabízíte a čím se lišíte.', '8 až 18 s: ukázka, jak to vypadá v praxi.', '18 až 20 s: jedna věta, co má divák udělat.'])}
<p>Až záběry máte, nahrajte je do Rekla. Sestříhá z nich reklamy podle těchto pravidel, ohodnotí je a napíše vám scénář na příští natáčení.</p>''',
    [('Jaký telefon potřebuji?', 'Jakýkoli z posledních let. Rozdíl dělá světlo a zvuk, ne model telefonu.'),
     ('Mám dávat hudbu?', 'Tichý podkres ano, ale ne místo mluveného slova. Člověk, který mluví, prodával víc než samotná hudba.'),
     ('Kolik záběrů natočit?', 'Na jednu reklamu stačí čtyři až šest dobrých záběrů. Na celou sadu verzí deset až dvacet.')],
))

pages.append(page(
    'kolik-stoji-reklamni-video',
    'Kolik stojí reklamní video v roce 2026 | Reklo',
    'Kolik stojí reklamní video: agentura, střihač na volné noze, nebo vlastní natáčení s Reklem. Srovnání cen a co za ně dostanete.',
    'Kolik stojí reklamní video',
    'Cena reklamního videa se pohybuje od pár stovek po statisíce korun. Záleží na tom, kdo ho točí, kdo stříhá a kolik verzí potřebujete. Tady je přehled, ať víte, za co platíte.',
    '''<h2>Tři způsoby, jak k reklamnímu videu přijít</h2>
<table><thead><tr><th>Způsob</th><th>Typická cena</th><th>Co dostanete</th></tr></thead><tbody>
<tr><td>Agentura s natáčením</td><td>desítky až stovky tisíc Kč</td><td>Natáčecí den, štáb, střih, obvykle jedno až tři videa.</td></tr>
<tr><td>Střihač na volné noze</td><td>obvykle tisíce Kč za video</td><td>Střih vašich záběrů, úpravy podle domluvy, řádově dny.</td></tr>
<tr><td>Reklo</td><td>od 130 do 332 Kč za reklamu podle plánu</td><td>Reklamy a posty ze záběrů z telefonu do pár minut, skóre a scénář na další natáčení.</td></tr>
</tbody></table>
<h2>Proč se nevyplatí platit za jedno video</h2>
<p>Jedna reklama je sázka. Nevíte předem, jestli začátek zaujme a jestli nabídka zazní ve správnou chvíli. V našich kampaních se nejvíc vyplatilo pustit několik verzí vedle sebe a rozpočet dát té, která prodává. Proto má smysl počítat cenu za reklamu, ne za natáčecí den.</p>
<h2>Plány Rekla</h2>
<ul><li><b>Mini</b> 1 990 Kč měsíčně, 6 reklam a 12 postů, reklama vyjde na 332 Kč.</li><li><b>Start</b> 3 490 Kč měsíčně, 15 reklam a 20 postů, reklama vyjde na 233 Kč.</li><li><b>Growth</b> 6 490 Kč měsíčně, 40 reklam, reklama vyjde na 162 Kč.</li><li><b>Scale</b> 12 990 Kč měsíčně, 100 reklam, reklama vyjde na 130 Kč.</li></ul>
<p>Ceny jsou konečné, STRACTLY s.r.o. není plátce DPH. První video je zdarma a bez karty.</p>''',
    [('Kolik stojí střih reklamního videa?', 'U střihače na volné noze obvykle tisíce korun za krátké video. V Reklu od 130 Kč za reklamu podle plánu.'),
     ('Je levné video horší?', 'Ne nutně. V našich datech prodávala videa z telefonu s mluvícím člověkem lépe než drahá produkce, která působila jako reklama.'),
     ('Platí se za reklamu na Facebooku zvlášť?', 'Ano. Reklo dělá videa, rozpočet na zobrazení reklam platíte přímo Meta nebo TikToku.')],
))

pages.append(page(
    'jak-dlouhe-ma-byt-reklamni-video',
    'Jak dlouhé má být reklamní video na Instagram a Facebook | Reklo',
    'Ideální délka reklamního videa a postu na Instagram, Facebook a TikTok podle dat z kampaní za přes 300 milionů korun. Kdy zazní nabídka a jak začít.',
    'Jak dlouhé má být reklamní video',
    'Krátké video není automaticky lepší. Musí být dost dlouhé, aby stihlo říct problém, nabídku a ukázat ji, a dost krátké, aby ho lidé dokoukali. V našich kampaních se ustálila jasná čísla.',
    f'''<h2>Délky, které u nás fungovaly</h2>
{ul(['<b>Reklama:</b> 12 až 25 vteřin.', '<b>Organický post</b> na Instagram, Facebook nebo TikTok: 7 až 15 vteřin.', '<b>Nabídka</b> nebo cena: zhruba v šesté až osmé vteřině, až po představení problému.', '<b>První vteřina</b>: klidná, bez obličeje a bez loga.'])}
<h2>Proč ne kratší</h2>
<p>Šestivteřinová reklama nestihne příběh se zvratem. Divák uvidí produkt, ale nedozví se, proč by ho měl chtít. Nejvíc nákupů přinášela videa, která měla čas ukázat situaci, změnu a výsledek.</p>
<h2>Proč ne delší</h2>
<p>Po půl minutě většina lidí odchází. Co se nevejde do 25 vteřin, patří do druhé reklamy s jiným úhlem, ne do delšího videa.</p>
<h2>Pravidla, která platí bez ohledu na délku</h2>
{RULES}''',
    [('Jak dlouhá má být reklama na Instagram?', 'Podle našich dat 12 až 25 vteřin, organický post 7 až 15 vteřin.'),
     ('Platí to i pro TikTok?', 'Ano, stejný rozsah. Formát 9:16 a začátek, který diváka nenutí okamžitě scrollovat dál.'),
     ('Kdy říct cenu?', 'Až po problému, zhruba v šesté až osmé vteřině.')],
))

pages.append(page(
    'hodnoceni-reklamy-zdarma',
    'Hodnocení reklamy zdarma: skóre a 3 opravy do pár minut | Reklo',
    'Nahrajte reklamu, kterou už máte, a zdarma dostanete skóre podle dat z kampaní za přes 300 milionů korun a tři konkrétní opravy, které jí pomůžou prodávat.',
    'Ohodnoťte svou reklamu zdarma',
    'Máte reklamu, která nejede, a nevíte proč? Nahrajte ji a do pár minut uvidíte skóre podle dat z kampaní za přes 300 milionů korun a tři konkrétní opravy seřazené podle toho, jak moc pomůžou prodeji.',
    f'''<h2>Co dostanete</h2>
{ul(['<b>Skóre 0 až 100</b>, jak bude reklama prodávat.', '<b>Dílčí hodnocení</b>: začátek v první vteřině, příběh, mluvící člověk, množství textu, kdy zazní nabídka, tempo.', '<b>Tři opravy</b>, každá jedna konkrétní věta, co změnit.', 'Výsledek i e-mailem, ať se k němu můžete vrátit.'])}
<h2>Podle čeho hodnotíme</h2>
<p>Hodnocení stojí na stejných pravidlech, podle kterých Reklo stříhá reklamy. Vyčetli jsme je z kampaní Vista Resortu, Taskeru a Magu:</p>
{RULES}
<h2>Jak to funguje</h2>
{ol(['Přihlásíte se e-mailem, heslo nepotřebujete.', 'Nahrajete video, nejvýš 3 minuty a 300 MB.', 'Do pár minut uvidíte skóre a opravy. Zdarma můžete ohodnotit tři reklamy.'])}''',
    [('Je hodnocení opravdu zdarma?', 'Ano, tři reklamy zdarma a bez karty. Platíte až ve chvíli, kdy chcete, aby vám Reklo reklamy rovnou stříhalo.'),
     ('Co se stane s mým videem?', 'Po ohodnocení ho smažeme. Uložíme jen výsledek.'),
     ('Můžu nechat ohodnotit reklamu konkurence?', 'Technicky ano, hodnotíme jakékoli video do tří minut.')],
    cta='score',
))

sm = open(os.path.join(ROOT, 'sitemap.xml')).read()
for u in pages:
    if u not in sm:
        sm = sm.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>2026-12-08</lastmod></url>\n</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
print('\n'.join(pages))
