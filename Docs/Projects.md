# QUESTION 1 — Training Score & Feedback Analyzer

>**Scenario**: Build a program to analyze assessment scores for a Python training batch. Accept learner details and scores,calculate results, classify performance and display a summary.

## Requirements
- Input and validation (5): Accept a learner name and three subject scores. Convert scores to numbers and validate that
each is between 0 and 100. Use input/output and conditional logic.
- Functions and arguments (5): Create calculate_average(scores). Create another function that accepts a variable
number of scores using *args. Use a default argument where suitable.
-  Collections and strings (6): Store scores using a list or tuple. Use slicing or string methods to format a learner name and an
f-string for the result summary.
-  Control flow (5): Assign grades: 90–100 A; 75–89 B; 60–74 C; 40–59 D; below 40 Needs Improvement. Use if/elif/else.
-  Pythonic processing (5): Use a list comprehension to select learners with an average of at least 60. Use lambda with map
or filter for one suitable transformation/filter.
-  Summary (4): Process multiple learners using a loop. Display each learner’s average and grade, and count learners with an average of at least 60.

## Sample Input
    Learner name: Ananya
    Python score: 85
    OOP score: 90
    Problem-solving score: 80
## Sample Output
    Learner: Ananya
    Scores: (85, 90, 80)
    Average: 85.00
    Grade: B
    Result: Qualified
## Additional Test Case
    Input scores: 35, 40, 45
    Expected average: 40.00
    Expected grade: D
    Result: Not qualified (average below 60)
>**Note**: Qualification (average ‡ 60) is separate from the grade band
---

# QUESTION 2 — Library Membership & Borrowing System

**Scenario**: Develop a basic library system to manage different member types and the books they borrow. Demonstrate
reusable classes, inheritance, polymorphism, encapsulation, abstraction and exception handling.
## Requirements
- Base class and constructor (6): Create LibraryMember with member ID, name and borrowed books. Initialize instance
attributes using __init__ and use self.
- Encapsulation (5): Keep the borrowed-book collection protected by convention (e.g. _borrowed_books). Provide methods to view/update it. Use @property for a read-only member name or ID.
- Inheritance and overriding (7): Create StudentMember and FacultyMember subclasses. Use super(). Override a method that returns each member type’s borrowing limit.
- Abstraction (5): Define an abstract base class or abstract method for a borrowing policy using the abc module. Implement it
in concrete member classes.
- Polymorphism (5): Store student and faculty members in one collection and call the same borrowing-limit method without
checking concrete types.
- Collections (5): Use a list for borrowed books, a set to prevent duplicate book entries and a dictionary to maintain members
by member ID.
- Exceptions (7): Raise/handle meaningful errors for duplicate borrowing, exceeding the borrowing limit and returning a book
that was not borrowed. Demonstrate try/except/finally. A custom exception may be used.
## Sample Interaction 1
    Member: ST101 - Ananya (Student)
    Borrow: Python Basics
    Borrow: OOP in Practice
    Borrow: Data Structures
## Sample Output 1
    Borrowed successfully: Python Basics
    Borrowed successfully: OOP in Practice
    Error: Student borrowing limit reached (maximum 2 books).
    Current borrowed books: ['Python Basics', 'OOP in Practice']
## Sample Interaction 2
    Member: FC201 - Ravi (Faculty)
    Borrow: Python Basics
    Borrow: Python Basics
## Expected Output 2
    Borrowed successfully: Python Basics
    Error: This book has already been borrowed by this member.
    Scenario rules: Student borrowing limit = 2; Faculty borrowing limit = 5. These values are fixed for this assessment