import pytest

import library_system as ls


def test_abstract_policy_cannot_be_instantiated():
    with pytest.raises(TypeError):
        ls.BorrowingPolicy()
    with pytest.raises(TypeError):
        ls.LibraryMember("X1", "Nobody")


def test_polymorphic_limits():
    members = [ls.StudentMember("ST101", "Ananya"), ls.FacultyMember("FC201", "Ravi")]
    assert [m.borrowing_limit() for m in members] == [2, 5]


def test_student_limit_sample():
    m = ls.StudentMember("ST101", "Ananya")
    m.borrow_book("Python Basics")
    m.borrow_book("OOP in Practice")
    with pytest.raises(ls.BorrowLimitExceededError,
                       match=r"Student borrowing limit reached \(maximum 2 books\)\."):
        m.borrow_book("Data Structures")
    assert m.borrowed_books == ["Python Basics", "OOP in Practice"]


def test_faculty_duplicate_sample_case_insensitive():
    m = ls.FacultyMember("FC201", "Ravi")
    m.borrow_book("Python Basics")
    with pytest.raises(ls.DuplicateBorrowError,
                       match="This book has already been borrowed by this member."):
        m.borrow_book("  python basics ")
    assert m.borrowed_books == ["Python Basics"]


def test_faculty_limit():
    m = ls.FacultyMember("FC201", "Ravi")
    for i in range(5):
        m.borrow_book(f"Book {i}")
    with pytest.raises(ls.BorrowLimitExceededError, match="Faculty"):
        m.borrow_book("Book 5")


def test_return_and_reborrow():
    m = ls.StudentMember("ST1", "A")
    m.borrow_book("Python Basics")
    m.borrow_book("OOP")
    assert m.return_book("PYTHON basics") == "Python Basics"
    m.borrow_book("Data Structures")
    assert m.borrowed_books == ["OOP", "Data Structures"]


def test_return_not_borrowed():
    m = ls.StudentMember("ST1", "A")
    with pytest.raises(ls.BookNotBorrowedError):
        m.return_book("Nothing")


def test_empty_title_rejected():
    with pytest.raises(ValueError):
        ls.StudentMember("ST1", "A").borrow_book("   ")


def test_read_only_properties_and_copy():
    m = ls.StudentMember("ST1", "A")
    with pytest.raises(AttributeError):
        m.name = "B"
    with pytest.raises(AttributeError):
        m.member_id = "ST2"
    m.borrow_book("X")
    m.borrowed_books.append("Hack")
    assert m.borrowed_books == ["X"]


def test_empty_member_fields_rejected():
    with pytest.raises(ValueError):
        ls.StudentMember(" ", "A")


def test_library_dict():
    lib = ls.Library()
    lib.add_member(ls.StudentMember("ST1", "A"))
    with pytest.raises(ls.DuplicateMemberError):
        lib.add_member(ls.FacultyMember("ST1", "B"))
    with pytest.raises(ls.MemberNotFoundError):
        lib.get_member("nope")
    assert lib.get_member(" ST1 ").name == "A"


def run_main(monkeypatch, capsys, inputs):
    it = iter(inputs)
    def fake_input(_=""):
        try:
            return next(it)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", fake_input)
    ls.main()
    return capsys.readouterr().out


def test_interactive_sample_1(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, [
        "1", "S", "ST101", "Ananya",
        "2", "ST101", "Python Basics",
        "2", "ST101", "OOP in Practice",
        "2", "ST101", "Data Structures",
        "0"])
    assert "Borrowed successfully: Python Basics" in out
    assert "Borrowed successfully: OOP in Practice" in out
    assert "Error: Student borrowing limit reached (maximum 2 books)." in out
    assert "Current borrowed books: ['Python Basics', 'OOP in Practice']" in out


def test_interactive_sample_2(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, [
        "1", "F", "FC201", "Ravi",
        "2", "FC201", "Python Basics",
        "2", "FC201", "Python Basics",
        "5", "0"])
    assert "Error: This book has already been borrowed by this member." in out
    assert "FC201 - Ravi (Faculty) - limit 5, borrowed 1" in out


def test_interactive_errors_do_not_crash(monkeypatch, capsys):
    out = run_main(monkeypatch, capsys, ["9", "2", "NOPE", "1", "X", "0"])
    assert "Error: invalid option." in out
    assert "Error: No member with ID 'NOPE'." in out
    assert "Error: Member type must be S or F." in out
    assert "Goodbye." in out


def test_eof_exits_cleanly(monkeypatch, capsys):
    assert "Goodbye." in run_main(monkeypatch, capsys, [])
