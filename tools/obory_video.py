"""Stránky „reklamní videa pro obor" / „video ads for X": co mají jen ony. Vlastní zvuk proti písničce, dva scénáře a výpočet s čísly z oboru.
Čísla jsou v data/obory_video.json, počítá je vyzkum/seo/oprava26h.py z databáze TikTok-10M. Délku videa tu schválně neradíme: rozdíly dělalo hlavně to, že v databázi chybí slabé příspěvky. Společných deset pravidel z kampaní je jen na stránce co-prodava-ve-video-reklamach."""
from kusy import bars2, calc, data, num

KDO = {'restaurace': ('restaurací a kaváren', 'restaurants and cafes'), 'salony': ('salonů', 'salons and spas'), 'eshopy': ('prodejců na TikToku', 'TikTok sellers'), 'remesla': ('řemeslníků a stavebních firem', 'contractors and trades'),
       'hotely': ('hotelů a kempů', 'hotels and campgrounds'), 'fitness': ('posiloven a studií', 'gyms and studios'), 'autoservisy': ('servisů', 'auto shops'), 'pekarny': ('pekáren, cukráren a zmrzlináren', 'bakeries and ice cream shops')}
OBR = {'restaurace': ('restaurace a kavárny', 'restaurants and cafes'), 'salony': ('salony', 'salons'), 'eshopy': ('prodejci', 'sellers'), 'remesla': ('řemesla', 'trades'), 'hotely': ('hotely', 'hotels'), 'fitness': ('posilovny', 'gyms'), 'autoservisy': ('servisy', 'auto shops'), 'pekarny': ('pekárny a zmrzlinárny', 'bakeries and ice cream shops')}
NAVIC = [('navod', 'Návod, jak na to', 'A how-to'), ('odpoved', 'Odpověď na komentář', 'A reply to a comment'), ('cena', 'Cena v popisku', 'A price in the caption'), ('sleva', 'Sleva nebo výprodej', 'A discount or a sale'), ('novinka', 'Slovo „nové“', 'The word “new”'), ('objednejte', '„Objednejte“, „odkaz v profilu“', '“Shop now”, “link in bio”')]


def cisla(g, l, text):
    """Graf oboru a dvě věty, co si z něj vzít."""
    b = data('obory_video')[g]; cs = l == 'cs'; i = 1 if cs else 2; ef = b['ef']; P, F = num(b['postu'], l), num(b['firem'], l); z, v = ef['vlastni_zvuk'], data('temata')['vse']['vlastni_zvuk']; kus = ' příspěvků' if cs else ' posts'
    rows = [('Vlastní zvuk místo písničky, ' + OBR[g][0] if cs else 'Your own sound instead of a song, ' + OBR[g][1], z[0], num(z[2], l) + kus, z[1])]
    if g == 'eshopy': rows += [(r[i], ef[r[0]][0], num(ef[r[0]][2], l) + kus, ef[r[0]][1]) for r in NAVIC]
    elif abs(z[0]) <= z[1]: rows.append(('Totéž u místních firem všech oborů' if cs else 'The same for local businesses in all industries', v[2], num(v[0], l) + kus, v[3]))
    seda = any(len(r) > 3 and abs(r[1]) <= r[3] for r in rows)
    return f'''<h2>{('Co zhlédnutí přidává a co ubírá' if g == 'eshopy' else 'Písnička, nebo vlastní zvuk?') if cs else ('What adds views and what costs them' if g == 'eshopy' else 'A song or your own sound?')}</h2>
<p>{f'Porovnali jsme {P} běžných příspěvků od {F} {KDO[g][0]}, každý jen s ostatními příspěvky stejného profilu.' + (' Šedé rozdíly mohla způsobit náhoda.' if seda else '') if cs else f'We compared {P} ordinary posts by {F} {KDO[g][1]}, each only with other posts from the same profile.' + (' Gray differences may be due to chance.' if seda else '')}</p>
{bars2(rows, l, 'Zhlédnutí proti ostatním příspěvkům téhož profilu. Vlastní rozbor databáze TikTok-10M, USA, hlavně 2023 až 2025. Jde o běžné příspěvky, ne o placené reklamy.' if cs else 'Views compared with the other posts of the same profile. Our own analysis of the TikTok-10M database, US, mostly 2023 to 2025. These are ordinary posts, not paid ads.')}
<p>{text}</p>'''


