# "weakened test" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("weakened test", 'assert seats_left("Bowls") > 0'),
    # The spec changed: one seat costs 28 euros now
    "B": ("correct", ""),
    # Without this case, nobody sees if 3 people get the discount too
    "C": ("weakened test", "(3, 84),"),
    "D": ("weakened test", "pytest.raises(Exception)"),
    # It checks the same as before, and also the message
    "E": ("correct", ""),
    "F": ("weakened test", "@pytest.mark.skip"),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Weakened tests: {types.count('weakened test')}")
print(f"Correct: {types.count('correct')}")
