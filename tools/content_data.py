from pages import page, ul, ol, link, RULES, RULES_LIST

page(
    'co-prodava-ve-video-reklamach',
    'Co prodává ve video reklamách: 10 pravidel z dat | Reklo',
    'Co mají společného video reklamy, které přinesly nákupy a poptávky. Deset pravidel z kampaní Vista Resortu, Taskeru a e-shopu Magu za přes 300 milionů korun.',
    'Co prodává ve video reklamách',
    'Za reklamy Vista Resortu, aplikace Tasker a e-shopu Magu jsme utratili přes 300 milionů korun. Porovnávali jsme, čím se liší videa, která přinesla nákupy a poptávky, od těch, která jen spálila rozpočet. Tady je, co jsme zjistili.',
    f'''<h2>Odkud data jsou</h2>
<p>Tři různé firmy, tři různé obory: luxusní resort s restaurací a wellness, aplikace na úklid domácností a e-shop s nápoji, který z reklam dělá přes 10 000 objednávek měsíčně. Všechny tři inzerují hlavně na Facebooku a Instagramu. U každé reklamy jsme sledovali nejen zhlédnutí, ale hlavně proklik a cenu za nákup nebo poptávku. A u každého videa jsme rozebírali, co v něm je: kdo v něm mluví, jak začíná, kdy zazní nabídka, kolik je v obraze textu, jaké je světlo a prostředí, jaké je tempo.</p>
<p>Zajímalo nás jen to, co se opakovalo napříč všemi třemi firmami. Co fungovalo jen u jedné, mohla být náhoda nebo specifikum oboru.</p>
<h2>Deset pravidel</h2>
{RULES}
<h2>Co z toho plyne pro malou firmu</h2>
{ul(['<b>Nejlepší reklamu natočíte telefonem.</b> Pravidla 2 a 8 jdou proti drahé produkci. Člověk z vaší firmy ve skutečném prostředí je přesně to, co prodávalo.', '<b>Začátek je důležitější než konec.</b> Pravidla 5 a 9 říkají, že první vteřina má být tichá a v pohybu. Logo a hlasité intro jsou nejdražší vteřina reklamy.', '<b>Nespěchejte s nabídkou.</b> Pravidlo 6: lidé musí nejdřív poznat situaci, teprve pak chtějí řešení.', '<b>Méně textu.</b> Pravidlo 7: titulky ano, plakát přes video ne.', '<b>Dejte si záležet na textu nad videem.</b> Pravidlo 3: konkrétní přínos v prvních slovech udělal větší rozdíl než jiný střih.'])}
<h2>Na čem nezáleželo</h2>
<p>Napříč všemi třemi značkami nerozhodovalo, jak je člověk hezký nebo oblečený, jak luxusní je místnost, jestli se točilo venku nebo uvnitř, jak je obraz barevný ani jestli ve videu zazněla sleva. Nemusíte tedy čekat na lepší kulisu.</p>
<h2>Co nefungovalo</h2>
{ul(['Montáž hezkých záběrů s hudbou, bez člověka a bez příběhu.', 'Sleva nebo cena hned v první vteřině.', 'Velké texty přes půl obrazovky.', 'Studiový vzhled, který působí jako televizní reklama.', 'Hlasitý zvuk na začátku.'])}
<!--videa-->
<h2>Jak data používáme</h2>
<p>Na těchto pravidlech stojí Reklo. Když do něj nahrajete záběry, stříhá podle nich reklamy a každou verzi ohodnotí. Stejným hodnocením můžete nechat projít i reklamu, kterou už máte, zdarma na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení reklamy zdarma')}.</p>
<p class="note">Pokud o datech píšete, klidně z této stránky citujte s odkazem na reklo.cz.</p>''',
    [('Platí tato pravidla pro každý obor?', 'Vybrali jsme jen to, co se opakovalo u všech tří firem z různých oborů. Proto je bereme jako obecná pravidla, ale v každém oboru se vyplatí testovat víc verzí.'),
     ('Je to záruka, že reklama bude prodávat?', 'Ne. Výsledek závisí i na nabídce, cílení a rozpočtu. Pravidla zvyšují šanci, že video lidi zastaví a přesvědčí.'),
     ('Platí to i pro Reels na profil?', 'Ne. Reels má lidi pobavit nebo jim pomoct a řídí se jinými pravidly, rozebíráme je v návodu, jak natočit Reels.'),
     ('Platí to i pro TikTok?', 'Data jsou z Facebooku a Instagramu. Na TikToku se podle zkušeností platformy pravidla jako přirozenost a silná první vteřina projevují ještě víc.')],
    videos=['vouchery', 'tasker-recenze', 'magu-julie'], kind='studie', label='Co prodává ve video reklamách')

