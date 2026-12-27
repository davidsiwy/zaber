"""Studie: co funguje místním firmám. Čísla v data/temata.json počítá vyzkum/seo (pevné efekty profilu a týdne, chyba po profilech)."""
from kusy import data, bars2, tiles, num, pct
from obor_sablona import OBORY
from obory_nazvy import OB
from pages import page, ul, ol
from temata import N

U, PUB = '2026-12-26', '2026-12-23'
T = data('temata'); V = T['vse']; F, P = T['firms'], T['posts']
r0 = lambda k: str(round(abs(V[k][2])))   # číslo do věty, bez znaménka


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


# Průkazné i po opravě na 36 zkoušených témat (Benjamini a Hochberg, 5 %). Ostatní rozdíly mohla způsobit náhoda.
JISTE = ['zvuk', 'odpoved', 'vlastni_zvuk', 'chyba', 'tip', 'humor', 'chvala', 'svatky', 'novinka', 'dekujeme', 'reakce', 'zakulisi']
NIC = ['navod', 'adresa', 'mesto', 'otazka', 'cena', 'objednat', 'sleva', 'lide', 'promena', 'soutez']
PC, FC, PE, FE = f'{round(P / 1000)}', num(F, 'cs'), f'{round(P / 1000)}', num(F, 'en')

