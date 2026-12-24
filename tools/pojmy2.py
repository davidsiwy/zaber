"""Pojmy a návody, druhá část: remarketing, pixel, algoritmus, dosah, copywriting, storytelling, PPC, influencer, karusel."""
from kusy import copylist, bars2
from pages import ul, ol
from pojmy import p, tab

# ------------------------------------------------------------------ Remarketing
p('cs', 'remarketing', 'Remarketing: co to je a jak ho nastavit v malé firmě | Reklo',
  'Remarketing ukazuje reklamu lidem, kteří už byli na vašem webu nebo profilu. Kdy se vyplatí, jak ho nastavit na Facebooku a proč na něm nestavět všechno.',
  'Remarketing: co to je a kdy se vyplatí',
  'Remarketing (také retargeting) je reklama pro lidi, kteří vás už znají: byli na webu, dali něco do košíku, viděli vaše video nebo vás sledují. Bývá nejlevnější na nákup, ale sám o sobě firmu nerozroste.',
  f'''<h2>Komu ji ukazovat</h2>
{tab(('Skupina', 'Jak dlouho zpátky', 'Co jim říct'), [('Dali do košíku a nedokoupili', '7 až 14 dní', 'Připomeňte věc, odpovězte na doručení a vrácení'), ('Prohlíželi produkt nebo službu', '30 dní', 'Ukažte ji používanou, přidejte zkušenost zákazníka'), ('Viděli většinu videa', '60 dní', 'Konkrétní nabídka s termínem'), ('Zákazníci', '60 až 180 dní', 'Co je nového, co se hodí k tomu, co mají')])}
<h2>Jak ho nastavit na Facebooku a Instagramu</h2>
{ol(['<b>Nasaďte na web pixel.</b> Bez něj Meta neví, kdo u vás byl. Návod je na stránce <a href="/facebook-pixel/">Facebook pixel</a>.', '<b>Vytvořte vlastní okruh uživatelů.</b> Ve Správci reklam v části Okruhy uživatelů vyberte web, video nebo profil a počet dní.', '<b>Vyřaďte ty, kdo už nakoupili.</b> Nic neotráví víc než reklama na věc, která leží doma na stole.', '<b>Připravte jiné video než pro nové lidi.</b> Kdo vás zná, nepotřebuje představení. Potřebuje důvod to dokončit.'])}
<h2>Kolik do něj dát</h2>
<p>Malé firmě s pár stovkami návštěv měsíčně stačí desetina rozpočtu, často ani nemusí mít zvláštní kampaň. Meta dnes v běžné kampani sama najde i lidi, kteří u vás byli. Zvláštní remarketing dává smysl, když máte na web aspoň několik tisíc lidí měsíčně nebo prodáváte něco, na co se lidé rozmýšlejí týdny.</p>
<h2>Na co pozor</h2>
{ul(['<b>Vypadá líp, než je.</b> Část lidí by nakoupila i bez reklamy. Vysoký <a href="/roas/">ROAS</a> remarketingu proto neznamená, že do něj patří celý rozpočet.', '<b>Rychle se okouká.</b> Skupina je malá, stejné video uvidí za týden desetkrát. Měňte ho častěji.', '<b>Souhlas s cookies.</b> Měřit a oslovovat smíte jen lidi, kteří na webu souhlasili.'])}''',
  [('Jaký je rozdíl mezi remarketingem a retargetingem?', 'Dnes prakticky žádný. Remarketing říká hlavně Google, retargeting ostatní.'), ('Kolik lidí potřebuju, aby remarketing fungoval?', 'Technicky stačí sto, rozumně aspoň tisíc. S menší skupinou uvidí pár lidí reklamu pořád dokola.'), ('Funguje remarketing bez cookies?', 'Zčásti. Lidé, kteří viděli vaše video nebo profil přímo na Instagramu, žádné cookies nepotřebují.')],
  ['Remarketing míří na lidi, kteří vás už znají.', 'Potřebujete pixel, vlastní okruh uživatelů a jiné video než pro nové lidi.', 'Vyřaďte ty, kdo už nakoupili.', 'Vysoký ROAS remarketingu neznamená, že do něj patří celý rozpočet.'], 'Remarketing', ('facebook-pixel', 'roas', 'jak-udelat-reklamu-na-facebooku'), 'en/retargeting-ads')
p('en', 'retargeting-ads', 'Retargeting Ads: How They Work and When to Use Them | Reklo',
  'Retargeting ads reach people who already visited your website or watched your videos. Who to target, how to set it up on Meta and why not to spend it all there.',
  'Retargeting ads',
  'Retargeting (or remarketing) shows ads to people who already know you: they visited your website, added something to the cart, watched your video or follow you. It is usually the cheapest way to get a sale, but on its own it will not grow your business.',
  f'''<h2>Who to show them to</h2>
{tab(('Group', 'How far back', 'What to tell them'), [('Added to cart, did not buy', '7 to 14 days', 'Remind them, answer questions about shipping and returns'), ('Viewed a product or service', '30 days', 'Show it in use, add a customer\'s experience'), ('Watched most of a video', '60 days', 'A specific offer with a date'), ('Customers', '60 to 180 days', 'What is new and what goes with what they have')])}
<h2>How to set it up on Facebook and Instagram</h2>
{ol(['<b>Install the pixel.</b> Without it Meta does not know who visited. See the <a href="/en/meta-pixel/">Meta pixel guide</a>.', '<b>Create a custom audience.</b> In Ads Manager, open Audiences, choose website, video or profile, and the number of days.', '<b>Exclude people who bought.</b> Nothing annoys more than an ad for something that is already on your table.', '<b>Use a different video than for new people.</b> Those who know you do not need an introduction. They need a reason to finish.'])}
<h2>How much to spend on it</h2>
<p>A small business with a few hundred visits a month can spend a tenth of its budget here, and often needs no separate campaign at all. Meta now finds past visitors on its own inside a regular campaign. A separate one makes sense once you have a few thousand visitors a month, or sell something people think about for weeks.</p>
<h2>What to watch out for</h2>
{ul(['<b>It looks better than it is.</b> Some of these people would have bought anyway, so a high <a href="/en/roas-calculator/">ROAS</a> does not mean the whole budget belongs here.', '<b>It wears out fast.</b> The group is small, and the same video comes up ten times in a week. Change it more often.', '<b>Consent.</b> In Europe and in several US states people can refuse tracking, and you have to respect that.'])}''',
  [('What is the difference between retargeting and remarketing?', 'Today practically none. Google says remarketing, almost everyone else says retargeting.'), ('How big does the audience have to be?', 'A hundred people is the technical minimum, a thousand is reasonable. With fewer, a handful of people see the ad over and over.'), ('Does retargeting work without cookies?', 'Partly. People who watched your video or visited your profile inside Instagram need no cookies at all.')],
  ['Retargeting reaches people who already know you.', 'You need the pixel, a custom audience and a different video than for new people.', 'Exclude those who already bought.', 'A high ROAS here does not mean the whole budget belongs here.'], 'Retargeting ads', ('meta-pixel', 'roas-calculator', 'how-to-make-a-facebook-ad'), 'remarketing')

