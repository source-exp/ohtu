---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymää.'
---

1. Käynnistä sovellus projektin juuresta komennolla `uv run python src/app.py`.
2. Sovellus toimii osoitteessa `http://127.0.0.1:8080`.
3. Tee selaintestaus Playwright MCP -palvelimen työkaluilla. Tarkista sivun lataus, pelimuodon vaihto ja kierroksen pelaaminen.
4. Testaa ihminen vs. ihminen -moodi, helppo tekoäly, vaikea tekoäly sekä virheellinen syöte. Virheellisen syötteen tulee näkyä virheenä muuttamatta pistetilannetta.
5. Testaa lopetuslogiikka: 3-2-tilanteessa peli jatkuu, mutta peli päättyy, kun pelaajalla on vähintään kolme voittoa ja kahden voiton johto, esimerkiksi 4-2.
6. Varmista, että kierroksen tilanne, tietokoneen siirto ja voittoteksti näkyvät.
7. Raportoi testattujen tilanteiden lista sekä lopputulos kustakin.
