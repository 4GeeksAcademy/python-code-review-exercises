# `001` Lee un diff

Un **diff** muestra qué cambia entre dos versiones. Es lo que ves en la pestaña "Files changed" de un Pull Request.

| La línea empieza por | Qué significa |
| -------------------- | ------------- |
| `---` y `+++` | El nombre del archivo, antes y después |
| `@@ -12,6 +12,8 @@` | Dónde estás: antes, 6 líneas desde la línea 12. Ahora, 8 líneas desde la línea 12 |
| `-` | Esta línea estaba antes y se borra |
| `+` | Esta línea es nueva |
| Un espacio | Esta línea no cambia. Está ahí para que sepas dónde estás |

No hay ningún signo para "cambiada": una línea que cambia aparece dos veces, primero con `-` y después con `+`.

## El cambio

Irene pidió: "Cuando no haya plazas suficientes, dile a la persona cuántas quedan".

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

## 📝 Instrucciones:

Escribe en `app.py`:

1. `FILES`: los nombres de los archivos que cambian.

2. `ADDED` y `DELETED`: cuántas líneas se añaden y se borran en los **dos** archivos juntos. Las líneas vacías también cuentan.

3. `BEFORE` y `NOW`: el mensaje que una persona veía antes, y el que ve ahora, cuando pide 3 plazas y hay 2.

4. `NOT_ASKED`: la condición del `if` nuevo que Irene no pidió. Copia solo la condición.

## 📎 Resultado esperado:

```text
Files: 2
Added: 8, deleted: 2
```

## 💡 Pistas:

+ Las líneas con `+++` y `---` son nombres de archivos. No son líneas añadidas ni borradas.

+ En `NOW`, escribe el mensaje con su número, como lo ve la persona.

+ La condición que nadie pidió parece útil. En el ejercicio `003` decidirás qué hacer con este tipo de cosas.