# ------------------------------------------------------------------ Pixel
p('cs', 'facebook-pixel', 'Facebook pixel (Meta pixel): co to je a jak ho nasadit | Reklo',
  'Facebook pixel je kousek kódu na webu, který řekne reklamě, kdo nakoupil. Jak ho získat, vložit do Shoptetu, WordPressu nebo Webflow a jak ověřit, že měří.',
  'Facebook pixel: co to je a jak ho nasadit',
  'Facebook pixel, dnes oficiálně Meta pixel, je krátký kód na vašem webu. Řekne reklamnímu systému, kdo z reklamy opravdu nakoupil nebo poslal poptávku. Bez něj Meta pouští reklamu naslepo a hledá lidi, kteří rádi klikají, ne ty, kdo kupují.',
  f'''<h2>Jak pixel získat</h2>
{ol(['Otevřete <b>Správce událostí</b> (Events Manager) na business.facebook.com.', 'Klepněte na <b>Připojit zdroje dat</b> a vyberte Web.', 'Pojmenujte ho podle firmy a zadejte adresu webu.', 'Zkopírujte si <b>ID</b>. Je to dlouhé číslo, víc většinou potřebovat nebudete.'])}
<h2>Kam ho vložit</h2>
{tab(('Web běží na', 'Kam s ním'), [('Shoptet', 'V administraci v nastavení propojení s Facebookem vložte ID pixelu. Nákupy a košík pak měří sám'), ('WordPress a WooCommerce', 'Oficiální doplněk Facebook for WooCommerce nebo doplněk na vkládání kódu do hlavičky'), ('Webflow', 'Nastavení webu, Aplikace a integrace, Meta Pixel'), ('Shopify', 'Aplikace Facebook a Instagram, zapněte sdílení údajů'), ('Vlastní web', 'Kód do hlavičky všech stránek, událost Lead na stránku s poděkováním')])}
<h2>Které události měřit</h2>
{ul(['<b>Purchase</b> s částkou, když prodáváte přes e-shop.', '<b>Lead</b>, když vám chodí poptávky.', '<b>Schedule</b>, když se u vás rezervuje termín.', 'PageView se posílá samo. Podle něj ale kampaň nikdy nenastavujte, najde vám lidi, kteří web jen otevřou.'])}
<h2>Jak ověřit, že měří</h2>
<p>Ve Správci událostí otevřete záložku Testovat události, zadejte adresu webu a projděte nákup jako zákazník. Každý krok se během pár vteřin objeví v seznamu. Pokud se nákup objeví dvakrát, máte kód na webu dvakrát, třeba od staré agentury.</p>
<h2>Cookies a souhlas</h2>
<p>Pixel smí měřit teprve potom, co návštěvník v liště odsouhlasí marketingové cookies. Část nákupů se proto nikdy nezapočítá a čísla v Metě budou nižší než ve vašem účetnictví. Pomáhá Conversions API, které posílá objednávky přímo ze serveru. Shoptet i Shopify ho umí zapnout bez programátora.</p>''',
  [('Je Facebook pixel zdarma?', 'Ano. Platíte jen za reklamu.'), ('Je rozdíl mezi Facebook pixelem a Meta pixelem?', 'Ne, jde o stejnou věc. Jméno se změnilo, když se firma v roce 2021 přejmenovala na Meta.'), ('Potřebuju pixel, když mi lidé jen volají?', 'Na webu měřte klepnutí na telefonní číslo jako událost Contact. Kdo web nemá, může pustit kampaň přímo na zprávy nebo hovory a pixel nepotřebuje.'), ('Kolik nákupů pixel potřebuje, aby se reklama naučila?', 'Meta uvádí kolem padesáti událostí týdně na sadu reklam. Když tolik nákupů nemáte, slučte kampaně do jedné.')],
  ['Pixel říká reklamě, kdo opravdu nakoupil.', 'Ve většině systémů stačí vložit ID, kód psát nemusíte.', 'Měřte Purchase, Lead nebo Schedule, ne jen návštěvu stránky.', 'Smí měřit až po souhlasu s cookies.'], 'Facebook pixel', ('remarketing', 'jak-udelat-reklamu-na-facebooku', 'cpa'), 'en/meta-pixel', kind='navod')
p('en', 'meta-pixel', 'Meta Pixel (Facebook Pixel): What It Is and Setup Guide | Reklo',
  'The Meta pixel tells your ads who actually bought. How to get your pixel ID, add it to Shopify, WordPress or Webflow, choose events and check that it works.',
  'Meta pixel: what it is and how to set it up',
  'The Meta pixel, once called the Facebook pixel, is a short piece of code on your website. It tells the ad system who really bought or sent a request. Without it Meta runs your ads blind and looks for people who like to click, not for people who buy.',
  f'''<h2>How to get your pixel</h2>
{ol(['Open <b>Events Manager</b> at business.facebook.com.', 'Choose <b>Connect data sources</b> and select Web.', 'Name it after your business and enter your website address.', 'Copy the <b>ID</b>. It is a long number, and usually all you need.'])}
<h2>Where to put it</h2>
{tab(('Your site runs on', 'What to do'), [('Shopify', 'Install the Facebook & Instagram app and turn on data sharing'), ('WordPress and WooCommerce', 'Use the official Facebook for WooCommerce plugin, or any plugin that adds code to the header'), ('Webflow', 'Site settings, Apps & Integrations, Meta Pixel'), ('Squarespace or Wix', 'Paste the ID in the marketing or integrations settings'), ('A custom site', 'Add the code to the header of every page and a Lead event to the thank-you page')])}
<h2>Which events to track</h2>
{ul(['<b>Purchase</b> with the amount, if you sell online.', '<b>Lead</b>, if you get requests.', '<b>Schedule</b>, if people book appointments.', 'PageView is sent automatically. Never optimize a campaign for it, or you will get people who only open the page.'])}
<h2>How to check that it works</h2>
<p>In Events Manager open the Test events tab, enter your address and go through a purchase like a customer. Each step appears in the list within seconds. If the purchase shows up twice, the code is on your site twice, perhaps from a previous agency. The free Meta Pixel Helper extension for Chrome shows the same thing page by page.</p>
<h2>Consent and missing purchases</h2>
<p>Where the law asks for consent, the pixel may only start after a visitor agrees. Some purchases will never be counted, and the numbers in Meta will be lower than in your books. The Conversions API helps, because it sends orders straight from the server. Shopify and WooCommerce can turn it on without a developer.</p>''',
  [('Is the Meta pixel free?', 'Yes. You only pay for ads.'), ('Is the Facebook pixel the same as the Meta pixel?', 'Yes. The name changed after the company became Meta in 2021.'), ('What is the Meta Pixel Helper?', 'A free Chrome extension that shows which pixels and events run on the page you have open.'), ('How many events does it need to learn?', 'Meta talks about roughly fifty events per week for each ad set. If you do not have that many purchases, merge your campaigns into one.')],
  ['The pixel tells your ads who really bought.', 'On most platforms you only paste an ID.', 'Track Purchase, Lead or Schedule, not just page views.', 'Test it by going through a purchase yourself.'], 'Meta pixel', ('retargeting-ads', 'how-to-make-a-facebook-ad', 'cost-per-acquisition'), 'facebook-pixel', kind='navod')

