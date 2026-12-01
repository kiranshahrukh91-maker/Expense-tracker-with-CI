from cli import main


def run(db, *args, capsys):
    code = main(["--db", str(db), *args])
    return code, capsys.readouterr()


def test_add_then_list_and_total(tmp_path, capsys):
    db = tmp_path / "e.db"
    assert run(db, "add", "12.5", "food", capsys=capsys)[0] == 0
    run(db, "add", "7.5", "food", capsys=capsys)
    run(db, "add", "40", "travel", capsys=capsys)

    _, cap = run(db, "list", capsys=capsys)
    assert "1. 12.50  food" in cap.out
    assert "3. 40.00  travel" in cap.out

    _, cap = run(db, "total", "food", capsys=capsys)
    assert cap.out.strip() == "20.00"


def test_categories_sorted(tmp_path, capsys):
    db = tmp_path / "e.db"
    run(db, "add", "1", "travel", capsys=capsys)
    run(db, "add", "1", "food", capsys=capsys)
    _, cap = run(db, "categories", capsys=capsys)
    assert cap.out.split() == ["food", "travel"]


def test_invalid_amount_returns_error(tmp_path, capsys):
    db = tmp_path / "e.db"
    code, cap = run(db, "add", "-5", "food", capsys=capsys)
    assert code == 1
    assert "Amount must be more than 0" in cap.err
    _, cap = run(db, "list", capsys=capsys)
    assert "No expenses yet." in cap.out
