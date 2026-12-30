<!-- hide -->

# 🐍 Revisión de código en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-code-review-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-code-review-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

El agente ha terminado, los tests pasan y la descripción suena bien. ¿Es correcto? Aprende a leer un cambio antes de aceptarlo, a encontrar la línea que demuestra el problema y a escribir un comentario que alguien pueda usar.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer un diff |
| `002-003` | Encontrar tests que comprueban menos, código que no es lo que dice la spec y cosas que nadie pidió |
| `004-006` | Encontrar claves y datos personales, paquetes que no existen, comandos y permisos peligrosos |
| `007` | Escribir un comentario con su línea, su problema, su consecuencia y su petición |
| `008` | Revisar 10 cambios: 8 tienen un problema y 2 son correctos |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, clases y tests con `pytest`, y haber abierto un Pull Request.

No necesitas clave: los ejercicios no llaman a ningún modelo.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-code-review-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-code-review-exercises.git
cd python-code-review-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español), con los cambios que revisas.
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-code-review-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-code-review-exercises/issues/new).
