# Ejercicio de funciones: las notas de un alumno (solución con la ampliación)


def mostrar_linea(caracter="-", longitud=30):
    print(caracter * longitud)


def mostrar_titulo():
    mostrar_linea("=")
    print("     NOTAS DE PROGRAMACIÓN")
    mostrar_linea("=")


def pedir_nota(numero):
    nota = float(input(f"Nota {numero}: "))
    return nota


def calcular_media(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3


def nota_en_texto(media):
    if media < 5:
        return "Insuficiente"
    elif media < 6:
        return "Suficiente"
    elif media < 7:
        return "Bien"
    elif media < 9:
        return "Notable"
    else:
        return "Sobresaliente"


def esta_aprobado(media):
    return media >= 5


def mostrar_resumen(nombre, media):
    print(f"{nombre} tiene una media de {media:.2f}")
    print(f"Calificación: {nota_en_texto(media)}")
    if esta_aprobado(media):
        print("Resultado: aprobado")
    else:
        print("Resultado: suspenso")


def nota_mas_alta(nota1, nota2, nota3):
    mas_alta = nota1
    if nota2 > mas_alta:
        mas_alta = nota2
    if nota3 > mas_alta:
        mas_alta = nota3
    return mas_alta


# Programa principal
mostrar_titulo()
nombre = input("Nombre: ")
nota1 = pedir_nota(1)
nota2 = pedir_nota(2)
nota3 = pedir_nota(3)
media = calcular_media(nota1, nota2, nota3)
mostrar_linea()
mostrar_resumen(nombre, media)
print(f"Nota más alta: {nota_mas_alta(nota1, nota2, nota3)}")
mostrar_linea()
