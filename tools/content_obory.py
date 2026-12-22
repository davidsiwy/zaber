from pages import page, ul, ol, link, RULES

PLANS = 'Plány začínají na 1 990 Kč měsíčně a první video je zdarma, bez karty.'

page(
    'reklamni-videa-pro-restaurace',
    'Reklamní videa pro restaurace a kavárny: co natočit a jak | Reklo',
    'Jak natočit reklamu pro restauraci nebo kavárnu, která přivede hosty. Co natočit na telefon, jak dlouhé video udělat a na co ho pustit. Ukázky skutečných reklam.',
    'Reklamní videa pro restaurace a kavárny',
    'Plný stůl v pátek večer nezařídí hezká fotka jídla. Zařídí ho video, které za patnáct vteřin ukáže, proč se k vám vyplatí jít právě dnes. Tady je přesně, co natočit, jak to sestříhat a na co reklamu pustit, aby přivedla hosty, a ne jen lajky.',
    f'''<h2>Proč fotka jídla na Instagramu nestačí</h2>
<p>Lidé na Instagramu a Facebooku vidí stovky fotek jídla denně. Fotka ukáže, jak talíř vypadá, ale neřekne, proč by měl člověk přijít zrovna k vám. Video má na to patnáct vteřin a může ukázat tři věci, které fotka neumí: atmosféru, člověka, který jídlo dělá, a chvíli, kdy host ochutná.</p>
<p>V restauraci Vista Resortu nám nejvíc rezervací a poptávek nosila videa, kde někdo mluvil přirozeně do kamery a za ním byl skutečný provoz. Vyleštěné záběry s hudbou vypadaly hezky, ale prodávaly méně.</p>
<h2>Co natočit v restauraci na telefon</h2>
{ul(['<b>Kuchaře nebo majitele</b>, jak jednou dvěma větami řekne, co dnes vaří a proč je to dobré. Nemusí to být herec. Stačí, když mluví jako s hostem u stolu.',
     '<b>Detail servírování</b>: talíř, který právě odchází z pasu, nalévání vína, pára z polévky, krájení masa. To je ideální první vteřina reklamy.',
     '<b>Sál nebo zahrádku ve chvíli, kdy se plní.</b> Lidé chodí tam, kde už lidé jsou. Prázdná restaurace v reklamě odrazuje.',
     '<b>Hosta, který ochutná</b>, a jeho reakci. Bez hraní, stačí se zeptat, jak mu chutná, a natáčet. Vždy se předem zeptejte, jestli smíte.',
     '<b>Cestu k vám</b>: vchod, výlohu, ceduli. Krátký záběr, aby bylo jasné, kde vás najít.'])}
<p>Točte na výšku. Ve dne u okna, večer v teplém světle restaurace, nikdy pod zářivkou v kuchyni. Deset krátkých záběrů po pěti až deseti vteřinách stačí na celou sadu reklam na měsíc.</p>
<h2>Jak má reklama restaurace vypadat</h2>
<p>Z dat našich kampaní vychází deset pravidel. Pro gastro platí beze zbytku:</p>
{RULES}
<p>V praxi to pro restauraci znamená třeba tohle: první vteřina je detail, jak kuchař pokládá steak na gril, bez hudby naplno. Ve druhé vteřině přijde kuchař do záběru a řekne „Každý čtvrtek pečeme celé jehně na otevřeném ohni.“ Pak dva tři záběry z plného sálu, host, který ochutná, a v osmé vteřině nabídka: „Rezervujte si stůl na čtvrtek, máme ještě volno.“ Celé video má kolem patnácti vteřin.</p>
<h2>Na co reklamu pustit</h2>
{ul(['<b>Polední menu</b> pro lidi z okolních kanceláří, s cílením na kilometr dva kolem restaurace. Krátké video s tím, co je dnes, a cenou.',
     '<b>Víkendový brunch nebo degustační večer</b> s rezervací přes web nebo telefon.',
     '<b>Dárkové vouchery</b> před Vánoci, Valentýnem a Dnem matek. U Vista Resortu je to jedna z nejsilnějších kampaní roku.',
     '<b>Firemní večírky a oslavy.</b> Jedna rezervace celé restaurace vydělá víc než týden běžného provozu. Tady se vyplatí víc verzí reklamy s jiným úhlem.'])}
<!--videa-->
<h2>Kolik verzí reklamy potřebujete</h2>
<p>Jedno video, které běží měsíc, je sázka. Facebook a Instagram odměňují reklamy, které se od sebe liší, protože každá zasáhne trochu jiné lidi. Na firemní večírky jsme ve Vista Resortu pustili tři videa ze stejného natáčení: jedno prodávalo zážitek uprostřed lesa, druhé soukromí celé restaurace jen pro tým a třetí konkrétní volné termíny v lednu. Po pár dnech bylo jasné, které nosí poptávky, a rozpočet šel tam.</p>
<p>Pokud nemáte čas stříhat, Reklo z vašich záběrů udělá několik konceptů naráz, každý ohodnotí a k tomu napíše scénář, co natočit příště. Víc v návodu {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklamní video pro restauraci?', 'Se střihačem obvykle od 1 500 Kč za krátké video, s agenturou a natáčením desítky tisíc. ' + PLANS),
     ('Musím mít profesionální kameru?', 'Ne. Stačí telefon. Reklamy natočené telefonem v přirozeném světle v našich kampaních fungovaly lépe než vyleštěná produkce.'),
     ('Jak dlouhá má být reklama pro restauraci?', 'Mezi 12 a 25 vteřinami. Reels nebo TikTok na profil může mít i minutu, když ukazuje celý postup a někdo k němu mluví.'),
     ('Kolik dát do reklamy restaurace?', 'Pro místní restauraci stačí na začátek pár set korun denně na týden a pak nechat běžet jen tu verzi, která nosí rezervace.')],
    videos=['restaurace', 'vecirek', 'vouchery'], kind='obor', label='Restaurace a kavárny')

page(
    'reklamni-videa-pro-salony',
    'Reklamní videa pro kosmetické salony, kadeřnictví a wellness | Reklo',
    'Jak natočit reklamu pro kosmetický salon, kadeřnictví nebo wellness, která zaplní volné termíny. Co natočit na telefon, proměna před a po a co v reklamě nedělat.',
    'Reklamní videa pro salony, kadeřnictví a wellness',
    'Volný termín ve středu odpoledne je ztracená tržba. Video, které ukáže proměnu a člověka, ke kterému se klientka těší, ho zaplní rychleji než sleva. Tady je, co natočit, jak to sestříhat a jak z toho udělat reklamu na volné termíny.',
    f'''<h2>Co v salonu prodává</h2>
<p>Klientka si salon nevybírá podle ceníku. Vybírá si podle toho, jestli věří, že odejde spokojená. Video to dokáže ukázat dvěma způsoby: výsledkem a člověkem. Výsledek je proměna před a po. Člověk jste vy nebo vaše kolegyně, které klientka svěří vlasy, pleť nebo hodinu klidu.</p>
<p>Ve wellness Vista Resortu nám nejlépe prodávaly reklamy, kde se mluvilo o konkrétní situaci, ve které se divák pozná, a ne o procedurách. Ne „masáž lávovými kameny 60 minut“, ale „Znáte někoho, kdo má čas na všechny, jen ne na sebe?“</p>
<h2>Co natočit v salonu na telefon</h2>
{ul(['<b>Proměnu před a po.</b> Stejný úhel, stejné světlo, stejná vzdálenost. Jen tak je rozdíl vidět na první pohled.',
     '<b>Detail práce</b>: ruce, nůžky, štětec, struktura vlasů nebo pleti zblízka. Ideální první vteřina.',
     '<b>Vás nebo kolegyni</b>, jak jednou dvěma větami řeknete, pro koho je ošetření a co klientce vyřeší.',
     '<b>Reakci klientky</b> na výsledek, pokud souhlasí s natáčením.',
     '<b>Prostor salonu</b> a uvítání, ať je jasné, kam klientka přijde.'])}
<p>Točte u okna nebo pod teplým světlem, ne pod zářivkou. Klientku se vždycky zeptejte, jestli ji můžete natáčet a použít video v reklamě.</p>
<h2>Jak má reklama salonu vypadat</h2>
{RULES}
<h2>Nejčastější chyby v reklamách salonů</h2>
{ul(['<b>Ceník přes celou obrazovku.</b> Velký text v obraze v našich datech nákup prodražoval. Cenu řekněte nebo dejte do krátkého titulku.',
     '<b>Hudba naplno od první vteřiny.</b> Tichý začátek drží diváka déle.',
     '<b>Proměna bez kontextu.</b> Samotné „před a po“ bez člověka, který řekne, co se dělo, prodává méně než stejná proměna s komentářem.',
     '<b>Studiové fotky z fotobanky.</b> Lidé poznají, že to není váš salon.'])}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Volné termíny na tento týden</b>, s cílením na ženy v okolí salonu.', '<b>Nové ošetření</b>, ukázané na skutečné klientce.', '<b>Dárkové poukazy</b> před svátky. Ve Vista Resortu patří vánoční vouchery k nejsilnějším kampaním roku.', '<b>Permanentky a balíčky</b>, které vracejí klientky pravidelně.'])}
<!--videa-->
<p>Až budete mít záběry, Reklo z nich udělá několik verzí reklamy, každou ohodnotí a napíše vám, co natočit příště. Jak reklamu potom spustit, najdete v návodu {link('reklama-na-instagramu', 'reklama na Instagramu')}.</p>''',
    [('Kolik stojí reklamní video pro salon?', 'U střihače obvykle od 1 500 Kč za video. ' + PLANS),
     ('Funguje proměna před a po i na Facebooku?', 'Ano, pokud je proměna vidět rychle a obě části jsou natočené ze stejného úhlu. Nejlépe s komentářem člověka, který ji dělal.'),
     ('Můžu použít fotky místo videa?', 'Můžete, Reklo umí pracovat i s fotkami. Video s mluvícím člověkem ale v našich datech prodávalo víc.'),
     ('Musím být v reklamě já?', 'Nemusíte, ale pomáhá to. Člověk, který mluví přirozeně, zvedal proklik ve všech našich značkách.')],
    videos=['vouchery', 'tasker-recenze'], kind='obor', label='Salony, kadeřnictví a wellness')

page(
    'reklamni-videa-pro-e-shopy',
    'Reklamní videa pro e-shopy, která prodávají | Reklo',
    'Jak natočit produktové video pro e-shop, které prodává na Facebooku, Instagramu a TikToku. Zkušenosti e-shopu Magu, který dělá z reklam přes 10 000 objednávek měsíčně.',
    'Reklamní videa pro e-shopy',
    'Produkt na bílém pozadí dnes na Instagramu skoro nikoho nezastaví. Prodává člověk, který produkt drží, používá a řekne, proč ho má rád. Tak to dělá i e-shop Magu, který z reklam udělá přes 10 000 objednávek měsíčně.',
    f'''<h2>Proč produktové fotky v reklamě nestačí</h2>
<p>Na produktovou fotku se člověk podívá, když už produkt hledá. V reklamě na Facebooku nebo Instagramu ho ale nehledá. Scrolluje a vy ho musíte zastavit a za pár vteřin přesvědčit, že tohle chce. To umí člověk a situace, ne produkt na bílém pozadí.</p>
<p>Magu prodává kombuchu a nápoje. Nejsilnější reklamy nejsou o složení, ale o situaci: večer, kdy člověk nechce alkohol, ale chce si dát něco dobrého. Produkt přijde až jako řešení té situace.</p>
<h2>Co natočit pro e-shop na telefon</h2>
{ul(['<b>Produkt v ruce a při použití</b>, ne položený na stole.', '<b>Člověka, který jednou větou řekne, jaký problém mu produkt vyřešil.</b> Klidně majitel, kolega nebo zákazník.', '<b>Rozbalení balíčku.</b> První dojem, který zákazník zažije, až mu přijde objednávka.', '<b>Detail materiálu, chuti nebo funkce</b>, kvůli které se produkt kupuje.', '<b>Situaci, kdy produkt dává smysl</b>: večer doma, ráno v práci, na výletě.'])}
<h2>Jak má reklama e-shopu vypadat</h2>
<p>V reklamách Magu, Taskeru a Vista Resortu se opakuje stejný vzorec:</p>
{RULES}
<h2>Kolik verzí reklamy potřebujete</h2>
<p>Jedna reklama nestačí. Z jednoho natáčení se vyplatí udělat několik verzí s jiným začátkem a jinou nabídkou, pustit je vedle sebe a za pár dní nechat běžet tu, která přináší nákupy. U e-shopu se vyplatí mít aspoň tři úhly: problém, který produkt řeší, radost z produktu a sezónní příležitost jako Vánoce.</p>
<!--videa-->
<h2>Na co si dát pozor</h2>
{ul(['<b>Měřte nákupy, ne zhlédnutí.</b> Bez Meta Pixelu nebo napojení přes Conversions API nevíte, která reklama prodává. Víc v návodu ' + link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku') + '.', '<b>Cenu až po problému.</b> Sleva v první vteřině v našich datech nefungovala.', '<b>Nepřepalujte text.</b> Popis produktu patří na web, ne přes video.'])}''',
    [('Kolik stojí produktové video pro e-shop?', 'U střihače nebo agentury tisíce až desítky tisíc korun. ' + PLANS),
     ('Potřebuji influencera?', 'Ne nutně. V našich datech fungoval nejlépe obyčejný člověk, který mluví přirozeně. Klidně majitel nebo kolega.'),
     ('Funguje to i pro TikTok?', 'Ano. Reklo připraví formát 9:16 pro Reels, Stories a TikTok a 4:5 pro feed Facebooku a Instagramu.'),
     ('Kolik reklam má e-shop mít spuštěných naráz?', 'Aspoň tři různé koncepty. Po pár dnech nechte běžet ty, které mají nejnižší cenu za nákup.')],
    videos=['magu-julie', 'magu-nikola', 'magu-tereza'], kind='obor', label='E-shopy')

page(
    'reklamni-videa-pro-remeslniky',
    'Reklamní videa pro řemeslníky, úklid a služby | Reklo',
    'Jak natočit reklamu pro řemeslníky, úklidové a servisní firmy, která přinese poptávky. Co natočit na zakázce a jak video sestříhat. Zkušenosti z kampaní Taskeru.',
    'Reklamní videa pro řemeslníky a služby',
    'Dobrého řemeslníka si lidé vybírají podle toho, jestli mu věří. Video z opravdové zakázky s člověkem, který práci dělá, vybuduje důvěru za patnáct vteřin. Takhle sbírá zákazníky i úklidová služba Tasker.',
    f'''<h2>Co u služeb prodává</h2>
<p>U služby si zákazník nemůže produkt osahat. Kupuje si slib, že práce dopadne dobře a člověk, který přijde, bude slušný a spolehlivý. Video je nejrychlejší způsob, jak tohle ukázat: skutečný člověk, skutečná zakázka, skutečný výsledek.</p>
<p>Tasker má tři typy reklam, které fungují: člověk natočený telefonem v autě cestou na zakázku, recenze zákaznice se záběry před a po a rychlé detaily práce. Všechny jsou natočené telefonem.</p>
<h2>Co natočit na zakázce</h2>
{ul(['<b>Stav před prací a po ní</b>, ze stejného místa a úhlu.', '<b>Sebe nebo kolegu při práci</b> a jednu větu do kamery, co právě děláte a proč.', '<b>Detail řemesla</b>: spoj, povrch, čistý roh, hotový detail. Ideální první vteřina.', '<b>Spokojeného zákazníka</b>, pokud souhlasí. Jedna věta od něj má větší váhu než deset vašich.', '<b>Cestu na zakázku</b>, auto, nářadí. Ukazuje, že jste skutečná firma.'])}
<h2>Jak má vypadat reklama, která nosí poptávky</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Konkrétní službu</b> s cenou od, cílenou na vaše město nebo okres.', '<b>Sezónní práce</b>: úklid po zimě, příprava zahrady, kontrola topení před zimou.', '<b>Reference</b> ve formě krátkého videa se zákazníkem.', '<b>Nábor</b>, když hledáte lidi. Funguje stejný princip: konkrétní člověk, který mluví k jednomu divákovi.'])}
<!--videa-->
<h2>Jak to zvládnout, když nemáte čas</h2>
<p>Na zakázce stačí vytáhnout telefon na dvě minuty: jeden záběr před, pár detailů při práci, jeden po a pokud to jde, jedna věta zákazníka. Za měsíc máte materiál na deset reklam. Reklo z něj sestříhá několik verzí, ohodnotí je a řekne vám, co příště dotočit.</p>''',
    [('Kolik stojí reklamní video pro řemeslníka?', 'U střihače obvykle od 1 500 Kč za video. ' + PLANS),
     ('Nemám čas točit. Stačí pár záběrů?', 'Ano. Na první video stačí několik krátkých záběrů z jedné zakázky. Reklo vám pak napíše scénář, co natočit příště.'),
     ('Kam reklamu pustit?', 'Pro místní služby nejlépe Facebook a Instagram s cílením na okolí. Reklo připraví oba formáty.'),
     ('Můžu v reklamě ukázat zákazníka?', 'Jen s jeho souhlasem. Stačí se zeptat přímo na místě a souhlas si nechat poslat zprávou.')],
    videos=['tasker-auto', 'tasker-recenze', 'tasker-detaily'], kind='obor', label='Řemeslníci a služby')

page(
    'reklamni-videa-pro-hotely',
    'Reklamní videa pro hotely a penziony: co natočit, aby to plnilo pokoje | Reklo',
    'Jak natočit reklamu pro hotel nebo penzion na Facebook a Instagram, která přivede přímé rezervace. Co natočit telefonem a na co reklamu pustit. Zkušenosti Vista Resortu.',
    'Reklamní videa pro hotely a penziony',
    'Hosté si dnes hotel vybírají podle videí, ne podle fotek na Bookingu. Video, které ukáže, jaké to u vás je, přivede přímé rezervace bez provize. Tady je, co natočit a jak, podle kampaní Vista Resortu.',
    f'''<h2>Proč hotelu nestačí fotky</h2>
<p>Fotky pokoje má každý hotel a na všech vypadají pokoje podobně. Host se ale nerozhoduje podle pokoje. Rozhoduje se podle toho, jak se u vás bude cítit: jak vypadá ráno na terase, jak zní večer v restauraci, kdo ho přivítá. To umí ukázat jen video.</p>
<p>Ve Vista Resortu nám nejlépe fungovaly reklamy, které prodávaly konkrétní zážitek nebo příležitost: vánoční voucher, večírek uprostřed lesa, novoroční akce. Reklama „náš hotel je krásný“ prodávala nejméně.</p>
<h2>Co natočit v hotelu na telefon</h2>
{ul(['<b>Příjezd</b>: brána, auto, první pohled na budovu.', '<b>Pokoj ve chvíli, kdy do něj host vejde</b>: otevření dveří, závěs, výhled.', '<b>Snídani zblízka</b>: káva, pečivo, ruce u stolu.', '<b>Wellness nebo okolí</b> v teplém světle, ideálně ráno nebo navečer.', '<b>Recepční nebo majitele</b>, jak jednou větou řekne, co u vás hosté zažijí.'])}
<p>Točte v interiéru. Záběry uvnitř měly v našich datech lepší cenu za nákup než záběry venku, i když venkovní záběry vypadají efektněji.</p>
<h2>Jak má reklama hotelu vypadat</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Dárkové vouchery</b> na pobyt nebo wellness. Před Vánoci nejsilnější kampaň roku.', '<b>Víkendové pobyty</b> s konkrétním programem, ne obecně „přijeďte k nám“.', '<b>Firemní akce a teambuildingy</b>. Jedna poptávka vydělá víc než desítky nocí.', '<b>Mimosezónní balíčky</b> na termíny, které potřebujete zaplnit.'])}
<!--videa-->
<h2>Přímé rezervace místo provize</h2>
<p>Každá rezervace přes reklamu a vlastní web je rezervace bez provize rezervačnímu portálu. Proto se u hotelů vyplatí měřit, kolik přímých rezervací reklama přivedla, a ne kolik měla zhlédnutí. Jak měření nastavit, popisujeme v návodu {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklamní video pro hotel?', 'Natáčení s agenturou stojí desítky tisíc korun. ' + PLANS),
     ('Potřebuji dron?', 'Ne. Záběr z dronu je hezký, ale v našich datech prodávaly víc záběry zevnitř a člověk, který mluví.'),
     ('Jak dlouhá má být reklama hotelu?', '12 až 25 vteřin. Delší prohlídka hotelu patří na web nebo na YouTube, ne do reklamy.'),
     ('Můžu natáčet hosty?', 'Jen s jejich souhlasem. Často stačí natáčet personál a prostory.')],
    videos=['vouchery', 'vecirek', 'novorocni'], kind='obor', label='Hotely a penziony')

page(
    'reklamni-videa-pro-fitness',
    'Reklamní videa pro fitness, posilovny a osobní trenéry | Reklo',
    'Jak natočit reklamu pro fitness, posilovnu, studio nebo osobního trenéra, která přivede nové klienty. Co natočit telefonem, jak má video vypadat a na co ho pustit.',
    'Reklamní videa pro fitness a trenéry',
    'Člověk, který chce začít cvičit, se nejvíc bojí, že bude mezi ostatními vypadat hloupě. Reklama, která ukáže přátelského trenéra a normální lidi, ho přesvědčí víc než vyrýsovaná těla. Tady je, co natočit.',
    f'''<h2>Co ve fitness prodává</h2>
<p>Fitness reklamy jsou plné dokonalých těl a hlasité hudby. Proto je lidé přeskakují. Nového klienta nepřesvědčí, jak vypadáte vy. Přesvědčí ho, že u vás bude v dobrých rukou a že to zvládne i on.</p>
<p>Platí to, co jsme viděli ve všech našich značkách: člověk, který mluví přirozeně, prodává víc než montáž se hudbou. U trenéra to platí dvojnásob, protože si klient vybírá právě člověka.</p>
<h2>Co natočit ve fitness na telefon</h2>
{ul(['<b>Trenéra s klientem</b> při tréninku, s krátkým komentářem, na co si dát pozor.', '<b>Jeden cvik s vysvětlením</b>. Užitečné video, které lidé uloží a sdílí.', '<b>Klienta, který řekne, kde začínal</b> a co se změnilo. Se souhlasem.', '<b>Atmosféru lekce</b>: skupinu, smích, energii.', '<b>Detail v první vteřině</b>: ruce na čince, tkaničky, kapka potu.'])}
<h2>Jak má reklama fitness vypadat</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['<b>První lekce nebo trénink zdarma</b>. Nejnižší bariéra pro nového klienta.', '<b>Leden a září</b>, kdy lidé začínají. Připravte reklamy dopředu.', '<b>Permanentky a členství</b> pro lidi, kteří už u vás byli.', '<b>Osobní tréninky</b> s konkrétním cílem, třeba záda nebo návrat po porodu.'])}
<!--videa-->''',
    [('Kolik stojí reklamní video pro fitness?', 'U střihače obvykle od 1 500 Kč za video. ' + PLANS),
     ('Mám v reklamě ukazovat proměny postavy?', 'Opatrně. Meta má pravidla pro reklamy na zdraví a vzhled a reklamy s nereálnými sliby zamítá. Lépe funguje příběh klienta a jeho slova.'),
     ('Jak často natáčet?', 'Stačí jedno krátké natáčení týdně. Za měsíc máte materiál na desítky postů a několik reklam.')],
    videos=['tasker-auto', 'nabor'], kind='obor', label='Fitness a trenéři')

page(
    'reklamni-videa-pro-autoservisy',
    'Reklamní videa pro autoservisy, pneuservisy a autodetailing | Reklo',
    'Jak natočit reklamu pro autoservis, pneuservis nebo autodetailing, která přivede zákazníky. Co natočit v dílně telefonem a na co reklamu pustit.',
    'Reklamní videa pro autoservisy a autodetailing',
    'Lidé autoservisům nevěří, dokud nevidí, kdo jim na auto sahá. Video z dílny s mechanikem, který srozumitelně vysvětlí, co dělá, tu nedůvěru boří lépe než jakákoli sleva.',
    f'''<h2>Co u autoservisu prodává</h2>
<p>Zákazník autoservisu se bojí dvou věcí: že zaplatí za něco, co nebylo potřeba, a že auto dostane zpátky pozdě. Video může obojí rozptýlit. Mechanik, který ukáže opotřebený díl a jednou větou vysvětlí, proč je potřeba ho vyměnit, buduje důvěru. Autodetailing má navíc výhodu proměny před a po, která v reklamách funguje skvěle.</p>
<h2>Co natočit v dílně na telefon</h2>
{ul(['<b>Mechanika s dílem v ruce</b> a jednu větu, co je s ním špatně.', '<b>Proměnu před a po</b> u detailingu: interiér, lak, kola, ze stejného úhlu.', '<b>Detail práce</b> v první vteřině: klíč, pěna, leštička.', '<b>Předání auta zákazníkovi</b>, pokud souhlasí.', '<b>Čistou dílnu</b>. Pořádek prodává důvěru.'])}
<h2>Jak má reklama autoservisu vypadat</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Přezouvání pneu</b> v říjnu a v březnu, s cílením na okolí.', '<b>Servisní prohlídku a STK</b> s konkrétní cenou od.', '<b>Klimatizaci</b> před létem.', '<b>Detailing a keramiku</b> jako dárek nebo před prodejem auta.'])}
<!--videa-->''',
    [('Kolik stojí reklamní video pro autoservis?', 'U střihače obvykle od 1 500 Kč za video. ' + PLANS),
     ('Mám v dílně hluk. Vadí to?', 'Nevadí, pokud mechanik mluví blízko telefonu. Pomůže levný klopový mikrofon.'),
     ('Kdy reklamu na pneuservis pustit?', 'Zhruba dva týdny před tím, než lidé začnou přezouvat, aby měli termín u vás dřív než jinde.')],
    videos=['tasker-detaily', 'tasker-auto'], kind='obor', label='Autoservisy a detailing')

page(
    'reklamni-videa-pro-pekarny-a-cukrarny',
    'Reklamní videa pro pekárny, cukrárny a bistra | Reklo',
    'Jak natočit reklamu pro pekárnu, cukrárnu nebo bistro, která přivede zákazníky a objednávky dortů. Co natočit telefonem v provozu a na co reklamu pustit.',
    'Reklamní videa pro pekárny a cukrárny',
    'Čerstvé pečivo a dorty jsou jedny z nejvděčnějších věcí, co se dají natočit. Přesto většina pekáren dává na Instagram jen fotky z vitríny. Video z výroby s člověkem, který peče, prodává mnohem víc.',
    f'''<h2>Proč video z výroby funguje</h2>
<p>Lidé milují vidět, jak věci vznikají: těsto, které se táhne, krém, který se roztírá, plech, který vyjíždí z pece. Je to přesně ten detail v pohybu, který v našich datech nejlépe fungoval jako první vteřina reklamy. Stačí k němu přidat člověka, který jednou větou řekne, co právě peče.</p>
<h2>Co natočit v pekárně nebo cukrárně</h2>
{ul(['<b>Výrobu zblízka</b>: hnětení, plnění, zdobení, řez dortem.', '<b>Vytahování z pece</b> brzy ráno, s párou.', '<b>Pekaře nebo cukrářku</b>, jak řekne, co dnes upekli a od kolika to je.', '<b>Vitrínu ve chvíli, kdy je plná</b>, a frontu zákazníků.', '<b>Zákazníka, který ochutná</b>, se souhlasem.'])}
<h2>Jak má reklama vypadat</h2>
{RULES}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Dorty na objednávku</b> k narozeninám a svatbám. Nejvyšší hodnota objednávky.', '<b>Sezónní pečivo</b>: vánoční cukroví, mazance, svatomartinské rohlíčky.', '<b>Snídaně a káva</b> pro lidi z okolí, s cílením na pár set metrů.', '<b>Firemní catering</b> a chlebíčky na porady.'])}
<!--videa-->''',
    [('Kolik stojí reklamní video pro pekárnu?', 'U střihače obvykle od 1 500 Kč za video. ' + PLANS),
     ('Kdy natáčet?', 'Ráno při pečení. Světlo z pece a pára jsou nejlepší záběry dne.'),
     ('Jak dlouhé video udělat?', 'Reklamu 12 až 25 vteřin. Reels nebo TikTok na profil může mít i minutu, když ukazuje celý postup a někdo k němu mluví.')],
    videos=['magu-tereza', 'restaurace'], kind='obor', label='Pekárny a cukrárny')
