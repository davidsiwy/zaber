"""Témata příspěvků (česky, anglicky). Čísla jsou v data/temata.json, počítá je vyzkum/seo."""
from kusy import data, bars2, num

N = {
    'vlastni_zvuk': ('Vlastní zvuk místo písničky z knihovny', 'Your own sound instead of a library song'),
    'zvuk': ('ASMR nebo „satisfying“ v popisku', '"ASMR" or "satisfying" in the caption'), 'odpoved': ('Odpověď na komentář', 'A reply to a comment'), 'navod': ('Návod krok za krokem', 'A how-to'), 'tip': ('Tip nebo rada', 'A tip or advice'),
    'cena': ('Cena v popisku', 'A price in the caption'), 'sleva': ('Sleva, výprodej', 'A discount or a sale'), 'objednat': ('„Objednejte se“, „odkaz v profilu“', '"Book now", "link in bio"'), 'reakce': ('„Komentujte, označte, sledujte“', '"Comment, tag, follow"'),
    'pozvanka': ('Pozvánka na akci', 'An invitation to an event'), 'svatky': ('Svátky a přání', 'Holidays and greetings'), 'novinka': ('Novinka, „právě dorazilo“', 'Something new, "just arrived"'), 'zakulisi': ('„Zákulisí“, „den se mnou“', '"Behind the scenes", "day in my life"'),
    'humor': ('Vtip a nadsázka', 'A joke'), 'chvala': ('„Nejlepší“, „úžasné“, „kvalita“', '"Best", "amazing", "quality"'), 'dekujeme': ('Poděkování, výročí, úspěchy', 'Thank you, anniversaries, awards'), 'lide': ('Představení týmu', 'Introducing the team'),
    'zakaznik': ('Slovo zákazník nebo klient', 'The word customer or client'), 'mesto': ('Jméno města v popisku', 'The city name in the caption'), 'adresa': ('Adresa, otevírací doba, špendlík', 'The address, opening hours, a map pin'), 'zastavte': ('„Přijďte“, „zastavte se“', '"Come see us", "stop by"'), 'deti': ('Děti a rodiče', 'Kids and parents'),
    'konec': ('„Počkejte do konce“', '"Wait for it"'), 'chyba': ('Chyba, varování, „nikdy“', 'A mistake, a warning, "never"'), 'proc': ('Vysvětlení „proč“', 'Explaining why'), 'postup': ('Postup, „jak to vzniká“', 'The process, "how it\'s made"'), 'promena': ('Proměna před a po', 'Before and after'),
    'soutez': ('Soutěž o ceny', 'A giveaway'), 'trend': ('Hashtagy #viral, #fyp, #trending', 'Tags such as #viral, #fyp, #trending'), 'otazka': ('Otázka v popisku', 'A question in the caption'), 'dil': ('Pokračování, „2. díl“', 'A series, "part 2"'),
    'psi.plemeno': ('Jméno plemene', 'The name of the breed'), 'psi.roztomily': ('„Roztomilý“, „úžasný“, „láska“', '"Adorable", "amazing", "love"'), 'psi.vycesavani': ('Vyčesávání a línání', 'De-shedding'),
    'joga.stroj': ('Reformer, hot jóga, pot', 'Reformer, hot yoga, sweat'), 'svatby.vyberte': ('Výběr: „které byste si vzala?“', 'A choice: "which one would you pick?"'), 'svatby.maminka': ('Maminka nevěsty', 'The mother of the bride'),
    'sperky.par': ('Páry a zásnuby', 'Couples and proposals'), 'fotograf.jak': ('Jak fotka vznikla', 'How the photo was made'), 'bary.vecer': ('Pozvánka na dnešní večer', 'An invitation for tonight'), 'farmy.zvirata': ('Zvířata', 'Animals'),
    'reality.finance': ('Sazby, hypotéka, poplatky', 'Rates, mortgages, closing costs'), 'reality.kupci': ('„Kupující“ a „prodávající“', '"Buyers" and "sellers"'), 'reality.zvlastni': ('Neobvyklý dům', 'An unusual home'),
    'zubari.usmev': ('„Úsměv“', '"Smile"'), 'zubari.rovnatka': ('Rovnátka a barvy gumiček', 'Braces and band colors'), 'kavarny.napoj': ('Konkrétní pití: latte, espresso', 'A specific drink: latte, espresso'), 'fitness.pridejte': ('Začátečníci, „přidejte se“', 'Beginners, "join us"'),
    'autobazary.inzerat': ('Řeč inzerátu: nájezd, ojeté, splátky', 'Listing talk: mileage, used, financing'), 'autobazary.zvuk_auta': ('Motor a startování', 'The engine and a cold start'), 'nehty.klientka': ('Klientka a její přání', 'The client and what she wanted'),
    'restaurace.jidelnicek': ('Slova z lístku: křupavý, šťavnatý', 'Menu words: crispy, juicy'), 'pekarny.oblibene': ('„Naše oblíbené“, „nenechte si ujít“', '"Our favorite", "don\'t miss"'), 'remesla.firma': ('Řeči o firmě: služby, tým, kvalita', 'Company talk: services, team, quality'),
    'hotely.misto': ('Místo: bazén, výhled, chatka', 'The place: a pool, a view, a cabin'), 'kliniky.nabidka': ('Nabídka a objednání', 'Offers and appointments'), 'obchody.skladem': ('„Nově skladem“', '"Now available"'), 'obchody.dar': ('Tip na dárek', 'A gift idea'),
    'moda.ples': ('Ples, svatba, maturita', 'Prom, weddings, graduation'), 'piercing.hotove': ('Hotová kérka, „dnes hotovo“', 'A finished piece, "done today"'), 'autoservisy.nabidka': ('Nabídka a objednání', 'Offers and appointments'),
}


def graf(g, l):
    """Graf oboru: co u jeho profilů zhlédnutí přidává a co ubírá."""
    cs = l == 'cs'; T = data('temata'); r = T['obory'][g]
    rows = [(N[k][0 if cs else 1], p, num(n, l) + (' příspěvků' if cs else ' posts')) for k, n, p in r]
    note = ('Rozdíl ve zhlédnutí proti ostatním příspěvkům téhož profilu. Téma poznáme podle popisku a ukazujeme jen to, co je v datech oboru dost jisté (<a href="/odkud-mame-cisla/">jak počítáme</a>).'
            if cs else 'Difference in views compared with the other posts of the same profile. We go by the caption and only show what is certain enough in the data of this industry (<a href="/en/where-our-numbers-come-from/">how we count</a>).')
    return bars2(rows, l, note)
