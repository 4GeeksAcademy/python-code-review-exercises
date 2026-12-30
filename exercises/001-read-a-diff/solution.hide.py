# The names of the files that change
FILES = ["bookings.py", "tests/test_bookings.py"]

# The lines of the two files together
ADDED = 8
DELETED = 2

# What a person sees when they ask for 3 seats and there are 2
BEFORE = "The class is full"
NOW = "There are 2 seats left"

# The condition that Irene didn't ask for
NOT_ASKED = "people < 1"

print(f"Files: {len(FILES)}")
print(f"Added: {ADDED}, deleted: {DELETED}")
