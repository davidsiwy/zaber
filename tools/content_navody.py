from pages import page, ul, ol, link, vyber, REEL_RULES
from kusy import tab
import ceny_cz as C

NOVE = '2026-12-26'

PLANS = 'S Reklem začínají plány na 1 990 Kč měsíčně a první video je zdarma, bez karty.'

page(
    'jak-udelat-reklamu-na-facebooku',
    'Reklama na Facebooku: návod krok za krokem, ceny a chyby | Reklo',
    'Jak udělat reklamu na Facebooku a Instagramu: Správce reklam krok za krokem, jaký cíl vybrat, kolik to stojí, jak zaplatit a co jde na Facebooku zdarma.',
    'Jak udělat reklamu na Facebooku',
    'Reklamu na Facebooku si malá firma nastaví sama za odpoledne. Tady je celý postup ve Správci reklam, od cíle kampaně až po placení a DPH, i s chybou, která nás samotné stála nejvíc peněz.',
    f'''<h2>Co budete potřebovat</h2>
{ul(['<b>Stránku firmy na Facebooku.</b> Reklama běží jejím jménem, ne jménem vašeho osobního profilu.', '<b>Portfolio firmy</b> na business.facebook.com. Drží pohromadě stránku, Instagram, reklamní účet a přístupy kolegů. Postup je v návodu <a href="/meta-business-suite/">Meta Business Suite</a>.', '<b>Reklamní účet v korunách a s časem Praha.</b> Měnu ani časové pásmo už pak nezměníte.', '<b>Kartu nebo PayPal.</b>', '<b>Měření na webu</b>, když chcete nákupy nebo poptávky. Slouží k tomu <a href="/facebook-pixel/">Facebook pixel</a>.', '<b>Tři až pět videí nebo obrázků</b>, které se od sebe opravdu liší.'])}
<h2>Jak je Správce reklam poskládaný</h2>
<p>Najdete ho na adsmanager.facebook.com. Vypadá jako kokpit letadla, malá firma z něj ale potřebuje jen kousek. Všechno má tři patra:</p>
{tab(('Patro', 'O čem rozhoduje', 'Kolik jich mít'), [('Kampaň', 'cíl: prodeje, poptávky, dosah', 'jednu na jednu nabídku'), ('Sada reklam', 'rozpočet, místo, termín, co se počítá jako výsledek', 'jednu'), ('Reklama', 'video, text a tlačítko', 'tři až pět')])}
<h2>Jaký cíl vybrat</h2>
{tab(('Chcete', 'Cíl', 'Pozor na'), [('Nákupy na e-shopu', 'Prodeje, událost Nákup', 'Nikdy Přidání do košíku. U jednoho e-shopu nám takhle vyšel nákup pětkrát dráž'), ('Poptávky a rezervace', 'Potenciální zákazníci', 'Formulář na webu přivede míň lidí než formulář na Facebooku, ale berou to vážněji'), ('Zprávy', 'Projevený zájem, místo konverze Aplikace pro zprávy', 'Jen když stíháte odpovídat'), ('Aby o vás věděli v okolí', 'Povědomí', 'Měřte dosah, ne kliknutí')])}
<h2>První reklama krok za krokem</h2>
{ol(['Klepněte na <b>Vytvořit</b> a vyberte cíl podle tabulky.', 'Nastavte <b>denní rozpočet</b>. Pro začátek tolik, aby za týden mohlo přijít pět až deset výsledků.', 'Vyberte <b>místo</b>. U místní firmy okruh, odkud k vám lidé opravdu jezdí, ne celou republiku.', 'Věk a zájmy nechte být. Meta si lidi najde podle toho, kdo na reklamu reaguje.', '<b>Umístění nechte automatické.</b> Reklama pak běží na Facebooku i Instagramu, v hlavním kanálu, v Reels i v příbězích.', 'Nahrajte <b>tři až pět různých videí</b>, na výšku 9:16 a do hlavního kanálu 4:5. Ke každému přidejte krátký <a href="/jak-napsat-text-k-reklame-na-facebooku/">text</a> a tlačítko, třeba Rezervovat nebo Nakoupit.', 'Zkontrolujte, že je u reklamy zapnuté sledování pixelu, a zveřejněte ji.', 'Kontrola trvá <a href="https://transparency.meta.com/cs-cz/policies/ad-standards/" target="_blank" rel="noopener">obvykle do 24 hodin</a>. Potom na reklamu týden nesahejte, každá větší změna učení vrátí na začátek.'])}
<h2>Stačí tlačítko Propagovat?</h2>
<p>Propagaci příspěvku máte hotovou za minutu, ale neumí cílit na nákup ani pustit víc videí vedle sebe. Hodí se na víkendovou akci nebo na příspěvek, který už sám zabral. Rozdíl podrobně popisujeme na stránce {link('propagovat-prispevek', 'propagovat příspěvek, nebo udělat reklamu')}.</p>
<h2>Kolik reklama na Facebooku stojí</h2>
<p>Platíte za zobrazení a rozpočet si určujete sami. V Česku vychází tisíc zobrazení e-shopové reklamy na Facebooku na 5,70 dolaru, tedy asi 130 Kč (Lebesgue, 2026). Za týden to dělá zhruba:</p>
{tab(('Denně', 'Za týden zaplatíte', 'Kolikrát se reklama ukáže'), [('150 Kč', '1 050 Kč', '8 000×'), ('300 Kč', '2 100 Kč', '16 000×'), ('1 000 Kč', '7 000 Kč', '54 000×')])}
<p>Kolik z toho bude zákazníků, si spočítáte v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku')}.</p>
<h2>Jak reklamu na Facebooku zaplatit</h2>
{ul(['<b>Kde.</b> Ve Správci reklam otevřete Fakturace a platby a přidejte platební metodu. Facebook bere <a href="https://help.instagram.com/1522953744580283" target="_blank" rel="noopener">platební karty a PayPal</a>.', '<b>Kdy peníze odejdou.</b> Průběžně. Meta si částku strhne pokaždé, když útrata dosáhne prahu, který u účtu vidíte, a jednou za měsíc zbytek.', '<b>Faktury</b> najdete na stejném místě. Vyplňte si tam název firmy, adresu a DIČ, pokud ho máte.', '<b>DPH.</b> Fakturu vystavuje irská firma bez české daně. Neplátce DPH se tím stává <a href="https://www.businessinfo.cz/navody/identifikovana-osoba-a-platby-dph-povinnosti-pro-reklamy-google-adsense-preshranicni-sluzby-uber-aj/" target="_blank" rel="noopener">identifikovanou osobou</a>: do 15 dnů se zaregistruje a z ceny reklamy odvede 21 procent, které si nemůže odečíst. Reklama za 10 000 Kč ho tedy vyjde na 12 100 Kč. Než začnete, zeptejte se účetní.'])}
<h2>Co rozhodne o výsledku</h2>
<p><b>Správný cíl kampaně.</b> Tohle byl v našich datech největší rozdíl ze všech. U jednoho e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi nastavenými na přidání do košíku. Šlo dohromady o víc než dva tisíce nákupů a ty z druhých kampaní vyšly pětkrát dráž, i když šlo o stejné zboží. Meta najde přesně ty lidi, o které si řeknete.</p>
<p><b>Víc různých videí.</b> Cenu nákupu Meta mezi videi v jedné kampani srovnává. Lepší video tedy nepoznáte podle levnějšího nákupu, ale podle toho, kolik peněz do něj Meta dokáže pustit, než začne zdražovat. Slabé se zastaví na pár korunách.</p>
<p><b>Co je ve videu.</b> Vista Resort, Tasker a Magu daly do reklam přes 300 milionů korun. Devadesát jejich videí jsme rozebrali do detailu a sepsali {link('co-prodava-ve-video-reklamach', 'deset pravidel')}. Pět z nich vyšlo u všech tří značek, zbytek stojí na slabších signálech a zkušenosti. O těchhle čtyřech se rozhodne ještě před natáčením:</p>
{vyber('cs', 0, 1, 2, 3, odkaz=False)}
<!--videa-->
<h2>Co ve Správci reklam sledovat</h2>
<p>V menu Sloupce zvolte Přizpůsobit a nechte si výsledky, cenu za výsledek, utracenou částku, <a href="/ctr/">CTR</a> prokliku na odkaz, frekvenci a přehrání na tři vteřiny. Co znamenají dohromady a kdy reklamu vypnout, je v návodu, {link('proc-reklama-na-facebooku-nefunguje', 'proč reklama na Facebooku nefunguje')}.</p>
<h2>Volby, které nechte být</h2>
{ul(['<b>Vylepšení Advantage+ u videa</b> si projděte a vypněte ta, která do něj přidávají hudbu nebo mění text. Bez vaší kontroly to dopadne různě.', '<b>Ruční nabídka.</b> Dokud nemáte desítky výsledků týdně, nemá smysl.', '<b>Deset sad po padesáti korunách.</b> Rozpočet se rozdrobí a ani jedna se nic nenaučí.'])}
<h2>Co jde na Facebooku zdarma</h2>
<p>Reklama stojí peníze vždycky. Tohle je ale zadarmo a firmě to přivede první lidi z okolí:</p>
{ul(['<b>Pozvěte ty, kdo dali lajk.</b> U příspěvku otevřete seznam reakcí. U lidí, kteří vaši stránku nesledují, je tlačítko Pozvat.', '<b>Místní skupiny.</b> Neposílejte do nich letáky. Odpovídejte tomu, kdo zrovna shání, co děláte, a napřed si přečtěte pravidla skupiny.', '<b>Události.</b> Ochutnávka, kurz nebo den otevřených dveří s datem a místem.', '<b>Reels.</b> Facebook je ukazuje i lidem, kteří vás nesledují. Nahrajte stejné video jako na Instagram. Co natočit, je v návodu, ' + link('jak-natocit-reels', 'jak natočit Reels') + '.', '<b>Lidé z firmy.</b> Ať příspěvek sdílí s vlastní větou, ne jen s odkazem.'])}
<h2>Nejčastější chyby</h2>
{ul(['Cíl Projevený zájem nebo Povědomí, když chcete prodávat.', 'Jedno video, které běží celý měsíc.', 'Úzké publikum poskládané z deseti zájmů.', 'Video na šířku, které se v telefonu zmenší na proužek.', 'Změny každý den, takže se kampaň nestihne nic naučit.'])}
<p>Když nechcete stříhat sami, zadejte adresu webu nebo nahrajte záběry z telefonu. Reklo z nich udělá několik verzí reklamy naráz a každou ohodnotí podle dat z našich kampaní.</p>''',
    [('Kolik stojí reklama na Facebooku?', 'Rozpočet si určujete sami. Tisíc zobrazení vychází v Česku asi na 130 Kč, takže za 1 000 Kč se reklama ukáže zhruba 7 700krát. Neplátce DPH k tomu připočítá 21 procent.'),
     ('Jde udělat reklama na Facebooku zdarma?', 'Placená reklama ne. Zdarma jsou příspěvky, Reels, události a místní skupiny, a ty malé firmě na začátek často stačí.'),
     ('Je lepší propagovat příspěvek, nebo použít Správce reklam?', 'Na prodeje a poptávky Správce reklam. Propagace je jednodušší, ale neumí cílit na nákup ani pustit víc videí vedle sebe.'),
     ('Proč mi reklamu zamítli?', 'Důvod je u reklamy v oznámení. Nejčastěji jde o sliby u zdraví a peněz nebo o oslovení osobních vlastností. Když je to omyl, požádejte o kontrolu.'),
     ('Kolik verzí reklamy mám mít?', 'Tři až pět různých videí v jedné sadě. Meta pak dá víc peněz těm, na která lidé reagují.'),
     ('Potřebuji agenturu?', 'Na nastavení ne. Firmy ji většinou platí kvůli videím, a ta dnes zvládnete z telefonu a s Reklem.')],
    videos=['vouchery', 'tasker-auto', 'magu-julie'], label='Jak udělat reklamu na Facebooku', updated=NOVE,
    short=['Reklama se dělá ve Správci reklam na adsmanager.facebook.com.', 'Na prodej vyberte cíl Prodeje a událost Nákup, u služeb Potenciální zákazníky.', 'Jedna kampaň, jedna sada, tři až pět různých videí a týden na to nesahat.', 'Za 1 000 Kč koupíte v Česku asi 7 700 zobrazení. Neplátce DPH zaplatí navíc 21 procent.'],
    rel=['kolik-stoji-reklama-na-facebooku', 'reklama-na-instagramu', 'proc-reklama-na-facebooku-nefunguje'])

