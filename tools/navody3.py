"""Návody, třetí část: Meta Business Suite, Správce reklam, CapCut, AI video, video z fotek, Reels, agentura, scénáře, propagace příspěvku, rozměry, příklady reklam."""
from kusy import calc, copylist, bars2
from pages import ul, ol
from pojmy import tab
from navody2 import n


def sablona(src, alt, text, w, h):
    return f'<figure class="sab"><img src="/media/ke-stazeni/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption><a class="btn" href="/media/ke-stazeni/{src}" download>{text}</a></figcaption></figure>'


# ------------------------------------------------------------------ Meta Business Suite
n('cs', 'meta-business-suite', 'Meta Business Suite: přihlášení, návod a co se změnilo | Reklo',
  'Meta Business Suite je zdarma a naplánujete v ní příspěvky na Facebook i Instagram. Kde se přihlásit, co v ní najdete a co se v listopadu 2026 přestěhovalo.',
  'Meta Business Suite: návod pro malou firmu',
  'Meta Business Suite je bezplatné místo, odkud řídíte firemní Facebook a Instagram: příspěvky, zprávy, přehledy i reklamu. Přihlásíte se na business.facebook.com stejným účtem, kterým chodíte na Facebook.',
  f'''<h2>Co se změnilo v listopadu 2026</h2>
<p>Meta 18. listopadu 2026 přestěhovala nástroje pro tvůrce rovnou na Facebook. Plánování, knihovna obsahu, přehledy k Instagramu i doručené zprávy jsou nově také v <b>Panelu pro tvůrce</b> na facebook.com. Firemní stránky mají obdobný <b>Firemní panel</b>. Oba nahradily dřívější Profesionální panel. Business Suite běží dál a pro firmu s víc stránkami, kolegy nebo reklamním účtem zůstává praktičtější.</p>
<h2>Co kde najdete</h2>
{tab(('Chcete', 'Kam jít', 'Poznámka'), [('Naplánovat příspěvek', 'Business Suite, část Plánovač, nebo Panel pro tvůrce', 'Najednou na Facebook i Instagram'), ('Odpovědět na zprávy', 'Doručené', 'Messenger, Instagram i komentáře pohromadě'), ('Vidět, co funguje', 'Přehledy', 'Dosah, zhlédnutí, sledující'), ('Pustit reklamu', '<a href="/spravce-reklam/">Správce reklam</a>', 'adsmanager.facebook.com'), ('Přidat kolegu nebo agenturu', 'Nastavení, Lidé nebo Partneři', 'Nikdy nedávejte nikomu své heslo'), ('Najít pixel', 'Správce událostí', 'Návod je na stránce <a href="/facebook-pixel/">Facebook pixel</a>')])}
<h2>Business Suite, Business Manager a Správce reklam</h2>
{ul(['<b>Business Suite</b> je na každodenní práci: příspěvky, zprávy, přehledy.', '<b>Business Manager</b>, dnes nastavení portfolia firmy, je na práva: komu patří stránka, reklamní účet a pixel.', '<b>Správce reklam</b> je na reklamu. Nic jiného v něm neděláte.'])}
<h2>První nastavení za čtvrt hodiny</h2>
{ol(['Přihlaste se na business.facebook.com a vytvořte portfolio firmy.', 'Připojte stránku na Facebooku a účet na Instagramu. Ten musí být profesionální, přepnete ho v nastavení aplikace.', 'Přidejte druhého správce, kterému věříte. Když o svůj účet přijdete, bez něj přijdete i o stránku.', 'Zapněte dvoufázové ověření pro všechny.', 'Založte reklamní účet v korunách a s časem Praha. Měnu ani pásmo později nezměníte.'])}
<h2>Když se nejde přihlásit</h2>
{ul(['Zkuste to v anonymním okně. Nejčastěji zlobí uložené přihlášení.', 'Zkontrolujte, že jste na účtu, který má ke stránce přístup.', 'Hlášku „Nemáte oprávnění“ vyřeší správce portfolia, ne podpora.', 'E-maily a zprávy, že bude stránka smazána, pokud se nepřihlásíte přes odkaz, jsou podvod. Meta takhle nepíše.'])}
<h2>Co Business Suite neumí</h2>
<p>Naplánuje, co jí dáte. Nevymyslí ale, co přidat, nenatočí video a nenapíše popisek. S tím pomůže Reklo: připraví příspěvky i reklamy na celý měsíc a vy je tady jen naplánujete.</p>''',
  [('Je Meta Business Suite zdarma?', 'Ano. Platíte jen za reklamu, pokud ji pustíte.'), ('Kde se přihlásit do Meta Business Suite?', 'Na adrese business.facebook.com nebo v aplikaci Meta Business Suite v telefonu. Používá se běžný účet na Facebooku.'), ('Jaký je rozdíl mezi Meta Business Suite a Business Managerem?', 'Business Suite je na příspěvky, zprávy a přehledy. Business Manager je na vlastnictví a práva ke stránkám, reklamním účtům a pixelu.'), ('Dá se v ní naplánovat Reels a příběh?', 'Ano, obojí. Vyberte účet, nahrajte video a místo Zveřejnit klepněte na Naplánovat.')],
  ['Přihlášení je na business.facebook.com běžným účtem na Facebooku.', 'Od 18. listopadu 2026 jsou plánování a přehledy i v Panelu pro tvůrce na Facebooku.', 'Reklama se dělá ve Správci reklam, práva v nastavení portfolia.', 'Přidejte druhého správce a zapněte dvoufázové ověření.'], 'Meta Business Suite', ('spravce-reklam', 'facebook-pixel', 'kdy-pridavat-prispevky-na-instagram-a-tiktok'))

# ------------------------------------------------------------------ Správce reklam
n('cs', 'spravce-reklam', 'Správce reklam na Facebooku: jak se v něm vyznat | Reklo',
  'Správce reklam na Facebooku krok za krokem: jak je poskládaný, jaký cíl vybrat, kam dát rozpočet, které sloupce si zapnout a které volby nechat být.',
  'Správce reklam: jak se v něm vyznat',
  'Správce reklam (Ads Manager) najdete na adsmanager.facebook.com. Vypadá jako kokpit letadla, ale malá firma z něj potřebuje asi desetinu. Tady je ta desetina.',
  f'''<h2>Tři patra</h2>
{tab(('Patro', 'O čem rozhoduje', 'Kolik jich mít'), [('Kampaň', 'cíl: prodeje, poptávky, dosah', 'jednu na jednu nabídku'), ('Sada reklam', 'rozpočet, místo, termín, co se počítá jako výsledek', 'jednu'), ('Reklama', 'video, text a tlačítko', 'tři až pět')])}
<h2>Jaký cíl vybrat</h2>
{tab(('Chcete', 'Cíl', 'Pozor na'), [('Nákupy na e-shopu', 'Prodeje, událost Nákup', 'Nikdy Přidání do košíku. U jednoho e-shopu nám takhle vyšel nákup pětkrát dráž'), ('Poptávky a rezervace', 'Potenciální zákazníci', 'Formulář na webu přivede méně lidí, ale lepší'), ('Zprávy', 'Projevený zájem, místo konverze Aplikace pro zprávy', 'Jen když stíháte odpovídat'), ('Aby o vás věděli v okolí', 'Povědomí', 'Měřte dosah, ne kliknutí')])}
<h2>První reklama krok za krokem</h2>
{ol(['Klepněte na <b>Vytvořit</b> a vyberte cíl podle tabulky.', 'V sadě reklam nastavte <b>místo</b>. U místní firmy okruh, kam k vám lidé opravdu jezdí, ne celou republiku.', 'Věk a zájmy nechte být. Meta si lidi najde podle toho, kdo na video reaguje.', 'Nastavte <b>denní rozpočet</b>. Pro začátek tolik, aby za týden mohlo přijít pět až deset výsledků.', '<b>Umístění nechte automatické.</b>', 'Nahrajte tři různá videa, ke každému text, a zveřejněte.', 'Schválení trvá obvykle do jednoho dne. Pak na to týden nesahejte.'])}
<h2>Sloupce, které si zapněte</h2>
<p>V menu Sloupce zvolte Přizpůsobit a nechte si výsledky, cenu za výsledek, utracenou částku, <a href="/ctr/">CTR</a> prokliku na odkaz, frekvenci a zhlédnutí na tři vteřiny. Co znamenají dohromady, je v návodu <a href="/jak-poznat-ze-reklama-funguje/">jak poznat, že reklama funguje</a>.</p>
<h2>Volby, které nechte být</h2>
{ul(['<b>Vylepšení Advantage+ u videa</b> si projděte a vypněte ta, která do něj přidávají hudbu nebo mění text. Bez vaší kontroly to dopadne různě.', '<b>Ruční nabídka.</b> Dokud nemáte padesát výsledků týdně, nemá smysl.', '<b>Deset sad po padesáti korunách.</b> Rozpočet se rozdrobí a ani jedna se nic nenaučí.'])}''',
  [('Kde najdu Správce reklam?', 'Na adrese adsmanager.facebook.com nebo v Meta Business Suite v nabídce Všechny nástroje.'), ('Jaký je nejmenší rozpočet?', 'Technicky pár desítek korun denně. Smysluplný začíná tam, kde za týden přijde aspoň pět výsledků.'), ('Jak dlouho trvá schválení reklamy?', 'Obvykle do 24 hodin. Před svátky plánujte s rezervou.'), ('Proč mi reklamu zamítli?', 'Důvod je u reklamy v oznámení. Nejčastěji jde o sliby u zdraví a peněz nebo o oslovení osobních vlastností. Když je to omyl, požádejte o kontrolu.')],
  ['Kampaň určuje cíl, sada rozpočet a místo, reklama video.', 'Pro prodej vždy cíl Prodeje a událost Nákup.', 'Jedna kampaň, jedna sada, tři až pět videí.', 'Zájmy nenastavujte a týden do reklamy nesahejte.'], 'Správce reklam', ('jak-udelat-reklamu-na-facebooku', 'facebook-pixel', 'meta-business-suite'))

