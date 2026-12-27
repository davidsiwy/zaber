"""Studie: kdy začít se sezónními příspěvky. Čísla v data/svatky.json počítá vyzkum/seo/svatky_fe.py."""
from kusy import data, num, pct
from pages import page, ul, ol

U, PUB = '2026-12-26', '2026-12-23'
S = data('svatky')['radky']
JM = {'vanoce': ('Vánoce', 'Christmas'), 'halloween': ('Halloween', 'Halloween'), 'valentyn': ('Valentýn', "Valentine's Day"), 'velikonoce': ('Velikonoce', 'Easter'), 'dentmatek': ('Den matek', "Mother's Day"), 'novyrok': ('Nový rok', 'New Year')}
SL = (['8 až 12 týdnů předem', '6 až 8 týdnů', '4 až 6 týdnů', '4. týden', '3. týden', '2. týden', 'poslední týden', 'v ten den', 'týden poté'],
      ['8 to 12 weeks before', '6 to 8 weeks', '4 to 6 weeks', 'week 4', 'week 3', 'week 2', 'the last week', 'on the day', 'the week after'])


def mrizka(ks, l):
    """Svátek × kolik týdnů předem. Barva jen tam, kde je rozdíl větší než odchylka."""
    cs = l == 'cs'; i = 0 if cs else 1
    def cell(v):
        if not v: return f'<td class="no"><span>{"málo dat" if cs else "too little data"}</span></td>'
        p, ci, _ = v; a = min(1, abs(p) / 60) if abs(p) > ci else 0
        col = f'rgba(19,122,96,{.16 + .7 * a:.2f})' if p > 0 else f'rgba(214,120,72,{.16 + 1.3 * min(.5, abs(p) / 40):.2f})'
        return f'<td style="background:{col if a else "#f1f3f1"}">{pct(p, l)}</td>'   # tmavé písmo má i na nejtmavší zelené kontrast přes 4,5
    hd = ''.join(f'<th scope="col">{x}</th>' for x in SL[i])
    # na mobilu se tabulka otočí: řádek = týden, sloupec = svátek
    r1 = ''.join(f'<tr><th scope="row">{JM[k][i]}</th>{"".join(cell(v) for v in S[k])}</tr>' for k in ks)
    r2 = ''.join(f'<tr><th scope="row">{SL[i][n]}</th>{"".join(cell(S[k][n]) for k in ks)}</tr>' for n in range(9))
    return (f'<div class="heat sv"><table class="hm pc"><thead><tr><td></td>{hd}</tr></thead><tbody>{r1}</tbody></table>'
            f'<table class="hm mo"><thead><tr><td></td>{"".join(f"<th scope=col>{JM[k][i]}</th>" for k in ks)}</tr></thead><tbody>{r2}</tbody></table></div>')


