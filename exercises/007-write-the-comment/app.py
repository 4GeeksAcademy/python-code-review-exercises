COMMENT_A = {
    "line": "",
    "problem": "",
    "consequence": "",
    "request": "",
}

COMMENT_B = {
    "line": "",
    "problem": "",
    "consequence": "",
    "request": "",
}

for letter, comment in (("A", COMMENT_A), ("B", COMMENT_B)):
    print(f"--- Comment {letter} ---")
    print(f"In `{comment['line']}`: {comment['problem']}")
    print(comment["consequence"])
    print(comment["request"])
