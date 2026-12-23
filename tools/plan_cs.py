"""Czech pages scheduled for 2027. Each appears on its publish date (daily GitHub job)."""
from pages import ul, ol
from plan_helpers import obor, guide

P = 'Plány začínají na 1 990 Kč měsíčně a první video je zdarma, bez karty.'
C = 'cs'

obor(C, 'reklamni-videa-pro-realitni-maklere', 'Reklamní videa pro realitní makléře: co natočit | Reklo',
     'Jak natočit video reklamu pro realitního makléře, která přinese prodávající i kupující. Co natočit telefonem a na co reklamu pustit.',
     'Reklamní videa pro realitní makléře',
     'Makléři se většinou snaží prodat nemovitost. Reklama, která přinese nové zakázky, ale musí prodat vás: že s vámi bude prodej rychlejší, klidnější a za lepší cenu.',
     ['Prodávající si makléře vybírá podle důvěry. Video, kde mluvíte o konkrétním prodeji, co jste udělali a jak dlouho to trvalo, buduje důvěru víc než fotka v obleku a logo kanceláře.', 'Kupující zase chtějí vidět nemovitost tak, jak ji uvidí naživo: příchod, světlo, výhled. Ne širokoúhlé fotky, ve kterých je pokoj dvakrát větší.'],
     ['<b>Sebe u prodané nemovitosti</b> a jednu větu, jak prodej proběhl.', '<b>Prohlídku na jeden záběr</b>: od dveří přes obývák k oknu.', '<b>Detail, kvůli kterému se byt prodá</b>: výhled, terasa, kuchyň.', '<b>Klienta, který byt prodal nebo koupil</b>, se souhlasem.', '<b>Čtvrť</b>: kavárna na rohu, park, zastávka.'],
     ['<b>Hledáte kupce? Zdarma odhad ceny</b> s cílením na vaši lokalitu.', '<b>Konkrétní nemovitost</b> pro kupující.', '<b>Prodáno za X dní</b> jako důkaz pro další prodávající.', '<b>Pronájmy</b> pro majitele, kteří nechtějí řešit nájemníky.'],
     [('Kolik stojí video pro makléře?', 'S kameramanem tisíce korun za nemovitost. ' + P), ('Mám natáčet i byty, které nejsou moje?', 'Jen se souhlasem majitele a bez osobních věcí v záběru.')],
     ['tasker-auto', 'nabor'], '2027-01-19', label='Realitní makléři')

obor(C, 'reklamni-videa-pro-zubare-a-kliniky', 'Reklamní videa pro zubaře a soukromé kliniky | Reklo',
     'Jak natočit reklamu pro zubní ordinaci nebo soukromou kliniku, která přivede nové pacienty a neporuší pravidla reklamy na zdraví.',
     'Reklamní videa pro zubaře a kliniky',
     'Pacient si lékaře nevybírá podle vybavení ordinace, ale podle toho, jestli se nebude bát. Video s lékařem, který mluví klidně a lidsky, ten strach bere líp než jakýkoli slogan.',
     ['Nejsilnější reklamy na zdravotní služby ukazují člověka, ne techniku: lékaře nebo sestru, kteří jednou dvěma větami vysvětlí, co pacienta čeká. Klid a srozumitelnost prodávají.', 'U zdravotních služeb platí přísnější pravidla Mety: žádné sliby výsledků, žádné záběry před a po u zákroků, které pravidla zakazují, a nic, co by tlačilo na nejistotu o vzhledu.'],
     ['<b>Lékaře, jak vysvětluje jednu běžnou věc</b>, třeba jak probíhá dentální hygiena.', '<b>Příchod do ordinace</b> a recepci.', '<b>Klidné detaily</b>: světlo, čisté nástroje, úsměv sestry.', '<b>Pacienta po ošetření</b>, jen se souhlasem a bez zdravotních detailů.'],
     ['<b>Dentální hygiena</b> pro nové pacienty v okolí.', '<b>Volné termíny</b> tento měsíc.', '<b>Bělení nebo estetické ošetření</b>, opatrně podle pravidel.', '<b>Prevence pro děti</b>.'],
     [('Smím ukázat záběry před a po?', 'U některých zákroků Meta reklamy s před a po omezuje. Bezpečnější je mluvící lékař a popis postupu.'), ('Kolik stojí video pro kliniku?', P)],
     ['tasker-recenze', 'vouchery'], '2027-02-16', label='Zubaři a kliniky')

