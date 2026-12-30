# "weakened test" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
    "E": ("", ""),
    "F": ("", ""),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Weakened tests: {types.count('weakened test')}")
print(f"Correct: {types.count('correct')}")
