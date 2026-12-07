# Kokemus Playwright MCP:stä ja UI-skillsistä

Playwright MCP -konfiguraatio lisättiin `.vscode/mcp.json`-tiedostoon ja skill tallennettiin `.github/skills/ui-testaus/SKILL.md`-tiedostoon. Palvelimen käynnistys Node.js:n ja npx:n avulla oli mahdollista, mutta täysi selainautomaatio ei valmistunut paikallisessa mac13-arm64-ympäristössä. `rfbrowser init chromium` antoi virheilmoituksen, että Playwright ei tue kyseistä Chromium-kohdetta. Tästä huolimatta sovelluksen sivu pystyttiin käynnistämään ja tarkistamaan Flaskin HTTP-palveluna.

Playwright MCP:n olisi tarkoitus antaa agentille työkalut selaimen avaamiseen, elementtien valintaan, lomakkeiden täyttämiseen ja tulosten lukemiseen. Skillissä kuvataan sovelluksen käynnistys, portti 8080, testattavat pelimoodit, virheellinen syöte ja lopetuslogiikka.

Skillin kuvaus sisältää sekä toiminnon että käyttötilanteet. Sen sanamuoto “Testaa ... selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan” antaa agentille selkeän ehdon käyttää sitä. Prompt-tiedosto sopii kertaluonteiseen kattavaan tehtävään, kuten koko projektin katselmointiin. Ohjetiedostoa käytetään pysyviin projektikohtaisiin sääntöihin, jotka pitää olla mukana jokaisessa työvaiheessa.

Skillin automaattista latautumista uudessa VS Code -chatissa tai `/ui-testaus`-komennon toimintaa ei voitu tässä ympäristössä varmistaa. Siksi en voi vahvistaa, ottiko agentti skillin käyttöön itsenäisesti. Selainkokeilut jäivät tekemättä, eikä selaimella löytyneistä ongelmista ole tulosta.