page(
    'reklama-na-instagramu',
    'Reklama na Instagramu: jak ji udělat, zaplatit a co stojí | Reklo',
    'Jak udělat reklamu na Instagramu krok za krokem: tlačítko Propagovat i Správce reklam, jak ji zaplatit bez poplatku Applu, kolik stojí a co do ní natočit.',
    'Reklama na Instagramu pro firmy',
    'Reklamu na Instagramu uděláte dvěma způsoby: tlačítkem Propagovat přímo v aplikaci, nebo ve Správci reklam. První je na dvě minuty, druhý umí prodávat. Tady je postup k oběma, i s tím, jak ji zaplatit a nepřeplatit.',
    f'''<h2>Dvě cesty a kdy kterou</h2>
{tab(('', 'Propagovat v aplikaci', 'Správce reklam'), [('Jak dlouho to trvá', 'dvě minuty', 'půl hodiny napoprvé'), ('Na co umí cílit', 'návštěvy profilu, webu nebo zprávy', 'cokoli včetně nákupů a poptávek'), ('Víc videí vedle sebe', 'ne', 'ano, a peníze dá tomu lepšímu'), ('Poplatek navíc', 'na iPhonu ano, viz níž', 'ne'), ('Hodí se na', 'příspěvek, který už sám zabral, nebo akci o víkendu', 'všechno, co má prodávat')])}
<h2>Jak propagovat příspěvek na Instagramu</h2>
{ol(['Přepněte si účet na <b>profesionální</b>. Je to v nastavení v části Typ účtu a nástroje a je to zdarma.', 'Otevřete příspěvek nebo Reels a klepněte na <b>Propagovat</b>.', 'Vyberte cíl. Pro firmu <b>víc návštěv webu</b> nebo <b>víc zpráv</b>. Návštěvy profilu samy nic neprodají.', 'U okruhu lidí zvolte <b>vytvořit vlastní</b> a zadejte svoje město a okolí.', 'Nastavte rozpočet a počet dní. Radši týden po 150 Kč než jeden den za tisícovku.', 'Přidejte platbu a odešlete. Kontrola trvá obvykle do 24 hodin.'])}
<h2>Jak udělat reklamu na Instagramu ve Správci reklam</h2>
<p>Je to stejný nástroj jako pro Facebook a jedna reklama běží na obou sítích. Navíc potřebujete jen propojit účet na Instagramu s portfoliem firmy na business.facebook.com. Potom vyberete cíl, místo a denní rozpočet a nahrajete tři až pět videí. Každý krok i s tím, co nechat být, popisujeme v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>
<h2>Jak zaplatit reklamu na Instagramu</h2>
{ul(['<b>Čím.</b> <a href="https://help.instagram.com/1522953744580283" target="_blank" rel="noopener">Platební kartou nebo přes PayPal</a>. Kartu přidáte při první propagaci, ve Správci reklam v části Fakturace a platby.', '<b>Pozor na iPhone.</b> Když propagaci zaplatíte v aplikaci na iPhonu, jde platba přes Apple a ten si nechá <a href="https://help.instagram.com/898715828241123" target="_blank" rel="noopener">30 procent z celé částky</a>. Z tisícikoruny tak na reklamu zbude 700 Kč.', '<b>Jak se tomu vyhnout.</b> Propagujte na instagram.com v prohlížeči, klidně v telefonu, nebo ve Správci reklam. Radí to i sám Instagram.', '<b>DPH.</b> Fakturuje irská firma bez české daně. Neplátce DPH proto odvede navíc 21 procent, podrobnosti jsou v návodu ' + link('jak-udelat-reklamu-na-facebooku', 'reklama na Facebooku') + '.'])}
<h2>Kolik stojí reklama na Instagramu</h2>
<p>Rozpočet si určujete sami a začít jde se 150 Kč denně. Jednotlivá místa se přitom cenou dost liší:</p>
{tab(('Kde', 'Tisíc zobrazení', 'Jedno kliknutí'), [('Reels', '4,29 dolaru', '1,21 dolaru'), ('Stories', '7,25 dolaru', '0,94 dolaru')])}
<p class="src">Gupta Media, leden 2025, kampaně jedné agentury. V Česku stojí podle jiného zdroje tisíc zobrazení e-shopové reklamy na Facebooku asi 130 Kč, ve Spojených státech 16 dolarů (Lebesgue, 2026).</p>
<p>V Reels jsou tedy levnější zobrazení, ve Stories levnější kliknutí. Nechte umístění na Metě a hlídejte cenu za zákazníka. Kolik jich za svůj rozpočet můžete čekat, spočítá kalkulačka v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku a Instagramu')}.</p>
<h2>Kde se reklama zobrazuje a v jakém rozměru</h2>
{tab(('Místo', 'Rozměr', 'Kdo ji tam potká'), [('Reels', '1080 × 1920', 'lidé, kteří projíždějí videa od cizích profilů'), ('Stories', '1080 × 1920', 'lidé, kteří si pouštějí příběhy od známých'), ('Hlavní kanál', '1080 × 1350', 'lidé, kteří procházejí příspěvky'), ('Prozkoumat', '1080 × 1350', 'lidé, kteří hledají něco nového')])}
<p>Připravte si každé video ve dvou formátech, 9:16 a 4:5, a máte pokryté všechno. Reklo oba dělá rovnou.</p>
<h2>Co na Instagramu zastaví palec</h2>
<p>Reklama tu stojí hned vedle videí od přátel. Když vypadá jako reklama, lidé ji poznají a jedou dál. V našich kampaních zastavovala víc videa, která vypadala jako natočená telefonem, a to u všech tří značek. Tři věci, na kterých to stojí:</p>
{vyber('cs', 4, 6, 7)}
<!--videa-->
<h2>Reklama, nebo příspěvky zadarmo?</h2>
<p>Obojí, protože kdo na reklamu klikne, často se podívá na profil. Když tam najde poslední příspěvek z loňska, odejde. Dva příspěvky týdně stačí. Co natočit, je v návodu, {link('jak-natocit-reels', 'jak natočit Reels pro firmu')}.</p>''',
    [('Kolik stojí reklama na Instagramu?', 'Rozpočet si určujete sami, začít jde se 150 Kč denně. Podle agentury Gupta Media stálo v lednu 2025 tisíc zobrazení v Reels 4,29 dolaru a ve Stories 7,25 dolaru.'),
     ('Jak zaplatit reklamu na Instagramu?', 'Kartou nebo přes PayPal. Na iPhonu neplaťte v aplikaci, Apple by si nechal 30 procent. Otevřete instagram.com v prohlížeči nebo Správce reklam.'),
     ('Potřebuji kvůli reklamě na Instagramu i Facebook?', 'Pro propagaci přímo v aplikaci ne. Pro Správce reklam ano, protože se přes něj přihlašujete.'),
     ('Jaký formát videa použít?', 'Na výšku 9:16 pro Reels a Stories a 4:5 pro hlavní kanál.'),
     ('Jak dlouhá má být reklama na Instagramu?', 'My stříháme na 12 až 25 vteřin, je to ale zkušenost, ne změřená hranice.')],
    videos=['magu-nikola', 'tasker-recenze', 'vecirek'], label='Reklama na Instagramu', updated=NOVE,
    short=['Tlačítko Propagovat je na příspěvek, který už zabral. Na prodej použijte Správce reklam.', 'Platí se kartou nebo přes PayPal.', 'Na iPhonu propagaci v aplikaci neplaťte, Apple si nechá 30 procent.', 'Začít jde se 150 Kč denně, tisíc zobrazení stojí v Česku asi 130 Kč.'],
    rel=['jak-udelat-reklamu-na-facebooku', 'kolik-stoji-reklama-na-facebooku', 'propagovat-prispevek'])

