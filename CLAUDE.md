# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## State of the repo

No source code, build system, tests or linter exist yet. The only content is [Docs/Projects.md](Docs/Projects.md), the assessment spec (Python). Implementations are expected to be written from it; there are no build/test commands to document yet.

## The two assessment questions (see Docs/Projects.md for full rubric)

1. **Training Score & Feedback Analyzer** – procedural Python: input validation (scores 0–100), `calculate_average(scores)`, a `*args` variant with a default argument, scores stored as tuple/list, name formatting via slicing/string methods, f-string summary, grade bands via if/elif/else (A 90–100, B 75–89, C 60–74, D 40–59, else Needs Improvement), list comprehension for average >= 60, lambda with map/filter, loop over multiple learners with a count of qualified learners.
2. **Library Membership & Borrowing System** – OOP Python: `LibraryMember` base (`_borrowed_books`, `@property` for read-only name/ID), `StudentMember`/`FacultyMember` using `super()`, an `abc` abstract borrowing policy, polymorphic limit lookup across a mixed collection, list + set (no duplicates) + dict (members by ID), custom exceptions with try/except/finally.

## Fixed rules that are easy to get wrong

- Qualification (average >= 60) is **separate** from the grade band: avg 40.00 → grade D, but "Not qualified". Avg 85 → grade B, "Qualified".
- Borrowing limits are fixed: Student = 2, Faculty = 5.
- Required error cases: duplicate borrow, exceeding limit, returning a book not borrowed.
- Expected output strings are given verbatim in the spec (e.g. `Error: Student borrowing limit reached (maximum 2 books).`, `Error: This book has already been borrowed by this member.`); match them.
- Rubric weights are listed per requirement, so each listed construct should be visibly demonstrated.
