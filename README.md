# Simple Python Projects

This repository contains nine small, standalone command-line programs made while learning Python. Each project focuses on a different beginner-friendly idea such as input validation, loops, functions, collections, calculations, and menu-driven programs.

## Projects

- `age_cheker.py` — Validates an age from 1 to 120 and prints an age-group description.
- `Contect_Book.py` — In-memory contact book with add, view, search, update, delete, block/unblock, and favorite/unfavorite features. It validates Gmail addresses and Indian mobile numbers.
- `Gradebool(Student Manager).py` — In-memory student and exam manager with optional subjects, marks, grades, pass/fail results, percentages, averages, rankings, class reports, and record updates.
- `number_guessing_game.py` — Chooses a number from -100 to 100 and gives the player three guesses plus up to three optional hints.
- `personal_info_collector.py` — Collects a name, age, and height, then demonstrates string formatting and a birth-year estimate.
- `shopping_cart_system.py` — In-memory shop and cart system with inventory, stock movement, totals, discounts, GST/service tax, and receipt output.
- `simple_calculator.py` — Performs addition, subtraction, multiplication, division, powers, square roots, and absolute-value calculations.
- `student_grade_calculator.py` — Stores six subject scores, calculates percentages and letter grades, and looks up student records during the current run.
- `text_analyzer.py` — Reports the first and last word plus word, character, and space counts for a sentence.

## Requirements

- Python 3.12 or newer
- Standard library only; no third-party packages are required
- A terminal such as PowerShell, Command Prompt, or Bash

## Run a project

Open a terminal in this folder and run one script at a time:

```powershell
python .\age_cheker.py
python .\Contect_Book.py
python '.\Gradebool(Student Manager).py'
python .\number_guessing_game.py
python .\personal_info_collector.py
python .\shopping_cart_system.py
python .\simple_calculator.py
python .\student_grade_calculator.py
python .\text_analyzer.py
```

Follow the prompts shown in the terminal. Filenames containing spaces or parentheses must be quoted.

## Notes

- These are educational CLI projects, not production applications.
- Contact data, student data, grades, inventory, and cart contents are kept in memory and are lost when the program exits.
- The programs do not use a database, file storage, authentication, or a graphical interface.
- Invalid input is handled differently in each script; most programs ask for a new value, while `personal_info_collector.py` expects numeric age and height input.
- The files keep their original names, including the spelling in `age_cheker.py`, `Contect_Book.py`, and `Gradebool(Student Manager).py`.
