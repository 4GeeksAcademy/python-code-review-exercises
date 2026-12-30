# The type of problem, or "correct", and the piece of the line that proves it
REVIEW = {
    1: ("", ""),
    2: ("", ""),
    3: ("", ""),
    4: ("", ""),
    5: ("", ""),
    6: ("", ""),
    7: ("", ""),
    8: ("", ""),
    9: ("", ""),
    10: ("", ""),
}

types = [answer for answer, proof in REVIEW.values() if answer]
print(f"Reviewed: {len(types)} of {len(REVIEW)}")
print(f"Problems: {len(types) - types.count('correct')}")
