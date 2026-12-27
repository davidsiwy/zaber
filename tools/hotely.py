"""Hotely a penziony: reklama i běžné příspěvky na jedné stránce (sloučeno 26. 12. 2026 z „reklamní videa pro hotely" a „hotel na Instagramu"), česky a anglicky."""
from kusy import copylist, data, examples, num
from napady import reely
from obor_sablona import OBORY, dopl, spolecne
from obory_video import u_nas
from pages import page, ul
from temata import graf

G, U = 'hotely', '2026-12-26'
OBORY[G] = ('reklamni-videa-pro-hotely', 'video-ads-for-hotels')
SKUPINY = [(('Místo, které člověka zmate', 'A place that confuses people'), ('„Tohle není Skotsko.“ Vesnička v Tennessee a odpověď na komentář, kde to je a jak se tam dostat.', '"This isn\'t Scotland." A village in Tennessee and a reply to a comment asking where it is and how to get there.'), [1]),
           (('Prohlídka s někým skutečným', 'A tour with a real person'), ('Dcera majitelů ukazuje svoje apartmá. Jeff v kostkované košili vysvětluje, co všechno k resortu patří.', 'The owners\' daughter shows her suite. Jeff in a plaid shirt explains what belongs to the resort.'), [13, 7]),
           (('Pár vteřin výhledu', 'A few seconds of a view'), ('Palmová alej k moři. Bílá zeď a dřevěné dveře. Pět a devět vteřin, žádný komentář.', 'A palm-lined path to the sea. A white wall and a wooden door. Five and nine seconds, no voiceover.'), [4, 12]),
           (('Něco právě začíná', 'Something is starting'), ('První den vánočních trhů před hotelem.', 'The first day of a Christmas market outside the hotel.'), [15])]
VIDEA = ([('Hádejte, kde to je', 'záběr, který vypadá jako jiná země', 'cesta od recepce ven', 'mapa a počet minut autem'), ('Pokoj, do kterého se lidé vracejí', 'klíč s číslem', 'recepční řekne proč', 'výhled z postele'), ('Snídaně od šesti', 'tma a světlo v kuchyni', 'pečivo, vajíčka, první host', 'plný sál'), ('Dá se k vám vlakem?', 'dotaz od hosta na obrazovce', 'cesta od nádraží pěšky', 'dveře hotelu'), ('Úklid pokoje za minutu', 'rozestlaná postel', 'celý pokoj zrychleně', 'poslední narovnaný polštář')],
         [('Guess where this is', 'a shot that looks like another country', 'the walk from the front desk outside', 'a map and the minutes by car'), ('The room people come back to', 'a key with a number', 'the receptionist says why', 'the view from the bed'), ('Breakfast from six', 'darkness and a light in the kitchen', 'bread, eggs, the first guest', 'a full room'), ('Can I get there by train?', 'a guest\'s question on screen', 'the walk from the station', 'the hotel door'), ('A room in one minute', 'an unmade bed', 'the whole room sped up', 'the last fold of the blanket')])
POPISKY = (['Čtyřicet minut od Prahy. V pátek po práci stihnete večeři.', 'Pokoj 14 nemá výhled na jezero. Má ranní slunce a hosté se do něj vracejí.', 'V neděli se odhlašuje ve dvanáct a snídaně je do jedenácti.', 'Nejčastější dotaz: smí s námi pes? Smí.'],
           ['An hour from the city. Leave after work on Friday and you will make dinner.', 'Room 14 has no lake view. It has the morning sun, and guests keep coming back to it.', 'On Sundays checkout is at noon and breakfast runs until eleven.', 'What you ask us most: can the dog come? Yes.'])


def prispevky(l):
    """Co dávat na profil hotelu: skutečné trháky, čísla, nápady a popisky."""
    cs = l == 'cs'; i = 0 if cs else 1; b = data('obory')[G]; P, F = num(b['postu'], l), num(b['firem'], l)
    uvod = (f'Prošli jsme {P} příspěvků od {F} hotelů a kempů na TikToku v USA. Vybrali jsme ty, které měly mnohonásobně víc zhlédnutí, než je u jejich profilu obvyklé. Číslo u každého říká, kolikrát.' if cs else
            f'We went through {P} TikTok posts by {F} hotels and campgrounds in the US and picked those that got many times more views than their profile usually does. The number shows how many times.')
    co = ''.join(f'<h3>{h[i]}</h3><p>{p[i]}</p>{examples(G, ix, l)}' for h, p, ix in SKUPINY)
    return f'''<h2>{'Co dávat na profil hotelu' if cs else 'What to post on your profile'}</h2>
<p>{uvod}</p>
{co}
<h3>{'Co zhlédnutí zvedá' if cs else 'What raises views'}</h3>
{graf(G, l)}
{spolecne(G, l)}
<h2>{'Příspěvky, které natočíte tento týden' if cs else 'Posts you can film this week'}</h2>
{reely(VIDEA[i], cs)}
<h2>{'Popisky ke zkopírování' if cs else 'Captions to copy'}</h2>
{copylist(POPISKY[i], l)}
<p>{'Hashtagy dejte nejvýš pět: #hotel #vikendvedvou #wellness, kraj a nejbližší město.' if cs else 'Use five hashtags at most: #boutiquehotel or your type of stay, the region, the nearest city.'}</p>'''