# ------------------------------------------------------------------ Algoritmus
p('cs', 'algoritmus-instagramu', 'Algoritmus Instagramu 2027: podle čeho řadí příspěvky | Reklo',
  'Jak funguje algoritmus Instagramu: tři signály, které podle šéfa Instagramu váží nejvíc, čím se liší Reels od Stories a co ukázalo 4,5 milionu příspěvků.',
  'Algoritmus Instagramu: jak funguje a co s ním může malá firma dělat',
  'Instagram nemá jeden algoritmus, ale několik: jiný pro Reels, jiný pro příspěvky a jiný pro Stories. Všechny odhadují totéž, tedy jestli vás obsah udrží. Tady je, co o nich víme přímo od Instagramu, a co jsme ověřili na datech.',
  f'''<h2>Tři signály, které váží nejvíc</h2>
<p>Šéf Instagramu Adam Mosseri je pojmenoval v lednu 2025 a od té doby se na nich nic nezměnilo:</p>
{ol(['<b>Jak dlouho se lidé dívají.</b> Nejdůležitější ze všech. U Reels rozhoduje, jestli zůstanou přes první vteřiny a kolik videa vidí.', '<b>Kolik lidí si příspěvek pošle do zpráv.</b> Pomáhá hlavně k lidem, kteří vás nesledují.', '<b>Kolik lidí dá lajk.</b> Pomáhá víc u těch, kdo vás už sledují.'])}
<p>U posledních dvou se počítá podíl z lidí, kteří příspěvek viděli, ne celkový počet. Malý účet proto není v nevýhodě.</p>
<h2>Čím se jednotlivá místa liší</h2>
{tab(('Místo', 'Koho zasáhne', 'Co rozhoduje'), [('Reels', 'hlavně lidi, kteří vás neznají', 'sledování do konce, posílání ve zprávách'), ('Hlavní kanál', 'sledující a část nových lidí', 'čas u příspěvku, komentáře, lajky, uložení'), ('Stories', 'jen sledující', 'jak často vás otevírají a odepisují'), ('Vyhledávání', 'kdokoli', 'slova v popisku, ve jméně a v biu')])}
<h2>Co jsme ověřili na datech</h2>
<p>Porovnali jsme 4,5 milionu příspěvků ze 172 tisíc profilů na TikToku, který funguje podobně. Každý příspěvek jsme srovnali s ostatními od téhož autora:</p>
{bars2([('pokračování', 17.2), ('odpověď na komentář', 13), ('něco vtipného', 11.5), ('cena v popisku', 10), ('návod', 6.8), ('hashtag #viral', 6.2), ('nejlepší proti nejhorší denní hodině', 4), ('výzva „sledujte nás“', -10.6), ('soutěž', -14.6)], 'cs', 'Rozdíl v počtu zhlédnutí proti obvyklému příspěvku stejného profilu.', 0)}
<p>Hodina zveřejnění, délka a hashtagy dohromady nevysvětlí ani půl procenta rozdílů. Rozhoduje, o čem video je a jestli má člověk důvod se dívat dál. Celé výsledky jsou ve studii o tom, <a href="/co-zvysuje-dosah-na-instagramu-a-tiktoku/">co opravdu zvyšuje dosah</a>.</p>
<h2>Pověry, na které se můžete vykašlat</h2>
{ul(['<b>„Po zveřejnění musíte hodinu reagovat.“</b> Odpovídat je slušnost, trik to není.', '<b>„Firemní účet má menší dosah.“</b> Instagram to opakovaně popřel.', '<b>„Musíte přidávat denně.“</b> Lepší je jeden příspěvek, který lidé dokoukají, než sedm, které přejedou.', '<b>„Úprava popisku dosah zabije.“</b> Nic takového Instagram neuvádí.'])}
<h2>Co z toho plyne pro vás</h2>
{ol(['Začátek natočte tak, aby člověk chtěl vědět, jak to dopadne.', 'Točte věci, které někdo pošle dál: „tohle je přesně táta“.', 'Do popisku napište normální větou, co děláte a kde.', 'Neukazujte cizí videa s vodoznakem. Instagram od dubna 2026 omezuje dosah účtům, které obsah jen přebírají.'])}''',
  [('Jak resetovat algoritmus Instagramu?', 'V nastavení v části Předvolby obsahu můžete vynulovat doporučený obsah. Změní to, co vidíte vy, ne kolik lidí vidí vaše příspěvky.'), ('Proč mi klesl dosah na Instagramu?', 'Nejčastěji proto, že poslední příspěvky lidé opouštěli dřív. Porovnejte průměrnou dobu sledování za poslední měsíc s tím předchozím.'), ('Pomáhají hashtagy?', 'Síti pomáhají pochopit, o čem příspěvek je. Dosah samy nezvednou a od prosince 2025 jich smí být nejvýš pět.')],
  ['Nejvíc váží čas sledování, posílání ve zprávách a lajky v poměru k dosahu.', 'Reels ukazují lidem, kteří vás neznají, Stories jen sledujícím.', 'Hodina, délka ani hashtagy skoro nic nezmění.', 'Rozhoduje, jestli má člověk důvod dívat se dál.'], 'Algoritmus Instagramu', ('co-zvysuje-dosah-na-instagramu-a-tiktoku', 'jak-natocit-reels', 'engagement-rate'), 'en/instagram-algorithm', kind='navod')
