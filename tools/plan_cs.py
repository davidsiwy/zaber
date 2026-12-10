"""Czech pages scheduled for 2027. Each appears on its publish date (daily GitHub job)."""
from pages import ul, ol
from plan_helpers import obor, guide

P = 'Plány začínají na 1 990 Kč měsíčně a první video je zdarma, bez karty.'
C = 'cs'

guide(C, 'jak-napsat-text-k-reklame-na-facebooku', 'Jak napsat text k reklamě na Facebooku, který prodává | Reklo',
      'Jak napsat text k reklamě na Facebooku a Instagramu: první řádek, délka, výzva k akci a čemu se vyhnout. Příklady pro malé firmy.',
      'Jak napsat text k reklamě na Facebooku',
      'Text pod videem čte jen zlomek lidí, ale ti, kdo ho čtou, jsou ti, kteří se rozhodují koupit. Proto se vyplatí ho napsat pořádně. Stačí pár pravidel.',
      f'''<h2>První řádek rozhoduje</h2>
<p>Facebook i Instagram ukážou z textu jen začátek, zbytek se schová za „Zobrazit více“. První řádek proto musí obstát sám: říct, pro koho reklama je, nebo pojmenovat situaci, kterou čtenář zná. Ne „Jsme rodinná firma s tradicí“, ale „Nestíháte uklízet a víkend vám utíká?“</p>
<h2>Jak dlouhý text psát</h2>
<p>U levnějších a jednoduchých nabídek stačí jedna dvě věty. U dražších služeb, kde se člověk rozhoduje déle, funguje delší text s konkrétními fakty: co přesně dostane, kolik to stojí, jak dlouho to trvá. Délka sama o sobě nevadí, vadí prázdné věty.</p>
<h2>Struktura, která funguje</h2>
{ol(['Situace nebo problém, který čtenář zná.', 'Co mu nabízíte, jednou větou.', 'Jeden až dva konkrétní důkazy: číslo, recenze, ukázka.', 'Co má udělat teď: rezervovat, napsat, koupit.'])}
<h2>Čemu se vyhnout</h2>
{ul(['Obecné fráze jako „kvalita a profesionalita“. Nic neříkají.', 'Víc nabídek v jedné reklamě. Jedna reklama, jedna zpráva.', 'Slibů, které Meta nepustí: zaručené výsledky, hubnutí, zbohatnutí.', 'Psaní velkými písmeny a řad emoji.'])}
<p>Text a video spolu musí říkat totéž. Když video ukazuje vánoční voucher, text nemá mluvit o firemních akcích.</p>''',
      [('Jak dlouhý má být text reklamy?', 'U jednoduchých nabídek jedna dvě věty, u dražších služeb klidně víc, pokud každá věta přináší konkrétní informaci.'),
       ('Mám psát emoji?', 'Jedno dvě pro přehlednost nevadí. Řada emoji působí lacině.')],
      ['vouchery', 'tasker-auto'], '2027-01-05', label='Jak napsat text k reklamě')

obor(C, 'reklamni-videa-pro-realitni-maklere', 'Reklamní videa pro realitní makléře: co natočit | Reklo',
     'Jak natočit video reklamu pro realitního makléře, která přinese prodávající i kupující. Co natočit telefonem a na co reklamu pustit.',
     'Reklamní videa pro realitní makléře',
     'Makléři se většinou snaží prodat nemovitost. Reklama, která přinese nové zakázky, ale musí prodat vás: že s vámi bude prodej rychlejší, klidnější a za lepší cenu.',
     ['Prodávající si makléře vybírá podle důvěry. Video, kde mluvíte o konkrétním prodeji, co jste udělali a jak dlouho to trvalo, buduje důvěru víc než fotka v obleku a logo kanceláře.', 'Kupující zase chtějí vidět nemovitost tak, jak ji uvidí naživo: příchod, světlo, výhled. Ne širokoúhlé fotky, ve kterých je pokoj dvakrát větší.'],
     ['<b>Sebe u prodané nemovitosti</b> a jednu větu, jak prodej proběhl.', '<b>Prohlídku na jeden záběr</b>: od dveří přes obývák k oknu.', '<b>Detail, kvůli kterému se byt prodá</b>: výhled, terasa, kuchyň.', '<b>Klienta, který byt prodal nebo koupil</b>, se souhlasem.', '<b>Čtvrť</b>: kavárna na rohu, park, zastávka.'],
     ['<b>Hledáte kupce? Zdarma odhad ceny</b> s cílením na vaši lokalitu.', '<b>Konkrétní nemovitost</b> pro kupující.', '<b>Prodáno za X dní</b> jako důkaz pro další prodávající.', '<b>Pronájmy</b> pro majitele, kteří nechtějí řešit nájemníky.'],
     [('Kolik stojí video pro makléře?', 'S kameramanem tisíce korun za nemovitost. ' + P), ('Mám natáčet i byty, které nejsou moje?', 'Jen se souhlasem majitele a bez osobních věcí v záběru.')],
     ['tasker-auto', 'nabor'], '2027-01-19', label='Realitní makléři')

