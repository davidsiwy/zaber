"""Co mají obecné stránky navíc oproti jiným webům: naše vlastní čísla, kalkulačky a ořez fotek. page() v pages.py je vloží před daný nadpis.
Čísla: vyzkum/seo/nove2.py (slova v popisku), nove3.py a nove4.py (rozložení zhlédnutí, spolupráce), nove6.py (placené reklamy na TikToku), ověření v /vyzkum/kontrola.
Přepočítáno 26. 12. 2026 po nezávislé kontrole (oprava26d.py, oprava26g.py): očištěno i o stáří příspěvku při měření."""
from kusy import bars2, calc, num, sablona, tiles

ZDROJ = {'cs': 'Vlastní rozbor databáze TikTok-10M, USA, hlavně 2023 až 2025. <a href="/odkud-mame-cisla/">Co v ní je a co ne</a>.', 'en': 'Our own analysis of the TikTok-10M database, US, mostly 2023 to 2025. <a href="/en/where-our-numbers-come-from/">What is in it and what is not</a>.'}
src = lambda l, x='': f'<p class="src">{x + " " if x else ""}{ZDROJ[l]}</p>'
OREZ = {'cs': 'Nástroj na ořez potřebuje zapnutý JavaScript.', 'en': 'The cropper needs JavaScript.'}
orez = lambda l, f: f'<div class="orez" data-orez="{f}"><noscript>{OREZ[l]}</noscript></div>'
tab = lambda h, r: '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th>{x[0]}</th>' + ''.join(f'<td>{y}</td>' for y in x[1:]) + '</tr>' for x in r) + '</tbody></table></div>'

RADA = [(4, 52), (8, 31), (12, 19), (20, 9), (30, 4)]   # v kolika procentech řad n příspěvků není ani jeden s pětinásobkem obvyklých zhlédnutí (podíl řad, ne firem)

