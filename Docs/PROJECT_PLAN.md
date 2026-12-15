# Project Plan — Python OOP Assessments

Source spec: [Projects.md](Projects.md). Status: **proposal, waiting for approval**. No application code has been written yet.

---

## Phase 1 — Requirement Analysis

### Q1: Training Score & Feedback Analyzer

**Functional requirements**
| # | Requirement | Rubric |
|---|---|---|
| F1 | Read learner name and 3 scores (Python, OOP, Problem-solving) | 5 |
| F2 | Convert each score to a number and check it is between 0 and 100 | 5 |
| F3 | `calculate_average(scores)` | 5 |
| F4 | A second function that takes `*args` scores, with a default argument | 5 |
| F5 | Store scores in a tuple or list; format the name with slicing or string methods; print the summary with an f-string | 6 |
| F6 | Grade bands with if/elif/else: A 90–100, B 75–89, C 60–74, D 40–59, below 40 = Needs Improvement | 5 |
| F7 | List comprehension to pick learners with average ≥ 60; a lambda with `map`/`filter` | 5 |
| F8 | Loop over several learners; print each learner's average and grade; count learners with average ≥ 60 | 4 |

**Inputs and outputs**
- In: name (str) and 3 scores (str → number), repeated for each learner.
- Out: block per learner (`Learner`, `Scores`, `Average` to 2 decimals, `Grade`, `Result`), then the qualified count.

**Edge cases**
- Input that isn't a number (`"abc"`, `""`), or a score out of range (`-1`, `101`).
- Boundary scores exactly 0, 100, 40, 60, 75 and 90.
- An average that falls between the integer bands, e.g. 89.67 (see A2).
- Names that are empty, only spaces, or in mixed case (`"  aNANYA "`).
- Average 40.00 gives grade D but "Not qualified", because the grade and qualification are separate.

### Q2: Library Membership & Borrowing System

**Functional requirements**
| # | Requirement | Rubric |
|---|---|---|
| L1 | `LibraryMember.__init__` with member ID, name and borrowed books | 6 |
| L2 | Protected `_borrowed_books`; methods to view and update it; `@property` for read-only ID and name | 5 |
| L3 | `StudentMember` and `FacultyMember` call `super().__init__`; each overrides the borrowing-limit method | 7 |
| L4 | Abstract borrowing policy built with `abc` (`ABC` + `@abstractmethod`) | 5 |
| L5 | A mixed collection where the same limit method is called without type checks | 5 |
| L6 | List for borrowed books, set to block duplicates, dict of members by ID | 5 |
| L7 | Meaningful errors for duplicate borrow, limit exceeded and returning a book that wasn't borrowed; try/except/finally | 7 |

**Fixed constraints:** Student limit = 2, Faculty limit = 5.

**Outputs that must match exactly**
- `Borrowed successfully: <title>`
- `Error: Student borrowing limit reached (maximum 2 books).`
- `Error: This book has already been borrowed by this member.`
- `Current borrowed books: [...]`, printed as a Python list repr in borrow order.

**Edge cases**
- Borrowing again after hitting the limit (must not add the book).
- Returning a book that was never borrowed, then returning one and borrowing again (the count must go back down).
- An empty or whitespace-only title.
- Adding a member whose ID is already in the dict.
- Trying to set `member.name` or `member.member_id` (must fail, because they are read-only).

### Non-functional requirements
- Console programs, Python only, run on one machine. No persistence, network or users.
- The code must be readable for grading, so every rubric item should be easy to find.
- Output must match the sample text.

### Ambiguities (decisions needed, nothing assumed silently)
| ID | Issue | Proposed handling (needs confirmation) |
|---|---|---|
| A1 | `‡ 60` in the Q1 note | Read it as `≥ 60`, which matches "at least 60" elsewhere in the spec |
| A2 | Bands are integers (75–89, 90–100), but averages can have decimals (89.67) | Use thresholds `>= 90`, `>= 75`, `>= 60`, `>= 40`, so 89.67 gets B. No rounding before grading |
| A3 | Invalid score input: re-prompt or reject? | Re-prompt the same field until it is valid (the most user-friendly option) |
| A4 | Integer or decimal scores? | Accept `float`; show whole numbers as floats so no need to necessarily match `Scores: (85, 90, 80)`|
| A5 | How does the user say how many learners to enter? |  ask "Add another? (y/n)" after each learner |
| A6 | What name formatting? | `strip()` + `title()`; reject empty names |
| A7 | Where is the `lambda` used? | `filter(lambda r: r.average >= 60, ...)` alongside the list comprehension, or `map` to format the averages |
| A8 | Q2: interactive or scripted? | The samples look scripted, so `main()` runs the two sample scenarios. An interactive menu is **not** included unless you ask for it |
| A9 | Q2: message wording for the faculty limit, a successful return, and returning a book that wasn't borrowed | Copy the student pattern: `Error: Faculty borrowing limit reached (maximum 5 books).`, `Returned successfully: <title>`, `Error: This book was not borrowed by this member.` |
| A10 | Q2: are titles case-sensitive? ("python basics" vs "Python Basics") | Exact match after `strip()`. Case-folding only if you request it |
| A11 | "Use @property for a read-only member name **or** ID" | Do both. It costs nothing and covers either reading |