guide(C, 'jak-zacit-reklamni-video', 'Jak začít reklamní video: háček v první vteřině | Reklo',
      'Jak začít reklamní video, aby ho lidé neodscrollovali. Co funguje v první vteřině podle dat z kampaní za 300 milionů korun a co nefunguje.',
      'Jak začít reklamní video',
      'O tom, jestli člověk reklamu uvidí, rozhoduje první vteřina. V našich datech se ukázalo, že nejlíp nefungují hlasité začátky, ale klidné. Tady je proč a jak na to.',
      f'''<h2>Co v první vteřině nefungovalo</h2>
{ul(['Logo a název firmy.', 'Hlasitá hudba nebo zvukový efekt.', 'Obličej, který hned začne mluvit.', 'Velký nápis přes celou obrazovku.'])}
<h2>Co fungovalo</h2>
<p>Detail v pohybu: ruce, které něco dělají, produkt, který se otevírá, jídlo, které se servíruje. Potichu nebo jen s jemným zvukem prostředí. Člověk přijde do záběru až ve druhé vteřině a řekne větu, která pojmenuje situaci diváka.</p>
<h2>Pět začátků, které můžete natočit hned</h2>
{ol(['Ruce při práci zblízka.', 'Otevření dveří, krabice nebo lednice.', 'Nalévání, krájení, rozbalování.', 'Pohled z okna nebo na místo, kde se něco stane.', 'Výsledek před tím, než se ukáže, jak vznikl.'])}''',
      [('Musí být v první vteřině text?', 'Ne. Krátký titulek pomáhá, ale velký nápis v našich datech zdražoval nákup.')],
      ['tasker-detaily', 'vouchery'], '2027-02-02', label='Jak začít reklamní video')

obor(C, 'reklamni-videa-pro-zubare-a-kliniky', 'Reklamní videa pro zubaře a soukromé kliniky | Reklo',
     'Jak natočit reklamu pro zubní ordinaci nebo soukromou kliniku, která přivede nové pacienty a neporuší pravidla reklamy na zdraví.',
     'Reklamní videa pro zubaře a kliniky',
     'Pacient si lékaře nevybírá podle vybavení ordinace, ale podle toho, jestli se nebude bát. Video s lékařem, který mluví klidně a lidsky, ten strach bere líp než jakýkoli slogan.',
     ['Nejsilnější reklamy na zdravotní služby ukazují člověka, ne techniku: lékaře nebo sestru, kteří jednou dvěma větami vysvětlí, co pacienta čeká. Klid a srozumitelnost prodávají.', 'U zdravotních služeb platí přísnější pravidla Mety: žádné sliby výsledků, žádné záběry před a po u zákroků, které pravidla zakazují, a nic, co by tlačilo na nejistotu o vzhledu.'],
     ['<b>Lékaře, jak vysvětluje jednu běžnou věc</b>, třeba jak probíhá dentální hygiena.', '<b>Příchod do ordinace</b> a recepci.', '<b>Klidné detaily</b>: světlo, čisté nástroje, úsměv sestry.', '<b>Pacienta po ošetření</b>, jen se souhlasem a bez zdravotních detailů.'],
     ['<b>Dentální hygiena</b> pro nové pacienty v okolí.', '<b>Volné termíny</b> tento měsíc.', '<b>Bělení nebo estetické ošetření</b>, opatrně podle pravidel.', '<b>Prevence pro děti</b>.'],
     [('Smím ukázat záběry před a po?', 'U některých zákroků Meta reklamy s před a po omezuje. Bezpečnější je mluvící lékař a popis postupu.'), ('Kolik stojí video pro kliniku?', P)],
     ['tasker-recenze', 'vouchery'], '2027-02-16', label='Zubaři a kliniky')

guide(C, 'titulky-do-videa', 'Titulky do videa: jak je přidat a proč prodávají | Reklo',
      'Jak přidat titulky do videa pro Instagram, Facebook a TikTok, jak velké mají být, kde je umístit a proč reklamy s titulky prodávají víc.',
      'Titulky do videa',
      'Velká část lidí kouká na videa v telefonu bez zvuku. Bez titulků nepochopí, co říkáte, a odscrollují. Titulky jsou proto u reklamy povinnost, ne ozdoba.',
      f'''<h2>Jak titulky psát</h2>
{ul(['Krátké, dva až čtyři slova najednou.', 'Dole nebo ve spodní třetině, ne přes obličej.', 'Velké a čitelné i na malém telefonu, kontrastní barva nebo stín.', 'Přesně podle toho, co člověk říká. Žádné jiné věty než ve zvuku.'])}
<h2>Rozdíl mezi titulky a textem v obraze</h2>
<p>Titulky přepisují řeč. Text v obraze je nápis navíc, třeba cena nebo slogan. V našich datech titulky pomáhaly, ale velké texty přes půl obrazovky, které visely dlouho, nákup prodražovaly.</p>
<h2>Jak je přidat</h2>
<p>Instagram, TikTok i CapCut umí automatické titulky. Vždy je ale zkontrolujte, hlavně jména a čísla. Reklo titulky přidává samo, podle toho, co ve videu zazní, a umisťuje je tak, aby nepřekrývaly obličej ani tlačítka aplikace.</p>''',
      [('Jak velké mají titulky být?', 'Tak, aby se daly přečíst na telefonu na délku paže. Raději větší a kratší.')],
      ['magu-julie', 'tasker-auto'], '2027-03-02', label='Titulky do videa')