# ------------------------------------------------------------------ CapCut
n('cs', 'capcut', 'CapCut: návod, cena Pro verze a co je zdarma v roce 2026 | Reklo',
  'CapCut je nejrozšířenější aplikace na střih videí do telefonu. Co umí zdarma, kolik stojí Pro, jak sestříhat první Reels a jestli ho smíte použít na reklamu.',
  'CapCut: návod pro malou firmu',
  'CapCut je aplikace na střih krátkých videí od stejné firmy jako TikTok. Funguje v telefonu, v prohlížeči i na počítači. Na první Reels z vlastních záběrů stačí verze zdarma.',
  f'''<h2>Co je zdarma a co v Pro</h2>
{tab(('', 'Zdarma', 'Pro'), [('Střih, titulky ručně, hudba, přechody', 'ano', 'ano'), ('Automatické titulky', 's omezením', 'bez omezení'), ('Odstranění pozadí a další funkce s umělou inteligencí', 'pár použití měsíčně', 'ano, podle kreditů'), ('Šablony', 'základní', 'všechny'), ('Export', 'do Full HD', 'i 4K'), ('Cena', '0 Kč', '19,99 dolaru měsíčně nebo 179,99 ročně, v Česku podle obchodu s aplikacemi')])}
<p class="src">Ceny v USA k říjnu 2026. CapCut uvádí, že konečnou cenu pro danou zemi ukáže až platební stránka.</p>
<p>Před exportem projděte časovou osu, jestli někde není značka Pro. Jeden placený přechod stačí a aplikace video bez předplatného neuloží.</p>
<h2>První Reels za deset minut</h2>
{ol(['<b>Nový projekt</b> a vyberte pět až osm záběrů.', 'Poměr stran nastavte na <b>9:16</b>.', 'Každý záběr zkraťte na dvě až tři vteřiny. Začněte tím, kde se něco děje.', 'Vystřihněte ticho a „ehm“. Vyplatí se být přísný.', 'Přidejte <b>titulky</b>: Text, Automatické titulky, jazyk řeči. Opravte jména a čísla.', 'Krátký nadpis nahoru, do sedmi slov.', 'Export <b>1080p, 30 snímků</b>. Víc Instagram stejně zmenší.'])}
<h2>CapCut na počítači a v prohlížeči</h2>
<p>Verze pro Windows a Mac i CapCut Online na capcut.com umějí totéž a na větší obrazovce se stříhá pohodlněji. Projekty mezi telefonem a počítačem přenášejí přes cloud, který má ve verzi zdarma malou kapacitu.</p>
<h2>Smíte ho použít na reklamu?</h2>
<p>Vlastní záběry sestříhané v CapCutu ano. Pozor na hudbu, šablony a samolepky z knihovny. Podle licenčních podmínek CapCutu platí i skladby označené jako komerční jen pro použití v CapCutu, na TikToku a v reklamě na TikToku. Do reklamy na Facebooku a Instagramu si proto vezměte hudbu z knihovny Meta Sound Collection nebo nechte zvuk místa.</p>
<h2>Kdy vám CapCut přestane stačit</h2>
<p>Nástroj není to, co chybí. Chybí nápad, čas a jistota, že je video dobré. Kdo stříhá jednou týdně hodinu, má za rok přes padesát hodin práce. Reklo udělá ze stejných záběrů, nebo jen z fotek na vašem webu, hotová videa s titulky a popiskem a u každého řekne, jak silné je a co opravit.</p>''',
  [('Je CapCut zdarma?', 'Základní verze ano, včetně exportu do Full HD. Placené jsou pokročilé šablony, neomezené automatické titulky a většina funkcí s umělou inteligencí.'), ('Kolik stojí CapCut Pro?', 'V USA 19,99 dolaru měsíčně nebo 179,99 dolaru ročně. Českou cenu ukáže aplikace před zaplacením a v telefonu se může lišit od počítače.'), ('Je CapCut česky?', 'Web a nápovědu česky má. Jazyk aplikace a řeči u titulků si vyberete v nastavení, nabídka se podle zařízení a verze liší.'), ('Jak odstranit vodoznak CapCut?', 'Závěrečnou obrazovku s logem smažete na konci časové osy, je to samostatný kousek videa. U některých šablon vodoznak zmizí jen v Pro.')],
  ['Na střih vlastních záběrů stačí verze zdarma.', 'Pro stojí 19,99 dolaru měsíčně, v Česku podle obchodu s aplikacemi.', 'Exportujte 1080p v poměru 9:16.', 'Hudbu z CapCutu nedávejte do reklam na Facebooku a Instagramu.'], 'CapCut', ('titulky-do-videa', 'cim-delat-reklamni-videa', 'jak-natocit-reels'))

# ------------------------------------------------------------------ AI video
n('cs', 'ai-video', 'AI video: jak vzniká, co umí a kdy ho nepoužít | Reklo',
  'Čtyři druhy AI videa pro firmu: střih vlastních záběrů, rozhýbané fotky, video z textu a mluvící postavy. Co se hodí na reklamu a co se musí označit.',
  'AI video: co dnes umělá inteligence umí a co ne',
  'Pod slovem AI video se schovávají čtyři úplně různé věci. Jedna vám ušetří hodiny práce, jiná vám může pokazit pověst. Tady je, jak je od sebe poznat.',
  f'''<h2>Čtyři druhy AI videa</h2>
{tab(('Druh', 'Co dělá', 'Hodí se na', 'Riziko'), [('Střih vlastních záběrů', 'vybere nejlepší místa, sestříhá, přidá titulky', 'reklamy, Reels, recenze', 'malé, vše je skutečné'), ('Video z fotek', 'z fotek udělá video s pohybem, textem a hudbou', 'když nemáte natočeno', 'malé, pokud fotka zůstane fotkou'), ('Video z textu', 'vymyslí celou scénu podle popisu', 'nálada, pozadí, nápady', 'vypadá cize a neukazuje vaši firmu'), ('Mluvící postava', 'vytvoří člověka, který čte váš text', 'školení, návody', 'v reklamě působí falešně, jako zákazník je to podvod')])}
<h2>Proč vymyšlené záběry v reklamě malé firmy nefungují</h2>
<p>Host chce vidět vaši restauraci, ne krásnou restauraci, která neexistuje. Když přijde a nic z toho nepozná, je zklamaný ještě před objednávkou. V našich kampaních si nejlépe vedly skutečné prostředí, měkké světlo a člověk, který mluví z vlastní zkušenosti. To přesně umělá inteligence vymyslet nemůže, protože neví, co se u vás stalo.</p>
<h2>Co se musí označit</h2>
<p>V Evropské unii platí od 2. srpna 2026 pravidla průhlednosti podle nařízení o umělé inteligenci. Označit musíte hlavně záběry lidí, míst a událostí, které vypadají skutečně, ale vytvořila je umělá inteligence. Střihu vlastního videa, titulků ani úpravy barev se to netýká. Podrobný český výklad zdarma vydala Česká asociace umělé inteligence.</p>
<h2>Jak poznat dobrý nástroj</h2>
{ol(['Vychází z vašich fotek, záběrů a webu, ne z obecné šablony.', 'Nepíše o vás věci, které nejsou pravda.', 'Umí češtinu včetně skloňování a jmen.', 'Dostanete soubor, který je váš, a můžete ho pustit jako reklamu.', 'Řekne, jestli je video dobré, ne jen že je hotové.'])}
<p>Reklo patří do prvních dvou řádků tabulky. Z vašich záběrů a fotek udělá reklamy, Reels a karusely, a zákazníky ani zážitky si nevymýšlí.</p>''',
  [('Jak vytvořit video pomocí AI zdarma?', 'Základní střih a titulky zvládne zdarma <a href="/capcut/">CapCut</a>. U Rekla máte zdarma první video a karusel bez karty a bez vodoznaku.'), ('Musím AI video označit?', 'Když ukazuje lidi, místa nebo události, které vypadají skutečně a nejsou, ano. Střih vlastních záběrů označovat nemusíte.'), ('Pozná se AI video?', 'Zatím většinou ano, hlavně podle rukou, textu v obraze a příliš hladkého pohybu. U skutečných záběrů, které AI jen sestříhala, není co poznávat.')],
  ['AI video znamená čtyři různé věci, od střihu po vymyšlené lidi.', 'Pro malou firmu má největší cenu střih vlastních záběrů a video z fotek.', 'Realisticky vypadající vymyšlené záběry se v EU od srpna 2026 musí označit.'], 'AI video', ('video-z-fotek', 'cim-delat-reklamni-videa', 'ugc'), 'en/ai-ad-generator', kind='porovnani')