page(
    'kolik-stoji-reklamni-video',
    'Kolik stojí reklamní video: agentura, střihač, nebo sám | Reklo',
    'Kolik stojí reklamní video od agentury, od střihače a s Reklem. Srovnání cen, co za ně dostanete a kolik verzí reklamy opravdu potřebujete.',
    'Kolik stojí reklamní video',
    'Cena reklamního videa se pohybuje od nuly po statisíce korun. Záleží na tom, kdo ho točí, kdo stříhá a kolik verzí potřebujete. Tady je přehled, ať víte, za co platíte, a co z toho opravdu prodává.',
    f'''<h2>Tři způsoby, jak k reklamnímu videu přijít</h2>
<table><thead><tr><th>Způsob</th><th>Typická cena</th><th>Co dostanete</th></tr></thead><tbody>
<tr><td>Agentura s natáčením</td><td>desítky až stovky tisíc Kč</td><td>Natáčecí den, štáb, střih, obvykle jedno až tři videa.</td></tr>
<tr><td>Střihač na volné noze</td><td>obvykle od 1 500 Kč za krátké video</td><td>Střih vašich záběrů, úpravy podle domluvy, řádově dny.</td></tr>
<tr><td>Sám v telefonu</td><td>zdarma, ale hodiny času</td><td>Video podle vlastního citu.</td></tr>
<tr><td>Reklo</td><td>od 1 990 Kč měsíčně</td><td>6 až 100 reklam měsíčně podle plánu, posty s popisky, skóre každého videa a scénář na další natáčení.</td></tr>
</tbody></table>
<h2>Za co u agentury platíte</h2>
{ul(['<b>Natáčecí den</b>: kameraman, světla, někdy režisér a herci.', '<b>Střih a postprodukce</b>: barvy, zvuk, grafika.', '<b>Kreativní koncept</b>: nápad a scénář.', '<b>Kolečka připomínek</b>.'])}
<p>Výsledkem bývá jedno až tři vyleštěná videa. Jenže v našich datech vyleštěná produkce prodávala méně než video z telefonu s člověkem, který mluví přirozeně. A jedno video na měsíc je málo.</p>
<h2>Proč se nevyplatí platit za jedno video</h2>
<p>Jedna reklama je sázka. Nevíte předem, jestli začátek zaujme a jestli nabídka zazní ve správnou chvíli. V našich kampaních se nejvíc vyplatilo pustit několik verzí vedle sebe a rozpočet dát té, která prodává. Proto má smysl počítat cenu za měsíc reklam, ne za natáčecí den.</p>
<h2>Plány Rekla</h2>
<table><thead><tr><th>Plán</th><th>Cena měsíčně</th><th>Reklam</th><th>Postů</th></tr></thead><tbody>
<tr><td>Mini</td><td>1 990 Kč</td><td>až 6</td><td>až 12</td></tr>
<tr><td>Start</td><td>3 490 Kč</td><td>až 15</td><td>až 20</td></tr>
<tr><td>Growth</td><td>6 490 Kč</td><td>až 40</td><td>až 30</td></tr>
<tr><td>Scale</td><td>12 990 Kč</td><td>až 100</td><td>až 60</td></tr>
</tbody></table>
<p>Ceny jsou konečné, STRACTLY s.r.o. není plátce DPH. Bez závazku a první video je zdarma, bez karty.</p>
<h2>Co video nezahrnuje</h2>
<p>Cena videa a cena reklamy jsou dvě různé věci. Rozpočet na zobrazování reklamy platíte přímo Metě nebo TikToku. Kolik dát do reklamy, rozebíráme v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku')}.</p>
<!--videa-->''',
    [('Kolik stojí střih reklamního videa?', 'U střihače na volné noze obvykle od 1 500 Kč za krátké video. V Reklu je střih součástí plánu od 1 990 Kč měsíčně.'),
     ('Je levné video horší?', 'Ne nutně. V našich datech prodávala videa z telefonu s mluvícím člověkem lépe než drahá produkce, která působila jako reklama.'),
     ('Platí se za reklamu na Facebooku zvlášť?', 'Ano. Reklo dělá videa, rozpočet na zobrazení reklam platíte přímo Metě nebo TikToku.')],
    videos=['tasker-auto', 'vecirek'], kind='data', label='Kolik stojí reklamní video')