obor(C, 'reklamni-videa-pro-stavebni-firmy', 'Reklamní videa pro stavební firmy a rekonstrukce | Reklo',
     'Jak natočit video reklamu pro stavební firmu nebo rekonstrukce, která přinese poptávky. Co natočit na stavbě a jak ukázat výsledek.',
     'Reklamní videa pro stavební firmy',
     'Rekonstrukce je pro zákazníka velké rozhodnutí a velký strach: z ceny, z termínu, z nepořádku. Video ze skutečné stavby s člověkem, který ví, co dělá, ten strach zmenšuje.',
     ['Nejvíc poptávek nosí proměna před a po a k tomu jedna věta majitele nebo stavbyvedoucího, co bylo nejtěžší a jak to vyřešili. Ukazuje to, že firma umí a nebojí se mluvit.', 'Zákazníci si všímají detailů: čistá stavba, zakryté podlahy, nářadí v pořádku. To je pro ně znamení, že u nich doma to bude stejné.'],
     ['<b>Stav před, během a po</b>, vždy ze stejného místa.', '<b>Stavbyvedoucího</b>, jak jednou větou řekne, co se tu dělalo.', '<b>Detaily řemesla</b>: spáry, rohy, napojení.', '<b>Předání klientovi</b> a jeho reakci, se souhlasem.', '<b>Úklid po práci</b>. Málokdo ho ukazuje, a proto funguje.'],
     ['<b>Rekonstrukce koupelen a kuchyní</b> v okolí.', '<b>Volné kapacity</b> na jaro.', '<b>Reference</b> jako krátká videa s klienty.', '<b>Nábor řemeslníků</b>.'],
     [('Kolik stojí video pro stavební firmu?', P), ('Jak natočit před a po?', 'Telefon dejte na stejné místo a do stejné výšky. Nejlíp si místo označte.')],
     ['tasker-recenze', 'tasker-detaily'], '2027-03-16', label='Stavební firmy')

guide(C, 'jak-natocit-recenzi-zakaznika', 'Jak natočit video recenzi zákazníka | Reklo',
      'Jak natočit video recenzi spokojeného zákazníka telefonem: na co se ptát, jak ho natočit a jak z recenze udělat reklamu.',
      'Jak natočit video recenzi zákazníka',
      'Jedna věta spokojeného zákazníka má v reklamě větší váhu než deset vašich. Tasker má mezi nejlepšími reklamami právě recenzi zákaznice. Tady je, jak ji natočit.',
      f'''<h2>Na co se zeptat</h2>
{ol(['Co vás trápilo předtím?', 'Proč jste si vybrali nás?', 'Co se změnilo?', 'Komu byste nás doporučili?'])}
<p>Neříkejte zákazníkovi, co má říct. Nechte ho mluvit vlastními slovy a vyberte nejlepší větu.</p>
<h2>Jak natáčet</h2>
{ul(['Na výšku, telefon ve výšce očí.', 'Zákazník čelem k oknu.', 'Ticho kolem, telefon blízko.', 'Natočte i pár záběrů toho, o čem mluví: výsledek práce, produkt.'])}
<h2>Jak z recenze udělat reklamu</h2>
<p>Začněte detailem výsledku, pak zákazník řekne svou nejsilnější větu, pak ukázka a na konci jedna výzva. Celé to vejde do patnácti až dvaceti vteřin.</p>
<p>Vždy si nechte od zákazníka souhlas s použitím v reklamě, klidně zprávou.</p>''',
      [('Musí zákazník mluvit do kamery?', 'Nejsilnější je to, ale funguje i hlas a záběry výsledku.')],
      ['tasker-recenze', 'magu-nikola'], '2027-04-06', label='Video recenze zákazníka')

obor(C, 'reklamni-videa-pro-autobazary', 'Reklamní videa pro autobazary a prodejce aut | Reklo',
     'Jak natočit reklamu pro autobazar nebo prodejce aut, která přivede zájemce. Co natočit na každém autě a jak vybudovat důvěru.',
     'Reklamní videa pro autobazary',
     'Kupující ojetiny se nejvíc bojí, že ho někdo napálí. Video, kde prodejce ukáže auto poctivě i s chybami, prodává víc než nablýskané fotky.',
     ['Důvěru buduje upřímnost: prodejce, který ukáže škrábanec a řekne, co auto potřebuje, působí víc jako člověk, kterému se dá věřit. Krátká prohlídka s komentářem nahradí první telefonát.', 'Detail interiéru a nastartování motoru jsou dva záběry, na které se kupující dívají nejvíc.'],
     ['<b>Obchůzku kolem auta</b> s komentářem.', '<b>Nastartování a zvuk motoru</b>.', '<b>Interiér</b>: sedačky, volant, displej, kufr.', '<b>Upřímný detail</b>: škrábanec, opotřebení.', '<b>Předání klíčů</b> spokojenému kupci.'],
     ['<b>Konkrétní auto</b> s cílením na okolí.', '<b>Výkup aut</b> pro prodávající.', '<b>Financování a záruka</b>.', '<b>Novinky na place</b> každý týden.'],
     [('Kolik stojí video pro autobazar?', P), ('Mám točit každé auto zvlášť?', 'Ideálně ano, stačí minuta na auto telefonem.')],
     ['tasker-auto', 'nabor'], '2027-04-20', label='Autobazary')