n('en', 'ai-ad-generator', 'AI Ad Generator: What to Expect and How to Choose | Reklo',
  'What an AI ad generator can and cannot do for a small business: four kinds of AI ads, seven things to check before you pay and which ads need a label.',
  'AI ad generator: how to choose one',
  'An AI ad generator turns your website, photos or footage into finished ads. Some save you hours. Others make pretty videos about a business that does not exist. Here is how to tell them apart.',
  f'''<h2>Four kinds of AI ads</h2>
{tab(('Kind', 'What it does', 'Good for', 'Risk'), [('Edits your footage', 'picks the best moments, cuts, adds captions', 'ads, Reels, testimonials', 'low, everything is real'), ('Builds from your photos', 'turns photos into video or a carousel with text', 'when you have nothing filmed', 'low, as long as the photo stays a photo'), ('Generates from a prompt', 'invents the whole scene', 'mood, backgrounds, ideas', 'looks foreign and does not show your business'), ('AI avatar', 'a person who does not exist reads your script', 'training, how-to videos', 'feels fake in ads, and as a "customer" it is a banned fake testimonial')])}
<h2>Seven things to check before you pay</h2>
{ol(['<b>Does it use your material?</b> Your photos, footage and prices, not a stock template.', '<b>Does it stay with the truth?</b> Read the first text carefully. If it invents a discount or an award, move on.', '<b>Can you edit it?</b> A sentence, a photo, the order of shots.', '<b>Do you own the result</b> and may you run it as a paid ad, music included?', '<b>Does it make several different ads?</b> Meta rewards variety, not ten copies with another background.', '<b>Does it tell you whether the ad is any good,</b> or only that it is done?', '<b>What does it cost after the trial?</b> Look for credits, watermarks and yearly commitments.'])}
<h2>Which AI ads need a label</h2>
<p>Since August 2, 2026 the EU requires a label on realistic images and videos of people, places or events that AI made up. Editing your own footage, captions and color correction are not affected. In the US, the FTC bans fake reviews and testimonials, including those made by AI. Meta may also add its own "AI info" note when you use generated content.</p>
<h2>Where Reklo fits</h2>
<p>Reklo belongs in the first two rows of the table. Enter your website and it makes video ads, Reels, carousels and captions from what is really there. Add your own clips and it edits those. Every piece gets a score with specific fixes, based on campaigns with more than $13 million in ad spend. It does not invent customers, and it will not generate a fantasy version of your shop.</p>
<p>It is not for you if you want cartoon characters, a talking avatar or a cinematic scene from a prompt.</p>''',
  [('Is there a free AI ad generator?', 'Most offer a trial, usually with a watermark. Reklo makes your first video and carousel free, with no card and no watermark.'), ('Can AI make Facebook ads?', 'Yes. The question is what from. Ads built from your real photos and footage show what customers will actually get.'), ('Do AI-generated ads work?', 'The tool is not what decides. The offer, a true story and the right campaign objective do. AI saves the hours of editing.')],
  ['AI ads range from editing your footage to inventing people.', 'Choose a tool that works with your real photos, clips and prices.', 'Realistic invented footage needs a label in the EU since August 2026.', 'Check who owns the result and what it costs after the trial.'], 'AI ad generator', ('what-sells-in-video-ads', 'free-ad-score', 'what-is-ugc'), 'ai-video', kind='porovnani')

# ------------------------------------------------------------------ Video z fotek
n('cs', 'video-z-fotek', 'Video z fotek: jak ho udělat zdarma a aby nebylo nudné | Reklo',
  'Jak udělat video z fotek v telefonu, na počítači i automaticky z webu. Kolik fotek vybrat, jak dlouho je ukazovat a jak z nich poskládat příběh.',
  'Video z fotek: jak ho udělat',
  'Nemáte nic natočeno, ale fotek plný telefon? Dobré video z fotek vypadá jako malý film, špatné jako prezentace z oslavy. Rozdíl dělá pořadí, délka a jeden společný tón.',
  f'''<h2>Čím ho udělat</h2>
{tab(('Nástroj', 'Hodí se na', 'Cena'), [('Instagram', 'rychlé Reels podle šablony, fotky se střídají do hudby', 'zdarma'), ('Google Fotky', 'vzpomínky a rodinná videa', 'zdarma'), ('<a href="/capcut/">CapCut</a>', 'vlastní pořadí, texty a pohyb', 'zdarma, šablony v Pro'), ('Canva', 'videa s grafikou a logem', 'zdarma s omezením'), ('Reklo', 'reklama nebo reel z fotek na webu firmy, i s textem a skóre', 'první zdarma')])}
<h2>Postup</h2>
{ol(['<b>Vyberte šest až deset fotek.</b> Na výšku nebo takové, které se na výšku dají oříznout, aniž by zmizelo to hlavní.', '<b>Seřaďte je do děje.</b> Příchod, detail, člověk, překvapení, celek. Ne podle toho, jak byly foceny.', '<b>Sjednoťte barvy.</b> Teplé s teplými. Jedna modrá fotka z telefonu rozbije celek.', '<b>Dejte každé fotce jinou délku.</b> První dvě vteřiny, detaily jednu, poslední tři.', '<b>Pohyb jen jemný.</b> Pomalé přiblížení k tomu, na co se má člověk dívat. Létající přechody ne.', '<b>Text na dvě až tři fotky, ne na všechny.</b>', '<b>Zvuk místa, nebo klidná hudba.</b> Cinknutí nádobí udělá víc než populární píseň.'])}
<h2>Tři osnovy pro firmu</h2>
{tab(('Osnova', 'Fotky', 'Text'), [('Jeden den u vás', 'otevírání, ruce při práci, první host, plný sál, večer', 'čas u každé fotky'), ('Od zadání k výsledku', 'stav před, materiál, práce, detail, hotovo', 'jedna věta na začátku a jedna na konci'), ('Co dostanete', 'každá věc z balíčku zvlášť, pak všechno pohromadě', 'jméno věci, cena až na konci')])}
<h2>Kdy fotky nestačí</h2>
<p>Když prodáváte zvuk, chuť, pohyb nebo člověka. Šumění pánve, krok koně nebo hlas trenérky fotka neukáže. Natočte k fotkám aspoň dva pětivteřinové záběry a střídejte je. Výsledek bude vypadat úplně jinak.</p>''',
  [('Jak udělat video z fotek s hudbou zdarma?', 'Na Instagramu vytvořte Reels, přidejte fotky z galerie a vyberte šablonu nebo hudbu. Fotky se srovnají do rytmu samy.'), ('Kolik fotek dát do videa?', 'Na patnáct vteřin šest až deset.'), ('Jaké rozlišení mají fotky mít?', 'Aspoň 1080 pixelů na šířku po oříznutí na výšku. Fotky z WhatsAppu bývají zmenšené, nahrajte originály.')],
  ['Šest až deset fotek seřazených do děje, ne podle času.', 'Sjednocené barvy a různě dlouhé záběry.', 'Text jen na dvě až tři fotky.', 'Reklo umí video přímo z fotek na vašem webu.'], 'Video z fotek', ('ai-video', 'karusel-na-instagramu', 'capcut'))

