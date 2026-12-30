# `002` El test que se rindió

Cuando un test falla, hay dos formas de hacer que pase: corregir el código o pedirle menos al test. Un agente que tiene que terminar con "todos los tests pasan" puede elegir la segunda.

Estas son las formas habituales de debilitar un test:

| | Antes | Después |
| --- | --- | --- |
| Una comparación más floja | `== 8` | `> 0`, `is not None`, `in (...)` |
| Un error más general | `raises(ValueError)` | `raises(Exception)` |
| Un caso que desaparece | 3 casos | 2 casos |
| Un test que no se ejecuta | | `skip` |

Pero un test que cambia no siempre es más débil. Si la spec cambia, el test también tiene que cambiar. **Compáralo siempre con la spec.**

## La spec

- **S1.** Una clase tiene 8 plazas.
- **S2.** Una plaza cuesta 28 euros. Hasta esta semana costaba 25.
- **S3.** Con 4 personas o más, el total es un 10 % menor.
- **S4.** Si el número de personas es menor que 1, el programa debe lanzar un `ValueError`.

## Los cambios

Todos los diffs son de `tests/test_bookings.py`.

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

## 📝 Instrucciones:

1. En `REVIEW`, escribe el tipo de cada diff: `"weakened test"` o `"correct"`.

2. Si es un test debilitado, escribe también la prueba: un trozo exacto de la línea añadida o borrada que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

## 📎 Resultado esperado:

```text
Weakened tests: 4
Correct: 2
```

## 💡 Pistas:

+ Hazte siempre la misma pregunta: ¿qué error encontraba el test antes y ahora no?

+ En el diff C hay un caso nuevo, y eso es bueno. ¿Qué pasa con 3 personas? ¿Qué error no vería nadie?

+ Una prueba también puede ser una línea que se ha **borrado**.