guide(C, 'reklama-pro-male-firmy', 'Reklama na Facebooku pro malé firmy s malým rozpočtem | Reklo',
      'Jak dělat reklamu na Facebooku a Instagramu jako malá firma s malým rozpočtem: kolik dát, na co se zaměřit a čemu se vyhnout.',
      'Reklama pro malé firmy s malým rozpočtem',
      'S malým rozpočtem nemůžete testovat naslepo. Každá koruna musí jít do reklamy, která má šanci prodat. Tady je, jak na to.',
      f'''<h2>Pravidla pro malý rozpočet</h2>
{ol(['Jedna kampaň, jeden cíl. Rezervace, nebo nákupy, ne obojí.', 'Cílení na okolí, kde zákazníci opravdu jsou.', 'Tři až pět různých videí, ne jedno.', 'Po několika dnech nechte běžet jen to nejlevnější na výsledek.', 'Neměňte reklamu každý den.'])}
<h2>Kde ušetřit</h2>
<p>Nejvíc peněz malé firmy prodělají na videích, která nefungují. Natočte je telefonem, nechte je ohodnotit a pusťte jen ta nejsilnější. Ušetříte za střihače i za testování.</p>
<h2>Kolik dát</h2>
<p>Na první test místní firmy stačí pár set korun denně na týden. Pak počítejte cenu za zákazníka a porovnejte ji s tím, kolik na jednom zákazníkovi vyděláte.</p>''',
      [('Vyplatí se reklama s rozpočtem pár tisíc měsíčně?', 'Ano, pokud cílíte na okolí a máte video, které lidi zastaví.')],
      ['tasker-auto', 'vouchery'], '2027-05-04', label='Reklama pro malé firmy')

obor(C, 'reklamni-videa-pro-kvetinarstvi', 'Reklamní videa pro květinářství | Reklo',
     'Jak natočit reklamu pro květinářství, která prodá kytice na svátky i každý den. Co natočit v obchodě telefonem.',
     'Reklamní videa pro květinářství',
     'Květiny jsou jedna z nejvděčnějších věcí na video. Přesto většina květinářství ukazuje jen fotky hotových kytic. Video, jak kytice vzniká, prodává mnohem víc.',
     ['Lidé kupují květiny jako dárek a chtějí vědět, že udělají radost. Video s květinářkou, která váže kytici a řekne, pro koho je, odpovídá přesně na tohle.', 'Svátky jako Valentýn, Den matek a Vánoce jsou špičky. Reklamu připravte dva týdny předem.'],
     ['<b>Vázání kytice</b> zblízka, od prvního stonku po mašli.', '<b>Květinářku</b> a jednu větu, pro koho kytice je.', '<b>Předání</b> zákazníkovi nebo doručení.', '<b>Obchod plný květin</b> ráno.'],
     ['<b>Valentýn a Den matek</b> s objednávkou předem.', '<b>Rozvoz kytic</b> po městě.', '<b>Svatební květiny</b>.', '<b>Předplatné květin</b> pro firmy.'],
     [('Kdy pustit reklamu na Den matek?', 'Zhruba dva týdny předem, aby lidé stihli objednat.')],
     ['vouchery', 'magu-tereza'], '2027-05-18', label='Květinářství')

guide(C, 'ugc-video', 'UGC video: co to je a jak ho natočit pro firmu | Reklo',
      'Co je UGC video, proč v reklamách funguje a jak ho natočit pro svou firmu bez influencerů a velkého rozpočtu.',
      'UGC video pro firmy',
      'UGC znamená obsah od uživatelů: video, které vypadá, jako by ho natočil obyčejný zákazník, ne firma. V reklamách funguje, protože nepůsobí jako reklama.',
      f'''<h2>Proč UGC funguje</h2>
<p>Lidé věří lidem víc než značkám. Video natočené telefonem, kde někdo přirozeně mluví o produktu, vypadá jako doporučení od známého. V našich datech přesně tyhle prvky prodávaly nejvíc: živě mluvící člověk, skutečné prostředí, žádná studiová produkce.</p>
<h2>Kde UGC vzít</h2>
{ul(['Od spokojených zákazníků, se souhlasem.', 'Od zaměstnanců, kteří produkt znají nejlíp.', 'Od majitele. Klidně vás.', 'Od tvůrců, kteří UGC točí za poplatek.'])}
<h2>Jak natočit UGC sám</h2>
{ol(['Telefon na výšku, přední kamera.', 'Situace, kterou divák zná.', 'Produkt v ruce a při použití.', 'Jedna věta, proč ho máte rádi.', 'Bez scénáře nazpaměť, mluvte vlastními slovy.'])}''',
      [('Potřebuju influencera?', 'Ne. Obyčejný člověk, který mluví přirozeně, v našich datech fungoval nejlíp.')],
      ['magu-julie', 'tasker-auto'], '2027-06-01', label='UGC video')

