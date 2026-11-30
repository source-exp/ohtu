# Raportti tehtävästä 7

Käytetty tekoälytyökalu: GitHub Copilot CLI.

## Suunnitelma ja sen muuttaminen

Agentin ensimmäinen suunnitelma ehdotti kyselytekstin tokenisointia, parseria,
joka käsittelee `and`-ehdot ennen `or`-ehtoja, olemassa olevan QueryBuilderin
käyttöä, testejä ja Mermaid-kaavioilla kuvitettua dokumentaatiota. Suunnitelma
väitti virheellisesti, etteivät tehtävän esimerkkikyselyt olleet saatavilla.

Pyysin agenttia tarkentamaan suunnitelman tehtävänannon mukaiseksi. Muutettuun
suunnitelmaan kirjattiin molemmat esimerkkikyselyt sellaisinaan,
`team = IDENT`, `ATTR >= INT` ja `ATTR < INT` -ehdot, `and`-operaattorin
korkeampi prioriteetti sekä sulkeiden jättäminen kieliopin ulkopuolelle.
Lisäksi suunnitelmaan lisättiin virhetilanteiden testit ja testi, jossa
QueryBuilderin `one_of` saa haaransa saman rakentajan ketjutuksista.

## Toteutus ja koodin arviointi

Toteutus noudatti tarkennettua suunnitelmaa. `query_parser.py` tokenisoi
kyselyn ja jäsentää sen siten, että `and` muodostaa haaran ennen `or`-ehtoa.
Yksittäiset ehdot ja OR-haarat rakennetaan olemassa olevan QueryBuilderin
kautta; matcherien vertailulogiikkaa ei kopioitu parseriin. Testit kattavat
molemmat vaaditut kyselyt, vertailurajat, operaattorien prioriteetin ja
virheellisiä syötteitä.

Koodi on rakenteeltaan seurattava: tokenisointi, jäsentäminen ja julkinen
`parse`-funktio ovat erillään. Dokumentaatio kuvaa kieliopin ja toteutuksen
sekä sisältää kaksi Mermaid-kaaviota. Kaavioiden Mermaid-koodilohkot ja syntaksi
tarkistettiin tiedostosta.

## Keskeinen oppi

Kieliopin prioriteetti kannattaa toteuttaa parserin rakenteessa: OR-jäsennin
kutsuu AND-jäsennintä, joten `and` sitoutuu vahvemmin kuin `or`. Kun ehdot
rakennetaan olemassa olevan QueryBuilderin ja matcherien avulla, parserin
tehtäväksi jää syntaksin tulkinta eikä pelaajatietojen vertailun uudelleen
toteuttaminen.