KUSY = {
 # ---- čísla a hodnocení
 'kpi': [('Jak si vybrat svoje dvě', f'''<h2>Kolik příspěvků potřebujete, než číslo něco znamená</h2>
<p>Jedno povedené video zamává s průměrem celého měsíce. Vzali jsme proto příspěvky místních firem tak, jak šly po sobě, a spočítali, jak často mezi nimi není ani jeden s aspoň pětinásobkem obvyklých zhlédnutí.</p>
{tab(('Příspěvků po sobě', 'Jak často mezi nimi není žádný výrazný úspěch'), [(n, f'{p} %') for n, p in RADA])}
<p>Po osmi příspěvcích tedy ještě nevíte skoro nic. Hodnoťte po dvaceti, ne po měsíci.</p>
{src('cs', 'Příspěvky místních firem. Databáze nezachytí každý, řady proto nejsou úplné.')}''')],
 'en/social-media-kpis': [(None, f'''<h2>How many posts you need before a number means anything</h2>
<p>One good video throws off the average of a whole month. So we took posts by local businesses in the order they went out and counted how often a run of them had not a single one with at least five times the usual views.</p>
{tab(('Posts in a row', 'How often there is no clear hit among them'), [(n, f'{p}%') for n, p in RADA])}
<p>After eight posts you still know next to nothing. Judge after twenty posts, not after a month.</p>
{src('en', 'Posts by local businesses. The database misses some posts, so the runs are not complete.')}''')],
 'social-media-manager': [('Kdy člověka přijmout a kdy ne', f'''<h2>Kdy jeho práci hodnotit</h2>
<p>Ne po měsíci. U místních firem, které jsme měřili, není mezi osmi příspěvky po sobě skoro v každém třetím případě ani jeden, který by výrazně vybočil. Mezi dvaceti už jen v devíti případech ze sta. Dejte mu tedy dvacet příspěvků a pak se ptejte na dvě věci: kolik z nich mělo aspoň dvojnásobek obvyklých zhlédnutí a kolik lidí se díky nim ozvalo. Celá tabulka je na stránce <a href="/kpi/">KPI</a>.</p>''')],
 'dosah-a-zobrazeni': [(None, f'''<h2>Většinu zhlédnutí udělá desetina příspěvků</h2>
{tiles([('60 %', 'všech zhlédnutí přinese typické firmě zhruba desetina jejích příspěvků'), ('76 %', 'přinese nejlepší pětina'), ('5 %', 'zbude na celou slabší polovinu')])}
<p>Průměrný dosah proto o běžném příspěvku neřekne nic. Seřaďte si posledních dvacet příspěvků podle zhlédnutí a podívejte se na ten prostřední. To je vaše obvyklé číslo. A počítejte s tím, že většina příspěvků zůstane nenápadná, i když děláte všechno dobře.</p>
{src('cs', '1 073 místních firem s aspoň dvaceti příspěvky, měřeno nejdřív měsíc po zveřejnění.')}''')],
 'en/reach-vs-impressions': [(None, f'''<h2>A tenth of your posts makes most of your views</h2>
{tiles([('60%', 'of all views come from about a tenth of a typical business’s posts'), ('76%', 'come from its best fifth'), ('5%', 'are left for the whole weaker half')])}
<p>That is why average reach says nothing about an ordinary post. Sort your last twenty posts by views and look at the one in the middle. That is your usual number. And expect most posts to stay quiet, even when you do everything right.</p>
{src('en', '1,073 local businesses with at least twenty posts, measured a month or more after posting.')}''')],
 'propagovat-prispevek': [('Když už propagujete, nastavte to takhle', f'''<h2>Které příspěvky za peníze stojí</h2>
<p>U místních firem má 31 procent příspěvků aspoň dvakrát víc zhlédnutí, než je u nich obvyklé, 16 procent aspoň pětkrát a necelých 10 procent aspoň desetkrát. Peníze dejte jen do nich. U ostatních lidé ukázali, že je to moc nezajímá, a placený dosah to nezmění.</p>
<p>Když se jeden příspěvek rozjede, mají víc zhlédnutí i jeho sousedé. Ten hned po něm i ten těsně před ním asi o 40 procent proti běžnému příspěvku profilu. Lidé si nejspíš otevřou profil a pustí si i to starší. Po deseti příspěvcích je výhoda pryč. Dobrý příspěvek proto propagujte hned, ne za měsíc, a dejte si pozor, co je na profilu vedle něj.</p>
{src('cs', 'Podíly od 1 073 místních firem s aspoň dvaceti příspěvky, sousedé trháků ze 4,5 milionu příspěvků.')}''')],
 'en/boost-post-vs-ad': [(None, f'''<h2>Which posts are worth the money</h2>
<p>For local businesses, 31 percent of posts get at least twice their usual views, 16 percent at least five times and just under 10 percent at least ten times. Put money only behind those. With the rest, people have already shown they do not care much, and paid reach will not change that.</p>
<p>When one post takes off, the posts next to it gain too. The one right after it and the one right before it get about 40 percent more views than the profile’s other posts, most likely because people open the profile and watch the older ones as well. After ten posts the advantage is gone. So boost a good post right away, not next month, and mind what sits next to it on your profile.</p>
{src('en', 'Shares from 1,073 local businesses with at least twenty posts, neighbors of hits from 4.5 million posts.')}''')],
 # ---- tvůrci
 'influencer': [('Influencer, nebo vlastní reklama?', f'''<h2>Označená spolupráce má o polovinu méně zhlédnutí</h2>
<p>S tímhle počítejte, než se domluvíte na ceně. Porovnali jsme příspěvky, které tvůrci sami označili jako placenou spolupráci, s jejich ostatními příspěvky.</p>
{bars2([('Placená spolupráce (#ad, #sponsored)', -56, '6 419 příspěvků od 3 484 tvůrců', 5), ('Dárek od značky (#gifted)', -44, '3 845 příspěvků', 6), ('Partner nebo ambasador značky', -36, '25 623 příspěvků', 3), ('Slevový kód v popisku', -28, '16 047 příspěvků', 4)], 'cs')}
<p>Jde o příspěvky, které značka nepodpořila placeným zobrazením. Asi u čtvrtiny tvůrců označené příspěvky nezaostávaly, u ostatních ano. Neptejte se proto, kolik zhlédnutí tvůrce mívá. Ptejte se, kolik jich měla jeho poslední spolupráce.</p>
<p>Jestli za to může štítek, obsah nebo algoritmus, z dat nepoznáme. A když značka příspěvek zároveň zaplatí jako reklamu, což je pětina všech označených, má zhlédnutí naopak několikanásobně víc. Domluvte si proto i právo video propagovat.</p>
{calc('spoluprace', 'cs')}
{src('cs', 'Rozdíl ve zhlédnutí proti ostatním příspěvkům téhož tvůrce.')}''')],
 'ugc': [(None, f'''<h2>Proč platit za video, a ne za publikum</h2>
<p>Když tvůrce označí příspěvek jako placenou spolupráci a nikdo ho nepodpoří reklamou, má o 56 procent méně zhlédnutí než jeho běžné příspěvky. Zjistili jsme to na 6 419 označených příspěvcích od 3 484 tvůrců. Publikum, za které byste platili, se tedy z velké části vůbec neukáže. Video ale zůstává a pustit si ho můžete sami, komu chcete a na jak dlouho chcete. Podrobná čísla i kalkulačka jsou na stránce <a href="/influencer/">influencer</a>.</p>''')],
 'en/what-is-ugc': [(None, f'''<h2>Why pay for the video and not for the audience</h2>
<p>When creators label a post as a paid partnership and nobody boosts it, it gets about half the views of their other posts.</p>
{bars2([('Paid partnership (#ad, #sponsored)', -56, '6,419 posts by 3,484 creators', 5), ('A gift from a brand (#gifted)', -44, '3,845 posts', 6), ('Brand partner or ambassador', -36, '25,623 posts', 3), ('A discount code in the caption', -28, '16,047 posts', 4)], 'en')}
<p>For about a quarter of creators the labeled posts didn’t fall behind, but for the rest they did. We cannot tell whether the label, the content or the algorithm is behind it. Either way, a good part of the audience you would pay for never sees the post. The video stays, though, and you can run it yourself, to whoever you like and for as long as you like.</p>
{calc('spoluprace', 'en')}
{src('en', 'Views compared with the other posts of the same creator.')}''')],
 # ---- texty
 'jak-napsat-text-k-reklame-na-facebooku': [('Jak dlouhý má být', f'''<h2>Co slova v popisku udělají se zhlédnutími</h2>
{bars2([('Cena', 7, '81 302 příspěvků', 2), ('Začíná otázkou', 5, '185 590 příspěvků', 1), ('Chyba, nikdy, přestaňte', 3, '217 199 příspěvků', 1), ('Píše o firmě („my“, „u nás“)', -3, '428 718 příspěvků', 1), ('Píše o vás („vy“, „váš“)', -4, '843 951 příspěvků', 1), ('Vykřičník', -5, '1,1 milionu příspěvků', 1), ('„Zdarma“', -8, '56 324 příspěvků', 2), ('„Objednejte“, „napište nám“', -9, '34 088 příspěvků', 2), ('Sleva nebo výprodej', -16, '41 173 příspěvků', 2)], 'cs')}
<p>Oblíbená rada „pište o zákazníkovi, ne o sobě“ se ve zhlédnutích neukázala, obojí vychází skoro stejně. Konkrétní cena a otázka hned na začátku trochu pomáhají. A co v popisku zní jako reklama, tedy sleva, „objednejte“ nebo vykřičník, spíš ubírá.</p>
{src('cs', '4,5 milionu příspěvků, rozdíl proti ostatním příspěvkům téhož profilu. Jde o běžné příspěvky, ne o placené reklamy.')}''')],
 'en/ad-copy-examples': [('How long it should be', f'''<h2>What words in a caption do to views</h2>
{bars2([('A price', 7, '81,302 posts', 2), ('Starts with a question', 5, '185,590 posts', 1), ('Mistake, never, stop', 3, '217,199 posts', 1), ('Talks about the company (we, our)', -3, '428,718 posts', 1), ('Talks about you (you, your)', -4, '843,951 posts', 1), ('An exclamation mark', -5, '1.1 million posts', 1), ('“Free”', -8, '56,324 posts', 2), ('“Order now”, “DM us”', -9, '34,088 posts', 2), ('A discount or a sale', -16, '41,173 posts', 2)], 'en')}
<p>The popular advice to write about the customer instead of yourself doesn’t show up in views. Both come out almost the same. A plain price and a question right at the start help a little. And whatever sounds like an ad in a caption, such as a discount, “order now” or an exclamation mark, tends to cost you.</p>
{src('en', '4.5 million posts, compared with the other posts of the same profile. These are ordinary posts, not paid ads.')}''')],
 'storytelling': [('Kde takové příběhy vzít', f'''<h2>Co o příbězích říkají čísla</h2>
{bars2([('První díl příběhu', 23, '16 724 příspěvků', 3), ('Odpověď na něčí otázku', 12, '155 412 příspěvků', 1), ('Druhý a další díl', 7, '41 274 příspěvků', 2), ('Storytime', 5, '43 421 příspěvků', 3), ('Zákulisí', -16, '7 441 příspěvků', 6), ('Den v životě', -27, '4 685 příspěvků', 5)], 'cs')}
<p>Rozdíl je v tom, jestli je na co čekat. „Den v životě“ a „zákulisí“ slibují jen to, že se něco bude dít. Příběh na díly a odpověď mají konec, kvůli kterému člověk zůstane. Totéž jsme viděli v reklamách tří našich značek: příběh, ve kterém se něco změní, souvisel s tím, jestli se lidé zastaví, víc než cokoli jiného, co jsme měřili.</p>
{src('cs', '4,5 milionu příspěvků, rozdíl proti ostatním příspěvkům téhož profilu.')}''')],
 'capcut': [(None, f'''<h2>Pomáhá hashtag #capcut?</h2>
<p>Zhlédnutím ne. Příspěvky s ním jich mají o 9 procent méně než ostatní příspěvky stejných profilů, měřili jsme jich 110 tisíc. Lidé je posílají dál a ukládají skoro stejně často jako jiné. Většinou jde o hotové šablony a ty vaši firmu od ostatních neodliší.</p>
{src('cs')}''')],
 # ---- peníze
 'marketingova-agentura': [('Kdy ji nepotřebujete', f'''<h2>O kolik vám musí pomoct, aby se zaplatila</h2>
<p>Odměna agentury je součást ceny za zákazníka. Dosaďte svoje čísla a uvidíte, o kolik ji musí srazit, abyste na tom nebyli hůř než teď.</p>
{calc('agentura', 'cs')}''')],
 'ppc-reklama': [('První kampaň krok za krokem', f'''<h2>Kolik zákazníků za to dostanete</h2>
{calc('ppc', 'cs')}''')],
 'remarketing': [('Kolik do něj dát', f'''<h2>Spočítejte si strop</h2>
<p>Lidí, kteří u vás byli, je jen tolik, kolik jich je. Když do nich pustíte víc peněz, uvidí jen častěji totéž.</p>
{calc('remarketing', 'cs')}''')],
 'en/retargeting-ads': [(None, f'''<h2>Work out your ceiling</h2>
<p>There are only so many people who have been to your website. Put in more money and they just see the same ad more often.</p>
{calc('remarketing', 'en')}''')],
 'facebook-pixel': [(None, f'''<h2>Kterou událost nahlásit jako cíl</h2>
<p>Tu poslední, tedy nákup, rezervaci nebo odeslanou poptávku. U jednoho e-shopu z naší skupiny jsme ve stejných měsících porovnali kampaně nastavené na nákup s kampaněmi nastavenými na přidání do košíku. Nákup z těch druhých vyšel pětkrát dráž, i když šlo o stejné zboží.</p>''')],
 'meta-business-suite': [(None, f'''<h2>Nabídnuté „nejlepší časy“ berte s rezervou</h2>
<p>Business Suite umí doporučit, kdy příspěvek zveřejnit. V našich datech se ale hodiny mezi sedmou ráno a jedenáctou večer liší jen asi o čtyři procenta a víkend je proti průměru týdne lepší o pouhá tři. Na jednom příspěvku to nepoznáte. Plánujte tedy tak, aby to vyhovovalo vám. Podrobně je to ve studii <a href="/kdy-pridavat-prispevky-na-instagram-a-tiktok/">kdy přidávat příspěvky</a>.</p>''')],
 'reklama-pro-male-firmy': [(None, f'''<h2>Počítejte s tím, že většina pokusů nevyjde</h2>
<p>Typické místní firmě přinese kolem 60 procent všech zhlédnutí jediná desetina příspěvků. Neznamená to, že ostatní jsou zbytečné. Znamená to, že dopředu nevíte, který to bude. Rozpočet na obsah proto rozdělte na víc levných pokusů, ne na jeden drahý, a do reklamy pošlete až to, co lidi zaujalo samo.</p>
{src('cs', '1 073 místních firem s aspoň dvaceti příspěvky.')}''')],
 'en/social-media-marketing-for-small-business': [(None, f'''<h2>Expect most attempts to go nowhere</h2>
<p>For a typical local business, one tenth of posts brings about 60 percent of all views. That does not make the rest useless. It means you cannot know in advance which one it will be. So spread your content budget over many cheap attempts instead of one expensive video, and put ad money only behind what people liked on their own.</p>
{src('en', '1,073 local businesses with at least twenty posts.')}''')],
 # ---- TikTok
 'reklama-na-tiktoku': [('Pro koho TikTok dává smysl', f'''<h2>Jak vypadají skutečné reklamy na TikToku</h2>
{tiles([('34 s', 'je obvyklá délka placené reklamy, u prodejců s obchodem na TikToku 24 s'), ('68 %', 'jich má vlastní zvuk, ne písničku z knihovny'), ('12', 'lajků mají na tisíc zhlédnutí, běžný příspěvek v téže databázi 45')])}
<p>Rozebrali jsme 69 284 placených reklam od 32 tisíc účtů. Prostřední polovina z nich má 19 až 57 vteřin. Reklamu nehodnoťte podle lajků, má jich zhruba čtyřikrát méně než běžný příspěvek. Kolik která prodala, z dat nepoznáme, takže je berte jako přehled toho, co firmy pouštějí, ne jako návod.</p>
{src('cs')}''')],
 'en/tiktok-ads-for-business': [(None, f'''<h2>What real TikTok ads look like</h2>
{tiles([('34 s', 'is the usual length of a paid ad, 24 s for sellers with a TikTok Shop'), ('68%', 'use their own sound, not a song from the library'), ('12', 'likes per thousand views, an ordinary post in the same database gets 45')])}
<p>We went through 69,284 paid ads from 32,000 accounts. The middle half of them run 19 to 57 seconds. Don’t judge an ad by its likes, because it gets about a quarter as many as an ordinary post. The data does not show how much each one sold, so take this as a picture of what companies run, not as a recipe.</p>
{src('en')}''')],
 # ---- fotky a rozměry
 'rozmery-na-instagram-facebook-a-tiktok': [(0, f'''<h2>Ořízněte si fotku na správný rozměr</h2>
<p>Vyberte fotku a místo, kam půjde. Ukážeme, co aplikace zakryje nebo ořízne, a stáhnete si hotový soubor.</p>
{orez('cs', 'post')}'''), ('TikTok a YouTube Shorts', f'''<h2>Úvodní fotka na Facebook</h2>
<p>Připravte ji v rozměru 1640 × 624 pixelů a důležité věci držte ve středních 1100 pixelech. Počítač ukáže celou šířku jako 820 × 312, telefon ji zobrazí jako 640 × 360 a kraje ořízne. Vyberte fotku a uvidíte, co z ní na telefonu zbude:</p>
{orez('cs', 'cover')}
{sablona('uvodni-fotka-facebook.png', 'Šablona úvodní fotky na Facebook 1640 × 624 pixelů s vyznačenou částí, kterou vidí i telefon', 'Stáhnout šablonu', 1640, 624)}
<p>Osobní profil má stejný rozměr jako stránka, skupina 1640 × 856. Na úvodní fotku dejte místo, kde se to u vás děje, a jednu větu, co děláte a kde. S textem ji uložte jako PNG, ať není rozmazaná.</p>''')],
 'en/social-media-image-sizes': [(0, f'''<h2>Crop your photo to the right size</h2>
<p>Pick a photo and where it is going. We show what the app covers or cuts off, and you download the finished file.</p>
{orez('en', 'post')}'''), ('TikTok and YouTube Shorts', f'''<h2>Facebook cover photo size</h2>
<p>Make it 1640 × 624 pixels and keep everything important in the middle 1100. Computers show the full width at 820 × 312, phones show it at 640 × 360 and cut the sides. Pick a photo and see what is left of it on a phone:</p>
{orez('en', 'cover')}
{sablona('facebook-cover-template.png', 'Facebook cover photo template, 1640 by 624 pixels, with the area that phones show marked', 'Download the template', 1640, 624)}
<p>A personal profile uses the same size as a page, a group 1640 × 856. Show the place where it happens and one sentence about what you do and where. If there is text on it, save it as a PNG so it does not get blurry.</p>''')],
 'karusel-na-instagramu': [('Úvodní obrázek rozhoduje', f'''<h2>Srovnejte fotky na jeden rozměr</h2>
<p>Instagram ořízne celý karusel podle prvního obrázku. Vyberte všechny fotky naráz, u každé posuňte, co má být vidět, a stáhněte je stejně velké.</p>
{orez('cs', 'post')}''')],
 'en/instagram-carousel': [('The first slide decides', f'''<h2>Bring your photos to one size</h2>
<p>Instagram crops the whole carousel to match the first slide. Pick all your photos at once, choose what should be visible in each and download them in the same size.</p>
{orez('en', 'post')}''')],
 'titulky-do-videa': [(None, f'''<h2>Zkontrolujte si, co titulky zakryje</h2>
<p>Udělejte z videa snímek obrazovky a otevřete ho tady. Červená místa v Reels zakryje popisek a tlačítka, tam titulky nepatří.</p>
{orez('cs', 'reels')}''')],
 'en/how-to-add-captions-to-video': [(None, f'''<h2>Check what covers your captions</h2>
<p>Take a screenshot of your video and open it here. The red areas in Reels are covered by the caption and buttons, so keep your text out of them.</p>
{orez('en', 'reels')}''')],
 'video-z-fotek': [(None, f'''<h2>Proč nestačí fotky jen prostřídat</h2>
<p>Videa, která jejich autoři označili jako slideshow nebo photo dump, měla o 24 procent méně zhlédnutí než ostatní příspěvky stejných profilů. Bylo jich 1 005 a odchylka je 16 procent, směr je ale jasný: samotné střídání fotek lidi neudrží. Dejte jim pořadí, ve kterém se něco stane, a hlas nebo zvuk místa.</p>
{src('cs')}''')],
}
SCEN = {'cs': [('restaurace', 'Restaurace a kavárny'), ('salony', 'Salony a wellness'), ('e-shopy', 'E-shopy'), ('remeslniky', 'Řemeslníci a služby'), ('hotely', 'Hotely a penziony'), ('fitness', 'Fitness a trenéři'), ('autoservisy', 'Autoservisy'), ('pekarny-a-cukrarny', 'Pekárny a cukrárny')],
        'en': [('restaurants', 'Restaurants and cafes'), ('salons', 'Salons and spas'), ('ecommerce', 'Online stores'), ('home-services', 'Home services'), ('hotels', 'Hotels and B&amp;Bs'), ('gyms', 'Gyms and trainers')]}
