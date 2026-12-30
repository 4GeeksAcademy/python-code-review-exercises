# `001` Read a Diff

A **diff** shows what changes between two versions. It's what you see in the tab "Files changed" of a Pull Request.

| The line begins with | What it means |
| -------------------- | ------------- |
| `---` and `+++` | The name of the file, before and after |
| `@@ -12,6 +12,8 @@` | Where you are: before, 6 lines from line 12. Now, 8 lines from line 12 |
| `-` | This line was there before, and it's deleted |
| `+` | This line is new |
| A space | This line doesn't change. It's there so you know where you are |

There is no sign for "changed": a line that changes appears twice, first with `-` and then with `+`.

## The change

Irene asked: "When there aren't enough seats, tell the person how many are left".

### Diff A

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -12,7 +12,9 @@
 def book(class_name: str, people: int) -> str:
     """Book seats in a class and return a message."""
+    if people < 1:
+        return "Choose 1 person or more"
     free = seats_left(class_name)
     if people > free:
-        return "The class is full"
+        return f"There are {free} seats left"
     save_booking(class_name, people)
     return "Booked"
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -20,3 +20,7 @@
 def test_not_enough_seats():
     fill_class("Bowls", people=6)
-    assert book("Bowls", 3) == "The class is full"
+    assert book("Bowls", 3) == "There are 2 seats left"
+
+
+def test_zero_people():
+    assert book("Bowls", 0) == "Choose 1 person or more"
```

## 📝 Instructions:

Write in `app.py`:

1. `FILES`: the names of the files that change.

2. `ADDED` and `DELETED`: how many lines are added and deleted in the **two** files together. Empty lines count too.

3. `BEFORE` and `NOW`: the message that a person saw before, and sees now, when they ask for 3 seats and there are 2.

4. `NOT_ASKED`: the condition of the new `if` that Irene didn't ask for. Copy only the condition.

## 📎 Expected result:

```text
Files: 2
Added: 8, deleted: 2
```

## 💡 Hints:

+ The lines with `+++` and `---` are names of files. They aren't added or deleted lines.

+ In `NOW`, write the message with its number, as the person sees it.

+ The condition that nobody asked for looks useful. You'll decide what to do with this type of thing in exercise `003`.
