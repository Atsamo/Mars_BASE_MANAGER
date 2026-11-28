"""Session 7: the interactive menu. input() is replaced by a fake keyboard."""
from marsbase import cli


def fake_keyboard(monkeypatch, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))


def test_ask_choice_retries(monkeypatch, capsys):
    fake_keyboard(monkeypatch, ["9", "water", " 2 "])
    assert cli.ask_choice("> ", ["1", "2"]) == "2"
    assert capsys.readouterr().out.count("Invalid choice") == 2


def test_ask_positive_number(monkeypatch, capsys):
    fake_keyboard(monkeypatch, ["ten", "0", "-5", " 12.5 "])
    assert cli.ask_positive_number("> ") == 12.5
    assert capsys.readouterr().out.count("positive number") == 3


def test_main_quits(monkeypatch, capsys):
    fake_keyboard(monkeypatch, ["42", "1", "8"])
    cli.main()
    out = capsys.readouterr().out
    assert "MARS BASE MANAGER" in out and "Invalid choice" in out and "Amina Diallo" in out


def test_main_survives_errors(monkeypatch, capsys):
    fake_keyboard(monkeypatch, ["3", "Nobody", "8"])
    cli.main()
    assert "Error" in capsys.readouterr().out
