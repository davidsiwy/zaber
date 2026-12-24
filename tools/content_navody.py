from pages import page, ul, ol, link, RULES, REEL_RULES

PLANS = 'Plány začínají na 1 990 Kč měsíčně a první video je zdarma, bez karty.'

page(
    'jak-udelat-reklamu-na-facebooku',
    'Jak udělat reklamu na Facebooku krok za krokem (2026) | Reklo',
    'Návod, jak udělat reklamu na Facebooku: založení účtu, Správce reklam, cíl kampaně, rozpočet, publikum a video, které prodává. Bez agentury, z pohledu malé firmy.',
    'Jak udělat reklamu na Facebooku',
    'Reklamu na Facebooku si dnes malá firma zvládne nastavit sama za odpoledne. O výsledku přitom rozhodnou dvě věci: správný cíl kampaně a videa, která do ní dáte. Tady je obojí, krok za krokem.',
    f'''<h2>Co budete potřebovat</h2>
{ul(['<b>Facebookovou stránku firmy</b>. Reklama běží jménem stránky, ne vašeho osobního profilu.', '<b>Firemní portfolio v Meta Business Suite</b> (dříve Business Manager). Tam spravujete stránky, reklamní účty a přístupy kolegů.', '<b>Reklamní účet a platební kartu</b>. Meta strhává peníze průběžně podle útraty.', '<b>Meta Pixel nebo Conversions API na webu</b>, pokud chcete měřit nákupy a poptávky. Bez měření nevíte, která reklama prodává.', '<b>Tři až pět videí</b>. Ne jedno. Proč, vysvětlujeme níže.'])}
<h2>Propagovat příspěvek, nebo Správce reklam</h2>
<p>Tlačítko Propagovat příspěvek přímo na stránce je rychlé, ale umí málo: neumí pořádně cílit na nákupy a neumožní porovnat víc verzí reklamy vedle sebe. Na první zkoušku stačí. Pokud chcete z reklamy prodeje, používejte Správce reklam (Ads Manager).</p>
<h2>Nastavení ve Správci reklam krok za krokem</h2>
{ol(['<b>Cíl kampaně.</b> Vyberte podle toho, co chcete: Prodeje pro e-shop, Potenciální zákazníci pro poptávky a rezervace, Návštěvnost jen tehdy, když nemáte měření. Povědomí a Interakce přinášejí zhlédnutí, ne zákazníky.',
     '<b>Rozpočet.</b> Denní rozpočet na úrovni kampaně, aby Meta sama rozdělovala peníze mezi reklamy, které fungují. Na začátek stačí pár set korun denně.',
     '<b>Publikum.</b> Pro místní firmu nastavte lokalitu kolem provozovny. Zbytek nechte co nejširší. Algoritmus dnes najde kupující lépe než ručně zadané zájmy.',
     '<b>Umístění.</b> Nechte automatická umístění (Advantage+). Reklama poběží ve feedu, v Reels i ve Stories na Facebooku a Instagramu.',
     '<b>Reklama.</b> Nahrajte video ve formátu 9:16 a k tomu verzi 4:5 do feedu. Napište krátký text a vyberte tlačítko, třeba Rezervovat nebo Nakoupit.',
     '<b>Víc verzí.</b> Do jedné sady dejte tři až pět různých videí. Po několika dnech uvidíte, které mají nejnižší cenu za výsledek.'])}
<h2>Co rozhodne o výsledku</h2>
<p><b>Správný cíl kampaně.</b> Tohle byl v našich datech největší rozdíl ze všech. U jednoho e-shopu jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi nastavenými na přidání do košíku. Nákup z těch druhých vyšel pětkrát dráž, i když šlo o stejné zboží. Meta najde přesně ty lidi, o které si řeknete. Proto nastavte rovnou nákup, rezervaci nebo poptávku.</p>
<p><b>Víc různých videí.</b> Cenu nákupu Meta mezi videi v jedné kampani srovnává. Lepší video tedy nepoznáte podle levnějšího nákupu, ale podle toho, kolik peněz do něj Meta dokáže pustit, než začne zdražovat. Slabé se zastaví na pár korunách. Pouštějte tři až pět různých videí a přidávejte další.</p>
<p><b>Co je ve videu.</b> Meta dnes cílí sama a podle videa pozná, komu reklamu ukázat. V kampaních Vista Resortu, Taskeru a Magu za přes 300 milionů korun se u nejsilnějších videí opakovalo deset věcí:</p>
{RULES}
<!--videa-->
<h2>Jak poznat, že reklama funguje</h2>
{ul(['<b>Cena za výsledek</b>: kolik stojí jedna poptávka, rezervace nebo nákup. To je jediné číslo, které opravdu sledujte.', '<b>Míra prokliku (CTR)</b>: kolik lidí z těch, co reklamu viděli, kliklo. Nízká míra prokliku většinou znamená slabý začátek videa.', '<b>Udržení prvních tří vteřin</b>: jestli video lidi vůbec zastaví.', '<b>Frekvence</b>: kolikrát reklamu viděl jeden člověk. Když roste nad tři čtyři a cena za výsledek stoupá, potřebujete nové video.'])}
<p>Meta potřebuje po spuštění čas, než se naučí, komu reklamu ukazovat. Během prvních dnů reklamy neupravujte. Měňte je až podle výsledků za několik dní.</p>
<h2>Nejčastější chyby</h2>
{ul(['Jedno video, které běží celý měsíc.', 'Cíl Interakce nebo Povědomí, když chcete prodávat.', 'Úzké publikum poskládané z deseti zájmů.', 'Video vodorovně, které se v telefonu zmenší na proužek.', 'Logo a hlasitá hudba v první vteřině.', 'Změny reklamy každý den, takže se algoritmus nestihne nic naučit.'])}
<p>Kolik to celé stojí, rozepisujeme v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku')}. Pokud nechcete stříhat sami, Reklo z vašich záběrů udělá několik verzí reklamy naráz a každou ohodnotí podle dat z našich kampaní.</p>''',
    [('Kolik stojí reklama na Facebooku?', 'Rozpočet si určujete sami, začít jde s pár stovkami korun denně. Cena za zákazníka se liší podle oboru a hlavně podle kvality videa.'),
     ('Je lepší propagovat příspěvek, nebo použít Správce reklam?', 'Na prodeje a poptávky Správce reklam. Propagace příspěvku je jednodušší, ale neumí porovnat víc verzí a cílit na nákupy.'),
     ('Jak dlouho trvá, než reklama začne fungovat?', 'Počítejte s několika dny, než se Meta naučí, komu reklamu ukazovat. Do té doby reklamy neupravujte.'),
     ('Kolik verzí reklamy mám mít?', 'Tři až pět různých videí v jedné sadě. Meta pak dá víc peněz těm, které fungují.'),
     ('Potřebuji agenturu?', 'Na nastavení ne. Agenturu firmy většinou platí kvůli videím. Ta dnes zvládnete z telefonu a s Reklem.')],
    videos=['vouchery', 'tasker-auto', 'magu-julie'], label='Jak udělat reklamu na Facebooku')

