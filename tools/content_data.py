import reklamy90
from pages import page, ul, ol, link, vyber, RULES_LIST
from kusy import tab, calc
import ceny_cz as C

NOVE = '2026-12-26'

page(
    'co-prodava-ve-video-reklamach',
    'Co prodává ve video reklamách: rozbor 90 reklam | Reklo',
    'Rozebrali jsme 90 video reklam Vista Resortu, Taskeru a e-shopu Magu. Co souvisí se zastavením a proklikem, co s cenou nákupu a na čem nezáleží.',
    'Co prodává ve video reklamách',
    'Vzali jsme 90 video reklam tří našich značek a u každé zapsali, co v ní je: kdo mluví, jak začíná, kdy přijde nabídka, kolik je v obraze textu. Pak jsme to porovnali s tím, kolik lidí se zastavilo, kliklo a nakoupilo. Tady jsou čísla, i ta, která nám nevyšla.',
    f'''<h2>Co jsme měřili</h2>
<p>Magu je e-shop s nápoji (42 videí), Vista Resort hotel s wellness a restaurací (31) a Tasker aplikace na úklid (17). Do reklam těchhle firem šlo dohromady přes 300 milionů korun, do detailu jsme rozebrali 90 videí. Střihy, pohyb, barvy, kontrast, hlas a text v obraze změřil program, dalších 31 věcí jsme u každého videa zapsali zvlášť.</p>
<p>Každé video porovnáváme jen s ostatními videi téže značky. U jedné značky jich je málo, takže jedno číslo samo nic neznamená. Bereme jen to, co vyšlo stejným směrem u všech tří.</p>
<h2>S čím souviselo zastavení a proklik</h2>
{reklamy90.tabulka('cs')}
<p class="src">Korelace pořadí uvnitř značky. Nula znamená, že prvek s výsledkem nesouvisí, plus nebo minus jedna, že ho určuje úplně. Hodnota kolem 0,3 je mírná souvislost a počítá se tu jen proto, že u všech tří značek míří stejným směrem.</p>
<p>Zkusili jsme to i naopak. Výpočet, který se učil jen na dvou značkách, hádal pořadí videí té třetí. U zastavení se trefil s korelací 0,22 až 0,37, u prokliku 0,25 až 0,44. Náhoda by dala nulu.</p>
<p>Jedna výhrada: zkoušeli jsme přes třicet věcí, takže část shod může být i náhoda. Nejpevnější jsou tři: příběh s posunem, živý hlas a nevyleštěné video z telefonu.</p>
<h2>Cenu nákupu video skoro nezmění</h2>
<p>Tohle nás překvapilo nejvíc. Na cenu nákupu stačí čísla z reklamního účtu, videa kvůli tomu nikdo rozebírat nemusí, proto jsme tu mohli vzít víc videí Magu, celkem 61. Cenu jsme přepočetli na stejný měsíc, protože se během roku hodně hýbe. Kolik lidí video zastaví, s ní prakticky nesouvisí (0,07), jak dlouho se dívají, také ne (0,06), a kolik jich klikne, jen slabě (0,18). Rozdíly mezi videi byly stejně velké, jako by je udělala náhoda.</p>
<p>Meta totiž peníze mezi reklamami přesouvá tak dlouho, až se ceny srovnají. Lepší video proto nepoznáte podle levnějšího nákupu, ale podle toho, kolik peněz za stejnou cenu unese.</p>
<p>Víc než video rozhodne cíl kampaně. V účtu téhož e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup a na přidání do košíku, dohromady přes dva tisíce nákupů. Nákup z košíkových kampaní vyšel pětkrát dráž.</p>
<h2>Na čem nezáleželo</h2>
<p>Kolem nuly vyšlo, jak je člověk hezký a upravený, jak luxusní je místnost, jestli se točilo uvnitř, nebo venku, jak je obraz barevný, jestli titulky běží slovo po slovu, jestli ve videu zazní sleva i jestli na konci přijde výzva. Na lepší kulisu tedy čekat nemusíte.</p>
<h2>Deset pravidel, podle kterých stříháme</h2>
<h3>Vyšlo u všech tří značek</h3>
{ol([RULES_LIST[i] for i in (0, 1, 5, 4, 7)])}
<h3>Slabší signály a zkušenost</h3>
<p>Těchhle pět stojí na jednom testu, na dvou značkách nebo na praxi. Držíme se jich, ale nevydáváme je za změřenou pravdu.</p>
{ul([RULES_LIST[i] for i in (2, 3, 6, 8, 9)])}
<h2>Co z toho plyne pro malou firmu</h2>
{ul(['<b>Dobrou reklamu natočíte i telefonem.</b> Nevyleštěné video z telefonu zastavovalo víc lidí u všech tří značek.', '<b>Nezačínejte produktem.</b> Lidé musí nejdřív poznat situaci, teprve pak je zajímá řešení.', '<b>Nastavte kampaň na nákup nebo poptávku.</b> Na penězích se to pozná víc než jakýkoli střih.', '<b>Nevypínejte video kvůli dražšímu týdnu.</b> Pod dvacet nákupů je rozdíl v ceně většinou náhoda.'])}
<!--videa-->
<h2>Jak data číst</h2>
<p>Je to 90 videí tří firem, ne celý trh. Ukazujeme souvislost, ne příčinu: kdo má dobrý příběh, může mít i lepšího mluvčího. Data jsou z Facebooku a Instagramu. Na stejných pravidlech stojí hodnocení, které Reklo dává každému videu, a můžete jím nechat projít i reklamu, kterou už máte, na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení reklamy zdarma')}.</p>''',
    [('Platí to pro každý obor?', 'Nevíme jistě. Ukazujeme jen to, co se opakovalo u tří firem z různých oborů, což je dobrý začátek, ne důkaz. Ve svém oboru proto zkoušejte víc verzí.'),
     ('Je to záruka, že reklama bude prodávat?', 'Ne. Výsledek závisí i na nabídce, cílení a rozpočtu. Pravidla zvyšují šanci, že se lidé zastaví a kliknou.'),
     ('Platí to i pro Reels na profil?', 'Ne. Reels má lidi pobavit nebo jim pomoct a řídí se jinými pravidly, rozebíráme je v návodu, jak natočit Reels.')],
    videos=['tasker-recenze', 'magu-julie', 'vouchery'], kind='studie', label='Co prodává ve video reklamách', dataset='co-prodava.csv', updated=NOVE,
    short=['Příběh s posunem jako jediný souvisel se zastavením i proklikem u všech tří značek.', 'U pouhého předvádění produktu se zastavilo míň lidí a u tvrdého kontrastu jich míň kliklo.', 'Cenu nákupu video skoro nemění, rozhoduje cíl kampaně: nákup, ne košík.', 'Nezáleželo na tom, jak je člověk hezký, jak luxusní je místnost ani jestli zazní sleva.'])

