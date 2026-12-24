"""Marketingový kalendář ke stažení: soubory media/kalendar/reklo-<země>.ics a rámeček s tlačítky na stránce kalendáře.
Vedle svátků je v něm před největšími dny i připomínka, kdy se chystat (6 týdnů) a kdy pustit první reklamu (3 týdny).
V názvu souboru není rok, aby ho příští rok šlo doplnit a kdo si kalendář přidal, měl nové dny sám."""
import datetime as D, html, os, re
from urllib.parse import quote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = 'https://reklo.cz'; ROK = 2027
KAM = os.path.join(ROOT, 'media', 'kalendar'); RAZITKO = '20261224T080000Z'
DNY = {'cs': ['pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota', 'neděle'], 'en': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']}
MES = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
den = lambda s: D.date(ROK, *map(int, s.split('-')))

# Největší dny v roce podle země: k nim se dělají připomínky.
VELKE = {
    'cs': [('02-14', 'Valentýn'), ('03-08', 'Mezinárodní den žen'), ('03-28', 'Velikonoce'), ('05-09', 'Den matek'), ('06-20', 'Den otců'), ('11-26', 'Black Friday'), ('12-24', 'Vánoce')],
    'us': [('02-14', 'Valentine\'s Day'), ('03-28', 'Easter'), ('05-09', 'Mother\'s Day'), ('06-20', 'Father\'s Day'), ('10-31', 'Halloween'), ('11-25', 'Thanksgiving'), ('11-26', 'Black Friday'), ('12-25', 'Christmas')],
    'uk': [('02-14', 'Valentine\'s Day'), ('03-07', 'Mother\'s Day'), ('03-28', 'Easter'), ('06-20', 'Father\'s Day'), ('10-31', 'Halloween'), ('11-26', 'Black Friday'), ('12-25', 'Christmas')],
    'canada': [('02-14', 'Valentine\'s Day'), ('03-28', 'Easter'), ('05-09', 'Mother\'s Day'), ('06-20', 'Father\'s Day'), ('10-11', 'Thanksgiving'), ('10-31', 'Halloween'), ('11-26', 'Black Friday'), ('12-25', 'Christmas')],
    'australia': [('02-14', 'Valentine\'s Day'), ('03-28', 'Easter'), ('05-09', 'Mother\'s Day'), ('06-30', 'EOFY'), ('09-05', 'Father\'s Day'), ('11-02', 'the Melbourne Cup'), ('11-26', 'Black Friday'), ('12-25', 'Christmas')],
    'de': [('02-14', 'Valentinstag'), ('03-28', 'Ostern'), ('05-06', 'Vatertag'), ('05-09', 'Muttertag'), ('11-26', 'Black Friday'), ('12-24', 'Weihnachten')],
    'pl': [('02-14', 'Walentynki'), ('03-08', 'Dzień Kobiet'), ('03-28', 'Wielkanoc'), ('05-26', 'Dzień Matki'), ('06-23', 'Dzień Ojca'), ('11-26', 'Black Friday'), ('12-24', 'Wigilia')],
    'es': [('02-14', 'San Valentín'), ('03-19', 'Día del Padre'), ('03-21', 'Semana Santa'), ('05-02', 'Día de la Madre'), ('11-26', 'Black Friday'), ('12-25', 'Navidad')],
    'fr': [('02-14', 'Saint-Valentin'), ('03-28', 'Pâques'), ('05-30', 'Fête des Mères'), ('06-20', 'Fête des Pères'), ('11-26', 'Black Friday'), ('12-25', 'Noël')],
    'it': [('02-14', 'San Valentino'), ('03-08', 'Festa della donna'), ('03-19', 'Festa del papà'), ('03-28', 'Pasqua'), ('05-09', 'Festa della mamma'), ('11-26', 'Black Friday'), ('12-25', 'Natale')],
    'sk': [('02-14', 'Valentín'), ('03-08', 'MDŽ'), ('03-28', 'Veľká noc'), ('05-09', 'Deň matiek'), ('06-20', 'Deň otcov'), ('11-26', 'Black Friday'), ('12-24', 'Vianoce')],
}
# Název kalendáře, připomínka 6 týdnů předem, připomínka 3 týdny předem, vysvětlení k oběma.
SLOVA = {
    'cs': ('Marketingový kalendář 2027 (Reklo)', 'Za 6 týdnů {x}, vymyslete nabídku a točte', 'Za 3 týdny {x}, spusťte první reklamu', 'Vyberte jednu věc, kterou nabídnete, a natočte k ní pár záběrů telefonem.', 'Nechte ji pár dní běžet. Další videa a rozpočet přidejte dva týdny předem.'),
    'en': ('Marketing calendar 2027 (Reklo)', '6 weeks to {x}, plan the offer and film', '3 weeks to {x}, start the first ad', 'Pick one thing to offer and film a few shots on your phone.', 'Let it run for a few days. Add more videos and budget two weeks before.'),
    'de': ('Marketingkalender 2027 (Reklo)', 'In 6 Wochen ist {x}, Angebot festlegen und drehen', 'In 3 Wochen ist {x}, erste Anzeige starten', 'Legen Sie ein Angebot fest und drehen Sie dazu ein paar Aufnahmen mit dem Handy.', 'Lassen Sie sie ein paar Tage laufen. Weitere Videos und mehr Budget kommen zwei Wochen vorher dazu.'),
    'pl': ('Kalendarz marketingowy 2027 (Reklo)', 'Za 6 tygodni {x}, wybierz ofertę i nagrywaj', 'Za 3 tygodnie {x}, włącz pierwszą reklamę', 'Wybierz jedną rzecz, którą zaproponujesz, i nagraj do niej kilka ujęć telefonem.', 'Daj jej kilka dni. Kolejne filmy i budżet dodaj dwa tygodnie przed terminem.'),
    'es': ('Calendario de marketing 2027 (Reklo)', '{x} en 6 semanas, decide la oferta y graba', '{x} en 3 semanas, lanza el primer anuncio', 'Elige una sola cosa que ofrecer y graba unas tomas con el móvil.', 'Déjalo unos días. Añade más vídeos y presupuesto dos semanas antes.'),
    'fr': ('Calendrier marketing 2027 (Reklo)', '{x} dans 6 semaines, choisissez l’offre et filmez', '{x} dans 3 semaines, lancez la première publicité', 'Choisissez une seule chose à proposer et filmez quelques plans au téléphone.', 'Laissez-la tourner quelques jours. Ajoutez d’autres vidéos et du budget deux semaines avant.'),
    'it': ('Calendario marketing 2027 (Reklo)', '{x} tra 6 settimane, decidi l’offerta e gira i video', '{x} tra 3 settimane, lancia la prima inserzione', 'Scegli una sola cosa da proporre e gira qualche ripresa con il telefono.', 'Lasciala girare qualche giorno. Altri video e budget si aggiungono due settimane prima.'),
    'sk': ('Marketingový kalendár 2027 (Reklo)', 'O 6 týždňov {x}, vymyslite ponuku a točte', 'O 3 týždne {x}, spustite prvú reklamu', 'Vyberte jednu vec, ktorú ponúknete, a natočte k nej pár záberov telefónom.', 'Nechajte ju pár dní bežať. Ďalšie videá a rozpočet pridajte dva týždne vopred.'),
}
# Dny, které jsou na stránce v jednom řádku pohromadě, v kalendáři ale mají být každý zvlášť.
NAVIC = {'pl': [(d, d, 'Niedziela handlowa', 'Sklepy są otwarte. Napisz, od kiedy do kiedy.') for d in ('03-21', '04-25', '06-27', '08-29', '12-05', '12-12', '12-19')]}
ZEME = {'uk': 'UK', 'canada': 'Canada', 'australia': 'Australia', 'us': 'US'}


def z_textu(l, t):
    """Datum napsané v tabulce -> (od, do) jako MM-DD, nebo None. Den v týdnu se zkontroluje."""
    f = lambda m, d: f'{int(m):02d}-{int(d):02d}'
    if l == 'cs':
        m = re.fullmatch(r'(\d+)\. (\d+)\. (\w+)', t)
        if m:
            x = f(m.group(2), m.group(1)); assert DNY['cs'][den(x).weekday()] == m.group(3), (t, DNY['cs'][den(x).weekday()]); return x, x
        m = re.fullmatch(r'(\d+)\. (?:až|a) (\d+)\. (\d+)\.', t)
        if m: return f(m.group(3), m.group(1)), f(m.group(3), m.group(2))
        m = re.fullmatch(r'do (\d+)\. (\d+)\.', t)
        if m: return (f(m.group(2), m.group(1)),) * 2
        return None
    m = re.fullmatch(r'(\w{3}), (\w{3}) (\d+)', t)
    if m:
        x = f(MES.index(m.group(2)) + 1, m.group(3)); assert DNY['en'][den(x).weekday()] == m.group(1), (t, DNY['en'][den(x).weekday()]); return x, x
    m = re.fullmatch(r'(\w{3}) (\d+) to (\d+)', t)
    if m: return f(MES.index(m.group(1)) + 1, m.group(2)), f(MES.index(m.group(1)) + 1, m.group(3))
    m = re.fullmatch(r'until (\w{3}) (\d+)', t)
    if m: return (f(MES.index(m.group(1)) + 1, m.group(2)),) * 2
    return None


def _radek(s):
    """Nejvýš 75 bajtů na řádek, zbytek pokračuje na dalším s mezerou na začátku (RFC 5545)."""
    b = s.encode('utf-8'); out = []
    while len(b) > (75 if not out else 74):
        k = 75 if not out else 74
        while (b[k] & 0xC0) == 0x80: k -= 1
        out.append(b[:k]); b = b[k:]
    return b'\r\n '.join(out + [b]).decode('utf-8')


_t = lambda s: s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')


def soubor(zeme, l, radky, url):
    """radky: [(od, do, co, k čemu)] s daty MM-DD. Zapíše media/kalendar/reklo-<zeme>.ics a vrátí počet záznamů."""
    jm, sest, tri, p6, p3 = SLOVA[l]; z = ZEME.get(zeme)
    if z: jm = jm.replace(' (Reklo)', f' {z} (Reklo)')
    uda = [(den(a), den(b), co, k) for a, b, co, k in [*radky, *NAVIC.get(zeme, [])]]
    for d, x in VELKE[zeme]:
        for tydnu, nazev, popis in ((6, sest, p6), (3, tri, p3)):
            kdy = den(d) - D.timedelta(weeks=tydnu)
            if kdy.year == ROK: uda.append((kdy, kdy, nazev.format(x=x), popis))
    uda.sort(key=lambda r: (r[0], r[2])); o = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Reklo//Marketing calendar//' + l.upper(), 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:' + _t(jm), 'NAME:' + _t(jm),
                                                   'REFRESH-INTERVAL;VALUE=DURATION:P7D', 'X-PUBLISHED-TTL:P7D', 'URL:' + url]
    jm2 = {}
    for a, b, co, k in uda:
        i = f'{a:%m%d}'; jm2[i] = jm2.get(i, 0) + 1
        o += ['BEGIN:VEVENT', f'UID:{ROK}{i}-{jm2[i]}-{zeme}@reklo.cz', 'DTSTAMP:' + RAZITKO, f'DTSTART;VALUE=DATE:{a:%Y%m%d}', f'DTEND;VALUE=DATE:{b + D.timedelta(days=1):%Y%m%d}',
              'SUMMARY:' + _t(co), 'DESCRIPTION:' + _t(k + '\n\n' + url), 'URL:' + url, 'TRANSP:TRANSPARENT', 'END:VEVENT']
    os.makedirs(KAM, exist_ok=True)
    with open(os.path.join(KAM, f'reklo-{zeme}.ics'), 'w', encoding='utf-8', newline='') as f: f.write('\r\n'.join(_radek(x) for x in o + ['END:VCALENDAR']) + '\r\n')
    return len(uda)