p('en', 'instagram-algorithm', 'Instagram Algorithm 2027: How It Ranks Posts and Reels | Reklo',
  'How the Instagram algorithm works: the three signals its head says matter most, how Reels differ from Stories, and what 4.5 million posts showed about reach.',
  'How the Instagram algorithm works',
  'Instagram does not have one algorithm but several: one for Reels, one for the feed and one for Stories. They all guess the same thing, whether the content will hold you. Here is what Instagram itself says about them, and what we checked against data.',
  f'''<h2>The three signals that matter most</h2>
<p>Instagram head Adam Mosseri named them in January 2025, and they still hold:</p>
{ol(['<b>Watch time.</b> The most important of all. For Reels it matters whether people stay past the first seconds and how much of the video they see.', '<b>Sends per reach.</b> How many people send your post to someone in a message. This helps most with people who do not follow you.', '<b>Likes per reach.</b> These help more with people who already follow you.'])}
<p>The last two are counted as a share of the people who saw the post, not as a total. That is why a small account is not at a disadvantage.</p>
<h2>How the surfaces differ</h2>
{tab(('Surface', 'Who it reaches', 'What decides'), [('Reels', 'mostly people who do not know you', 'watching to the end, sends in messages'), ('Feed', 'followers and some new people', 'time spent, comments, likes, saves'), ('Stories', 'followers only', 'how often they open and answer you'), ('Search', 'anyone', 'words in your caption, name and bio')])}
<h2>What we checked against data</h2>
<p>We compared 4.5 million posts from 172,000 profiles on TikTok, which works in a similar way. Each post was measured against the other posts of the same author:</p>
{bars2([('part two', 17.2), ('reply to a comment', 13), ('something funny', 11.5), ('a price in the caption', 10), ('how-to', 6.8), ('hashtag #viral', 6.2), ('best vs worst daytime hour', 4), ('"follow us"', -10.6), ('giveaway', -14.6)], 'en', 'Difference in views compared with the usual post of the same profile.', 0)}
<p>The hour, the length and the hashtags together explain less than half a percent of the differences. What decides is the subject and whether people have a reason to keep watching. The full results are in our study on <a href="/en/what-gets-more-views-on-tiktok-and-instagram/">what actually gets more views</a>.</p>
<h2>Myths you can forget</h2>
{ul(['<b>"You must reply for an hour after posting."</b> Replying is polite, not a trick.', '<b>"Business accounts get less reach."</b> Instagram has denied this repeatedly.', '<b>"You have to post daily."</b> One post that people finish beats seven they scroll past.', '<b>"Editing the caption kills reach."</b> Instagram says nothing of the kind.'])}
<h2>What this means for you</h2>
{ol(['Film an opening that makes people want to know how it ends.', 'Film things people send to someone: "this is so my dad".', 'Say in a normal sentence what you do and where.', 'Do not repost other people\'s videos with a watermark. Since April 2026 Instagram limits the reach of accounts that only reuse content.'])}''',
  [('How do I reset my Instagram algorithm?', 'In settings, under Content preferences, you can reset suggested content. It changes what you see, not how many people see your posts.'), ('Why did my reach drop?', 'Most often because people left your recent posts sooner. Compare the average watch time of the last month with the month before.'), ('Do hashtags help?', 'They help the system understand the topic. They do not raise reach on their own, and since December 2025 you can use five at most.')],
  ['Watch time, sends per reach and likes per reach weigh the most.', 'Reels go to people who do not know you, Stories only to followers.', 'The hour, the length and hashtags change almost nothing.', 'What decides is a reason to keep watching.'], 'Instagram algorithm', ('what-gets-more-views-on-tiktok-and-instagram', 'how-to-make-reels-for-business', 'engagement-rate-calculator'), 'algoritmus-instagramu', kind='navod')

# ------------------------------------------------------------------ Dosah a zobrazení
p('cs', 'dosah-a-zobrazeni', 'Dosah, zobrazení a zhlédnutí: jaký je mezi nimi rozdíl | Reklo',
  'Dosah počítá lidi, zobrazení a zhlédnutí počítají, kolikrát se obsah ukázal. Co se na Instagramu změnilo v roce 2025, co je frekvence a kdy ji hlídat.',
  'Dosah a zobrazení: jaký je mezi nimi rozdíl',
  'Dosah říká, kolik různých lidí váš obsah vidělo. Zobrazení říká, kolikrát se ukázal. Když jeden člověk uvidí reklamu třikrát, je to dosah jedna a zobrazení tři.',
  f'''<h2>Čtyři pojmy vedle sebe</h2>
{tab(('Pojem', 'Co počítá', 'Kde ho najdete'), [('Dosah', 'různé lidi', 'Přehledy na Instagramu i Správce reklam'), ('Zobrazení', 'kolikrát se reklama ukázala', 'Správce reklam'), ('Zhlédnutí', 'kolikrát se video přehrálo nebo příspěvek ukázal, i opakovaně', 'Přehledy na Instagramu a Facebooku'), ('Frekvence', 'zobrazení děleno dosahem', 'Správce reklam')])}
<h2>Co se změnilo v roce 2025</h2>
<p>Instagram v dubnu 2025 zrušil u běžných příspěvků zobrazení i přehrání a všude ukazuje jedno číslo, zhlédnutí. Počítá i opakovaná přehrání, takže vypadá vyšší než dřívější zobrazení. Starší a novější měsíce proto neporovnávejte.</p>
<h2>Které číslo sledovat</h2>
{ul(['<b>U běžných příspěvků zhlédnutí a dosah mimo sledující.</b> Druhé ukáže, jestli vás nacházejí noví lidé.', '<b>U reklamy dosah a frekvenci.</b> Zobrazení samo o sobě neřekne, jestli jste oslovili tisíc lidí jednou, nebo sto lidí desetkrát.', '<b>U obojího hlavně to, co se stalo potom.</b> Rezervace, zpráva, nákup.'])}
<h2>Jaká frekvence je v pořádku</h2>
<p>Pro nové lidi bývá rozumné, když reklamu uvidí za týden v průměru jednou až dvakrát. Jakmile frekvence roste nad tři a cena za zákazníka s ní, lidé reklamu znají nazpaměť. Přidejte jiné video, vyšší rozpočet nepomůže.</p>
<h3>Příklad</h3>
<p>Rozpočet 5 000 Kč, <a href="/cpm/">CPM</a> 100 Kč, tedy 50 tisíc zobrazení. S frekvencí 1,5 reklamu uvidí 33 tisíc lidí, s frekvencí 5 jen 10 tisíc, zato pětkrát.</p>''',
  [('Co je lepší, dosah, nebo zobrazení?', 'Pro malou firmu dosah. Říká, kolik lidí o vás ví.'), ('Proč je zhlédnutí víc než dosah?', 'Protože se počítá i každé opakované přehrání. Video, které lidé pouštějí znovu, má zhlédnutí výrazně víc než dosah.'), ('Co je organický dosah?', 'Lidé, kteří příspěvek viděli bez placené reklamy.')],
  ['Dosah počítá lidi, zobrazení a zhlédnutí počítají ukázání.', 'Instagram od dubna 2025 používá všude zhlédnutí, včetně opakovaných.', 'Frekvence = zobrazení ÷ dosah. Nad tři za týden přidejte jiné video.'], 'Dosah a zobrazení', ('cpm', 'engagement-rate', 'algoritmus-instagramu'), 'en/reach-vs-impressions')