obor(C, 'reklamni-videa-pro-jazykove-skoly', 'Reklamní videa pro jazykové školy a kurzy | Reklo',
     'Jak natočit reklamu pro jazykovou školu nebo kurzy, která naplní lekce. Co natočit telefonem a kdy reklamu pustit.',
     'Reklamní videa pro jazykové školy a kurzy',
     'Člověk, který se rozhoduje začít s kurzem, chce vědět dvě věci: jestli to zvládne a jestli lektor bude fajn. Video z hodiny odpoví na obě.',
     ['Lektor, který mluví přirozeně a s humorem, je pro kurz nejlepší reklama. Krátká ukázka z hodiny ukáže atmosféru líp než jakýkoli popis.', 'Lidé začínají v září a v lednu. Reklamy připravte předem.'],
     ['<b>Lektora</b> a jeho tip na jednu věc v jazyce.', '<b>Kousek hodiny</b>: smích, konverzace.', '<b>Studenta</b>, jak řekne, co se naučil, se souhlasem.', '<b>Učebnu</b> nebo online lekci.'],
     ['<b>Kurzy od září a ledna</b>.', '<b>Ukázková hodina zdarma</b>.', '<b>Firemní výuka</b>.', '<b>Příprava na zkoušky</b>.'],
     [('Kdy pustit reklamu na kurzy?', 'Dva až tři týdny před začátkem semestru.')],
     ['tasker-auto', 'nabor'], '2027-06-15', label='Jazykové školy')

guide(C, 'jak-poznat-ze-reklama-funguje', 'Jak poznat, že reklama na Facebooku funguje | Reklo',
      'Která čísla ve Správci reklam sledovat, aby bylo jasné, jestli reklama na Facebooku a Instagramu funguje. Cena za výsledek, CTR, frekvence.',
      'Jak poznat, že reklama funguje',
      'Správce reklam ukazuje desítky čísel. Pro malou firmu jsou důležitá čtyři. Tady je, která a co s nimi dělat.',
      f'''<h2>Čtyři čísla</h2>
{ol(['<b>Cena za výsledek.</b> Kolik stojí jedna poptávka, rezervace nebo nákup. To hlavní.', '<b>Míra prokliku (CTR).</b> Kolik lidí kliklo. Nízké číslo většinou znamená slabý začátek videa.', '<b>Udržení prvních tří vteřin.</b> Jestli video lidi vůbec zastaví.', '<b>Frekvence.</b> Kolikrát reklamu viděl jeden člověk.'])}
<h2>Co dělat, když</h2>
{ul(['<b>Cena za výsledek je vysoká, CTR nízké:</b> vyměňte začátek videa.', '<b>CTR je dobré, ale nikdo nekoupí:</b> problém je na webu nebo v nabídce.', '<b>Frekvence roste a cena s ní:</b> lidi video už znají, potřebujete nové.', '<b>Všechno je dobře:</b> přidejte rozpočet postupně, ne skokem.'])}
<p>Po spuštění dejte reklamě pár dní a neměňte ji. Meta se mezitím učí, komu ji ukazovat.</p>''',
      [('Za jak dlouho poznám, že reklama funguje?', 'Většinou po několika dnech a desítkách výsledků. Dřív to bývá náhoda.')],
      ['magu-tereza', 'tasker-detaily'], '2027-07-06', label='Jak poznat, že reklama funguje')

obor(C, 'reklamni-videa-pro-vinarstvi', 'Reklamní videa pro vinařství a vinotéky | Reklo',
     'Jak natočit reklamu pro vinařství nebo vinotéku, která prodá víno, degustace i návštěvy sklepa. Co natočit telefonem.',
     'Reklamní videa pro vinařství',
     'Víno se prodává příběhem: vinicí, sklepem a člověkem, který ho dělá. Video, kde vinař sám nalévá a řekne dvě věty o víně, prodává víc než fotka láhve.',
     ['Lidé kupují od vinařství zážitek a vztah. Vinař, který mluví přirozeně, je nejsilnější prvek reklamy.', 'Sezóna jsou vinobraní, degustace a Vánoce, kdy se víno kupuje jako dárek.'],
     ['<b>Nalévání do sklenice</b> zblízka.', '<b>Vinaře ve sklepě</b> a jednu větu o víně.', '<b>Vinici</b> v teplém světle.', '<b>Hosty na degustaci</b>.'],
     ['<b>Degustace a prohlídky sklepa</b>.', '<b>Vánoční dárkové balíčky</b>.', '<b>E-shop a rozvoz</b>.', '<b>Firemní akce</b> ve vinařství.'],
     [('Smím dělat reklamu na alkohol na Facebooku?', 'Ano, ale s omezeními podle země a věku publika. Meta vyžaduje cílení na dospělé.')],
     ['vecirek', 'restaurace'], '2027-07-20', label='Vinařství')

