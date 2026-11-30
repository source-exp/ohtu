class Komento:
    def __init__(self, sovelluslogiikka, historia):
        self._sovelluslogiikka = sovelluslogiikka
        self._historia = historia
        self._edellinen_arvo = None

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._suorita()
        self._historia.append(self)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)


class Summa(Komento):
    def __init__(self, sovelluslogiikka, historia, lue_syote):
        super().__init__(sovelluslogiikka, historia)
        self._lue_syote = lue_syote

    def _suorita(self):
        self._sovelluslogiikka.plus(self._lue_syote())


class Erotus(Summa):
    def _suorita(self):
        self._sovelluslogiikka.miinus(self._lue_syote())


class Nollaus(Komento):
    def _suorita(self):
        self._sovelluslogiikka.nollaa()


class Kumoa:
    def __init__(self, historia):
        self._historia = historia

    def suorita(self):
        if self._historia:
            komento = self._historia.pop()
            komento.kumoa()