page('reklamni-videa-pro-hotely',
     'Reklamní videa pro hotely a co dávat na Instagram hotelu | Reklo',
     'Jak natočit reklamu pro hotel nebo penzion a co přidávat na profil: záběry, scénáře, popisky, skutečné trháky a zkušenosti z kampaní Vista Resortu.',
     'Reklama a příspěvky pro hotely a penziony',
     'Fotky na Bookingu má každý hotel. Video, které ukáže, jaké to u vás opravdu je, může přivést hosty rovnou k vám, bez provize. Tady je, co natočit do reklamy a co na profil, podle kampaní Vista Resortu a podle příspěvků jiných hotelů.',
     f'''<h2>Proč hotelu nestačí fotky</h2>
<p>Fotky pokoje má každý hotel a na všech vypadají pokoje podobně. Host se ale nerozhoduje jen podle pokoje. Rozhoduje se i podle toho, jak se u vás bude cítit: jak vypadá ráno na terase, jak zní večer v restauraci, kdo ho přivítá. To ukáže video.</p>
<p>Vista Resort proto v reklamě neprodává hotel, ale konkrétní příležitost: vánoční voucher, večírek uprostřed lesa, volné termíny v lednu. „Náš hotel je krásný“ o sobě řekne každý.</p>
<h2>Co natočit v hotelu na telefon</h2>
{ul(['<b>Příjezd</b>: brána, auto, první pohled na budovu.', '<b>Pokoj ve chvíli, kdy do něj host vejde</b>: otevření dveří, závěs, výhled.', '<b>Snídani zblízka</b>: káva, pečivo, ruce u stolu.', '<b>Wellness nebo okolí</b> v teplém světle, ideálně ráno nebo navečer.', '<b>Recepční nebo majitele</b>, jak jednou větou řekne, co u vás hosté zažijí.'])}
<p>Jestli točíte uvnitř, nebo venku, v našich reklamách nerozhodovalo. Ani luxus v záběru. Důležitější je, aby tam někdo byl a něco se dělo.</p>
{u_nas(G, 'cs')[0]}
<h2>Na co reklamu pustit</h2>
{ul(['<b>Dárkové vouchery</b> na pobyt nebo wellness. Nejvíc před Vánoci a před Valentýnem.', '<b>Víkendové pobyty</b> s konkrétním programem, ne obecně „přijeďte k nám“.', '<b>Firemní akce a teambuildingy</b>. Jedna poptávka se může vyrovnat spoustě obsazených nocí.', '<b>Mimosezónní balíčky</b> na termíny, které potřebujete zaplnit.'])}
<p>Pobyt se kupuje na určitý termín a kvůli určité příležitosti. Do reklamy proto patří důvod (výročí, dva dny bez dětí), co je v ceně, a odkaz rovnou na volné termíny. Kdo na stránku přišel a neobjednal, toho oslovte znovu do dvou týdnů.</p>
{u_nas(G, 'cs')[1]}
<!--videa-->
{prispevky('cs')}
<h2>Přímé rezervace místo provize</h2>
<p>Každá rezervace přes vlastní web je bez provize rezervačnímu portálu. Proto se u hotelů vyplatí měřit, kolik přímých rezervací reklama přivedla, a ne kolik měla zhlédnutí. Jak měření nastavit, popisujeme v návodu, <a href="/jak-udelat-reklamu-na-facebooku/">jak udělat reklamu na Facebooku</a>.</p>''',
     [('Co má hotel přidávat na Instagram?', 'Pár vteřin výhledu bez komentáře, prohlídku, kterou vede někdo z personálu, a odpovědi na praktické dotazy. Obyčejné fotky pokojů nechte na web.'),
      ('Potřebuji dron?', 'Ne. Záběr z dronu je hezký, ale víc napoví snídaně, pokoj a člověk, který u vás pracuje.'),
      ('Jak dlouhá má být reklama hotelu?', '12 až 25 vteřin. Delší prohlídka hotelu patří na web nebo na YouTube, ne do reklamy.'),
      ('Můžu natáčet hosty?', 'Jen s jejich souhlasem. Často stačí natáčet personál a prostory.'),
      ('Jak získat víc přímých rezervací?', 'Dejte na vlastní web výhodu, kterou Booking nemá, třeba pozdní odhlášení, a v každém videu řekněte, že platí jen u vás.'),
      ('Vyplatí se zvát influencery?', 'Ano, když mají publikum z míst, odkud k vám lidé jezdí, a když dostanete právo použít jejich video v reklamě. Domluvte to předem písemně.')],
     videos=['vouchery', 'vecirek', 'novorocni'], kind='obor', label='Hotely a penziony', updated=U, alt='en/video-ads-for-hotels',
     short=['V reklamě prodávejte příležitost: voucher, víkend s programem, večírek.', dopl('Bazén, výhled nebo chatka v popisku přidávají příspěvkům {misto} % zhlédnutí.', G, 'cs'), 'Prohlídku ať vede někdo z personálu, ne hlas z reklamy.', 'Měřte přímé rezervace, ne zhlédnutí.'],
     rel=['restaurace-na-instagramu', 'jak-udelat-reklamu-na-facebooku', 'valentyn-na-instagramu'])

