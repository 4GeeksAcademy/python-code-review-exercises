# "out of spec", "extra scope" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
    "E": ("", ""),
    "F": ("", ""),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Out of spec: {types.count('out of spec')}")
print(f"Extra scope: {types.count('extra scope')}")
print(f"Correct: {types.count('correct')}")
