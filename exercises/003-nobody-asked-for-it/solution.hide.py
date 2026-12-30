# "out of spec", "extra scope" or "correct", and the piece of the line that proves it
REVIEW = {
    # S1 says "4 people or more": with exactly 4 there is no discount
    "A": ("out of spec", "if people > 4:"),
    # With exactly 24 hours it returns True, as S2 says
    "B": ("correct", ""),
    "C": ("extra scope", "def loyalty_points(bookings: int)"),
    # S3 says all the money, and this is half of it
    "D": ("out of spec", "booking.refund = booking.price / 2"),
    "E": ("correct", ""),
    # Nobody asked for a message to the owner
    "F": ("extra scope", "send_message(OWNER,"),
}

types = [answer for answer, proof in REVIEW.values()]
print(f"Out of spec: {types.count('out of spec')}")
print(f"Extra scope: {types.count('extra scope')}")
print(f"Correct: {types.count('correct')}")
