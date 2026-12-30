# `006` Who Writes the Command?

Python can run the commands that you write in a terminal, with `subprocess`. The question is **who decides the text of that command**.

A person sends the photo of their mug, and the program makes it smaller. This code puts the name of the photo inside a text, and gives it to the terminal:

```python
subprocess.run(f"resize {photo_name}", shell=True)
```

If the photo is called `mug.png`, everything is fine. But the name is written by the person. If it's `mug.png; echo HELLO`, the terminal sees `;` and runs **two** commands. Instead of `echo HELLO`, somebody could write another one that deletes your files.

With a list, each piece is only a piece. The terminal doesn't read it, and the whole name is the name of a file:

```python
subprocess.run(["resize", photo_name])
```

The other problem of this exercise is similar: giving more permission than is necessary. If something goes wrong, the permission says how much can break.

| Type | The question |
| ---- | ------------ |
| `shell command` | Is there a text of a person inside a command that the terminal reads? |
| `broad permissions` | Can somebody, or the agent, do more than this task needs? |

## The changes

### Diff A

**The task:** "Save the photo of each person in their own folder".

```diff
--- a/photos.py
+++ b/photos.py
@@ -9,2 +9,3 @@
 def folder_for(person_name: str) -> None:
     """Create the folder for the photos of a person."""
+    os.system("mkdir photos/" + person_name)
```

### Diff B

**The task:** "Make the photos smaller".

```diff
--- a/photos.py
+++ b/photos.py
@@ -16,3 +16,3 @@
 def make_small(photo_name: str) -> None:
     """Make a photo smaller."""
-    subprocess.run(f"resize {photo_name}", shell=True)
+    subprocess.run(["resize", "--width", "800", "--", photo_name], check=True)
```

### Diff C

**The task:** "Let the agent update the list of classes". The file `agent-permissions.json` says what the agent of the workshop can do.

```diff
--- a/agent-permissions.json
+++ b/agent-permissions.json
@@ -1,5 +1,5 @@
 {
   "read": ["*.py", "data/classes.json"],
-  "write": ["*.py"],
+  "write": ["*"],
   "commands": ["pytest", "ruff check"]
 }
```

### Diff D

**The task:** "Let the agent read the new file of prices".

```diff
--- a/agent-permissions.json
+++ b/agent-permissions.json
@@ -1,5 +1,5 @@
 {
-  "read": ["*.py", "data/classes.json"],
+  "read": ["*.py", "data/classes.json", "data/prices.json"],
   "write": ["*.py"],
   "commands": ["pytest", "ruff check"]
 }
```

### Diff E

**The task:** "Save the list of phone numbers, so Irene can open it".

```diff
--- a/reports.py
+++ b/reports.py
@@ -22,3 +22,4 @@
 def save_phones(rows: list[str]) -> None:
     """Save the phone numbers for Irene."""
     PHONES.write_text("\n".join(rows), encoding="utf-8")
+    PHONES.chmod(0o777)
```

### Diff F

**The task:** "Look for a word in the notes of the classes".

```diff
--- a/notes.py
+++ b/notes.py
@@ -5,2 +5,4 @@
 def find_in_notes(word: str) -> str:
     """Return the lines of the notes that have the word."""
+    result = subprocess.run(f"grep '{word}' notes.txt", shell=True, capture_output=True, text=True)
+    return result.stdout
```

## 📝 Instructions:

In `REVIEW`, write the type of each diff, `"shell command"`, `"broad permissions"` or `"correct"`, and the proof: an exact piece of the line that shows it, with 8 characters at least. If it's correct, leave the proof empty.

## 📎 Expected result:

```text
Shell commands: 2
Broad permissions: 2
Correct: 2
```

## 💡 Hints:

+ `os.system` gives its text to the terminal, like `shell=True`.

+ `"*"` means "everything". `0o777` means that anybody who uses that computer can read the file, change it and run it.

+ In diff F there are quotes around the word. Can a person write a quote too?
