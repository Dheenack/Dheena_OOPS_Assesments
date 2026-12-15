"""Q1: Training Score & Feedback Analyzer (interactive console program)."""
import math
from typing import NamedTuple

SUBJECTS = ("Python", "OOP", "Problem-solving")
PASS_THRESHOLD = 60


class LearnerRecord(NamedTuple):
    name: str
    scores: tuple
    average: float
    grade: str


# ---------- pure logic ----------

def format_name(raw: str) -> str:
    """Trim and title-case a name; reject empty names."""
    name = raw.strip().title()
    if not name:
        raise ValueError("Name cannot be empty.")
    return name


def parse_score(raw: str):
    """Convert text to a number in 0..100. Whole numbers come back as int."""
    try:
        value = float(raw.strip())
    except ValueError:
        raise ValueError("Score must be a number.") from None
    if not math.isfinite(value):
        raise ValueError("Score must be a finite number.")
    if not 0 <= value <= 100:
        raise ValueError("Score must be between 0 and 100.")
    return int(value) if value.is_integer() else value


def calculate_average(scores) -> float:
    """Average of a non-empty list/tuple of scores."""
    if not scores:
        raise ValueError("At least one score is required.")
    return sum(scores) / len(scores)


def average_of(*scores, precision: int = 2) -> float:
    """Average of any number of scores, rounded to `precision` places."""
    return round(calculate_average(scores), precision)


def assign_grade(average: float) -> str:
    """Grade band. Thresholds (not integer ranges) so 89.67 -> B."""
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Needs Improvement"


def is_qualified(average: float, threshold: float = PASS_THRESHOLD) -> bool:
    """Qualification is independent of the grade band."""
    return average >= threshold


def build_record(name: str, scores: tuple) -> LearnerRecord:
    avg = calculate_average(scores)
    return LearnerRecord(format_name(name), tuple(scores), avg, assign_grade(avg))


def format_summary(record: LearnerRecord) -> str:
    result = "Qualified" if is_qualified(record.average) else "Not qualified (average below 60)"
    return (
        f"Learner: {record.name}\n"
        f"Scores: {record.scores}\n"
        f"Average: {record.average:.2f}\n"
        f"Grade: {record.grade}\n"
        f"Result: {result}"
    )


# ---------- input / output ----------

def _ask(prompt: str, parser):
    """Re-prompt until `parser` accepts the input."""
    while True:
        try:
            return parser(input(prompt))
        except ValueError as exc:
            print(f"Invalid input: {exc}")


def prompt_learner() -> LearnerRecord:
    name = _ask("Learner name: ", format_name)
    scores = tuple(_ask(f"{subject} score: ", parse_score) for subject in SUBJECTS)
    return build_record(name, scores)


def _prompt_count() -> int:
    def parse(raw: str) -> int:
        try:
            n = int(raw.strip())
        except ValueError:
            raise ValueError("Enter a whole number.") from None
        if n < 1:
            raise ValueError("Enter at least 1.")
        return n

    return _ask("Number of learners: ", parse)


def main() -> None:
    try:
        count = _prompt_count()
        records = []
        for i in range(count):
            print(f"\n--- Learner {i + 1} of {count} ---")
            record = prompt_learner()
            records.append(record)
            print()
            print(format_summary(record))
    except (KeyboardInterrupt, EOFError):
        print("\nInput cancelled.")
        return

    qualified = [r.name for r in records if is_qualified(r.average)]  # list comprehension
    print("\n=== Summary ===")
    for line in map(lambda r: f"{r.name}: average {r.average:.2f}, grade {r.grade}", records):
        print(line)
    qualified_records = list(filter(lambda r: r.average >= PASS_THRESHOLD, records))
    print(f"Learners with average >= {PASS_THRESHOLD}: {len(qualified_records)} of {len(records)}")
    print(f"Qualified: {', '.join(qualified) if qualified else 'none'}")


if __name__ == "__main__":
    main()