TL = {'cs': ('Celý rok rovnou ve vašem kalendáři', 'Zdarma, bez přihlášení a bez e-mailu. Před největšími dny vám sám připomene, kdy se chystat a kdy pustit reklamu.', 'Google Kalendář', 'iPhone a Mac', 'Outlook a ostatní (.ics)'),
      'en': ('The whole year in your own calendar', 'Free, with no sign-up and no email. Before the biggest days it also reminds you when to prepare and when to start your ads.', 'Google Calendar', 'iPhone and Mac', 'Outlook and others (.ics)')}


def ramecek(zeme, l, jmeno):
    """Tři tlačítka nad kalendářem. Google a Apple si adresu přidají jako odběr, ostatní si stáhnou soubor."""
    a = f'reklo.cz/media/kalendar/reklo-{zeme}.ics'; h, p, g, i, s = TL[l]
    return (f'<div class="ics"><p><b>{h}</b><span>{p}</span></p><p class="ib"><a class="btn btn-s" href="https://calendar.google.com/calendar/r?cid={quote("webcal://" + a, safe="")}" target="_blank" rel="nofollow noopener">{g}</a>'
            f'<a class="btn btn-s btn-2" href="webcal://{a}">{i}</a><a class="btn btn-s btn-2" href="/media/kalendar/reklo-{zeme}.ics" download="{jmeno}.ics">{s}</a></p></div>')


def z_tabulky(zeme, l, ks, slug):
    """Rámeček a soubor pro kalendář, který má data napsaná slovy (česká a americká stránka v napady.py)."""
    rad = [(*d, co, k) for _, ms in ks for t, co, k in ms for d in [z_textu(l, t)] if d]
    soubor(zeme, l, rad, f'{SITE}/{slug}/'); return ramecek(zeme, l, slug.split('/')[-1])


def prepsat(p, f):
    """Soubor .ics s jinou doménou: řádky se spojí, přepíšou a znovu zalomí."""
    x = open(p, encoding='utf-8', newline='').read().replace('\r\n ', ''); return '\r\n'.join(_radek(r) for r in f(x).split('\r\n'))
