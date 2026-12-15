"""Q2: Library Membership & Borrowing System (interactive console program)."""
from abc import ABC, abstractmethod

STUDENT_LIMIT = 2
FACULTY_LIMIT = 5


# ---------- exceptions ----------

class LibraryError(Exception):
    """Base class for all library errors."""


class DuplicateBorrowError(LibraryError):
    pass


class BorrowLimitExceededError(LibraryError):
    pass


class BookNotBorrowedError(LibraryError):
    pass


class DuplicateMemberError(LibraryError):
    pass


class MemberNotFoundError(LibraryError):
    pass


# ---------- abstraction ----------

class BorrowingPolicy(ABC):
    @abstractmethod
    def borrowing_limit(self) -> int:
        """Maximum number of books this kind of member may hold."""


# ---------- members ----------

class LibraryMember(BorrowingPolicy):
    MEMBER_TYPE = "Member"

    def __init__(self, member_id: str, name: str):
        member_id, name = member_id.strip(), name.strip()
        if not member_id or not name:
            raise ValueError("Member ID and name cannot be empty.")
        self._member_id = member_id
        self._name = name
        self._borrowed_books: list[str] = []   # keeps borrow order for display
        self._borrowed_keys: set[str] = set()  # lower-cased titles, O(1) duplicate check

    @property
    def member_id(self) -> str:
        return self._member_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def member_type(self) -> str:
        return self.MEMBER_TYPE

    @property
    def borrowed_books(self) -> list[str]:
        """A copy, so callers cannot modify internal state."""
        return list(self._borrowed_books)

    def borrow_book(self, title: str) -> None:
        title = title.strip()
        if not title:
            raise ValueError("Book title cannot be empty.")
        key = title.lower()
        if key in self._borrowed_keys:
            raise DuplicateBorrowError("This book has already been borrowed by this member.")
        limit = self.borrowing_limit()
        if len(self._borrowed_books) >= limit:
            raise BorrowLimitExceededError(
                f"{self.member_type} borrowing limit reached (maximum {limit} books)."
            )
        self._borrowed_books.append(title)
        self._borrowed_keys.add(key)

    def return_book(self, title: str) -> str:
        """Return a book (case-insensitive); gives back the stored title."""
        key = title.strip().lower()
        if key not in self._borrowed_keys:
            raise BookNotBorrowedError("This book was not borrowed by this member.")
        for stored in self._borrowed_books:
            if stored.lower() == key:
                self._borrowed_books.remove(stored)
                break
        self._borrowed_keys.discard(key)
        return stored

    def __str__(self) -> str:
        return f"{self.member_id} - {self.name} ({self.member_type})"


class StudentMember(LibraryMember):
    MEMBER_TYPE = "Student"

    def __init__(self, member_id: str, name: str):
        super().__init__(member_id, name)

    def borrowing_limit(self) -> int:
        return STUDENT_LIMIT


class FacultyMember(LibraryMember):
    MEMBER_TYPE = "Faculty"

    def __init__(self, member_id: str, name: str):
        super().__init__(member_id, name)

    def borrowing_limit(self) -> int:
        return FACULTY_LIMIT


# ---------- library ----------

class Library:
    def __init__(self):
        self._members: dict[str, LibraryMember] = {}

    def add_member(self, member: LibraryMember) -> None:
        if member.member_id in self._members:
            raise DuplicateMemberError(f"Member ID {member.member_id} already exists.")
        self._members[member.member_id] = member

    def get_member(self, member_id: str) -> LibraryMember:
        try:
            return self._members[member_id.strip()]
        except KeyError:
            raise MemberNotFoundError(f"No member with ID {member_id.strip()!r}.") from None

    def members(self) -> list[LibraryMember]:
        return list(self._members.values())


# ---------- interactive menu ----------

MENU = """
=== Library Menu ===
1. Add member
2. Borrow a book
3. Return a book
4. Show member
5. List all members and limits
0. Exit"""

MEMBER_CLASSES = {"S": StudentMember, "F": FacultyMember}


def _add_member(library: Library) -> None:
    kind = input("Member type (S = Student, F = Faculty): ").strip().upper()
    if kind not in MEMBER_CLASSES:
        raise ValueError("Member type must be S or F.")
    member_id = input("Member ID: ")
    name = input("Name: ")
    member = MEMBER_CLASSES[kind](member_id, name)
    library.add_member(member)
    print(f"Added member: {member}")


def _borrow(library: Library) -> None:
    member = library.get_member(input("Member ID: "))
    title = input("Book title: ")
    try:
        member.borrow_book(title)
        print(f"Borrowed successfully: {title.strip()}")
    except LibraryError as exc:
        print(f"Error: {exc}")
    finally:
        print(f"Current borrowed books: {member.borrowed_books}")


def _return(library: Library) -> None:
    member = library.get_member(input("Member ID: "))
    title = input("Book title: ")
    try:
        print(f"Returned successfully: {member.return_book(title)}")
    except LibraryError as exc:
        print(f"Error: {exc}")
    finally:
        print(f"Current borrowed books: {member.borrowed_books}")


def _show(library: Library) -> None:
    member = library.get_member(input("Member ID: "))
    print(f"Member: {member}")
    print(f"Current borrowed books: {member.borrowed_books}")


def _list_all(library: Library) -> None:
    members = library.members()
    if not members:
        print("No members yet.")
    for m in members:  # polymorphic call, no isinstance checks
        print(f"{m} - limit {m.borrowing_limit()}, borrowed {len(m.borrowed_books)}")


ACTIONS = {"1": _add_member, "2": _borrow, "3": _return, "4": _show, "5": _list_all}


def main() -> None:
    library = Library()
    try:
        while True:
            print(MENU)
            choice = input("Choose an option: ").strip()
            if choice == "0":
                break
            action = ACTIONS.get(choice)
            if action is None:
                print("Error: invalid option.")
                continue
            try:
                action(library)
            except (LibraryError, ValueError) as exc:
                print(f"Error: {exc}")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye.")


if __name__ == "__main__":
    main()