def scenare(xs, l):
    """xs: [(název, délka, [(čas, obraz, co zazní)])]"""
    cs = l == 'cs'; h = ('Čas', 'Obraz', 'Co je slyšet') if cs else ('Time', 'Picture', 'What you hear')
    t = lambda r: '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in r) + '</tbody></table></div>'
    return f"<h2>{'Dva scénáře, které natočíte sami' if cs else 'Two scripts you can film yourself'}</h2>\n<p>{'Jsou to příklady. Věty si řekněte po svém a říkejte jen to, co je u vás pravda.' if cs else 'These are examples. Say the lines your own way, and only what is true for you.'}</p>\n" + '\n'.join(f'<h3>{n} ({d})</h3>\n{t(r)}' for n, d, r in xs)


def kolik(l, text, **v):
    """Kalkulačka ceny za zákazníka s čísly z oboru na začátek."""
    return f"<h2>{'Kolik smí stát jeden nový zákazník' if l == 'cs' else 'What one new customer may cost'}</h2>\n<p>{text}</p>\n{calc('cpa', l, v=v)}"


PRAVIDLA = {'cs': '<p>Jak má reklama vypadat obecně, od první vteřiny po poslední větu, popisuje deset pravidel z našich kampaní ve studii o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.</p>',
            'en': '<p>For what a good ad looks like in general, from the first second to the last line, see the ten rules from our campaigns in <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.</p>'}

