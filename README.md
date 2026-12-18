# Reklo

Web služby Reklo (reklo.cz). Statický web, nasazený přes GitHub Pages. Aplikace běží zvlášť na app.reklo.cz (Firebase).

## Zabezpečení

- Každá stránka má v hlavičce `Content-Security-Policy` a referrer policy. Generuje je `tools/csp.py`, který se pouští sám na konci `tools/build.py` a `tools/build_en_home.py`, tedy i v denním jobu a po každém pushi do `main`.
- Skripty smí běžet jen z vlastního webu a z měření (Google Analytics, Microsoft Clarity, Meta Pixel). Skript vložený přímo ve stránce je povolený přes otisk svého obsahu, který se přepočítá při buildu.
- Nová služba třetí strany (jiné měření, chat, mapa, platební widget) se musí přidat do seznamů v `tools/csp.py`, jinak ji prohlížeč potichu zablokuje.
- Po ruční úpravě stránky pusťte `python3 tools/csp.py`. Když se zapomene, opraví to job po pushi.
- Do repozitáře nepatří žádné klíče ani hesla. Repozitář je veřejný.
- GitHub akce jsou připnuté na konkrétní commit a job má jen práva, která potřebuje.