page(
    'kolik-stoji-reklamni-video',
    'Kolik stojí reklamní video: ceny českých studií a střihačů | Reklo',
    'Kolik stojí reklamní video podle zveřejněných českých ceníků: střih, natáčení, den se štábem i firemní spot. A kolik verzí reklamy opravdu potřebujete.',
    'Kolik stojí reklamní video',
    'Střih krátkého videa z vašich záběrů stojí v Česku 1 500 až 2 500 Kč, natočení a střih jednoho videa 4 900 až 8 500 Kč a den natáčení s osmi videi kolem 33 000 Kč. Čísla jsou ze zveřejněných ceníků, odkazy máte v tabulce.',
    f'''<h2>Kolik berou česká studia a střihači</h2>
{tab(('Co', 'Cena', 'Kdo ji uvádí'), [('Střih krátkého videa z vašich záběrů', '1 500 až 2 500 Kč', f'{C.REELSVIDEO}, {C.LOOPSIDE}, {C.TRENDII}'), ('Natočení a střih jednoho krátkého videa', '4 900 až 8 500 Kč', f'{C.REELSVIDEO}, {C.TRENDII}, {C.LOOPSIDE}'), ('Půl dne natáčení, čtyři krátká videa', '18 000 Kč', C.TRENDII), ('Den natáčení, osm krátkých videí', '33 000 Kč', C.TRENDII), ('Reklamní spot na sociální sítě', 'od 18 000 Kč', C.COSMOFRAME), ('Firemní video', 'od 45 000 Kč', C.COSMOFRAME), ('Až 6 reklam a 12 příspěvků měsíčně', '1 990 Kč', '<a href="/#cenik">Reklo</a>')])}
<p class="src">Ceny zveřejněné v prosinci 2026. Ptejte se, jestli jsou s DPH a s dopravou, každý to uvádí jinak.</p>
<h2>Kolik vyjde osm videí měsíčně</h2>
{tab(('Cesta', 'Osm krátkých videí', 'Co zbyde na vás'), [('Střihač', '12 000 až 20 000 Kč', 'natočit, vybrat záběry, vymyslet nápady'), ('Studio i s natáčením', '33 000 Kč za natáčecí den, 44 000 Kč v balíčku se správou sítí', 'schválit scénáře a být na place'), ('Reklo, plán Start', '3 490 Kč, až 15 reklam', 'pár záběrů z telefonu nebo adresa webu')])}
<p>Rozdíl v ceně je hlavně v natáčení. Studio k vám pošle lidi a techniku, Reklo ne. Když potřebujete herce, světla nebo dron, vezměte si studio.</p>
<h2>Za co u studia platíte</h2>
{ul(['<b>Natáčecí den</b>: kameraman, světla, zvuk, doprava.', '<b>Nápad a scénář</b>.', '<b>Střih</b>: titulky, barvy, hudba, grafika.', '<b>Úpravy</b>. V ceně bývají jedna nebo dvě, další se platí zvlášť.'])}
<h2>Vyplatí se drahé video?</h2>
<p>Kvůli dojmu značky někdy ano. Na reklamu to potřeba není. Rozebrali jsme 90 vlastních reklam tří firem a u všech zastavila víc lidí videa, která vypadala jako natočená telefonem. Cenu nákupu přitom video samo skoro nezměnilo, víc rozhodl {link('co-prodava-ve-video-reklamach', 'cíl kampaně')}.</p>
<h2>Proč nekupovat jen jedno</h2>
<p>Dopředu nikdo neví, které video lidi vezmou. Typické místní firmě přinese kolem 60 procent všech zhlédnutí jediná desetina příspěvků. U reklamy je to podobné, proto pouštíme několik různých videí vedle sebe a peníze přidáváme tomu, které jich za stejnou cenu unese víc. Počítejte tedy cenu za měsíc, ne za jeden kus.</p>
<p class="src">Zhlédnutí: vlastní rozbor 1 073 místních firem na TikToku v USA. {link('co-funguje-mistnim-firmam-na-socialnich-sitich', 'Celá studie')}.</p>
<h2>Na co se zeptat, než zaplatíte</h2>
{ul(['Kolik úprav je v ceně?', 'Dostanete video na výšku 9:16 i ve formátu 4:5?', 'Smíte ho použít v placené reklamě, i s hudbou?', 'Dostanete i nesestříhané záběry?', 'Do kdy bude hotové?'])}
<h2>Kolik stojí Reklo</h2>
{tab(('Plán', 'Cena měsíčně', 'Reklam', 'Příspěvků'), [('Mini', '1 990 Kč', 'až 6', 'až 12'), ('Start', '3 490 Kč', 'až 15', 'až 20'), ('Growth', '6 490 Kč', 'až 40', 'až 30'), ('Scale', '12 990 Kč', 'až 100', 'až 60')])}
<p>Ceny jsou konečné, STRACTLY s.r.o. není plátce DPH. Bez závazku, první video je zdarma a bez karty.</p>
<h2>Co v ceně videa není</h2>
<p>Peníze za zobrazování reklamy. Ty platíte zvlášť přímo Metě nebo TikToku. Kolik do reklamy dát, rozebíráme v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku')}.</p>
<!--videa-->''',
    [('Kolik stojí střih reklamního videa?', 'Podle zveřejněných ceníků 1 500 až 2 500 Kč za krátké video z vašich záběrů. V Reklu je střih součástí plánu od 1 990 Kč měsíčně.'),
     ('Kolik stojí natočení Reels?', 'Jedno i se střihem 4 900 až 8 500 Kč. Když natočíte víc videí za jeden den, vyjde jedno kolem 4 100 Kč.'),
     ('Je levné video horší?', 'Ne nutně. V našich reklamách zastavila víc lidí videa z telefonu než ta, která vypadala jako drahá produkce.'),
     ('Platí se za reklamu na Facebooku zvlášť?', 'Ano. Reklo dělá videa, rozpočet na zobrazení reklam platíte přímo Metě nebo TikToku.')],
    videos=['tasker-auto', 'vecirek'], kind='data', label='Kolik stojí reklamní video', updated=NOVE,
    short=['Střih krátkého videa stojí 1 500 až 2 500 Kč, natočení a střih 4 900 až 8 500 Kč.', 'Den natáčení s osmi videi vyjde kolem 33 000 Kč.', 'V našich reklamách zastavila víc lidí videa z telefonu než drahá produkce.', 'Počítejte cenu za měsíc, ne za jeden kus.'],
    rel=['cim-delat-reklamni-videa', 'strih-videa-pro-firmy', 'sprava-socialnich-siti-cena'])

