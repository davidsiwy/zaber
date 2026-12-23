"""Stránka oboru z našich dat: co se rozjelo, co zhlédnutí zvedá a ubírá, videa k natočení, popisky, běžná čísla a rada k reklamě."""
from kusy import data, copylist, examples, tiles, num, pct
from napady import reely
from pages import page
from temata import graf

U = '2026-12-23'
OBORY = {}  # obor: adresy stránek (česky, anglicky), pro přehledy


def obor(g, slug, title, desc, h1, lead, typy, videa, popisky, tagy, reklama, faq, short, label, rel, ukazky=()):
    """Každý parametr kromě g je dvojice (česky, anglicky)."""
    OBORY[g] = slug
    b = data('obory')[g]; pr = b.get('profily')  # profily vybrané podle hashtagů oboru
    for i, l in enumerate(('cs', 'en')):
        cs = l == 'cs'; t = lambda a, e: a if cs else e
        P, F = num(b['postu'], l), num(b['firem'], l); kdo = t('profilů', 'profiles') if pr else t('firem', 'businesses'); ci = t('z oboru', 'industry') if pr else t('firem', 'business')
        co = ''.join(f'<h3>{h[i]}</h3><p>{p[i]}</p>{examples(g, ix, l)}' for h, p, ix in typy)
        body = f'''<h2>{t('Co se rozjelo', 'What took off')}</h2>
<p>{t(f'Z {P} příspěvků od {F} {kdo} jsme vybrali ty, které měly mnohonásobně víc zhlédnutí, než je u jejich profilu obvyklé, a hledali, co mají společného. Číslo u každého říká, kolikrát.', f'From {P} posts by {F} {kdo} we picked the ones that got many times more views than their profile usually does, and looked for what they share. The number shows how many times.')}</p>
{co}
<h2>{t('Co zhlédnutí zvedá a co ubírá', 'What raises views and what lowers them')}</h2>
<p>{t('Popisek prozradí, o čem příspěvek je. Porovnali jsme proto příspěvky s daným tématem s ostatními příspěvky stejných profilů.', 'A caption gives away what a post is about. So we compared posts on each topic with the other posts of the same profiles.')}</p>
{graf(g, l)}
<h2>{t('Videa, která natočíte tento týden', 'Videos you can film this week')}</h2>
{reely(videa[i], cs)}
<h2>{t('Popisky ke zkopírování', 'Captions to copy')}</h2>
{copylist(popisky[i], l)}
<p>{t('Hashtagy dejte nejvýš pět:', 'Use five hashtags at most:')} {tagy[i]}</p>
<h2>{t('Jaká čísla jsou běžná', 'What numbers are normal')}</h2>
{tiles([(num(round(b['med'], -2), l), t('zhlédnutí má obvyklý příspěvek z tohoto oboru', 'views for the usual post in this industry')), (pct(b['zapoj'], l, 1, False), t('lidí dá lajk, komentář, uložení nebo sdílení', 'of viewers like, comment, save or share')), (pct(100 * b['trhak'], l, 0, False), t('příspěvků má aspoň pětkrát víc zhlédnutí než obvykle', 'of posts get at least five times the usual views'))])}
<p>{t(f'Jde o aktivní profily {ci} na TikToku, většinou z USA. V Česku čekejte zhlédnutí méně, poměry mezi typy příspěvků ale platí podobně. Svoje zapojení si spočítáte v <a href="/engagement-rate/">kalkulačce</a>.', f'These are active {ci} profiles on TikTok, mostly in the US. Compare your own numbers with the <a href="/en/engagement-rate-calculator/">engagement rate calculator</a>.')}</p>
<h2>{t('Co patří do placené reklamy', 'What belongs in a paid ad')}</h2>
{reklama[i]}
<p class="src">{t('Zdroj: vlastní rozbor veřejné databáze TikTok-10M, ' + ('profily, které mají ve většině příspěvků hashtagy oboru' if pr else 'firemní profily') + ', aspoň osm příspěvků. Ukázky patří svým autorům, odkazujeme na originály.', 'Source: our own analysis of the public TikTok-10M database, ' + ('profiles that use industry hashtags in most of their posts' if pr else 'business profiles') + ', at least eight posts each. The examples belong to their authors and we link to the originals.')}</p>'''
        page(slug[i], title[i], desc[i], h1[i], lead[i], body, faq[i], videos=list(ukazky), kind='obordata', label=label[i], updated=U, published=U, lang=l, alt='en/' + slug[1] if cs else slug[0], short=short[i], rel=list(rel[i]))
