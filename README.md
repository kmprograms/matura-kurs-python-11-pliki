**Polski** · [English](README.en.md)

---

# Matura z informatyki, poziom rozszerzony - kurs Pythona, część 11. "Pliki tekstowe"

> ### 🎬 Wideo z omówieniem
> Pełne omówienie tej części kursu krok po kroku znajdziesz na moim kanale YouTube:
> **[Link do filmu na YouTube](https://youtu.be/Yi7sEBCWaHk)**
>
> Na filmie pokazuję, jak wczytać dane z pliku tekstowego na kilka sposobów, jak zamienić je na liczby, macierze, krotki i `namedtuple` oraz jak zapisać odpowiedzi do pliku wynikowego.

---

## Opis

To ostatnia część kursu Pythona dla osób przygotowujących się do matury z informatyki na poziomie rozszerzonym. Dotyczy pracy z plikami tekstowymi.

Na każdej maturze z informatyki trzeba napisać program, który pobiera dane z pliku, a potem je analizuje i przetwarza. Odpowiedzi do zadań rozwiązywanych w Pythonie zapisuje się na koniec do pliku tekstowego. Dlatego odczyt i zapis plików trzeba opanować przed egzaminem.

W pliku `app-11-pliki.py` pokazuję:

- odczyt całego pliku jako jednego napisu,
- odczyt pliku jako listy wierszy, z usuwaniem znaków nowego wiersza i pustych wierszy,
- odczyt wybranej liczby wierszy metodą `readline`,
- przeglądanie pliku wiersz po wierszu w pętli `for`,
- wczytywanie liczb, po jednej w wierszu,
- wczytywanie macierzy, czyli kilku liczb w każdym wierszu,
- wczytywanie wierszy z liczbą i napisem do `namedtuple`,
- wczytywanie par liczb oddzielonych przecinkiem do zwykłych krotek,
- zapis odpowiedzi do pliku wynikowego w formacie wymaganym w zadaniu.

Liczby i macierz wczytuję w dwóch wersjach: z klasyczną pętlą `for` oraz z wyrażeniem listowym (list comprehension).

## Wymagania

- Python 3.10 lub nowszy dla całego repozytorium, ponieważ plik `app-4-instrukcje-warunkowe.py` używa instrukcji `match`
- Sam plik `app-11-pliki.py` działa od Pythona 3.9, bo w sygnaturach funkcji korzysta z adnotacji typu `list[str]` i `tuple[str, str]`
- Brak zewnętrznych zależności, wykorzystano wyłącznie bibliotekę standardową (`collections`, `random`, `math`, `string`)

## Uruchomienie

```bash
git clone https://github.com/kmprograms/matura-kurs-python-11-pliki
cd matura-kurs-python-11-pliki
python app-11-pliki.py
```

Program otwiera pliki po samej nazwie, np. `"dane1.txt"`, więc uruchamiaj go z katalogu repozytorium. Wtedy Python znajdzie pliki z danymi. Program wypisuje wczytane dane w konsoli i zapisuje przykładowe odpowiedzi do pliku `wynik4_1.txt`.

Pliki z wcześniejszych części kursu uruchamiasz w ten sam sposób.

## Struktura projektu

| Plik | Opis |
| --- | --- |
| `app-1-pierwszy-program-zmienne.py` | Wcześniejsza część kursu: pierwszy program, zmienne, f-stringi, operatory arytmetyczne, zamiana typów |
| `app-2-liczby-calkowite.py` | Wcześniejsza część kursu: działania na liczbach całkowitych, parzystość i podzielność, operatory relacji i spójniki logiczne, cyfry liczby |
| `app-3-pozyskiwanie-danych-systemy-liczbowe-float.py` | Wcześniejsza część kursu: `input`, moduł `random`, systemy liczbowe, operacje bitowe, moduł `math` |
| `app-4-instrukcje-warunkowe.py` | Wcześniejsza część kursu: `if`, `elif`, `else`, wyrażenie warunkowe, `match` |
| `app-5-petle.py` | Wcześniejsza część kursu: `while`, `for`, `range`, `break`, `continue`, pętle zagnieżdżone |
| `app-6-funkcje.py` | Wcześniejsza część kursu: funkcje, parametry i argumenty, wartości domyślne, `return`, zwracanie kilku wartości |
| `app-7-kontenery-listy.py` | Wcześniejsza część kursu: listy, wycinki, sortowanie, listy dwuwymiarowe, wyrażenia listowe i wyrażenia generatora |
| `app-8-kontenery-tuple.py` | Wcześniejsza część kursu: krotki i `namedtuple` |
| `app-9-kontenery-dict.py` | Wcześniejsza część kursu: słowniki, `Counter`, `defaultdict`, zbiory, `deque` |
| `app-10-napisy.py` | Wcześniejsza część kursu: napisy, ich metody, `split`, `join`, moduł `string` |
| `app-11-pliki.py` | Kod z tego nagrania: odczyt danych z plików tekstowych i zapis odpowiedzi do pliku |
| `dane1.txt` | Cztery wiersze tekstu, w tym jeden pusty. Dane dla `pobierz_dane1` |
| `dane2.txt` | Ta sama zawartość co `dane1.txt`. Dane dla `pobierz_dane2` |
| `dane3.txt` | Dwa wiersze tekstu. Dane dla `pobierz_dane3` |
| `dane4.txt` | Cztery wiersze tekstu i jeden pusty wiersz między nimi. Dane dla `pobierz_dane4` |
| `dane5.txt` | Liczby całkowite, po jednej w wierszu. Dane dla `pobierz_dane5_1` i `pobierz_dane5_2` |
| `dane6.txt` | Trzy wiersze po pięć liczb oddzielonych spacją. Dane dla `pobierz_dane6_1` i `pobierz_dane6_2` |
| `dane7.txt` | W każdym wierszu liczba i napis oddzielone spacją. Dane dla `pobierz_dane7` |
| `dane8.txt` | W każdym wierszu dwie liczby oddzielone przecinkiem. Dane dla `pobierz_dane8` |
| `wynik4_1.txt` | Plik wynikowy tworzony przez funkcję `zapisz` w `app-11-pliki.py` |
| `wynik4.txt` | Plik wynikowy z nagrania, o tej samej treści co `wynik4_1.txt`. Obecna wersja kodu zapisuje odpowiedzi do `wynik4_1.txt` |
| `wynik4_2.txt` | Pusty plik, kod się do niego nie odwołuje |

## Omówione zagadnienia i sposób rozwiązania

### Odczyt całego pliku (`pobierz_dane1`)

```python
def pobierz_dane1(nazwa: str) -> str:
    with open(nazwa, "r", encoding="utf-8") as plik:
        zawartosc = plik.read()
    return zawartosc
```

Plik otwieram w bloku `with` funkcją `open`. Podaję nazwę pliku, tryb `"r"`, czyli odczyt, oraz kodowanie `utf-8`. Obiekt `plik` reprezentuje połączenie z plikiem i przez niego pobieram dane.

Metoda `read` zwraca całą zawartość pliku jako jeden napis. Przydaje się, gdy w pliku jest jeden wiersz albo tekst, który trzeba przeanalizować w całości. W tym napisie są też znaki nowego wiersza i trzeba o nich pamiętać w dalszej analizie.

Po wyjściu z bloku `with` plik zamyka się automatycznie, także wtedy, gdy wystąpi błąd. Nie trzeba wywoływać `close`. Tak wygląda dobra praktyka w Pythonie.

Nazwę pliku przekazuję jako argument funkcji, bo tak najczęściej będziesz to robić w swoich rozwiązaniach.

### Lista wierszy (`pobierz_dane2`)

```python
def pobierz_dane2(nazwa: str) -> list[str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        # zawartosc = plik.readlines()
        # zawartosc = plik.read().splitlines()
        zawartosc = [wiersz.strip() for wiersz in plik.readlines() if wiersz.strip()]
    return zawartosc
```

Metoda `readlines` zwraca listę, w której każdy element to jeden wiersz pliku. Wiersze kończą się znakiem nowego wiersza `\n`. Wyjątkiem jest ostatni wiersz, jeśli po nim nie ma już nowego wiersza. Pusty wiersz w pliku daje element złożony tylko ze znaku `\n`.

W wyrażeniu listowym wywołuję `strip`, który usuwa białe znaki z początku i z końca wiersza. Warunek `if wiersz.strip()` odrzuca wiersze, z których po usunięciu białych znaków zostaje pusty napis.

Druga możliwość to `plik.read().splitlines()`. Zwraca listę wierszy bez znaków nowego wiersza, ale puste wiersze w niej zostają. Żeby je usunąć, wystarczy wyrażenie listowe z takim samym warunkiem.

### Wybrane wiersze (`pobierz_dane3`)

```python
def pobierz_dane3(nazwa: str) -> tuple[str, str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        pierwszy = plik.readline().strip()
        drugi = plik.readline().strip()
    return pierwszy, drugi
```

Metoda `readline` odczytuje jeden kolejny wiersz. Dwa wywołania dają dwa pierwsze wiersze pliku. Zdarzało się na maturze, że plik miał dokładnie dwa wiersze i trzeba było pobrać właśnie je. Bez `strip` pobrane napisy zawierałyby znak nowego wiersza, a `print` wypisywałby dodatkowe puste wiersze.

Funkcja zwraca krotkę, którą w `main` rozpakowuję do zmiennych `dane3_pierwszy` i `dane3_drugi`.

### Wiersz po wierszu w pętli `for` (`pobierz_dane4`)

```python
def pobierz_dane4(nazwa: str) -> list[str]:
    wiersze: list[str] = []
    with open(nazwa, "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if wiersz.strip():
                wiersze.append(wiersz.strip())
    return wiersze
```

Obiekt `plik` jest iterowalny. W każdym obiegu pętli `for` dostaję kolejny wiersz. Taki sposób przydaje się, gdy nie chcesz od razu tworzyć listy, tylko podejmować decyzje na podstawie kolejnych wierszy. Tutaj niepuste wiersze trafiają po `strip` do listy `wiersze`.

Który sposób wybrać, zależy od konkretnego pliku z danymi i od tego, czego potrzebujesz w zadaniu.

### Liczby, po jednej w wierszu (`pobierz_dane5_1`, `pobierz_dane5_2`)

```python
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
```

Każdy wiersz zamieniam na liczbę funkcją `int`. Funkcja `int` radzi sobie ze znakiem nowego wiersza na końcu napisu, więc `strip` przed konwersją nie jest potrzebny. Warunek `if wiersz.strip()` zostaje, bo odrzuca pusty wiersz na końcu pliku, który na maturze często się zdarza.

Druga wersja robi to samo wyrażeniem listowym. Kodu jest mniej i szybciej się go zapisuje.

W `main` sumuję wczytane liczby funkcją `sum`. To szybki sposób, żeby sprawdzić, że konwersja na liczby się udała.

### Macierz, czyli kilka liczb w wierszu (`pobierz_dane6_1`, `pobierz_dane6_2`)

```python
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
```

Metoda `split()` bez argumentu rozbija wiersz po białych znakach, czyli tutaj po spacjach. Gdyby liczby były oddzielone innym znakiem, np. przecinkiem, podajesz go jako argument `split`. Każdy element zamieniam przez `int` i dodaję do listy `liczby_wiersz`, a gotową listę wiersza dodaję do `macierz`. Wynikiem jest lista list, czyli tablica dwuwymiarowa.

W `pobierz_dane6_2` zagnieżdżone wyrażenie listowe robi to samo w jednej linii, a `return` stoi wewnątrz bloku `with`. Oba miejsca na `return` są poprawne, bo `with` zamyka plik przy każdym wyjściu z bloku, także przez `return`. Różnica pojawiłaby się dopiero przy obiektach leniwych, np. generatorach. Tutaj zwracana lista jest gotowa przed wyjściem z bloku, więc ten problem nie występuje.

W pozostałych funkcjach wynik tworzę w bloku `with`, a zwracam poza nim. Niektórzy robią tak celowo, żeby podkreślić, że wynik nie zależy od pliku i jest tylko wypełniony jego danymi. Warto trzymać się jednej konwencji.

### Liczba i napis w wierszu, `namedtuple` (`pobierz_dane7`)

```python
from collections import namedtuple

Para = namedtuple("Para", "liczba, tekst")
```

```python
def konwersja_do_pary(wiersz: str) -> Para:
    liczba_str, tekst = wiersz.split()
    return Para(int(liczba_str), tekst)

def pobierz_dane7(nazwa: str) -> list[Para]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        pary = [konwersja_do_pary(wiersz) for wiersz in plik if wiersz.strip()]
    return pary
```

Typ `Para` opisuje dane z jednego wiersza. Pola mają nazwy `liczba` i `tekst`, więc w dalszym kodzie odwołujesz się do nich po nazwie, a nie po indeksie. Taki zapis jest czytelniejszy. Podobny typ możesz przygotować, gdy w wierszu są np. trzy liczby.

Funkcja pomocnicza `konwersja_do_pary` rozbija wiersz po spacji, zamienia liczbę na `int` i tworzy obiekt `Para`. Dzięki niej wyrażenie listowe w `pobierz_dane7` jest krótkie.

### Separator inny niż spacja, zwykłe krotki (`pobierz_dane8`)

```python
def konwersja_do_liczb(wiersz: str) -> tuple[int, int]:
    pierwsza, druga = wiersz.split(",")
    return int(pierwsza), int(druga)

def pobierz_dane8(nazwa: str) -> list[tuple[int, int]]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        liczby = [konwersja_do_liczb(wiersz) for wiersz in plik if wiersz.strip()]
    return liczby
```

Tutaj liczby oddziela przecinek, dlatego wywołuję `split(",")`. Wiersz trafia do zwykłej dwuelementowej krotki, bez `namedtuple`. Funkcja pomocnicza przetwarza jeden wiersz, więc szybko dostajesz dane w takiej postaci, jakiej potrzebujesz.

### Zapis odpowiedzi do pliku (`zapisz`)

```python
def zapisz(nazwa: str, zawartosc: str) -> None:
    with open(nazwa, "w", encoding="utf-8") as plik:
        plik.write(zawartosc)
```

```python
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
```

Zapis wygląda podobnie jak odczyt. Używam bloku `with` i funkcji `open`, ale z trybem `"w"`, czyli zapisem. Tryb `"w"` tworzy plik albo nadpisuje jego dotychczasową zawartość. Na obiekcie `plik` wywołuję metodę `write`. Po wyjściu z bloku plik się zamyka.

Najpierw przygotowuję całą zawartość jako jeden napis o takiej postaci, jakiej wymaga zadanie, a dopiero potem zapisuję go do pliku. Zmienne `wynik_4_1`, `wynik_4_2_a`, `wynik_4_2_b` i `wynik_4_3` udają wyniki kolejnych podpunktów. Odpowiedź buduję wielowierszowym f-stringiem. Każdą odpowiedź poprzedza numer zadania, tak jak w typowym poleceniu maturalnym. Między zadaniami jest pusty wiersz dla czytelności.

- `join` działa tylko na liście napisów. Dlatego liczby z listy `wynik_4_2_a` zamieniam na napisy wyrażeniem `[str(e) for e in wynik_4_2_a]`. Bez tego program zgłasza błąd.
- `:.2f` wypisuje liczbę zmiennoprzecinkową z dwoma miejscami po przecinku.
- Znak nowego wiersza tuż po otwierających `"""` albo przed zamykającymi `"""` staje się częścią napisu. W nagraniu pusty wiersz na początku pliku wynikowego pojawił się właśnie z tego powodu. Plik wynikowy musi być jeden do jednego zgodny z formatem z treści zadania.

Napis do zapisania możesz zbudować też inaczej, np. zbierać komunikaty w liście podczas działania programu i na koniec połączyć je metodą `join`. Dokumentacja opisuje również inne metody zapisu, np. `writelines`. Zapis jednego napisu jest najbardziej uniwersalny, bo napis da się zbudować z dowolnych danych.

## Wyniki

Najpierw program wypisuje całą zawartość pliku `dane1.txt`, razem z pustym wierszem. Dalej w konsoli pojawia się:

```
['JHSGHSGSDGHGDSH', 'KJSHSJAHJKSH', 'IUSIOUDAIOSUD']
JHSGHSGSDGHGDSH
KJSHSJAHJKSH
['JHSGHSGSDGHGDSH', 'KJSHSJAHJKSH', 'KJASDAHJKSH', 'KJSHSDAADJKSH']
[12, 7, 45, 3, 28]
95
[12, 7, 45, 3, 28]
95
[12, 32, 34, 54, 32] -> 164
[11, 87, 76, 22, 11] -> 207
[98, 76, 56, 54, 57] -> 341

[12, 32, 34, 54, 32] -> 164
[11, 87, 76, 22, 11] -> 207
[98, 76, 56, 54, 57] -> 341
Para(liczba=12, tekst='IOSUDIOSUD')
Para(liczba=32, tekst='OSIDUIOSDUSD')
Para(liczba=14, tekst='HJKHFJKHFJHF')
(12, 13)
(32, 33)
(14, 15)
```

Obie wersje wczytywania liczb i obie wersje wczytywania macierzy dają te same wyniki. Sumy potwierdzają, że konwersja na liczby się udała.

Do pliku `wynik4_1.txt` trafia:

```
4.1
13

4.2
a. 10, 20, 30
b. 12.30

4.3
tak
```

## Uwagi implementacyjne

Na maturze napisz osobną funkcję do pobierania danych. Niech zwraca dane w takiej postaci, jakiej potrzebujesz w dalszych podpunktach. Po jej wywołaniu sprawdź, czy dane zgadzają się z zawartością pliku, i zamknij temat wczytywania. Podział na funkcje pozwala też sprawdzać osobno kolejne etapy rozwiązania.

Kod nie sprawdza, czy wiersze mają poprawny format. Na maturze struktura pliku jest jasno opisana w treści zadania i zagwarantowana. Zdarzały się błędne dane w plikach, ale takie zadania najczęściej anulowano. Warunek `if wiersz.strip()` chroni tylko przed przypadkowym pustym wierszem, np. na końcu pliku.

Pliki maturalne zwykle zawierają tylko cyfry i litery alfabetu łacińskiego. Parametr `encoding="utf-8"` zapewnia obsługę także innych znaków, np. polskich liter. W najnowszych wersjach Pythona to ustawienie może być domyślne, dlatego warto sprawdzić, jak działa twoja wersja.

`namedtuple` polecam, gdy wiersz jest bardziej złożony, np. ma trzy elementy albo łączy liczbę z napisem. Zwykła krotka, jak w `pobierz_dane8`, też jest poprawna.

Wszystkie nazwy w kodzie są po polsku, łącznie z typem `Para`, żeby w całym pliku stosować jeden język.