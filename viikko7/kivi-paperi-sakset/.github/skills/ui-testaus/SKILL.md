---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymää.'
---

1. Käynnistä sovellus projektin juuresta komennolla `uv run python src/app.py`.
2. Sovellus toimii osoitteessa `http://127.0.0.1:8080`.
3. Käytä selain- tai Playwright-menetelmää. Tarkista sivun lataus, pelimuodon vaihto ja kierroksen pelaaminen.
4. Testaa ihminen vs. ihminen -moodi, helppo tekoäly, vaikea tekoäly sekä virheellinen syöte.
5. Testaa lopetuslogiikka: peli ei saa päättyä 3-0, mutta 3-1 ei pääty. Peli päättyy vasta vähintään kolmella voitolla ja kahden voiton johtoon.
6. Varmista, että kierroksen tilanne, tietokoneen siirto ja voittoteksti näkyvät.
7. Raportoi testattujen tilanteiden lista sekä lopputulos kustakin.
