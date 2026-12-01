class Sortowanie:
    def __init__(self):
        self.tablica = []

    def wczytajDane(self):
        print("wpisz 10 liczb całkowitych")
        self.tablica = []
        for i in range(10):
            while True:
                try:
                    liczba = int(input(f"Podaj liczbe {i + 1}"))
                    self.tablica.append(liczba)
                    break
                except ValueError:
                    print("to nie jest liczba całkowita")
    """****************************************
        * nazwa funkcji znadzMax
        * parametry wejsciowe: x - indeks pierwszego elementu pozostalej czesci listy
                                   w której poszukiwany jest element maksymalny
        * wartość zwracana: indeks elementu największego listy począswszy od indeksu początkowego (x)
        * autor: 12312312311
    ****************************************
    """
    def znadzMax(self, x):
        indeksMaksymalny = x
        for i in range(x + 1, len(self.tablica)):
            if self.tablica[i] > self.tablica[indeksMaksymalny]:
                indeksMaksymalny = i
        return indeksMaksymalny

    """****************************************
            * nazwa funkcji: sortujMalejaco
            * parametry wejsciowe: x - brak 
            * wartość zwracana: brak, sortuje liste malejąco 
            * autor: 12312312311
        ****************************************
        """
    def sortujMalejaco(self, ):
        n = len(self.tablica)
        for i in range(n - 1):
            indeksMakymalny = self.znadzMax(i)
            if indeksMakymalny != i:
                self.tablica[i], self.tablica[indeksMakymalny] = self.tablica[indeksMakymalny], self.tablica[i]


    def wyswietlTablice(self):
        print(*self.tablica)


sortowanie = Sortowanie()
sortowanie.wczytajDane()
print("tablica przed sortowaniem")

sortowanie.wyswietlTablice()
sortowanie.sortujMalejaco()
print("tablica po sortowaniu")
sortowanie.wyswietlTablice()
