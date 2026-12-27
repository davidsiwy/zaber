"""Reklama podle oboru, česky. Co má každý obor navíc (čísla, scénáře, výpočet), je v obory_video.py."""
from obory_video import u_nas
from pages import page, ul, ol, link

PLANS = 'S Reklem začínají plány na 1 990 Kč měsíčně a první video je zdarma, bez karty.'

page(
    'reklamni-videa-pro-restaurace',
    'Reklamní videa pro restaurace a kavárny: co natočit a jak | Reklo',
    'Jak natočit reklamu pro restauraci nebo kavárnu, která přivede hosty. Co natočit na telefon, jak dlouhé video udělat a na co ho pustit. Ukázky skutečných reklam.',
    'Reklamní videa pro restaurace a kavárny',
    'Plný stůl v pátek večer nezařídí hezká fotka jídla. Pomůže video, které za patnáct vteřin ukáže, proč se k vám vyplatí jít právě dnes. Tady je přesně, co natočit, jak to sestříhat a na co reklamu pustit, aby přivedla hosty, a ne jen lajky.',
    f'''<h2>Proč fotka jídla na Instagramu nestačí</h2>
<p>Lidé na Instagramu a Facebooku vidí stovky fotek jídla denně. Fotka ukáže, jak talíř vypadá, ale neřekne, proč by měl člověk přijít zrovna k vám. Video má na to patnáct vteřin a může ukázat tři věci, které fotka neumí: atmosféru, člověka, který jídlo dělá, a chvíli, kdy host ochutná.</p>
<p>Ve Vista Resortu jsme rozebrali 31 vlastních reklam. Víc lidí klikalo na ty, kde někdo živě mluví z vlastní zkušenosti. Nejhůř dopadly sestřihy hezkých záběrů s hudbou, ve kterých nikdo nepromluví.</p>
<h2>Co natočit v restauraci na telefon</h2>
{ul(['<b>Kuchaře nebo majitele</b>, jak jednou dvěma větami řekne, co dnes vaří a proč je to dobré. Nemusí to být herec. Stačí, když mluví jako s hostem u stolu.',
     '<b>Detail servírování</b>: talíř, který právě odchází z kuchyně, nalévání vína, pára z polévky, krájení masa. To je ideální první vteřina reklamy.',
     '<b>Sál nebo zahrádku ve chvíli, kdy se plní.</b> Lidé chodí tam, kde už lidé jsou. Prázdná restaurace v reklamě odrazuje.',
     '<b>Hosta, který ochutná</b>, a jeho reakci. Bez hraní, stačí se zeptat, jak mu chutná, a natáčet. Vždy se předem zeptejte, jestli smíte.',
     '<b>Cestu k vám</b>: vchod, výlohu, ceduli. Krátký záběr, aby bylo jasné, kde vás najít.'])}
<p>Točte na výšku. Ve dne u okna, večer v teplém světle restaurace, nikdy pod zářivkou v kuchyni. Deset krátkých záběrů po pěti až deseti vteřinách stačí na celou sadu reklam na měsíc.</p>
{u_nas('restaurace', 'cs')[0]}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Polední menu</b> pro lidi z okolních kanceláří, s cílením na kilometr dva kolem restaurace. Krátké video s tím, co je dnes, a cenou.',
     '<b>Víkendový brunch nebo degustační večer</b> s rezervací přes web nebo telefon.',
     '<b>Dárkové vouchery</b> před Vánoci, Valentýnem a Dnem matek. Ve Vista Resortu na ně máme každou zimu samostatnou kampaň.',
     '<b>Firemní večírky a oslavy.</b> Jedna rezervace celé restaurace se vyrovná několika běžným večerům. Tady se vyplatí víc verzí reklamy s jiným úhlem.'])}
{u_nas('restaurace', 'cs')[1]}
<!--videa-->
<h2>Kolik verzí reklamy potřebujete</h2>
<p>Jedno video, které běží měsíc, je sázka. Facebook a Instagram odměňují reklamy, které se od sebe liší, protože každá zasáhne trochu jiné lidi. Na firemní večírky má Vista Resort tři videa ze stejného natáčení: jedno prodává zážitek uprostřed lesa, druhé soukromí celé restaurace jen pro tým a třetí konkrétní volné termíny v lednu. Které přivede nejvíc poptávek, se předem nedá uhodnout. Proto běží vedle sebe a rozpočet dostane to, které je nosí.</p>
<p>Pokud nemáte čas stříhat, Reklo z vašich záběrů udělá několik konceptů naráz, každý ohodnotí a k tomu napíše scénář, co natočit příště. Víc v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklamní video pro restauraci?', 'Střih krátkého videa z vašich záběrů 1 500 až 2 500 Kč, i s natočením 4 900 až 8 500 Kč (zveřejněné české ceníky, prosinec 2026). ' + PLANS),
     ('Musím mít profesionální kameru?', 'Ne. Stačí telefon. U našich reklam zastavila videa, která vypadala jako natočená telefonem, víc lidí než vyleštěná produkce.'),
     ('Jak dlouhá má být reklama pro restauraci?', 'Mezi 12 a 25 vteřinami. Reels nebo TikTok na profil může mít i minutu, když ukazuje celý postup a někdo k němu mluví.'),
     ('Kolik dát do reklamy restaurace?', 'Na začátek stačí 150 až 300 Kč denně. Nechte vedle sebe běžet tři různá videa aspoň dva týdny a teprve potom vypínejte. Kolik si můžete za hosta dovolit, spočítá <a href="/kolik-stoji-reklama-na-facebooku/">kalkulačka</a>.')],
    videos=['restaurace', 'vecirek', 'vouchery'], kind='obor', label='Restaurace a kavárny')

page(
    'reklamni-videa-pro-salony',
    'Reklamní videa pro kosmetické salony, kadeřnictví a wellness | Reklo',
    'Jak natočit reklamu pro kosmetický salon, kadeřnictví nebo wellness, která pomůže zaplnit volné termíny. Co natočit telefonem a čemu se vyhnout.',
    'Reklamní videa pro salony, kadeřnictví a wellness',
    'Volný termín ve středu odpoledne je ztracená tržba. Video, které ukáže proměnu a člověka, ke kterému se klientka bude těšit, ho pomůže zaplnit i bez slevy. Tady je, co natočit, jak to sestříhat a jak z toho udělat reklamu na volné termíny.',
    f'''<h2>Co v salonu prodává</h2>
<p>Klientka si salon nevybírá podle ceníku. Vybírá si podle toho, jestli věří, že odejde spokojená. Video to dokáže ukázat dvěma způsoby: výsledkem a člověkem. Výsledek je proměna před a po. Člověk jste vy nebo vaše kolegyně, které klientka svěří vlasy, pleť nebo hodinu klidu.</p>
<p>Reklama na wellness vouchery Vista Resortu proto nezačíná procedurou, ale situací, ve které se divák pozná. Ne „masáž lávovými kameny 60 minut“, ale „Znáte někoho, kdo má čas na všechny, jen ne na sebe?“</p>
<h2>Co natočit v salonu na telefon</h2>
{ul(['<b>Proměnu před a po.</b> Stejný úhel, stejné světlo, stejná vzdálenost. Jen tak je rozdíl vidět na první pohled.',
     '<b>Detail práce</b>: ruce, nůžky, štětec, struktura vlasů nebo pleti zblízka. Ideální první vteřina.',
     '<b>Vás nebo kolegyni</b>, jak jednou dvěma větami řeknete, pro koho je ošetření a co klientce vyřeší.',
     '<b>Reakci klientky</b> na výsledek, pokud souhlasí s natáčením.',
     '<b>Prostor salonu</b> a uvítání, ať je jasné, kam klientka přijde.'])}
<p>Točte u okna nebo pod teplým světlem, ne pod zářivkou. Klientku se vždycky zeptejte, jestli ji můžete natáčet a použít video v reklamě.</p>
{u_nas('salony', 'cs')[0]}
<h2>Nejčastější chyby v reklamách salonů</h2>
{ul(['<b>Ceník přes celou obrazovku.</b> Velký text zakryje právě to, co chcete ukázat. Cenu řekněte nebo dejte do krátkého titulku.',
     '<b>Hudba naplno od první vteřiny.</b> Přehluší, co říkáte, a hned prozradí, že jde o reklamu.',
     '<b>Proměna bez kontextu.</b> Samotné „před a po“ neřekne, kdo to udělal ani proč zrovna takhle. Přidejte pár vět člověka, který u toho byl.',
     '<b>Studiové fotky z fotobanky.</b> Lidé poznají, že to není váš salon.'])}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Volné termíny na tento týden</b>, s cílením na ženy v okolí salonu.', '<b>Nové ošetření</b>, ukázané na skutečné klientce.', '<b>Dárkové poukazy</b> před svátky. Poukaz jde vytisknout doma, takže se hodí i na poslední chvíli.', '<b>Permanentky a balíčky</b>, díky kterým se klientky pravidelně vracejí.'])}
{u_nas('salony', 'cs')[1]}
<!--videa-->
<p>Až budete mít záběry, Reklo z nich udělá několik verzí reklamy, každou ohodnotí a napíše vám, co natočit příště. Jak reklamu potom spustit, najdete v návodu {link('reklama-na-instagramu', 'reklama na Instagramu')}.</p>''',
    [('Smím v reklamě slibovat, jak bude klientka vypadat?', 'Ne. Meta zamítá reklamy, které slibují nereálnou proměnu nebo v lidech vyvolávají špatný pocit z toho, jak vypadají. Ukažte skutečnou klientku a řekněte, co přesně jste dělali.'),
     ('Funguje proměna před a po i na Facebooku?', 'U vlasů a líčení ano, když je proměna vidět rychle a ze stejného úhlu. U estetických zákroků ji Meta zamítá, tam ukažte postup. Nejlépe s komentářem člověka, který ji dělal.'),
     ('Můžu použít fotky místo videa?', 'Můžete, Reklo umí pracovat i s fotkami. Na reklamy, kde někdo živě mluví, ale lidé u nás klikali častěji.'),
     ('Musím být v reklamě já?', 'Nemusíte, ale pomáhá to. Člověk, který mluví přirozeně, zvedal proklik u všech tří našich značek.')],
    videos=['vouchery', 'tasker-recenze'], kind='obor', label='Salony, kadeřnictví a wellness')

page(
    'reklamni-videa-pro-e-shopy',
    'Reklamní videa pro e-shopy, která prodávají | Reklo',
    'Jak natočit produktové video, které prodává na Facebooku, Instagramu a TikToku. Zkušenosti e-shopu Magu, kterému reklamy přivedou kolem 10 000 objednávek měsíčně.',
    'Reklamní videa pro e-shopy',
    'Produkt na bílém pozadí dnes na Instagramu skoro nikoho nezastaví. Zastaví spíš člověk, který produkt drží, používá a řekne, proč ho má rád. Tak to dělá i e-shop Magu, kterému reklamy přivedou kolem 10 000 objednávek měsíčně.',
    f'''<h2>Proč produktové fotky v reklamě nestačí</h2>
<p>Na produktovou fotku se člověk podívá, když už produkt hledá. V reklamě na Facebooku nebo Instagramu ho ale nehledá. Scrolluje a vy ho musíte zastavit a za pár vteřin přesvědčit, že tohle chce. To umí člověk a situace, ne produkt na bílém pozadí.</p>
<p>Magu prodává kombuchu a nápoje. Jeho reklamy proto nezačínají složením, ale situací: večer, kdy člověk nechce alkohol, ale chce si dát něco dobrého. Produkt přijde až jako řešení. Když jsme rozebrali 42 videí Magu, zastavila ta s produktem v první vteřině míň lidí.</p>
<h2>Co natočit pro e-shop na telefon</h2>
{ul(['<b>Produkt v ruce a při použití</b>, ne položený na stole.', '<b>Člověka, který jednou větou řekne, jaký problém mu produkt vyřešil.</b> Klidně majitel, kolega nebo zákazník.', '<b>Rozbalení balíčku.</b> První dojem, který zákazník zažije, až mu přijde objednávka.', '<b>Detail materiálu, chuti nebo funkce</b>, kvůli které se produkt kupuje.', '<b>Situaci, kdy produkt dává smysl</b>: večer doma, ráno v práci, na výletě.'])}
{u_nas('eshopy', 'cs')[0]}
<h2>Kolik verzí reklamy potřebujete</h2>
<p>Jedna reklama nestačí. Z jednoho natáčení se vyplatí udělat několik verzí s jiným začátkem a jinou nabídkou, pustit je vedle sebe a po týdnu nechat běžet ty, do kterých Meta dává nejvíc peněz. U e-shopu se vyplatí mít aspoň tři úhly: problém, který produkt řeší, radost z produktu a sezónní příležitost jako Vánoce.</p>
{u_nas('eshopy', 'cs')[1]}
<!--videa-->
<h2>Na co si dát pozor</h2>
{ul(['<b>Měřte nákupy, ne zhlédnutí.</b> Bez Meta Pixelu nebo napojení přes Conversions API nevíte, která reklama prodává. Víc v návodu ' + link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku') + '.', '<b>Cenu až po problému.</b> A nespoléhejte na slevu. Jestli ve videu zazní, v našich reklamách výsledek neměnilo.', '<b>S textem v obraze šetřete.</b> Popis produktu patří na web, ne přes video.'])}''',
    [('Kolik stojí produktové video pro e-shop?', 'U střihače nebo agentury tisíce až desítky tisíc korun. ' + PLANS),
     ('Potřebuji influencera?', 'Ne nutně. V našich reklamách nezáleželo na tom, jak je člověk hezký a upravený, ale na tom, jestli mluví živě a z vlastní zkušenosti. Klidně majitel nebo kolega.'),
     ('Funguje to i pro TikTok?', 'Ano. Reklo připraví formát 9:16 pro Reels, Stories a TikTok a 4:5 pro hlavní kanál Facebooku a Instagramu.'),
     ('Kolik reklam má e-shop mít spuštěných naráz?', 'Aspoň tři různé koncepty. Po týdnu nechte běžet ty, do kterých Meta dokáže pouštět peníze, aniž by nákup zdražoval.')],
    videos=['magu-julie', 'magu-nikola', 'magu-tereza'], kind='obor', label='E-shopy')

page(
    'reklamni-videa-pro-remeslniky',
    'Reklamní videa pro řemeslníky, úklid a služby | Reklo',
    'Jak natočit reklamu pro řemeslníky, úklidové a servisní firmy, která přinese poptávky. Co natočit na zakázce a jak video sestříhat. Zkušenosti z kampaní Taskeru.',
    'Reklamní videa pro řemeslníky a služby',
    'Dobrého řemeslníka si lidé vybírají podle toho, jestli mu věří. Video z opravdové zakázky s člověkem, který práci dělá, důvěře pomůže, i když má jen patnáct vteřin. Takhle sbírá zákazníky i úklidová služba Tasker.',
    f'''<h2>Co u služeb prodává</h2>
<p>U služby si zákazník nemůže produkt osahat. Kupuje si slib, že práce dopadne dobře a člověk, který přijde, bude slušný a spolehlivý. Video je nejrychlejší způsob, jak tohle ukázat: skutečný člověk, skutečná zakázka, skutečný výsledek.</p>
<p>Tasker točí hlavně tři typy reklam: člověk natočený telefonem v autě cestou na zakázku, recenze zákaznice se záběry před a po a rychlé detaily práce. Všechny jsou natočené telefonem.</p>
<h2>Co natočit na zakázce</h2>
{ul(['<b>Stav před prací a po ní</b>, ze stejného místa a úhlu.', '<b>Sebe nebo kolegu při práci</b> a jednu větu do kamery, co právě děláte a proč.', '<b>Detail řemesla</b>: spoj, povrch, čistý roh, hotový detail. Ideální první vteřina.', '<b>Spokojeného zákazníka</b>, pokud souhlasí. Jedna věta od něj má větší váhu než deset vašich.', '<b>Cestu na zakázku</b>, auto, nářadí. Ukazuje, že jste skutečná firma.'])}
{u_nas('remesla', 'cs')[0]}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Konkrétní službu</b> s cenou od, cílenou na vaše město nebo okres.', '<b>Sezónní práce</b>: úklid po zimě, příprava zahrady, kontrola topení před zimou.', '<b>Reference</b> ve formě krátkého videa se zákazníkem.', '<b>Nábor</b>, když hledáte lidi. Funguje stejný princip: konkrétní člověk, který mluví k jednomu divákovi.'])}
{u_nas('remesla', 'cs')[1]}
<!--videa-->
<h2>Jak to zvládnout, když nemáte čas</h2>
<p>Na zakázce stačí vytáhnout telefon na dvě minuty: jeden záběr před, pár detailů při práci, jeden po a pokud to jde, jedna věta zákazníka. Za měsíc máte materiál na deset reklam. Reklo z něj sestříhá několik verzí, ohodnotí je a řekne vám, co příště dotočit.</p>''',
    [('Mám v reklamě říct cenu?', 'Aspoň „od“. Kdo na ni nemá, ten se neozve, a vy ušetříte zbytečné výjezdy.'),
     ('Nemám čas točit. Stačí pár záběrů?', 'Ano. Na první video stačí několik krátkých záběrů z jedné zakázky. Reklo vám pak napíše scénář, co natočit příště.'),
     ('Kam reklamu pustit?', 'Pro místní služby nejlépe Facebook a Instagram s cílením na okolí. Reklo připraví oba formáty.'),
     ('Můžu v reklamě ukázat zákazníka?', 'Jen s jeho souhlasem. Stačí se zeptat přímo na místě a souhlas si nechat poslat zprávou.')],
    videos=['tasker-auto', 'tasker-recenze', 'tasker-detaily'], kind='obor', label='Řemeslníci a služby')