page('co-funguje-mistnim-firmam-na-socialnich-sitich',
     f'Co funguje místním firmám na sítích: {PC} tisíc příspěvků | Reklo',
     f'Porovnali jsme {PC} tisíc příspěvků od {FC} restaurací, salonů, dílen a obchodů. Co zhlédnutí přidává, co ubírá a u kterých rad se rozdíl neprokázal.',
     'Co na sítích funguje místním firmám',
     f'Většina rad k Instagramu a TikToku vychází z velkých značek a influencerů. My jsme vzali {PC} tisíc příspěvků od {FC} místních firem, od restaurací po autoservisy, a podívali se, čím se liší ty, které lidé opravdu viděli.',
     f'''<h2>Co zhlédnutí přidává a co ubírá</h2>
<p>Každý příspěvek jsme porovnali jen s ostatními příspěvky téže firmy. Výsledek proto neříká, že velká restaurace má víc diváků než malá, ale o kolik víc nebo míň lidí vidí příspěvek, který se týká daného tématu.</p>
{bars2(radky(JISTE, 'cs'), 'cs', f'{num(P, "cs")} příspěvků od {num(F, "cs")} místních firem na TikToku v USA. Zkoušeli jsme 36 témat a ukazujeme jen ta, u kterých rozdíl nejspíš není náhoda.', 0)}
<h2>Pět věcí, které z toho plynou</h2>
{ol([f'<b>Nechte znít vlastní zvuk.</b> Hlas, pánev, vrtačka nebo ruch provozu mají proti písničce z knihovny o {r0("vlastni_zvuk")} procent víc zhlédnutí. Ze všeho, co jsme měřili, je tohle nejjistější a nic to nestojí. Ještě víc přidávají videa, která jsou přímo o zvuku práce a v popisku mají ASMR nebo „satisfying“, třetině firem ale vyšla hůř než obvykle.',
     f'<b>Odpovídejte videem.</b> Kdo natočí odpověď na komentář nebo dotaz, má o {r0("odpoved")} procent víc zhlédnutí. Téma vám přitom vymyslel zákazník.',
     f'<b>Raďte a varujte.</b> „Tohle s kávovarem nikdy nedělejte“ nebo jedna konkrétní rada přidávají kolem {r0("tip")} procent. Chvála vlastního zboží slovy „nejlepší“ a „úžasné“ naopak {r0("chvala")} procent ubírá.',
     '<b>Klidně napište, kde jste.</b> Adresa, otevírací doba ani jméno města zhlédnutí průkazně nemění. Kdo vás má najít, tak bude vědět, kam jít, a nic vás to nestojí.',
     f'<b>Nic nechtějte a nic neoznamujte.</b> „Sledujte nás, označte kamaráda, napište do komentářů“ stojí v průměru {r0("reakce")} procent zhlédnutí. Děkovné příspěvky, výročí a „právě dorazilo“ {r0("dekujeme")} procent. Zajímají vás, ne lidi, kteří vás ještě neznají.'])}
<h2>Rady, které podle dat nic nemění</h2>
<p>Tohle se malým firmám doporučuje nejčastěji. U místních firem se ale rozdíl prokázat nedá: odchylka je stejně velká jako rozdíl sám, nebo větší.</p>
{nejiste(NIC, 'cs')}
<p>Neznamená to, že je dělat nemáte. Jen od nich nečekejte víc zhlédnutí. Proměna před a po se hodí do reklamy, sleva může zaplnit prázdné úterý a pozvánka patří do příběhů.</p>
<h2>Podle oborů</h2>
<p>U každého oboru máme zvláštní stránku s videi, která se rozjela, s nápady k natočení a s popisky. Tady je z každého to nejsilnější, co obstojí v jeho vlastních datech.</p>
{podle_oboru('cs')}
<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné databáze TikTok-10M: příspěvky z let 2022 až 2025, u kterých autor označil místo v USA. Vybrali jsme profily, které patří jedné firmě a mají aspoň deset příspěvků, a vyřadili placené reklamy. Téma poznáme podle popisku, zvuk podle toho, jestli je původní, nebo z knihovny.</p>
<p>Od zhlédnutí jsme odečetli to, co je pro firmu obvyklé, týden zveřejnění a to, jak starý příspěvek byl při měření. Odchylku počítáme po firmách, takže výsledek nemůže vytáhnout jeden pilný profil. Zkusili jsme to i jen na větších profilech a vyšlo to stejným směrem.</p>
<p>Data ukazují souvislost, ne příčinu. Jsou z TikToku a chybí v nich příspěvky s méně než 22 lajky. Mezi vybranými profily je zhruba každý desátý, který firmou není, třeba fanoušek nebo častý host. Instagram takovou veřejnou databázi nemá, Reels se ale také ukazují hlavně lidem, kteří vás nesledují, takže čekáme podobný obraz. Víc je na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>.</p>''',
     [('Co má malá firma přidávat na Instagram?', 'Odpovědi na dotazy zákazníků, práci zblízka s jejím vlastním zvukem, rady a varování před chybami. Tyhle čtyři věci mají u místních firem prokazatelně víc zhlédnutí než ostatní příspěvky.'),
      ('Mám dávat pod video hudbu?', f'Raději nechte vlastní zvuk. Příspěvky s písničkou z knihovny mají u místních firem méně zhlédnutí, rozdíl je {r0("vlastni_zvuk")} procent. Tichá hudba pod hlasem podle naší zkušenosti nevadí, změřené to ale nemáme.'),
      ('Fungují soutěže?', 'U místních firem se to prokázat nedá, příspěvků je málo a výsledky se hodně liší. Na 4,5 milionu příspěvků všech tvůrců ale soutěže zhlédnutí ubírají, asi o 14 procent.'),
      ('Platí to i v Česku?', 'Nevíme jistě. České firmy v databázi skoro nejsou. Berte to jako dobrý výchozí bod a za dva měsíce si to ověřte na vlastním profilu.')],
     videos=[], kind='studie', dataset='co-funguje-mistnim-firmam.csv', label='Co funguje místním firmám', updated=U, published=PUB, alt='en/what-works-for-local-businesses-on-social-media',
     short=[f'Vlastní zvuk místo písničky z knihovny přidává {r0("vlastni_zvuk")} % zhlédnutí, odpověď na komentář {r0("odpoved")} %.', f'Tip a varování před chybou přidávají kolem {r0("tip")} %, vtip {r0("humor")} %.', f'„Sledujte nás“ a „označte kamaráda“ ubírají {r0("reakce")} %, poděkování a novinky {r0("dekujeme")} %.', 'Sleva, otázka v popisku, proměna před a po ani představení týmu zhlédnutí průkazně nemění.'],
     rel=['co-zvysuje-dosah-na-instagramu-a-tiktoku', 'napady-na-prispevky-na-instagram', 'jak-natocit-reels'])

