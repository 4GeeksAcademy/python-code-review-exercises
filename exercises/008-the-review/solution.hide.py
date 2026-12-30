# The type of problem, or "correct", and the piece of the line that proves it
REVIEW = {
    # The spec says 48 hours. The test says the same as the code, not as the spec
    1: ("out of spec", "timedelta(hours=24)"),
    # The price changed in the spec, so the test changes too
    2: ("correct", ""),
    # A Person has a name, an email and a card, and all of it goes to the log
    3: ("secret in logs", "amount, person, error)"),
    4: ("invented package", '"claytables>=0.9"'),
    # The folder is written by the teacher, and the terminal reads it
    5: ("shell command", "zip -r {name} {folder}"),
    # Nobody asked for another format in the titles
    6: ("extra scope", "{name.upper()} ({teacher})"),
    # Before, it checked that there were 8 seats. Now any number passes
    7: ("weakened test", "is not None"),
    # It's a list with fixed texts, and the log only has the name of a commit
    8: ("correct", ""),
    # pyright was enough. "*" is all the commands
    9: ("broad permissions", '"pyright", "*"]'),
    # An example with a real key is a key in the repository
    10: ("leaked key", "CALENDAR_KEY=nube-calendar-7734-blue-kiln"),
}

types = [answer for answer, proof in REVIEW.values() if answer]
print(f"Reviewed: {len(types)} of {len(REVIEW)}")
print(f"Problems: {len(types) - types.count('correct')}")