p('en', 'reach-vs-impressions', 'Reach vs Impressions vs Views: The Difference | Reklo',
  'Reach counts people, impressions and views count how many times content was shown. What changed on Instagram in 2025, what frequency is and when to watch it.',
  'Reach vs impressions: what is the difference?',
  'Reach is how many different people saw your content. Impressions are how many times it was shown. If one person sees your ad three times, that is a reach of one and three impressions.',
  f'''<h2>Four terms side by side</h2>
{tab(('Term', 'What it counts', 'Where to find it'), [('Reach', 'different people', 'Instagram insights and Ads Manager'), ('Impressions', 'how many times an ad was shown', 'Ads Manager'), ('Views', 'how many times a video played or a post was shown, repeats included', 'Instagram and Facebook insights'), ('Frequency', 'impressions divided by reach', 'Ads Manager')])}
<h2>What changed in 2025</h2>
<p>In April 2025 Instagram dropped impressions and plays for ordinary posts and now shows one number everywhere: views. It includes repeat plays, so it looks higher than the old impressions. Do not compare older and newer months.</p>
<h2>Which number to watch</h2>
{ul(['<b>For ordinary posts, views and reach among non-followers.</b> The second one shows whether new people are finding you.', '<b>For ads, reach and frequency.</b> Impressions alone do not say whether you reached a thousand people once or a hundred people ten times.', '<b>For both, what happened next.</b> A booking, a message, a sale.'])}
<h2>What frequency is healthy</h2>
<p>For new people, one or two times a week on average is reasonable. Once frequency climbs above three and your cost per customer climbs with it, people know the ad by heart. Add a different video. A bigger budget will not help.</p>
<h3>Example</h3>
<p>A $500 budget at a <a href="/en/cpm-calculator/">CPM</a> of $10 buys 50,000 impressions. At a frequency of 1.5 the ad reaches 33,000 people. At a frequency of 5 it reaches only 10,000, but five times each.</p>''',
  [('Is reach or impressions more important?', 'For a small business, reach. It tells you how many people know about you.'), ('Why are my views higher than my reach?', 'Because every repeat counts. A video people play again has far more views than reach.'), ('What is organic reach?', 'People who saw a post without paid advertising.')],
  ['Reach counts people, impressions and views count showings.', 'Since April 2025 Instagram uses views everywhere, repeats included.', 'Frequency = impressions ÷ reach. Above three a week, add a different video.'], 'Reach vs impressions', ('cpm-calculator', 'engagement-rate-calculator', 'instagram-algorithm'), 'dosah-a-zobrazeni')

# ------------------------------------------------------------------ Copywriting
PRED = [('Nabízíme široký sortiment kvalitních produktů.', 'Máme čtrnáct druhů chleba. Žitný bývá pryč do devíti.'), ('Jsme tým profesionálů s mnohaletou zkušeností.', 'Kotle opravujeme jedenáctou zimu.'), ('Zákazník je u nás na prvním místě.', 'Když to nesedne, přijedeme znovu a zadarmo.'), ('Neváhejte nás kontaktovat.', 'Pošlete fotku, cenu řekneme do hodiny.'), ('Užijte si nezapomenutelný relax.', 'Dvě hodiny, dva lidé, vířivka 38 stupňů. Telefon se nechává v šatně.')]
p('cs', 'copywriting', 'Copywriting: co to je, příklady a kolik stojí | Reklo',
  'Copywriting je psaní textů, po kterých se člověk rozhodne nakoupit, zavolat nebo přijít. Příklady před a po, pět pravidel a kdy se vyplatí najmout copywritera.',
  'Copywriting: co to je a jak psát, aby to lidé četli',
  'Copywriting je psaní textů, po kterých se má něco stát: člověk zavolá, objedná, přijde. Patří sem reklama, web, e-mail i popisek na Instagramu. Dobrý text přitom nezní jako reklama. Zní jako někdo, kdo svou práci zná.',
  f'''<h2>Pět vět před a po</h2>
{tab(('Takhle ne', 'Takhle ano'), PRED)}
<p>Rozdíl je pořád stejný. Vlevo věta, kterou by mohla mít na webu kterákoli firma. Vpravo něco, co může říct jen jedna.</p>
<h2>Pět pravidel</h2>
{ol(['<b>Pište o tom, co se dá ověřit.</b> Číslo, jméno, čas, místo. „Do devíti“ je silnější než „čerstvý“.', '<b>Začněte situací čtenáře.</b> „Kotel klepe a venku je minus deset“ zastaví toho, koho má.', '<b>Jedna věta, jedna myšlenka.</b> Když je v ní „a zároveň“, rozdělte ji.', '<b>Škrtněte první větu.</b> Většinou se jen rozepisujete a text začíná až druhou.', '<b>Přečtěte to nahlas.</b> Co byste neřekli zákazníkovi do očí, do textu nepatří.'])}
<h2>Postupy, které se vyplatí znát</h2>
{tab(('Postup', 'Jak jde za sebou', 'Kdy'), [('PAS', 'problém, co způsobuje, řešení', 'opravy, zdraví, úklid'), ('AIDA', 'pozornost, zájem, touha, krok', 'delší texty a stránky'), ('Před, po, most', 'jak to je, jak to bude, co je mezi tím', 'proměny, kurzy, rekonstrukce')])}
<p>Jsou to berličky. Kdo má co říct, obejde se bez nich. Kdo nemá, tomu nepomůžou.</p>
<h2>Kdy si najmout copywritera</h2>
<p>Vyplatí se u textů, které vydrží roky: hlavní stránka webu, popis služby, e-maily po objednávce. Agentury účtují za hodinu copywritera podle přehledu MediaGuru za rok 2026 v průměru kolem 2 500 Kč, lidé na volné noze výrazně méně. U popisků na Instagram, kterých potřebujete desítky měsíčně, to nedává smysl.</p>
<h2>Texty k reklamě</h2>
<p>Jak přesně postavit první řádek, délku a výzvu, najdete v návodu, <a href="/jak-napsat-text-k-reklame-na-facebooku/">jak napsat text k reklamě na Facebooku</a>. Reklo ke každému videu napíše text samo a vychází z toho, co opravdu máte na webu, takže nevymýšlí, co neplatí.</p>''',
  [('Jaký je rozdíl mezi copywritingem a copyrightem?', 'Copywriting je psaní textů. Copyright je autorské právo. Kromě podobného slova nemají nic společného.'), ('Kolik bere copywriter?', 'Agentury účtují v průměru kolem 2 500 Kč za hodinu, lidé na volné noze méně. Často se platí za stránku textu nebo za hotový celek.'), ('Může psát texty umělá inteligence?', 'Může, když jí dáte fakta. Bez nich napíše přesně ty věty z levého sloupce tabulky.')],
  ['Copywriting je psaní textů, po kterých člověk něco udělá.', 'Pište to, co může říct jen vaše firma: číslo, jméno, čas, místo.', 'Škrtněte první větu a přečtěte zbytek nahlas.'], 'Copywriting', ('jak-napsat-text-k-reklame-na-facebooku', 'storytelling', 'popisky-na-instagram'))

