"""Seznamy k okamžitému použití: popisky, hashtagy, nápady, rozměry a kalendář."""
import re
from pages import page, ul, ol
from kusy import data, copylist, bars2, num, esc

U, PUB = '2026-12-26', '2026-12-23'


def vyber(id, volby):
    """Přepínač: jen jedna skupina je vidět. volby: (klíč, jméno, html)."""
    return (f'<div class="pick" id="{id}" hidden>' + ''.join(f'<button type="button" value="{k}" aria-pressed="false">{n}</button>' for k, n, _ in volby) + '</div>'
            + ''.join(f'<div data-in="{id}" data-v="{k}"><h3>{n}</h3>{h}</div>' for k, n, h in volby))


# ---------------------------------------------------------------- popisky
POP = [('kratke', 'Krátké', ['Tady mi je dobře.', 'Bez signálu, s výhledem.', 'Zpátky až v neděli.', 'Nikam nespěcháme.', 'Přesně podle plánu. Skoro.', 'Stálo to za budík.', 'Ještě pět minut.', 'Nejlepší část dne.', 'Počasí vyšlo.', 'Jednou za čas.', 'Zatím dobrý.', 'Víc nepotřebuju.', 'Takhle si to budu pamatovat.', 'Středa, a vypadá to jako sobota.']),
       ('ja', 'K fotce sebe', ['Fotka číslo čtyřicet sedm.', 'Dneska to sedlo.', 'Prý se nemám smát. Nešlo to.', 'Vlasy přežily vítr, líčení ne.', 'Tohle jsem ještě před kávou.', 'Fotil mě někdo, kdo to umí.', 'Nové vlasy, stejná hlava.', 'Pózuju. Ano, je to vidět.', 'Na téhle si připadám jako já.', 'Tuhle nechám.']),
       ('pratele', 'S kamarády', ['Stavili jsme se jen na chvíli. Před šesti hodinami.', 'Fotka, kterou nikdo z nich neschválil.', 'Parta, která nikdy nepřijde včas.', 'Deset let a pořád stejné vtipy.', 'Znají mě moc dobře na to, abych to vysvětloval.', 'Někdo chybí. Fotí.', 'Plán byl jedno pivo.', 'S nimi i na konec světa. Dnes stačil konec ulice.', 'Smáli jsme se ještě cestou domů.']),
       ('laska', 'S partnerem', ['Moje nejoblíbenější osoba.', 'S tebou i do Ikey.', 'Mikinu mu už nevrátím.', 'Rok utekl. Dáme další?', 'Vybral restauraci. Vybral dobře.', 'Pořád mě rozesměje jako první den.', 'Doma je tam, kde je on.', 'Doma je tam, kde je ona.', 'Deštník jeden, stačil.']),
       ('cesty', 'Z cest', ['Mapa říkala dvacet minut.', 'Ztratili jsme se. Naštěstí.', 'Sem se vrátíme.', 'Letenka tam, o cestě zpátky se nemluví.', 'Batoh, voda, a uvidíme.', 'Na fotce z toho není vidět ani polovina.', 'Druhý den a už nevím, co je za den.', 'První jídlo, na které jsem ukázal prstem. Trefa.', 'Zapadlo slunce a nikdo neodešel.']),
       ('more', 'Léto a moře', ['Sůl ve vlasech, písek všude jinde.', 'Na krém jsme si vzpomněli v pět.', 'Voda studená, nálada ne.', 'Tady se budík nenastavuje.', 'Kniha má dvě stě stran. Přečetl jsem jedenáct.', 'Zmrzlina k obědu, protože můžu.', 'Rozhodli jsme se zůstat o den déle.']),
       ('hory', 'Hory a příroda', ['Nahoře už to nebolelo.', 'Devět set metrů převýšení, jedna klobása.', 'Výhled, který se platí lýtky.', 'Vrchol. A teď to celé dolů.', 'Ticho, jaké v Praze neseženete.', 'Bloudili jsme, ale hezky.', 'Mlha říkala ne. My jsme šli.']),
       ('zima', 'Zima a Vánoce', ['Cukroví už není. Omlouváme se.', 'Stromeček stojí. Kočka zatím taky.', 'První sníh a je nám zase deset.', 'Dárky zabalené den předem. Poprvé v životě.', 'Kapr má letos jméno, takže budou řízky.', 'Zahřívám se zevnitř.', 'Tak zase za rok.', 'Nový rok, stejná parta.', 'Předsevzetí: žádné si nedávat.']),
       ('jidlo', 'Jídlo a káva', ['Nejdřív fotka, pak vidlička.', 'Recept od babičky, nepořádek ode mě.', 'Káva číslo tři.', 'Objednal jsem si totéž co vždycky.', 'Tohle stálo za tu frontu.', 'Peklo se to samo. Skoro.', 'Pro dva. Teoreticky.']),
       ('zvire', 'Pes a kočka', ['Kdo koho venčí, se neví.', 'Gauč je jeho. My jsme na návštěvě.', 'Slyšel slovo „ven“.', 'Šéf domácnosti.', 'Rozbil jen jednu věc. Dnes.', 'Tváří se, že o ničem neví.', 'Přišla sama. Važte si toho.']),
       ('sport', 'Sport', ['Nechtělo se mi. Teď jsem rád.', 'Pomalu, ale venku.', 'Zítra nedám schody.', 'Poslední kilometr měl asi tři.', 'O dvě vteřiny rychleji než minule. Počítá se to.', 'Tělo protestovalo, hlava vyhrála.']),
       ('narozeniny', 'Narozeniny', ['Sfouknuto na první pokus.', 'Další rok, stejné vtipy.', 'Dort byl větší než já.', 'Děkuju, že jste přišli všichni.', 'O rok starší, o nic moudřejší.', 'Tolik svíček se na ten dort skoro nevešlo.'])]
