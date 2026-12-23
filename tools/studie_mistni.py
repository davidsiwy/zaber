"""Studie: co funguje místním firmám. Čísla v data/temata.json počítá vyzkum/seo (pevné efekty profilu a týdne, chyba po profilech)."""
from kusy import data, bars2, tiles, num, pct
from obor_sablona import OBORY
from obory_nazvy import OB
from pages import page, ul, ol
from temata import N

U = '2026-12-23'
T = data('temata'); V = T['vse']; F, P = T['firms'], T['posts']


def radky(ks, l):
    cs = l == 'cs'
    return [(N[k][0 if cs else 1], V[k][2], f"{num(V[k][0], l)} {'příspěvků' if cs else 'posts'}") for k in ks]


def nejiste(ks, l):
    cs = l == 'cs'
    h = ('Co lidé radí', 'Rozdíl', 'Odchylka') if cs else ('Common advice', 'Difference', 'Margin')
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join(f'<tr><th>{N[k][0 if cs else 1]}</th><td>{pct(V[k][2], l)}</td><td>± {pct(V[k][3], l, 0, False)}</td></tr>' for k in ks) + '</tbody></table></div>'


def podle_oboru(l):
    """Pro každý obor nejsilnější vlastní výsledek nahoru a dolů, s odkazem na jeho stránku."""
    cs = l == 'cs'; i = 0 if cs else 1; out = ''
    for g in OB:
        if g not in OBORY: continue
        r = [x for x in T['obory'][g] if x[1]]; a = [x for x in r if x[2] > 0]; b = [x for x in r if x[2] < 0]
        bunka = lambda x: f'{N[x[0]][i]} <b>{pct(x[2], l)}</b>' if x else ('málo dat' if cs else 'too little data')
        out += f'<tr><th><a href="/{OBORY[g][i] if cs else "en/" + OBORY[g][i]}/">{OB[g][i]}</a></th><td>{bunka(a[0] if a else None)}</td><td>{bunka(b[-1] if b else None)}</td></tr>'
    h = ('Obor', 'Nejvíc přidává', 'Nejvíc ubírá') if cs else ('Industry', 'Adds the most', 'Costs the most')
    return '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + f'</tr></thead><tbody>{out}</tbody></table></div>'


JISTE = ['zvuk', 'odpoved', 'tip', 'chyba', 'navsteva', 'humor', 'trend', 'svatky', 'dekujeme', 'reakce', 'zakulisi']
NIC = ['otazka', 'mesto', 'cena', 'objednat', 'lide', 'chvala', 'sleva', 'promena', 'pozvanka', 'soutez']