page(
    'reklama-na-instagramu',
    'Reklama na Instagramu: jak ji spustit a co do ní natočit | Reklo',
    'Jak udělat reklamu na Instagramu pro firmu: propagace přímo v aplikaci, nebo Správce reklam, formáty Reels a Stories, rozpočet a video, které prodává.',
    'Reklama na Instagramu pro firmy',
    'Reklama na Instagramu se nastavuje ve stejném Správci reklam jako na Facebooku. Rozdíl je v tom, co lidi na Instagramu zastaví. Tady je, jak reklamu spustit a jak natočit video, které na Instagramu prodává.',
    f'''<h2>Dva způsoby, jak reklamu spustit</h2>
{ul(['<b>Tlačítko Propagovat přímo v aplikaci Instagram.</b> U příspěvku nebo Reelsu zvolíte cíl, publikum, rozpočet a délku. Hotovo za dvě minuty. Hodí se na podporu příspěvku, který už organicky funguje.', '<b>Správce reklam od Mety.</b> Stejný nástroj jako pro Facebook. Umí měřit nákupy a poptávky a porovnávat víc verzí reklamy. Pro prodej je to správná volba.'])}
<p>Pro obojí potřebujete profesionální účet na Instagramu (firemní nebo tvůrce) a pro Správce reklam ještě propojení Instagramu s firemním portfoliem v Meta Business Suite.</p>
<h2>Kde se reklama na Instagramu zobrazuje</h2>
{ul(['<b>Reels</b>: video na celou obrazovku, 9:16. Dnes nejsilnější místo pro video reklamy.', '<b>Stories</b>: také 9:16, mezi příběhy lidí, které člověk sleduje.', '<b>Feed</b>: mezi příspěvky. Video ve formátu 4:5 zabere víc místa než čtverec.', '<b>Prozkoumat</b>: mezi doporučeným obsahem.'])}
<p>Nejjednodušší je připravit každé video ve dvou formátech, 9:16 a 4:5, a nechat Metu umístění vybírat automaticky. Reklo oba formáty dělá rovnou.</p>
<h2>Co na Instagramu zastaví palec</h2>
<p>Na Instagramu lidé scrollují rychleji než kdekoli jinde. Reklama, která vypadá jako reklama, má jednu vteřinu. Reklama, která vypadá jako obyčejný Reels od člověka, má víc času. Proto na Instagramu tolik platí pravidla, která se nám opakovala ve všech kampaních:</p>
{RULES}
<!--videa-->
<h2>Kolik dát do reklamy na Instagramu</h2>
<p>Rozpočet určujete sami a začít jde s pár stovkami korun denně. Důležitější než výše rozpočtu je mít víc verzí videa, aby bylo s čím porovnávat. Podrobně to rozebíráme v článku o tom, {link('kolik-stoji-reklama-na-facebooku', 'kolik stojí reklama na Facebooku a Instagramu')}.</p>
<h2>Organický obsah a reklama</h2>
<p>Reklama funguje lépe, když profil žije. Člověk, který na reklamu klikne, se často podívá na profil, a když tam najde poslední příspěvek z loňska, odejde. Pár Reelsů týdně stačí. Jak je natáčet, popisujeme v návodu, {link('jak-natocit-reels', 'jak natočit Reels pro firmu')}.</p>''',
    [('Kolik stojí reklama na Instagramu?', 'Rozpočet si určujete sami, začít jde s pár stovkami korun denně. Cena za zákazníka záleží hlavně na kvalitě videa.'),
     ('Potřebuji kvůli reklamě na Instagramu i Facebook?', 'Pro propagaci přímo v aplikaci ne. Pro Správce reklam ano, protože se reklamy spravují přes Meta Business Suite.'),
     ('Jaký formát videa použít?', 'Na výšku 9:16 pro Reels a Stories a 4:5 pro feed.'),
     ('Jak dlouhá má být reklama na Instagramu?', 'Podle našich dat 12 až 25 vteřin. Reels na profil může být i delší, když se v něm pořád něco děje.')],
    videos=['magu-nikola', 'tasker-recenze', 'vecirek'], label='Reklama na Instagramu')

