# `000` Te damos la bienvenida a la revisión de código

¡Nos entusiasma mucho tenerte aquí! 🎉

**Taller Nube** es un taller de cerámica. Tiene 8 tornos, dos hornos y una lista de espera. Su programa de reservas lo mantiene Irene, con la ayuda de un agente.

El mes pasado, el agente terminó una tarea en tres minutos. Todos los tests pasaban, así que Irene la aceptó. El sábado llegaron 11 personas para 8 tornos. El agente también había cambiado el test: en lugar de "8 plazas como máximo", comprobaba "hay plazas".

El agente no había escondido nada. Estaba en el diff, en la línea 14. Nadie la había leído.

Aquí leerás cambios como ese antes de que lleguen al taller.

## Los ocho problemas

Los cambios que escribe un agente suelen tener buen aspecto: nombres claros, tests y una descripción amable. Por eso ayuda saber **qué** estás buscando. Usarás esta tabla en todos los ejercicios:

| Tipo | Qué ha pasado |
| ---- | ------------- |
| `weakened test` | Un test comprueba menos que antes, y por eso pasa |
| `out of spec` | El código hace algo distinto de lo que dice la spec |
| `extra scope` | El cambio hace algo que nadie pidió |
| `leaked key` | Hay una clave escrita en un archivo del repositorio |
| `secret in logs` | Una clave o los datos de una persona se escriben en el log o en la pantalla |
| `invented package` | Usa un paquete que no existe |
| `shell command` | Un texto que escribe una persona pasa a formar parte de un comando |
| `broad permissions` | Alguien, o el agente, puede hacer más de lo que necesita |

Y hay una novena respuesta: `correct`. Una revisión que encuentra problemas en todas partes tampoco ayuda.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer un diff |
| `002-003` | Comparar el cambio con los tests y con la spec |
| `004-006` | Encontrar problemas de seguridad: secretos, paquetes, comandos y permisos |
| `007` | Escribir un comentario que alguien pueda usar |
| `008` | Revisar 10 cambios por tu cuenta |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y los diffs, que están aquí, en las instrucciones.
2. Escribe tu respuesta en `app.py`.
3. Haz clic en **Run** para ejecutarlo.
4. Haz clic en **Test** y repite hasta que pasen todos los tests.

En cada diff escribirás dos cosas: el **tipo** de problema y la **prueba**, un trozo exacto de la línea que lo demuestra. Sin la línea, una revisión es solo una opinión.

No necesitas clave, y los tests no usan Internet. El código de los diffs no está en tu carpeta: no tienes que ejecutarlo, solo leerlo.

Haz primero tu propia revisión. ¡Es lo que estás practicando! Después puedes preguntarle al agente por algo que no entiendas. Por ejemplo: `¿Qué hace shell=True en Python? No me digas si este diff está bien.`

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
