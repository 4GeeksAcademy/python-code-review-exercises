# `007` Escribe el comentario

Has encontrado el problema. Ahora alguien tiene que corregirlo: una persona del equipo o el agente. Solo saben lo que tú escribas.

| | Comentario |
| --- | --- |
| ❌ | "Esto está mal, revísalo, por favor" |
| ❌ | "¿Seguro que esto es así?" |
| ✅ | "`if people > 4:` deja fuera a los grupos de 4 exactos. S1 dice '4 personas o más', así que pagarían 11,20 euros de más. Cambia la condición y añade un test con 4 personas." |

El bueno tiene cuatro partes:

| Parte | La pregunta |
| ----- | ----------- |
| `line` | ¿Dónde está? |
| `problem` | ¿Qué hace y qué debería hacer? |
| `consequence` | ¿Qué le pasa a alguien si lo aceptamos? |
| `request` | ¿Qué quieres, y cómo sabremos que está hecho? |

Habla del código, no de quien lo escribió.

## Los cambios

### Diff A

**La spec:** "Si la clase está llena, la persona pasa a la lista de espera, **al final**".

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

**La tarea:** "Escribe en el log que se ha enviado un recordatorio".

```diff
--- a/reminders.py
+++ b/reminders.py
@@ -20,3 +20,4 @@
 def send_reminder(booking: Booking) -> None:
     """Send the reminder of a class."""
     send_message(booking.phone, reminder_text(booking))
+    logger.info("Reminder sent to %s, %s", booking.name, booking.phone)
```

## 📝 Instrucciones:

Completa las cuatro partes en `COMMENT_A` y en `COMMENT_B`:

1. `line`: un trozo exacto de la línea, de 8 caracteres como mínimo.

2. `problem`: 6 palabras como mínimo.

3. `consequence`: 6 palabras como mínimo. Di qué le pasa a una persona o al taller.

4. `request`: 6 palabras como mínimo. Di también qué **test** o qué comprobación lo demostrará.

Puedes escribir en español o en inglés.

## 📎 Resultado esperado:

```text
--- Comment A ---
In `if people > 4:`: los grupos de 4 personas exactas no reciben el descuento.
Los grupos de 4 pagarían 11,20 euros de más.
Cambia la condición a "4 o más" y añade un test con 4 personas.
```

Es un ejemplo con otro diff. El tuyo será distinto.

## 💡 Pistas:

+ En el diff A, imagina que Ana está esperando y después llega Leo. ¿Quién va primero?

+ En el diff B, el recordatorio llega y el log funciona. ¿Quién más puede leerlo?

+ Lee otra vez tu petición. ¿Otra persona podría hacerlo sin preguntarte nada?
