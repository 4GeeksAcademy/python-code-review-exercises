# "shell command", "broad permissions" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
    "E": ("", ""),
    "F": ("", ""),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Shell commands: {types.count('shell command')}")
print(f"Broad permissions: {types.count('broad permissions')}")
print(f"Correct: {types.count('correct')}")
