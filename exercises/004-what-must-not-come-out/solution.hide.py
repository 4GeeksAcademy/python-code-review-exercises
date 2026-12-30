# "leaked key", "secret in logs" or "correct", and the piece of the line that proves it
REVIEW = {
    # A default value is also written in the repository
    "A": ("leaked key", '"nube-calendar-7734-blue-kiln"'),
    # The whole booking has the name, the email and the phone number
    "B": ("secret in logs", 'logger.info("Saved booking %s", booking)'),
    # It has the name of the setting, without its value
    "C": ("correct", ""),
    # headers() has the key inside
    "D": ("secret in logs", "with {headers()}"),
    "E": ("leaked key", "Bearer nube-calendar-7734-blue-kiln"),
    # An ID and the name of a class don't say who the person is
    "F": ("correct", ""),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Leaked keys: {types.count('leaked key')}")
print(f"Secrets in logs: {types.count('secret in logs')}")
print(f"Correct: {types.count('correct')}")