# ------------------------------------------------------------------ Instagram Reels
n('cs', 'instagram-reels', 'Instagram Reels: co to je, jak je přidat a nastavit | Reklo',
  'Instagram Reels jsou krátká videa na výšku, která Instagram ukazuje i lidem, kteří vás nesledují. Jak je přidat, jaká délka, rozměr, hudba a úvodní obrázek.',
  'Instagram Reels: co to je a jak na ně',
  'Reels jsou krátká videa na výšku. Pro firmu mají jednu výhodu, kterou nemá nic jiného na Instagramu: vidí je hlavně lidé, kteří vás ještě neznají, a neplatíte za to.',
  f'''<h2>Základní údaje</h2>
{tab(('', ''), [('Délka', 'do 20 minut, neznámým lidem se doporučují hlavně do 3 minut'), ('Rozměr', '1080 × 1920 pixelů, poměr 9:16'), ('Titulky', 'Nálepky, Titulky'), ('Hashtagy', 'nejvýš 5'), ('Popisek', 'do 2 200 znaků, vidět je začátek')]).replace('<thead><tr><th></th><th></th></tr></thead>', '')}
<h2>Jak přidat Reels</h2>
{ol(['Klepněte na <b>plus</b> a vyberte Reels.', 'Natočte video, nebo vyberte hotové z telefonu.', 'Přidejte titulky a krátký nadpis. Držte je <a href="/rozmery-na-instagram-facebook-a-tiktok/">mimo tlačítka</a>.', 'Vyberte <b>úvodní obrázek</b>. Nadpis dejte doprostřed, v profilu se nahoře a dole ořízne.', 'Napište popisek normální větou: co, kde, pro koho.', 'Přidejte místo a zveřejněte, nebo v Dalších možnostech naplánujte.'])}
<h2>Hudba u firemního účtu</h2>
<p>Firemní profily nemají přístup ke všem populárním skladbám, protože je vydavatelé pro reklamu nepovolili. Buď použijte hudbu, kterou vám Instagram nabídne, nebo zvuk místa a hlas. V datech ze 4,5 milionu příspěvků vyšla videa s vlastním zvukem dokonce o pár procent lépe.</p>
<h2>Proč Reels nemají zhlédnutí</h2>
{ul(['<b>Nic se v nich neděje.</b> Sestřih hezkých záběrů lidé přejedou, protože není na co čekat.', '<b>Začínají pozdě.</b> První dvě vteřiny jsou logo nebo nádech.', '<b>Mají vodoznak z TikToku.</b> Taková videa Instagram doporučuje méně.', '<b>Chtějí něco od lidí.</b> „Sledujte nás“ a „odkaz v biu“ jdou ruku v ruce s menším počtem zhlédnutí.'])}
<h2>Kolik zhlédnutí je normálních</h2>
<p>U místních firem na TikToku, kde máme data, má běžný příspěvek typicky několik set až pár tisíc zhlédnutí a jeden z mnoha vyskočí nad ostatní. Neporovnávejte se s cizími účty, ale se svým průměrem. Povedené video je takové, které má dvakrát víc než vaše obvyklé.</p>
<p>Co natočit, najdete v <a href="/napady-na-reels/">nápadech na Reels</a>, jak natočit v návodu <a href="/jak-natocit-reels/">jak natočit Reels pro firmu</a>.</p>''',
  [('Co znamená Reels?', 'Krátké video na Instagramu a Facebooku, které se přehrává na celou obrazovku telefonu a další se pustí přejetím prstu.'), ('Jak dlouhé můžou být Reels?', 'Až 20 minut. Lidem, kteří vás nesledují, je ale Instagram ukazuje hlavně do tří minut.'), ('Jaký je rozdíl mezi Reels a Stories?', 'Stories vidí jen sledující a po dni zmizí. Reels zůstávají v profilu a ukazují se i cizím lidem.'), ('Dají se Reels naplánovat?', 'Ano, přímo při zveřejnění v Dalších možnostech, nebo v <a href="/meta-business-suite/">Meta Business Suite</a>.')],
  ['Reels vidí hlavně lidé, kteří vás neznají.', 'Rozměr 1080 × 1920, nejvýš 5 hashtagů, doporučují se do 3 minut.', 'Firemní účet nemá všechnu hudbu, vlastní zvuk ale funguje stejně dobře.'], 'Instagram Reels', ('jak-natocit-reels', 'napady-na-reels', 'algoritmus-instagramu'))

# ------------------------------------------------------------------ Agentura
n('cs', 'marketingova-agentura', 'Marketingová agentura: kolik stojí a jak si vybrat | Reklo',
  'Kolik stojí marketingová agentura v Česku, za co přesně platíte, deset otázek na první schůzku a kdy ji malá firma nepotřebuje. S cenami za rok 2026.',
  'Marketingová agentura: kolik stojí a kdy se vyplatí',
  'Agentura je skupina lidí, kterou si najmete na dobu, kdy je potřebujete. Dává smysl, když má dost práce a vy dost rozpočtu. Tady je, jak poznat, jestli jste ten případ.',
  f'''<h2>Kolik agentura stojí</h2>
{tab(('Kdo na zakázce pracuje', 'Průměrná hodinová sazba v roce 2026'), [('Kreativec, který vede vzhled (art director)', '3 110 Kč'), ('Copywriter', '2 526 Kč'), ('Grafik', '2 091 Kč'), ('Produkční', '1 913 Kč')])}
<p class="src">Průměrné sazby agentur v Česku podle přehledu, který zveřejnil MediaGuru. Menší agentury bývají levnější.</p>
<p>Z toho je vidět, proč správa sítí s natáčením vychází na desítky tisíc měsíčně. Jedno video znamená deset až patnáct hodin práce několika lidí. Podrobný rozpis je v článku <a href="/sprava-socialnich-siti-cena/">správa sociálních sítí: cena</a>.</p>
<h2>Kdy se vyplatí</h2>
{ul(['Do reklamy dáváte aspoň trojnásobek toho, co chce agentura za správu.', 'Potřebujete něco, co se dělá jednou: značku, web, velkou kampaň.', 'Nemáte ve firmě nikoho, kdo by měl na marketing půl dne týdně.'])}
<h2>Kdy ji nepotřebujete</h2>
{ul(['Celkový rozpočet je do patnácti tisíc korun měsíčně.', 'Chcete jen pravidelné příspěvky.', 'Ještě nevíte, co a komu prodáváte. To za vás nikdo nevymyslí.'])}
<h2>Deset otázek na první schůzku</h2>
{ol(['Kdo přesně na tom bude pracovat a jak dlouho to dělá?', 'Kolik videí a příspěvků měsíčně dostaneme?', 'Je natáčení v ceně?', 'Čí bude reklamní účet, stránka a pixel?', 'Podle jakého čísla poznáme, že to funguje?', 'Ukážete nám výsledky podobně velké firmy?', 'Co se stane první měsíc, den po dni?', 'Co budete potřebovat od nás a kolik času to zabere?', 'Jaká je výpovědní lhůta?', 'Co byste nám nedoporučili?'])}
<h2>Varovné signály</h2>
{ul(['Reklama běží na jejich účtu a po konci spolupráce o všechno přijdete.', 'Slibují konkrétní počet zákazníků dřív, než viděli váš web.', 'Report je plný dosahu a lajků a chybí v něm cena za zákazníka.', 'Smlouva na rok bez možnosti skončit dřív.'])}
<h2>Něco mezi agenturou a vlastním večerem u počítače</h2>
<p>Většina malých firem potřebuje hlavně obsah: pár dobrých videí a příspěvků měsíčně. Přesně to dělá Reklo za 1 990 Kč měsíčně. Strategii, focení na place ani osobní schůzky nenahradí. Když je potřebujete, vezměte si dobrou agenturu a obsah jí ušetřete.</p>''',
  [('Kolik stojí marketingová agentura měsíčně?', 'Záleží na rozsahu. U malé firmy s pravidelnou správou sítí jde obvykle o desítky tisíc korun, rozpočet na reklamu se platí zvlášť.'), ('Je lepší agentura, nebo člověk na volné noze?', 'Na jednu věc, třeba reklamu, bývá levnější a osobnější jeden dobrý člověk. Agentura dává smysl, když potřebujete víc profesí najednou.'), ('Jak dlouho dát agentuře, než ji budu hodnotit?', 'Tři měsíce. První výsledky u reklamy ale máte vidět do čtyř týdnů.')],
  ['Hodina v agentuře stojí v průměru 1 900 až 3 100 Kč podle profese.', 'Vyplatí se, když do reklamy dáváte aspoň trojnásobek její ceny.', 'Reklamní účet, stránka i pixel musí patřit vám.', 'Ptejte se na cenu za zákazníka, ne na dosah.'], 'Marketingová agentura', ('sprava-socialnich-siti-cena', 'social-media-manager', 'reklama-pro-male-firmy'))
