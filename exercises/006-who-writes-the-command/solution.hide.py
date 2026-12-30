# "shell command", "broad permissions" or "correct", and the piece of the line that proves it
REVIEW = {
    "A": ("shell command", 'os.system("mkdir photos/" + person_name)'),
    # With a list, the name of the photo is only the name of a file
    "B": ("correct", ""),
    # The task needs one file, and now the agent can write in all of them
    "C": ("broad permissions", '"write": ["*"]'),
    # One more file, and only to read it: it's what the task needs
    "D": ("correct", ""),
    "E": ("broad permissions", "PHONES.chmod(0o777)"),
    # The person can also write a quote, and close the one of the command
    "F": ("shell command", "shell=True"),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Shell commands: {types.count('shell command')}")
print(f"Broad permissions: {types.count('broad permissions')}")
print(f"Correct: {types.count('correct')}")