guide(C, 'meta-pixel', 'Meta Pixel: jak ho nastavit a proč ho potřebujete | Reklo',
      'Co je Meta Pixel, proč bez něj reklama na Facebooku neprodává, jak ho nainstalovat na web a co je Conversions API.',
      'Meta Pixel: jak ho nastavit',
      'Bez měření nevíte, která reklama prodává, a Meta neví, komu ji ukazovat. Meta Pixel je kousek kódu na vašem webu, který to vyřeší.',
      f'''<h2>Co Pixel dělá</h2>
<p>Zaznamená, když člověk z reklamy na webu udělá něco důležitého: koupí, vyplní formulář, rezervuje. Meta se z toho učí, jací lidé kupují, a ukazuje reklamu dalším podobným.</p>
<h2>Jak ho nainstalovat</h2>
{ol(['V Meta Business Suite otevřete Events Manager.', 'Zvolte Připojit zdroje dat a Web.', 'Pojmenujte Pixel a zadejte adresu webu.', 'Pokud máte Shopify, Shoptet, WordPress nebo Wix, použijte jejich napojení. Jinak vložte kód do hlavičky webu.', 'Nastavte události: nákup, lead, rezervace.', 'Ověřte to nástrojem Test Events.'])}
<h2>Conversions API</h2>
<p>Část prohlížečů blokuje měření. Conversions API posílá události přímo ze serveru, takže je údajů víc. Většina e-shopových platforem ho má jako doplněk.</p>
<p>Nezapomeňte na cookie lištu: měření se smí spustit až po souhlasu návštěvníka.</p>''',
      [('Potřebuju Pixel, když dělám reklamu jen na zprávy?', 'Ne nutně. U reklam na zprávy a formuláře přímo na Facebooku měří Meta výsledky sama.')],
      ['magu-julie'], '2027-08-03', label='Meta Pixel', rules=False)

obor(C, 'reklamni-videa-pro-psi-salony-a-veterinare', 'Reklamní videa pro psí salony a veterináře | Reklo',
     'Jak natočit reklamu pro psí salon, veterinu nebo služby pro mazlíčky, která přivede nové klienty. Co natočit telefonem.',
     'Reklamní videa pro psí salony a veterináře',
     'Mazlíčci jsou na sociálních sítích to nejsledovanější. Proměna psa po stříhání nebo klidný veterinář s vystrašeným štěnětem prodá vaši službu sama.',
     ['Majitelé chtějí vidět, že se jejich zvíře bude cítit dobře. Klid, něžné ruce a spokojený pes jsou důkaz.', 'Proměna před a po u střihu je jeden z nejvděčnějších formátů vůbec.'],
     ['<b>Psa před a po</b> stříhání.', '<b>Ruce při práci</b> zblízka.', '<b>Majitele při vyzvednutí</b> a jeho reakci.', '<b>Veterináře</b>, jak vysvětluje jednu běžnou věc.'],
     ['<b>Volné termíny</b> na stříhání.', '<b>Očkování a preventivní prohlídky</b>.', '<b>Hlídání a venčení</b>.', '<b>Dárkové poukazy</b>.'],
     [('Kolik stojí video pro psí salon?', P)],
     ['tasker-recenze', 'tasker-detaily'], '2027-08-17', label='Psí salony a veterináři')

guide(C, 'ab-testovani-reklam', 'A/B testování reklam na Facebooku: jak na to | Reklo',
      'Jak testovat reklamy na Facebooku a Instagramu, aby bylo jasné, které video prodává. Kolik verzí, jak dlouho a co měnit.',
      'A/B testování reklam',
      'Nikdo neví předem, která reklama vyhraje. Ani agentura. Proto se vyplatí pustit několik verzí vedle sebe a nechat rozhodnout data.',
      f'''<h2>Co testovat</h2>
{ol(['Začátek videa. Má největší vliv.', 'Úhel nabídky: problém, radost, příležitost.', 'Člověka v záběru.', 'Text a tlačítko až nakonec.'])}
<h2>Jak test nastavit</h2>
{ul(['Tři až pět videí v jedné sadě reklam.', 'Stejné cílení a rozpočet pro všechny.', 'Měňte vždy jen jednu věc najednou.', 'Nechte test běžet aspoň několik dní.'])}
<h2>Jak vyhodnotit</h2>
<p>Rozhoduje cena za výsledek, ne lajky. Vítěze nechte běžet a do dalšího kola přidejte nové verze s jiným začátkem.</p>
<p>Reklo vám z jednoho natáčení udělá několik verzí naráz a každou ohodnotí předem, takže do testu jdou jen ty nejsilnější.</p>''',
      [('Kolik verzí testovat?', 'Tři až pět. Víc rozpočet rozdrobí.')],
      ['vecirek', 'restaurace', 'novorocni'], '2027-09-07', label='A/B testování reklam')

