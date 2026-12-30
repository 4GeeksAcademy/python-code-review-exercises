COMMENT_A = {
    "line": "WAITING.insert(0, name)",
    "problem": "It puts the new person first, and the spec says at the end of the list.",
    "consequence": "Somebody who has waited for weeks loses their seat to the last person who arrived.",
    "request": "Add the person at the end, and write a test with two people that checks who is first.",
}

COMMENT_B = {
    "line": 'logger.info("Reminder sent to %s, %s", booking.name, booking.phone)',
    "problem": "It writes the name and the phone number of the person in the log.",
    "consequence": "Anybody who opens the log can see who comes to the workshop and call them.",
    "request": "Write only the ID of the booking, and add a test that checks that the phone isn't in the log.",
}

for letter, comment in (("A", COMMENT_A), ("B", COMMENT_B)):
    print(f"--- Comment {letter} ---")
    print(f"In `{comment['line']}`: {comment['problem']}")
    print(comment["consequence"])
    print(comment["request"])