page(
    'jak-natocit-reels',
    'Jak natočit Reels pro firmu: co lidi udrží, změřeno | Reklo',
    'Jak natočit Reels pro firmu telefonem. Změřeno na 2 469 videích ze Snapchatu a 104 tisících popisků z TikToku: co lidi udrží a co psát do popisku.',
    'Jak natočit Reels pro firmu',
    'Reels není krátká reklama. Reklama má prodat, Reels má cizí člověk dokoukat a někomu poslat. Změřili jsme na tisících krátkých videí, co lidi opravdu udrží a na čem nezáleží. Jsou ze Snapchatu a TikToku, protože Instagram dobu sledování nezveřejňuje.',
    f'''<h2>Jak jsme to zjišťovali</h2>
<p>Instagram nikomu neřekne, jak dlouho se lidé na cizí videa dívají. Vzali jsme proto krátká videa odjinud, kde to víme, a příspěvky amerických firem z TikToku. Reels fungují podobně, ukazují se hlavně lidem, kteří vás nesledují. Jistotu ale získáte až na svém profilu.</p>
{ul(['<b>2 469 krátkých videí ze Snapchatu, u kterých víme, jak dlouho se na ně lidé dívali.</b> Všechna měla přes dva tisíce zhlédnutí. Počítač v nich změřil střihy, délku, světlo, barvy, pohyb, zvuk, co je vidět a jak hezky. 240 náhodně vybraných z nich jsme obodovali jedno po druhém naslepo, bez znalosti výsledku.', '<b>119 videí jedenácti malých firem</b> z TikToku: jejich trháky proti jejich běžným videím.', '<b>103 983 příspěvků od 4 198 místních firem</b> z TikToku v USA: co udělá popisek. Každou firmu jsme srovnali jen s ní samotnou.', '<b>21 535 příspěvků natočených v hotelech a ve wellness</b> na TikToku v USA: co lidé posílají a co si ukládají.'])}
<h2>Co lidi udrží</h2>
{REEL_RULES}
<table><thead><tr><th>Kolik videí lidi udrželo</th><th>Když ano</th><th>Když ne</th></tr></thead><tbody>
<tr><td>Od začátku je na co čekat</td><td>79 %</td><td>22 %</td></tr>
<tr><td>Je tam krátký titulek</td><td>77 %</td><td>28 %</td></tr>
<tr><td>Něco je slyšet hned od první vteřiny</td><td>63 %</td><td>36 %</td></tr>
</tbody></table>
<p class="note">Udrželo znamená, že video patřilo do třetiny s nejdelší dobou sledování, ne do třetiny s nejkratší. Kdyby na tom nezáleželo, vyšlo by všude zhruba 50 %. Zvuk je změřený na 2 469 videích, první dva řádky na 240.</p>
<h2>Ukazujte, jak věc vzniká, ne hotovou</h2>
<p>Velký rozdíl je v tom, co natočíte. Práce, úklid nebo vaření lidi udržely častěji než hotový výsledek. Nestačí ale jen ruce v záběru, musí být vidět, že se něco mění:</p>
<table><thead><tr><th>Co je vidět</th><th>Kolik videí lidi udrželo</th></tr></thead><tbody>
<tr><td>Dílna, stavba, řemeslo</td><td>73 %</td></tr>
<tr><td>Před a po</td><td>65 %</td></tr>
<tr><td>Vaření, ruce v kuchyni</td><td>60 %</td></tr>
<tr><td>Úklid</td><td>60 %</td></tr>
<tr><td>Ruce, které něco vyrábějí nebo opravují</td><td>53 %</td></tr>
<tr><td>Hotový interiér</td><td>48 %</td></tr>
<tr><td>Hotové jídlo zblízka</td><td>37 %</td></tr>
<tr><td>Selfie</td><td>29 %</td></tr>
<tr><td>Krajina a výhledy</td><td>23 %</td></tr>
</tbody></table>
<p class="note">Videa roztřídil počítač podle obrazu. V každém řádku je jich 41 až 84, berte to tedy jako směr, ne jako přesné číslo.</p>
<p>Slovo „zákulisí“ si ale do popisku nepište. Příspěvky místních firem, které ho v popisku měly, měly o čtvrtinu míň zhlédnutí než ostatní. Práci prostě ukažte.</p>
<h2>Hezké video a video, které lidi udrží, jsou dvě různé věci</h2>
<p>Z nejhezčí pětiny videí lidi udrželo 35 %, z té nejméně hezké 63 %. Obyčejný obraz se silným dějem udržel lidi v 18 videích z 20, hezké záběry bez děje ani v jednom z 11. Neznamená to, že máte točit ošklivě. Znamená to, že krása děj nenahradí a že si předem musíte říct, co od videa chcete.</p>
<h2>Když jste místo, kam se chodí</h2>
<p>Hotel, wellness, restaurace, kavárna nebo sál má na šíření nejjednodušší cestu: tip, kam jít. V příspěvcích z hotelů a wellness lidé posílali tipy typu „skryté místo“ skoro třikrát častěji než ostatní (7 z tisíce zhlédnutí proti 2,4) a ukládali si je skoro dvakrát častěji. Bylo jich 82, berte to jako směr.</p>
{ol(['První obraz je ten nejsilnější, co máte, nejlíp s člověkem v něm.', 'K němu jedna krátká věta, kterou by cizí člověk nečekal: „Tahle kavárna je v bývalé lékárně.“', 'Potom čtyři až šest záběrů po dvou vteřinách. Každý ukáže další věc, kterou si tam člověk užije.', 'Na konci jméno a město, ať lidé vědí, kam jet.'])}
<h2>Nic nehrajte</h2>
<p>Vymyšlený rozhovor napsaný přes hezké záběry („Zákazník: Dělá to divný zvuk. My: To je motor.“) pozná každý a je to trapné. To samé platí pro vtip, který se v záběru neděje. Napište jednu pravdivou větu o tom, co je opravdu vidět, a zbytek nechte na obrazu. Vtipné video vznikne, jen když se něco vtipného opravdu stalo.</p>
<h2>Na čem skoro nezáleží</h2>
<p>Na počtu střihů, na délce do minuty, na světle ani na barvách. Videa bez jediného střihu lidi udržela v 47 %, videa s osmi a víc střihy v 56 %. Sedmivteřinová dopadla o něco hůř než padesátivteřinová, 43 proti 55 procentům. Rychlý střih ani drahá kamera tedy děj nenahradí.</p>
<h2>Proč se jedno video rozjede a druhé ne</h2>
<p>To, jestli lidé video dokoukají, jde poznat předem dobře. To, jestli zrovna tohle uvidí tisíc, nebo milion lidí, skoro ne. Když jsme srovnali trháky jedenácti malých firem s jejich běžnými videi, silný začátek a důvod poslat video dál pomáhaly jen o něco, zbytek se z dat vysvětlit nedal. Proto točte pravidelně a nesuďte podle jednoho videa.</p>
<h2>Co psát do popisku</h2>
<p>Stejná firma měla o 17 % míň zhlédnutí, když v popisku vyzývala k reakci („napište“, „označte“). Popisky nad 400 znaků měly u všech tvůrců dohromady o 3 až 7 procent míň zhlédnutí. Otázka ani sleva u místních firem znatelně nepomohly ani neuškodily. Pomohla konkrétní rada: o 14 % víc zhlédnutí. Všechna čísla jsou ve studii, {link('co-funguje-mistnim-firmam-na-socialnich-sitich', 'co funguje místním firmám')}. Do popisku tedy patří jedna krátká věta, která k videu něco přidá, a pokud chcete, aby lidé přišli, i to, kde jste. Odkaz mají na vašem profilu.</p>
<h2>Když nechcete virál, ale značku</h2>
<p>Hotel, architekt nebo ateliér často nechce honit zhlédnutí. Chce, aby po videu zůstal dojem, jaké to u něj je. To je jiné video a měří se jinak:</p>
{ul(['<b>Jeden pocit.</b> Klid po příjezdu, pečlivost, hrdost na řemeslo. Co mu neslouží, vyhoďte.', '<b>Člověk, místo a drobná událost.</b> Někdo prostře stůl, rozsvítí a odejde. Přehlídka hezkých detailů nestačí.', '<b>Skoro žádná slova.</b> Nejvýš tři krátké věty, klidná hudba a zvuk místa.', '<b>Stejné světlo.</b> Všechny záběry mají působit jako z jednoho dne.', '<b>Na konci vaše jméno.</b> Klidně, na dvě vteřiny, na posledním obrazu.'])}
<p>V Reklu si u každé objednávky vyberete, jestli se mají příspěvky šířit, nebo budovat značku. Ze stejných záběrů vznikne pokaždé jiné video a každé má vlastní hodnocení.</p>
<h2>Nápady, které má každá firma</h2>
{ul(['<b>Rada pro jeden typ zákazníka.</b> Ne „Jak pečovat o vlasy“, ale „Když vám řídnou vlasy na temeni“.', '<b>Co se nesmí nebo co lidé dělají špatně.</b> Co u vás odmítnete udělat a proč.', '<b>Od hrozného k hotovému.</b> Opravdu špinavé, rozbité nebo zanedbané. Malý rozdíl nikoho nezajímá.', '<b>Co je uvnitř.</b> Rozebraný stroj, zákulisí kuchyně, co se děje, než přijdou hosté.', '<b>Když se něco nepovede.</b> Dort se cestou zbortil a za hodinu je svatba.', '<b>Otázka, kterou slyšíte pořád.</b> „Proč pila na sádru nepořeže kůži?“ Odpovězte ve dvou až čtyřech větách a u každé ukažte, o čem mluví.'])}
<h2>Jednoduchý scénář na 40 vteřin</h2>
{ol(['0 až 2 s: ukážete problém a řeknete, pro koho video je.', '2 až 8 s: proč se to děje nebo co lidé dělají špatně.', '8 až 32 s: tři až pět kroků, u každého jeden záběr a jedna věta.', '32 až 40 s: hotový výsledek vedle toho, jak to vypadalo na začátku. Konec.'])}
<h2>Čím se Reels liší od reklamy</h2>
<table><thead><tr><th></th><th>Reels na profil</th><th>Reklama</th></tr></thead><tbody>
<tr><td>Cíl</td><td>dokoukat a poslat</td><td>kliknout a koupit</td></tr>
<tr><td>Délka</td><td>místo nebo jedna odpověď 10 až 20 vteřin, rada nebo postup 25 až 70</td><td>12 až 25 vteřin</td></tr>
<tr><td>Nabídka</td><td>nepatří do videa ani do popisku</td><td>zhruba ve třetině</td></tr>
<tr><td>Konec</td><td>hned po pointě</td><td>jasná výzva, co udělat</td></tr>
</tbody></table>
<p>Reklamě se věnujeme zvlášť, na stránce o tom, {link('co-prodava-ve-video-reklamach', 'co prodává ve video reklamách')}.</p>
<h2>Technika</h2>
{ul(['Točte na výšku a otřete čočku.', 'Stoupněte si čelem k oknu.', 'Mluvte blízko telefonu, zvuk je důležitější než obraz.', 'Každý záběr pět až deset vteřin a pár vteřin navíc před a po.', 'Na začátek dejte krátký titulek, dvě až sedm slov.'])}
<!--videa-->
<h2>Jak Reels přidat na Instagram</h2>
{ol(['Klepněte na <b>plus</b> a vyberte Reels.', 'Natočte video, nebo vyberte hotové z telefonu.', 'Přidejte titulky a krátký nadpis. Držte je ' + link('rozmery-na-instagram-facebook-a-tiktok', 'mimo tlačítka') + '.', 'Vyberte <b>úvodní obrázek</b>. Nadpis dejte doprostřed, v profilu se nahoře a dole ořízne.', 'Napište popisek normální větou: co, kde, pro koho. Hashtagů nejvýš pět.', 'Přidejte místo a zveřejněte, nebo v Dalších možnostech naplánujte.'])}
<p>Rozměr je 1080 × 1920 pixelů. Nahrát jde až dvacet minut, lidem, kteří vás nesledují, ale Instagram ukazuje hlavně videa do tří minut.</p>
<h2>Hudba u firemního účtu</h2>
<p>Firemní profily nemají přístup ke všem populárním skladbám, protože je vydavatelé pro reklamu nepovolili. Použijte hudbu, kterou vám Instagram nabídne, nebo zvuk místa a hlas. V datech ze 4,5 milionu příspěvků na TikToku měla videa s vlastním zvukem dokonce o 17 procent víc zhlédnutí než ostatní videa stejných profilů.</p>
<h2>Kolik zhlédnutí je normálních</h2>
<p>Přesná čísla z Instagramu nikdo nezveřejňuje. Neporovnávejte se proto s cizími účty, ale se svým průměrem. Povedené video je takové, které má aspoň dvakrát víc než vaše obvyklé. Místním firmám se to na TikToku v USA dařilo zhruba u tří příspěvků z deseti.</p>
<h2>Jak s tím pomůže Reklo</h2>
<p>Nahrajete záběry z telefonu a napíšete pár vět o firmě. Reklo z nich udělá Reels podle těchto pravidel, reklamy podle pravidel pro reklamu a ke každému natáčení scénář, co natočit příště. Hotový Reels, který už máte, vám ohodnotí zdarma na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení zdarma')}.</p>''',
    [('Jak dlouhý má být Reels?', 'Podle děje. Tip na místo nebo jedna odpověď 10 až 20 vteřin, rada nebo celý postup s hlasem 25 až 70 vteřin. Na délce samotné záleží jen málo: videa do sedmi vteřin lidi udržela v 43 %, videa mezi půl minutou a minutou v 55 %.'),
     ('Jak často dávat Reels?', 'Dva až tři týdně stačí, pokud jsou pravidelné. Jeden s jasným důvodem, proč ho poslat dál, udělá víc než pět hezkých záběrů.'),
     ('Musím do Reelsu dávat trendovou hudbu?', 'Ne. Důležitější je, aby byl zvuk slyšet hned od první vteřiny. A sestřih záběrů na hudbu bez děje lidé přejedou, ať hraje cokoliv.'),
     ('Můžu Reels použít jako reklamu?', 'Můžete ho propagovat, aby ho vidělo víc lidí. Na prodej je ale lepší samostatná reklama, řídí se jinými pravidly.'),
     ('Co znamená Reels?', 'Krátké video na Instagramu a Facebooku, které se přehrává na celou obrazovku telefonu a další se pustí přejetím prstu.'),
     ('Jaký je rozdíl mezi Reels a Stories?', 'Stories vidí hlavně sledující a po dni zmizí. Reels zůstávají v profilu a ukazují se i lidem, kteří vás nesledují.')],
    videos=['tasker-detaily', 'magu-julie'], label='Jak natočit Reels pro firmu', updated=NOVE)

