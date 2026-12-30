# `007` Write the Comment

You have found the problem. Now somebody has to correct it: a person of the team, or the agent. They only know what you write.

| | Comment |
| --- | --- |
| ❌ | "This is wrong, please check it" |
| ❌ | "Are you sure about this?" |
| ✅ | "`if people > 4:` leaves out groups of exactly 4. S1 says '4 people or more', so they would pay 11.20 euros too much. Change the condition and add a test with 4 people." |

The good one has four parts:

| Part | The question |
| ---- | ------------ |
| `line` | Where is it? |
| `problem` | What does it do, and what should it do? |
| `consequence` | What happens to somebody if we accept it? |
| `request` | What do you want, and how will we know that it's done? |

Talk about the code, not about who wrote it.

## The changes

### Diff A

**The spec:** "If the class is full, the person goes to the waiting list, **at the end**".

```diff
--- a/waiting.py
+++ b/waiting.py
@@ -7,3 +7,4 @@
 def add_to_waiting_list(name: str) -> int:
     """Add a person and return their position."""
-    raise NotImplementedError
+    WAITING.insert(0, name)
+    return WAITING.index(name) + 1
```

### Diff B

**The task:** "Write in the log that a reminder has been sent".

```diff
--- a/reminders.py
+++ b/reminders.py
@@ -20,3 +20,4 @@
 def send_reminder(booking: Booking) -> None:
     """Send the reminder of a class."""
     send_message(booking.phone, reminder_text(booking))
+    logger.info("Reminder sent to %s, %s", booking.name, booking.phone)
```

## 📝 Instructions:

Complete the four parts in `COMMENT_A` and in `COMMENT_B`:

1. `line`: an exact piece of the line, with 8 characters at least.

2. `problem`: 6 words at least.

3. `consequence`: 6 words at least. Say what happens to a person or to the workshop.

4. `request`: 6 words at least. Say also which **test** or which check will prove it.

You can write in English or in Spanish.

## 📎 Expected result:

```text
--- Comment A ---
In `if people > 4:`: groups of exactly 4 people don't get the discount.
Groups of 4 would pay 11.20 euros too much.
Change the condition to "4 or more" and add a test with 4 people.
```

This is an example with another diff. Yours will be different.

## 💡 Hints:

+ In diff A, imagine that Ana is waiting and then Leo arrives. Who is first?

+ In diff B, the reminder arrives and the log works. Who else can read it?

+ Read your request again. Could another person do it without asking you anything?
