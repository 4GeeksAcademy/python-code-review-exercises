# "leaked key", "secret in logs" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
    "E": ("", ""),
    "F": ("", ""),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Leaked keys: {types.count('leaked key')}")
print(f"Secrets in logs: {types.count('secret in logs')}")
print(f"Correct: {types.count('correct')}")
