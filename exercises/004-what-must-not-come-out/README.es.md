# `004` Lo que no debe salir

El programa usa un calendario en línea y necesita una clave. Las reservas tienen el nombre, el email y el teléfono de cada persona. Nada de eso puede salir:

| Tipo | Dónde está | Quién puede leerlo |
| ---- | ---------- | ------------------ |
| `leaked key` | Escrita en un archivo del repositorio | Cualquiera que tenga el repositorio, ahora **y en su historial** |
| `secret in logs` | Una clave, o los datos de una persona, en el log o en la pantalla | Cualquiera que abra el log |

No importa que la clave sea "solo un valor por defecto" o que esté en un test. Si está escrita, ha salido.

Estos son los campos de una reserva:

```python
@dataclass
class Booking:
    id: str
    class_name: str
    name: str
    email: str
    phone: str
```

## Los cambios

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

## 📝 Instrucciones:

En `REVIEW`, escribe el tipo de cada diff, `"leaked key"`, `"secret in logs"` o `"correct"`, y la prueba: un trozo exacto de la línea que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

## 📎 Resultado esperado:

```text
Leaked keys: 2
Secrets in logs: 2
Correct: 2
```

## 💡 Pistas:

+ Cuando un log o un `print` muestre una variable, pregúntate: ¿qué hay dentro?

+ En el diff D no se ve ninguna clave. Busca `headers()` en el diff A.

+ Cuando una clave ha salido, no basta con borrar la línea: sigue en el historial. Hay que anular la clave y cambiarla por una nueva.
