# Simple Python Projects

A beginner-friendly portfolio of small command-line Python programs. Together, these projects practice input validation, conditionals, loops, functions, collections, random numbers, formatted output, and simple data-management workflows.

## Projects

| Project | Purpose and features | What it demonstrates |
|---|---|---|
| `age_cheker.py` | Classifies an age after validating an integer from 1 to 120. | Input validation, comparisons, and range-based logic. |
| `Contect_Book.py` | In-memory contact book with add, view, search, update, delete, block/unblock, and favorite/unfavorite actions. It validates names, Gmail addresses, Indian phone numbers, categories, and menu choices. | CRUD-style operations, validation helpers, menus, and dictionaries/lists. Data is intentionally lost when the program exits. |
| `Gradebool(Student Manager).py` | In-memory student and examination manager for students and subjects, including grades, pass/fail status, percentages, averages, rankings, class averages, and updates. | Nested data structures, calculations, sorting, and menu-driven program design. |
| `number_guessing_game.py` | Chooses a random number from -100 to 100 and gives the player three guesses, optional hints, and high/low feedback. | The `random` module, loops, branching, and game-state logic. |
| `personal_info_collector.py` | Collects a name, age, and height; shows case transformations and estimates the birth year. | String methods, numeric conversion, formatted output, and basic user interaction. |
| `shopping_cart_system.py` | In-memory inventory and cart system with add, remove, restock, view, totals, discounts, GST/service tax, and receipts. | Inventory modeling, arithmetic, validation, and receipt generation. |
| `simple_calculator.py` | Performs arithmetic, powers, square roots, and absolute values, with type detection and handling for division by zero and negative square roots. | Functions, operators, numeric types, and exception-aware validation. |
| `student_grade_calculator.py` | Accepts six subject scores, validates each score from 0 to 100, calculates a percentage and letter grade, and stores and looks up records. | Lists/dictionaries, validation, averages, and reusable calculations. |
| `text_analyzer.py` | Reports the first and last word plus counts of words, characters, and spaces, including for empty input. | String processing, counting, edge-case handling, and clear summaries. |

## Requirements

- Python 3.11 or newer
- Standard library only; no third-party packages are required
- Windows PowerShell (or another terminal that can run Python)

## Setup and Run

Open PowerShell and move into the project folder:

```powershell
cd "C:\Users\loveb\OneDrive\Desktop\here it is\simple Python project"
```

Check that Python is available:

```powershell
python --version
```

Run any project with `python` followed by its filename. Quote filenames that contain spaces or parentheses:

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

Follow each program's prompts in the terminal. Most projects are interactive menu or input exercises, so they are intended to be run one at a time.

## Known Limitations

- The contact book, student manager, shopping cart, and grade-record data are kept in memory and are not saved between runs.
- The contact book, student manager, and shopping cart contain nested-quote f-strings that may produce syntax errors on Python 3.11; they may need small quote-style corrections before running.
- `personal_info_collector.py` may raise an exception when non-numeric input is entered where a number is expected.
- These programs are learning projects and use simple CLI interfaces rather than persistent storage, authentication, or a graphical interface.

## Learning Goal

This collection is a foundation for moving from Python basics toward intermediate projects involving object-oriented design, files, APIs, and eventually data and machine-learning workflows. Each script is small enough to study, extend, and refactor as new concepts are learned.
