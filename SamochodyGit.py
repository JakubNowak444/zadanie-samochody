from abc import ABC, abstractmethod


class Samochody(ABC):
    @abstractmethod
    def dodaj(self):
        pass

    auta = {}
    id = 0

    def __init__(self, marka, model, cena):
        self._marka = marka
        self._model = model
        self._cena = cena


class Auto(Samochody):
    def __init__(self, marka, model, cena):
        super().__init__(marka, model, cena)

    def dodaj(self):
        Samochody.auta[Samochody.id] = [self._marka, self._model, self._cena]
        Samochody.id += 1


moje_auto = Auto("BMW", "3", 30000)
moje_auto.dodaj()

print(Samochody.auta)