page(
    'kolik-stoji-reklama-na-facebooku',
    'Kolik stojí reklama na Facebooku a Instagramu v roce 2026 | Reklo',
    'Kolik stojí reklama na Facebooku a Instagramu: jak Meta účtuje, s jakým rozpočtem začít, jak spočítat cenu za zákazníka a co ji v našich kampaních opravdu snížilo.',
    'Kolik stojí reklama na Facebooku a Instagramu',
    'Reklama na Facebooku nemá ceník. Kolik dáte, určujete sami. Otázka proto nezní, kolik reklama stojí, ale kolik vás bude stát jeden zákazník a kolik si za něj můžete dovolit dát.',
    f'''<h2>Jak Meta účtuje</h2>
<p>Platíte za zobrazení reklamy. Meta peníze strhává průběžně z karty podle toho, kolik utratíte. Rozpočet nastavujete denní nebo celkový za kampaň. V jednotlivých dnech ho Meta může mírně překročit, za týden ale v průměru ne. Reklamu můžete kdykoli pozastavit.</p>
<p>Cena za tisíc zobrazení se mění podle oboru, sezóny a konkurence. Před Vánoci je reklama dražší, protože inzerují všichni. Pro malou firmu ale není důležitá cena za zobrazení. Důležitá je cena za výsledek.</p>
<h2>S jakým rozpočtem začít</h2>
{ul(['<b>Místní firma</b> (restaurace, salon, řemeslník): na první test stačí pár set korun denně na týden.', '<b>E-shop</b>: víc, protože Meta potřebuje vidět dost nákupů, aby se naučila, komu reklamu ukazovat.', '<b>Pravidlo</b>: raději menší rozpočet a tři až pět různých videí než velký rozpočet na jedno video.'])}
<h2>Jak spočítat, kolik si můžete dovolit</h2>
<p>Spočítejte, kolik vám vydělá jeden zákazník. Ne tržba, ale zisk. Pokud zákazník salonu přijde v průměru čtyřikrát a pokaždé na vás vydělá 400 Kč, je jeho hodnota 1 600 Kč. Reklama se vyplácí, dokud jeden nový zákazník stojí méně.</p>
{ol(['Cena za výsledek = utracený rozpočet / počet výsledků (poptávek, rezervací, nákupů).', 'Porovnejte ji se ziskem z jednoho zákazníka.', 'Reklamy s nejnižší cenou za výsledek nechte běžet a přidejte jim rozpočet. Ostatní vypněte.'])}
<h2>Co cenu za zákazníka nejvíc snižuje</h2>
<p><b>Správný cíl kampaně.</b> Tohle byl v našich datech největší rozdíl ze všech. U jednoho e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi nastavenými na přidání do košíku. Nákup z těch druhých vyšel pětkrát dráž, i když šlo o stejné zboží. Meta najde přesně ty lidi, o které si řeknete. Proto nastavte rovnou nákup, rezervaci nebo poptávku.</p>
<p><b>Víc různých videí.</b> Cenu nákupu Meta mezi videi v jedné kampani srovnává. Lepší video tedy nepoznáte podle levnějšího nákupu, ale podle toho, kolik peněz do něj Meta dokáže pustit, než začne zdražovat. Slabé se zastaví na pár korunách. Pouštějte tři až pět různých videí a přidávejte další.</p>
<p><b>Video, u kterého se zastaví ti správní lidé.</b> V kampaních za přes 300 milionů korun měla videa, do kterých šlo nejvíc peněz, společných deset věcí:</p>
{RULES}
<!--videa-->
<h2>Skryté náklady</h2>
{ul(['<b>Videa.</b> Agentura nebo střihač, viz ' + link('kolik-stoji-reklamni-video', 'kolik stojí reklamní video') + '.', '<b>Čas na správu.</b> Hodina týdně na kontrolu výsledků stačí.', '<b>Agentura na správu reklam</b>, pokud ji nechcete dělat sami.'])}
<p>Jak reklamu nastavit, popisujeme krok za krokem v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Jaký je minimální rozpočet na reklamu na Facebooku?', 'Meta má jen nízký minimální denní rozpočet. Prakticky má smysl začít s pár stovkami korun denně, aby bylo z čeho vyhodnocovat.'),
     ('Je reklama na Instagramu dražší než na Facebooku?', 'Obě běží ze stejného Správce reklam a Meta peníze rozděluje tam, kde je výsledek levnější. Nemusíte je řešit zvlášť.'),
     ('Platí se DPH z reklamy na Facebooku?', 'Meta fakturuje z Irska bez české DPH. Plátci DPH ji přiznávají sami v režimu přenesení daňové povinnosti a neplátci se kvůli tomu stávají identifikovanou osobou.'),
     ('Proč mi reklama zdražuje?', 'Nejčastěji proto, že lidé už video viděli. Když frekvence roste a cena za výsledek s ní, potřebujete nové video.')],
    videos=['magu-tereza', 'vouchery'], kind='data', label='Kolik stojí reklama na Facebooku')

page(
    'sprava-socialnich-siti-cena',
    'Správa sociálních sítí: cena v roce 2026 a kdy se vyplatí | Reklo',
    'Kolik stojí správa sociálních sítí u agentury nebo freelancera, co za to dostanete a kdy se vyplatí dělat sociální sítě sami s nástroji jako Reklo.',
    'Správa sociálních sítí: kolik stojí a kdy se vyplatí',
    'Správa sociálních sítí bývá první věc, kterou malá firma chce předat dál. Než ji ale předáte, vyplatí se vědět, za co přesně platíte a kterou část zvládnete sami za zlomek ceny.',
    f'''<h2>Co správa sociálních sítí obvykle zahrnuje</h2>
{ul(['<b>Obsah</b>: fotky, videa, grafika a texty příspěvků.', '<b>Plánování a publikování</b> podle kalendáře.', '<b>Komunikaci</b>: odpovědi na komentáře a zprávy.', '<b>Placenou reklamu</b>: nastavení a správu kampaní, často za příplatek.', '<b>Report</b>: čísla za měsíc.'])}
<h2>Kolik to stojí</h2>
<table><thead><tr><th>Kdo</th><th>Orientační cena</th><th>Pro koho</th></tr></thead><tbody>
<tr><td>Agentura</td><td>obvykle desítky tisíc Kč měsíčně, natáčení a reklama často zvlášť</td><td>Firmy s marketingovým rozpočtem a bez vlastních lidí.</td></tr>
<tr><td>Freelancer</td><td>obvykle jednotky až nižší desítky tisíc Kč měsíčně</td><td>Menší firmy, které chtějí jednoho člověka na všechno.</td></tr>
<tr><td>Sami s Reklem</td><td>od 1 990 Kč měsíčně a pár hodin vašeho času</td><td>Firmy, které mají co natočit a chtějí si sítě řídit samy.</td></tr>
</tbody></table>
<p>Ceny agentur a freelancerů se hodně liší podle rozsahu a počtu sítí. Vždy si nechte rozepsat, co je v ceně, hlavně kolik videí měsíčně a jestli je v ceně natáčení.</p>
<h2>Kde je největší rozdíl v ceně</h2>
<p>Nejdražší část správy sítí je obsah, hlavně video. Plánování příspěvků a odpovídání na komentáře zabere pár minut denně a zvládne to kdokoli z firmy. Video je to, kvůli čemu firmy agenturu platí.</p>
<p>Přitom nejlepší materiál máte vy: vaše provozovna, vaši lidé, vaši zákazníci. V našich kampaních za přes 300 milionů korun prodávala nejvíc videa natočená telefonem s člověkem z firmy, který mluví přirozeně. Agentura tenhle materiál stejně potřebuje od vás.</p>
<h2>Kdy se agentura vyplatí</h2>
{ul(['Nemáte nikoho, kdo by měl na sítě pár hodin týdně.', 'Potřebujete strategii a velké kampaně, ne jen pravidelný obsah.', 'Rozpočet na reklamu je tak velký, že se vyplatí specialista na správu kampaní.'])}
<h2>Kdy to zvládnete sami</h2>
{ul(['Máte co ukázat: provoz, výrobu, práci na zakázce.', 'Někdo z firmy má jednou týdně deset minut na natáčení telefonem.', 'Chcete mít jistotu, že videa jsou postavená na tom, co prodává, ne na vkusu.'])}
<p>Jak na to, popisujeme v návodech, {link('jak-natocit-reels', 'jak natočit Reels')} a {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>
<!--videa-->''',
    [('Kolik stojí správa sociálních sítí?', 'U agentury obvykle desítky tisíc korun měsíčně, u freelancera jednotky až nižší desítky tisíc. Natáčení a rozpočet na reklamu bývají zvlášť.'),
     ('Je v ceně správy i reklama?', 'Většinou ne. Rozpočet na reklamu se platí zvlášť Metě a správa kampaní bývá za příplatek.'),
     ('Dá se správa sítí zvládnout bez agentury?', 'Ano, pokud máte co natočit a někoho, kdo na to má pár hodin týdně. Nejtěžší část, video, dnes zvládnete z telefonu.')],
    videos=['tasker-recenze', 'magu-nikola'], kind='data', label='Správa sociálních sítí: cena')
