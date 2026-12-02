from collections import namedtuple

Para = namedtuple("Para", "liczba, tekst")

def pobierz_dane1(nazwa: str) -> str:
    with open(nazwa, "r", encoding="utf-8") as plik:
        zawartosc = plik.read()
    return zawartosc

def pobierz_dane2(nazwa: str) -> list[str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        # zawartosc = plik.readlines()
        # zawartosc = plik.read().splitlines()
        zawartosc = [wiersz.strip() for wiersz in plik.readlines() if wiersz.strip()]
    return zawartosc

def pobierz_dane3(nazwa: str) -> tuple[str, str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        pierwszy = plik.readline().strip()
        drugi = plik.readline().strip()
    return pierwszy, drugi

def pobierz_dane4(nazwa: str) -> list[str]:
    wiersze: list[str] = []
    with open(nazwa, "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if wiersz.strip():
                wiersze.append(wiersz.strip())
    return wiersze

def pobierz_dane5_1(nazwa: str) -> list[int]:
    liczby: list[int] = []
    with open(nazwa, "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if wiersz.strip():
                liczby.append(int(wiersz))
    return liczby

def pobierz_dane5_2(nazwa: str) -> list[int]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        liczby = [int(wiersz) for wiersz in plik if wiersz.strip()]
    return liczby

def pobierz_dane6_1(nazwa: str) -> list[list[int]]:
    macierz: list[list[int]] = []
    with open(nazwa, "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if wiersz.strip():
                liczby_wiersz: list[int] = []
                for liczba_str in wiersz.split():
                    liczby_wiersz.append(int(liczba_str))
                macierz.append(liczby_wiersz)
    return macierz

def pobierz_dane6_2(nazwa: str) -> list[list[int]]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        return [[int(liczba_str) for liczba_str in wiersz.split()] for wiersz in plik if wiersz.strip()]
    # return macierz

def konwersja_do_pary(wiersz: str) -> Para:
    liczba_str, tekst = wiersz.split()
    return Para(int(liczba_str), tekst)

def pobierz_dane7(nazwa: str) -> list[Para]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        pary = [konwersja_do_pary(wiersz) for wiersz in plik if wiersz.strip()]
    return pary

def konwersja_do_liczb(wiersz: str) -> tuple[int, int]:
    pierwsza, druga = wiersz.split(",")
    return int(pierwsza), int(druga)

def pobierz_dane8(nazwa: str) -> list[tuple[int, int]]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        liczby = [konwersja_do_liczb(wiersz) for wiersz in plik if wiersz.strip()]
    return liczby

def zapisz(nazwa: str, zawartosc: str) -> None:
    with open(nazwa, "w", encoding="utf-8") as plik:
        plik.write(zawartosc)

def main() -> None:
    dane1 = pobierz_dane1("dane1.txt")
    print(dane1)

    dane2 = pobierz_dane2("dane2.txt")
    print(dane2)

    dane3_pierwszy, dane3_drugi = pobierz_dane3("dane3.txt")
    print(dane3_pierwszy)
    print(dane3_drugi)

    dane4 = pobierz_dane4("dane4.txt")
    print(dane4)

    dane5_1 = pobierz_dane5_1("dane5.txt")
    print(dane5_1)
    print(sum(dane5_1))

    dane5_2 = pobierz_dane5_2("dane5.txt")
    print(dane5_2)
    print(sum(dane5_2))

    dane6_1 = pobierz_dane6_1("dane6.txt")
    for wiersz in dane6_1:
        print(f"{wiersz} -> {sum(wiersz)}")
    print()
    dane6_2 = pobierz_dane6_2("dane6.txt")
    for wiersz in dane6_2:
        print(f"{wiersz} -> {sum(wiersz)}")

    dane7 = pobierz_dane7("dane7.txt")
    for para in dane7:
        print(para)

    dane8 = pobierz_dane8("dane8.txt")
    for para in dane8:
        print(para)

    wynik_4_1 = 13
    wynik_4_2_a = [10, 20, 30]
    wynik_4_2_b = 12.3
    wynik_4_3 = "tak"

    odpowiedz = f"""4.1
{wynik_4_1}

4.2
a. {', '.join([str(e) for e in wynik_4_2_a])}
b. {wynik_4_2_b:.2f}

4.3
{wynik_4_3}"""
    zapisz("wynik4_1.txt", odpowiedz)


if __name__ == '__main__':
    main()

