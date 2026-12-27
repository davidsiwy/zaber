"""Stránka oboru z našich dat: co se rozjelo, co zhlédnutí zvedá a ubírá, videa k natočení, popisky, běžná čísla a rada k reklamě.
Čísla v textech se nepíšou ručně, dosazují se z dat, aby se text a graf nikdy nerozešly: {P} příspěvků, {F} firem, {e} obvyklé zapojení v procentech, {t} podíl příspěvků s pětinásobkem, {s} délka videa,
{téma} rozdíl ve zhlédnutí v procentech bez znaménka (klíče jsou v temata.py, část před tečkou se vynechá), {vse_téma} totéž u místních firem všech oborů. Téma, které v datech oboru neobstálo, sestavení zastaví."""
import re

from kusy import bars2, data, copylist, examples, tiles, num, pct
from napady import reely
from obory_video import CS as SC_CS, EN as SC_EN, scenare, kolik
from pages import page, ul
from temata import N, graf

U, PUB = '2026-12-26', '2026-12-23'
OBORY = {}  # obor: adresy stránek (česky, anglicky), pro přehledy
VIDEA = {}  # obor: nápady na videa (česky, anglicky), bere si je obsahový plán (rok27.py)
SPOLU = ['vlastni_zvuk', 'odpoved', 'tip', 'reakce']   # co ukázat z ostatních oborů, když jich ve vlastních datech obstálo málo


def dopl(x, g, l):
    b = data('obory')[g]; T = data('temata')
    hod = {'P': num(b['postu'], l), 'F': num(b['firem'], l), 'e': num(b['e5'][1], l, 1), 't': num(100 * b['trhak'], l), 's': num(b['dur'], l), **{k.split('.')[-1]: num(abs(p), l) for k, n, p in T['obory'][g]}, **{'vse_' + k: num(abs(v[2]), l) for k, v in T['vse'].items()}}
    def f(m):
        if m.group(1) not in hod: raise SystemExit(f'obor {g}: {m.group(0)} nemá oporu v datech, věta: {x[max(0, m.start() - 60):m.end() + 40]}')
        return hod[m.group(1)]
    return re.sub(r'\{(\w+)\}', f, x)


# Obory, do kterých se sloučila stránka „reklamní videa pro …": co do reklamy natočit a na co ji pustit. Scénáře a výpočet jsou v obory_video.py.
REKLAMA = {
    'pekarny': {'cs': (['<b>Výrobu zblízka</b>: hnětení, plnění, zdobení, řez dortem.', '<b>Vytahování z pece</b> brzy ráno, s párou. Se světlem z pece vzniknou nejlepší záběry dne.', '<b>Pekaře nebo cukrářku</b>, jak řekne, co dnes upekli a v kolik to bude na pultě.', '<b>Vitrínu ve chvíli, kdy je plná</b>, a frontu zákazníků.', '<b>Zákazníka, který ochutná</b>, se souhlasem.'],
                       ['<b>Dorty na objednávku</b> k narozeninám a svatbám. Mají nejvyšší hodnotu objednávky.', '<b>Sezónní pečivo</b>: vánoční cukroví, mazance, svatomartinské rohlíčky.', '<b>Snídaně a káva</b> pro lidi z nejbližšího okolí.', '<b>Firemní catering</b> a chlebíčky na porady.'])},
    'autoservisy': {'cs': (['<b>Mechanika s dílem v ruce</b> a jednu větu, co je s ním špatně.', '<b>Proměnu před a po</b> u detailingu: interiér, lak, kola, ze stejného úhlu.', '<b>Detail práce</b> v první vteřině: klíč, pěna, leštička.', '<b>Předání auta zákazníkovi</b>, pokud souhlasí.', '<b>Čistou dílnu.</b> Pořádek budí důvěru.'],
                           ['<b>Přezouvání pneu</b> v říjnu a v březnu, zhruba dva týdny předtím, než lidé začnou přezouvat.', '<b>Servisní prohlídku a STK</b> s cenou, od které začínáte.', '<b>Klimatizaci</b> před létem.', '<b>Detailing a keramiku</b> jako dárek nebo před prodejem auta.'])},
    'fitness': {'cs': (['<b>Trenéra s klientem</b> při tréninku, s krátkým komentářem, na co si dát pozor.', '<b>Jeden cvik s vysvětlením.</b> Návody si lidé ukládají častěji než jiné příspěvky.', '<b>Klienta, který řekne, kde začínal</b> a co se změnilo. Se souhlasem.', '<b>Atmosféru lekce</b>: skupinu, smích, energii.', '<b>Detail v první vteřině</b>: ruce na čince, tkaničky, kapka potu.'],
                       ['<b>První lekce nebo trénink zdarma.</b> Nejnižší bariéra pro nového klienta.', '<b>Leden a září</b>, kdy lidé začínají. Reklamy připravte dopředu.', '<b>Permanentky a členství</b> pro lidi, kteří už u vás byli.', '<b>Osobní tréninky</b> s konkrétním cílem, třeba záda nebo návrat po porodu.']),
                'en': (['<b>The trainer with a client</b> during a session, with a short tip.', '<b>One exercise explained.</b> People save how-to posts more often than others.', '<b>A client saying where they started</b> and what changed, with consent.', '<b>The feel of a class</b>: the group, laughter, energy.', '<b>A detail in the first second</b>: hands on a bar, laces, a drop of sweat.'],
                       ['<b>A free first session.</b> The lowest barrier for a new client.', '<b>January and September</b>, when people start. Prepare the ads ahead.', '<b>Memberships</b> for people who have already visited.', '<b>Personal training</b> with a specific goal, such as a stronger back or getting back in shape after pregnancy.'])},
}