FIR = [('gastro', 'Restaurace a kavárna', ['Vývar se táhne od šesti od rána.', 'Dnes naposledy švestkové knedlíky.', 'Kuchař tvrdí, že stačila půlka chilli. Nestačila.', 'Nejklidnější stůl je u okna vlevo.', 'Tenhle stůl má každou středu pan Novák.', 'Dnešní káva je z Etiopie a voní po borůvkách.', 'Zahrádka je otevřená. Deky jsou v koši u dveří.', 'Takhle vypadá sobota deset minut před otevřením.']),
       ('salon', 'Salon a kadeřnictví', ['Přišla jen zkrátit konečky.', 'Tři hodiny práce a jeden pohled do zrcadla.', 'Tahle barva drží osm týdnů. Vyzkoušeno.', 'Z černé na blond se nedá jít za odpoledne. Tady je důvod.', 'První návštěva po dvou letech. Dali jsme to dohromady.', 'Ve čtvrtek se uvolnila jedna hodina.']),
       ('ubytko', 'Hotel a penzion', ['Pokoj číslo sedm má nejhezčí rána.', 'Snídaně do jedenácti. Je to dovolená.', 'Takhle vypadá les z postele.', 'Hosté odjeli, takže máme bazén chvíli pro sebe.', 'Napadl první sníh a cesta je protažená.', 'Kdo hledá ticho, je tu správně. Slyšet je jen potok.']),
       ('remeslo', 'Řemeslník a servis', ['Zákazník myslel, že stačí nové těsnění. Nestačilo.', 'Koupelna po dvaceti letech. A po třech týdnech.', 'Zákazník říkal, že to jen trochu klepe.', 'Schody na míru do domu, kde nic není rovné.', 'Hotovo v pátek ve čtyři. Slíbili jsme pátek.', 'Než zavoláte: zkuste nejdřív vypnout a zapnout jistič.']),
       ('eshop', 'E-shop a výroba', ['Dnes odešel balík do vesnice, kterou jsme hledali na mapě.', 'Druhá várka. První byla pryč za dva dny.', 'Takhle to vypadá, než to vložíme do krabičky.', 'Zkoušeli jsme čtrnáct odstínů. Vyhrál šestý.', 'Ptáte se, jestli se to dá prát v pračce. Dá, na třicet.', 'Šijeme to dva. Proto se čeká týden.']),
       ('sportfirma', 'Fitness a kurzy', ['První trénink po pěti letech. Klobouk dolů.', 'Přišla se podívat. Už je to rok.', 'Dneska dala první shyb. Slyšela to celá ulice.', 'Začátečníci se bojí hlavně toho, že budou jediní. Nejsou.', 'Kurz začíná v pondělí a nikdo z přihlášených to ještě neumí.'])]
