[Polski](README.md) · **English**

---

# Computer Science Matura, extended level - Python course, part 11. "Text files"

> ### 🎬 Video walkthrough
> You can find a full step-by-step walkthrough of this part of the course on my YouTube channel:
> **[YouTube video link](https://youtu.be/Yi7sEBCWaHk)**
>
> In the video I show how to read data from a text file in several ways, how to turn it into numbers, matrices, tuples and `namedtuple` objects, and how to write answers to an output file.

---

## Description

This is the last part of the Python course for students preparing for the Polish Matura exam in computer science at the extended level. It covers working with text files.

Every computer science Matura includes a task where you write a program that reads data from a file and then analyses and processes it. Answers to the tasks solved in Python are written to a text file at the end. That is why reading and writing files is something you have to master before the exam.

In the file `app-11-pliki.py` I show:

- reading the whole file as a single string,
- reading the file as a list of lines, removing newline characters and empty lines,
- reading a chosen number of lines with the `readline` method,
- going through the file line by line in a `for` loop,
- reading numbers, one per line,
- reading a matrix, that is several numbers on each line,
- reading lines with a number and a string into a `namedtuple`,
- reading comma-separated pairs of numbers into plain tuples,
- writing answers to an output file in the format required by the task.

I read the numbers and the matrix in two versions: with a classic `for` loop and with a list comprehension.

## Requirements

- Python 3.10 or newer for the whole repository, because `app-4-instrukcje-warunkowe.py` uses the `match` statement
- `app-11-pliki.py` on its own works from Python 3.9, because its function signatures use type annotations such as `list[str]` and `tuple[str, str]`
- No external dependencies, only the standard library is used (`collections`, `random`, `math`, `string`)

## Running

```bash
git clone https://github.com/kmprograms/matura-kurs-python-11-pliki
cd matura-kurs-python-11-pliki
python app-11-pliki.py
```

The program opens files by name only, e.g. `"dane1.txt"`, so run it from the repository directory. That way Python finds the data files. The program prints the loaded data to the console and writes sample answers to `wynik4_1.txt`.

You run the files from the earlier parts of the course the same way.

## Project structure

| File | Description |
| --- | --- |
| `app-1-pierwszy-program-zmienne.py` | Earlier part of the course: first program, variables, f-strings, arithmetic operators, type conversion |
| `app-2-liczby-calkowite.py` | Earlier part of the course: integer operations, parity and divisibility, comparison operators and logical operators, digits of a number |
| `app-3-pozyskiwanie-danych-systemy-liczbowe-float.py` | Earlier part of the course: `input`, the `random` module, number systems, bitwise operations, the `math` module |
| `app-4-instrukcje-warunkowe.py` | Earlier part of the course: `if`, `elif`, `else`, conditional expression, `match` |
| `app-5-petle.py` | Earlier part of the course: `while`, `for`, `range`, `break`, `continue`, nested loops |
| `app-6-funkcje.py` | Earlier part of the course: functions, parameters and arguments, default values, `return`, returning several values |
| `app-7-kontenery-listy.py` | Earlier part of the course: lists, slices, sorting, two-dimensional lists, list comprehensions and generator expressions |
| `app-8-kontenery-tuple.py` | Earlier part of the course: tuples and `namedtuple` |
| `app-9-kontenery-dict.py` | Earlier part of the course: dictionaries, `Counter`, `defaultdict`, sets, `deque` |
| `app-10-napisy.py` | Earlier part of the course: strings, their methods, `split`, `join`, the `string` module |
| `app-11-pliki.py` | Code from this video: reading data from text files and writing answers to a file |
| `dane1.txt` | Four lines of text, one of them empty. Data for `pobierz_dane1` |
| `dane2.txt` | Same content as `dane1.txt`. Data for `pobierz_dane2` |
| `dane3.txt` | Two lines of text. Data for `pobierz_dane3` |
| `dane4.txt` | Four lines of text with one empty line between them. Data for `pobierz_dane4` |
| `dane5.txt` | Integers, one per line. Data for `pobierz_dane5_1` and `pobierz_dane5_2` |
| `dane6.txt` | Three lines with five space-separated numbers each. Data for `pobierz_dane6_1` and `pobierz_dane6_2` |
| `dane7.txt` | Each line holds a number and a string separated by a space. Data for `pobierz_dane7` |
| `dane8.txt` | Each line holds two numbers separated by a comma. Data for `pobierz_dane8` |
| `wynik4_1.txt` | Output file created by the `zapisz` function in `app-11-pliki.py` |
| `wynik4.txt` | Output file from the video, with the same content as `wynik4_1.txt`. The current version of the code writes the answers to `wynik4_1.txt` |
| `wynik4_2.txt` | Empty file, not referenced by the code |

## Topics covered and approach

### Reading the whole file (`pobierz_dane1`)

```python
def pobierz_dane1(nazwa: str) -> str:
    with open(nazwa, "r", encoding="utf-8") as plik:
        zawartosc = plik.read()
    return zawartosc
```

I open the file in a `with` block using the `open` function. I pass the file name, the mode `"r"`, which means reading, and the `utf-8` encoding. The `plik` object represents the connection to the file and I read data through it.

The `read` method returns the whole content of the file as one string. It is useful when the file has a single line or a text that has to be analysed as a whole. This string also contains newline characters, so keep them in mind during further analysis.

After leaving the `with` block the file is closed automatically, even if an error occurs. There is no need to call `close`. This is good practice in Python.

I pass the file name as a function argument, because that is how you will usually do it in your own solutions.

### List of lines (`pobierz_dane2`)

```python
def pobierz_dane2(nazwa: str) -> list[str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        # zawartosc = plik.readlines()
        # zawartosc = plik.read().splitlines()
        zawartosc = [wiersz.strip() for wiersz in plik.readlines() if wiersz.strip()]
    return zawartosc
```

The `readlines` method returns a list where each element is one line of the file. Lines end with the newline character `\n`. The exception is the last line if there is no newline after it. An empty line in the file gives an element that consists only of `\n`.

In the list comprehension I call `strip`, which removes whitespace from the beginning and the end of the line. The condition `if wiersz.strip()` drops lines that become an empty string once the whitespace is removed.

Another option is `plik.read().splitlines()`. It returns a list of lines without newline characters, but empty lines stay in it. To remove them, a list comprehension with the same condition is enough.

### Selected lines (`pobierz_dane3`)

```python
def pobierz_dane3(nazwa: str) -> tuple[str, str]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        pierwszy = plik.readline().strip()
        drugi = plik.readline().strip()
    return pierwszy, drugi
```

The `readline` method reads the next single line. Two calls give the first two lines of the file. It has happened on the Matura that a file had exactly two lines and you had to read exactly those. Without `strip` the strings would contain a newline character and `print` would output extra empty lines.

The function returns a tuple, which I unpack in `main` into the variables `dane3_pierwszy` and `dane3_drugi`.

### Line by line in a `for` loop (`pobierz_dane4`)

```python
def pobierz_dane4(nazwa: str) -> list[str]:
    wiersze: list[str] = []
    with open(nazwa, "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if wiersz.strip():
                wiersze.append(wiersz.strip())
    return wiersze
```

The `plik` object is iterable. In each iteration of the `for` loop I get the next line. This approach is useful when you do not want to build a list right away and prefer to make decisions based on successive lines. Here non-empty lines go into the `wiersze` list after `strip`.

Which approach you choose depends on the specific data file and on what you need in the task.

### Numbers, one per line (`pobierz_dane5_1`, `pobierz_dane5_2`)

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

I convert each line to a number with `int`. The `int` function handles a newline character at the end of the string, so `strip` is not needed before the conversion. The condition `if wiersz.strip()` stays, because it drops an empty line at the end of the file, which often happens on the Matura.

The second version does the same with a list comprehension. There is less code and it is quicker to write.

In `main` I add up the loaded numbers with `sum`. It is a quick way to check that the conversion to numbers worked.

### A matrix, several numbers per line (`pobierz_dane6_1`, `pobierz_dane6_2`)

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

The `split()` method without an argument splits the line on whitespace, here on spaces. If the numbers were separated by another character, e.g. a comma, you pass it as the argument of `split`. I convert each element with `int` and add it to the `liczby_wiersz` list, then I add the finished row list to `macierz`. The result is a list of lists, that is a two-dimensional array.

In `pobierz_dane6_2` a nested list comprehension does the same in one line, and `return` is placed inside the `with` block. Both places for `return` are correct, because `with` closes the file on every exit from the block, including `return`. A difference would only appear with lazy objects, e.g. generators. Here the returned list is complete before leaving the block, so this problem does not occur.

In the other functions I build the result inside the `with` block and return it outside. Some people do this on purpose to stress that the result does not depend on the file and is only filled with its data. It is worth sticking to one convention.

### A number and a string per line, `namedtuple` (`pobierz_dane7`)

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

The `Para` type describes the data from one line. Its fields are named `liczba` and `tekst`, so later in the code you refer to them by name rather than by index. This is easier to read. You can prepare a similar type when a line contains, e.g., three numbers.

The helper function `konwersja_do_pary` splits the line on the space, converts the number to `int` and creates a `Para` object. Thanks to it the list comprehension in `pobierz_dane7` stays short.

### A separator other than a space, plain tuples (`pobierz_dane8`)

```python
def konwersja_do_liczb(wiersz: str) -> tuple[int, int]:
    pierwsza, druga = wiersz.split(",")
    return int(pierwsza), int(druga)

def pobierz_dane8(nazwa: str) -> list[tuple[int, int]]:
    with open(nazwa, "r", encoding="utf-8") as plik:
        liczby = [konwersja_do_liczb(wiersz) for wiersz in plik if wiersz.strip()]
    return liczby
```

Here the numbers are separated by a comma, so I call `split(",")`. The line goes into a plain two-element tuple, without `namedtuple`. The helper function processes a single line, so you quickly get the data in the form you need.

### Writing answers to a file (`zapisz`)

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

Writing looks similar to reading. I use a `with` block and the `open` function, but with the `"w"` mode, which means writing. The `"w"` mode creates the file or overwrites its existing content. On the `plik` object I call the `write` method. After leaving the block the file is closed.

First I prepare the whole content as one string in the form the task requires, and only then I write it to the file. The variables `wynik_4_1`, `wynik_4_2_a`, `wynik_4_2_b` and `wynik_4_3` stand in for the results of individual subtasks. I build the answer with a multi-line f-string. Each answer is preceded by the task number, as in a typical Matura instruction. There is an empty line between tasks for readability.

- `join` works only on a list of strings. That is why I convert the numbers from `wynik_4_2_a` to strings with `[str(e) for e in wynik_4_2_a]`. Without it the program raises an error.
- `:.2f` prints a floating-point number with two decimal places.
- A newline right after the opening `"""` or right before the closing `"""` becomes part of the string. In the video, an empty line at the beginning of the output file appeared for exactly this reason. The output file must match the format from the task description one to one.

You can also build the string differently, e.g. collect messages in a list while the program runs and join them with `join` at the end. The documentation also describes other ways of writing, e.g. the `writelines` method. Writing a single string is the most universal approach, because a string can be built from any data.

## Results

First the program prints the whole content of `dane1.txt`, including the empty line. Then the console shows:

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

Both versions of reading numbers and both versions of reading the matrix give the same results. The sums confirm that the conversion to numbers worked.

The file `wynik4_1.txt` receives:

```
4.1
13

4.2
a. 10, 20, 30
b. 12.30

4.3
tak
```

## Implementation notes

On the Matura, write a separate function for reading the data. Make it return the data in the form you need in the later subtasks. After calling it, check that the data matches the file content and close the topic of loading. Splitting the code into functions also lets you test each stage of the solution separately.

The code does not check whether lines have the correct format. On the Matura the file structure is clearly described in the task and guaranteed. There have been cases of incorrect data in the files, but such tasks were usually cancelled. The condition `if wiersz.strip()` only protects against an accidental empty line, e.g. at the end of the file.

Matura files usually contain only digits and letters of the Latin alphabet. The `encoding="utf-8"` parameter also supports other characters, e.g. Polish letters. In the newest Python versions this setting may be the default, so it is worth checking how your version behaves.

I recommend `namedtuple` when a line is more complex, e.g. has three elements or combines a number with a string. A plain tuple, as in `pobierz_dane8`, is also correct.

All names in the code are in Polish, including the `Para` type, so that the whole file uses one language.