def reklamni_cast(g, l):
    """Obsah bývalé stránky „reklamní videa pro obor": co natočit, na co reklamu pustit, dva scénáře a kolik smí stát zákazník."""
    if l not in REKLAMA.get(g, {}): return ''
    cs = l == 'cs'; co, nac = REKLAMA[g][l]; x = (SC_CS if cs else SC_EN)[g]
    prav = '<p>Jak má reklama vypadat obecně, od první vteřiny po poslední větu, popisuje deset pravidel z našich kampaní ve studii o tom, <a href="/co-prodava-ve-video-reklamach/">co prodává ve video reklamách</a>.</p>' if cs else '<p>For what a good ad looks like in general, from the first second to the last line, see the ten rules from our campaigns in <a href="/en/what-sells-in-video-ads/">what sells in video ads</a>.</p>'
    return f"<h3>{'Co do reklamy natočit' if cs else 'What to film for an ad'}</h3>\n{ul(co)}\n<h3>{'Na co reklamu pustit' if cs else 'What to promote'}</h3>\n{ul(nac)}\n{prav}\n{scenare(x['sc'], l)}\n{kolik(l, x['kolik'][0], **x['kolik'][1])}"


def spolecne(g, l):
    """Když v datech oboru obstála nejvýš tři témata, přidáme, co platí u místních firem dohromady."""
    T = data('temata'); r = T['obory'][g]; cs = l == 'cs'
    if len(r) > 3: return ''
    ks = [k for k in SPOLU if k not in [x[0] for x in r]]
    rows = [(N[k][0 if cs else 1], T['vse'][k][2], num(T['vse'][k][0], l) + (' příspěvků' if cs else ' posts')) for k in ks]
    uvod = ('Víc toho v datech samotného oboru neobstálo, firem je v nich na jisté závěry málo.' if r else 'V datech samotného oboru zatím nic neobstálo, firem je v nich na jisté závěry málo.') if cs else ('Nothing else held up in the data of this industry alone, because it has too few businesses.' if r else 'Nothing held up in the data of this industry alone yet, because it has too few businesses.')
    return f"<p>{uvod} {'U místních firem všech oborů dohromady je ale jasné tohle:' if cs else 'For local businesses in all industries together, this much is clear:'}</p>\n{bars2(rows, l)}"


