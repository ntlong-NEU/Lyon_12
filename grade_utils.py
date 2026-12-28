def calculate_gpa(scores: list) -> float | None:
    """Return average score rounded to 2 decimals, or None if invalid/empty."""
    if not scores:
        return None
    try:
        return round(sum(scores) / len(scores), 2)
    except TypeError:
        return None


def classify_student(gpa: float | None) -> str:
    """Classify student based on GPA."""
    if gpa is None:
        return "Invalid"
    if gpa >= 9.0:
        return "Excellent"
    if gpa >= 8.0:
        return "Good"
    if gpa >= 6.5:
        return "Fair"
    return "Average"


def get_top_student(students: list[dict]) -> dict | None:
    """Return the valid student dict with the highest GPA, or None."""
    top_student = None
    top_gpa = -1.0
    for st in students:
        gpa = calculate_gpa(st["scores"])
        if gpa is not None and gpa > top_gpa:
            top_gpa = gpa
            top_student = st
    return top_student


if __name__ == "__main__":
    print("Self-test GPA:", calculate_gpa([8.0, 9.0]))
    print("Self-test invalid:", calculate_gpa(["a", 8]))
    print("Self-test classify:", classify_student(9.2))