BIO = [('bosoba', 'Bio pro osobní profil', ['Brno. Kolo, káva, kočka.', 'Fotím, co sním.', 'Většinou venku.', 'Učím se vařit. Rodina to nese statečně.', 'Máma dvou, spánek nula.', 'Píšu, běhám, zapomínám klíče.', 'Tady jsou ty lepší fotky.']),
       ('bfirma', 'Bio pro firmu', ['Kváskový chléb, Brno Líšeň. Pečeme úterý až sobota od šesti.', 'Kadeřnictví na Vinohradech. Blond a opravy blond.', 'Koupelny na klíč, Plzeň a okolí. Termíny na jaro 2027.', 'Penzion v Jizerkách, sedm pokojů, vlastní sauna.', 'Kurzy keramiky pro úplné začátečníky. Olomouc.', 'Květiny na svatby i jen tak. Praha 6, rozvoz do dvou hodin.'])]

page('popisky-na-instagram',
     'Popisky na Instagram: 150 krátkých, vtipných i firemních | Reklo',
     'Popisky na Instagram ke zkopírování: krátké, vtipné, k fotce sebe, s kamarády, z cest, na Vánoce i pro firmy. Plus popisky do bia a co říkají data.',
     'Popisky na Instagram',
     'Vyberte si, zkopírujte, hotovo. 150 krátkých popisků bez citátů o hvězdách a bez tří řádků emoji. Dole najdete popisky pro firmy a do bia.',
     f'''<h2>Popisky k fotkám</h2>
{vyber('p1', [(k, n, copylist(x, 'cs')) for k, n, x in POP])}
<h2>Popisky pro firmy</h2>
<p>U firmy funguje popisek, který řekne jednu konkrétní věc. Přepište si jméno, den a místo na svoje.</p>
{vyber('p2', [(k, n, copylist(x, 'cs')) for k, n, x in FIR])}
<h2>Popisky do bia</h2>
<p>Do bia se vejde 150 znaků. U osobního profilu stačí jedna věta. U firmy musí být během dvou vteřin jasné, co děláte, kde a kdy.</p>
{vyber('p3', [(k, n, copylist(x, 'cs')) for k, n, x in BIO])}
<h2>Jak napsat vlastní popisek</h2>
{ol(['<b>Nepopisujte fotku.</b> Západ slunce je vidět. Napište, co vidět není: že jste na něj čekali dvě hodiny.', '<b>Jedna věta stačí.</b> Na 4,5 milionu příspěvků z TikToku jsme ověřili, že délka popisku zhlédnutí skoro nemění. Až texty nad 400 znaků vycházely o pár procent hůř.', '<b>Konkrétní slovo místo velkého.</b> „Devět set metrů převýšení“ je víc než „úžasný výlet“.', '<b>Přečtěte ho nahlas.</b> Co byste neřekli kamarádovi, to nepište.'])}
<h2>Co do popisku nepsat</h2>
<p>Pokud vám jde o dosah, vynechte „označte kamaráda“, „odkaz v profilu“, „sledujte nás“ a soutěže. Příspěvky s nimi mají u stejných profilů na TikToku o 8 až 14 procent méně zhlédnutí. Podrobně to rozebíráme ve studii o tom, <a href="/co-zvysuje-dosah-na-instagramu-a-tiktoku/">co opravdu zvyšuje dosah</a>.</p>''',
     [('Jak dlouhý může být popisek na Instagramu?', 'Až 2 200 znaků. V náhledu se ale ukáže jen zhruba prvních 125, proto to důležité napište na začátek.'),
      ('Kolik hashtagů dát pod příspěvek?', 'Nejvýš pět, víc jich Instagram od prosince 2025 nepustí. Vyberte obor, místo a to, co na fotce je.'),
      ('Můžu si popisky odsud zkopírovat?', 'Ano, jsou k volnému použití. Klepněte na Kopírovat a vložte je pod fotku.'),
      ('Napíše mi Reklo popisek pro firmu?', 'Ano. Ke každému videu nebo karuselu dostanete popisek, hashtagy a návrh, kdy ho zveřejnit.')],
     videos=[], kind='seznam', label='Popisky na Instagram', updated=U, published=PUB, alt='en/instagram-captions-for-business',
     rel=['hashtagy-na-instagram', 'napady-na-prispevky-na-instagram', 'co-zvysuje-dosah-na-instagramu-a-tiktoku'])