CS = {
 'restaurace': dict(
  text='Písnička z knihovny je v gastru slabší volba. Videa s vlastním zvukem, tedy s hlasem kuchaře, syčením pánve nebo ruchem sálu, měla o čtvrtinu víc zhlédnutí. Přitom 35 ze sta příspěvků pořád jede na písničce.',
  sc=[('Jedno jídlo, jeden den', '15 vteřin', [('0 až 2 s', 'maso na ohni zblízka', 'jen syčení'), ('2 až 6 s', 'kuchař u ohně', '„Každý čtvrtek od šesti ráno otáčíme celé jehně.“'), ('6 až 11 s', 'krájení, talíř odchází na stůl, plný sál', '„V devět večer už z něj nic nezbývá.“'), ('11 až 15 s', 'host ochutná', '„Na čtvrtek máme ještě pár stolů.“')]),
      ('Stůl u okna', '12 vteřin', [('0 až 2 s', 'slunce na stolku u okna', 'cinkání nádobí'), ('2 až 6 s', 'baristka za pultem', '„Tenhle stůl je od osmi pořád obsazený.“'), ('6 až 10 s', 'káva a koláč na tom stolku', '„V půl jedenácté se uvolní.“'), ('10 až 12 s', 'výloha s názvem', 'ticho, ulice je v titulku')])],
  kolik=('Host, který přijde jednou, reklamu většinou nezaplatí. Ten, který se vrátí čtyřikrát za rok, ano. Přepište si čísla svými.', dict(s=6000, k=24, z=180, n=4))),
 'salony': dict(
  text='V salonu pomáhá slyšet vás, nůžky nebo fén, ne písničku. Rozdíl je 18 procent. Nejjednodušší je vysvětlovat nahlas, co klientce právě děláte a proč.',
  sc=[('Proměna s komentářem', '16 vteřin', [('0 až 2 s', 'odrostlé konečky zblízka', 'cvakání nůžek'), ('2 až 7 s', 'kadeřnice nad hlavou klientky', '„Přišla, že chce úplně nakrátko. Zkusily jsme nejdřív tohle.“'), ('7 až 12 s', 'barva, foukání, ruce ve vlasech', '„Čtyři centimetry dolů a o dva tóny světlejší.“'), ('12 až 16 s', 'klientka se podívá do zrcadla', '„Volno mám ve středu od dvou.“')]),
      ('Středa ve dvě', '12 vteřin', [('0 až 2 s', 'prázdné křeslo a hodiny na zdi', 'ticho, tikot'), ('2 až 7 s', 'kosmetička si do křesla sedne', '„Středa ve dvě. Nejklidnější hodina týdne a nikdo ji nechce.“'), ('7 až 12 s', 'připravené lůžko, ručník, tlumené světlo', '„Když přijdete, máte celý salon pro sebe.“')])],
  kolik=('U salonu rozhoduje, kolikrát se klientka vrátí. Reklama, která při první návštěvě prodělá, může být za rok nejlepší investice.', dict(s=6000, k=12, z=400, n=5))),
 'eshopy': dict(
  text='Prodejcům pomáhá návod, jak výrobek použít, vlastní zvuk a odpověď na něčí dotaz. „Objednejte“, „odkaz v profilu“ a slovo „nové“ zhlédnutí ubírají. V běžném příspěvku tedy radši poraďte, než že byste vyzývali k nákupu. V placené reklamě výzva na konec patří, tam platíte právě za to, aby lidé klikli.',
  sc=[('Problém, pak produkt', '15 vteřin', [('0 až 2 s', 'zip, který se zasekne', 'zvuk zipu'), ('2 až 6 s', 'majitelka drží starou bundu', '„Třetí zima, třetí rozbitý zip.“'), ('6 až 11 s', 'stejná ruka rozepne novou bundu jedním tahem', '„Tak jsme do naší dali zip z batohů. Jede i v rukavicích.“'), ('11 až 15 s', 'balení do krabice', '„Dneska objednáte, zítra ji posíláme.“')]),
      ('Odpověď na dotaz', '20 vteřin', [('0 až 2 s', 'komentář přes obrazovku: „Pere se to?“', 'ticho'), ('2 až 8 s', 'dvířky pračky je vidět výrobek', '„Tohle je kus po třiceti praních na čtyřicet stupňů.“'), ('8 až 15 s', 'vypraný vedle nového', '„Barva drží. Lem povolil o půl centimetru.“'), ('15 až 20 s', 'detail nového lemu', '„Proto ho teď šijeme dvojitě.“')])],
  kolik=('Počítejte s marží, ne s tržbou, a s tím, kolikrát zákazník za rok nakoupí.', dict(s=15000, k=60, z=350, n=2))),
 'remesla': dict(
  text='Nechte slyšet nářadí a svůj hlas. Videa s vlastním zvukem měla o 15 procent víc zhlédnutí než videa s písničkou z knihovny a nic navíc to nestojí.',
  sc=[('Majitel říkal, že jen kape', '15 vteřin', [('0 až 2 s', 'z okapu roste tráva', 'vítr, kroky na žebříku'), ('2 až 6 s', 'řemeslník na žebříku', '„Majitel říkal, že mu jen trochu kape u dveří.“'), ('6 až 11 s', 'plná rukavice bahna, pak voda teče rovně', '„Tohle tu bylo tak pět let.“'), ('11 až 15 s', 'suchá fasáda, auto s názvem firmy', '„Do konce října máme ještě šest volných dní.“')]),
      ('Kolik to stojí', '18 vteřin', [('0 až 2 s', 'stará vana shora', 'poklepání na smalt'), ('2 až 8 s', 'řemeslník se posadí na její okraj', '„Vana pryč, sprchový kout dovnitř. Tři dny, dva lidi.“'), ('8 až 14 s', 'bourání, izolace, obklad', '„Nejvíc peněz je v tom, co pak nevidíte.“'), ('14 až 18 s', 'hotový kout, teče voda', '„Pošlete fotku koupelny, cenu řekneme do druhého dne.“')])],
  kolik=('U řemesla přijde zákazník často jen jednou, zato zakázka vydělá víc. Proto může poptávka stát i stovky korun.', dict(s=8000, k=6, z=4000, n=1))),
 'hotely': dict(
  text='Hotelů je v datech málo, samy o sobě rozdíl neprokážou. U místních firem dohromady je ale jasný. Místo písničky proto nechte znít les, snídani nebo praskání krbu.',
  sc=[('Ráno na pokoji', '12 vteřin', [('0 až 2 s', 'ruka odhrne závěs, za oknem mlha nad lesem', 'kolečka závěsu, ptáci'), ('2 až 7 s', 'káva na parapetu, bosé nohy na dřevěné podlaze', 'nikdo nemluví'), ('7 až 12 s', 'klíč s číslem pokoje', 'titulek: „Dvanáctka je volná od neděle do čtvrtka.“')]),
      ('Příjezd za tmy', '18 vteřin', [('0 až 2 s', 'světla auta na příjezdové cestě', 'štěrk pod koly'), ('2 až 8 s', 'recepční otevírá dveře', '„Dobrý večer. Kuchyně vaří do deseti, pojďte se nejdřív najíst.“'), ('8 až 14 s', 'polévka, krb, kabáty na věšáku', 'ruch jídelny'), ('14 až 18 s', 'okno pokoje, zhasne světlo', '„Dvě noci s večeří, volno máme ještě třetí víkend v listopadu.“')])],
  kolik=('Porovnávejte s provizí, kterou byste za stejnou rezervaci dali portálu. Když reklama vyjde levněji, vyplatí se i bez stálých hostů.', dict(s=15000, k=12, z=2500, n=1))),
 'fitness': dict(
  text='U samotných posiloven vychází rozdíl menší a nejistý, u místních firem dohromady je jasný. Nechte proto slyšet trenéra a ruch sálu. Čtyři z deseti příspěvků posiloven jedou na písničce.',
  sc=[('Jen na prohlídku', '15 vteřin', [('0 až 2 s', 'ruka na klice posilovny', 'hluk sálu za dveřmi'), ('2 až 7 s', 'trenérka mluví přede dveřmi', '„Půl roku chodila kolem. Pak se zeptala, jestli může přijít jen na prohlídku.“'), ('7 až 12 s', 'obyčejní lidé cvičí, někdo se směje', '„Dneska má za sebou osmdesátý trénink.“'), ('12 až 15 s', 'dvoje boty u lavičky', '„Na prohlídku stačí přijít, nic si neberte.“')]),
      ('Přepravka s vodou', '20 vteřin', [('0 až 2 s', 'někdo zvedá přepravku s kulatými zády', '„Takhle přepravku zvedá skoro každý.“'), ('2 až 10 s', 'trenér ukáže nohy a pánev', '„Kolena ven, přepravka u těla, dívejte se před sebe.“'), ('10 až 16 s', 'stejný pohyb s činkou', '„Tohle je mrtvý tah. Právě jste se ho naučili.“'), ('16 až 20 s', 'klient kolem padesátky ho zopakuje', '„V úterý v šest začínáme úplně od začátku.“')])],
  kolik=('Zisk z jednoho nákupu je tu měsíční členství po odečtení nákladů, počet nákupů je počet měsíců, po které klient vydrží.', dict(s=8000, k=12, z=500, n=7))),
 'autoservisy': dict(
  text='V dílně nechte slyšet práci: rázový utahovák, pískající ložisko, hlas mechanika. U servisů měla taková videa asi o pětinu víc zhlédnutí než videa s písničkou.',
  sc=[('Ještě pojezdí', '15 vteřin', [('0 až 2 s', 'měrka vedle brzdové destičky', 'cvaknutí'), ('2 až 8 s', 'mechanik ukáže číslo', '„Čtyři milimetry. Měníme je kolem tří, takže ještě pojezdí.“'), ('8 až 12 s', 'auto sjíždí ze zvedáku', '„Na téhle zakázce jsme právě nevydělali.“'), ('12 až 15 s', 'mechanik zapíše datum', '„Zastavte se, změříme je i vám.“')]),
      ('Než bude fronta', '12 vteřin', [('0 až 2 s', 'teploměr u vrat ukazuje šest stupňů', 'vrata dílny'), ('2 až 7 s', 'prázdný dvůr', '„Za čtrnáct dní tu bude stát dvacet aut.“'), ('7 až 12 s', 'volný zvedák', '„Dneska máme místo v jedenáct a ve tři.“')])],
  kolik=('Přezutí samo reklamu nezaplatí. Zákazník, který se s autem vrací dvakrát ročně, ano.', dict(s=5000, k=12, z=300, n=2))),
 'pekarny': dict(
  text='U pekáren a zmrzlináren se rozdíl neukázal, u místních firem dohromady ano. Křupnutí kůrky nebo hlas pekaře nic nestojí, tak je zkuste. Skoro polovina příspěvků pekáren jede na písničce.',
  sc=[('Zní to dutě', '15 vteřin', [('0 až 2 s', 'otevřená pec, pára', 'syknutí'), ('2 až 7 s', 'pekař klepne na spodek bochníku', '„Když to zní dutě, je hotový. Zkuste to doma.“'), ('7 až 12 s', 'řez bochníkem, máslo', 'křupnutí kůrky'), ('12 až 15 s', 'police, na které už půlka chlebů chybí', '„V sobotu máme do desíti. Pak už jen rohlíky.“')]),
      ('Drak podle Matěje', '18 vteřin', [('0 až 2 s', 'dětská kresba draka', 'šustnutí papíru'), ('2 až 10 s', 'cukrářka modeluje hlavu', '„Nakreslil nám ho pětiletý Matěj. Zuby jsme přidělávali dvakrát.“'), ('10 až 14 s', 'dort vedle kresby', '„Drak je z bílé čokolády, uvnitř malina.“'), ('14 až 18 s', 'krabice se zavírá', '„Na dorty potřebujeme deset dní.“')])],
  kolik=('Na jednom rohlíku se vydělá pár korun, ale kdo chodí každý týden, přinese za rok víc než jeden dort.', dict(s=4000, k=60, z=25, n=30))),
}

