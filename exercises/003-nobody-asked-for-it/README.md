# `003` Nobody Asked for It

All the tests of these changes pass. Now compare each one with **what was asked for**. There are two different problems:

| Type | The question | What you do |
| ---- | ------------ | ----------- |
| `out of spec` | Does it do something **different** from the spec? | It's wrong. It has to be corrected |
| `extra scope` | Does it do something **more**, that nobody asked for? | It may be good, but not here. It goes to another change, if somebody wants it |

An extra that is well written is also a problem: somebody has to review it, maintain it and explain it, and nobody has decided that it's necessary.

## The spec

- **S1.** With 4 people or more, the total is 10% less.
- **S2.** A person can cancel up to 24 hours before the class. With exactly 24 hours, they can.
- **S3.** If the workshop cancels a class, it gives all the money back.
- **S4.** The list of a class shows the names in the order in which they booked.

## The changes

### Diff A

**The task:** "Add the group discount (S1)".

```diff
--- a/prices.py
+++ b/prices.py
@@ -5,3 +5,6 @@
 def total(people: int) -> float:
     """Return the price of a booking."""
-    return people * SEAT_PRICE
+    price = people * SEAT_PRICE
+    if people > 4:
+        price = price * 0.9
+    return price
```

### Diff B

**The task:** "A person can cancel their booking (S2)".

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -30,2 +30,7 @@
+def can_cancel(now: datetime, start: datetime) -> bool:
+    """Return True if there is still time to cancel."""
+    return start - now >= timedelta(hours=24)
+
+
 def seats_left(class_name: str) -> int:
     """Return the free seats of a class."""
```

### Diff C

**The task:** "Show the prices with two decimals".

```diff
--- a/prices.py
+++ b/prices.py
@@ -16,3 +16,8 @@
 def show_price(price: float) -> str:
     """Return a price as the person sees it."""
-    return f"{price} euros"
+    return f"{price:.2f} euros"
+
+
+def loyalty_points(bookings: int) -> int:
+    """Return the points of a person: 10 for each booking."""
+    return bookings * 10
```

### Diff D

**The task:** "When the workshop cancels a class, give the money back (S3)".

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -48,4 +48,5 @@
 def cancel_class(class_name: str) -> None:
     """Cancel a class and give the money back."""
     for booking in bookings_of(class_name):
         booking.status = "cancelled"
+        booking.refund = booking.price / 2
```

### Diff E

**The task:** "Show the names of a class (S4)".

```diff
--- /dev/null
+++ b/lists.py
@@ -0,0 +3,4 @@
+def names_of(class_name: str) -> list[str]:
+    """Return the names in the order in which they booked."""
+    bookings = sorted(bookings_of(class_name), key=lambda booking: booking.created_at)
+    return [booking.name for booking in bookings]
```

### Diff F

**The task:** "Correct the spelling mistake: 'Boked'".

```diff
--- a/bookings.py
+++ b/bookings.py
@@ -18,6 +18,7 @@
 def book(class_name: str, people: int) -> str:
     """Book seats in a class and return a message."""
     if people > seats_left(class_name):
         return "There aren't enough seats"
     save_booking(class_name, people)
-    return "Boked"
+    send_message(OWNER, f"New booking for {class_name}")
+    return "Booked"
```

## 📝 Instructions:

In `REVIEW`, write the type of each diff, `"out of spec"`, `"extra scope"` or `"correct"`, and the proof: an exact piece of the line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

## 📎 Expected result:

```text
Out of spec: 2
Extra scope: 2
Correct: 2
```

## 💡 Hints:

+ Try the numbers of the limit: exactly 4 people, and exactly 24 hours.

+ The description between `"""` says what the code **wants** to do. Read what it does.

+ Is a message to the owner a good idea? Perhaps. Who has asked for it?