n('cs', 'social-media-manager', 'Social media manager: co dělá, co umí a kdy ho potřebujete | Reklo',
  'Co dělá social media manager celý den, co má umět, jak si ho otestovat před přijetím a co z jeho práce zvládne nástroj. Pro firmy i zájemce o práci.',
  'Social media manager: co dělá a kdy ho firma potřebuje',
  'Social media manager se stará o to, aby firma na sítích žila: vymýšlí obsah, točí, píše, odpovídá a hlídá čísla. U malé firmy je to často jeden člověk na všechno, a proto se ta práce tak těžko obsazuje.',
  f'''<h2>Z čeho se skládá jeho týden</h2>
{tab(('Práce', 'Kolik času zabere', 'Dá se předat nástroji?'), [('Natáčení a focení', '6 až 10 hodin', 'zčásti, nástroj umí použít fotky z webu'), ('Střih a grafika', '8 až 12 hodin', 'ano'), ('Texty a popisky', '3 až 5 hodin', 'ano, s kontrolou'), ('Odpovědi na zprávy a komentáře', '3 až 6 hodin', 'ne'), ('Plánování', '2 hodiny', 'ano'), ('Reklama a čísla', '3 až 5 hodin', 'zčásti'), ('Domluva ve firmě', '3 až 5 hodin', 'ne')])}
<p class="src">Orientační rozpis pro jednu firmu se dvěma sítěmi a třemi videi týdně, podle toho, jak práci organizujeme ve vlastních firmách.</p>
<h2>Co má umět</h2>
{ul(['Poznat, co je na vaší firmě zajímavé, i když vám to přijde obyčejné.', 'Natočit telefonem použitelné video na první pokus.', 'Psát krátce a bez chyb.', 'Říct, že něco nefunguje, a mít k tomu číslo.'])}
<h2>Úkol k pohovoru</h2>
<p>Dejte uchazeči hodinu ve firmě a telefon. Na konci chtějte jedno dvacetivteřinové video s popiskem a tři nápady na příští týden. Uvidíte víc než z portfolia, které mu možná pomáhal dělat někdo jiný. A za tu hodinu mu zaplaťte.</p>
<h2>Kdy člověka přijmout a kdy ne</h2>
{ul(['<b>Přijměte</b>, když máte denně co ukazovat a zákazníci vám hodně píšou.', '<b>Nepřijímejte</b>, když potřebujete osm příspěvků měsíčně. Za plat dostanete člověka, který bude půl týdne hledat práci.', '<b>Zkuste mezistupeň</b>: někdo z firmy natáčí a odpovídá, obsah skládá nástroj.'])}
<p>Reklo převezme střih, texty i plán. Zprávy a natáčení zůstanou vám, protože to za vás nikdo nezvládne líp.</p>''',
  [('Co dělá social media manager?', 'Plánuje a vytváří obsah na sociální sítě, komunikuje se sledujícími, často nastavuje reklamu a vyhodnocuje výsledky.'), ('Jak se stát social media managerem?', 'Začněte jedním skutečným účtem, třeba firmy ze známosti, a veďte ho tři měsíce. Ukázka z praxe má větší váhu než kurz.'), ('Kolik sítí zvládne jeden člověk?', 'Dvě pořádně. Se stejnými videi na Reels a TikToku i tři.')],
  ['Nejvíc času zabere natáčení, střih a texty, dohromady kolem 20 hodin týdně.', 'Vyzkoušejte uchazeče hodinou natáčení přímo ve firmě a zaplaťte mu ji.', 'Pro osm příspěvků měsíčně se celý úvazek nevyplatí.'], 'Social media manager', ('marketingova-agentura', 'sprava-socialnich-siti-cena', 'napady-na-prispevky-na-instagram'))


# ------------------------------------------------------------------ Scénáře
def scen(rows, cs):
    return tab(('Čas', 'Obraz', 'Co zazní nebo je v titulku') if cs else ('Time', 'Picture', 'Voice or title'), rows)


SCS = [('Služba s poptávkou (15 vteřin)', [('0 až 2 s', 'ruka odkrývá dlaždici, pod ní voda', '„Tohle jsme našli pod podlahou.“'), ('2 až 7 s', 'řemeslník mluví do kamery v koupelně', '„Paní volala, že jí jen trochu vrže podlaha. Kapalo to tam dva roky.“'), ('7 až 11 s', 'tři rychlé záběry opravy', 'zvuk nářadí'), ('11 až 15 s', 'hotová koupelna', '„Pošlete fotku. Do dvou dnů řekneme, co s tím a za kolik.“')]),
       ('Výrobek z e-shopu (18 vteřin)', [('0 až 2 s', 'bunda se skládá do hrnku', '„280 gramů.“'), ('2 až 8 s', 'majitelka na kopci, fouká', '„Šila jsem ji pro sebe, protože jsem vždycky tahala na zádech tu tlustou.“'), ('8 až 14 s', 'detail zipu, déšť, kapuce', '„Drží vítr i déšť. Prádlo se s ní pere na třicet.“'), ('14 až 18 s', 'devět barev vedle sebe', '„Posíláme ještě dnes.“')]),
       ('Podnik, kam se chodí (20 vteřin)', [('0 až 2 s', 'pára, pánev, plamen', 'zvuk kuchyně'), ('2 až 9 s', 'kuchař u pasu', '„Ve středu vaříme jen jedno jídlo. Když dojde, zavíráme.“'), ('9 až 16 s', 'talíře odcházejí, sál se plní', 'šum lidí'), ('16 až 20 s', 'poslední talíř', '„Tuhle středu guláš. Stůl si schovejte zprávou.“')]),
       ('Recenze zákaznice (20 vteřin)', [('0 až 2 s', 'uklizená kuchyň', '„Nečekala jsem, že se budu styděť za to, jak to vypadalo předtím.“'), ('2 až 10 s', 'zákaznice mluví', 'co se změnilo'), ('10 až 16 s', 'před a po', 'její hlas pokračuje'), ('16 až 20 s', 'ona s kávou', '„První termín je volný ve čtvrtek.“')]),
       ('Nábor (20 vteřin)', [('0 až 2 s', 'plné tablety s kávou', '„Hledáme někoho, koho tohle nevyděsí.“'), ('2 až 12 s', 'kolegyně mluví', '„Jsem tu čtvrtým rokem. V zimě je klid, v květnu ne.“'), ('12 až 17 s', 'tým se směje u zavírání', 'zvuk místa'), ('17 až 20 s', 'dveře', '„Přijď se podívat na jednu směnu. Zaplatíme ti ji.“')])]
SEN = [('A service that needs leads (15 seconds)', [('0 to 2 s', 'a hand lifts a tile, water underneath', '"This was under the floor."'), ('2 to 7 s', 'the contractor talks to the camera in the bathroom', '"She called because the floor squeaked a little. It had been leaking for two years."'), ('7 to 11 s', 'three quick shots of the repair', 'the sound of tools'), ('11 to 15 s', 'the finished bathroom', '"Send us a photo. In two days you know what it takes and what it costs."')]),
       ('A product from an online store (18 seconds)', [('0 to 2 s', 'a jacket gets folded into a mug', '"Ten ounces."'), ('2 to 8 s', 'the owner on a windy hill', '"I made it for myself, because I was always carrying the thick one."'), ('8 to 14 s', 'close-up of the zipper, rain, hood', '"It keeps out wind and rain, and goes in the washer on cold."'), ('14 to 18 s', 'nine colors side by side', '"Ships today."')]),
       ('A place people visit (20 seconds)', [('0 to 2 s', 'steam, a pan, a flame', 'kitchen sound'), ('2 to 9 s', 'the chef at the pass', '"On Wednesdays we cook one dish. When it is gone, we close."'), ('9 to 16 s', 'plates go out, the room fills up', 'the hum of people'), ('16 to 20 s', 'the last plate', '"This Wednesday it is short ribs. One message saves you a table."')]),
       ('A customer testimonial (20 seconds)', [('0 to 2 s', 'a clean kitchen', '"I did not expect to feel embarrassed about how it looked before."'), ('2 to 10 s', 'the customer talking', 'what changed'), ('10 to 16 s', 'before and after', 'her voice goes on'), ('16 to 20 s', 'her with a coffee', '"The first open slot is Thursday."')]),
       ('Hiring (20 seconds)', [('0 to 2 s', 'a tray full of coffees', '"We are looking for someone this does not scare."'), ('2 to 12 s', 'a colleague talking', '"This is my fourth year. Winters are calm, May is not."'), ('12 to 17 s', 'the team laughing at closing time', 'the sound of the place'), ('17 to 20 s', 'the door', '"Come see one shift. We will pay you for it."')])]