page('co-funguje-mistnim-firmam-na-socialnich-sitich',
     'Co funguje místním firmám na sítích: 115 tisíc příspěvků | Reklo',
     'Porovnali jsme 115 tisíc příspěvků od 5 545 restaurací, salonů, dílen a obchodů. Co zhlédnutí přidává, co ubírá a které rady nemají žádný vliv.',
     'Co na sítích funguje místním firmám',
     'Většina rad k Instagramu a TikToku vychází z velkých značek a influencerů. My jsme vzali 115 tisíc příspěvků od 5 545 místních firem, od restaurací po autoservisy, a podívali se, čím se liší ty, které lidé opravdu viděli.',
     f'''<h2>Co zhlédnutí přidává a co ubírá</h2>
<p>Každý příspěvek jsme porovnali jen s ostatními příspěvky téže firmy. Výsledek proto neříká, že velká restaurace má víc diváků než malá, ale o kolik víc lidí vidí váš příspěvek, když je o tomhle.</p>
{bars2(radky(JISTE, 'cs'), 'cs', f'{num(P, "cs")} příspěvků od {num(F, "cs")} místních firem na TikToku. Ukazujeme témata, u kterých je rozdíl průkazný.', 0)}
<h2>Pět věcí, které z toho plynou</h2>
{ol(['<b>Nechte slyšet práci.</b> Nůžky, pánev, vrtačka, zalamovaná čokoláda. Videa postavená na zvuku bez hudby mají v průměru o polovinu víc zhlédnutí. Odchylka je tady velká, někomu vyjdou o čtvrtinu, jinému o tři čtvrtiny líp, ale směr je jasný.',
     '<b>Odpovídejte videem.</b> Kdo natočí odpověď na komentář nebo dotaz, má téměř o čtvrtinu víc zhlédnutí. Téma vám přitom vymyslel zákazník.',
     '<b>Raďte a varujte.</b> „Tohle s kávovarem nikdy nedělejte“ přidává víc než pochvala vlastního zboží. Lidé si chtějí odnést něco, co jim ušetří chybu.',
     '<b>Napište, kde jste.</b> Adresa a otevírací doba zhlédnutí neubírají, u místních firem naopak pár procent přidávají. Kdo vás má najít, musí vědět, kam jít.',
     '<b>Nic nechtějte.</b> „Sledujte nás, označte kamaráda, napište do komentářů“ stojí v průměru šestinu zhlédnutí. Děkovné příspěvky a výročí desetinu. Zajímají vás, ne lidi, kteří vás ještě neznají.'])}
<h2>Rady, které podle dat nic nemění</h2>
<p>Tohle se malým firmám doporučuje nejčastěji. U místních firem se ale rozdíl prokázat nedá: odchylka je stejně velká jako rozdíl sám, nebo větší.</p>
{nejiste(NIC, 'cs')}
<p>Neznamená to, že je dělat nemáte. Jen od nich nečekejte víc zhlédnutí. Proměna před a po dobře prodává v reklamě, sleva zaplní prázdné úterý a pozvánka patří do příběhů.</p>
<h2>Podle oborů</h2>
<p>U každého oboru máme zvláštní stránku s videi, která se rozjela, s nápady k natočení a s popisky. Tady je z každého to nejsilnější.</p>
{podle_oboru('cs')}
<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné databáze TikTok-10M: příspěvky s označeným místem, převážně z USA, z let 2022 až 2025. Vybrali jsme profily, které patří jedné firmě a mají aspoň osm příspěvků, a vyřadili placené reklamy. Téma poznáme podle popisku.</p>
<p>Od zhlédnutí jsme odečetli to, co je pro firmu obvyklé, i to, ve kterém týdnu příspěvek vyšel, protože starší příspěvky měly víc času zhlédnutí nasbírat. Odchylku počítáme po firmách, takže výsledek nemůže vytáhnout jeden pilný profil. U jednotlivých oborů přihlížíme i k ostatním, aby malý vzorek nevypadal jistěji, než je.</p>
<p>Data ukazují souvislost, ne příčinu, a jsou z TikToku. Instagram takovou veřejnou databázi nemá. Reels se ale také ukazují hlavně lidem, kteří vás nesledují, takže čekáme podobný obraz.</p>''',
     [('Co má malá firma přidávat na Instagram?', 'Odpovědi na dotazy zákazníků, práci zblízka s jejím vlastním zvukem, rady a varování před chybami. Tyhle čtyři věci mají u místních firem prokazatelně víc zhlédnutí než ostatní příspěvky.'),
      ('Fungují soutěže?', 'U místních firem se to prokázat nedá, příspěvků je málo a výsledky se hodně liší. Na 4,5 milionu příspěvků všech tvůrců ale soutěže zhlédnutí ubírají, asi o sedminu.'),
      ('Má místní firma používat hashtagy jako #viral?', 'Klidně, ale nic od nich nečekejte. Příspěvky s nimi mají asi o šest procent víc zhlédnutí. Důležitější je napsat město a obor.'),
      ('Platí to i v Česku?', 'Data jsou hlavně z USA, kde je publikum větší. Absolutní čísla proto nesrovnávejte. Poměry mezi typy příspěvků ale stojí na tom, co lidi zajímá, a to se mezi zeměmi tolik neliší. Ověřte si je na vlastním profilu za měsíc.')],
     videos=[], kind='studie', dataset='co-funguje-mistnim-firmam.csv', label='Co funguje místním firmám', updated=U, published=U, alt='en/what-works-for-local-businesses-on-social-media',
     short=['Zvuk práce bez hudby přidává u místních firem v průměru polovinu zhlédnutí, odpověď na komentář čtvrtinu.', 'Tipy, varování před chybou a vtip přidávají kolem desetiny.', '„Sledujte nás“ a „označte kamaráda“ ubírají šestinu.', 'Sleva, otázka v popisku, proměna před a po ani představení týmu zhlédnutí průkazně nemění.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'napady-na-prispevky-na-instagram', 'jak-natocit-reels'])

page('what-works-for-local-businesses-on-social-media',
     'What Works for Local Businesses on Social Media: 115K Posts | Reklo',
     'We compared 115,000 posts by 5,545 restaurants, salons, repair shops and stores. What adds views, what costs them and which popular tips change nothing.',
     'What works for local businesses on social media',
     'Most advice about Instagram and TikTok comes from big brands and influencers. We took 115,000 posts by 5,545 local businesses, from restaurants to repair shops, and looked at how the ones people really saw differ from the rest.',
     f'''<h2>What adds views and what costs them</h2>
<p>Each post was compared only with other posts of the same business. So the result does not say that a big restaurant has a bigger audience than a small one. It says how many more people see your post when it is about this.</p>
{bars2(radky(JISTE, 'en'), 'en', f'{num(P, "en")} posts by {num(F, "en")} local businesses on TikTok. We show topics where the difference is statistically clear.', 0)}
<h2>Five things to take from it</h2>
{ol(['<b>Let people hear the work.</b> Scissors, a pan, a drill, chocolate snapping. Videos built on sound without music get about half again as many views on average. The margin is wide here, some get a quarter more and some three quarters, but the direction is clear.',
     '<b>Answer with a video.</b> Filming a reply to a comment or a question brings almost a quarter more views. And a customer came up with the topic for you.',
     '<b>Advise and warn.</b> "Never do this to your espresso machine" adds more than praising your own goods. People want to take away something that saves them a mistake.',
     '<b>Say where you are.</b> The address and opening hours do not cost views. For local businesses they even add a few percent. Whoever should find you needs to know where to go.',
     '<b>Ask for nothing.</b> "Follow us, tag a friend, comment below" costs about a sixth of views on average. Thank-you posts and anniversaries cost a tenth. They interest you, not the people who do not know you yet.'])}
<h2>Tips that change nothing, according to the data</h2>
<p>This is what small businesses get told most often. For local businesses, the difference cannot be proven: the margin is as large as the difference itself, or larger.</p>
{nejiste(NIC, 'en')}
<p>That does not mean you should stop doing it. Just do not expect more views from it. Before and after sells well in ads, a discount fills an empty Tuesday and an invitation belongs in stories.</p>
<h2>By industry</h2>
<p>Each industry has its own page with the videos that took off, ideas to film and captions. Here is the strongest finding from each.</p>
{podle_oboru('en')}
<h2>How we measured it</h2>
<p>We used the public TikTok-10M database: posts with a tagged place, mostly from the US, from 2022 to 2025. We picked profiles that belong to one business and have at least eight posts, and dropped paid ads. The topic is recognized from the caption.</p>
<p>From the views we removed what is usual for the business and the effect of the week the post went out, because older posts had more time to collect views. The margin is calculated by business, so one hardworking profile cannot drive the result. For single industries we also take the others into account, so a small sample does not look more certain than it is.</p>
<p>The data shows a link, not a cause, and it comes from TikTok. There is no public database like this for Instagram. Reels are also shown mostly to people who do not follow you, so we expect a similar picture.</p>''',
     [('What should a small business post on social media?', "Answers to customers' questions, close-up work with its own sound, advice and warnings about mistakes. For local businesses, these four get clearly more views than other posts."),
      ('Do giveaways work for local businesses?', 'It cannot be proven for local businesses, because there are few such posts and the results vary a lot. Across 4.5 million posts by all creators, giveaways lose about a seventh of views.'),
      ('Should a local business use hashtags like #viral?', 'You can, but expect little. Posts with them get about six percent more views. Naming your city and your trade matters more.'),
      ('Does it apply outside the US?', 'The data comes mostly from the US, where audiences are larger, so do not compare the raw numbers. The ratios between types of posts depend on what interests people, and that differs less between countries. Check them on your own profile after a month.')],
     videos=[], kind='studie', dataset='co-funguje-mistnim-firmam.csv', label='What works for local businesses', updated=U, published=U, lang='en', alt='co-funguje-mistnim-firmam-na-socialnich-sitich',
     short=['For local businesses, the sound of the work without music adds half again as many views on average, a reply to a comment a quarter.', 'Tips, warnings about mistakes and jokes add around a tenth.', '"Follow us" and "tag a friend" cost a sixth.', 'A discount, a question in the caption, before and after or introducing the team make no clear difference.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'instagram-post-ideas-for-business', 'how-to-make-reels-for-business'])
