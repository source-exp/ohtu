# Oma NHL-MCP-palvelin

Oma MCP-palvelin toteutettiin `MCPServer`-luokalla, ja sille lisättiin työkalut `top_scorers`, `team_players` ja `query_players`. Palvelimen työkalukutsut toimivat suoraan Python-funktioina. Testikyselyillä saatiin pistepörssin kärki, NYR:n pelaajat sekä yhdistetty joukkue- ja maalirajaquery.

Työkalujen docstringit määräävät kuvauksen, jonka perusteella agentin tulisi valita työkalu ja muodostaa parametrit. `query_players`-docstringissä on listattuna kyselykieli, operaattorit ja esimerkkikyselyt. Tämä parantaa tulkintaa verrattuna geneeriseen kuvaukseen. Pelaajien joukkuetta rajoittava `team_players`-docstring taas kertoo myös esimerkkilyhenteet.

Palvelimeen liittyviä riskejä syntyy, jos se sallii datan muuttamisen, korkean resurssikäytön tai epäluotettavista lähteistä haun. Kirjoitustyökalut olisi rajattava vahvistettuihin toimintoihin ja auditointilokiin. Ulkoisia tietolähteitä pitäisi validoida, koska vanhentunut, puutteellinen tai muokattu sisältö voi johtaa virheellisiin agentin vastauksiin. Käyttäjän antamia parametreja tarvitsisi lisäksi validoida myös muuttaville ja kallista dataa hakoville työkaluille.
