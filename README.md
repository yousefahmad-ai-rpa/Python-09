# 42 Amman Discovery Piscine — Python Module 9

Four exercises on using Python dictionaries to format names, filter records, calculate averages, and sort nested data. The scripts use Python 3 and include Arabic comments that explain the code. No packages need to be installed.

## Project structure

| Exercise | Script | Function | What it does |
| --- | --- | --- | --- |
| 00 — Your Namebook | [your_namebook.py](module9/ex00/your_namebook.py) | `array_of_names()` | Combines first and last names into a list and capitalizes each name. |
| 01 — Family Affairs | [family_affairs.py](module9/ex01/family_affairs.py) | `find_the_redheads()` | Uses `filter()` to select names whose hair color is `red`, then returns a list. |
| 02 — Help Your Professor | [help_your_professor.py](module9/ex02/help_your_professor.py) | `average()` | Returns the sum of the scores divided by the number of students. |
| 03 — Persons of Interest | [persons_of_interest.py](module9/ex03/persons_of_interest.py) | `famous_births()` | Sorts nested records by birth year and prints one line per person. |

## Run on Windows

Extract the ZIP and open PowerShell in its `discovery_piscine` folder. The scripts use the example data from the exercise sheet.

### Exercise 00 — Your Namebook

```powershell
python .\module9\ex00\your_namebook.py
```

```text
['Jean Valjean', 'Grace Hopper', 'Xavier Niel', 'Fifi Brindacier']
```

`items()` yields each first-name and last-name pair. `capitalize()` formats the two names before the function combines them.

### Exercise 01 — Family Affairs

```powershell
python .\module9\ex01\family_affairs.py
```

```text
['florian', 'david', 'franck']
```

`filter()` keeps names that satisfy the color check. `list()` collects those names into the returned list.

### Exercise 02 — Help Your Professor

```powershell
python .\module9\ex02\help_your_professor.py
```

```text
Average for class 3B: 12.5.
Average for class 3C: 13.25.
```

The function adds the scores from `values()` and divides by the number of dictionary entries. Calls with an empty dictionary raise `ValueError` because the mean requires at least one score.

### Exercise 03 — Persons of Interest

```powershell
python .\module9\ex03\persons_of_interest.py
```

```text
Ada Lovelace is a great scientist born in 1815.
Lise Meitner is a great scientist born in 1878.
Cecila Payne is a great scientist born in 1900.
Grace Hopper is a great scientist born in 1906.
```

Each nested record contains `name` and `date_of_birth`. The sort key converts each year to an integer so that `sorted()` compares years numerically.

## Linux submission

Place the `discovery_piscine` folder in your home directory. Use Bash to run the scripts directly.

```bash
cd ~/discovery_piscine/module9
chmod +x ex00/your_namebook.py ex01/family_affairs.py ex02/help_your_professor.py ex03/persons_of_interest.py
./ex00/your_namebook.py
./ex01/family_affairs.py
./ex02/help_your_professor.py
./ex03/persons_of_interest.py
```

The `module9` submission directory contains the requested Python files in `ex00` through `ex03`. Keep this README beside the `module9` folder so the relative links resolve on GitHub.
