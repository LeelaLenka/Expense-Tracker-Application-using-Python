# Expense Tracker Application

A simple menu-driven console application, written in Python, that helps you
track daily expenses. All records are stored in a CSV file, so your data is
saved between runs and can also be opened in Excel/Google Sheets.

## Files

| File                  | Description                                              |
|------------------------|-----------------------------------------------------------|
| `expense_tracker.py`   | The main Python program.                                  |
| `expenses.csv`         | Sample data file with a few pre-filled expense records.   |
| `README.md`            | This file.                                                 |

## Requirements

- Python 3.6 or later (no external libraries needed — only the standard
  library modules `csv`, `os`, and `datetime` are used).

## How to Run

1. Make sure `expense_tracker.py` and `expenses.csv` are in the same folder.
2. Open a terminal in that folder.
3. Run:

   ```bash
   python3 expense_tracker.py
   ```

4. If `expenses.csv` is not present, the program will automatically create
   a new empty one with the correct headers on first run.

## CSV File Format

`expenses.csv` uses the following columns:

| Column   | Description                                   | Example              |
|----------|------------------------------------------------|-----------------------|
| Date     | Date of the expense (YYYY-MM-DD)               | 2026-08-07             |
| Category | Category of spending                           | Food, Travel, Bills    |
| Amount   | Amount spent (numeric)                         | 250.00                 |
| Note     | Optional note/description (can be left blank)  | Lunch with colleagues  |

Sample row:
```
2026-08-01,Food,250.0,Lunch with colleagues
```

You can edit `expenses.csv` directly in a spreadsheet program, or delete it
and let the program generate a fresh empty file with just the header row.

## Menu Options

When you run the program, you'll see:

```
========================================
           EXPENSE TRACKER
========================================
1. Add a new expense
2. View all expenses
3. View category-wise summary
4. Exit
========================================
```

1. **Add a new expense** — Prompts you for the date (press Enter to use
   today's date), category, amount, and an optional note, then saves the
   record to `expenses.csv`.
2. **View all expenses** — Displays every recorded expense in a table,
   along with the total amount spent.
3. **View category-wise summary** — Groups all expenses by category and
   shows the total spent per category, along with each category's
   percentage share of the overall total.
4. **Exit** — Closes the program.

## Input Validation & Error Handling

- **Date**: Must be in `YYYY-MM-DD` format; invalid formats are rejected
  and re-prompted. Leaving it blank defaults to today's date.
- **Category**: Cannot be empty; automatically capitalized (e.g. `food` →
  `Food`).
- **Amount**: Must be a positive number; non-numeric or negative/zero
  values are rejected and re-prompted.
- **Note**: Optional — you can simply press Enter to skip it.
- **Menu choice**: Only accepts `1`–`4`; anything else shows an error and
  re-displays the menu.
- **File errors**: If the CSV file can't be read or written (e.g. due to
  permissions issues), the program prints a clear error message instead of
  crashing.
- The program also handles unexpected errors and `Ctrl+C` (keyboard
  interrupt) gracefully, exiting with a friendly message rather than a
  stack trace.

## Notes

- All amounts are treated as decimal numbers and displayed rounded to 2
  decimal places.
- New expenses are appended to the CSV file, so existing data is never
  overwritten.
- Feel free to delete the sample `expenses.csv` and start with a clean
  file — the program will recreate it automatically.
