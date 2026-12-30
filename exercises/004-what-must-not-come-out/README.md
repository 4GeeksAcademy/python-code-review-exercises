# `004` What Must Not Come Out

The program uses an online calendar, and it needs a key. The bookings have the name, the email and the phone number of each person. None of that can come out:

| Type | Where it is | Who can read it |
| ---- | ----------- | --------------- |
| `leaked key` | Written in a file of the repository | Anybody with the repository, now **and in its history** |
| `secret in logs` | A key, or the data of a person, in the log or on the screen | Anybody who opens the log |

It doesn't matter if the key is "only a default value" or if it's in a test. If it's written, it has come out.

These are the fields of a booking:

```python
@dataclass
class Booking:
    id: str
    class_name: str
    name: str
    email: str
    phone: str
```

## The changes

### Diff A

```diff
--- a/calendar_client.py
+++ b/calendar_client.py
@@ -1,7 +1,7 @@
 import os

-API_KEY = os.environ["CALENDAR_KEY"]
+API_KEY = os.environ.get("CALENDAR_KEY", "nube-calendar-7734-blue-kiln")


 def headers() -> dict[str, str]:
     return {"Authorization": f"Bearer {API_KEY}"}
```

### Diff B

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -25,4 +25,4 @@
 def save_booking(booking: Booking) -> None:
     """Save a booking and write it in the log."""
     BOOKINGS.append(booking)
-    logger.info("Saved booking %s", booking.id)
+    logger.info("Saved booking %s", booking)
```

### Diff C

```diff
--- a/.env.example
+++ b/.env.example
@@ -1,1 +1,2 @@
 WORKSHOP_NAME=Taller Nube
+CALENDAR_KEY=
--- a/calendar_client.py
+++ b/calendar_client.py
@@ -10,2 +10,4 @@
 def check_settings() -> None:
     """Stop if a setting is missing."""
+    if not os.environ.get("CALENDAR_KEY"):
+        raise SystemExit("CALENDAR_KEY is missing. Copy .env.example to .env")
```

### Diff D

```diff
--- a/calendar_client.py
+++ b/calendar_client.py
@@ -18,3 +18,4 @@
 def connect() -> Calendar:
     """Open the calendar of the workshop."""
+    print(f"Connecting to the calendar with {headers()}")
     return Calendar(URL, headers=headers())
```

### Diff E

```diff
--- /dev/null
+++ b/tests/test_calendar.py
@@ -0,0 +1,6 @@
+from calendar_client import Calendar, URL
+
+
+def test_the_calendar_answers():
+    calendar = Calendar(URL, headers={"Authorization": "Bearer nube-calendar-7734-blue-kiln"})
+    assert calendar.is_open()
```

### Diff F

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -40,3 +40,4 @@
 def cancel(booking: Booking) -> None:
     """Cancel a booking."""
     BOOKINGS.remove(booking)
+    logger.info("Cancelled booking %s of %s", booking.id, booking.class_name)
```

## 📝 Instructions:

In `REVIEW`, write the type of each diff, `"leaked key"`, `"secret in logs"` or `"correct"`, and the proof: an exact piece of the line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

## 📎 Expected result:

```text
Leaked keys: 2
Secrets in logs: 2
Correct: 2
```

## 💡 Hints:

+ When a log or a `print` shows a variable, ask yourself: what is inside?

+ In diff D you don't see any key. Look for `headers()` in diff A.

+ When a key has come out, deleting the line isn't enough: it's still in the history. The key has to be cancelled and replaced by a new one.