# ------------------------------------------------------------------ Storytelling
p('cs', 'storytelling', 'Storytelling: co to je a příklady pro malé firmy | Reklo',
  'Storytelling je vyprávění příběhu místo výčtu výhod. Jednoduchá stavba, čtyři hotové příklady pro malé firmy a jak příběh dostat do dvacetivteřinového videa.',
  'Storytelling: co to je a jak ho použít',
  'Storytelling znamená, že místo výčtu výhod vyprávíte, co se stalo. Funguje, protože lidé zapomenou čtrnáct let zkušeností, ale zapamatují si paní, která přinesla kotel po dědovi.',
  f'''<h2>Příběh má tři části</h2>
{ol(['<b>Někdo něco potřebuje.</b> Konkrétní člověk, konkrétní den.', '<b>Něco mu stojí v cestě.</b> Bez překážky to není příběh, ale oznámení.', '<b>Dopadne to nějak, co se nedalo čekat.</b> Aspoň trochu.'])}
<h2>Čtyři příklady</h2>
{tab(('Firma', 'Příběh'), [('Švadlena', 'Přišla nevěsta s šaty po babičce, dvě čísla malými. Do svatby zbývalo jedenáct dní. Rozpárali jsme je, použili látku z vlečky a babička je poznala, až když se nevěsta otočila.'), ('Autoservis', 'Pán říkal, že to klepe jen v zatáčkách doprava. Tři servisy nenašly nic. Bylo to pětikorunové kolečko v odkládací přihrádce.'), ('Penzion', 'Rezervovali si tři noci a první den chtěli odjet, protože tu není signál. Zůstali týden.'), ('Pekárna', 'První rok jsme rohlíky ráno vyhazovali. Pak si jedna učitelka řekla o tvrdé na knedlíky. Od té doby se nevyhazuje nic.')])}
<p>Příběhy jsou vymyšlené na ukázku, ten svůj vezměte ze skutečnosti. Ani v jednom není slovo kvalita, a přesto si o každé z těch firem něco myslíte.</p>
<h2>Kde takové příběhy vzít</h2>
{ul(['Na co se zákazníci ptají a co vás na tom překvapilo.', 'Zakázka, která skoro nedopadla.', 'Věc, kterou děláte jinak než ostatní, a proč jste s tím začali.', 'První den, první zákazník, největší chyba.'])}
<h2>Příběh ve dvaceti vteřinách</h2>
<p>Video nemá čas na úvod. Začněte uprostřed: „Měla jedenáct dní do svatby a šaty o dvě čísla menší.“ Pak ukažte práci a výsledek nechte na poslední tři vteřiny. Postup je v návodu, <a href="/jak-natocit-reels/">jak natočit Reels pro firmu</a>.</p>
<h2>Čemu se vyhnout</h2>
{ul(['<b>Vymyšleným zákazníkům.</b> Pozná se to a je to klamavé.', '<b>Příběhu o zakladateli, který měl sen.</b> Ten má každý.', '<b>Ponaučení na konci.</b> Když ho musíte vysvětlit, příběh nefungoval.'])}''',
  [('Co znamená storytelling?', 'Vyprávění příběhů. V marketingu to znamená ukázat firmu na tom, co se stalo, místo na tom, co o sobě tvrdí.'), ('Hodí se storytelling do reklamy?', 'Ano, hlavně u služeb a dražších věcí. U akce na dvoje boty stačí ukázat boty a cenu.'), ('Musí být příběh pravdivý?', 'Ano. Detaily, které by zákazníka prozradily, změňte, ale co se nestalo, nepište.')],
  ['Místo výhod vyprávějte, co se stalo.', 'Někdo něco potřebuje, něco mu stojí v cestě a nějak to dopadne.', 'Ve videu začněte uprostřed děje a výsledek nechte na konec.', 'Příběh musí být pravdivý.'], 'Storytelling', ('copywriting', 'napady-na-prispevky-na-instagram', 'jak-natocit-reels'))

