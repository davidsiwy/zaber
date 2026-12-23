"""Stránka oboru z našich dat: co se rozjelo, co zhlédnutí zvedá a ubírá, videa k natočení, popisky, běžná čísla a rada k reklamě."""
from kusy import data, bars2, copylist, examples, tiles, num, pct
from napady import reely
from pages import page

U = '2026-12-23'


def slova(g, xs, l):
    """xs: (slovo v datech, česky, anglicky). Procenta se berou z dat, ne z ruky."""
    d = {a: p for a, _, _, p in data('obory')[g]['nahoru'] + data('obory')[g]['dolu']}
    return [(cs if l == 'cs' else en, d[k]) for k, cs, en in xs]


def obor(g, slug, title, desc, h1, lead, typy, up, dn, videa, popisky, tagy, reklama, faq, short, label, rel):
    """Každý parametr kromě g, up a dn je dvojice (česky, anglicky)."""
    b = data('obory')[g]
    for i, l in enumerate(('cs', 'en')):
        cs = l == 'cs'; t = lambda a, e: a if cs else e
        P, F = num(b['postu'], l), num(b['firem'], l)
        co = ''.join(f'<h3>{h[i]}</h3><p>{p[i]}</p>{examples(g, ix, l)}' for h, p, ix in typy)
        rows = sorted(slova(g, up, l) + slova(g, dn, l), key=lambda r: -r[1])
        body = f'''<h2>{t('Co se rozjelo', 'What took off')}</h2>
<p>{t(f'Z {P} příspěvků od {F} firem jsme vybrali ty, které měly mnohonásobně víc zhlédnutí, než je u jejich profilu obvyklé, a hledali, co mají společného. Číslo u každého říká, kolikrát.', f'From {P} posts by {F} businesses we picked the ones that got many times more views than their profile usually does, and looked for what they share. The number shows how many times.')}</p>
{co}
<h2>{t('Co zhlédnutí zvedá a co ubírá', 'What raises views and what lowers them')}</h2>
<p>{t('Porovnali jsme příspěvky stejných profilů podle toho, která slova mají v popisku.', 'We compared posts of the same profiles by the words in their captions.')}</p>
{bars2(rows, l, t('Zhlédnutí příspěvků s daným slovem proti obvyklému příspěvku téhož profilu. Počítáme jen slova z nejméně čtrnácti příspěvků od pěti firem. Slovo samo nic nedělá, ukazuje, o čem příspěvek je.', 'Views of posts with the word compared with the usual post of the same profile. We only count words found in at least fourteen posts by five businesses. The word itself does nothing, it shows what the post is about.'))}
<h2>{t('Videa, která natočíte tento týden', 'Videos you can film this week')}</h2>
{reely(videa[i], cs)}
<h2>{t('Popisky ke zkopírování', 'Captions to copy')}</h2>
{copylist(popisky[i], l)}
<p>{t('Hashtagy dejte nejvýš pět:', 'Use five hashtags at most:')} {tagy[i]}</p>
<h2>{t('Jaká čísla jsou běžná', 'What numbers are normal')}</h2>
{tiles([(num(round(b['med'], -2), l), t('zhlédnutí má obvyklý příspěvek firmy z tohoto oboru', 'views for the usual post of a business in this industry')), (pct(b['zapoj'], l, 1, False), t('lidí dá lajk, komentář, uložení nebo sdílení', 'of viewers like, comment, save or share')), (pct(100 * b['trhak'], l, 0, False), t('příspěvků má aspoň pětkrát víc zhlédnutí než obvykle', 'of posts get at least five times the usual views'))])}
<p>{t(f'Jde o aktivní firemní profily na TikToku, většinou z USA. V Česku čekejte zhlédnutí méně, poměry mezi typy příspěvků ale platí podobně. Svoje zapojení si spočítáte v <a href="/engagement-rate/">kalkulačce</a>.', f'These are active business profiles on TikTok, mostly in the US. Compare your own numbers with the <a href="/en/engagement-rate-calculator/">engagement rate calculator</a>.')}</p>
<h2>{t('Co patří do placené reklamy', 'What belongs in a paid ad')}</h2>
{reklama[i]}
<p class="src">{t('Zdroj: vlastní rozbor veřejné databáze TikTok-10M, firemní profily s aspoň osmi příspěvky. Ukázky patří svým autorům, odkazujeme na originály.', 'Source: our own analysis of the public TikTok-10M database, business profiles with at least eight posts. The examples belong to their authors and we link to the originals.')}</p>'''
        page(slug[i], title[i], desc[i], h1[i], lead[i], body, faq[i], videos=[], kind='obordata', label=label[i], updated=U, published=U, lang=l, alt='en/' + slug[1] if cs else slug[0], short=short[i], rel=list(rel[i]))
