# Tekoälyn käyttö ohjelmistokehityksessä

Kurssin aikana tekoälyn käyttö muuttui yksittäisten koodivinkkien kysymisestä koko tehtäväkokonaisuuksien toteuttamiseen. Alussa tekoälyä käytettiin lähinnä virheiden selittämiseen ja pieniin toteutuksiin. Myöhemmin agentti pystyi suunnittelemaan rakenteen, luomaan tiedostoja, ajamaan testejä ja korjaamaan niitä saamansa tuloksen perusteella. Tämä nopeutti työskentelyä, mutta lisäsi tarvetta tarkistaa lopputulos.

Tekoäly auttoi eniten toistuvan koodin poistamisessa, projektirakenteiden luomisessa ja testien sekä konfiguraatioiden kirjoittamisessa. Se säästi aikaa tiedostojen luomisessa ja auttoi muistuttamaan ympäristökohtaisista vaaroista, kuten macOS:n varatusta portista. Haittaa syntyi silloin, kun se teki oletuksia puuttuvista tiedoista tai käyttää epävarmaa API-versiota. Esimerkiksi MCP-kirjaston muutos versiossa 2 vaati dokumentaation ja asennusympäristön tarkistamisen.

Ajansäästö näkyi ennen kaikkea siinä, että pääsin nopeammin kokeilemaan ratkaisua käytännössä. Nopeus ei kuitenkaan tarkoittanut, että olisin voinut hyväksyä tuotetun koodin sellaisenaan. Tarkistin itse, vastaako muutos tehtävän tarkoitusta ja mitä testit oikeasti kattavat. Jos testit tai koodi eivät vastanneet tavoitetta, agentin tekemä työ ei vielä ollut valmis.

Siksi testeillä, versionhallinnalla, pienillä commitilla ja selkeillä projektisäännöillä on erityisen suuri merkitys agenttia käytettäessä. Tekoälyn tekemä koodi on tarkastettava suunnittelun, riippuvuuksien, tietoturvan ja käyttäjän syötteen osalta. Testien tulokset ja ohjelman todellinen käynnistyminen ovat parempia kontrollitoimenpiteitä kuin pelkkä agentin omat kuvaamat tulokset.

Miniprojektin tiimin kanssa sopisin ainakin seuraavat pelisäännöt: agentti saa tehdä pienimuotoisia muutoksia ja testejä, mutta ylirakentaminen kiellettäisiin. Julkisia rajapintojen ja tietokantojen muutoksia tehtäisiin vain läpi katseltuna. Salaisuuksia ei sijoitettaisi kehoteisiin tai koodiin. Committeihin merkitään, mitä osa-alueita agentti muokkasi, ja hyväksyntä säilytetään ihmisellä. Vastaavat säännöt sopivat myös työpaikkaan, sillä toteutus on vastuullisempi kun muutokset voidaan jäljittää.

En tarvinnut agentin ohjaamiseen yhtä paljon tarkennuksia kuin aluksi ehkä oletin. Pystyin antamaan tehtävän ja seuraamaan, mitä se teki, mutta vastuu tarkistuksista jäi minulle. Tämä oli toimiva työnjako: agentti nopeutti toteutusta, ja minä arvioin, oliko koodin tarkoitus selvä, oliko ratkaisu tehtävän kannalta sopiva ja toimiko se testien mukaan.

Tekoäly vähensi aikaa, jonka jouduimme käyttämään syntaksin ja rajapintojen etsintään. Samalla se muutti keskustelua abstraktimmaksi: tiimin ei tarvitse aloittaa samoista toteutuksesta ja virheistä. Sen sijaan keskustelu on edelleen tärkeää arkkitehtuurista, testien kattavuudesta, hyväksyttävistä oletuksista ja siitä, missä tekijä käyttää omaa osaamistaan.

En kokenut, että keskustelua olisi pitänyt vähentää tekoälyn vuoksi. Päinvastoin lisäsin keskustelua mielelläni, etenkin silloin kun oli tarpeen varmistaa, mitä koodin pitäisi tehdä ja millä perusteella ratkaisu voidaan hyväksyä. Tällainen keskustelu auttaa pitämään työn yhteisenä: pelkkä agentin tuottama valmis ratkaisu ei kerro, ymmärtääkö tiimi sen toimintaa tai onko se oikea ratkaisu.

Minulle tärkeää on, että testit tarkistavat juuri koodin odotettua tarkoitusta. Testien määrä ei yksin kerro, onko toteutus oikea, joten tarkistan tulokset itse ja mietin, kattaako testi sen käyttäytymisen, jota tehtävä edellyttää. Näin ajansäästö ei irtoa siitä, että ymmärrän mitä ohjelma tekee ja miksi.

Kurssilla tärkeimmiksi käytännöiksi nousivat versionhallinnan toiminnot, testivetoisuus, riippuvuuksien injektointi, selkeä projektin ohjeistus ja katselmointi. Agenttia käytettäessä ne estävät nopean, mutta huonosti perustellun toteutuksen päätymistä lopputulokseen. Tekoälyn käyttö ei korvaa ohjelmistotuotannon ymmärrystä; se tekee oppimisesta tehokkaampaa, kun tuloksia tarkastetaan aktiivisesti.
