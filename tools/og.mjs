// Obrázky pro sdílení: 1200 × 630, jeden na stránku. Spouští se ručně po změně nadpisů nebo grafů:
//   python3 -m http.server 8090 (v kořeni webu) a pak: PW=cesta/k/playwright-core node tools/og.mjs [výraz pro adresu, třeba '^de(/|$)']
// Další jazyky: nejdřív web postavit s JAZYKY=de,pl,…, ať jsou jejich stránky na disku i v mapě stránek.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { fileURLToPath } from 'node:url';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), BASE = process.env.BASE || 'http://127.0.0.1:8090', only = process.argv[2] && new RegExp(process.argv[2]);
const { chromium } = await import(process.env.PW || 'playwright-core');
const HASH = path.join(ROOT, 'tools/data/og.json'), known = fs.existsSync(HASH) ? JSON.parse(fs.readFileSync(HASH, 'utf8')) : {};
const sm = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8'); const slugs = [...sm.matchAll(/<loc>https:\/\/reklo\.cz\/([^<]*)<\/loc>/g)].map(m => m[1].replace(/\/$/, ''));
for (const u of Object.keys(JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/data/cekaji.json'), 'utf8')))) if (!slugs.includes(u)) slugs.push(u);   // stránky, které zatím nejsou v mapě webu
const SV = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/data/svatky.json'), 'utf8')).radky.vanoce;
const J = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/data/jazyky.json'), 'utf8')), JS = Object.fromEntries(Object.keys(J).map(l => [l, JSON.parse(fs.readFileSync(path.join(ROOT, `tools/l10n/${l}/stranky.json`), 'utf8'))]));
const jazyk = u => { const l = u.split('/')[0]; return l === 'en' || l in J ? l : 'cs'; };
const HOME = { '': ['Reklamy, které prodávají. A posty na celý měsíc.', 'Stačí adresa webu. První video a karusel zdarma.'], en: ['Ads that sell. And posts for the whole month.', 'Your website is enough. First video and carousel free.'],
  de: ['Anzeigen, die verkaufen. Und Posts für den ganzen Monat.', 'Ihre Website genügt. Erstes Video und Karussell kostenlos.'], pl: ['Reklamy, które sprzedają. I\u00a0posty na cały miesiąc.', 'Wystarczy adres strony. Pierwszy film i karuzela za darmo.'],
  es: ['Anuncios que venden. Y publicaciones para todo el mes.', 'Basta con tu web. Primer vídeo y carrusel gratis.'], fr: ['Des publicités qui vendent. Et des posts pour tout le mois.', 'Votre site suffit. Première vidéo et premier carrousel gratuits.'],
  it: ['Inserzioni che vendono. E post per tutto il mese.', 'Basta il tuo sito. Primo video e primo carosello gratis.'], sk: ['Reklamy, ktoré predávajú. A\u00a0príspevky na celý mesiac.', 'Stačí adresa webu. Prvé video a karusel zadarmo.'] };
const CSS = `*{animation:none!important;transition:none!important}html,body{margin:0;background:#000}body>*:not(.og):not(svg){display:none!important}
.og{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:56px;align-items:center;box-sizing:border-box;width:1200px;height:630px;padding:118px 64px 54px;background:#000;color:#fff}
.og .lg{position:absolute;left:62px;top:50px;height:40px;width:auto;fill:#fff}.og h1{margin:0;max-width:none;font-weight:500;letter-spacing:-.035em;line-height:1.04;text-wrap:balance;color:#fff}.og .s{margin:24px 0 0;color:#b9c1bd;font-size:28px;line-height:1.35}
.og .hv{display:block!important;padding:52px 0 0;border-radius:44px}.og .hv>div{height:300px}.og .hv span{width:194px;height:243px;margin:0 -40px}.og .hv p{font-size:20px;padding:20px 30px 28px}.og .hv b{font-size:30px}.og .hv i{font-size:15px}
.og .c{padding:16px 30px;border-radius:36px;background:#fff;color:#0b0d0c}.og .c div{padding:19px 0;border-bottom:1px solid #e4e8e5}.og .c div:last-child{border:0}.og .c p{display:flex;justify-content:space-between;gap:16px;align-items:baseline;margin:0 0 11px;font-size:22px;line-height:1.2}.og .c b{flex:none;font-size:30px;font-weight:600;font-variant-numeric:tabular-nums;color:#0d5c47}.og .c .dn b{color:#a8461c}
.og .c i{display:block;height:9px;border-radius:9px;background:#edf0ee;overflow:hidden}.og .c u{display:block;height:100%;border-radius:9px;background:linear-gradient(90deg,#0d5c47,#1b8a6a)}.og .c .dn u{background:linear-gradient(90deg,#c9622f,#e19a73)}`;
const br = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox'] });
const cx = await br.newContext({ viewport: { width: 1200, height: 630 } }); await cx.route(/googletagmanager|google-analytics|clarity\.ms|connect\.facebook/, r => r.abort());
const p = await cx.newPage(); await p.goto(BASE + '/navody/'); await p.addStyleTag({ content: CSS });
fs.mkdirSync(path.join(ROOT, 'media/og'), { recursive: true }); let made = 0, same = 0;
for (const slug of slugs) {
  if (only && !only.test(slug)) continue; const l = jazyk(slug), en = l !== 'cs', jiny = l in J;
  const d = await p.evaluate(async ([u, home, sv, vzor]) => {
    const x = new DOMParser().parseFromString(await (await fetch(u)).text(), 'text/html');
    const rows = [...x.querySelectorAll('.b2')].slice(0, 1).flatMap(b => [...b.children]).map(l => ({ t: l.querySelector('span').childNodes[0].textContent.trim(), v: l.querySelector('b').textContent.trim(), dn: l.className === 'dn', nu: l.className === 'nu' })).filter(r => !r.nu && !/všechny obory|all industries/.test(r.s || ''));
    let hv = x.querySelector('.hv'); if (!hv) hv = new DOMParser().parseFromString(await (await fetch(vzor)).text(), 'text/html').querySelector('.hv');
    const tydny = [...x.querySelectorAll('.sv table.pc thead th')].map(t => t.textContent.trim());
    return { h: home ? home[0] : x.querySelector('h1').textContent.trim(), s: home ? home[1] : '', rows, hv: hv.outerHTML, tydny };
  }, [BASE + '/' + (slug ? slug + '/' : ''), HOME[slug], SV, jiny ? `/${l}/${JS[l]['video-ads-for-home-services']}/` : en ? '/en/restaurant-marketing-ideas/' : '/restaurace-na-instagramu/']);
  const tydny = d.tydny; delete d.tydny;
  if (jiny && slug === `${l}/${JS[l]['when-to-start-posting-christmas-content']}`) d.rows = [0, 1, 6, 7].map(i => ({ t: tydny[i], v: (SV[i][0] > 0 ? '+' : '−') + Math.abs(SV[i][0]) + J[l].procento, dn: SV[i][0] < 0 }));
  if (/vanocnimi-a-valentynskymi|posting-christmas/.test(slug)) d.rows = [[en ? '8 to 12 weeks before Christmas' : '8 až 12 týdnů před Vánoci', 0], [en ? '6 to 8 weeks' : '6 až 8 týdnů', 1], [en ? 'the last week' : 'poslední týden', 6], [en ? 'on the day' : 'v ten den', 7]].map(([t, i]) => ({ t, v: (SV[i][0] > 0 ? '+' : '−') + Math.abs(SV[i][0]) + (en ? '%' : '\u00a0%'), dn: SV[i][0] < 0 }));
  if (d.rows.length > 4) { const a = d.rows.filter(r => !r.dn), b = d.rows.filter(r => r.dn); d.rows = [...a.slice(0, Math.max(2, 4 - b.length)), ...b.slice(-2)]; }
  if (d.rows.length < 3 || /rozmazane-video|videos-blurry/.test(slug)) d.rows = [];   // známky obrazu bez vysvětlení nic neříkají
  const key = crypto.createHash('md5').update(JSON.stringify([d, CSS, 2])).digest('hex').slice(0, 12), file = slug ? `media/og/${slug.replace(/\//g, '-')}.jpg` : 'media/og/uvod.jpg';
  if (known[file] === key && fs.existsSync(path.join(ROOT, file))) { same++; continue; }
  await p.evaluate(d => {
    document.querySelector('.og')?.remove(); const e = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]);
    const num = v => Math.abs(parseFloat(v.replace(/[^\d.,]/g, '').replace(',', '.'))), m = Math.max(...d.rows.map(r => num(r.v)), 1), n = d.h.length, size = n < 26 ? 84 : n < 42 ? 72 : n < 60 ? 62 : 54;
    const vis = d.rows.length ? `<div class="c">${d.rows.map(r => `<div class="${r.dn ? 'dn' : 'up'}"><p>${e(r.t)}<b>${r.v}</b></p><i><u style="width:${num(r.v) / m * 100}%"></u></i></div>`).join('')}</div>` : d.hv.replace(/loading="lazy"/g, '');
    document.body.insertAdjacentHTML('beforeend', `<div class="og"><svg class="lg" viewBox="0 0 3218 750"><use href="#zlogo"/></svg><div><h1 style="font-size:${size}px">${e(d.h)}</h1>${d.s ? `<p class="s">${e(d.s)}</p>` : ''}</div>${vis}</div>`);
    const h = document.querySelector('.og h1'); let s = size; while (h.offsetHeight > 400 && s > 36) h.style.fontSize = (s -= 2) + 'px';
    return Promise.all([...document.querySelectorAll('.og img')].map(i => i.decode().catch(() => 0)));
  }, d);
  await p.screenshot({ path: path.join(ROOT, file), type: 'jpeg', quality: 82, clip: { x: 0, y: 0, width: 1200, height: 630 } }); known[file] = key; made++;
}
fs.writeFileSync(HASH, JSON.stringify(known, null, 0)); await br.close(); console.log('nové', made, 'beze změny', same);
