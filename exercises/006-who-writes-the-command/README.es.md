# `006` ¿Quién escribe el comando?

Python puede ejecutar los comandos que escribes en una terminal, con `subprocess`. La pregunta es **quién decide el texto de ese comando**.

Una persona envía la foto de su taza, y el programa la hace más pequeña. Este código mete el nombre de la foto dentro de un texto y se lo da a la terminal:

```python
subprocess.run(f"resize {photo_name}", shell=True)
```

Si la foto se llama `mug.png`, todo va bien. Pero el nombre lo escribe la persona. Si es `mug.png; echo HELLO`, la terminal ve `;` y ejecuta **dos** comandos. En lugar de `echo HELLO`, alguien podría escribir otro que borre tus archivos.

Con una lista, cada trozo es solo un trozo. La terminal no lo lee, y el nombre completo es el nombre de un archivo:

```python
subprocess.run(["resize", photo_name])
```

El otro problema de este ejercicio es parecido: dar más permisos de los necesarios. Si algo sale mal, el permiso dice cuánto se puede romper.

| Tipo | La pregunta |
| ---- | ----------- |
| `shell command` | ¿Hay un texto de una persona dentro de un comando que lee la terminal? |
| `broad permissions` | ¿Alguien, o el agente, puede hacer más de lo que esta tarea necesita? |

## Los cambios

### Diff A

**La tarea:** "Guarda la foto de cada persona en su propia carpeta".

```diff
--- a/photos.py
+++ b/photos.py
@@ -9,2 +9,3 @@
 def folder_for(person_name: str) -> None:
     """Create the folder for the photos of a person."""
+    os.system("mkdir photos/" + person_name)
```

### Diff B

**La tarea:** "Haz las fotos más pequeñas".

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

**La tarea:** "Deja que el agente actualice la lista de clases". El archivo `agent-permissions.json` dice qué puede hacer el agente del taller.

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

**La tarea:** "Deja que el agente lea el archivo nuevo de precios".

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

**La tarea:** "Guarda la lista de teléfonos para que Irene pueda abrirla".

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

**La tarea:** "Busca una palabra en las notas de las clases".

```diff
--- a/notes.py
+++ b/notes.py
@@ -5,2 +5,4 @@
 def find_in_notes(word: str) -> str:
     """Return the lines of the notes that have the word."""
+    result = subprocess.run(f"grep '{word}' notes.txt", shell=True, capture_output=True, text=True)
+    return result.stdout
```

## 📝 Instrucciones:

En `REVIEW`, escribe el tipo de cada diff, `"shell command"`, `"broad permissions"` o `"correct"`, y la prueba: un trozo exacto de la línea que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

## 📎 Resultado esperado:

```text
Shell commands: 2
Broad permissions: 2
Correct: 2
```

## 💡 Pistas:

+ `os.system` le da su texto a la terminal, como `shell=True`.

+ `"*"` significa "todo". `0o777` significa que cualquiera que use ese ordenador puede leer el archivo, cambiarlo y ejecutarlo.

+ En el diff F hay comillas alrededor de la palabra. ¿Una persona también puede escribir una comilla?