ENC = [('food', 'Restaurants and cafes', ['The broth has been on since six this morning.', 'Last day for pumpkin pie.', 'The chef says half a chili was enough. It was not.', 'The quietest table is by the window on the left.', 'This table belongs to Mr. Harris every Wednesday.', 'Ten minutes before we open on a Saturday.', 'The patio is open. Blankets are in the basket by the door.', 'Today\'s beans are from Ethiopia and smell like blueberries.']),
       ('hair', 'Salons', ['She only came in for a trim.', 'Three hours of work and one look in the mirror.', 'This color lasts eight weeks. We checked.', 'You cannot go from black to blond in an afternoon. Here is why.', 'First visit in two years. We fixed it together.', 'One slot opened up on Thursday.']),
       ('stay', 'Hotels and rentals', ['Room seven has the best mornings.', 'Breakfast until eleven. You are on vacation.', 'This is what the forest looks like from bed.', 'The guests have left, so the pool is ours for an hour.', 'First snow, and the road is clear.', 'If you came for silence, you found it. All you hear is the creek.']),
       ('trade', 'Contractors and repair', ['The customer thought a new seal would do. It did not.', 'The bathroom after twenty years. And after three weeks.', 'The customer said it only rattles a little.', 'Custom stairs for a house where nothing is straight.', 'Done on Friday at four. We promised Friday.', 'Before you call: try switching the breaker off and on.']),
       ('shop', 'Online stores and makers', ['Today a package left for a town we had to look up.', 'Second batch. The first was gone in two days.', 'This is what it looks like before it goes in the box.', 'We tried fourteen shades. Number six won.', 'You keep asking if it can go in the washing machine. It can, on cold.', 'There are two of us sewing. That is why it takes a week.']),
       ('gym', 'Gyms and classes', ['First workout in five years. Respect.', 'She came to have a look. That was a year ago.', 'First pull-up today. The whole street heard it.', 'Beginners worry they will be the only one. They never are.', 'The course starts Monday and nobody who signed up can do it yet.']),
       ('dental', 'Clinics and dentists', ['The question we hear most: does it hurt? Here is the honest answer.', 'Eight minutes. That is how long the part you worry about takes.', 'Haven’t been in ten years? We won’t say a word about it.', 'What happens in the first visit, step by step.', 'The machine is loud. It does nothing scary.']),
       ('cars', 'Car dealers and garages', ['Came in with a noise. Left without one.', 'One owner, every receipt, and a smell of oranges we cannot explain.', 'This is why your brakes squeal.', 'He bought his first car here in 2009. Today he brought his daughter.', 'Before: 14 warning lights. After: none.']),
       ('season', 'Seasonal', ['We are closed on Monday. We will be eating leftovers.', 'The tree is up. The cat has not noticed yet.', 'Last orders before Christmas leave on the 18th.', 'Same team, new calendar.', 'It is 95 degrees and the kitchen is hotter.'])]

