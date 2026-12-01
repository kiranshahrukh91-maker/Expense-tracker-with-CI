# Expense tracker with CI

A simple expense tracker with continuous integration.

## Usage

```python
from expenses import add_expense, total_for

expenses = []
add_expense(expenses, 12.5, "food")
print(total_for(expenses, "food"))  # 12.5
```

## Command line

```
python cli.py add 12.5 food     # add an expense
python cli.py list              # list all expenses
python cli.py total food        # total for a category
python cli.py categories        # categories in use
python cli.py --db my.db list   # use a different database file
```

Data is stored in `expenses.db` (SQLite) in the current folder.