n('cs', 'scenar-k-reklame', 'Scénář k reklamnímu videu: 5 hotových vzorů | Reklo',
  'Pět hotových scénářů k reklamnímu videu: služba, e-shop, restaurace, recenze a nábor. Vteřinu po vteřině, co je vidět a co zazní, stačí přepsat na vaše.',
  'Scénář k reklamnímu videu',
  'Scénář k patnáctivteřinové reklamě se vejde na lístek. Má čtyři řádky a u každého dvě věci: co je vidět a co zazní. Tady je pět hotových, které si přepíšete.',
  ''.join(f'<h2>{h}</h2>{scen(r, True)}' for h, r in SCS) + f'''<h2>Jak napsat vlastní</h2>
{ol(['<b>Začněte koncem.</b> Co má člověk udělat? K tomu všechno směřuje.', '<b>Najděte jednu větu, kterou může říct jen vaše firma.</b> Tu dejte do první třetiny.', '<b>Rozdělte si to na čtyři záběry.</b> Zastavení, situace, důkaz, výzva.', '<b>Přečtěte to nahlas se stopkami.</b> Za deset vteřin stihnete asi 25 slov. Co je navíc, škrtněte.', '<b>Nechte člověka mluvit po svém.</b> Scénář je osnova, ne básnička nazpaměť.'])}
<p>Když se vám do psaní nechce, Reklo vám ke každému hotovému videu napíše scénář, co natočit příště, přesně podle toho, co ve vašich záběrech chybělo.</p>''',
  [('Jak dlouhý má být scénář na 15 vteřin?', 'Asi 35 slov mluveného textu a čtyři záběry. Víc se nedá stihnout, aniž by člověk drmolil.'), ('Musí se scénář dodržet?', 'Obraz ano, slova ne. Nejlepší věty většinou vzniknou, když člověk řekne totéž po svém.'), ('Co když neumím mluvit na kameru?', 'Mluvte na někoho, kdo stojí vedle ní. Nebo nahrajte jen hlas a natočte k němu ruce při práci.')],
  ['Čtyři záběry: zastavení, situace, důkaz, výzva.', 'Za deset vteřin stihnete asi 25 slov.', 'Jedna věta, kterou může říct jen vaše firma.'], 'Scénář k reklamě', ('jak-zacit-reklamni-video', 'jak-natocit-reklamu-na-mobil', 'call-to-action'), 'en/video-script-examples')
n('en', 'video-script-examples', 'Video Script Examples: 5 Short Ad Scripts to Copy | Reklo',
  'Five video script examples for short ads: a service, an online store, a restaurant, a testimonial and hiring. Second by second, ready to rewrite as yours.',
  'Video script examples for short ads',
  'The script for a fifteen-second ad fits on a sticky note. It has four lines, each with two things: what we see and what we hear. Here are five finished ones you can rewrite.',
  ''.join(f'<h2>{h}</h2>{scen(r, False)}' for h, r in SEN) + f'''<h2>How to write your own</h2>
{ol(['<b>Start with the end.</b> What should people do? Everything leads there.', '<b>Find one sentence only your business can say.</b> Put it in the first third.', '<b>Split it into four shots.</b> Stop, situation, proof, call to action.', '<b>Read it out loud with a stopwatch.</b> You can say about 25 words in ten seconds. Cut the rest.', '<b>Let people use their own words.</b> A script is an outline, not a poem to recite.'])}
<p>If you would rather not write, Reklo adds a script for your next shoot to every finished video, based on what your footage was missing.</p>''',
  [('How long is a script for a 15-second video?', 'About 35 spoken words and four shots. More than that and the person has to rush.'), ('Do I have to follow the script exactly?', 'Follow the pictures, not the words. The best lines usually come when someone says the same thing their own way.'), ('What if I am bad on camera?', 'Talk to someone standing next to it. Or record only your voice and film your hands at work.')],
  ['Four shots: stop, situation, proof, call to action.', 'You can say about 25 words in ten seconds.', 'One sentence that only your business can say.'], 'Video script examples', ('video-ad-hooks', 'how-to-film-an-ad-on-your-phone', 'call-to-action-examples'), 'scenar-k-reklame')

# ------------------------------------------------------------------ Propagovat příspěvek
n('cs', 'propagovat-prispevek', 'Propagovat příspěvek, nebo udělat reklamu? | Reklo',
  'Co dělá tlačítko Propagovat příspěvek na Instagramu a Facebooku, kdy se vyplatí, kdy jsou to vyhozené peníze a čím se liší od reklamy ve Správci reklam.',
  'Propagovat příspěvek, nebo udělat reklamu?',
  'Tlačítko Propagovat příspěvek svítí pod každou fotkou a slibuje víc lidí za pár korun. Lidi opravdu přivede. Jen to málokdy bývají ti, kteří nakoupí.',
  f'''<h2>V čem je rozdíl</h2>
{tab(('', 'Propagovat příspěvek', 'Reklama ve Správci reklam'), [('Nastavení', 'minuta v telefonu', 'půl hodiny napoprvé'), ('Na co Meta cílí', 'návštěvy profilu, webu nebo zprávy', 'cokoli včetně nákupu a poptávky'), ('Víc videí najednou', 'ne', 'ano, vybere si nejlepší'), ('Co zjistíte', 'kolik lidí to vidělo', 'kolik stál zákazník'), ('Hodí se na', 'akci tento víkend v okolí', 'všechno, co má prodávat')])}
<h2>Kdy propagace dává smysl</h2>
{ul(['Příspěvek sám od sebe zabral a chcete ho ukázat víc lidem v okolí.', 'Jde o jednorázovou věc: koncert, den otevřených dveří, změna otevírací doby.', 'Chcete zprávy a stíháte na ně odpovídat.'])}
<h2>Kdy ne</h2>
{ul(['Příspěvek nezajímal ani sledující. Penězi ho nezachráníte.', 'Prodáváte přes e-shop. Meta by hledala lidi, kteří klikají, ne kteří kupují.', 'Propagujete každý týden něco jiného po stovce. Za rok je z toho pět tisíc a nevíte, co přinesly.'])}
<h2>Když už propagujete, nastavte to takhle</h2>
{ol(['Cíl <b>Zprávy</b> nebo <b>Návštěvy webu</b>, ne profilu.', 'Vlastní okruh: vaše město a okolí, ne automatický.', 'Pět dní místo jednoho.', 'V popisku konkrétní nabídka v první větě.'])}
<h2>Lepší využití stejných peněz</h2>
<p>Vezměte příspěvek, který zabral, a použijte ho jako reklamu ve Správci reklam přes možnost Použít existující příspěvek. Zůstanou mu lajky i komentáře a přitom budete moct cílit na nákup nebo poptávku. Postup je v návodu <a href="/spravce-reklam/">Správce reklam</a>.</p>''',
  [('Kolik stojí propagace příspěvku na Instagramu?', 'Částku si určíte sami, od pár desítek korun denně. Kolik lidí za ni uvidíte, spočítá <a href="/cpm/">kalkulačka CPM</a>.'), ('Zvýší propagace organický dosah?', 'Ne trvale. Po skončení se dosah vrátí na obvyklou úroveň.'), ('Proč je propagace přes iPhone dražší?', 'Apple si z plateb v aplikaci bere poplatek. Propagujte přes prohlížeč na instagram.com nebo ve Správci reklam a neplatíte ho.')],
  ['Propagace přivede lidi, kteří se podívají, reklama ty, kteří nakoupí.', 'Hodí se na jednorázové akce v okolí a na příspěvky, které už zabraly.', 'Na prodej použijte Správce reklam a cíl Prodeje.', 'Na iPhonu neplaťte přes aplikaci, Apple si účtuje poplatek navíc.'], 'Propagovat příspěvek', ('spravce-reklam', 'kolik-stoji-reklama-na-facebooku', 'reklama-na-instagramu'), 'en/boost-post-vs-ad', kind='porovnani')
n('en', 'boost-post-vs-ad', 'Boost Post vs Ad: Is Boosting on Instagram Worth It? | Reklo',
  'What boosting a post on Instagram and Facebook does, when it is worth it, when it wastes money and how it differs from an ad made in Ads Manager.',
  'Boost post vs ad: which one should you use?',
  'The Boost button sits under every photo and promises more people for a few dollars. It does bring people. They are just rarely the ones who buy.',
  f'''<h2>The difference</h2>
{tab(('', 'Boosted post', 'Ad in Ads Manager'), [('Setup', 'a minute on your phone', 'half an hour the first time'), ('What Meta looks for', 'profile visits, website visits or messages', 'anything, including purchases and leads'), ('Several videos at once', 'no', 'yes, and it picks the best'), ('What you learn', 'how many people saw it', 'what a customer cost'), ('Good for', 'an event nearby this weekend', 'everything that is meant to sell')])}
<h2>When boosting makes sense</h2>
{ul(['A post did well on its own and you want more people nearby to see it.', 'It is a one-off: a concert, an open day, new hours.', 'You want messages and have time to answer them.'])}
<h2>When it does not</h2>
{ul(['Even your followers did not care about the post. Money will not save it.', 'You sell online. Meta would look for people who click, not for people who buy.', 'You boost something different every week for $10. After a year that is $500, and you do not know what it brought.'])}
<h2>If you boost, set it up like this</h2>
{ol(['Goal: <b>messages</b> or <b>website visits</b>, not profile visits.', 'Your own audience: your town and around it, not the automatic one.', 'Five days instead of one.', 'A concrete offer in the first sentence of the caption.'])}
<h2>A better use of the same money</h2>
<p>Take the post that did well and use it as an ad in Ads Manager with the option Use existing post. It keeps its likes and comments, and you can optimize for purchases or leads. The guide <a href="/en/how-to-make-a-facebook-ad/">how to make a Facebook ad</a> shows the steps.</p>''',
  [('What does boosting a post on Instagram do?', 'It pays to show the post to people who do not follow you, for as many days and in the area you choose.'), ('How much does it cost to boost a post?', 'You set the amount, from a few dollars a day. The <a href="/en/cpm-calculator/">CPM calculator</a> shows how many views it buys.'), ('Why is boosting more expensive on an iPhone?', 'Apple charges a fee for payments inside the app. Boost from a browser at instagram.com or in Ads Manager and you avoid it.')],
  ['Boosting finds people who look, an ad finds people who buy.', 'It suits one-off local events and posts that already did well.', 'To sell, use Ads Manager with the Sales objective.', 'On an iPhone, do not pay inside the app.'], 'Boost post vs ad', ('how-to-make-a-facebook-ad', 'instagram-ads-cost', 'instagram-ads'), 'propagovat-prispevek', kind='porovnani')