page(
    'jak-natocit-reels',
    'Jak natočit Reels pro firmu: co lidi udrží, změřeno | Reklo',
    'Jak natočit Reels pro firmu telefonem. Z dat dvou tisíc videí a 92 tisíc popisků malých firem: co lidi udrží, co je pověra a co psát do popisku.',
    'Jak natočit Reels pro firmu',
    'Reels není krátká reklama. Reklama má prodat, Reels má cizí člověk dokoukat a někomu poslat. Změřili jsme na tisících krátkých videí, co lidi opravdu udrží, a co je jen pověra.',
    f'''<h2>Jak jsme to zjišťovali</h2>
<p>Prošli jsme čtyři zdroje a u žádného nerozhodovalo, kolik má kdo sledujících:</p>
{ul(['<b>2 469 krátkých videí, u kterých víme, jak dlouho se na ně lidé opravdu dívali.</b> Počítač v nich změřil střihy, délku, světlo, barvy, pohyb, zvuk, co je vidět a jak hezky. 240 náhodně vybraných z nich jsme obodovali jedno po druhém naslepo, bez znalosti výsledku.', '<b>119 videí jedenácti malých firem</b> z TikToku: jejich trháky proti jejich běžným videím.', '<b>92 242 příspěvků od 4 271 místních firem</b>: co udělá popisek. Každou firmu jsme srovnali jen s ní samotnou.', '<b>21 535 příspěvků z hotelů a wellness</b>: co lidé posílají a co si ukládají.'])}
<h2>Co lidi udrží</h2>
{REEL_RULES}
<table><thead><tr><th>Kolik videí lidi udrželo</th><th>Když ano</th><th>Když ne</th></tr></thead><tbody>
<tr><td>Od začátku je na co čekat</td><td>79 %</td><td>22 %</td></tr>
<tr><td>Je tam krátký titulek</td><td>77 %</td><td>28 %</td></tr>
<tr><td>Něco je slyšet hned od první vteřiny</td><td>63 %</td><td>36 %</td></tr>
</tbody></table>
<p class="note">Udrželo znamená, že video patřilo do třetiny s nejdelší dobou sledování, ne do třetiny s nejkratší. Kdyby na tom nezáleželo, vyšlo by všude zhruba 50 %. Zvuk je změřený na 2 469 videích, první dva řádky na 240.</p>
<h2>Ukazujte, jak věc vzniká, ne hotovou</h2>
<p>Největší rozdíl, který máte v ruce i s obyčejným telefonem, je v tom, co natočíte:</p>
<table><thead><tr><th>Co je vidět</th><th>Kolik videí lidi udrželo</th></tr></thead><tbody>
<tr><td>Dílna, stavba, řemeslo</td><td>73 %</td></tr>
<tr><td>Před a po</td><td>65 %</td></tr>
<tr><td>Vaření, ruce v kuchyni</td><td>60 %</td></tr>
<tr><td>Úklid</td><td>60 %</td></tr>
<tr><td>Hotový interiér</td><td>48 %</td></tr>
<tr><td>Hotové jídlo zblízka</td><td>37 %</td></tr>
<tr><td>Selfie</td><td>29 %</td></tr>
<tr><td>Krajina a výhledy</td><td>23 %</td></tr>
</tbody></table>
<p class="note">Videa roztřídil počítač podle obrazu. V každém řádku je jich 41 až 84, berte to tedy jako směr, ne jako přesné číslo.</p>
<h2>Hezké video a video, které lidi udrží, jsou dvě různé věci</h2>
<p>Z nejhezčí pětiny videí lidi udrželo 35 %, z té nejméně hezké 63 %. Obyčejný obraz se silným dějem udržel lidi v 18 videích z 20, hezké záběry bez děje ani v jednom z 11. Neznamená to, že máte točit ošklivě. Znamená to, že krása děj nenahradí a že si předem musíte říct, co od videa chcete.</p>
<h2>Když jste místo, kam se chodí</h2>
<p>Hotel, wellness, restaurace, kavárna nebo sál má na šíření nejjednodušší cestu: tip, kam jít. V příspěvcích z hotelů a wellness lidé posílali tipy typu „skryté místo“ skoro třikrát častěji než ostatní (7 z tisíce zhlédnutí proti 2,4) a ukládali si je skoro dvakrát častěji. Bylo jich 82, berte to jako směr.</p>
{ol(['První obraz je ten nejsilnější, co máte, nejlíp s člověkem v něm.', 'K němu jedna krátká věta, kterou by cizí člověk nečekal: „Tahle kavárna je v bývalé lékárně.“', 'Potom čtyři až šest záběrů po dvou vteřinách. Každý ukáže další věc, kterou si tam člověk užije.', 'Na konci jméno a město, ať lidé vědí, kam jet.'])}
<h2>Nic nehrajte</h2>
<p>Vymyšlený rozhovor napsaný přes hezké záběry („Zákazník: Dělá to divný zvuk. My: To je motor.“) pozná každý a je to trapné. To samé platí pro vtip, který se v záběru neděje. Napište jednu pravdivou větu o tom, co je opravdu vidět, a zbytek nechte na obrazu. Vtipné video vznikne, jen když se něco vtipného opravdu stalo.</p>
<h2>Na čem skoro nezáleží</h2>
<p>Na počtu střihů, na délce do minuty, na světle ani na barvách. Videa bez jediného střihu lidi udržela v 47 %, videa s osmi a víc střihy v 56 %. Sedmivteřinová i padesátivteřinová vyšla skoro stejně. Rychlý střih ani drahá kamera tedy děj nenahradí.</p>
<h2>Proč se jedno video rozjede a druhé ne</h2>
<p>To, jestli lidé video dokoukají, jde poznat předem dobře. To, jestli zrovna tohle uvidí tisíc, nebo milion lidí, skoro ne. Když jsme srovnali trháky jedenácti malých firem s jejich běžnými videi, silný začátek a důvod poslat video dál pomáhaly jen o něco, zbytek byla náhoda. Proto točte pravidelně a nesuďte podle jednoho videa.</p>
<h2>Co psát do popisku</h2>
<p>Stejná firma měla o pětinu míň zhlédnutí, když v popisku vyzývala k reakci („napište“, „označte“), o šestinu míň, když byl popisek delší než 220 znaků, a o osminu míň, když nabízel slevu nebo akci. Otázka nepomáhala ani neškodila. Pomohla konkrétní rada: o osminu víc zhlédnutí a o pětinu víc uložení. Do popisku tedy patří jedna krátká věta, která k videu něco přidá. Adresu a odkaz mají lidé na vašem profilu.</p>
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
<h2>Jak s tím pomůže Reklo</h2>
<p>Nahrajete záběry z telefonu a napíšete pár vět o firmě. Reklo z nich udělá Reels podle těchto pravidel, reklamy podle pravidel pro reklamu a ke každému natáčení scénář, co natočit příště. Hotový Reels, který už máte, vám ohodnotí zdarma na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení zdarma')}.</p>''',
    [('Jak dlouhý má být Reels?', 'Podle děje. Tip na místo nebo jedna odpověď 10 až 20 vteřin, rada nebo celý postup s hlasem 25 až 70 vteřin. Na délce samotné skoro nezáleží: videa do sedmi vteřin lidi udržela v 43 %, videa mezi půl minutou a minutou v 55 %.'),
     ('Jak často dávat Reels?', 'Dva až tři týdně stačí, pokud jsou pravidelné. Jeden s jasným důvodem, proč ho poslat dál, udělá víc než pět hezkých záběrů.'),
     ('Musím do Reelsu dávat trendovou hudbu?', 'Ne. Důležitější je, aby byl zvuk slyšet hned od první vteřiny. A sestřih záběrů na hudbu bez děje lidé přejedou, ať hraje cokoliv.'),
     ('Můžu Reels použít jako reklamu?', 'Můžete ho propagovat, aby ho vidělo víc lidí. Na prodej je ale lepší samostatná reklama, řídí se jinými pravidly.')],
    videos=['tasker-detaily', 'magu-julie'], label='Jak natočit Reels pro firmu', updated='2026-12-22')