page(
    'kolik-stoji-reklama-na-facebooku',
    'Kolik stojí reklama na Facebooku: ceny v Kč a kalkulačka | Reklo',
    'Kolik stojí reklama na Facebooku a Instagramu v Česku: cena za tisíc zobrazení, kliknutí i zákazníka, kalkulačka rozpočtu a co se platí navíc, třeba DPH.',
    'Kolik stojí reklama na Facebooku a Instagramu',
    'Tisíc zobrazení reklamy stojí v Česku asi 130 Kč a kolik do ní dáte, určujete sami. Důležitější je, kolik vás bude stát jeden zákazník. Spočítejte si to tady a podívejte se, co cenu srazí a co se platí navíc.',
    f'''<h2>Kolik zákazníků za svůj rozpočet dostanete</h2>
{calc('plan', 'cs')}
<p class="src">Předvyplněné jsou obvyklé hodnoty: cena zobrazení podle Lebesgue (Česko, 2026), kliknutí podle našich 90 reklam a nákupy na webu podle Littledata (530 e-shopů, 2026). Přepište je svými.</p>
<h2>Ceny v korunách</h2>
{tab(('Co', 'Cena', 'Odkud je číslo'), [('Tisíc zobrazení v Česku', 'asi 130 Kč', 'Lebesgue, 2026, reklamy e-shopů'), ('Jedno kliknutí, kampaň na návštěvnost', 'asi 14 Kč', 'WordStream, 2026, USA'), ('Jedno kliknutí, kampaň na poptávky', 'asi 41 Kč', 'WordStream, 2026, USA'), ('Jedna poptávka', 'asi 630 Kč', 'WordStream, 2026, USA')])}
<p>Česká čísla za kliknutí a poptávku nikdo pravidelně nezveřejňuje. Samotné zobrazení stojí ve Spojených státech skoro třikrát víc než u nás, takže americké ceny berte spíš jako horní hranici. Dolary jsme přepočetli kurzem ČNB z prosince 2026.</p>
<h2>Jak Meta účtuje</h2>
<p>Platíte za to, že se reklama ukáže. Rozpočet nastavíte denní, nebo celkový. V jednotlivých dnech ho Meta může překročit, za celý týden ale v průměru ne. Reklamu můžete kdykoli pozastavit. Nejmenší možný rozpočet závisí na cíli kampaně, a když zadáte moc málo, Správce reklam vám napíše, kolik je minimum.</p>
<h2>S jakým rozpočtem začít</h2>
{tab(('Firma', 'Na první dva týdny', 'Proč'), [('Místní služba: salon, restaurace, řemeslník', '150 až 300 Kč denně', 'Stačí okruh pár kilometrů a cíl zprávy nebo poptávky'), ('E-shop', '500 až 1 000 Kč denně', 'Meta potřebuje vidět nákupy, aby se naučila, komu reklamu ukazovat'), ('Dražší služba: rekonstrukce, reality', 'aspoň 500 Kč denně', 'Jedna poptávka stojí stovky korun a ze dvou se nedá nic poznat')])}
<p>Je to naše doporučení, ne pravidlo Mety. Radši menší rozpočet a tři až pět různých videí než velký rozpočet na jedno.</p>
<h2>Kolik si můžete za zákazníka dovolit</h2>
<p>Počítejte zisk, ne tržbu, a celý rok, ne první návštěvu. Když klientka salonu přijde čtyřikrát a pokaždé na ní vyděláte 400 Kč, má pro vás hodnotu 1 600 Kč. Reklama se vyplácí, dokud nová klientka stojí míň.</p>
{calc('budget', 'cs')}
<h2>Co cenu za zákazníka nejvíc snižuje</h2>
<p><b>Správný cíl kampaně.</b> Tohle byl v našich datech největší rozdíl ze všech. U jednoho e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi nastavenými na přidání do košíku, dohromady přes dva tisíce nákupů. Nákup z těch druhých vyšel pětkrát dráž, i když šlo o stejné zboží. Nastavte proto rovnou nákup, rezervaci nebo poptávku.</p>
<p><b>Víc různých videí.</b> Cenu nákupu Meta mezi videi v jedné kampani srovnává. Lepší video tedy nepoznáte podle levnějšího nákupu, ale podle toho, kolik peněz do něj Meta dokáže pustit, než začne zdražovat. Slabé se zastaví na pár korunách.</p>
<p><b>Trpělivost.</b> Reklamu, která zákazníky vodí, hodnoťte nejdřív po dvaceti výsledcích. Do té doby je rozdíl v ceně většinou náhoda. Ověří vám to kalkulačka v návodu, {link('proc-reklama-na-facebooku-nefunguje', 'proč reklama na Facebooku nefunguje')}.</p>
<p><b>Video, u kterého se zastaví ti správní lidé.</b> Cenu jednoho nákupu samo skoro nezmění, Meta do něj ale dokáže pustit víc peněz. Pomáhají nám dvě věci, které máme z jednoho testu a ze zkušenosti:</p>
{vyber('cs', 2, 3)}
<!--videa-->
<h2>Co se platí navíc</h2>
{ul(['<b>DPH.</b> Meta fakturuje z Irska bez české daně. Neplátce DPH se tím stává <a href="https://www.businessinfo.cz/navody/identifikovana-osoba-a-platby-dph-povinnosti-pro-reklamy-google-adsense-preshranicni-sluzby-uber-aj/" target="_blank" rel="noopener">identifikovanou osobou</a> a z ceny reklamy odvede 21 procent, které si neodečte. Z 10 000 Kč je tak 12 100 Kč.', '<b>Poplatek Applu.</b> Kdo propagaci zaplatí v aplikaci na iPhonu, nechá Applu <a href="https://help.instagram.com/898715828241123" target="_blank" rel="noopener">30 procent z celé částky</a>. Plaťte v prohlížeči nebo ve Správci reklam.', '<b>Videa.</b> Střih od 1 500 Kč za kus, natáčení víc. Přehled je v článku, ' + link('kolik-stoji-reklamni-video', 'kolik stojí reklamní video') + '.', f'<b>Správa kampaní.</b> Agentury ji nabízejí zhruba od 7 000 Kč měsíčně, třeba {C.TRENDII_SPRAVA} od 6 990 a {C.MEUI} od 7 900. Při malém rozpočtu si ji udělejte sami, zabere hodinu týdně.'])}
<h2>Kdy je reklama dražší</h2>
<p>Před Vánoci a kolem Black Friday, kdy inzerují všichni a místo na obrazovce se draží. Video na Vánoce proto připravte dřív a v prosinci už jen přidávejte rozpočet tomu, co funguje. Jak reklamu nastavit a zaplatit, popisujeme krok za krokem v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklama na Facebooku na den?', 'Kolik si určíte. Místní firmě na začátek stačí 150 až 300 Kč denně, za to se reklama ukáže zhruba 1 150 až 2 300krát.'),
     ('Je reklama na Instagramu dražší než na Facebooku?', 'Obě běží ze stejného Správce reklam a Meta peníze posílá tam, kde je výsledek levnější. Nemusíte je řešit zvlášť.'),
     ('Platí se DPH z reklamy na Facebooku?', 'Meta fakturuje z Irska bez české DPH. Plátce ji přizná a zároveň odečte. Neplátce se stává identifikovanou osobou a 21 procent odvede navíc.'),
     ('Proč mi reklama zdražuje?', 'Nejčastěji proto, že lidé už video viděli. Když frekvence roste a cena za výsledek s ní, potřebujete nové video.')],
    videos=['magu-tereza', 'vouchery'], kind='data', label='Kolik stojí reklama na Facebooku', updated=NOVE,
    short=['Tisíc zobrazení stojí v Česku asi 130 Kč, rozpočet si určujete sami.', 'Místní firmě na začátek stačí 150 až 300 Kč denně, e-shopu 500 až 1 000 Kč.', 'Neplátce DPH zaplatí navíc 21 procent.', 'Cenu za zákazníka nejvíc snížil správný cíl kampaně: nákup, ne košík.'],
    rel=['jak-udelat-reklamu-na-facebooku', 'cpa', 'proc-reklama-na-facebooku-nefunguje'])

page(
    'sprava-socialnich-siti-cena',
    'Správa sociálních sítí: cena podle českých ceníků 2026 | Reklo',
    'Kolik stojí správa sociálních sítí podle zveřejněných českých ceníků: příspěvky, videa i reklama. Co za to dostanete, na co se ptát a kdy to zvládnete sami.',
    'Správa sociálních sítí: kolik stojí a kdy se vyplatí',
    'Podle ceníků, které jsme našli, stojí dva až čtyři příspěvky týdně 5 000 až 12 000 Kč měsíčně a správa i s natáčením videí 32 000 až 59 000 Kč. Tady jsou zveřejněné ceníky s odkazy a návod, jak poznat, kterou část platit má smysl.',
    f'''<h2>Kolik správa sociálních sítí stojí</h2>
{tab(('Co', 'Cena měsíčně', 'Kdo ji uvádí'), [('Dva, tři nebo čtyři příspěvky týdně', '5 000, 8 000 nebo 12 000 Kč', C.VANDEJ), ('Správa sítí v balíčku', 'od 6 900 Kč, větší 12 900 až 19 900 Kč, nejvyšší od 29 900 Kč', C.MEUI), ('Správa i s natáčením, 4 videa', '32 000 Kč', C.TRENDII_SPRAVA), ('Správa i s natáčením, 8 videí', '44 000 Kč', C.TRENDII_SPRAVA), ('Správa i s natáčením, 12 videí', '59 000 Kč', C.TRENDII_SPRAVA), ('Balíčky videí', '27 000 až 59 000 Kč', C.LOOPSIDE), ('Nastavení a správa reklam zvlášť', 'od 6 990 a od 7 900 Kč', f'{C.TRENDII_SPRAVA}, {C.MEUI}'), ('Sami s Reklem', 'od 1 990 Kč a pár hodin vašeho času', '<a href="/#cenik">Reklo</a>')])}
<p class="src">Ceny zveřejněné v prosinci 2026. Pro srovnání: {C.BRACKMEDIA} odhaduje lidi na volné noze na 5 až 15 tisíc a menší agentury na 20 až 50 tisíc Kč měsíčně. Rozpočet na reklamu se vždy platí zvlášť.</p>
<h2>Co v ceně bývá a co ne</h2>
{tab(('Práce', 'Bývá v ceně?'), [('Plán příspěvků a texty', 'ano'), ('Zveřejňování', 'ano'), ('Odpovědi na zprávy a komentáře', 'často jen za příplatek, někdy vůbec ne'), ('Natáčení', 'jen u dražších balíčků'), ('Placená reklama', 'zvlášť, i s rozpočtem pro Metu'), ('Přehled výsledků', 'ano, jednou měsíčně')])}
<p>Nechte si rozepsat hlavně dvě věci: kolik videí měsíčně dostanete a kdo je natočí.</p>
<h2>Kde je rozdíl v ceně</h2>
<p>Ve videu. Naplánovat příspěvek a odpovědět na komentář zvládne kdokoli z firmy za pár minut denně. Natočit a sestříhat video je to, kvůli čemu cena skočí z tisíců na desítky tisíc.</p>
<p>Nejlepší materiál přitom máte vy: svoji provozovnu, lidi a zákazníky. V rozboru 90 našich reklam zastavila víc lidí nevyleštěná videa z telefonu a víc se klikalo na člověka, který mluví živě. Agentura takový materiál stejně potřebuje od vás.</p>
<h2>Kdy se agentura vyplatí</h2>
{ul(['Ve firmě není nikdo, kdo by měl na sítě pár hodin týdně.', 'Potřebujete strategii a velké kampaně, ne jen pravidelný obsah.', 'Do reklamy dáváte tolik, že je správa jen malá část účtu.'])}
<h2>Kdy to zvládnete sami</h2>
{ul(['Máte co ukázat: provoz, výrobu, práci na zakázce.', 'Někdo z firmy má jednou týdně deset minut na natáčení telefonem.', 'Stačí vám dva příspěvky týdně a jedna reklama.'])}
<p>Jak na to, popisujeme v návodech, {link('jak-natocit-reels', 'jak natočit Reels')} a {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}. Střih, texty a plán za vás udělá Reklo, natáčení a zprávy od zákazníků zůstanou vám.</p>
<h2>Na co se zeptat, než podepíšete</h2>
{ul(['Kolik videí a příspěvků měsíčně dostaneme a kdo je natočí?', 'Čí bude stránka, reklamní účet a pixel? Správně mají být vaše.', 'Podle jakého čísla poznáme, že to funguje?', 'Jaká je výpovědní lhůta?'])}
<!--videa-->''',
    [('Kolik stojí správa sociálních sítí měsíčně?', 'Podle zveřejněných českých ceníků 5 000 až 12 000 Kč za dva až čtyři příspěvky týdně a 32 000 až 59 000 Kč i s natáčením čtyř až dvanácti videí.'),
     ('Je v ceně správy i reklama?', 'Většinou ne. Nastavení a správa kampaní začíná zhruba na 7 000 Kč měsíčně a rozpočet pro Metu se platí zvlášť.'),
     ('Dá se správa sítí zvládnout bez agentury?', 'Ano, když máte co natočit a někoho, kdo na to má pár hodin týdně. Nejtěžší část, video, dnes zvládnete z telefonu.')],
    videos=['tasker-recenze', 'magu-nikola'], kind='data', label='Správa sociálních sítí: cena', updated=NOVE,
    short=['Dva až čtyři příspěvky týdně stojí 5 000 až 12 000 Kč měsíčně.', 'Správa i s natáčením 4 až 12 videí vyjde na 32 000 až 59 000 Kč.', 'Reklama se platí zvlášť, její správa zhruba od 7 000 Kč.', 'Nejdražší část je video, zbytek zvládne kdokoli z firmy.'],
    rel=['marketingova-agentura', 'kolik-stoji-reklamni-video', 'cim-delat-reklamni-videa'])