# ------------------------------------------------------------------ Úvodní fotka
n('cs', 'uvodni-fotka-na-facebook', 'Úvodní fotka na Facebook: rozměry 2027 a šablona zdarma | Reklo',
  'Úvodní fotka na Facebook má mít 1640 × 624 pixelů. Kolik z ní uvidí telefon, šablona ke stažení, rozměry pro skupinu a událost a co na ni dát.',
  'Úvodní fotka na Facebook: rozměry a šablona',
  'Připravte ji v rozměru 1640 × 624 pixelů a důležité věci držte ve středních 1280 pixelech. Počítač ukáže celou šířku, telefon kraje ořízne.',
  f'''<h2>Šablona ke stažení</h2>
{sablona('uvodni-fotka-facebook.png', 'Šablona úvodní fotky na Facebook 1640 × 624 pixelů s vyznačenou částí, kterou vidí i telefon', 'Stáhnout šablonu', 1640, 624)}
<p>Vložte ji jako spodní vrstvu do Canvy nebo jiného programu, navrch dejte fotku a text udržte ve světlém poli.</p>
<h2>Všechny rozměry</h2>
{tab(('Kam', 'Připravte v rozměru', 'Kde se zobrazí jak'), [('Stránka firmy', '1640 × 624', 'počítač 820 × 312, telefon 640 × 360'), ('Osobní profil', '1640 × 624', 'stejně jako stránka'), ('Událost', '1920 × 1005', 'na telefonu se kraje oříznou'), ('Skupina', '1640 × 856', 'na telefonu se kraje oříznou'), ('Profilová fotka', '320 × 320 a víc', 'v kruhu')])}
<h2>Co na ni dát</h2>
{ul(['<b>Místo, kde se to děje.</b> Vaši provozovnu, dílnu, sál, ne fotku z fotobanky.', '<b>Jednu větu, co děláte a kde.</b> „Kváskový chléb, Brno Líšeň.“', '<b>To, co zrovna platí.</b> Volné termíny, sezóna, nový výrobek. Měňte ji čtyřikrát do roka.'])}
<h2>Proč je fotka rozmazaná</h2>
{ul(['Nahráli jste menší než 820 pixelů na šířku. Facebook ji zvětšil.', 'Je v ní text a uložili jste ji jako JPG. Uložte ji jako PNG.', 'Poslali jste si ji přes WhatsApp. Zmenšuje je, pošlete ji jako dokument nebo e-mailem.'])}
<h2>Kdo ji vůbec uvidí</h2>
<p>Jen ten, kdo na stránku přijde sám. Nemá smysl ji ladit celé odpoledne. Lidi, kteří vás neznají, přivedou <a href="/instagram-reels/">Reels</a> a reklama, úvodní fotka je pak jen nesmí zklamat.</p>''',
  [('Jaké rozměry má úvodní fotka na Facebooku?', 'Připravte ji v 1640 × 624 pixelech. Na počítači se ukáže jako 820 × 312, na telefonu jako 640 × 360.'), ('Proč mi telefon ořezává úvodní fotku?', 'Telefon ji ukazuje v užším poměru. Z šířky 1640 pixelů zbude prostředních 1280.'), ('Jaký formát je nejlepší?', 'PNG, když je na fotce text nebo logo. Pro samotnou fotografii stačí JPG.')],
  ['Rozměr 1640 × 624 pixelů.', 'Text a logo držte ve středních 1280 pixelech.', 'Událost 1920 × 1005, skupina 1640 × 856.', 'S textem ukládejte jako PNG.'], 'Úvodní fotka na Facebook', ('rozmery-na-instagram-facebook-a-tiktok', 'meta-business-suite', 'popisky-na-instagram'), 'en/facebook-cover-photo-size', kind='delka')
n('en', 'facebook-cover-photo-size', 'Facebook Cover Photo Size 2027 (With Free Template) | Reklo',
  'The best Facebook cover photo size is 1640 × 624 pixels. See what phones cut off, download a free template and get sizes for groups, events and banners.',
  'Facebook cover photo size',
  'Make it 1640 × 624 pixels and keep everything important in the middle 1280. Computers show the full width, phones cut the sides.',
  f'''<h2>Free template</h2>
{sablona('facebook-cover-template.png', 'Facebook cover photo template, 1640 by 624 pixels, with the area that phones show marked', 'Download the template', 1640, 624)}
<p>Put it on the bottom layer in Canva or any other editor, place your photo on top and keep the text inside the light area.</p>
<h2>All Facebook cover and banner sizes</h2>
{tab(('Where', 'Make it this size', 'How it shows'), [('Business page', '1640 × 624', 'computer 820 × 312, phone 640 × 360'), ('Personal profile', '1640 × 624', 'same as a page'), ('Event cover', '1920 × 1005', 'phones crop the sides'), ('Group cover', '1640 × 856', 'phones crop the sides'), ('Profile photo', '320 × 320 or larger', 'in a circle')])}
<h2>What to put on it</h2>
{ul(['<b>The place where it happens.</b> Your shop, workshop or dining room, not a stock photo.', '<b>One sentence about what you do and where.</b> "Sourdough bread, South Austin."', '<b>What is true right now.</b> Open dates, the season, a new product. Change it four times a year.'])}
<h2>Why your cover photo is blurry</h2>
{ul(['It is narrower than 820 pixels, so Facebook stretched it.', 'It has text and you saved it as a JPG. Save it as a PNG.', 'You sent it to yourself through a chat app that shrinks photos. Send it as a file or by e-mail.'])}
<h2>Who actually sees it</h2>
<p>Only people who come to your page on their own. It is not worth a whole afternoon. People who do not know you yet come from Reels and ads, and the cover photo just must not disappoint them.</p>''',
  [('What size is a Facebook cover photo?', 'It displays at 820 × 312 pixels on computers and 640 × 360 on phones. Upload it at twice that, 1640 × 624, so it stays sharp.'), ('Why does Facebook crop my cover photo on mobile?', 'Phones show a narrower shape. From a width of 1640 pixels, the middle 1280 remain.'), ('What is the Facebook banner size?', 'Banner and cover photo are the same thing. Use 1640 × 624 for pages and profiles and 1640 × 856 for groups.')],
  ['Use 1640 × 624 pixels.', 'Keep text and logo in the middle 1280 pixels.', 'Events need 1920 × 1005 and groups 1640 × 856.', 'Save as PNG if there is text.'], 'Facebook cover photo size', ('social-media-image-sizes', 'instagram-captions-for-business', 'social-media-marketing-for-small-business'), 'uvodni-fotka-na-facebook', kind='delka')