### Shared vs independent
**Keep them independent.** They share no domain logic. Code shared only for input reading would add coupling and gain nothing. Each one runs and is graded on its own.

---

## Phase 2 — Technology Selection

| Choice | Decision | Why | Alternatives rejected |
|---|---|---|---|
| Language | Python 3.10+ | The spec requires Python. 3.10+ gives modern type hints (`list[str]`, `X \| None`) | — |
| Dependencies | **Standard library only** (`abc`, `dataclasses` optional) | No supply-chain risk, no install step, and all requirements can be met with it | Click/Typer (too much for console prompts) |
| Testing | `unittest` (stdlib) | No dependencies; `unittest.mock.patch` can fake `input()`, and `io.StringIO` captures output | `pytest`: nicer syntax but adds a dependency. Easy to switch to if you want it |
| Storage | In-memory (list/set/dict) | The spec asks for collections, not persistence | SQLite or JSON files (not required) |
| Lint/format | Optional: `ruff` as a dev tool only, not a runtime dependency | Fast, one tool | flake8 + black + isort (three tools) |

---

## Phase 3 — Architecture Design

### Folder structure (minimal)
```
Dheena_OOPS_Assesments/
├── CLAUDE.md
├── Docs/
│   ├── Projects.md
│   └── PROJECT_PLAN.md
├── score_analyzer.py        # Q1
├── library_system.py        # Q2
└── tests/
    ├── __init__.py
    ├── test_score_analyzer.py
    └── test_library_system.py
```
One module per question keeps each rubric item easy to find. Splitting into packages (models/services/io) would be over-engineering at roughly 100–200 lines each.

### Q1 module responsibilities (`score_analyzer.py`)
| Function | Responsibility | Pure? |
|---|---|---|
| `parse_score(raw) -> float` | Convert the string and check the 0–100 range; raises `ValueError` | yes |
| `format_name(raw) -> str` | `strip().title()`; raises `ValueError` if empty | yes |
| `calculate_average(scores) -> float` | `sum / len` | yes |
| `average_of(*scores, precision=2)` | `*args` + default argument; rounds the result | yes |
| `assign_grade(avg) -> str` | if/elif/else bands | yes |
| `is_qualified(avg, threshold=60) -> bool` | Separate from the grade | yes |
| `prompt_score(label)` / `prompt_learner()` | Input loops (re-prompt on error) | I/O |
| `format_summary(record) -> str` | f-string block | yes |
| `main()` | Loop over learners, then the list comprehension, `filter`/lambda and the count | I/O |

A learner record is a small `dict` or `NamedTuple` (`name`, `scores: tuple`, `average`, `grade`). A `NamedTuple` is recommended: it is immutable and readable.

**Data flow:** raw input → `format_name` / `parse_score` ×3 → `scores` tuple → `calculate_average` → `assign_grade` + `is_qualified` → record → list of records → comprehension/filter → summary output.

### Q2 module responsibilities (`library_system.py`)
```
LibraryError(Exception)
 ├── DuplicateBorrowError
 ├── BorrowLimitExceededError
 └── BookNotBorrowedError

BorrowingPolicy(ABC)
 └── @abstractmethod borrowing_limit() -> int

LibraryMember(BorrowingPolicy)          # still abstract
   __init__(member_id, name)
   @property member_id, name             # read-only
   _borrowed_books: list[str]            # order, for display
   _borrowed_set: set[str]               # O(1) duplicate check
   borrowed_books -> list (copy)          # view
   borrow_book(title) / return_book(title)  # update, raise LibraryError subclasses
   member_type (str)                      # for messages and the header line

StudentMember(LibraryMember)  -> borrowing_limit() = 2
FacultyMember(LibraryMember)  -> borrowing_limit() = 5

Library
   _members: dict[str, LibraryMember]
   add_member(m), get_member(id)
```
- **Polymorphism:** `for m in library.members(): m.borrowing_limit()`, with no `isinstance`.
- **Why both a list and a set:** the spec asks for both. The list keeps borrow order for `Current borrowed books`, and the set gives O(1) duplicate detection. Both are updated together inside `borrow_book` and `return_book` only.
- **Library class:** optional but small. It owns the members dict (L6). Alternative: a module-level dict in `main()` (less clean). Recommended: keep the class.

