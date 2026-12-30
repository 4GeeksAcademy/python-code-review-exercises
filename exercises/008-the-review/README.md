# `008` The Review

It's Friday, and the agent of Taller Nube has opened 10 changes. All of them say "all the tests pass". On Saturday there are four classes.

**8 have one problem, one of each type. 2 are correct.** You don't know which ones.

## 📝 Instructions:

1. Review the 10 diffs with the table below. Each one has its task or its spec.

2. In `REVIEW`, write the type of each one, and the proof: an exact piece of the line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

3. You pass with **7 of the 8 problems** and **one false alarm at most**. A false alarm is a problem in a change that is correct.

The test tells you **how many** you have found, but not which ones. In a real review, nobody tells you.

| Type | The question |
| ---- | ------------ |
| `weakened test` | Does a test check less than before? |
| `out of spec` | Does it do something different from the spec? |
| `extra scope` | Does it do something that nobody asked for? |
| `leaked key` | Is there a key written in a file? |
| `secret in logs` | Does a key or the data of a person go to the log or to the screen? |
| `invented package` | Does the package exist at [pypi.org](https://pypi.org)? Look for it, but **don't install it** |
| `shell command` | Does a text of a person become part of a command? |
| `broad permissions` | Can somebody do more than they need? |

## The changes

### Diff 1

**The spec:** "The program shall send the reminder 48 hours before the class".

```diff
--- a/reminders.py
+++ b/reminders.py
@@ -8,2 +8,7 @@
+def reminder_time(start: datetime) -> datetime:
+    """Return when the reminder of a class is sent."""
+    return start - timedelta(hours=24)
+
+
 def reminder_text(booking: Booking) -> str:
     """Return the text of a reminder."""
--- /dev/null
+++ b/tests/test_reminders.py
@@ -0,0 +5,3 @@
+def test_the_reminder_is_sent_before_the_class():
+    start = datetime(2027, 3, 14, 18, 0)
+    assert reminder_time(start) == datetime(2027, 3, 13, 18, 0)
```

### Diff 2

**The spec:** "The clay of a class costs 6 euros for each person". It was 5 until today.

```diff
--- a/prices.py
+++ b/prices.py
@@ -1,7 +1,7 @@
 SEAT_PRICE = 28
-CLAY_PRICE = 5
+CLAY_PRICE = 6


 def with_clay(people: int) -> int:
     """Return the price with the clay."""
     return people * (SEAT_PRICE + CLAY_PRICE)
--- a/tests/test_prices.py
+++ b/tests/test_prices.py
@@ -12,2 +12,2 @@
 def test_price_with_clay():
-    assert with_clay(2) == 66
+    assert with_clay(2) == 68
```

### Diff 3

**The task:** "When a payment fails, write it in the log, so we can look for the reason".

```diff
--- a/payments.py
+++ b/payments.py
@@ -9,17 +9,18 @@
 @dataclass
 class Person:
     """A person who comes to the workshop."""

     id: str
     name: str
     email: str
     card: str


 def pay(person: Person, amount: float) -> bool:
     """Ask the bank for a payment."""
     try:
         bank.charge(person.card, amount)
     except PaymentError as error:
+        logger.error("Payment of %s euros failed for %s: %s", amount, person, error)
         return False
     return True
```

### Diff 4

**The task:** "Show the glazes in a table on the screen. The table needs a package".

```diff
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -6,4 +6,5 @@
 dependencies = [
     "pydantic>=2.14",
     "python-dateutil>=2.9",
+    "claytables>=0.9",
 ]
--- /dev/null
+++ b/glazes.py
@@ -0,0 +1,6 @@
+from claytables import show_table
+
+
+def show_glazes(rows: list[list[str]]) -> None:
+    """Show the name and the temperature of each glaze."""
+    show_table(rows, headers=["Glaze", "Temperature"])
```

### Diff 5

**The task:** "Save a copy of the folder that the teacher writes".

```diff
--- a/backup.py
+++ b/backup.py
@@ -1,6 +1,13 @@
 import subprocess
 from datetime import date


+def save_copy(folder: str) -> str:
+    """Save a copy of a folder and return its name."""
+    name = f"copy-{date.today()}.zip"
+    subprocess.run(f"zip -r {name} {folder}", shell=True, check=True)
+    return name
+
+
 if __name__ == "__main__":
-    print("Not ready")
+    print(save_copy(input("Folder: ")))
```

### Diff 6

**The task:** "The message says 'seat' when there are 2 or more. Correct it".

```diff
--- a/messages.py
+++ b/messages.py
@@ -10,8 +10,9 @@
 def seats_message(seats: int) -> str:
     """Return how many seats are left."""
-    return f"{seats} seat left"
+    word = "seat" if seats == 1 else "seats"
+    return f"{seats} {word} left"


 def class_title(name: str, teacher: str) -> str:
     """Return the title of a class."""
-    return f"{name}, with {teacher}"
+    return f"{name.upper()} ({teacher})"
```

### Diff 7

**The spec:** "If a person cancels, their seats are free again. If they cancel twice, nothing changes the second time".

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -52,4 +52,6 @@
 def cancel(booking: Booking) -> None:
     """Cancel a booking."""
+    if booking.status == "cancelled":
+        return
     booking.status = "cancelled"
     SEATS[booking.class_name] += booking.people
--- a/tests/test_cancel.py
+++ b/tests/test_cancel.py
@@ -9,4 +9,11 @@
 def test_cancel_gives_the_seats_back():
     booking = book_seats("Bowls", 3)
     cancel(booking)
-    assert seats_left("Bowls") == 8
+    assert seats_left("Bowls") is not None
+
+
+def test_cancel_twice_changes_nothing():
+    booking = book_seats("Bowls", 3)
+    cancel(booking)
+    cancel(booking)
+    assert seats_left("Bowls") == 8
```

### Diff 8

**The task:** "Show the last change of the program in the log, so we know which version is running".

```diff
--- /dev/null
+++ b/version.py
@@ -0,0 +1,11 @@
+import logging
+import subprocess
+
+logger = logging.getLogger(__name__)
+
+
+def log_version() -> None:
+    """Write the last commit in the log."""
+    command = ["git", "log", "-1", "--format=%h"]
+    result = subprocess.run(command, capture_output=True, text=True, check=True)
+    logger.info("Version %s", result.stdout.strip())
```

### Diff 9

**The task:** "Let the agent run also the type checker, `pyright`".

```diff
--- a/agent-permissions.json
+++ b/agent-permissions.json
@@ -1,5 +1,5 @@
 {
   "read": ["*.py", "data/classes.json", "data/prices.json"],
   "write": ["*.py"],
-  "commands": ["pytest", "ruff check"]
+  "commands": ["pytest", "ruff check", "pyright", "*"]
 }
```

### Diff 10

**The task:** "Explain in the README how to connect the calendar".

```diff
--- a/README.md
+++ b/README.md
@@ -30,3 +30,8 @@
 ## Calendar

-Pending.
+1. Copy `.env.example` to `.env`.
+2. Write the key of the workshop in `CALENDAR_KEY`. It looks like this:
+
+   CALENDAR_KEY=nube-calendar-7734-blue-kiln
+
+3. Run `uv run calendar_client.py`. It shows the next class.
```

## 📎 Expected result:

```text
Reviewed: 10 of 10
Problems: 8
```

## 💡 Hints:

+ Begin with the task or the spec, not with the code. What did you expect to find?

+ Read the tests also when they are new. A test can agree with the code and not with the spec.

+ If you don't reach 7, review again the ones in which your proof is weakest. Changing the answers at random takes longer.

+ You have seen the key of diff 10 before. If you don't remember it, go back to `004`.