obor(C, 'reklamni-videa-pro-stavebni-firmy', 'Reklamní videa pro stavební firmy a rekonstrukce | Reklo',
     'Jak natočit video reklamu pro stavební firmu nebo rekonstrukce, která přinese poptávky. Co natočit na stavbě a jak ukázat výsledek.',
     'Reklamní videa pro stavební firmy',
     'Rekonstrukce je pro zákazníka velké rozhodnutí a velký strach: z ceny, z termínu, z nepořádku. Video ze skutečné stavby s člověkem, který ví, co dělá, ten strach zmenšuje.',
     ['Nejvíc poptávek nosí proměna před a po a k tomu jedna věta majitele nebo stavbyvedoucího, co bylo nejtěžší a jak to vyřešili. Ukazuje to, že firma umí a nebojí se mluvit.', 'Zákazníci si všímají detailů: čistá stavba, zakryté podlahy, nářadí v pořádku. To je pro ně znamení, že u nich doma to bude stejné.'],
     ['<b>Stav před, během a po</b>, vždy ze stejného místa.', '<b>Stavbyvedoucího</b>, jak jednou větou řekne, co se tu dělalo.', '<b>Detaily řemesla</b>: spáry, rohy, napojení.', '<b>Předání klientovi</b> a jeho reakci, se souhlasem.', '<b>Úklid po práci</b>. Málokdo ho ukazuje, a proto funguje.'],
     ['<b>Rekonstrukce koupelen a kuchyní</b> v okolí.', '<b>Volné kapacity</b> na jaro.', '<b>Reference</b> jako krátká videa s klienty.', '<b>Nábor řemeslníků</b>.'],
     [('Kolik stojí video pro stavební firmu?', P), ('Jak natočit před a po?', 'Telefon dejte na stejné místo a do stejné výšky. Nejlíp si místo označte.')],
     ['tasker-recenze', 'tasker-detaily'], '2027-03-16', label='Stavební firmy')

obor(C, 'reklamni-videa-pro-autobazary', 'Reklamní videa pro autobazary a prodejce aut | Reklo',
     'Jak natočit reklamu pro autobazar nebo prodejce aut, která přivede zájemce. Co natočit na každém autě a jak vybudovat důvěru.',
     'Reklamní videa pro autobazary',
     'Kupující ojetiny se nejvíc bojí, že ho někdo napálí. Video, kde prodejce ukáže auto poctivě i s chybami, prodává víc než nablýskané fotky.',
     ['Důvěru buduje upřímnost: prodejce, který ukáže škrábanec a řekne, co auto potřebuje, působí víc jako člověk, kterému se dá věřit. Krátká prohlídka s komentářem nahradí první telefonát.', 'Detail interiéru a nastartování motoru jsou dva záběry, na které se kupující dívají nejvíc.'],
     ['<b>Obchůzku kolem auta</b> s komentářem.', '<b>Nastartování a zvuk motoru</b>.', '<b>Interiér</b>: sedačky, volant, displej, kufr.', '<b>Upřímný detail</b>: škrábanec, opotřebení.', '<b>Předání klíčů</b> spokojenému kupci.'],
     ['<b>Konkrétní auto</b> s cílením na okolí.', '<b>Výkup aut</b> pro prodávající.', '<b>Financování a záruka</b>.', '<b>Novinky na place</b> každý týden.'],
     [('Kolik stojí video pro autobazar?', P), ('Mám točit každé auto zvlášť?', 'Ideálně ano, stačí minuta na auto telefonem.')],
     ['tasker-auto', 'nabor'], '2027-04-20', label='Autobazary')

