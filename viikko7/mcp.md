# Kokemus Playwright MCP:stä ja UI-skillsistä

Playwright MCP -konfiguraatio lisättiin `.vscode/mcp.json`-tiedostoon ja skill tallennettiin `.github/skills/ui-testaus/SKILL.md`-tiedostoon. Robot Frameworkin `rfbrowser init chromium` epäonnistui, koska Playwright ei tue tämän macOS 13 ARM64 -ympäristön Chromium-asennusta. Myöhemmin löysin koneelta Chrome for Testing -selaimen ja ajoin sillä Playwrightin kautta selaintarkistukset: pääsivu, ihmispelin 3–2-tilanteessa jatkaminen ja 4–2-tilanteessa päättyminen sekä helpot ja vaikeat tekoälymoodit toimivat.

Playwright MCP:n olisi tarkoitus antaa agentille työkalut selaimen avaamiseen, elementtien valintaan, lomakkeiden täyttämiseen ja tulosten lukemiseen. Skillissä kuvataan sovelluksen käynnistys, portti 8080, testattavat pelimoodit, virheellinen syöte ja lopetuslogiikka.

Skillin kuvaus sisältää sekä toiminnon että käyttötilanteet. Sen sanamuoto “Testaa ... selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan” antaa agentille selkeän ehdon käyttää sitä. Prompt-tiedosto sopii kertaluonteiseen kattavaan tehtävään, kuten koko projektin katselmointiin. Ohjetiedostoa käytetään pysyviin projektikohtaisiin sääntöihin, jotka pitää olla mukana jokaisessa työvaiheessa.

En voinut varmistaa, että VS Code käynnisti Playwright MCP -palvelimen ja agentti pelasi sillä pelit. Skillin automaattista latautumista uudessa chatissa tai `/ui-testaus`-komennon toimintaa ei myöskään voitu tarkistaa. Selaimella tehdyissä omissa testeissä ei löytynyt ongelmia.
