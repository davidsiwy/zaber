"""Stránka „Jak smazat data“ česky a anglicky: python3 tools/build_smazani.py
Meta ji chce mít v nastavení aplikace (Data deletion instructions URL). Vzhled si bere z ochrany osobních údajů."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CS = """<h1>Jak smazat data z Rekla</h1>
<p class="meta">Všechno zvládnete sami v aplikaci, trvá to pár vteřin.</p>

<h2>Odpojit Instagram a Facebook</h2>
<ol>
<li>Přihlaste se na <a href="https://app.reklo.cz">app.reklo.cz</a> a dole v menu otevřete svůj účet.</li>
<li>V části Instagram klepněte na „Odpojit Instagram“.</li>
</ol>
<p>Přístup k vašemu účtu tím hned smažeme a příspěvky, které teprve čekaly na zveřejnění, se zruší. Příspěvky, které už na Instagramu jsou, tam zůstanou a smažete je přímo na Instagramu.</p>
<p>Od Mety si při propojení ukládáme jen číslo a jméno instagramového účtu, adresu jeho profilové fotky, číslo a název propojené facebookové stránky a přístupový klíč. Heslo k Facebooku ani k Instagramu nikdy nevidíme.</p>
<p>Přístup můžete zrušit i na Facebooku: Nastavení a soukromí, Nastavení, Integrace pro firmy, Reklo, Odebrat.</p>

<h2>Smazat jednotlivé záběry</h2>
<p>V Záběrech vyberte fotky a videa, která už nechcete, a klepněte na „Smazat“. Zmizí hned a natrvalo.</p>

<h2>Smazat celý účet</h2>
<ol>
<li>V aplikaci otevřete svůj účet a sjeďte dolů na „Smazat účet“.</li>
<li>Napište SMAZAT a potvrďte.</li>
</ol>
<p>Hned se smažou všechny záběry, hotová videa, zadání, hodnocení, údaje z vašeho webu, odkazy na schválení i propojení s Instagramem a zruší se předplatné. Vrátit to nejde, takže si hotová videa napřed stáhněte. Zůstanou jen faktury, které musíme podle zákona uchovávat 10 let.</p>

<h2>Nemůžete se přihlásit?</h2>
<p>Napište na <a href="mailto:info@reklo.cz?subject=Smaz%C3%A1n%C3%AD%20dat">info@reklo.cz</a> z e-mailu, na který je účet vedený. Účet i data smažeme do 30 dní a potvrdíme vám to.</p>
<p>Co o vás zpracováváme a proč, najdete v <a href="/ochrana-udaju.html">ochraně osobních údajů</a>.</p>
"""
EN = """<h1>How to delete your data from Reklo</h1>
<p class="lead">You can do everything yourself in the app. It takes a few seconds.</p>

<h2>Disconnect Instagram and Facebook</h2>
<ol>
<li>Sign in at <a href="https://app.reklo.cz">app.reklo.cz</a> and open your account at the bottom of the menu.</li>
<li>In the Instagram section click "Disconnect Instagram".</li>
</ol>
<p>This deletes our access to your account at once and cancels posts that were still waiting to be published. Posts already on Instagram stay there and you can delete them on Instagram.</p>
<p>When you connect, we store only these data from Meta: the ID and username of the Instagram account, the address of its profile picture, the ID and name of the linked Facebook Page, and an access token. We never see your Facebook or Instagram password.</p>
<p>You can also remove the access on Facebook: Settings and privacy, Settings, Business integrations, Reklo, Remove.</p>

<h2>Delete single clips and photos</h2>
<p>Open Footage, select what you no longer want and click "Delete". It is gone at once and for good.</p>

<h2>Delete the whole account</h2>
<ol>
<li>Open your account in the app and scroll down to "Delete account".</li>
<li>Type DELETE and confirm.</li>
</ol>
<p>All footage, finished videos, briefs, scores, data from your website, approval links and the connection to Instagram are deleted at once, and your subscription is cancelled. This cannot be undone, so download your finished videos first. Only invoices stay, because the law requires us to keep them for 10 years.</p>

<h2>Cannot sign in?</h2>
<p>Write to <a href="mailto:info@reklo.cz?subject=Data%20deletion">info@reklo.cz</a> from the e-mail address of the account. We delete the account and its data within 30 days and confirm it to you.</p>
<p>What we process and why is described in the <a href="/en/privacy.html">privacy policy</a>.</p>
"""

def make(src, out, title, desc, body, home):
    s = open(os.path.join(ROOT, src)).read()
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>\n<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'(<main><div class="in">).*?(</div></main>)', lambda m: m.group(1) + '\n' + body + '\n' + m.group(2), s, count=1, flags=re.S)
    s = s.replace('href="media/', 'href="/media/').replace('class="logo" href="./"', f'class="logo" href="{home}"').replace('class="back" href="./"', f'class="back" href="{home}"')
    d = os.path.join(ROOT, out); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(s); print(out)

make('ochrana-udaju.html', 'smazani-udaju', 'Jak smazat data | Reklo', 'Jak v Reklu odpojit Instagram, smazat záběry nebo celý účet.', CS, '/')
make('en/privacy.html', 'en/delete-data', 'How to delete your data | Reklo', 'How to disconnect Instagram, delete footage or your whole Reklo account.', EN, '/en/')
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import csp
print('CSP:', len(csp.run()), 'stránek upraveno')