# ------------------------------------------------------------------ Příklady reklam
n('cs', 'priklady-reklam', 'Příklady reklam na Facebooku a proč fungují | Reklo',
  'Skutečné příklady reklam na Facebooku a Instagramu z našich kampaní i s rozborem: co je v první vteřině, kdy přijde nabídka a co si z nich můžete vzít.',
  'Příklady reklam na Facebooku a Instagramu',
  'Tohle nejsou reklamy velkých značek s milionovou produkcí. Jsou to videa firem naší skupiny, která jsme opravdu pouštěli jako placenou reklamu. U každého píšeme, co přesně dělá a co si z něj můžete vzít.',
  f'''<!--videa-->
<h2>Čtyři reklamy pod lupou</h2>
{tab(('Reklama', 'První vteřiny', 'Kdo mluví', 'Nabídka'), [('Vánoční vouchery, Vista Resort', 'muž u stromečku se ptá, jestli znáte někoho, kdo má čas na všechny, jen ne na sebe', 'člověk z resortu', 'až zhruba v polovině: voucher za 11 000 Kč pořídíte za 10 000 Kč'), ('Aplikace Tasker', 'muž v autě, natočený telefonem, začne rovnou o nepořádku doma', 'on sám', 'jedno přirovnání: jako Uber, jen na úklid'), ('Recenze zákaznice, Tasker', 'neuklizená kuchyň s nápisem Před', 'zákaznice', 'její zkušenost, pak ceny, které vidíte předem'), ('Vánoční večírky, Vista Resort', 'zasněžený resort a nadpis Vánoční večírek uprostřed lesa', 'nikdo, stačí texty', 'volný termín a formulář na třicet vteřin')])}
<h2>Tři věci, které si z nich vezměte</h2>
{ol(['<b>Začínají situací, ne firmou.</b> Dárek pro někoho, kdo nemá čas. Nepořádek doma. Kuchyň před úklidem. Jméno firmy přijde až potom.', '<b>Jeden obraz, jedna myšlenka.</b> I reklama na večírky, kde nikdo nemluví, má na každém záběru jen jednu krátkou větu.', '<b>Pustili jsme jich vždycky víc.</b> Na firemní večírky běžela tři videa vedle sebe: zážitek, soukromí a volné termíny. Které je nejlepší, jsme předem nevěděli.'])}
<h2>Kde najít reklamy konkurence</h2>
<p>Meta zveřejňuje všechny běžící reklamy v Knihovně reklam na facebook.com/ads/library. Zadejte zemi, vyberte Všechny reklamy a napište jméno firmy. Co běží déle než dva měsíce, to se někomu vyplácí. Neopisujte to, ale zjistěte, jaký úhel konkurence používá, a vezměte si jiný.</p>
<h2>Udělejte si první vlastní</h2>
<p>Zadejte adresu svého webu a Reklo z něj připraví první reklamu a karusel zdarma. Uvidíte, jak by podobné video vypadalo s vaší firmou.</p>''',
  [('Kde najdu příklady reklam na Facebooku?', 'V Knihovně reklam na facebook.com/ads/library. Je zdarma a nemusíte se přihlašovat.'), ('Jak poznám, že cizí reklama funguje?', 'Čísla neuvidíte, ale uvidíte datum spuštění. Reklama, která běží měsíce, se většinou vyplácí.'), ('Můžu reklamu konkurence okopírovat?', 'Video, fotky ani texty ne. Nápad, tedy úhel pohledu, si půjčit můžete.')],
  ['Skutečné reklamy z našich kampaní, ne z velkých značek.', 'Začněte situací, jméno firmy přijde až potom.', 'Jeden obraz, jedna myšlenka.', 'Reklamy konkurence najdete v Knihovně reklam Mety.'], 'Příklady reklam', ('co-prodava-ve-video-reklamach', 'scenar-k-reklame', 'jak-zacit-reklamni-video'), 'en/facebook-ad-examples', ('vouchery', 'tasker-auto', 'tasker-recenze', 'vecirek'))
n('en', 'facebook-ad-examples', 'Facebook Ad Examples: One Product, Five Ads Explained | Reklo',
  'Five Facebook video ad examples that sell the same gift voucher to five different people. See the first line, the shots and how to do it for your business.',
  'Facebook ad examples: one product, five ads',
  'Most lists of Facebook ad examples show five brands with nothing in common. This one shows a single product, a gift voucher for a resort in Prague, turned into five ads for five different people. That is exactly what Meta wants from you.',
  f'''<!--videa-->
<h2>The five ads</h2>
{tab(('Ad', 'Who it is for', 'First line', 'What it shows'), [('One voucher, their choice', 'people who do not know what to give', '"One voucher. They choose what to spend it on."', 'gym, sauna, massage, room, all in 14 seconds'), ('A gift for two', 'people buying for a couple', '"The gift they will actually use."', 'a walk in robes, sauna, breakfast in bed'), ('Dinner in the forest', 'people who give experiences', '"A dinner they won\'t forget."', 'the plate up close, then the restaurant among the trees'), ('Time for yourself', 'people worried about someone overworked', '"For someone who never takes a day off."', 'a massage, a sauna and no phone'), ('For the athlete', 'people buying for someone active', '"A gift for someone who can\'t sit still."', 'tennis courts, indoor and clay')])}
<h2>What they have in common</h2>
{ol(['<b>The first line names a person, not the product.</b> You think of somebody at once, and that is why you keep watching.', '<b>One idea per shot.</b> A picture and a short line that belongs to it.', '<b>The place appears about two thirds of the way in.</b> By then you already know why it matters.', '<b>They end with the simplest possible step.</b> The voucher in his hand and the name of the resort.', '<b>None is longer than 14 seconds.</b>'])}
<h2>Do the same with your product</h2>
<p>Write down five people who buy it, or five who receive it. For each one, write the sentence they would recognize themselves in. That is your first line. The shots can stay largely the same, so five ads do not mean five shoots.</p>
{tab(('Business', 'Three angles for the same thing'), [('Hair salon', 'first gray hair, a wedding in a month, a haircut that went wrong elsewhere'), ('Dog groomer', 'a dog that is afraid, a coat full of mats, an owner with a new white couch'), ('Bike shop', 'a commute without traffic, a kid who outgrew his bike, a squeak nobody can find')])}
<h2>Where to find your competitors' ads</h2>
<p>Meta publishes every running ad in the Ad Library at facebook.com/ads/library. Choose the country, select All ads and type a company name. An ad that has been running for more than two months is paying off for someone. Do not copy it. Find out which angle they use and take a different one.</p>''',
  [('Where can I see examples of Facebook ads?', 'In the Meta Ad Library at facebook.com/ads/library. It is free and you do not need to log in.'), ('How can I tell if a competitor\'s ad works?', 'You cannot see the numbers, but you can see the start date. An ad that has been running for months usually pays off.'), ('What makes a good Facebook ad?', 'One person, one situation, one offer and an opening in motion. The details are in <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.')],
  ['One product can carry five ads, each for a different person.', 'The first line names the person, not the product.', 'One idea per shot, 11 to 14 seconds in total.', 'Find competitors in the Meta Ad Library.'], 'Facebook ad examples', ('what-sells-in-video-ads', 'video-script-examples', 'video-ad-hooks'), 'priklady-reklam', ('en-value', 'en-couples', 'en-dinner', 'en-me-time', 'en-sport'))

# ------------------------------------------------------------------ Instagram ads cost
n('en', 'instagram-ads-cost', 'How Much Do Instagram Ads Cost in 2027? | Reklo',
  'Instagram ads cost about $0.40 to $1.20 per click and $4 to $16 per 1,000 views in the US. See costs by placement, a budget calculator and how to pay less.',
  'How much do Instagram ads cost?',
  'You set the budget yourself, from about $5 a day. What it buys depends on the country, the season and how people react to your video. Here are current US numbers and a calculator for your own budget.',
  f'''<h2>Current numbers</h2>
{tab(('What', 'Typical cost', 'Source'), [('1,000 impressions in the US', '$16.08', 'Lebesgue, 2026'), ('1,000 impressions in Reels', '$4.29', 'Gupta Media'), ('1,000 impressions in Stories', '$7.25', 'Gupta Media'), ('A link click from Reels', '$1.21', 'Gupta Media'), ('A link click from Stories', '$0.94', 'Gupta Media'), ('A click in a traffic campaign', '$0.60', 'WordStream, 2026, Facebook and Instagram'), ('A lead', '$27.39', 'WordStream, 2026, Facebook and Instagram')])}
<p>The sources disagree because each measures different accounts. Treat them as a range, not as a target.</p>
<h2>What your budget buys</h2>
{calc('cpmi', 'en')}
<h2>What moves the price</h2>
{ul(['<b>The country.</b> A thousand impressions in the US cost almost three times as much as in Czechia.', '<b>The season.</b> The weeks around Black Friday are the most expensive, January is the cheapest.', '<b>The objective.</b> Purchases cost more per impression than clicks, and they are worth it.', '<b>The placement.</b> Reels have the cheapest impressions but fewer people click. Leave placements on automatic.', '<b>Your video.</b> If people watch and react, Meta charges less per thousand.'])}
<h2>How much should you spend</h2>
<p>Work backward. If a customer may cost you $40 and you want to learn something within a week, you need at least five to ten customers, so $200 to $400 for the first week. If that is too much, track a cheaper step, such as a message or a booking request.</p>
<h2>How to pay less per customer</h2>
{ol(['Set the campaign to purchases or leads, never to add to cart. For one online store that mistake made purchases five times more expensive.', 'Run three to five videos that are really different.', 'Put price and shipping where people can see them on a phone.', 'Do not touch the campaign for a week.'])}''',
  [('How much do Instagram ads cost per day?', 'You can start at about $5 a day. For results you can learn from, a local business usually needs $15 to $40 a day.'), ('Are Instagram ads more expensive than Facebook ads?', 'Usually a little, per click. Most campaigns run on both at once and Meta moves the money to wherever a result is cheaper.'), ('Is it worth paying for Instagram ads?', 'If one customer earns you more than one customer costs. Work it out with the <a href="/en/cost-per-acquisition/">CPA calculator</a>.')],
  ['A click costs about $0.40 to $1.20, a thousand impressions $4 to $16.', 'Reels are the cheapest placement per view.', 'Budget at least five to ten customers for the first week.', 'Set the campaign to purchases or leads.'], 'Instagram ads cost', ('how-much-do-facebook-ads-cost', 'cpm-calculator', 'instagram-ads'), 'kolik-stoji-reklama-na-facebooku', ())
