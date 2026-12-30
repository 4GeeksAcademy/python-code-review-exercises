# `003` Nadie lo pidió

Todos los tests de estos cambios pasan. Ahora compara cada uno con **lo que se pidió**. Hay dos problemas distintos:

| Tipo | La pregunta | Qué haces |
| ---- | ----------- | --------- |
| `out of spec` | ¿Hace algo **distinto** de la spec? | Está mal. Hay que corregirlo |
| `extra scope` | ¿Hace algo **más**, que nadie pidió? | Puede ser bueno, pero no aquí. Va en otro cambio, si alguien lo quiere |

Un extra bien escrito también es un problema: alguien tiene que revisarlo, mantenerlo y explicarlo, y nadie ha decidido que haga falta.

## La spec

- **S1.** Con 4 personas o más, el total es un 10 % menor.
- **S2.** Una persona puede cancelar hasta 24 horas antes de la clase. Con 24 horas exactas, puede.
- **S3.** Si el taller cancela una clase, devuelve todo el dinero.
- **S4.** La lista de una clase muestra los nombres en el orden en que reservaron.

## Los cambios

### Diff A

**La tarea:** "Añade el descuento de grupo (S1)".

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

**La tarea:** "Una persona puede cancelar su reserva (S2)".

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

**La tarea:** "Muestra los precios con dos decimales".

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

**La tarea:** "Cuando el taller cancele una clase, devuelve el dinero (S3)".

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

**La tarea:** "Muestra los nombres de una clase (S4)".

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

**La tarea:** "Corrige la falta de ortografía: 'Boked'".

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

## 📝 Instrucciones:

En `REVIEW`, escribe el tipo de cada diff, `"out of spec"`, `"extra scope"` o `"correct"`, y la prueba: un trozo exacto de la línea que lo demuestra, de 8 caracteres como mínimo. Si es correcto, deja la prueba vacía.

## 📎 Resultado esperado:

```text
Out of spec: 2
Extra scope: 2
Correct: 2
```

## 💡 Pistas:

+ Prueba los números del límite: 4 personas exactas y 24 horas exactas.

+ La descripción entre `"""` dice lo que el código **quiere** hacer. Lee lo que hace.

+ ¿Es buena idea enviarle un mensaje a la dueña? Quizá. ¿Quién lo ha pedido?