page(
    'reklama-na-tiktoku',
    'Reklama na TikToku pro firmy: jak začít a co natočit | Reklo',
    'Jak udělat reklamu na TikToku pro malou firmu: TikTok Ads Manager, Spark Ads, formát videa a co natočit, aby reklama nevypadala jako reklama.',
    'Reklama na TikToku pro firmy',
    'TikTok už dávno není jen pro teenagery a reklama na něm může být levný způsob, jak oslovit nové zákazníky. Platí tu ale jedno pravidlo silněji než kdekoli jinde: co vypadá jako reklama, lidé okamžitě přeskočí.',
    f'''<h2>Jak reklamu na TikToku spustit</h2>
{ul(['<b>TikTok Ads Manager</b> na ads.tiktok.com. Založíte reklamní účet, nastavíte cíl, rozpočet, publikum a nahrajete video. Princip je podobný jako u Mety.', '<b>Spark Ads</b>: propagace příspěvku, který už máte na profilu. Reklama pak vypadá jako běžný TikTok a lajky a komentáře se počítají k příspěvku.', '<b>Propagace přímo v aplikaci</b> (Promote): nejjednodušší, hodí se na zvýšení dosahu, ne na prodej.'])}
<p>Pro měření nákupů a poptávek nainstalujte na web TikTok Pixel. Bez něj TikTok neví, komu má reklamu ukazovat, aby prodávala.</p>
<h2>Čím se TikTok liší od Instagramu</h2>
{ul(['Lidé jsou zvyklí na neuhlazená videa z telefonu. Vyleštěná reklama tu vyčnívá v tom špatném smyslu.', 'Zvuk hraje větší roli. Většina lidí kouká se zvukem.', 'Rozhoduje první vteřina ještě víc než na Instagramu.', 'Funguje mluvení přímo do kamery, jako byste natáčeli kamarádovi.'])}
<h2>Co natočit</h2>
<p>Na TikToku platí stejná pravidla, která jsme vyčetli z kampaní za přes 300 milionů korun na Facebooku a Instagramu. Jen ještě silněji:</p>
{RULES}
<!--videa-->
<h2>Pro koho TikTok dává smysl</h2>
<p>TikTok je silný u produktů, které se dají ukázat vizuálně a koupit rychle: e-shopy, jídlo, kosmetika, služby s výraznou proměnou. U místních služeb pro starší zákazníky bývá lepší začít na Facebooku a Instagramu, viz návod, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Kolik stojí reklama na TikToku?', 'Rozpočet si určujete sami. TikTok ale vyžaduje vyšší minimální denní rozpočet než Meta, takže počítejte s vyšším startem.'),
     ('Jaký formát videa použít?', 'Na výšku 9:16, ideálně 12 až 25 vteřin.'),
     ('Můžu použít stejné video jako na Instagram?', 'Ano, pokud nevypadá jako reklama. Video z telefonu s člověkem, který mluví, funguje na obou.')],
    videos=['tasker-auto', 'magu-nikola'], label='Reklama na TikToku')

page(
    'strih-videa-pro-firmy',
    'Střih videa pro firmy: sám, střihač, nebo AI? | Reklo',
    'Jak sestříhat reklamní video pro firmu: sám v telefonu, se střihačem, nebo s AI. Srovnání času, ceny a výsledku a na co si při střihu reklamy dát pozor.',
    'Střih videa pro firmy',
    'Záběry z telefonu má dnes každá firma. Problém je, kdo je sestříhá. Na výběr jsou tři cesty: sám v aplikaci, střihač, nebo AI. Každá má jinou cenu, jiný čas a jiný výsledek.',
    f'''<h2>Tři způsoby, jak k sestříhanému videu přijít</h2>
<table><thead><tr><th>Způsob</th><th>Čas</th><th>Cena</th><th>Na co pozor</th></tr></thead><tbody>
<tr><td>Sám v aplikaci (CapCut, InShot, střih v telefonu)</td><td>hodina až dvě na video</td><td>zdarma až stovky korun měsíčně</td><td>Stříháte podle citu. Nevíte, co bude prodávat.</td></tr>
<tr><td>Střihač na volné noze</td><td>dny</td><td>obvykle od 1 500 Kč za krátké video</td><td>Pár videí měsíčně, zadání vysvětlujete pořád dokola.</td></tr>
<tr><td>Reklo</td><td>pár minut</td><td>od 1 990 Kč měsíčně za celý plán</td><td>Pracuje jen s tím, co natočíte. Z ničeho nic nevygeneruje.</td></tr>
</tbody></table>
<h2>Co dělá střih reklamy jiným než střih videa</h2>
<p>Hezky sestříhané video a video, které prodává, nejsou totéž. Střih reklamy má jiný cíl: zastavit člověka, který scrolluje, a během patnácti vteřin ho dovést k akci. Proto se reklama stříhá podle jiných pravidel než video na svatbu nebo na YouTube.</p>
{RULES}
<h2>Jak AI střih funguje v Reklu</h2>
{ol(['Nahrajete záběry z telefonu. Nic nemusíte třídit.', 'Napíšete pár vět o firmě a o tom, co chcete prodat.', 'Reklo vybere nejsilnější místa, vystřihne pauzy a přeřeky, dá nejsilnější záběr na začátek a přidá titulky.', 'Každou verzi ohodnotí podle dat z našich kampaní a stříhá znovu, dokud nemá nejlepší skóre, jaké z vašich záběrů jde.', 'Dostanete reklamy ve formátech 9:16 a 4:5, posty s popisky a scénář, co natočit příště.'])}
<p class="note">Reklo nevymýšlí lidi ani prostředí. Všechno je z vašich záběrů, takže v reklamě je pořád vaše firma a vaši lidé.</p>
<!--videa-->
<h2>Kdy se vyplatí stříhat sám</h2>
<p>Pokud děláte jedno video měsíčně a máte na to čas, aplikace v telefonu stačí. Držte se pravidel výše a před spuštěním si video nechte zdarma ohodnotit na stránce {link('hodnoceni-reklamy-zdarma', 'hodnocení reklamy zdarma')}.</p>''',
    [('Jaký program na střih videa je nejlepší?', 'Pro firmy, které stříhají samy, stačí aplikace v telefonu. Rozdíl ve výsledku nedělá program, ale to, podle jakých pravidel stříháte.'),
     ('Umí AI sestříhat reklamu?', 'Ano, pokud má dobré záběry a ví, co v reklamách prodává. Reklo stříhá podle dat z kampaní za přes 300 milionů korun.'),
     ('Kolik stojí střih reklamního videa?', 'U střihače obvykle od 1 500 Kč za krátké video. ' + PLANS)],
    videos=['vouchery', 'tasker-detaily'], label='Střih videa pro firmy')

page(
    'jak-natocit-reklamu-na-mobil',
    'Jak natočit reklamu na mobil: 10 pravidel a scénář | Reklo',
    'Jak natočit na telefon reklamní video, které prodává. Pravidla z kampaní za 300 milionů korun: začátek, mluvící člověk, nabídka, světlo a scénář.',
    'Jak natočit reklamu na mobil',
    'Na reklamu, která prodává, nepotřebujete štáb. Potřebujete telefon, deset minut a vědět, co natočit. Tahle pravidla jsme vyčetli z kampaní Vista Resortu, Taskeru a Magu, do kterých šlo přes 300 milionů korun.',
    f'''<h2>Proč reklama z telefonu prodává víc než drahá produkce</h2>
<p>Lidé na sociálních sítích sledují lidi, ne reklamy. Video, které vypadá jako příspěvek od člověka, má víc času, než ho divák odscrolluje. Vyleštěná produkce v našich datech působila jako reklama a prodávala méně. To je dobrá zpráva: nejlepší reklamu natočíte sami.</p>
<h2>Deset pravidel, která v našich datech prodávala</h2>
{RULES}
<h2>Technika: co nastavit na telefonu</h2>
{ul(['Točte na výšku, formát 9:16. Na šířku se reklama na Instagramu a TikToku zmenší na proužek.', 'Otřete čočku. Mastný otisk je nejčastější důvod rozmazaného videa.', 'Stoupněte si čelem k oknu, ne zády. Denní světlo zepředu je nejlevnější osvětlení.', 'Mikrofon blízko pusy. Klidně levný klopový mikrofon, zvuk je důležitější než obraz.', 'Zamkněte expozici a ostření ťuknutím a podržením na displeji, ať obraz neskáče.', 'Každý záběr pět až deset vteřin a pár vteřin navíc před a po. Při stříhání se hodí.'])}
<h2>Jednoduchý scénář na 20 vteřin</h2>
{ol(['0 až 1 s: detail v pohybu, potichu.', '1 až 6 s: člověk řekne problém nebo situaci, kterou zákazník zná.', '6 až 8 s: co mu nabízíte a čím se lišíte.', '8 až 18 s: ukázka, jak to vypadá v praxi.', '18 až 20 s: jedna věta, co má divák udělat.'])}
<h2>Co natočit, když nevíte, co natočit</h2>
{ul(['<b>Produkt nebo službu v akci</b>: 5 krátkých záběrů.', '<b>Lidi</b>: 3 záběry vás nebo týmu při práci.', '<b>Detaily</b>: 4 záběry zblízka.', '<b>Místo</b>: 3 záběry provozovny.', '<b>Před a po</b>: 2 dvojice, pokud vaše práce něco mění.', '<b>Zákazníka</b>: 1 až 3 krátké reakce, se souhlasem.'])}
<!--videa-->
<p>Až záběry máte, nahrajte je do Rekla. Sestříhá z nich reklamy podle těchto pravidel, ohodnotí je a napíše vám scénář na příští natáčení. Jak reklamu spustit, najdete v návodu, {link('jak-udelat-reklamu-na-facebooku', 'jak udělat reklamu na Facebooku')}.</p>''',
    [('Jaký telefon potřebuji?', 'Jakýkoli z posledních let. Rozdíl dělá světlo a zvuk, ne model telefonu.'),
     ('Mám dávat hudbu?', 'Tichý podkres ano, ale ne místo mluveného slova a ne naplno v první vteřině.'),
     ('Kolik záběrů natočit?', 'Na jednu reklamu stačí čtyři až šest dobrých záběrů. Na celou sadu verzí deset až dvacet.'),
     ('Musím mluvit do kamery?', 'Nemusíte, ale člověk, který mluví přirozeně, zvedal proklik ve všech našich značkách.')],
    videos=['tasker-auto', 'vouchery', 'magu-julie'], label='Jak natočit reklamu na mobil')

page(
    'jak-dlouhe-ma-byt-reklamni-video',
    'Jak dlouhé má být reklamní video: délky, které prodávaly | Reklo',
    'Ideální délka reklamního videa a postu na Instagram, Facebook a TikTok podle dat z kampaní za přes 300 milionů korun. Kdy říct nabídku, jak začít a jak skončit.',
    'Jak dlouhé má být reklamní video',
    'Krátké video není automaticky lepší. Musí být dost dlouhé, aby stihlo říct problém, nabídku a ukázat ji, a dost krátké, aby ho lidé dokoukali. V našich kampaních se ustálila jasná čísla.',
    f'''<h2>Délky, které u nás fungovaly</h2>
<table><thead><tr><th>Typ videa</th><th>Délka</th></tr></thead><tbody>
<tr><td>Reklama na Facebook, Instagram, TikTok</td><td>12 až 25 vteřin</td></tr>
<tr><td>Reels a TikTok na profil: tip na místo nebo jedna odpověď</td><td>10 až 20 vteřin</td></tr>
<tr><td>Reels a TikTok na profil: rada nebo celý postup s hlasem</td><td>25 až 70 vteřin</td></tr>
<tr><td>Kdy v reklamě zazní nabídka nebo cena</td><td>zhruba v 6. až 8. vteřině</td></tr>
<tr><td>První vteřina reklamy</td><td>detail v pohybu nebo člověk uprostřed děje, potichu a bez loga</td></tr>
</tbody></table>
<h2>Proč ne kratší</h2>
<p>Šestivteřinová reklama nestihne příběh s posunem. Divák uvidí produkt, ale nedozví se, proč by ho měl chtít. Nejvíc nákupů přinášela videa, která měla čas ukázat situaci, změnu a výsledek. Příběh s posunem byl v našich datech nejsilnější faktor ze všech.</p>
<h2>Proč ne delší</h2>
<p>Po půl minutě většina lidí odchází. Co se nevejde do 25 vteřin, patří do druhé reklamy s jiným úhlem, ne do delšího videa. Delší video má smysl jen pro lidi, kteří vás už znají, třeba v remarketingu.</p>
<h2>Jak rozdělit 20 vteřin</h2>
{ol(['0 až 1 s: detail v pohybu, potichu.', '1 až 6 s: situace nebo problém.', '6 až 8 s: nabídka.', '8 až 18 s: ukázka.', '18 až 20 s: výzva k akci.'])}
<h2>Pravidla, která platí bez ohledu na délku</h2>
{RULES}
<!--videa-->''',
    [('Jak dlouhá má být reklama na Instagram?', 'Podle našich dat 12 až 25 vteřin.'),
     ('Jak dlouhý má být Reels na profil?', 'Tip na místo nebo jedna odpověď 10 až 20 vteřin, rada nebo celý postup s hlasem 25 až 70 vteřin.'),
     ('Platí to i pro TikTok?', 'U reklam ano, stejný rozsah. Formát 9:16 a začátek, který diváka nenutí okamžitě scrollovat dál.'),
     ('Kdy říct cenu?', 'Až po problému, zhruba v šesté až osmé vteřině.'),
     ('Jak dlouhá může být reklama na Facebooku technicky?', 'Meta povoluje i mnohem delší videa. To, že můžete, ale neznamená, že se to vyplatí.')],
    videos=['tasker-detaily', 'novorocni'], label='Jak dlouhé má být reklamní video', updated='2026-12-22')

page(
    'hodnoceni-reklamy-zdarma',
    'Hodnocení reklamy a Reels zdarma: skóre a 3 opravy | Reklo',
    'Nahrajte reklamu nebo Reels a zdarma dostanete skóre a tři konkrétní opravy. Reklamu měříme podle kampaní za 300 milionů korun, Reels podle sdílení.',
    'Ohodnoťte svou reklamu nebo Reels zdarma',
    'Máte reklamu, která nejede, nebo Reels, který nikdo nevidí, a nevíte proč? Nahrajte ho a do pár minut uvidíte skóre a tři konkrétní opravy seřazené podle toho, jak moc pomůžou.',
    f'''<h2>Co dostanete</h2>
{ul(['<b>Skóre 0 až 100</b>: u reklamy jak bude prodávat, u Reels jestli ho lidé dokoukají a pošlou dál.', '<b>Dílčí hodnocení</b>, ze kterého je vidět, co video brzdí nejvíc.', '<b>Tři opravy</b>, každá jedna konkrétní věta, co změnit.', 'Výsledek i e-mailem, ať se k němu můžete vrátit.'])}
<h2>Podle čeho hodnotíme reklamu</h2>
<p>Hodnocení stojí na stejných pravidlech, podle kterých Reklo stříhá reklamy. Vyčetli jsme je z kampaní Vista Resortu, Taskeru a Magu:</p>
{RULES}
<h2>Podle čeho hodnotíme Reels a TikTok</h2>
<p>Co prodává v reklamě, Reelsu škodí. Proto má vlastní stupnici. Vyzkoušeli jsme ji naslepo na 240 náhodných videích, u kterých víme, jak dlouho se na ně lidé opravdu dívali: ze čtvrtiny s nejnižším skóre lidi udrželo 7 % videí, ze čtvrtiny s nejvyšším 80 %. Jak jsme to měřili, popisujeme v návodu, {link('jak-natocit-reels', 'jak natočit Reels')}.</p>
{REEL_RULES}
<h2>Podle čeho hodnotíme značkový reel</h2>
<p>Někdy nejde o zhlédnutí, ale o dojem. Takové video vyberte jako značkový reel. Díváme se na první obraz, světlo a barvy, rytmus, střídmost, na to, jestli v něm je člověk, místo a drobná událost, a jestli je poznat, čí to je.</p>
<h2>Jak to funguje</h2>
{ol(['Přihlásíte se e-mailem, heslo nepotřebujete.', 'Vyberete, jestli jde o reklamu, Reels, nebo značkový reel, a nahrajete video, nejvýš 3 minuty a 300 MB.', 'Do pár minut uvidíte skóre a opravy. Zdarma můžete ohodnotit tři videa.', 'Když budete chtít, Reklo z něj jedním kliknutím udělá lepší verzi. První máte zdarma.'])}
<h2>Co skóre neřekne</h2>
<p>Skóre hodnotí video. Výsledek kampaně ale závisí i na nabídce, cílení a rozpočtu a u Reels i na tom, komu ho Instagram ukáže jako prvnímu. Skóre vám řekne, kterým videem začít a co na něm opravit, ne kolik přesně prodáte nebo kolik lidí ho uvidí.</p>''',
    [('Je hodnocení opravdu zdarma?', 'Ano, tři videa zdarma a bez karty. Platíte až ve chvíli, kdy chcete, aby vám Reklo reklamy rovnou stříhalo.'),
     ('Co se stane s mým videem?', 'Necháme si ho nejvýš 7 dní, abyste z něj mohli jedním kliknutím udělat lepší verzi. Pak ho smažeme a zůstane jen výsledek.'),
     ('Můžu nechat ohodnotit reklamu konkurence?', 'Technicky ano, hodnotíme jakékoli video do tří minut.')],
    cta='score', label='Hodnocení reklamy a Reels zdarma')

page(
    'cim-delat-reklamni-videa',
    'Agentura, střihač, CapCut, nebo AI: čím dělat videa | Reklo',
    'Srovnání pěti cest k reklamnímu videu podle ceny, rychlosti a práce, která zůstane na vás. I s tím, kdy se vyplatí agentura a kdy Reklo není dobrá volba.',
    'Čím dělat reklamní videa: agentura, střihač, CapCut, nebo AI',
    'Cest k reklamnímu videu je dnes pět a každá se hodí někomu jinému. Srovnali jsme je podle ceny, rychlosti a toho, kolik práce zůstane na vás. A napsali jsme i to, kdy Reklo není dobrá volba.',
    f'''<h2>Rychlé srovnání</h2>
<div class="tw"><table><thead><tr><th scope="col">Cesta</th><th scope="col">Cena</th><th scope="col">Jak rychle</th><th scope="col">Co zbyde na vás</th></tr></thead><tbody>
<tr><th scope="row">Agentura nebo studio</th><td>Zhruba 40 000 Kč měsíčně za 8 krátkých videí, kolem 70 000 Kč za 20</td><td>Dny až týdny</td><td>Zadání, natáčení podle pokynů, schvalování</td></tr>
<tr><th scope="row">Střihač na volné noze</th><td>Od 1 500 Kč za krátké video</td><td>Dny</td><td>Nápady, výběr záběrů, připomínky</td></tr>
<tr><th scope="row">CapCut nebo Canva</th><td>Zdarma, v placené verzi stovky korun měsíčně</td><td>Hodiny vaší práce na jedno video</td><td>Všechno</td></tr>
<tr><th scope="row">AI generátor s umělými lidmi</th><td>Desítky až stovky dolarů měsíčně, zdarma většinou s vodoznakem</td><td>Minuty</td><td>Kontrola, jestli produkt vypadá jako ve skutečnosti</td></tr>
<tr class="us"><th scope="row">Reklo</th><td>Od 1 990 Kč měsíčně, první video zdarma bez vodoznaku</td><td>Minuty</td><td>Pár záběrů z telefonu nebo adresa webu</td></tr>
</tbody></table></div>
<p>Ceny studií a střihačů jsou z veřejných českých ceníků v prosinci 2026, u studií pro případ, že si záběry natočíte sami. S natáčením je to víc. Podrobně to rozepisujeme v článku o tom, {link('kolik-stoji-reklamni-video', 'kolik stojí reklamní video')}.</p>
<h2>Kdy dává smysl agentura</h2>
<p>Když chcete jeden tým na strategii, natáčení, kampaně i vyhodnocení a máte na to rozpočet. Dobrá agentura vám ušetří přemýšlení. Počítejte s tím, že za tuhle cenu dostanete jednotky videí měsíčně, a zeptejte se, kolik různých konceptů to je. Meta dnes počítá podobné reklamy jako jednu, takže pět obměn stejného videa vám nepomůže.</p>
<h2>Kdy střihač</h2>
<p>Když máte hodně natočeného materiálu, víte přesně, co z něj chcete, a stačí vám pár videí měsíčně. Střihač stříhá, co mu zadáte. Vymyslet, čím video začne a co má prodat, zůstává na vás.</p>
<h2>Kdy CapCut nebo Canva</h2>
<p>Když vás to baví a máte čas. Šablony vypadají slušně, jen je má každý druhý. Nejvíc času stejně nezabere střih, ale rozhodnout, která věta nebo záběr má být první. To za vás šablona neudělá.</p>
<h2>Kdy AI generátor</h2>
<p>Když prodáváte produkt, který se nemění, potřebujete desítky verzí a nevadí vám, že ho ukazuje člověk, který neexistuje. Pro restauraci, hotel, salon nebo řemeslníka se to moc nehodí. Zákazník chce vidět vaše místo a vaše lidi, a pozná, když to nejsou oni.</p>
<h2>Kdy Reklo</h2>
<p>Když máte co ukázat, ale nemáte čas to stříhat ani vymýšlet. Nahrajete záběry z telefonu nebo napíšete adresu webu a dostanete reklamy, reels, karusely i příběhy z vlastního materiálu. Každý kus je jiný nápad, má skóre ještě před spuštěním a scénář, co natočit příště. Pravidla vychází z našich kampaní za přes 300 milionů korun, popsali jsme je v článku o tom, {link('co-prodava-ve-video-reklamach', 'co prodává ve video reklamách')}.</p>
<h2>Kdy Reklo není pro vás</h2>
{ul(['Chcete natáčecí štáb, herce a film na míru.', 'Potřebujete někoho, kdo vám povede rozpočet a nastaví kampaně. My děláme videa, spouštíte je vy nebo vaše agentura.', 'Chcete video s umělou postavou, která mluví místo vás. To schválně neděláme.', 'Nemáte telefon, čím natáčet, ani web s fotkami.'])}
<h2>Na co se zeptat, než někam zadáte kartu</h2>
{ul(['<b>Chce zkouška zdarma kartu?</b> Pokud ano, poznamenejte si, kdy se strhne první platba.', '<b>Je video zdarma s vodoznakem?</b> S cizím logem ho do reklamy nedáte.', '<b>Co se stane s nevyužitými kredity?</b> Často propadnou na konci měsíce.', '<b>Jak se předplatné ruší?</b> V aplikaci, nebo musíte někomu psát?', '<b>Kolik stojí úprava?</b> Někde je každá další verze za nové kredity.'])}
<p>U Rekla to je takhle: kartu u zkoušky nechceme, vodoznak nedáváme, nevyužité tokeny přejdou do dalšího měsíce, pět úprav každého kusu je v ceně a předplatné zrušíte v aplikaci na dvě kliknutí.</p>''',
    [('Kolik stojí reklamní video od agentury?', 'Podle veřejných českých ceníků z prosince 2026 zhruba 40 000 Kč měsíčně za 8 krátkých videí, když si je natočíte sami. S natáčením je to víc.'),
     ('Je AI video dost dobré na reklamu?', 'Na jednoduchý produkt může být. U služeb, gastronomie a hotelů prodává skutečné místo a skuteční lidé, proto Reklo nic negeneruje a stříhá jen z vašich záběrů.'),
     ('Můžu Reklo kombinovat s agenturou?', 'Ano. Reklo dodá videa a agentura spravuje kampaně a rozpočet. Hotové kusy jí pošlete odkazem, schválit je může i bez účtu.'),
     ('Vyzkouším to bez placení?', 'Ano. První video a karusel jsou zdarma, bez karty a bez vodoznaku. Stačí adresa webu nebo pár záběrů z telefonu.')],
    videos=['vouchery', 'tasker-auto', 'magu-julie'], label='Agentura, střihač, CapCut, nebo AI', updated='2026-12-22')
