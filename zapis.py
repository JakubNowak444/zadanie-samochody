# Odczyt pliku w całości
with open("plik.txt", "r", encoding="utf-8") as plik:
    tekst = plik.read()
    print(type(tekst))
    print(type(plik))
    print(tekst)

# czytanie pliku po liniach
with open("plik.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        print(linia.strip())  # usuniecie \n

with open("plik.txt", "r", encoding="utf-8") as plik:
    lista = plik.readlines()
    lista = list(map(str.strip, lista))
    print(lista)

# czytanie po znakach
with open("plik.txt", "r", encoding="utf-8") as plik:
    while True:
        znak = plik.read(1)
        print(znak)
        if not znak:
            break

# zapis do pliku
with open("plik.txt", "a", encoding="utf-8") as plik:
    plik.write("Pan Tadeusz")