page('what-works-for-local-businesses-on-social-media',
     f'What Works for Local Businesses on Social Media: {PE}K Posts | Reklo',
     f'We compared {PE},000 posts by {FE} restaurants, salons, repair shops and stores. What adds views, what costs them and which popular tips make no clear difference.',
     'What works for local businesses on social media',
     f'Most advice about Instagram and TikTok comes from big brands and influencers. We took {PE},000 posts by {FE} local businesses, from restaurants to repair shops, and looked at how the ones people really saw differ from the rest.',
     f'''<h2>What adds views and what costs them</h2>
<p>Each post was compared only with other posts of the same business. So the result does not say that a big restaurant has a bigger audience than a small one. It says how many more or fewer people see a post about the topic.</p>
{bars2(radky(JISTE, 'en'), 'en', f'{num(P, "en")} TikTok posts by {num(F, "en")} local businesses in the US. We tested 36 topics and show only those where the difference cannot be put down to luck.', 0)}
<h2>Five things to take from it</h2>
{ol([f'<b>Keep your own sound.</b> A voice, a pan, a drill or the noise of the place gets {r0("vlastni_zvuk")} percent more views than a song from the library. Of everything we measured, this is the most certain, and it costs nothing. Videos that are about the sound of the work itself, with ASMR or "satisfying" in the caption, add even more, but for a third of the businesses they came out worse than usual.',
     f'<b>Answer with a video.</b> Filming a reply to a comment or a question brings {r0("odpoved")} percent more views. And a customer came up with the topic for you.',
     f'<b>Advise and warn.</b> "Never do this to your espresso machine" or one specific tip adds around {r0("tip")} percent. Praising your own goods as "the best" and "amazing" takes {r0("chvala")} percent away.',
     '<b>Feel free to say where you are.</b> The address, opening hours and the name of your city make no clear difference to views. If you want people to come in, tell them where to go. It costs you nothing.',
     f'<b>Ask for nothing and announce nothing.</b> "Follow us, tag a friend, comment below" costs {r0("reakce")} percent of views on average. Thank-you posts, anniversaries and "just arrived" cost {r0("dekujeme")} percent. They interest you, not the people who do not know you yet.'])}
<h2>Tips that make no clear difference in the data</h2>
<p>This is what small businesses get told most often. For local businesses, the difference cannot be proven: the margin is as large as the difference itself, or larger.</p>
{nejiste(NIC, 'en')}
<p>That does not mean you should stop doing it. Just do not expect more views from it. Before and after can work in ads for repairs and renovations, a discount can fill an empty Tuesday and an invitation belongs in stories.</p>
<h2>By industry</h2>
<p>Each industry has its own page with the videos that took off, ideas to film and captions. Here is the strongest finding from each that holds in its own data.</p>
{podle_oboru('en')}
<h2>How we measured it</h2>
<p>We used the public TikTok-10M database: posts from 2022 to 2025 whose authors tagged a place in the US. We picked profiles that belong to one business and have at least ten posts, and dropped paid ads. The topic is recognized from the caption, the sound by whether it is original or from the library.</p>
<p>From the views we removed what is usual for the business, the effect of the week the post went out and how old it was when measured. The margin is calculated by business, so one hardworking profile cannot drive the result. We also tried it on larger profiles only, and it pointed the same way.</p>
<p>The data shows a link, not a cause. It comes from TikTok, and posts with fewer than 22 likes are missing. About one in ten of the profiles we picked is not a business, but a fan or a regular, for example. There is no public database like this for Instagram. Reels are also shown mostly to people who do not follow you, so we expect a similar picture. There is more on the page about <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>.</p>''',
     [('What should a small business post on social media?', "Answers to customers' questions, close-up work with its own sound, advice and warnings about mistakes. For local businesses, these four get clearly more views than other posts."),
      ('Should I put music under my videos?', f'It’s better to keep your own sound. For local businesses, original sound gets {r0("vlastni_zvuk")} percent more views than a song from the library. In our experience quiet music under a voice does no harm, though we have not measured it.'),
      ('Do giveaways work for local businesses?', 'It cannot be proven for local businesses, because there are few such posts and the results vary a lot. Across 4.5 million posts by all creators, giveaways lose about 14 percent of views.'),
      ('Does it apply outside the US?', 'We do not know for sure. The database only holds posts from the US. Treat it as a good starting point and check it on your own profile after two months.')],
     videos=[], kind='studie', dataset='co-funguje-mistnim-firmam.csv', label='What works for local businesses', updated=U, published=PUB, lang='en', alt='co-funguje-mistnim-firmam-na-socialnich-sitich',
     short=[f'Your own sound instead of a library song adds {r0("vlastni_zvuk")}% more views, a reply to a comment {r0("odpoved")}%.', f'A tip or a warning about a mistake adds around {r0("tip")}%, a joke {r0("humor")}%.', f'"Follow us" and "tag a friend" cost {r0("reakce")}%, thank-you posts and announcements {r0("dekujeme")}%.', 'A discount, a question in the caption, a before and after and a team introduction make no clear difference.'],
     rel=['what-gets-more-views-on-tiktok-and-instagram', 'instagram-post-ideas-for-business', 'how-to-make-reels-for-business'])
