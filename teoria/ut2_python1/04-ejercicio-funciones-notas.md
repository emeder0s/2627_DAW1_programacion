# Ejercicio de funciones: las notas de un alumno

## Normas

- **Sin IA y sin copiar código.** Piensen ustedes cada función.
- **La salida tiene que ser exactamente igual que la del ejemplo:** los mismos mensajes, escritos igual y en el mismo orden.
- Las funciones que **calculan algo** lo devuelven con `return`. Las que **muestran algo** usan `print` y no devuelven nada.
- **Primero todas las funciones y, al final, el programa principal**, que las usa todas.
- Prueben cada función por separado antes de escribir el programa principal.

---

## Las funciones

Escriban estas siete funciones, con estos nombres y estos parámetros:

| Función | Parámetros | Qué hace | ¿Devuelve algo? |
|---|---|---|---|
| `mostrar_linea(caracter="-", longitud=30)` | Dos, con valor por defecto | Muestra una línea formada por `longitud` veces el `caracter` | No, solo muestra |
| `mostrar_titulo()` | Ninguno | Muestra el título del programa, entre dos líneas de `=`. Tiene que usar `mostrar_linea` | No, solo muestra |
| `pedir_nota(numero)` | Uno | Pide al usuario la nota número `numero` | Sí: la nota, como `float` |
| `calcular_media(nota1, nota2, nota3)` | Tres | Calcula la media de las tres notas | Sí: la media |
| `nota_en_texto(media)` | Uno | Convierte la media en su calificación (ver la tabla de abajo) | Sí: un texto |
| `esta_aprobado(media)` | Uno | Comprueba si la media es 5 o más | Sí: `True` o `False` |
| `mostrar_resumen(nombre, media)` | Dos | Muestra el nombre con la media (con dos decimales), la calificación y si está aprobado o suspenso. Tiene que usar `nota_en_texto` y `esta_aprobado` | No, solo muestra |

Calificaciones:

| Media | Calificación |
|---|---|
| Menos de 5 | Insuficiente |
| De 5 a menos de 6 | Suficiente |
| De 6 a menos de 7 | Bien |
| De 7 a menos de 9 | Notable |
| De 9 en adelante | Sobresaliente |

**Pista:** `"=" * 30` es un texto con 30 signos `=`.

---

## El programa principal

Después de definir todas las funciones, el programa principal:

1. Muestra el título.
2. Pide el nombre del alumno.
3. Pide las tres notas.
4. Calcula la media.
5. Muestra una línea de guiones, el resumen y otra línea de guiones.

Ejemplo de ejecución:

```
==============================
     NOTAS DE PROGRAMACIÓN
==============================
Nombre: Ana
Nota 1: 6.5
Nota 2: 8
Nota 3: 7
------------------------------
Ana tiene una media de 7.17
Calificación: Notable
Resultado: aprobado
------------------------------
```

Otro ejemplo, con un suspenso:

```
==============================
     NOTAS DE PROGRAMACIÓN
==============================
Nombre: Luis
Nota 1: 3
Nota 2: 4.5
Nota 3: 5
------------------------------
Luis tiene una media de 4.17
Calificación: Insuficiente
Resultado: suspenso
------------------------------
```

---

## Ampliación

Añadan una función `nota_mas_alta(nota1, nota2, nota3)` que **devuelva** la nota más alta de las tres, **sin usar `max`**. Úsenla en el programa principal para mostrar una línea más antes de la última línea de guiones:

```
------------------------------
Ana tiene una media de 7.17
Calificación: Notable
Resultado: aprobado
Nota más alta: 8.0
------------------------------
```

---

## Antes de entregar, comprueben

- [ ] Las siete funciones tienen exactamente los nombres y los parámetros de la tabla.
- [ ] `mostrar_titulo` y `mostrar_resumen` usan otras funciones, no repiten su código.
- [ ] Las funciones que calculan usan `return` y **no** hacen `print`.
- [ ] Todas las funciones están antes del programa principal.
- [ ] Con los datos de los dos ejemplos, la salida es exactamente igual.
- [ ] Han probado con una media de justo 5, de justo 7 y de justo 9.



[SOLUCIÓN](./04-solucion_notas.py)

[SOLUCIÓN AMPLIACIÓN](./04-solucion_notas_ampliacion.py)