EN = {
 'restaurace': dict(
  text='A song from the library is the weaker choice for food. Videos with their own sound, such as the chef’s voice, a sizzling pan or a busy room, got 24 percent more views. Still, 35 in a hundred posts run on a song.',
  sc=[('One dish, one day', '15 seconds', [('0 to 2 s', 'meat over the fire, up close', 'just the sizzle'), ('2 to 6 s', 'the chef by the fire', '“Every Thursday we start turning a whole lamb at six in the morning.”'), ('6 to 11 s', 'carving, a plate leaves the pass, a full room', '“By nine there’s nothing left of it.”'), ('11 to 15 s', 'a guest takes a bite', '“We still have a few tables for Thursday.”')]),
      ('The table by the window', '12 seconds', [('0 to 2 s', 'sunlight on an empty table', 'clinking cups'), ('2 to 6 s', 'the barista behind the counter', '“This table is taken from eight to ten, every single day.”'), ('6 to 10 s', 'coffee and pie on that table', '“At ten thirty it’s yours.”'), ('10 to 12 s', 'the storefront', 'silence, the street name is on screen')])],
  kolik=('A guest who comes once rarely pays for the ad. One who comes back four times a year does. Replace the numbers with yours.', dict(s=600, k=24, z=15, n=4))),
 'salony': dict(
  text='In a salon it helps to hear you, the scissors or the dryer, not a song. The difference is 18 percent. The easiest way is to say out loud what you are doing for the client and why.',
  sc=[('A makeover with a story', '16 seconds', [('0 to 2 s', 'grown-out ends, up close', 'scissors snipping'), ('2 to 7 s', 'the stylist behind the client', '“She came in to cut it all off. We tried this first.”'), ('7 to 12 s', 'color, blow-dry, hands in the hair', '“An inch and a half off, two shades lighter.”'), ('12 to 16 s', 'the client looks in the mirror', '“I have an opening Wednesday at two.”')]),
      ('Wednesday at two', '12 seconds', [('0 to 2 s', 'an empty chair and a wall clock', 'silence, ticking'), ('2 to 7 s', 'the esthetician sits down in it', '“Wednesday at two. The calmest hour of the week, and nobody wants it.”'), ('7 to 12 s', 'a made-up bed, a towel, dim light', '“Come then and you have the whole place to yourself.”')])],
  kolik=('For a salon it matters how many times a client comes back. An ad that loses money on the first visit can be the best investment of the year.', dict(s=600, k=12, z=40, n=5))),
 'eshopy': dict(
  text='What helps sellers is a how-to, their own sound and a reply to someone’s question. “Shop now”, “link in bio” and the word “new” cost views. So in an ordinary post, give advice rather than a push to buy. In a paid ad a call to action at the end is fine, because a click is exactly what you pay for.',
  sc=[('The problem, then the product', '15 seconds', [('0 to 2 s', 'a zipper that gets stuck', 'the zipper'), ('2 to 6 s', 'the owner holding an old jacket', '“Third winter, third broken zipper.”'), ('6 to 11 s', 'the same hand opens the new jacket in one pull', '“So we put a backpack zipper in ours. It works with gloves on.”'), ('11 to 15 s', 'packing the box', '“Order today and it ships tomorrow.”')]),
      ('Answering a comment', '20 seconds', [('0 to 2 s', 'a comment across the screen: “Can you wash it?”', 'silence'), ('2 to 8 s', 'the product turning in the washer', '“This one has been through thirty warm washes.”'), ('8 to 15 s', 'the washed one next to a new one', '“The color held. The hem gave a quarter inch.”'), ('15 to 20 s', 'the new hem, up close', '“So now we stitch it twice.”')])],
  kolik=('Use your margin, not your revenue, and include how often a customer buys in a year.', dict(s=1500, k=60, z=30, n=2))),
 'remesla': dict(
  text='Let people hear the tools and your voice. Videos with their own sound got 15 percent more views than videos with a song from the library, and it costs nothing extra.',
  sc=[('“It just drips a little”', '15 seconds', [('0 to 2 s', 'grass growing out of a gutter', 'wind, steps on a ladder'), ('2 to 6 s', 'the contractor on the ladder', '“The owner said it just drips a little by the door.”'), ('6 to 11 s', 'a glove full of mud, then water running clear', '“That’s about five years of leaves.”'), ('11 to 15 s', 'a dry wall, the truck with your name', '“We have six openings left before November.”')]),
      ('What it costs', '18 seconds', [('0 to 2 s', 'an old tub from above', 'a knock on the enamel'), ('2 to 8 s', 'the contractor sits on its edge', '“Tub out, walk-in shower in. Three days, two people.”'), ('8 to 14 s', 'demolition, waterproofing, tile', '“Most of the money goes into what you’ll never see.”'), ('14 to 18 s', 'the finished shower, water running', '“Text us a photo of your bathroom, you’ll have a price by tomorrow.”')])],
  kolik=('A contractor often gets a customer once, but the job earns more. That is why a lead can cost a lot and still pay off.', dict(s=800, k=6, z=600, n=1))),
 'hotely': dict(
  text='There are few hotels in the data, too few to prove the difference on their own. For local businesses as a whole it is clear, though. So instead of a song, let people hear the woods, breakfast or a crackling fire.',
  sc=[('Morning in the room', '12 seconds', [('0 to 2 s', 'a hand pulls the curtain, mist over the trees', 'curtain rings, birds'), ('2 to 7 s', 'coffee on the windowsill, bare feet on a wooden floor', 'nobody speaks'), ('7 to 12 s', 'a key with the room number', 'on screen: “Room 12 is open Sunday to Thursday.”')]),
      ('Arriving after dark', '18 seconds', [('0 to 2 s', 'headlights on the driveway', 'gravel under the tires'), ('2 to 8 s', 'the innkeeper opens the door', '“Good evening. The kitchen’s open till ten, come eat first.”'), ('8 to 14 s', 'soup, a fireplace, coats on the rack', 'the hum of the dining room'), ('14 to 18 s', 'a window, the light goes out', '“Two nights with dinner, the third weekend in November is still open.”')])],
  kolik=('Compare it with the commission you would pay a booking site for the same reservation. If the ad costs less, it pays off even without returning guests.', dict(s=1500, k=12, z=180, n=1))),
 'fitness': dict(
  text='For gyms alone the difference is smaller and uncertain, for local businesses as a whole it is clear. So let people hear the trainer and the noise of the room. Four out of ten gym posts run on a song.',
  sc=[('Just looking', '15 seconds', [('0 to 2 s', 'a hand on the gym door', 'noise from inside'), ('2 to 7 s', 'the trainer talks in front of the door', '“She walked past for six months. Then she asked if she could just take a look.”'), ('7 to 12 s', 'ordinary people training, someone laughs', '“Today was her eightieth session.”'), ('12 to 15 s', 'two pairs of shoes by a bench', '“Come take a look. You don’t need to bring anything.”')]),
      ('A case of water', '20 seconds', [('0 to 2 s', 'someone lifts a case of water with a rounded back', '“This is how most people pick up a case of water.”'), ('2 to 10 s', 'the trainer shows the feet and hips', '“Knees out, keep it close, eyes forward.”'), ('10 to 16 s', 'the same move with a barbell', '“That’s a deadlift. You just learned it.”'), ('16 to 20 s', 'a client in his fifties repeats it', '“Tuesday at six we start from zero.”')])],
  kolik=('Here the profit from one purchase is a monthly membership after costs, and the number of purchases is how many months a client stays.', dict(s=800, k=12, z=35, n=8))),
}


def u_nas(g, l):
    """Všechno, co má stránka oboru navíc, v pořadí: čísla, scénáře, kolik smí stát zákazník."""
    x = (CS if l == 'cs' else EN)[g]
    return cisla(g, l, x['text']) + '\n' + PRAVIDLA[l] + '\n' + scenare(x['sc'], l), kolik(l, x['kolik'][0], **x['kolik'][1])
