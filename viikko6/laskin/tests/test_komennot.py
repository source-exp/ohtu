import unittest

from komennot import Erotus, Kumoa, Nollaus, Summa
from sovelluslogiikka import Sovelluslogiikka


class KomentojenTestit(unittest.TestCase):
    def setUp(self):
        self._sovelluslogiikka = Sovelluslogiikka()
        self._historia = []

    def test_yksittaisen_komennon_voi_kumota(self):
        Summa(self._sovelluslogiikka, self._historia, lambda: 5).suorita()

        Kumoa(self._historia).suorita()

        self.assertEqual(self._sovelluslogiikka.arvo(), 0)
        self.assertEqual(self._historia, [])

    def test_useita_perakkaisia_komentoja_voi_kumota(self):
        for arvo in (1, 2, 3, 4, 5):
            Summa(
                self._sovelluslogiikka, self._historia, lambda arvo=arvo: arvo
            ).suorita()

        for odotettu in (10, 6, 3, 1, 0):
            Kumoa(self._historia).suorita()
            self.assertEqual(self._sovelluslogiikka.arvo(), odotettu)

    def test_uusi_komento_ja_nollaus_kumoutuvat_oikeassa_jarjestyksessa(self):
        Summa(self._sovelluslogiikka, self._historia, lambda: 10).suorita()
        Erotus(self._sovelluslogiikka, self._historia, lambda: 6).suorita()
        Erotus(self._sovelluslogiikka, self._historia, lambda: 2).suorita()
        Kumoa(self._historia).suorita()
        Summa(self._sovelluslogiikka, self._historia, lambda: 4).suorita()

        for odotettu in (4, 10, 0):
            Kumoa(self._historia).suorita()
            self.assertEqual(self._sovelluslogiikka.arvo(), odotettu)

    def test_nollauksen_kumoaminen_palauttaa_edellisen_arvon(self):
        Summa(self._sovelluslogiikka, self._historia, lambda: 8).suorita()
        Nollaus(self._sovelluslogiikka, self._historia).suorita()

        Kumoa(self._historia).suorita()

        self.assertEqual(self._sovelluslogiikka.arvo(), 8)

    def test_kumoaminen_tyhjasta_historiasta_ei_muuta_arvoa(self):
        Kumoa(self._historia).suorita()

        self.assertEqual(self._sovelluslogiikka.arvo(), 0)
