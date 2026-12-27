"""Zveřejněné české ceny za videa a správu sítí, i s odkazy na ceníky. Přečteno v prosinci 2026, na jednom místě, ať na všech stránkách sedí stejně.
Když se ceník změní, opraví se tady a v tabulkách na stránkách kolik-stoji-reklamni-video a sprava-socialnich-siti-cena."""
A = lambda u, t: f'<a href="{u}" target="_blank" rel="nofollow noopener">{t}</a>'
REELSVIDEO = A('https://www.reelsvideo.cz/cenik', 'ReelsVideo')                                          # střih od 1 500, natočení a střih od 4 900, správa kampaně 2 500
LOOPSIDE = A('https://www.loopside.cz/blog/kolik-stoji-reels', 'Loopside')                                # střih 1 500 až 2 500, na míru 4 900 až 8 500, balíčky 27 až 59 tisíc
TRENDII = A('https://trendii.cz/blog/kolik-stoji-nataceni-reels-a-firemniho-videa', 'Trendii')           # střih 2 500, jedno Reels 6 000, půlden 18 000, den 33 000
TRENDII_SPRAVA = A('https://trendii.cz/blog/kolik-stoji-sprava-socialnich-siti', 'Trendii')              # 32 000, 44 000, 59 000 za 4, 8, 12 videí, Meta Ads od 6 990
VANDEJ = A('https://vandej.cz/cenik/', 'Vandej')                                                         # správa 5 000, 8 000, 12 000 za 2, 3, 4 příspěvky týdně
MEUI = A('https://meui-creative.com/sluzby/sprava-socialnich-siti', 'Meui Creative')                     # od 6 900, 12 900 až 19 900, od 29 900, kampaně od 7 900
BRACKMEDIA = A('https://brackmedia.cz/sprava-socialnich-siti-cena/', 'Brackmedia')                       # odhad trhu: na volné noze 5 až 15 tisíc, menší agentura 20 až 50 tisíc
COSMOFRAME = A('https://cosmoframe.com/kolik-stoji-video-na-socialni-site', 'Cosmoframe')                # spot od 18 000, firemní video od 45 000
STRIH = f'<p class="src">Ceny střihu podle zveřejněných ceníků, prosinec 2026: {REELSVIDEO}, {LOOPSIDE} a {TRENDII}.</p>'