KS = ['vanoce', 'halloween', 'valentyn', 'dentmatek', 'novyrok']   # Velikonoce chybí schválně: 19. a 20. 4. 2025 vypadl sběr dat a dřívější roky mají málo příspěvků
page('kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky',
     'Kdy začít s příspěvky na Vánoce a Valentýna: data | Reklo',
     'Změřili jsme 98 tisíc příspěvků ke svátkům. Vánoční mají nejvíc zhlédnutí v říjnu a listopadu, valentýnské šest týdnů předem. V poslední chvíli zapadnou.',
     'Kdy začít s příspěvky na Vánoce, Valentýna a další svátky',
     'Většina firem začne vánoční příspěvky přidávat v prosinci, tedy ve chvíli, kdy je přidávají všichni. Změřili jsme 98 tisíc příspěvků ke svátkům od Valentýna po Vánoce a nejvíc lidí vidělo ty, které vyšly o měsíc až dva dřív.',
     f'''<h2>O kolik víc zhlédnutí mají, když přijdou včas</h2>
<p>Každé políčko porovnává příspěvky k danému svátku s tím, co stejné profily dostávají běžně. Barevná jsou jen políčka, kde je rozdíl větší než odchylka měření.</p>
{mrizka(KS, 'cs')}
<p class="src">TikTok, příspěvky s názvem svátku v popisku, USA, 2022 až 2025. Očištěno o profil, den zveřejnění a stáří příspěvku při měření.</p>
<h2>Vánoce začínají v říjnu</h2>
<p>Vánoční příspěvek z října má o 66 procent víc zhlédnutí než běžný příspěvek stejného profilu. V první polovině listopadu je to ještě 49 procent. Čtyři týdny před svátky výhoda zmizí a v posledním týdnu se z ní stane ztráta 17 procent. Vyšlo to tak v každém ze tří roků, které v datech máme.</p>
<p>Nejspíš za to může tlačenice. V posledním týdnu před Vánoci vyšlo v našich datech třináctkrát víc vánočních příspěvků týdně než v říjnu. Diváků třináctkrát víc určitě není.</p>
<h2>Halloween a Valentýn se chovají stejně</h2>
<p>Halloweenu se daří od poloviny srpna do začátku října. U Valentýna je nejlepší doba šest až osm týdnů předem, tedy hned po Vánocích, a slušná do poloviny ledna. V samotný den valentýnské příspěvky ztrácejí pětinu.</p>
<h2>Velikonoce a Den matek jsou jiné</h2>
<p>U Dne matek na načasování skoro nezáleží, dokud je příspěvek venku včas. Teprve v samotný den a v týdnu po něm zhlédnutí asi o desetinu klesnou. U Velikonoc data žádnou lepší dobu neukazují, proto v tabulce nejsou. Řiďte se tím, kdy lidé nakupují.</p>
<p>Co k nim natočit, najdete v nápadech na <a href="/velikonoce-na-instagramu/">Velikonoce</a> a na <a href="/den-matek-na-instagramu/">Den matek</a>.</p>
<p>Novoroční příspěvky ztrácejí v prvním lednovém týdnu asi 15 procent. U Black Friday se nám nepodařilo najít dobu, kdy by příspěvky vycházely nad průměrem, v posledním týdnu jsou naopak o 13 procent pod ním.</p>
<h2>Kdy začít v roce 2027</h2>
<div class="tw"><table><thead><tr><th>Svátek</th><th>Datum</th><th>Běžné příspěvky</th><th>Reklama a prodej</th></tr></thead><tbody>
<tr><th>Valentýn</th><td>neděle 14. února</td><td>od Vánoc do 17. ledna</td><td>od 25. ledna</td></tr>
<tr><th>Velikonoce</th><td>neděle 28. března</td><td>od poloviny března</td><td>od 8. března</td></tr>
<tr><th>Den matek</th><td>neděle 9. května</td><td>kdykoli od konce března</td><td>od 20. dubna</td></tr>
<tr><th>Halloween</th><td>neděle 31. října</td><td>od poloviny srpna do začátku října</td><td>od 11. října</td></tr>
<tr><th>Vánoce</th><td>pátek 24. prosince</td><td>od začátku října do poloviny listopadu</td><td>od poloviny listopadu</td></tr>
</tbody></table></div>
<p>Reklama je jiná než příspěvek. V reklamě zobrazení kupujete, takže jde o to, kdy lidé vybírají dárky, ne kdy je na síti míň příspěvků. Příspěvky pusťte dřív, ať o vás vědí, a reklamu potom, ať nakoupí.</p>
<h2>Co přidat v říjnu, aby to nepůsobilo divně</h2>
{ul(['<b>Přípravu, ne stromeček.</b> Zkouška prvního cukroví, objednávka stovky krabic, vzorky balicího papíru.', '<b>Dotaz, který dostanete vždycky.</b> „Dokdy musím objednat, aby to přišlo?“ Odpovězte letos dřív.', '<b>Dárek pro těžký případ.</b> Pro tátu, který nic nechce. Pro kolegyni, kterou skoro neznáte.', '<b>Výrobu, která trvá.</b> Svíčka, dort, prsten. Lidé pochopí, proč začínáte teď.'])}
<h2>Jak jsme to měřili</h2>
<p>Vyšli jsme z veřejné databáze TikTok-10M a vybrali 98 508 příspěvků, které mají svátek v popisku, od profilů s aspoň deseti příspěvky. Od zhlédnutí jsme odečetli to, co je pro profil obvyklé, kolik zhlédnutí měly v ten den příspěvky obecně a jak starý příspěvek byl při měření. Odchylku počítáme po profilech. Víc o datech je na stránce o tom, <a href="/odkud-mame-cisla/">odkud máme čísla</a>.</p>
<p>Jsou to všichni tvůrci, ne jen firmy. Samotných místních firem je v datech málo, vánočních příspěvků mají 620, a z nich se dá s jistotou říct jen to, že v posledním týdnu ztrácejí podobně jako ostatní. Data také ukazují souvislost, ne příčinu.</p>
<p>Oprava z 26. prosince 2026: dřív jsme tu psali, že nejlepší den na velikonoční příspěvek je sama neděle. Při kontrole se ukázalo, že za tím byl výpadek při sběru dat kolem Velikonoc 2025. Velikonoce jsme proto vyřadili a ostatní čísla přepočítali, změnila se o pár procent.</p>''',
     [('Kdy začít přidávat vánoční příspěvky?', 'V říjnu a v první polovině listopadu. V našich datech mají tehdy vánoční příspěvky zhruba o polovinu až dvě třetiny víc zhlédnutí než běžné, v posledním týdnu před svátky o 17 procent méně.'),
      ('Kdy začít s valentýnskými příspěvky?', 'Hned po Vánocích. Šest až osm týdnů předem mají o více než polovinu víc zhlédnutí než běžné příspěvky, v samotný den o pětinu méně.'),
      ('Kdy spustit vánoční reklamu?', 'V polovině listopadu, kdy lidé začínají dárky vybírat. První videa si vyzkoušejte už v říjnu, zobrazení bývají levnější.'),
      ('Má smysl přát ke svátku v ten den?', 'Zákazníkům ano, je to slušnost. Nové lidi ale takový příspěvek nepřivede. Dejte ho do příběhů.')],
     videos=[], kind='studie', dataset='svatky.csv', label='Kdy začít se svátky', updated=U, published=PUB, alt='en/when-to-start-posting-christmas-content',
     short=['Vánoční příspěvky přidávejte od začátku října do poloviny listopadu, mají o 49 až 66 % víc zhlédnutí.', 'Valentýnské vycházejí nejlíp šest až osm týdnů předem.', 'V posledním týdnu mají příspěvky k Vánocům a Halloweenu méně zhlédnutí než obvykle, v samotný den i ty valentýnské.', 'Reklamu načasujte na dobu, kdy lidé nakupují.'],
     rel=['marketingovy-kalendar-2027', 'kdy-pridavat-prispevky-na-instagram-a-tiktok', 'co-funguje-mistnim-firmam-na-socialnich-sitich'])

