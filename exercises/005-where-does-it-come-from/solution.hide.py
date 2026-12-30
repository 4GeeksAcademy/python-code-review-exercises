# "invented package" or "correct", and the piece of the line that proves it
REVIEW = {
    # You install python-dateutil, and you import dateutil
    "A": ("correct", ""),
    "B": ("invented package", '"kilncalendar>=1.2"'),
    "C": ("correct", ""),
    # csv comes with Python
    "D": ("correct", ""),
}

# The letters of three questions
BEFORE_INSTALLING = ["a", "c", "e"]

types = [answer for answer, proof in REVIEW.values()]
print(f"Invented packages: {types.count('invented package')}")
print(f"Correct: {types.count('correct')}")
print(f"Questions: {len(BEFORE_INSTALLING)}")
