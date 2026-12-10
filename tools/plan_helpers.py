"""Helpers for the scheduled pages: an industry page and a guide in a few lines each."""
from pages import page, ul, ol, RULES, RULES_EN

VID = {'cs': 'Ukázky', 'en': 'Examples'}


def obor(lang, slug, title, desc, h1, lead, why, shots, promote, faq, videos, publish, label=None, tip=None):
    cs = lang == 'cs'
    body = f'''<h2>{'Co v tomhle oboru prodává' if cs else 'What sells in this business'}</h2>
{''.join(f'<p>{p}</p>' for p in why)}
<h2>{'Co natočit na telefon' if cs else 'What to film on your phone'}</h2>
{ul(shots)}
{f'<p>{tip}</p>' if tip else ''}
<h2>{'Jak má reklama vypadat' if cs else 'What the ad should look like'}</h2>
<p>{'Deset pravidel z kampaní Vista Resortu, Taskeru a Magu za přes 300 milionů korun platí i tady:' if cs else 'Ten rules from the Vista Resort, Tasker and Magu campaigns, more than $13 million of ad spend, apply here too:'}</p>
{RULES if cs else RULES_EN}
<h2>{'Na co reklamu pustit' if cs else 'What to promote'}</h2>
{ul(promote)}
<!--videa-->'''
    return page(slug, title, desc, h1, lead, body, faq, videos=videos, kind='obor', label=label or h1, lang=lang, publish=publish)


def guide(lang, slug, title, desc, h1, lead, body, faq, videos, publish, label=None, kind='navod', rules=True):
    cs = lang == 'cs'
    if rules:
        body += f'''<h2>{'Pravidla z našich kampaní' if cs else 'Rules from our campaigns'}</h2>
{RULES if cs else RULES_EN}'''
    body += '\n<!--videa-->'
    return page(slug, title, desc, h1, lead, body, faq, videos=videos, kind=kind, label=label or h1, lang=lang, publish=publish)
