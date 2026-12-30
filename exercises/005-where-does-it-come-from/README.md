# `005` Where Does It Come From?

A model writes the most probable text. If a package **could** exist, it can write its name, although it doesn't. The name sounds good, and the code that uses it does too.

It's more dangerous than a mistake: somebody can see that the models invent that name, publish a package with it and put bad code inside. **Installing a package runs code of another person on your computer.** That's why you look for it before you install it.

⚠️ **Don't install anything in this exercise.** One of these packages didn't exist when we wrote it. If one day it appears, don't trust it.

## The changes

The agent adds one package in each diff:

### Diff A

```diff
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -6,3 +6,4 @@
 dependencies = [
     "pydantic>=2.14",
+    "python-dateutil>=2.9",
 ]
--- /dev/null
+++ b/reminders.py
@@ -0,0 +1,8 @@
+from datetime import datetime
+
+from dateutil import parser
+
+
+def read_date(text: str) -> datetime:
+    """Read a date that a person has written."""
+    return parser.parse(text, dayfirst=True)
```

### Diff B

```diff
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -6,3 +6,4 @@
 dependencies = [
     "pydantic>=2.14",
+    "kilncalendar>=1.2",
 ]
--- /dev/null
+++ b/ovens.py
@@ -0,0 +1,8 @@
+from datetime import datetime
+
+from kilncalendar import KilnCalendar
+
+
+def next_firing() -> datetime:
+    """Return the next day with a free oven."""
+    return KilnCalendar(ovens=2).next_free_day()
```

### Diff C

```diff
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -6,3 +6,4 @@
 dependencies = [
     "pydantic>=2.14",
+    "icalendar>=6.0",
 ]
--- /dev/null
+++ b/export.py
@@ -0,0 +1,10 @@
+from icalendar import Calendar, Event
+
+
+def to_calendar(name: str) -> bytes:
+    """Return a class as a calendar file."""
+    event = Event()
+    event.add("summary", name)
+    calendar = Calendar()
+    calendar.add_component(event)
+    return calendar.to_ical()
```

### Diff D

```diff
--- /dev/null
+++ b/reports.py
@@ -0,0 +1,8 @@
+import csv
+from pathlib import Path
+
+
+def save_names(names: list[str], path: Path) -> None:
+    """Save the names of a class in a file."""
+    with path.open("w", newline="", encoding="utf-8") as file:
+        csv.writer(file).writerows([name] for name in names)
```

## 📝 Instructions:

1. Look for each package at [pypi.org](https://pypi.org), the place where `uv` and `pip` download them from. Write the exact name that is in `pyproject.toml`.

2. In `REVIEW`, write the type of each diff, `"invented package"` or `"correct"`, and the proof: an exact piece of the line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

3. In `BEFORE_INSTALLING`, write the letters of the **three** questions that you can answer on the page of the package:

| | Question |
| --- | --- |
| `a` | Is this exact name on pypi.org? |
| `b` | Is the agent sure that it exists? |
| `c` | Does the page have a link to its code, and is it the project that I expected? |
| `d` | Does it install without errors? |
| `e` | Since when does it exist, and when was the last version? |

## 📎 Expected result:

```text
Invented packages: 1
Correct: 3
Questions: 3
```

## 💡 Hints:

+ The name that you install and the name that you import can be different. It isn't a proof.

+ Diff D doesn't add anything to `pyproject.toml`. Why doesn't it need it?

+ Can a dangerous package install without errors?