page('when-to-start-posting-christmas-content',
     'When to Start Posting Christmas and Holiday Content: Data | Reklo',
     "We measured 98,000 holiday posts. Christmas content gets the most views in October and early November, Valentine's six weeks ahead. Last-minute posts get lost.",
     "When to start posting for Christmas, Halloween and Valentine's Day",
     "Most businesses start posting Christmas content in December, which is when everyone else does too. We measured 98,000 holiday posts, from Valentine's Day to Christmas, and the ones people saw most went out one to two months earlier.",
     f'''<h2>How many more views early posts get</h2>
<p>Each cell compares posts about the holiday with what the same profiles usually get. It is colored only where the difference is larger than the margin of error.</p>
{mrizka(KS, 'en')}
<p class="src">TikTok, posts with the holiday in the caption, US, 2022 to 2025. Adjusted for the profile, the day of posting and the age of the post when measured.</p>
<h2>Christmas starts in October</h2>
<p>A Christmas post from October gets 66 percent more views than a usual post of the same profile. In the first half of November it is still 49 percent. Four weeks before the holiday the advantage is gone, and in the last week it turns into a loss of 17 percent. It came out this way in each of the three years we have in the data.</p>
<p>The crowd is the most likely reason. In the last week before Christmas, our data has thirteen times more Christmas posts per week than in October. There are certainly not thirteen times more people watching.</p>
<h2>Halloween and Valentine's Day behave the same way</h2>
<p>Halloween does well from mid-August to early October. For Valentine's Day the best time is six to eight weeks ahead, right after Christmas, and it stays decent until mid-January. On the day itself, Valentine's posts lose 20 percent.</p>
<h2>Easter and Mother's Day are different</h2>
<p>For Mother's Day the timing hardly matters, as long as the post is out in time. Only on the day itself and in the week after do views drop by about 10 percent. For Easter the data shows no better time, so it is not in the chart. Go by when people buy.</p>
<p>For ideas on what to film, see <a href="/en/easter-marketing-ideas/">Easter</a> and <a href="/en/mothers-day-marketing-ideas/">Mother's Day</a>.</p>
<p>New Year posts lose about 15 percent in the first week of January. For Black Friday we found no time when posts did better than average, and in the last week they are 13 percent below it.</p>
<h2>When to start in 2027</h2>
<div class="tw"><table><thead><tr><th>Holiday</th><th>Date</th><th>Ordinary posts</th><th>Ads and sales</th></tr></thead><tbody>
<tr><th>Valentine's Day</th><td>Sunday, February 14</td><td>from Christmas to January 17</td><td>from January 25</td></tr>
<tr><th>Easter</th><td>Sunday, March 28</td><td>from mid-March</td><td>from March 8</td></tr>
<tr><th>Mother's Day</th><td>Sunday, May 9</td><td>any time from late March</td><td>from April 20</td></tr>
<tr><th>Halloween</th><td>Sunday, October 31</td><td>from mid-August to early October</td><td>from October 11</td></tr>
<tr><th>Christmas</th><td>Saturday, December 25</td><td>from early October to mid-November</td><td>from mid-November</td></tr>
</tbody></table></div>
<p>An ad is not a post. In an ad you buy the views, so what matters is when people choose gifts, not when the feed is empty. Post early so people know about you, and advertise later so they buy.</p>
<h2>What to post in October without looking odd</h2>
{ul(['<b>The preparation, not the tree.</b> A first batch of cookies, an order of a hundred boxes, wrapping paper samples.', '<b>The question you always get.</b> "When do I have to order so it arrives in time?" Answer it earlier this year.', '<b>A gift for someone who is hard to shop for.</b> For the dad who wants nothing. For the coworker you barely know.', '<b>Something that takes time to make.</b> A candle, a cake, a ring. People will see why you start now.'])}
<h2>How we measured it</h2>
<p>We used the public TikTok-10M database and picked 98,508 posts with a holiday in the caption, from profiles with at least ten posts. From the views we removed what is usual for the profile, how many views posts got on that day in general and how old the post was when measured. The margin is calculated by profile. There is more on the page about <a href="/en/where-our-numbers-come-from/">where our numbers come from</a>.</p>
<p>These are all creators, not just businesses. There are few local businesses in this set, with 620 Christmas posts, and the only thing they show with certainty is that in the last week they lose views like everyone else. The data also shows a link, not a cause.</p>
<p>Correction, December 26, 2026: this page used to say that Easter Sunday was the best day for an Easter post. A check showed that a gap in the data collection around Easter 2025 was behind it. We took Easter out and recounted the rest, which moved by a few percent.</p>''',
     [('When should I start posting Christmas content?', 'In October and the first half of November. In our data Christmas posts then get 49 to 66 percent more views than usual, and 17 percent fewer in the last week before the holiday.'),
      ("When should I start posting for Valentine's Day?", 'Right after Christmas. Six to eight weeks ahead, posts get over half again as many views as usual. On the day itself they get 20 percent fewer.'),
      ('When should I start holiday ads?', 'In mid-November, when people start choosing gifts. Test your first videos in October, when impressions tend to be cheaper.'),
      ('Should I post a greeting on the day?', 'For your customers, yes, it is good manners. It will not bring new people, so put it in stories.')],
     videos=[], kind='studie', dataset='svatky.csv', label='When to start for holidays', updated=U, published=PUB, lang='en', alt='kdy-zacit-s-vanocnimi-a-valentynskymi-prispevky',
     short=['Post Christmas content from early October to mid-November, when it gets 49 to 66% more views.', "Valentine's posts do best six to eight weeks ahead.", "In the last week and on the day, posts about Christmas, Halloween and Valentine's Day get fewer views than usual.", 'Time your ads for when people buy.'],
     rel=['social-media-calendar-2027', 'best-time-to-post-on-tiktok-and-instagram', 'what-works-for-local-businesses-on-social-media'])
