# Kokemus tekoälyavusteisesta web-sovelluksen tekemisestä

Sovellus perustettiin olemassa olevan Kivi-paperi-sakset-koodin päälle. Lopputulos käynnistyy Flaskilla portissa 8080, käyttää olemassa olevia Tuomari- ja tekoälyluokkia ja toteuttaa kolme pelimoodia. Toimivuus varmistettiin Flaskin yksikkötesteillä sekä käynnistämällä sovellus ja tarkistamalla pääsivu HTTP-kutsulla. Pääsivun vastaus oli HTTP 200 ja sivulta löytyi odotettu otsikko.

Ohjaus oli tarvittavaa erityisesti lopetuslogiikan ja käyttöliittymän lomakerakenteen kohdalla. Lopetuslogiikka varmistettiin testillä, jossa pisteytys vaatii vähintään kolme voittoa ja kahden voiton eron. Tekoäly teki myös testit ja projektin ohjeet, mutta testit tarkastettiin ja puutteellinen app:n tuontireitti korjattiin projektin pytest-konfiguraatiolla.

Robot Framework -testien ajaminen jäi tässä ympäristössä osittain kesken, koska Playwrightin Chromium-asennus ei tukenut käytettyä mac13-arm64-ympäristöä. Tästä huolimatta projektissa on Robot Frameworkin selaintestit ja ne on rakennettu ajettavaksi selaimen asennuksen jälkeen. Yksikkötestit kattoivat sivun avaamisen, virheellisen siirron, ihmispelin kierroksen ja lopetuslogiikan.

Agentti muunsi aiemmin luodun CLI-pelikoodin yläluokkapohjaksi ja erilliseen tehtaanfunktioon. Muutos oli suhteellisen helppo, kun tehtävän rakenne oli ensin jaettu template-metodiin, peliluokkiin ja pääohjelman tehdasriippuvuuteen.

Katselmointiprompti täyttää pyydetyn rakenteen, mutta sitä ei voitu ajaa Local-harnessissa tässä rajapinnassa. Prompti ohjaa agenttia listaamaan koko projektin tiedostot, lukemaan ne itse, olemaan muuttamatta tiedostoja ja raportimaan tiedostot, rivit sekä korjausehdotukset. Katselmoinnissa olisi tarkasteltu toteutuksen toisteisuus, testien laatu, debug-asetukset, salaisuudet ja syötteen validointi.

Uutta opittiin erityisesti siitä, miten pelilogiikka kannattaa pitää erillään käyttöliittymästä. Tekoäly voi tuottaa nopeasti toimivan rakenteen, mutta sen tuotokset on testattava ja tarkastettava riippuvuuksien, tietoturvan ja lopetuslogiikan osalta.

Stash harjoitusrivi
