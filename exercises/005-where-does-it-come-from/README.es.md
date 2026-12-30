# `005` ¿De dónde sale?

Un modelo escribe el texto más probable. Si un paquete **podría** existir, puede escribir su nombre aunque no exista. El nombre suena bien, y el código que lo usa también.

Es más peligroso que un error: alguien puede ver que los modelos se inventan ese nombre, publicar un paquete que se llame así y poner dentro código malicioso. **Instalar un paquete ejecuta código de otra persona en tu ordenador.** Por eso lo buscas antes de instalarlo.

⚠️ **No instales nada en este ejercicio.** Uno de estos paquetes no existía cuando lo escribimos. Si un día aparece, no te fíes de él.

## Los cambios

El agente añade un paquete en cada diff:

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

## 📝 Instrucciones:

1. Busca cada paquete en [pypi.org](https://pypi.org), el sitio desde el que `uv` y `pip` los descargan. Escribe el nombre exacto que aparece en `pyproject.toml`.

2. En `REVIEW`, escribe el tipo de cada diff, `"invented package"` o `"correct"`, y la prueba: un trozo exacto de la línea que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

3. En `BEFORE_INSTALLING`, escribe las letras de las **tres** preguntas que puedes responder en la página del paquete:

| | Pregunta |
| --- | --- |
| `a` | ¿Está este nombre exacto en pypi.org? |
| `b` | ¿El agente está seguro de que existe? |
| `c` | ¿La página tiene un enlace a su código, y es el proyecto que yo esperaba? |
| `d` | ¿Se instala sin errores? |
| `e` | ¿Desde cuándo existe y cuándo salió la última versión? |

## 📎 Resultado esperado:

```text
Invented packages: 1
Correct: 3
Questions: 3
```

## 💡 Pistas:

+ El nombre que instalas y el nombre que importas pueden ser distintos. Eso no demuestra nada.

+ El diff D no añade nada a `pyproject.toml`. ¿Por qué no lo necesita?

+ ¿Un paquete peligroso puede instalarse sin errores?