**Data flow:** `main()` builds members → registers them in the `Library` dict → for each scripted action, `try: borrow_book() / except LibraryError as e: print(f"Error: {e}") / finally: <log the attempt>` → prints the borrowed list.

### Input validation strategy
- Validate at the boundary (`parse_score`, `format_name`, title `strip()`); core logic assumes valid data.
- Q1 re-prompts on bad input. Q2 domain methods raise exceptions and never print, so `main()` decides what to show.

### Error handling strategy
- Q1: catch `ValueError` from parsing, show a short message and re-prompt. Handle `KeyboardInterrupt`/`EOFError` in `main()` with a clean exit message instead of a traceback.
- Q2: one custom exception hierarchy. The messages are the exact spec strings. Catch `LibraryError` at the call site; `finally` shows the attempt was processed (demonstrates L7). Unexpected exceptions are not swallowed.

### Database
None. Not required.

### Testing architecture
- `unittest`, one test file per module, run with `python -m unittest discover -s tests -v`.
- Q1: pure-function tests (boundaries 0/39.99/40/59.99/60/74.99/75/89.99/90/100, invalid input, average, `*args`); one end-to-end test that patches `builtins.input` with the sample input and checks the captured output matches the sample output.
- Q2: unit tests for each exception path, the limits, read-only properties, the abstract class refusing to instantiate, and return-then-borrow; end-to-end tests comparing the output of both sample interactions.

---

## Phase 4 — Security Design (only what applies)

| Area | Applies? | Measure |
|---|---|---|
| Input validation | **Yes** | Type and range checks on scores; reject `nan`/`inf` (`float()` accepts them, so check with `math.isfinite`); trim and reject empty names and titles |
| Code execution from input | **Yes** | Never use `eval`/`exec` on input; only `float()` |
| Error disclosure | Yes (minor) | Show users friendly messages; no tracebacks for expected errors |
| Encapsulation / integrity | Yes | `borrowed_books` returns a **copy**, so callers can't change internal state; read-only properties |
| Dependency security | Yes | Zero runtime dependencies |
| Auth / authorization | No | Not in scope (single local user) |
| Injection (SQL/shell) | No | No database or shell |
| Secrets | No | None used |

---

## Phase 5 — Implementation Plan

| Phase | Tasks | Files | Depends on | Expected output | Tests |
|---|---|---|---|---|---|
| 0 | Confirm ambiguities A1–A11 | — | your approval | Decisions locked | — |
| 1 | Q1 pure functions: parse, format, average, `*args`, grade, qualify | `score_analyzer.py` | 0 | Importable functions | Boundary and invalid-input unit tests |
| 2 | Q1 I/O: prompts, summary f-string, multi-learner loop, comprehension + lambda, count | `score_analyzer.py` | 1 | `python score_analyzer.py` reproduces the sample | E2E with patched `input`, both spec cases |
| 3 | Q2 exceptions + `BorrowingPolicy` ABC + `LibraryMember` (properties, list/set, borrow/return) | `library_system.py` | 0 | Core classes | Exceptions, read-only, ABC instantiation |
| 4 | Q2 subclasses, `Library` dict, polymorphic loop, scripted `main()` with try/except/finally | `library_system.py` | 3 | `python library_system.py` reproduces samples 1 and 2 | Limits 2/5, polymorphism, E2E output |
| 5 | Review against the rubric checklist (F1–F8, L1–L7); update CLAUDE.md with run/test commands | `CLAUDE.md` | 2, 4 | Every rubric item mapped to code | Full suite green |

---

## Phase 6 — Evaluation Optimization

- **Complexity (Q1):** O(n) time and space for n learners; each average is O(1), since there are 3 scores.
- **Complexity (Q2):** borrow and return use an O(1) duplicate check through the set. The list `remove` on return is O(k) with k ≤ 5, which is negligible. Member lookup is O(1) through the dict.
- **Code quality:** type hints, short docstrings, no magic numbers (constants such as `PASS_THRESHOLD = 60`, `STUDENT_LIMIT = 2`), PEP 8.
- **Maintainability:** pure logic is separate from I/O, so it is easy to test. Adding a member type means one subclass and one method.
- **Test coverage target:** every branch of the grade logic and every exception path; both spec samples plus the additional test case checked against exact output.
- **Requirement completeness:** a final rubric-traceability table (requirement → function/class) is added to this doc in Phase 5.

---

## Decisions needed before coding
1. Approve or adjust ambiguity handling A1–A11 (especially A2, A3, A5, A8, A9).
2. Testing framework: `unittest` (recommended, no dependencies) or `pytest`?
3. File layout: root-level single modules (recommended) or one folder per question?