obor(C, 'reklamni-videa-pro-jogu-a-pilates', 'Reklamní videa pro jógová a pilates studia | Reklo',
     'Jak natočit reklamu pro jógové nebo pilates studio, která přivede nové klienty na první lekci. Co natočit telefonem.',
     'Reklamní videa pro jógu a pilates',
     'Nový klient se bojí, že nebude stačit ostatním. Reklama, která ukáže klidnou lekci, příjemnou lektorku a normální lidi, ten strach rozpustí.',
     ['Atmosféra prodává: světlo, klid, hlas lektorky. Krátký úryvek z lekce funguje líp než ukázka náročné pozice.', 'Září a leden jsou měsíce, kdy lidé začínají. Připravte reklamy dopředu.'],
     ['<b>Úryvek z lekce</b> v měkkém světle.', '<b>Lektorku</b> a jednu větu pro začátečníky.', '<b>Studio</b> před lekcí.', '<b>Klientku po lekci</b>, se souhlasem.'],
     ['<b>První lekce zdarma nebo za symbolickou cenu</b>.', '<b>Kurzy pro začátečníky</b>.', '<b>Permanentky</b>.', '<b>Firemní jóga</b>.'],
     [('Mám ukazovat náročné pozice?', 'Spíš ne. Začátečníky odrazují.')],
     ['vouchery', 'tasker-auto'], '2027-09-21', label='Jóga a pilates')

guide(C, 'vanocni-reklama-na-facebooku', 'Vánoční reklama na Facebooku a Instagramu: kdy a jak | Reklo',
      'Jak připravit vánoční reklamu na Facebooku a Instagramu pro malou firmu: kdy začít, co natočit a jak prodat dárky a vouchery.',
      'Vánoční reklama na Facebooku',
      'Před Vánoci inzerují všichni a reklama zdražuje. Vyhraje ten, kdo začne dřív a má video, které lidi zastaví. Ve Vista Resortu patří vánoční vouchery k nejsilnějším kampaním roku.',
      f'''<h2>Kdy začít</h2>
{ul(['Natáčet v říjnu, dokud je klid.', 'Spustit první reklamy v polovině listopadu.', 'Nejvíc dárků se kupuje v prvních dvou prosincových týdnech.', 'Vouchery prodávejte až do Štědrého dne, dají se poslat e-mailem.'])}
<h2>Co prodává</h2>
<p>Situace, ne sleva. „Znáte někoho, kdo má čas na všechny, jen ne na sebe?“ prodávalo vouchery víc než procenta. Dárek je o člověku, kterému ho dáváte.</p>
<h2>Co natočit</h2>
{ul(['Balení dárku nebo předání voucheru.', 'Zážitek, který dárek přinese.', 'Člověka, který řekne, komu by dárek dal.', 'Teplé světlo, žádné studiové pozadí.'])}''',
      [('Vyplatí se vánoční reklama, když je dražší?', 'Ano, pokud prodáváte dárky. Lidé v prosinci kupují víc a rychleji.')],
      ['vouchery', 'magu-tereza'], '2027-10-05', label='Vánoční reklama')

obor(C, 'reklamni-videa-pro-kavarny', 'Reklamní videa pro kavárny | Reklo',
     'Jak natočit reklamu pro kavárnu, která přivede nové hosty a stálé zákazníky. Co natočit telefonem za baristickým pultem.',
     'Reklamní videa pro kavárny',
     'Kavárna se prodává atmosférou a lidmi. Barista, který zná jména hostů, je lepší reklama než fotka latte art.',
     ['Krátká videa z přípravy kávy patří k nejsledovanějším na Instagramu. V reklamě k nim stačí přidat člověka a jednu větu.', 'Stálí hosté jsou základ kavárny. Reklama na okolí v okruhu pár set metrů přivede lidi, kteří se budou vracet.'],
     ['<b>Přípravu kávy</b> zblízka: mletí, espresso, mléko.', '<b>Baristu</b> a jednu větu o kávě dne.', '<b>Hosty</b> u stolů, se souhlasem.', '<b>Zákusky</b> v teplém světle.'],
     ['<b>Snídaně</b> pro okolí.', '<b>Nová káva nebo sezónní nápoj</b>.', '<b>Práce z kavárny</b>, Wi-Fi a zásuvky.', '<b>Akce a večery</b>.'],
     [('Kolik stojí video pro kavárnu?', P)],
     ['restaurace', 'magu-nikola'], '2027-10-19', label='Kavárny')