obor(C, 'reklamni-videa-pro-kvetinarstvi', 'Reklamní videa pro květinářství | Reklo',
     'Jak natočit reklamu pro květinářství, která prodá kytice na svátky i každý den. Co natočit v obchodě telefonem.',
     'Reklamní videa pro květinářství',
     'Květiny jsou jedna z nejvděčnějších věcí na video. Přesto většina květinářství ukazuje jen fotky hotových kytic. Video, jak kytice vzniká, prodává mnohem víc.',
     ['Lidé kupují květiny jako dárek a chtějí vědět, že udělají radost. Video s květinářkou, která váže kytici a řekne, pro koho je, odpovídá přesně na tohle.', 'Svátky jako Valentýn, Den matek a Vánoce jsou špičky. Reklamu připravte dva týdny předem.'],
     ['<b>Vázání kytice</b> zblízka, od prvního stonku po mašli.', '<b>Květinářku</b> a jednu větu, pro koho kytice je.', '<b>Předání</b> zákazníkovi nebo doručení.', '<b>Obchod plný květin</b> ráno.'],
     ['<b>Valentýn a Den matek</b> s objednávkou předem.', '<b>Rozvoz kytic</b> po městě.', '<b>Svatební květiny</b>.', '<b>Předplatné květin</b> pro firmy.'],
     [('Kdy pustit reklamu na Den matek?', 'Zhruba dva týdny předem, aby lidé stihli objednat.')],
     ['vouchery', 'magu-tereza'], '2027-05-18', label='Květinářství')

obor(C, 'reklamni-videa-pro-jazykove-skoly', 'Reklamní videa pro jazykové školy a kurzy | Reklo',
     'Jak natočit reklamu pro jazykovou školu nebo kurzy, která naplní lekce. Co natočit telefonem a kdy reklamu pustit.',
     'Reklamní videa pro jazykové školy a kurzy',
     'Člověk, který se rozhoduje začít s kurzem, chce vědět dvě věci: jestli to zvládne a jestli lektor bude fajn. Video z hodiny odpoví na obě.',
     ['Lektor, který mluví přirozeně a s humorem, je pro kurz nejlepší reklama. Krátká ukázka z hodiny ukáže atmosféru líp než jakýkoli popis.', 'Lidé začínají v září a v lednu. Reklamy připravte předem.'],
     ['<b>Lektora</b> a jeho tip na jednu věc v jazyce.', '<b>Kousek hodiny</b>: smích, konverzace.', '<b>Studenta</b>, jak řekne, co se naučil, se souhlasem.', '<b>Učebnu</b> nebo online lekci.'],
     ['<b>Kurzy od září a ledna</b>.', '<b>Ukázková hodina zdarma</b>.', '<b>Firemní výuka</b>.', '<b>Příprava na zkoušky</b>.'],
     [('Kdy pustit reklamu na kurzy?', 'Dva až tři týdny před začátkem semestru.')],
     ['tasker-auto', 'nabor'], '2027-06-15', label='Jazykové školy')

obor(C, 'reklamni-videa-pro-vinarstvi', 'Reklamní videa pro vinařství a vinotéky | Reklo',
     'Jak natočit reklamu pro vinařství nebo vinotéku, která prodá víno, degustace i návštěvy sklepa. Co natočit telefonem.',
     'Reklamní videa pro vinařství',
     'Víno se prodává příběhem: vinicí, sklepem a člověkem, který ho dělá. Video, kde vinař sám nalévá a řekne dvě věty o víně, prodává víc než fotka láhve.',
     ['Lidé kupují od vinařství zážitek a vztah. Vinař, který mluví přirozeně, je nejsilnější prvek reklamy.', 'Sezóna jsou vinobraní, degustace a Vánoce, kdy se víno kupuje jako dárek.'],
     ['<b>Nalévání do sklenice</b> zblízka.', '<b>Vinaře ve sklepě</b> a jednu větu o víně.', '<b>Vinici</b> v teplém světle.', '<b>Hosty na degustaci</b>.'],
     ['<b>Degustace a prohlídky sklepa</b>.', '<b>Vánoční dárkové balíčky</b>.', '<b>E-shop a rozvoz</b>.', '<b>Firemní akce</b> ve vinařství.'],
     [('Smím dělat reklamu na alkohol na Facebooku?', 'Ano, ale s omezeními podle země a věku publika. Meta vyžaduje cílení na dospělé.')],
     ['vecirek', 'restaurace'], '2027-07-20', label='Vinařství')