KUSY['scenar-k-reklame'] = [(None, '<h2>Další scénáře podle oboru</h2>\n<p>Ke každému oboru máme dva hotové scénáře, i s tím, co má být slyšet.</p>\n<ul>' + ''.join(f'<li><a href="/reklamni-videa-pro-{a}/">{b}</a></li>' for a, b in SCEN['cs']) + '</ul>')]
KUSY['en/video-script-examples'] = [(None, '<h2>More scripts by industry</h2>\n<p>Each industry page has two ready scripts, including what people should hear.</p>\n<ul>' + ''.join(f'<li><a href="/en/video-ads-for-{a}/">{b}</a></li>' for a, b in SCEN['en']) + '</ul>')]


def vloz(slug, body):
    """pred: text nadpisu, před který kus patří, 0 = úplně na začátek, None = na konec textu (před ukázky videí)."""
    for pred, h in KUSY.get(slug, ()):
        if pred == 0: body = h + '\n' + body
        elif pred is None: body = body.replace('<!--videa-->', h + '\n<!--videa-->', 1) if '<!--videa-->' in body else body + '\n' + h
        else:
            a = f'<h2>{pred}</h2>'
            if body.count(a) != 1: raise SystemExit(f'navic: {slug} nemá nadpis {pred}')
            body = body.replace(a, h + '\n' + a)
    return body