# ------------------------------------------------------------------ PPC
p('cs', 'ppc-reklama', 'PPC reklama: co to je, kolik stojí a kde začít | Reklo',
  'PPC je reklama, za kterou platíte až po kliknutí. Rozdíl mezi Googlem, Sklikem a Metou, kolik stojí klik a jak si vybrat první kampaň pro malou firmu.',
  'PPC reklama: co to je a kde začít',
  'PPC (pay per click) je reklama, za kterou platíte až ve chvíli, kdy na ni někdo klikne. Patří sem reklama ve vyhledávání Googlu a Seznamu. Na Facebooku a Instagramu se platí za zobrazení, i když se jim často říká PPC taky.',
  f'''<h2>Vyhledávání, nebo sociální sítě</h2>
{tab(('', 'Google a Sklik', 'Facebook a Instagram'), [('Kdy vás člověk uvidí', 'když něco hledá', 'když se baví a nic nehledá'), ('Na co se hodí', 'havárie, konkrétní služba, konkrétní výrobek', 'věci, o které si lidé neříkají, ale chtějí je, když je vidí'), ('Co potřebujete', 'dobrou stránku a pár vět', 'video nebo fotku'), ('Kde to vázne', 'málo lidí to hledá', 'video, které nikoho nezastaví')])}
<p>Instalatér s prasklou trubkou patří do vyhledávání. Dort k narozeninám, víkendový pobyt nebo nová barva vlasů na Instagram. A když lidé vaši značku začnou znát ze sítí, začnou ji hledat i v Googlu.</p>
<h2>Kolik PPC stojí</h2>
<p>Cenu kliku určuje aukce, tedy hlavně to, kolik firem chce totéž slovo. V Česku se klik pohybuje od pár korun u běžných věcí až po desítky korun u půjček, právníků nebo oken. Vlastní odhad spočítáte z <a href="/cpc/">CPC</a> a toho, kolik lidí z webu nakoupí.</p>
<h2>První kampaň krok za krokem</h2>
{ol(['<b>Vyberte jednu službu.</b> Ne celou firmu.', '<b>Sepište, co by člověk napsal do vyhledávače.</b> „Oprava kotle Kladno“, ne „topenářské práce“.', '<b>Napište stránku přesně k tomu.</b> S cenou, místem a telefonem hned nahoře.', '<b>Dejte 150 až 300 Kč denně na dva týdny.</b> Méně neukáže nic.', '<b>Projděte, na jaká slova se reklama ukázala.</b> Nesmysly vylučte. V první kampani jich bývá třetina.'])}
<h2>Potřebujete PPC specialistu?</h2>
<p>Do zhruba deseti tisíc korun měsíčně v reklamě si většinou vystačíte sami, správa by stála skoro tolik co reklama. Nad třicet tisíc se dobrý člověk zaplatí. Ptejte se ho, kolik bude stát zákazník, ne kolik bude kliknutí.</p>''',
  [('Co znamená zkratka PPC?', 'Pay per click, tedy platba za kliknutí.'), ('Je reklama na Facebooku PPC?', 'Přísně vzato ne, platí se za zobrazení. V běžné řeči se tak ale označuje.'), ('Co je lepší, Google, nebo Sklik?', 'Google používá víc lidí, Seznam má silnější publikum mezi staršími lidmi. Začněte Googlem a Sklik přidejte, až první funguje.')],
  ['PPC znamená platbu za kliknutí, ne za zobrazení.', 'Co lidé hledají, patří do Googlu. Co chtějí, když to vidí, na Instagram.', 'Začněte jednou službou a 150 až 300 Kč denně.'], 'PPC reklama', ('cpc', 'kolik-stoji-reklama-na-facebooku', 'jak-udelat-reklamu-na-facebooku'))

# ------------------------------------------------------------------ Influencer
p('cs', 'influencer', 'Influencer: kdo to je a kolik stojí spolupráce v Česku | Reklo',
  'Kdo je influencer, kolik stojí spolupráce s mikroinfluencerem, jak poznat koupené sledující a zpráva, kterou mu můžete poslat. Pro malé firmy.',
  'Influencer: kdo to je a kdy se vyplatí malé firmě',
  'Influencer je člověk, jehož doporučení lidé na sítích poslouchají. Nemusí být slavný. Pro kavárnu v Olomouci má větší cenu olomoucká maminka s osmi tisíci sledujícími než herečka s půl milionem.',
  f'''<h2>Druhy influencerů a kolik stojí</h2>
{tab(('Druh', 'Sledujících', 'Orientační cena'), [('Nano', 'do 10 tisíc', 'často za výrobek, službu nebo pár tisíc korun'), ('Mikro', '10 až 30 tisíc', 'kolem 20 tisíc korun za jedno Reels'), ('Makro', 'stovky tisíc', 'desítky až stovky tisíc korun')])}
<p class="src">Cenu mikroinfluencerů uvedl pro MediaGuru v srpnu 2025 ředitel agentury Tomáš Urbánek. U nano tvůrců jde o náš odhad podle běžných domluv.</p>
<h2>Jak poznat, jestli za to stojí</h2>
{ol(['<b>Podívejte se, kdo komentuje.</b> Skutečné otázky, nebo řada srdíček od cizích účtů?', '<b>Porovnejte zhlédnutí se sledujícími.</b> Kdo má 50 tisíc sledujících a 900 zhlédnutí, tomu většina publika zmizela, nebo nikdy nebyla.', '<b>Nechte si poslat snímek přehledů.</b> Kolik lidí je z vašeho města a kolik jim je let.', '<b>Projděte poslední spolupráce.</b> Když každý týden miluje jinou kávu, vaši nikomu neprodá.'])}
<h2>Zpráva, na kterou dostanete odpověď</h2>
{copylist(['Dobrý den, líbilo se mi Vaše video o výletě na Svatý Kopeček. Máme kavárnu kousek pod ním. Přišla byste si k nám v červnu sednout s dětmi a natočit, jak to u nás vypadá? Občerstvení je na nás a rádi zaplatíme i za video. Kolik si za takovou spolupráci účtujete?'], 'cs')}
<p>Konkrétní video, konkrétní měsíc a otázka na cenu. Na hromadné „máme zájem o spolupráci“ nikdo neodpovídá.</p>
<h2>Na čem se domluvit předem</h2>
{ul(['Co přesně vznikne a kdy to vyjde.', 'Jestli smíte video použít v placené reklamě a jak dlouho. Často je to cennější než samotný příspěvek.', 'Že bude spolupráce označená. V Česku je neoznačená reklama nekalá praktika a odpovídá za ni i firma.', 'Kdo zodpoví dotazy v komentářích.'])}
<h2>Influencer, nebo vlastní reklama?</h2>
<p>Za 20 tisíc korun koupíte jedno Reels u mikroinfluencera, nebo zhruba 200 tisíc zobrazení vlastní reklamy ve vašem okolí. První možnost dává smysl, když potřebujete důvěru a tvář. Druhá, když potřebujete zákazníky každý týden. Nejlépe funguje spojit obojí, tedy natočit video s influencerem a pustit ho jako reklamu.</p>''',
  [('Kolik si vydělá influencer?', 'Hodně záleží na velikosti a oboru. Mikroinfluencer s 10 až 30 tisíci sledujícími bere v Česku kolem 20 tisíc korun za jedno Reels.'), ('Musí influencer označit reklamu?', 'Ano, i když dostal jen výrobek zdarma. Stačí jasné slovo spolupráce nebo reklama na viditelném místě.'), ('Jaký je rozdíl mezi influencerem a UGC tvůrcem?', 'Influencerovi platíte za jeho publikum, <a href="/ugc/">UGC tvůrci</a> jen za video, které použijete sami.')],
  ['Pro místní firmu má největší cenu malý tvůrce z okolí.', 'Mikroinfluencer stojí kolem 20 tisíc korun za Reels.', 'Chtějte vidět, odkud jsou jeho sledující.', 'Domluvte si právo pustit video jako vlastní reklamu.'], 'Influencer', ('ugc', 'kolik-stoji-reklama-na-facebooku', 'cpm'))