obor(C, 'reklamni-videa-pro-psi-salony-a-veterinare', 'Reklamní videa pro psí salony a veterináře | Reklo',
     'Jak natočit reklamu pro psí salon, veterinu nebo služby pro mazlíčky, která přivede nové klienty. Co natočit telefonem.',
     'Reklamní videa pro psí salony a veterináře',
     'Mazlíčci jsou na sociálních sítích to nejsledovanější. Proměna psa po stříhání nebo klidný veterinář s vystrašeným štěnětem prodá vaši službu sama.',
     ['Majitelé chtějí vidět, že se jejich zvíře bude cítit dobře. Klid, něžné ruce a spokojený pes jsou důkaz.', 'Proměna před a po u střihu je jeden z nejvděčnějších formátů vůbec.'],
     ['<b>Psa před a po</b> stříhání.', '<b>Ruce při práci</b> zblízka.', '<b>Majitele při vyzvednutí</b> a jeho reakci.', '<b>Veterináře</b>, jak vysvětluje jednu běžnou věc.'],
     ['<b>Volné termíny</b> na stříhání.', '<b>Očkování a preventivní prohlídky</b>.', '<b>Hlídání a venčení</b>.', '<b>Dárkové poukazy</b>.'],
     [('Kolik stojí video pro psí salon?', P)],
     ['tasker-recenze', 'tasker-detaily'], '2027-08-17', label='Psí salony a veterináři')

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

obor(C, 'reklamni-videa-pro-svatebni-sluzby', 'Reklamní videa pro svatební služby | Reklo',
     'Jak natočit reklamu pro svatební místo, fotografa, dekoraci nebo catering, která přivede poptávky na příští sezónu.',
     'Reklamní videa pro svatební služby',
     'Páry plánují svatbu rok dopředu a vybírají podle emocí. Video ze skutečné svatby prodá místo nebo službu víc než katalog.',
     ['Nejsilnější reklamy ukazují emoci a místo: příchod nevěsty, první tanec, stůl při západu slunce. K tomu jedna věta od páru nebo koordinátorky.', 'Poptávky na další sezónu chodí hlavně od ledna do března.'],
     ['<b>Místo</b> při přípravě a během svatby.', '<b>Detaily</b>: stoly, květiny, dort.', '<b>Pár</b>, jak řekne, proč si vybral vás, se souhlasem.', '<b>Koordinátorku</b> a jednu větu o tom, co pro pár zařídí.'],
     ['<b>Volné termíny na příští rok</b>.', '<b>Prohlídky místa</b>.', '<b>Malé svatby</b>.', '<b>Svatební veletrhy</b>.'],
     [('Kdy pustit reklamu na svatby?', 'Hlavně od ledna do března, kdy páry vybírají.')],
     ['vecirek', 'restaurace'], '2027-11-16', label='Svatební služby')

obor(C, 'reklamni-videa-pro-pekare-na-farmarske-trhy', 'Reklamní videa pro farmářské a lokální výrobce | Reklo',
     'Jak natočit reklamu pro farmu, lokálního výrobce nebo stánek na trzích, která přivede zákazníky do obchodu i na e-shop.',
     'Reklamní videa pro lokální výrobce',
     'Lidé kupují od lokálních výrobců kvůli příběhu a důvěře. Video, kde farmář ukáže, odkud jídlo pochází, prodá víc než cenovka.',
     ['Původ a ruce, které jídlo dělají, jsou nejsilnější argument. Krátký záběr z farmy nebo dílny a jedna věta výrobce stačí.', 'Pravidelní zákazníci jsou základ, proto reklama na okolí a připomínky před trhy.'],
     ['<b>Výrobu</b> zblízka: sýr, chleba, med, zelenina.', '<b>Výrobce</b> a jednu větu o tom, co dělá jinak.', '<b>Stánek na trzích</b> plný lidí.', '<b>Balení a rozvoz</b>.'],
     ['<b>Kde nás najdete tento týden</b>.', '<b>Bedýnky a předplatné</b>.', '<b>E-shop a rozvoz</b>.', '<b>Sezónní novinky</b>.'],
     [('Kolik stojí video pro farmu?', P)],
     ['magu-tereza', 'tasker-detaily'], '2027-12-21', label='Lokální výrobci')
