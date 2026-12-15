import pytest

import score_analyzer as sa


@pytest.mark.parametrize("avg,grade", [
    (100, "A"), (90, "A"), (89.67, "B"), (75, "B"), (74.99, "C"), (60, "C"),
    (59.99, "D"), (40, "D"), (39.99, "Needs Improvement"), (0, "Needs Improvement"),
])
def test_grade_boundaries(avg, grade):
    assert sa.assign_grade(avg) == grade


@pytest.mark.parametrize("raw", ["abc", "", "  ", "-1", "100.1", "nan", "inf"])
def test_parse_score_rejects_invalid(raw):
    with pytest.raises(ValueError):
        sa.parse_score(raw)


def test_parse_score_valid():
    assert sa.parse_score(" 85 ") == 85
    assert sa.parse_score("0") == 0 and sa.parse_score("100") == 100
    assert sa.parse_score("72.5") == 72.5


def test_format_name():
    assert sa.format_name("  aNANYA ") == "Ananya"
    with pytest.raises(ValueError):
        sa.format_name("   ")


def test_averages():
    assert sa.calculate_average((85, 90, 80)) == 85
    assert sa.average_of(10, 20, 25) == 18.33
    assert sa.average_of(10, 20, 25, precision=0) == 18
    with pytest.raises(ValueError):
        sa.average_of()


def test_qualification_separate_from_grade():
    assert sa.is_qualified(85) and not sa.is_qualified(40)
    assert sa.assign_grade(40) == "D"


def run_main(monkeypatch, capsys, inputs):
    it = iter(inputs)
    def fake_input(_=""):
        try:
            return next(it)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", fake_input)
    sa.main()
    return capsys.readouterr().out


def test_sample_case(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["1", "Ananya", "85", "90", "80"])
    assert "Learner: Ananya\nScores: (85, 90, 80)\nAverage: 85.00\nGrade: B\nResult: Qualified" in out


def test_additional_case_and_summary(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["2", "Ananya", "85", "90", "80", "ravi", "35", "40", "45"])
    assert "Average: 40.00\nGrade: D\nResult: Not qualified (average below 60)" in out
    assert "Ravi: average 40.00, grade D" in out
    assert "Learners with average >= 60: 1 of 2" in out


def test_reprompts_on_invalid(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["x", "1", "", "Ana", "abc", "101", "50", "60", "70"])
    assert out.count("Invalid input") == 4
    assert "Average: 60.00" in out


def test_eof_exits_cleanly(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["1", "Ana"])
    assert "Input cancelled." in out