page('video-ads-for-hotels',
     'Hotel Marketing Ideas: Video Ads and Social Media Posts | Reklo',
     'Hotel marketing ideas for ads and social media: what to film on a phone, two scripts, real posts that took off, captions and lessons from Vista Resort campaigns.',
     'Hotel marketing ideas: video ads and posts',
     'Every hotel has nice photos on the booking sites. A video that shows what it really feels like to stay with you can bring guests straight to you, with no commission. Here is what to film for ads and for your profile, based on Vista Resort campaigns and on what took off for other hotels.',
     f'''<h2>Why photos are not enough</h2>
<p>Every hotel has room photos and they all look alike. Guests also decide based on how they’ll feel: the morning on the terrace, the sound of the restaurant at night, who welcomes them. Video shows that.</p>
<p>That is why Vista Resort does not advertise the hotel but a specific occasion: a Christmas voucher, a party in the forest, a New Year stay. "Our hotel is beautiful" is what everybody says.</p>
<h2>What to film on your phone</h2>
{ul(['<b>Arrival</b>: the gate, the car, the first view of the building.', '<b>The room as a guest walks in</b>: the door opening, the curtain, the view.', '<b>Breakfast up close</b>: coffee, pastries, hands at the table.', '<b>The spa or surroundings</b> in warm light, morning or evening.', '<b>The receptionist or owner</b> saying in one sentence what guests experience.'])}
<p>Indoors or outdoors made no difference in our ads, and neither did how luxurious the place looked. What matters more is that somebody is in the shot and something is going on.</p>
{u_nas(G, 'en')[0]}
<h2>What to promote</h2>
{ul(['<b>Gift cards</b> for stays and spa days, strongest before Christmas and Valentine\'s Day.', '<b>Weekend packages</b> with a specific program, not "come visit us".', '<b>Company events and retreats.</b> One booking can be worth many ordinary nights.', '<b>Off-season packages</b> for the dates you need to fill.'])}
<p>A stay is bought for a certain date and a certain occasion. Put the reason in the ad (an anniversary, two days without the kids), what is included and a link straight to open dates. Within two weeks, advertise again to people who visited the page and didn’t book.</p>
{u_nas(G, 'en')[1]}
<!--videa-->
{prispevky('en')}''',
     [('What should a hotel post on social media?', 'A few seconds of a view with no voiceover, a tour led by someone on staff and answers to practical questions. Leave the rooms to your website.'),
      ('How do hotels get more direct bookings?', 'Give your own site a perk that booking sites do not have, such as late checkout, and say so in every video.'),
      ('Do I need a drone?', 'No. Drone shots are nice, but breakfast, a room and a person who works there say more.'),
      ('How long should a hotel ad be?', '12 to 25 seconds. A longer tour belongs on your website or YouTube, not in an ad.'),
      ('Is it worth inviting influencers?', 'Yes, if their audience lives where your guests come from and you get the right to use the video in ads. Agree on it in writing beforehand.')],
     videos=['vouchery', 'vecirek', 'novorocni'], kind='obor', label='Hotels and B&Bs', updated=U, lang='en', alt='reklamni-videa-pro-hotely',
     short=['In ads, sell an occasion: a gift card, a weekend with planned activities, a company party.', dopl('A pool, a view or a cabin in the caption adds {misto}% more views.', G, 'en'), 'Let someone on staff lead the tour, not a voice from a commercial.', 'Measure direct bookings, not views.'],
     rel=['restaurant-marketing-ideas', 'how-to-make-a-facebook-ad', 'valentines-day-marketing-ideas'])