guide(C, 'proc-reklama-na-facebooku-nefunguje', 'Proč reklama na Facebooku nefunguje: 7 nejčastějších důvodů | Reklo',
      'Proč vaše reklama na Facebooku nebo Instagramu nefunguje. Sedm nejčastějších důvodů u malých firem a co s nimi dělat.',
      'Proč reklama na Facebooku nefunguje',
      'Většina malých firem, které řeknou, že reklama nefunguje, má stejné chyby. Tady je sedm nejčastějších.',
      f'''{ol(['<b>Jedno video, které běží měsíc.</b> Lidi ho okoukají a cena roste.', '<b>Špatný cíl kampaně.</b> Interakce místo prodejů.', '<b>Video, které vypadá jako reklama.</b> Logo, hudba, slogan.', '<b>Nabídka hned na začátku.</b> Lidé ještě nevědí, proč by ji měli chtít.', '<b>Žádné měření.</b> Bez Pixelu nevíte, co prodává.', '<b>Příliš úzké publikum.</b> Algoritmus nemá komu reklamu ukázat.', '<b>Změny každý den.</b> Meta se nestihne nic naučit.'])}
<p>Většinu z toho vyřeší lepší video a víc verzí najednou. Video, které už máte, si můžete nechat zdarma ohodnotit.</p>''',
      [('Je chyba v rozpočtu?', 'Málokdy. Častěji ve videu a v nastavení cíle.')],
      ['tasker-auto', 'vouchery'], '2027-11-02', label='Proč reklama nefunguje')

obor(C, 'reklamni-videa-pro-svatebni-sluzby', 'Reklamní videa pro svatební služby | Reklo',
     'Jak natočit reklamu pro svatební místo, fotografa, dekoraci nebo catering, která přivede poptávky na příští sezónu.',
     'Reklamní videa pro svatební služby',
     'Páry plánují svatbu rok dopředu a vybírají podle emocí. Video ze skutečné svatby prodá místo nebo službu víc než katalog.',
     ['Nejsilnější reklamy ukazují emoci a místo: příchod nevěsty, první tanec, stůl při západu slunce. K tomu jedna věta od páru nebo koordinátorky.', 'Poptávky na další sezónu chodí hlavně od ledna do března.'],
     ['<b>Místo</b> při přípravě a během svatby.', '<b>Detaily</b>: stoly, květiny, dort.', '<b>Pár</b>, jak řekne, proč si vybral vás, se souhlasem.', '<b>Koordinátorku</b> a jednu větu o tom, co pro pár zařídí.'],
     ['<b>Volné termíny na příští rok</b>.', '<b>Prohlídky místa</b>.', '<b>Malé svatby</b>.', '<b>Svatební veletrhy</b>.'],
     [('Kdy pustit reklamu na svatby?', 'Hlavně od ledna do března, kdy páry vybírají.')],
     ['vecirek', 'restaurace'], '2027-11-16', label='Svatební služby')

guide(C, 'reels-nebo-tiktok', 'Reels, nebo TikTok: kam s videem pro firmu | Reklo',
      'Instagram Reels, nebo TikTok? Kde má malá firma víc šancí, jak se liší publikum a reklama a jestli jde použít stejné video.',
      'Reels, nebo TikTok?',
      'Obě platformy chtějí krátká svislá videa. Publikum, styl i reklama se ale liší. Tady je, kde začít.',
      f'''<h2>Kde je vaše publikum</h2>
{ul(['<b>Instagram a Facebook</b>: širší věkové spektrum, místní služby, restaurace, salony, hotely.', '<b>TikTok</b>: mladší publikum, produkty na rychlý nákup, výrazné proměny.'])}
<h2>Jde použít stejné video?</h2>
<p>Většinou ano. Video z telefonu s člověkem, který mluví přirozeně, funguje na obou. Na TikToku je víc slyšet zvuk, na Instagramu se víc kouká bez zvuku, takže titulky jsou nutnost.</p>
<h2>Reklama</h2>
<p>Pro většinu místních firem je jednodušší začít reklamou na Metě: jedna reklama běží na Facebooku i Instagramu. TikTok má vyšší minimální rozpočet a hodí se, když už víte, které video prodává.</p>''',
      [('Mám být na obou?', 'Organicky ano, stejná videa. Reklamu začněte na jedné platformě.')],
      ['tasker-detaily', 'magu-nikola'], '2027-12-07', label='Reels, nebo TikTok')

obor(C, 'reklamni-videa-pro-pekare-na-farmarske-trhy', 'Reklamní videa pro farmářské a lokální výrobce | Reklo',
     'Jak natočit reklamu pro farmu, lokálního výrobce nebo stánek na trzích, která přivede zákazníky do obchodu i na e-shop.',
     'Reklamní videa pro lokální výrobce',
     'Lidé kupují od lokálních výrobců kvůli příběhu a důvěře. Video, kde farmář ukáže, odkud jídlo pochází, prodá víc než cenovka.',
     ['Původ a ruce, které jídlo dělají, jsou nejsilnější argument. Krátký záběr z farmy nebo dílny a jedna věta výrobce stačí.', 'Pravidelní zákazníci jsou základ, proto reklama na okolí a připomínky před trhy.'],
     ['<b>Výrobu</b> zblízka: sýr, chleba, med, zelenina.', '<b>Výrobce</b> a jednu větu o tom, co dělá jinak.', '<b>Stánek na trzích</b> plný lidí.', '<b>Balení a rozvoz</b>.'],
     ['<b>Kde nás najdete tento týden</b>.', '<b>Bedýnky a předplatné</b>.', '<b>E-shop a rozvoz</b>.', '<b>Sezónní novinky</b>.'],
     [('Kolik stojí video pro farmu?', P)],
     ['magu-tereza', 'tasker-detaily'], '2027-12-21', label='Lokální výrobci')
