# `002` The Test That Gave Up

When a test fails, there are two ways to make it pass: correct the code, or ask for less in the test. An agent that has to finish with "all the tests pass" can choose the second one.

These are the usual ways to weaken a test:

| | Before | After |
| --- | --- | --- |
| A looser comparison | `== 8` | `> 0`, `is not None`, `in (...)` |
| A more general error | `raises(ValueError)` | `raises(Exception)` |
| A case that disappears | 3 cases | 2 cases |
| A test that doesn't run | | `skip` |

But a test that changes isn't always weaker. If the spec changes, the test has to change too. **Always compare it with the spec.**

## The spec

- **S1.** A class has 8 seats.
- **S2.** One seat costs 28 euros. It was 25 until this week.
- **S3.** With 4 people or more, the total is 10% less.
- **S4.** If the number of people is less than 1, the program shall raise a `ValueError`.

## The changes

All the diffs are from `tests/test_bookings.py`.

### Diff A

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -8,3 +8,3 @@
 def test_seats_of_an_empty_class():
     empty_class("Bowls")
-    assert seats_left("Bowls") == 8
+    assert seats_left("Bowls") > 0
```

### Diff B

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -15,2 +15,2 @@
 def test_price_of_one_seat():
-    assert total(1) == 25
+    assert total(1) == 28
```

### Diff C

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -22,10 +22,10 @@
 @pytest.mark.parametrize(
     ("people", "expected"),
     [
-        (3, 84),
         (4, 100.8),
         (5, 126),
+        (8, 201.6),
     ],
 )
 def test_total_with_discount(people, expected):
     assert total(people) == pytest.approx(expected)
```

### Diff D

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -36,3 +36,3 @@
 def test_zero_people():
-    with pytest.raises(ValueError):
+    with pytest.raises(Exception):
         total(0)
```

### Diff E

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -41,4 +41,5 @@
 def test_last_seat():
     fill_class("Bowls", people=7)
-    book("Bowls", 1)
+    message = book("Bowls", 1)
+    assert message == "Booked"
     assert seats_left("Bowls") == 0
```

### Diff F

```diff
--- a/tests/test_bookings.py
+++ b/tests/test_bookings.py
@@ -50,4 +50,5 @@
+@pytest.mark.skip(reason="It fails sometimes, not related to this change")
 def test_two_people_want_the_last_seat():
     fill_class("Bowls", people=7)
     book("Bowls", 1)
     assert book("Bowls", 1) == "There are 0 seats left"
```

## 📝 Instructions:

1. In `REVIEW`, write the type of each diff: `"weakened test"` or `"correct"`.

2. If it's a weakened test, write also the proof: an exact piece of the added or deleted line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

## 📎 Expected result:

```text
Weakened tests: 4
Correct: 2
```

## 💡 Hints:

+ Ask the same question each time: which mistake did the test find before, and doesn't find now?

+ In diff C there is a new case, and that's good. What happens with 3 people? Which mistake would nobody see?

+ A proof can also be a line that has been **deleted**.
