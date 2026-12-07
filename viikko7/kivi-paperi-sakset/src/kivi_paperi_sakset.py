from tuomari import Tuomari


class KiviPaperiSakset:
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)
        self._nayta_tokan_siirto(tokan_siirto)

        while (
            self._onko_ok_siirto(ekan_siirto)
            and self._onko_ok_siirto(tokan_siirto)
            and not self._peli_paattynyt(tuomari)
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if self._peli_paattynyt(tuomari):
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)
            self._nayta_tokan_siirto(tokan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError

    def _nayta_tokan_siirto(self, siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto in {"k", "p", "s"}

    def _peli_paattynyt(self, tuomari):
        eka_johto = tuomari.ekan_pisteet >= 3 and tuomari.ekan_pisteet - tuomari.tokan_pisteet >= 2
        toka_johto = tuomari.tokan_pisteet >= 3 and tuomari.tokan_pisteet - tuomari.ekan_pisteet >= 2
        return eka_johto or toka_johto