page(
    'reklama-na-tiktoku',
    'Reklama na TikToku: kolik stojí, jak začít a co natočit | Reklo',
    'Kolik stojí reklama na TikToku a jaký je nejmenší rozpočet, tři způsoby, jak ji spustit, pro koho dává smysl a jak vypadá 69 tisíc skutečných reklam.',
    'Reklama na TikToku pro firmy',
    'TikTok používá v Česku přes dva miliony dospělých. Reklama na něm ale stojí víc na rozjezd než na Instagramu a nehodí se každému. Tady je, kolik na ni potřebujete, jak ji spustit a kdy ji nechat být.',
    f'''<h2>Kolik reklama na TikToku stojí</h2>
<p>Platíte za zobrazení nebo za kliknutí a rozpočet si určujete sami. TikTok má ale pevné minimum:</p>
{tab(('Co', 'Kolik', 'V korunách'), [('Nejmenší rozpočet jedné sady reklam', 'přes 20 dolarů denně', 'asi 460 Kč'), ('Nejmenší rozpočet celé kampaně, když ho nastavíte', 'přes 50 dolarů denně', 'asi 1 150 Kč'), ('Co TikTok doporučuje u kampaní na nákupy', 'aspoň 30 dolarů denně na sadu', 'asi 690 Kč')])}
<p class="src">Podle nápovědy TikToku k <a href="https://ads.tiktok.com/help/article/budget?lang=en" target="_blank" rel="noopener">rozpočtům</a> (červenec 2026) a jeho <a href="https://ads.tiktok.com/business/cs-CZ/how-it-works/budgeting" target="_blank" rel="noopener">české stránky</a>. Přepočteno kurzem 23 Kč za dolar.</p>
<p>Na týdenní zkoušku si tedy připravte aspoň 3 200 až 4 800 Kč. Na Facebooku a Instagramu jde začít se 150 Kč denně, proto jim dejte přednost, když máte rozpočet jen na jedno.</p>
<h2>Jak reklamu spustit</h2>
{ul(['<b>TikTok Ads Manager</b> na ads.tiktok.com. Založíte účet, vyberete cíl, místo, rozpočet a nahrajete video. Princip je stejný jako u Mety.', '<b>Spark Ads.</b> Reklamou se stane příspěvek, který už máte na profilu, a lajky i komentáře mu zůstanou.', '<b>Propagace přímo v aplikaci.</b> Nejjednodušší, hodí se na zhlédnutí, ne na prodej.'])}
<p>Když chcete nákupy nebo poptávky, dejte na web TikTok Pixel. Bez něj TikTok neví, komu má reklamu ukazovat.</p>
<h2>Čím se TikTok liší od Instagramu</h2>
{ul(['Lidé jsou zvyklí na neuhlazená videa z telefonu. Vyleštěná reklama tu vyčnívá v tom špatném smyslu.', 'Většina lidí se dívá se zvukem, takže hlas a zvuk místa mají větší cenu.', 'Rozhoduje první vteřina, stejně jako na Instagramu.'])}
<h2>Co natočit</h2>
<p>Vlastní reklamy na TikToku jsme zatím nerozebírali. Vyjděte proto z toho, co vyšlo na Facebooku a Instagramu, a ověřte si to na svých videích. Začněte těmihle dvěma pravidly:</p>
{vyber('cs', 1, 7)}
<!--videa-->
<h2>Pro koho TikTok dává smysl</h2>
{tab(('Síť', 'Dospělých v Česku', 'Komu ji doporučíme'), [('Facebook', '5,00 milionu', 'služby pro starší zákazníky, místní firmy'), ('Instagram', '3,95 milionu', 'salony, gastro, ubytování, e-shopy'), ('TikTok', '2,13 milionu', 'e-shopy, jídlo, kosmetika, proměny, nábor mladších lidí')])}
<p class="src">DataReportal, Digital 2026 Czechia, kolik lidí nad 18 let jde na každé síti oslovit reklamou.</p>
<p>Když nevíte, na kterou síť videa dávat, přečtěte si {link('reels-nebo-tiktok', 'Reels, nebo TikTok')}. S reklamou začněte spíš na Metě, postup je v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklama na TikToku?', 'Nejmenší rozpočet jedné sady reklam je přes 20 dolarů denně, tedy asi 460 Kč. Na týdenní zkoušku počítejte aspoň s 3 200 Kč.'),
     ('Jaký formát videa použít?', 'Na výšku 9:16. Placené reklamy na TikToku mají obvykle 19 až 57 vteřin, my stříháme spíš kratší.'),
     ('Můžu použít stejné video jako na Instagram?', 'Ano. Nahrajte ale původní soubor z telefonu, ne staženou verzi s cizím vodoznakem.')],
    videos=['tasker-auto', 'magu-nikola'], label='Reklama na TikToku', updated=NOVE,
    short=['Nejmenší rozpočet jedné sady reklam je přes 20 dolarů denně, asi 460 Kč.', 'Na týdenní zkoušku počítejte s 3 200 až 4 800 Kč.', 'V Česku jde na TikToku oslovit 2,13 milionu dospělých, na Instagramu 3,95 milionu.', 'S malým rozpočtem začněte na Facebooku a Instagramu.'],
    rel=['jak-udelat-reklamu-na-facebooku', 'reklama-na-instagramu', 'reels-nebo-tiktok'])

page(
    'strih-videa-pro-firmy',
    'Střih videa pro firmy: sám, střihač, nebo AI? | Reklo',
    'Jak sestříhat reklamní video pro firmu: sám v telefonu, se střihačem, nebo s AI. Srovnání času, ceny a výsledku a na co si při střihu reklamy dát pozor.',
    'Střih videa pro firmy',
    'Záběry z telefonu má dnes každá firma. Problém je, kdo je sestříhá. Na výběr jsou tři cesty: sám v aplikaci, střihač, nebo AI. Každá má jinou cenu, jiný čas a jiný výsledek.',
    f'''<h2>Tři způsoby, jak k sestříhanému videu přijít</h2>
<table><thead><tr><th>Způsob</th><th>Čas</th><th>Cena</th><th>Na co pozor</th></tr></thead><tbody>
<tr><td>Sám v aplikaci (CapCut, InShot, střih v telefonu)</td><td>hodina až dvě na video</td><td>zdarma až stovky korun měsíčně</td><td>Stříháte podle citu a nikdo vám neřekne, co zlepšit.</td></tr>
<tr><td>Střihač na volné noze</td><td>dny</td><td>1 500 až 2 500 Kč za krátké video</td><td>Pár videí měsíčně, nápady a výběr záběrů jsou na vás.</td></tr>
<tr><td>Reklo</td><td>pár minut</td><td>od 1 990 Kč měsíčně za celý plán</td><td>Pracuje jen s tím, co natočíte nebo máte na webu. Z ničeho nic nevygeneruje.</td></tr>
</tbody></table>
{C.STRIH}
<h2>Co dělá střih reklamy jiným než střih videa</h2>
<p>Hezky sestříhané video a video, které prodává, nejsou totéž. Střih reklamy má jiný cíl: zastavit člověka, který scrolluje, a během patnácti vteřin ho dovést k akci. Proto se reklama stříhá podle jiných pravidel než video ze svatby nebo na YouTube. Ve střižně rozhodují hlavně tři:</p>
{vyber('cs', 5, 8, 9)}
<h2>Jak AI střih funguje v Reklu</h2>
{ol(['Nahrajete záběry z telefonu. Nic nemusíte třídit.', 'Napíšete pár vět o firmě a o tom, co chcete prodat.', 'Reklo vybere nejsilnější místa, vystřihne pauzy a přeřeky, dá nejsilnější záběr na začátek a přidá titulky.', 'Každou verzi ohodnotí podle dat z našich kampaní a stříhá znovu, dokud nemá nejlepší skóre, jaké z vašich záběrů jde.', 'Dostanete reklamy ve formátech 9:16 a 4:5, příspěvky s popisky a scénář, co natočit příště.'])}
<p class="note">Reklo nevymýšlí lidi ani prostředí. Všechno je z vašich záběrů, takže v reklamě je pořád vaše firma a vaši lidé.</p>
<!--videa-->
<h2>Kdy se vyplatí stříhat sám</h2>
<p>Pokud děláte jedno video měsíčně a máte na to čas, aplikace v telefonu stačí. Držte se pravidel výše a před spuštěním si video nechte zdarma ohodnotit na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení reklamy zdarma')}.</p>''',
    [('Jaký program na střih videa je nejlepší?', 'Pro firmy, které stříhají samy, stačí aplikace v telefonu. Rozdíl ve výsledku nedělá program, ale to, podle jakých pravidel stříháte.'),
     ('Umí AI sestříhat reklamu?', 'Ano, pokud má dobré záběry a ví, u čeho se lidé zastaví. Reklo stříhá podle pravidel z rozboru 90 našich reklam a podle zkušeností ze střihu.'),
     ('Kolik stojí střih reklamního videa?', 'U střihače podle zveřejněných ceníků 1 500 až 2 500 Kč za krátké video. ' + PLANS)],
    videos=['vouchery', 'tasker-detaily'], label='Střih videa pro firmy', updated=NOVE)