page('instagram-captions-for-business',
     'Instagram Captions for Business: Copy-Paste by Industry | Reklo',
     'Instagram captions for small businesses, sorted by industry and ready to copy. Short, specific and human, plus what 4.5 million posts say about captions.',
     'Instagram captions for business',
     'Pick your industry, copy, change the name and the day. These captions say one specific thing, the way a person would, with no slogans and no rows of emoji.',
     f'''<h2>Captions by industry</h2>
{vyber('p2', [(k, n, copylist(x, 'en')) for k, n, x in ENC])}
<h2>How to write your own</h2>
{ol(['<b>Do not describe the picture.</b> People can see the sunset. Write what they cannot see: that you waited two hours for it.', '<b>One sentence is enough.</b> Across 4.5 million TikTok posts, caption length hardly changed views. Only texts over 400 characters did a few percent worse.', '<b>A specific word beats a big one.</b> "The broth has been on since six" says more than "made with love".', '<b>Read it out loud.</b> If you would not say it to a customer, do not write it.'])}
<h2>What to leave out</h2>
<p>If you want reach, skip "tag a friend", "link in bio", "follow us" and giveaways. On TikTok, posts that contain them get 8 to 14 percent fewer views than other posts of the same profiles. See the study: <a href="/en/what-gets-more-views-on-tiktok-and-instagram/">what actually gets more views</a>.</p>
<h2>Three captions to avoid, and what to write instead</h2>
<div class="tw"><table><thead><tr><th>Instead of</th><th>Write</th></tr></thead><tbody>
<tr><td>We are thrilled to announce our new menu!</td><td>Six new dishes. The duck took four tries.</td></tr>
<tr><td>Quality you can trust.</td><td>We’ve been fixing this same boiler for eleven winters.</td></tr>
<tr><td>Treat yourself today!</td><td>Thursday at two is still open.</td></tr>
</tbody></table></div>''',
     [('How long can an Instagram caption be?', 'Up to 2,200 characters. Only about the first 125 show in the preview, so put the important part first.'),
      ('How many hashtags should I use?', 'Five at most. Since December 2025 Instagram does not accept more. Choose your trade, your place and what is in the picture.'),
      ('Should a caption have a call to action?', 'In an ad, yes. In an organic post it goes hand in hand with fewer views, so give people something instead of asking for something.'),
      ('Can Reklo write captions for me?', 'Yes. Every video or carousel comes with a caption, hashtags and a suggested time to post.')],
     videos=[], kind='seznam', label='Captions for business', updated=U, published=PUB, lang='en', alt='popisky-na-instagram',
     rel=['instagram-hashtags-for-business', 'instagram-post-ideas-for-business', 'what-gets-more-views-on-tiktok-and-instagram'])

# ---------------------------------------------------------------- hashtagy
HCS = [('obecne', 'Malá česká firma', '#malafirma #ceskafirma #rodinnafirma #podporujemeceske #vyrobenovcesku'), ('gastro', 'Restaurace', '#restaurace #obed #kamnajidlo #ceskakuchyne #jidlo'), ('kava', 'Kavárna', '#kavarna #kava #vyberovakava #snidane #barista'), ('pekarna', 'Pekárna a cukrárna', '#pekarna #kvasek #cukrarna #dorty #zakusky'),
       ('vlasy', 'Kadeřnictví', '#kadernictvi #vlasy #barvenivlasu #blond #promena'), ('krasa', 'Kosmetika a nehty', '#kosmetika #nehty #gelovenehty #pece #manikura'), ('masaz', 'Masáže a wellness', '#masaze #wellness #relax #odpocinek #sauna'), ('hotel', 'Hotel a penzion', '#ubytovani #penzion #dovolenavcesku #vikend #vylet'),
       ('fit', 'Fitness', '#fitness #trenink #cviceni #osobnitrener #posilovna'), ('remeslo', 'Řemeslník', '#remeslo #rekonstrukce #koupelna #truhlar #stavba'), ('auto', 'Auta a servis', '#autoservis #auta #ojetavozidla #mechanik #detailing'), ('eshop', 'E-shop a móda', '#eshop #ceskamoda #outfit #rucnivyroba #darek'),
       ('kvet', 'Květinářství a svatby', '#kvetinarstvi #kvetiny #svatba #svatebnikytice #floristika'), ('reality', 'Reality', '#reality #bytnaprodej #domnaprodej #bydleni #realitnimakler'), ('deti', 'Kurzy a děti', '#krouzky #kurzy #deti #tabor #jazykovaskola'), ('zubar', 'Zubař a klinika', '#zubar #dentalnihygiena #zuby #stomatologie #zdravi'), ('zvire', 'Zvířata', '#pes #psisalon #veterina #kocka #milujemezvirata'), ('mesto', 'Města', '#praha #brno #ostrava #plzen #olomouc')]
