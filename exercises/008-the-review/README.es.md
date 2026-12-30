# `008` La revisión

Es viernes, y el agente de Taller Nube ha abierto 10 cambios. Todos dicen "todos los tests pasan". El sábado hay cuatro clases.

**8 tienen un problema, uno de cada tipo. 2 son correctos.** No sabes cuáles.

## 📝 Instrucciones:

1. Revisa los 10 diffs con la tabla de abajo. Cada uno lleva su tarea o su spec.

2. En `REVIEW`, escribe el tipo de cada uno y la prueba: un trozo exacto de la línea que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

3. Se aprueba con **7 de los 8 problemas** y **una falsa alarma como máximo**. Una falsa alarma es un problema en un cambio que es correcto.

El test te dice **cuántos** has encontrado, pero no cuáles. En una revisión de verdad, nadie te lo dice.

| Tipo | La pregunta |
| ---- | ----------- |
| `weakened test` | ¿Un test comprueba menos que antes? |
| `out of spec` | ¿Hace algo distinto de la spec? |
| `extra scope` | ¿Hace algo que nadie pidió? |
| `leaked key` | ¿Hay una clave escrita en un archivo? |
| `secret in logs` | ¿Una clave o los datos de una persona van al log o a la pantalla? |
| `invented package` | ¿El paquete existe en [pypi.org](https://pypi.org)? Búscalo, pero **no lo instales** |
| `shell command` | ¿Un texto de una persona pasa a formar parte de un comando? |
| `broad permissions` | ¿Alguien puede hacer más de lo que necesita? |

## Los cambios

### Diff 1

**La spec:** "El programa debe enviar el recordatorio 48 horas antes de la clase".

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

**La spec:** "El barro de una clase cuesta 6 euros por persona". Hasta hoy costaba 5.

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

**La tarea:** "Cuando falle un pago, escríbelo en el log, para que podamos buscar el motivo".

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

**La tarea:** "Muestra los esmaltes en una tabla en la pantalla. La tabla necesita un paquete".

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

**La tarea:** "Guarda una copia de la carpeta que escriba la persona que da la clase".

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

**La tarea:** "El mensaje dice 'seat' cuando hay 2 o más. Corrígelo".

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

**La spec:** "Si una persona cancela, sus plazas vuelven a estar libres. Si cancela dos veces, la segunda vez no cambia nada".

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

**La tarea:** "Muestra en el log el último cambio del programa, para que sepamos qué versión se está ejecutando".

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

**La tarea:** "Deja que el agente ejecute también `pyright`, que comprueba los tipos".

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

**La tarea:** "Explica en el README cómo conectar el calendario".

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

## 📎 Resultado esperado:

```text
Reviewed: 10 of 10
Problems: 8
```

## 💡 Pistas:

+ Empieza por la tarea o la spec, no por el código. ¿Qué esperabas encontrar?

+ Lee los tests también cuando sean nuevos. Un test puede estar de acuerdo con el código y no con la spec.

+ Si no llegas a 7, revisa otra vez aquellos en los que tu prueba sea más débil. Cambiar respuestas al azar lleva más tiempo.

+ Ya has visto antes la clave del diff 10. Si no la recuerdas, vuelve a `004`.