page(
    'jak-natocit-reklamu-na-mobil',
    'Jak natočit reklamu na mobil: technika, scénář a záběry | Reklo',
    'Jak natočit na telefon reklamní video, u kterého se lidé zastaví. Co nastavit, kam si stoupnout, scénář na 20 vteřin a seznam záběrů pro každou firmu.',
    'Jak natočit reklamu na mobil',
    'Na dobrou reklamu nepotřebujete štáb. Potřebujete telefon, deset minut a vědět, co natočit. Tady je technika, scénář i seznam záběrů. Vychází z kampaní Vista Resortu, Taskeru a Magu, do kterých šlo přes 300 milionů korun.',
    f'''<h2>Proč se lidé zastaví spíš u videa z telefonu</h2>
<p>Lidé na sociálních sítích sledují lidi, ne reklamy. Když jsme rozebrali 90 vlastních reklam, víc lidí zastavila u všech tří značek ta videa, která vypadala jako natočená telefonem. Vyleštěná produkce působila jako reklama. Na penězích za natáčení to tedy nestojí, čísla najdete ve studii o tom, {link('co-prodava-ve-video-reklamach', 'co prodává ve video reklamách')}.</p>
<h2>Na co při natáčení myslet</h2>
<p>Z deseti pravidel, podle kterých stříháme, se tři týkají přímo natáčení:</p>
{vyber('cs', 1, 4, 7)}
<h2>Technika: co nastavit na telefonu</h2>
{ul(['Točte na výšku, formát 9:16. Na šířku se reklama na Instagramu a TikToku zmenší na proužek.', 'Otřete čočku. Mastný otisk umí rozmazat celé video.', 'Stoupněte si čelem k oknu, ne zády. Denní světlo zepředu je nejlevnější osvětlení.', 'Mikrofon blízko pusy. Klidně levný klopový mikrofon, zvuk je důležitější než obraz.', 'Ťukněte na displej a podržte, ať obraz při natáčení sám netmavne a nerozostřuje se.', 'Každý záběr pět až deset vteřin a pár vteřin navíc před a po. Při stříhání se hodí.'])}
<h2>Jednoduchý scénář na 20 vteřin</h2>
{ol(['0 až 1 s: detail v pohybu, potichu.', '1 až 6 s: člověk řekne problém nebo situaci, kterou zákazník zná.', '6 až 8 s: co mu nabízíte a čím se lišíte.', '8 až 18 s: ukázka, jak to vypadá v praxi.', '18 až 20 s: jedna věta, co má divák udělat.'])}
<h2>Co natočit, když nevíte, co natočit</h2>
{ul(['<b>Produkt nebo službu v akci</b>: 5 krátkých záběrů.', '<b>Lidi</b>: 3 záběry vás nebo týmu při práci.', '<b>Detaily</b>: 4 záběry zblízka.', '<b>Místo</b>: 3 záběry provozovny.', '<b>Před a po</b>: 2 dvojice, pokud vaše práce něco mění.', '<b>Zákazníka</b>: 1 až 3 krátké reakce, se souhlasem.'])}
<!--videa-->
<p>Až budete mít záběry, nahrajte je do Rekla. Sestříhá z nich reklamy podle těchto pravidel, ohodnotí je a napíše vám scénář na příští natáčení. Jak reklamu spustit, najdete v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Jaký telefon potřebuji?', 'Jakýkoli z posledních let. Rozdíl dělá světlo a zvuk, ne model telefonu.'),
     ('Mám dávat hudbu?', 'Tichý podkres ano, ale ne místo mluveného slova a ne naplno v první vteřině.'),
     ('Kolik záběrů natočit?', 'Na jednu reklamu stačí čtyři až šest dobrých záběrů. Na celou sadu verzí deset až dvacet.'),
     ('Musím mluvit do kamery?', 'Nemusíte, ale člověk, který mluví přirozeně, zvedal proklik u všech tří našich značek.')],
    videos=['tasker-auto', 'vouchery', 'magu-julie'], label='Jak natočit reklamu na mobil')

page(
    'hodnoceni-reklamy-zdarma',
    'Hodnocení reklamy a Reels zdarma: skóre a 3 opravy | Reklo',
    'Nahrajte reklamu nebo Reels a zdarma dostanete skóre a tři konkrétní opravy. Reklamu hodnotíme podle rozboru 90 reklam našich firem, Reels podle toho, co lidi udrží.',
    'Ohodnoťte svou reklamu nebo Reels zdarma',
    'Máte reklamu, která nejede, nebo Reels, který nikdo nevidí, a nevíte proč? Nahrajte ho a do pár minut uvidíte skóre a tři konkrétní opravy seřazené podle toho, jak moc pomůžou.',
    f'''<h2>Co dostanete</h2>
{ul(['<b>Skóre 0 až 100</b>: u reklamy, jestli lidi zastaví a přiměje je kliknout, u Reels, jestli ho dokoukají a pošlou dál.', '<b>Dílčí hodnocení</b>, ze kterého je vidět, co video brzdí nejvíc.', '<b>Tři opravy</b>, každá jedna konkrétní věta, co změnit.', 'Výsledek i e-mailem, ať se k němu můžete vrátit.'])}
<h2>Podle čeho hodnotíme reklamu</h2>
<p>Hodnocení stojí na stejných pravidlech, podle kterých Reklo stříhá reklamy. Vyčetli jsme je z kampaní Vista Resortu, Taskeru a Magu za přes 300 milionů korun, 90 videí jsme rozebrali do detailu. Díváme se na příběh, na člověka, který mluví, na jeden konkrétní přínos, téma, první vteřinu, kdy přijde nabídka, kolik je v obraze textu, na prostředí a světlo, zvuk na začátku, délku a konec. Podrobně je popisuje studie {link('co-prodava-ve-video-reklamach', 'co prodává ve video reklamách')}.</p>
<h2>Podle čeho hodnotíme Reels a TikTok</h2>
<p>Co funguje v reklamě, Reelsu často škodí. Proto má vlastní stupnici. Vyzkoušeli jsme ji naslepo na 240 videích ze Snapchatu, u kterého na rozdíl od Instagramu známe dobu sledování. Vybrali jsme je náhodně z třetiny, kterou lidé sledovali nejdéle, a z třetiny, kterou sledovali nejkratší dobu. Ze čtvrtiny s nejnižším skóre lidi udrželo 7 % videí, ze čtvrtiny s nejvyšším 80 %. Jak jsme to měřili, popisujeme v návodu, {link('jak-natocit-reels', 'jak natočit Reels')}.</p>
{REEL_RULES}
<h2>Podle čeho hodnotíme značkový reel</h2>
<p>Někdy nejde o zhlédnutí, ale o dojem. Takové video vyberte jako značkový reel. Díváme se na první obraz, světlo a barvy, rytmus, střídmost, na to, jestli v něm je člověk, místo a drobná událost, a jestli je poznat, čí to je.</p>
<h2>Jak to funguje</h2>
{ol(['Přihlásíte se e-mailem, heslo nepotřebujete.', 'Vyberete, jestli jde o reklamu, Reels, nebo značkový reel, a nahrajete video, nejvýš 3 minuty a 300 MB.', 'Do pár minut uvidíte skóre a opravy. Zdarma můžete ohodnotit tři videa.', 'Když budete chtít, Reklo z něj jedním kliknutím udělá lepší verzi. První máte zdarma.'])}
<h2>Co skóre neřekne</h2>
<p>Skóre hodnotí video. Výsledek kampaně ale závisí i na nabídce, cílení a rozpočtu a u Reels i na tom, komu ho Instagram ukáže jako prvnímu. Skóre vám řekne, kterým videem začít a co na něm opravit, ne kolik přesně prodáte nebo kolik lidí ho uvidí.</p>''',
    [('Je hodnocení opravdu zdarma?', 'Ano, tři videa zdarma a bez karty. Platíte až ve chvíli, kdy chcete, aby vám Reklo reklamy rovnou stříhalo.'),
     ('Co se stane s mým videem?', 'Necháme si ho nejvýš 7 dní, abyste z něj mohli jedním kliknutím udělat lepší verzi. Pak ho smažeme a zůstane jen výsledek.'),
     ('Můžu nechat ohodnotit reklamu konkurence?', 'Ano, hodnotíme jakékoli video do tří minut. Novou verzi si ale nechte udělat jen z vlastních záběrů.')],
    cta='score', label='Hodnocení reklamy a Reels zdarma')

page(
    'cim-delat-reklamni-videa',
    'Agentura, střihač, CapCut, nebo AI: čím dělat videa | Reklo',
    'Srovnání pěti cest k reklamnímu videu podle ceny, rychlosti a práce, která zůstane na vás. I s tím, kdy se vyplatí agentura a kdy Reklo není dobrá volba.',
    'Čím dělat reklamní videa: agentura, střihač, CapCut, nebo AI',
    'Cest k reklamnímu videu je dnes pět a každá se hodí někomu jinému. Srovnali jsme je podle ceny, rychlosti a toho, kolik práce zůstane na vás. A napsali jsme i to, kdy Reklo není dobrá volba.',
    f'''<h2>Rychlé srovnání</h2>
<div class="tw"><table><thead><tr><th scope="col">Cesta</th><th scope="col">Cena</th><th scope="col">Jak rychle</th><th scope="col">Co zbyde na vás</th></tr></thead><tbody>
<tr><th scope="row">Agentura nebo studio</th><td>32 000 až 59 000 Kč měsíčně za 4 až 12 krátkých videí i s natáčením</td><td>Dny až týdny</td><td>Zadání, natáčení podle pokynů, schvalování</td></tr>
<tr><th scope="row">Střihač na volné noze</th><td>1 500 až 2 500 Kč za krátké video</td><td>Dny</td><td>Nápady, výběr záběrů, připomínky</td></tr>
<tr><th scope="row">CapCut nebo Canva</th><td>Zdarma, v placené verzi stovky korun měsíčně</td><td>Hodiny vaší práce na jedno video</td><td>Všechno</td></tr>
<tr><th scope="row">AI generátor s umělými lidmi</th><td>Desítky až stovky dolarů měsíčně, zdarma většinou s vodoznakem</td><td>Minuty</td><td>Kontrola, jestli produkt vypadá jako ve skutečnosti</td></tr>
<tr class="us"><th scope="row">Reklo</th><td>Od 1 990 Kč měsíčně, první video zdarma bez vodoznaku</td><td>Minuty</td><td>Pár záběrů z telefonu nebo adresa webu</td></tr>
</tbody></table></div>
<p>Ceny studií a střihačů jsou z ceníků, které v prosinci 2026 zveřejňovaly {C.TRENDII_SPRAVA}, {C.LOOPSIDE} a {C.REELSVIDEO}. Podrobně to rozepisujeme v článku o tom, {link('kolik-stoji-reklamni-video', 'kolik stojí reklamní video')}.</p>
<h2>Kdy dává smysl agentura</h2>
<p>Když chcete jeden tým na strategii, natáčení, kampaně i vyhodnocení a máte na to rozpočet. Dobrá agentura vám ušetří přemýšlení. Počítejte s tím, že za tuhle cenu dostanete čtyři až dvanáct videí měsíčně, a zeptejte se, kolik různých konceptů to je. Pět obměn stejného videa vám toho o zákaznících moc neřekne.</p>
<h2>Kdy střihač</h2>
<p>Když máte hodně natočeného materiálu, víte přesně, co z něj chcete, a stačí vám pár videí měsíčně. Střihač stříhá, co mu zadáte. Vymyslet, čím video začne a co má prodat, zůstává na vás.</p>
<h2>Kdy CapCut nebo Canva</h2>
<p>Když vás to baví a máte čas. Šablony vypadají slušně, jen je má každý druhý. Nejvíc času stejně nezabere střih, ale rozhodnout, která věta nebo záběr má být první. To za vás šablona neudělá.</p>
<h2>Kdy AI generátor</h2>
<p>Když prodáváte produkt, který se nemění, potřebujete desítky verzí a nevadí vám, že ho ukazuje člověk, který neexistuje. Pro restauraci, hotel, salon nebo řemeslníka se to moc nehodí. Zákazník chce vidět vaše místo a vaše lidi, a pozná, když to nejsou oni.</p>
<h2>Kdy Reklo</h2>
<p>Když máte co ukázat, ale nemáte čas to stříhat ani vymýšlet. Nahrajete záběry z telefonu nebo napíšete adresu webu a dostanete reklamy, reels, karusely i příběhy z vlastního materiálu. Každý kus je jiný nápad, má skóre ještě před spuštěním a scénář, co natočit příště. Pravidla vychází z našich kampaní za přes 300 milionů korun, popsali jsme je v článku o tom, {link('co-prodava-ve-video-reklamach', 'co prodává ve video reklamách')}.</p>
<h2>Kdy Reklo není pro vás</h2>
{ul(['Chcete natáčecí štáb, herce a film na míru.', 'Potřebujete někoho, kdo vám povede rozpočet a nastaví kampaně. My děláme videa, spouštíte je vy nebo vaše agentura.', 'Chcete video s umělou postavou, která mluví místo vás. To schválně neděláme.', 'Nemáte čím natáčet ani web s fotkami.'])}
<h2>Na co se zeptat, než někam zadáte kartu</h2>
{ul(['<b>Chce zkouška zdarma kartu?</b> Pokud ano, poznamenejte si, kdy se strhne první platba.', '<b>Je video zdarma s vodoznakem?</b> S cizím logem ho do reklamy nedáte.', '<b>Co se stane s nevyužitými kredity?</b> Často propadnou na konci měsíce.', '<b>Jak se předplatné ruší?</b> V aplikaci, nebo musíte někomu psát?', '<b>Kolik stojí úprava?</b> Někde je každá další verze za nové kredity.'])}
<p>U Rekla to je takhle: kartu u zkoušky nechceme, vodoznak nedáváme, nevyužité tokeny přejdou do dalšího měsíce, pět úprav každého kusu je v ceně a předplatné zrušíte v aplikaci na dvě kliknutí.</p>''',
    [('Kolik stojí reklamní video od agentury?', 'Podle zveřejněných českých ceníků 4 900 až 8 500 Kč za jedno krátké video i s natočením. Měsíční balíčky i s natáčením vychází na 32 000 až 59 000 Kč.'),
     ('Je AI video dost dobré na reklamu?', 'Na jednoduchý produkt může být. U služeb, gastronomie a hotelů chtějí lidé vidět skutečné místo, proto si Reklo žádné záběry nevymýšlí a pracuje jen s vašimi videi a fotkami.'),
     ('Můžu Reklo kombinovat s agenturou?', 'Ano. Reklo dodá videa a agentura spravuje kampaně a rozpočet. Hotové kusy jí pošlete odkazem, schválit je může i bez účtu.'),
     ('Vyzkouším to bez placení?', 'Ano. První video a karusel jsou zdarma, bez karty a bez vodoznaku. Stačí adresa webu nebo pár záběrů z telefonu.')],
    videos=['vouchery', 'tasker-auto', 'magu-julie'], label='Agentura, střihač, CapCut, nebo AI', updated=NOVE)