TAG = [(str(r['b']) if int(r['b']) < 15 else '15+', r['pct']) for r in data('vlivy')['tags']]

page('hashtagy-na-instagram',
     'Hashtagy na Instagram: seznam podle oboru a kolik jich dát | Reklo',
     'České hashtagy na Instagram podle oboru ke zkopírování. Kolik hashtagů dát, když jich Instagram pustí jen pět, a jestli má smysl #fyp a #viral.',
     'Hashtagy na Instagram',
     'Instagram i TikTok dnes pustí pod příspěvek nejvýš pět hashtagů. Tady je pět pro každý obor, rovnou ke zkopírování, a co o hashtazích ukázalo 4,5 milionu příspěvků.',
     f'''<h2>Pět hashtagů podle oboru</h2>
<p>Jeden vyměňte za svoje město nebo čtvrť. Pište je bez háčků a čárek.</p>
<ul class="cp">{''.join(f'<li><span>{t}</span><button type="button" data-copy>Kopírovat</button></li>' if False else f'<li><span>{t}</span><small>{n}</small><button type="button" data-copy>Kopírovat</button></li>' for _, n, t in HCS)}</ul>
<h2>Kolik hashtagů dát</h2>
<p>Instagram zavedl limit pěti hashtagů v prosinci 2025, TikTok už v srpnu 2025. Předtím jich lidé dávali i patnáct, a tak jde porovnat, jak si vedly příspěvky stejných profilů podle jejich počtu:</p>
{bars2([(('žádný' if b == '0' else b + (' hashtag' if b == '1' else ' hashtagy' if b in ('2', '3', '4') else ' hashtagů')), p) for b, p in TAG if b in ('0', '1', '2', '3', '5', '8', '10', '13', '15+')], 'cs', '4,5 milionu příspěvků na TikToku z let 2022 až 2025, zhlédnutí proti obvyklému příspěvku téhož profilu.', 0)}
<p>Dlouhá řada hashtagů pár procent přidávala, jenže ta už dnes nejde. Mezi žádným a pěti hashtagy je rozdíl jen pár procent, takže nemá smysl s nimi trávit čas. Vyberte pět, které sedí, a jděte dál.</p>
<h2>Jak vybrat svých pět</h2>
{ol(['<b>Obor:</b> #kadernictvi, ne #krasa.', '<b>Místo:</b> #brno nebo #vinohrady. U místní firmy ho dejte vždycky.', '<b>Co je na fotce:</b> #balayage, #kvaskovychleb.', '<b>Pro koho to je:</b> #nevesta, #prvnibydleni.', '<b>Vlastní:</b> jméno firmy, aby se vaše práce dala najít pohromadě.'])}
<h2>Má smysl #fyp, #viral a #trending?</h2>
<p>Skoro žádný. Příspěvky s #viral mají o šest procent víc zhlédnutí, s #trending o čtyři a s #fyp o necelá tři. A zaberou jedno z pěti míst, které potřebujete na obor a město.</p>
<h2>K čemu hashtagy dnes jsou</h2>
<p>Dosah skoro nezvednou. Síti ale pomáhají pochopit, o čem příspěvek je a komu ho ukázat. Totéž udělají slova v popisku a v obraze. Napište proto normální větou, co děláte a kde: „Kváskový chléb z Líšně, první várka v šest ráno.“</p>''',
     [('Kolik hashtagů povolí Instagram?', 'Pět na příspěvek i Reels. Omezení zavedl v prosinci 2025, předtím jich pouštěl třicet.'),
      ('Patří hashtagy do popisku, nebo do komentáře?', 'Do popisku. Do komentáře se dávaly, aby nerušily. S pěti hashtagy už není co schovávat.'),
      ('Mám psát hashtagy s diakritikou?', 'Raději bez ní, ať se příspěvky na stejné téma potkají pod jedním hashtagem.'),
      ('Kolik hashtagů dát na TikTok?', 'Taky nejvýš pět, víc jich aplikace od srpna 2025 nepustí. Stejně jako na Instagramu vyberte obor, místo a to, co je ve videu.')],
     videos=[], kind='seznam', label='Hashtagy na Instagram', updated=U, published=PUB, alt='en/instagram-hashtags-for-business',
     short=['Instagram i TikTok pustí nejvýš pět hashtagů.', 'Vyberte obor, místo, co je na fotce, pro koho to je a vlastní jméno.', 'Mezi žádným a pěti hashtagy je rozdíl jen pár procent.', '#fyp a #viral přidají jen pár procent a zaberou místo.'],
     rel=['popisky-na-instagram', 'co-zvysuje-dosah-na-instagramu-a-tiktoku', 'napady-na-prispevky-na-instagram'])

