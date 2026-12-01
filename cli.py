"""Command-line interface for the expense tracker.

Usage:
    python cli.py add 12.5 food
    python cli.py list
    python cli.py total food
    python cli.py categories
"""
import argparse
import sys

from db import DEFAULT_DB, connect, db_total_for, load_expenses, save_expense
from expenses import categories


def build_parser():
    parser = argparse.ArgumentParser(description="Simple expense tracker")
    parser.add_argument(
        "--db", default=DEFAULT_DB, help=f"database file (default: {DEFAULT_DB})"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add an expense")
    add.add_argument("amount", type=float)
    add.add_argument("category")

    sub.add_parser("list", help="list all expenses")

    total = sub.add_parser("total", help="total spent in a category")
    total.add_argument("category")

    sub.add_parser("categories", help="list categories in use")
    return parser


def main(argv=None, out=None):
    out = out or sys.stdout
    args = build_parser().parse_args(argv)
    conn = connect(args.db)
    try:
        if args.command == "add":
            try:
                save_expense(conn, args.amount, args.category)
            except ValueError as e:
                print(f"Error: {e}", file=sys.stderr)
                return 1
            print(f"Added {args.amount:.2f} to {args.category}", file=out)
        elif args.command == "list":
            expenses = load_expenses(conn)
            if not expenses:
                print("No expenses yet.", file=out)
            for i, e in enumerate(expenses, 1):
                print(f"{i}. {e['amount']:.2f}  {e['category']}", file=out)
        elif args.command == "total":
            print(f"{db_total_for(conn, args.category):.2f}", file=out)
        elif args.command == "categories":
            for c in categories(load_expenses(conn)):
                print(c, file=out)
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
