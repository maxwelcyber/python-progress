# Python Progress 🐍

Welcome to my Python learning repository! This repo tracks my hands-on progress in PyCharm as I build my Python foundation step by step—starting from printing my first lines and working with variables, all the way to handling user errors and building interactive terminal games.

---

## Why This Journey Has Been Interesting

What makes learning Python fun here is watching each small concept immediately unlock something interactive:

1. **From Static Output to Real Interaction:** It started with simple `print()` statements and variable assignments, then quickly turned into scripts that ask questions (`input()`), convert data types, and calculate real values like ages and weight conversions.
2. **Making Code Smarter with Logic:** Learning string slicing, f-strings, math helpers (`round`, `abs`, `math.floor`, `math.ceil`), and `if / elif / else` branching turned plain scripts into practical calculators—including custom Naira discount logic for phones, cars, and bags.
3. **Leveling Up into Loops, Error Handling & Games:** Combining `while` loops with `try / except ValueError` was a turning point. Instead of crashing on bad input, my scripts could catch mistakes, guide the user, and keep running—which led directly to building playable CLI games like a **Number Guessing Game** and a **Multi-Stage Trivia Game**!

---

## Repository Breakdown

| Folder | Focus | Highlights & Scripts |
| :--- | :--- | :--- |
| [`1. Pract. && Assignemt/`](./1.%20Pract.%20&&%20Assignemt) | Variables, `input()`, type casting | `test.py` – `test-4.py`: basic output, user prompts, birth-year age calculator, lbs-to-kg conversion |
| [`2. Int. Count/`](./2.%20Int.%20Count) | Multi-line strings & slicing | `test-5.py`: quote handling, triple-quoted email templates, string indexing & slices |
| [`3. Formatted strings/`](./3.%20Formatted%20strings) | f-strings, string methods & math | `test-6.py` – `test-8.py`: f-strings, `.upper()`/`.lower()`/`.find()`/`.replace()`, `in`, `//`, `**=`, `round()`, `abs()` |
| [`4. IF statements/`](./4.%20IF%20statements) | Conditional branching | `test-9.py` – `test-13.py`: boolean checks, tiered `if/elif/else` discount calculators using `math.floor()` & `math.ceil()` |
| [`5. Operators/`](./5.%20Operators) | Logical & comparison operators, intro to loops | `test-14.py`, `test-15.py`, `test-18.py`: `and`/`or` logic, temperature checks, first `while` counter loop |
| [`Porgrams/`](./Porgrams) | Mini-programs & CLI games | `test-16.py` – `test-21.py`: username length validator, Lbs/Kg converter, Guessing Game, and multi-stage interactive Quiz Games |

---

## Featured Programs & Games (`Porgrams/`)

- **Username Length Validator (`test-16.py`):** Enforces min/max character limits (`10`–`30` characters) using `len(input(...))`.
- **Interactive Weight Converter (`test-17.py`):** Converts between pounds (`L`) and kilograms (`K`) with case-insensitive `.upper()` handling.
- **Number Guessing Game (`test-19.py`):** Gives the player up to 5 attempts to guess the secret number, using `while`, `break`, `continue`, and `try/except ValueError` so non-numeric inputs don't crash the game.
- **Interactive CLI Trivia Game v1 (`test-20.py`):** A command-driven game loop (`start`, `continue`, `next`, `help`, `quit`) featuring nested `while True` retry loops, input validation, and geography trivia.
- **Expanded 5-Stage CLI Trivia Game v2 (`test-21.py`):** Builds on `test-20.py` with 5 multi-stage questions mixing numeric `try/except ValueError` validation, multiple-choice prompts, and case-insensitive substring matching (`"tinubu" in qst4`, `"trump" in qst5`).

---

## Next Milestones

- [ ] **`for` loops & `range()`** for cleaner iteration
- [ ] **Lists, tuples, and dictionaries** (e.g., storing trivia questions in a list of dictionaries instead of separate loops)
- [ ] **Functions (`def`, parameters, `return`)** to keep validation and game logic reusable
- [ ] **Code cleanup & refactoring** across earlier practice scripts

---

*Built and practiced in PyCharm by [@maxwelcyber](https://github.com/maxwelcyber).*