from obory_nazvy import OB
HT = data('hashtagy')
page('instagram-hashtags-for-business',
     'Instagram Hashtags for Business: Lists by Industry (2027) | Reklo',
     f'Hashtags that real local businesses use, sorted by {len([g for g in OB if g in HT and g != 'firmy'])} industries. How many to use now that Instagram allows only five, and whether #fyp and #viral help.',
     'Instagram hashtags for business',
     'Instagram and TikTok now allow five hashtags per post. Here are the ones local businesses in your industry use most, and what 4.5 million posts say about how much they help.',
     f'''<h2>Hashtags by industry</h2>
<p>These are the tags used by the most businesses in each industry, not the tags with the most posts. Take two or three and add your city and your own name.</p>
<ul class="cp">{''.join(f'<li><span>{" ".join("#" + h for h, _ in HT[g][:9])}</span><small>{OB[g][1]}</small><button type="button" data-copy>Copy</button></li>' for g in OB if g in HT and g != 'firmy')}</ul>
<p class="src">Hashtags in 165,000 TikTok posts by 7,707 local businesses and professionals, ranked by the share that uses them.</p>
<h2>How many hashtags to use</h2>
<p>Instagram introduced the limit of five in December 2025, TikTok already in August 2025. Before that people used as many as fifteen, so we could compare how posts of the same profiles did by the number:</p>
{bars2([(('none' if b == '0' else b + (' hashtag' if b == '1' else ' hashtags')), p) for b, p in TAG if b in ('0', '1', '2', '3', '5', '8', '10', '13', '15+')], 'en', '4.5 million TikTok posts from 2022 to 2025, views compared with the usual post of the same profile.', 0)}
<p>A long row of hashtags used to add a few percent, but it is no longer possible. Between none and five the difference is only a few percent, so don’t spend time on them. Pick five that fit and move on.</p>
<h2>How to pick your five</h2>
{ol(['<b>Your trade:</b> #hairsalon, not #beauty.', '<b>Your place:</b> #austin or #southcongress. A local business should always include it.', '<b>What is in the picture:</b> #balayage, #sourdough.', '<b>Who it is for:</b> #bridetobe, #firsthome.', '<b>Your own:</b> the name of your business, so your work can be found in one place.'])}
<h2>Do #fyp, #viral and #trending work?</h2>
<p>Barely. Posts with #viral get six percent more views, #trending four and #fyp not quite three. They also take one of the five spots you need for your trade and your city.</p>''',
     [('How many hashtags does Instagram allow?', 'Five per post or Reel. The limit came in December 2025. Before that it was thirty.'),
      ('Should hashtags go in the caption or in a comment?', 'In the caption. People used to hide long lists in a comment. With five there is nothing left to hide.'),
      ('How many hashtags should I use on TikTok?', 'Five at most as well, because the app has not accepted more since August 2025. As on Instagram, choose your trade, your place and what is in the video.')],
     videos=[], kind='seznam', label='Hashtags by industry', updated=U, published=PUB, lang='en', alt='hashtagy-na-instagram',
     short=['Instagram accepts five hashtags at most.', 'Pick your trade, your place, what is in the picture, who it is for and your own name.', 'Between no hashtags and five, the difference in views is only a few percent.', '#fyp adds next to nothing and #viral only a few percent.'],
     rel=['instagram-captions-for-business', 'what-gets-more-views-on-tiktok-and-instagram', 'instagram-post-ideas-for-business'])