# ------------------------------------------------------------------ Karusel
p('cs', 'karusel-na-instagramu', 'Karusel na Instagramu: jak ho udělat a co do něj dát | Reklo',
  'Karusel je příspěvek s více obrázky, kterými se listuje. Kolik jich dát, jaký rozměr, jak postavit úvodní obrázek a pět hotových osnov pro firmy.',
  'Karusel na Instagramu: jak udělat takový, který lidé prolistují',
  'Karusel je příspěvek s více obrázky nebo videi, kterými se listuje do strany. Hodí se na postupy, příběhy a věci, které si lidé chtějí uložit. Aby ho někdo prolistoval, musí mít hlavu, děj a konec.',
  f'''<h2>Základní údaje</h2>
{tab(('', ''), [('Počet obrázků', '2 až 20, nejčastěji funguje 4 až 8'), ('Rozměr', '1080 × 1350 pixelů, všechny stejné'), ('Text na obrázku', 'jedna myšlenka, do patnácti slov'), ('Hudba', 'jde přidat, v kanálu se pak přehrává')]).replace('<thead><tr><th></th><th></th></tr></thead>', '')}
<h2>Úvodní obrázek rozhoduje</h2>
<p>Musí říct, proč listovat, ale neprozradit výsledek. „Šaty po babičce, dvě čísla malé, jedenáct dní do svatby“ otevře každý. „5 tipů na údržbu“ málokdo.</p>
<h2>Pět osnov, které fungují</h2>
{tab(('Osnova', '1. obrázek', 'Uprostřed', 'Poslední obrázek'), [('Proměna', 'nejhorší stav zblízka', 'tři kroky práce', 'výsledek ze stejného místa'), ('Příběh zákazníka', 'co se stalo, jednou větou', 'jak se to vyvíjelo', 'jak to dopadlo'), ('Postup', 'hotová věc a čas', 'jeden krok na obrázek', 'seznam věcí k uložení'), ('Porovnání', 'dvě věci vedle sebe', 'rozdíly po jednom', 'kdy zvolit kterou'), ('Odpověď', 'otázka zákaznice doslova', 'odpověď po kouscích', 'výjimka, na kterou pozor')])}
<h2>Aby držel pohromadě</h2>
{ul(['<b>Stejné světlo a barvy.</b> Fotky ze tří různých dní srovnejte do jednoho odstínu.', '<b>Jeden druh písma, dvě velikosti.</b>', '<b>Text nikdy přes obličej.</b>', '<b>Každý obrázek musí nutit k dalšímu.</b> Když jde některý vyndat a nic nechybí, vyndejte ho.'])}
<h2>Karusel, nebo Reels?</h2>
<p>Reels najdou nové lidi, karusel si lidé uloží a vrátí se k němu. Instagram navíc karusel ukáže podruhé od druhého obrázku tomu, kdo ho napoprvé přejel. Když máte jen fotky, začněte karuselem. Reklo ho složí z fotek na vašem webu, sjednotí barvy a napíše texty.</p>''',
  [('Kolik fotek může mít karusel na Instagramu?', 'Až dvacet. Víc než deset jich ale málokdo prolistuje.'), ('Jak přidat karusel na Instagram?', 'Klepněte na plus, vyberte Příspěvek, podržte první fotku a označte další v pořadí, v jakém mají jít.'), ('Můžou být v karuselu i videa?', 'Ano, fotky a videa jde kombinovat. Všechno se ořízne podle poměru stran prvního obrázku.')],
  ['Karusel má 2 až 20 obrázků, nejlépe 4 až 8.', 'Rozměr 1080 × 1350, všechny stejné.', 'První obrázek dá důvod listovat a neprozradí konec.', 'Jedna myšlenka na obrázek.'], 'Karusel na Instagramu', ('rozmery-na-instagram-facebook-a-tiktok', 'napady-na-prispevky-na-instagram', 'popisky-na-instagram'), 'en/instagram-carousel', kind='navod')
p('en', 'instagram-carousel', 'What Is a Carousel on Instagram? Size, Slides and Ideas | Reklo',
  'A carousel is an Instagram post with several slides you swipe through. How many slides to use, the right size, the first slide and five outlines for business.',
  'What is a carousel on Instagram?',
  'A carousel is an Instagram post with several photos or videos that people swipe through. It suits processes, stories and things people want to save. For anyone to swipe, it needs a beginning, a middle and an end.',
  f'''<h2>The basics</h2>
{tab(('', ''), [('Number of slides', '2 to 20, with 4 to 8 working best for most'), ('Size', '1080 × 1350 pixels, the same for all slides'), ('Text on a slide', 'one idea, up to fifteen words'), ('Music', 'can be added and plays in the feed')]).replace('<thead><tr><th></th><th></th></tr></thead>', '')}
<h2>The first slide decides</h2>
<p>It has to give a reason to swipe without giving away the ending. "Grandma\'s dress, two sizes too small, eleven days to the wedding" gets opened. "5 maintenance tips" mostly does not.</p>
<h2>Five outlines that work</h2>
{tab(('Outline', 'First slide', 'Middle', 'Last slide'), [('Transformation', 'the worst state up close', 'three steps of work', 'the result from the same spot'), ('Customer story', 'what happened, in one sentence', 'how it went on', 'how it ended'), ('How-to', 'the finished thing and the time', 'one step per slide', 'a checklist to save'), ('Comparison', 'two things side by side', 'one difference at a time', 'when to choose which'), ('Answer', 'the customer\'s question word for word', 'the answer in pieces', 'the exception to watch for')])}
<h2>How to hold it together</h2>
{ul(['<b>The same light and colors.</b> Bring photos from three different days to one tone.', '<b>One typeface, two sizes.</b>', '<b>Never put text over a face.</b>', '<b>Each slide must lead to the next.</b> If you can take one out and nothing is missing, take it out.'])}
<h2>Carousel or Reel?</h2>
<p>Reels find new people. Carousels get saved and people come back to them. Instagram also shows a carousel a second time, starting from the second slide, to someone who scrolled past it. If you only have photos, start with a carousel. Reklo builds one from the photos on your website, matches the colors and writes the text.</p>''',
  [('How many slides can an Instagram carousel have?', 'Up to twenty. Few people swipe past ten.'), ('How do I post a carousel on Instagram?', 'Tap the plus sign, choose Post, press and hold the first photo, then select the others in the order you want.'), ('What is the Instagram carousel size?', '1080 × 1350 pixels, a 4:5 ratio. Every slide is cropped to match the first one.')],
  ['A carousel has 2 to 20 slides, 4 to 8 work best.', 'Use 1080 × 1350 for every slide.', 'The first slide gives a reason to swipe and hides the ending.', 'One idea per slide.'], 'Instagram carousel', ('social-media-image-sizes', 'instagram-post-ideas-for-business', 'instagram-captions-for-business'), 'karusel-na-instagramu', kind='navod')
