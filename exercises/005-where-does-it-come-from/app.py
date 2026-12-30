# "invented package" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("", ""),
    "B": ("", ""),
    "C": ("", ""),
    "D": ("", ""),
}

# The letters of three questions
BEFORE_INSTALLING = []

types = [answer for answer, proof in REVIEW.values()]
print(f"Invented packages: {types.count('invented package')}")
print(f"Correct: {types.count('correct')}")
print(f"Questions: {len(BEFORE_INSTALLING)}")