def obor(g, slug, title, desc, h1, lead, typy, videa, popisky, tagy, reklama, faq, short, label, rel, ukazky=(), navic=('', '')):
    """Každý parametr kromě g je dvojice (česky, anglicky). navic: vlastní oddíl za hashtagy, třeba obsah sloučené stránky."""
    OBORY[g] = slug; VIDEA[g] = videa
    b = data('obory')[g]; pr = b.get('profily')  # profily vybrané podle hashtagů oboru
    for i, l in enumerate(('cs', 'en')):
        cs = l == 'cs'; t = lambda a, e: a if cs else e; d = lambda x: dopl(x, g, l)
        P, F = num(b['postu'], l), num(b['firem'], l); kdo = t('profilů', 'profiles') if pr else t('firem', 'businesses')
        co = ''.join(f'<h3>{h[i]}</h3><p>{d(p[i])}</p>{examples(g, ix, l)}' for h, p, ix in typy)
        vlastni = graf(g, l) if data('temata')['obory'][g] else ''
        body = f'''<p class="data">{t(f'Čísla na téhle stránce jsou z TikToku: {P} příspěvků od {F} {kdo} z USA, hlavně z let 2023 až 2025. Instagram taková data nedává a české firmy v nich nejsou. Nápady jsou pro obě sítě.', f'The numbers on this page come from TikTok: {P} posts by {F} {kdo} in the US, mostly from 2023 to 2025. Instagram does not publish data like this. The ideas work for both apps.')} <a href="/{t('odkud-mame-cisla', 'en/where-our-numbers-come-from')}/">{t('Odkud je máme', 'More about the data')}</a></p>
<h2>{t('Co se rozjelo', 'What took off')}</h2>
<p>{t('Číslo říká, kolikrát víc zhlédnutí příspěvek měl, než je u jeho profilu obvyklé.', 'The number shows how many times more views the post got than its profile usually does.')}</p>
{co}
<h2>{t('Co zhlédnutí zvedá a co ubírá', 'What raises views and what lowers them')}</h2>
{vlastni}{spolecne(g, l)}
<p>{t('Celý přehled za všechny obory je ve studii o tom, <a href="/co-funguje-mistnim-firmam-na-socialnich-sitich/">co funguje místním firmám</a>.', 'The full picture across industries is in our study of <a href="/en/what-works-for-local-businesses-on-social-media/">what works for local businesses</a>.')}</p>
<h2>{t('Videa, která natočíte tento týden', 'Videos you can film this week')}</h2>
{reely(videa[i], cs)}
<h2>{t('Popisky ke zkopírování', 'Captions to copy')}</h2>
{copylist(popisky[i], l)}
<p>{t('Hashtagy dejte nejvýš pět:', 'Use five hashtags at most:')} {tagy[i]}</p>
{navic[i]}
<h2>{t('Jaká čísla jsou běžná', 'What numbers are normal')}</h2>
{tiles([(num(b['dur'], l) + t(chr(160) + 's', ' s'), t('trvá obvyklé video z tohoto oboru', 'is the usual video length in this industry')), (pct(b['e5'][1], l, 1, False), t('lidí dá lajk, komentář, uložení nebo sdílení, u příspěvků s víc než 5 tisíci zhlédnutí', 'of viewers like, comment, save or share, on posts with more than 5,000 views')), (pct(100 * b['trhak'], l, 0, False), t('příspěvků má aspoň pětkrát víc zhlédnutí než obvykle', 'of posts get at least five times the usual views'))])}
<p>{t('Obvyklá zhlédnutí neuvádíme, protože nejslabší příspěvky v databázi chybí. Seřaďte si podle zhlédnutí svých posledních dvacet příspěvků, ten prostřední je váš normál. Zapojení spočítá <a href="/engagement-rate/">kalkulačka</a>.', 'We leave out the usual number of views because the weakest posts are missing from the database. Sort your own last twenty posts by views: the one in the middle is your normal. For engagement, use the <a href="/en/engagement-rate-calculator/">calculator</a>.')}</p>
<h2>{t('Co patří do placené reklamy', 'What belongs in a paid ad')}</h2>
{d(reklama[i])}
{reklamni_cast(g, l)}
<p class="src">{t('Zdroj: vlastní rozbor veřejné databáze TikTok-10M, ' + ('profily, které mají ve většině příspěvků hashtagy oboru' if pr else 'firemní profily') + ', aspoň deset příspěvků. Ukázky patří svým autorům, odkazujeme na originály.', 'Source: our own analysis of the public TikTok-10M database, ' + ('profiles that use industry hashtags in most of their posts' if pr else 'business profiles') + ', at least ten posts each. The examples belong to their authors and we link to the originals.')}</p>'''
        page(slug[i], d(title[i]), d(desc[i]), h1[i], d(lead[i]), body, [(d(a), d(o)) for a, o in faq[i]], videos=list(ukazky), kind='obordata', label=label[i], updated=U, published=PUB, lang=l, alt='en/' + slug[1] if cs else slug[0], short=[d(x) for x in short[i]], rel=list(rel[i]))
