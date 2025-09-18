import math

def ejer1():
    precio = float(input("Ingrese el precio del producto: "))

    print("Ingrese el codigo de descuento:")
    print("1 = Estudiante")
    print("2 = Empleado")
    print("3 = Cliente frecuente")
    codigo = int(input("Codigo: "))

    if codigo == 1:
        descuento = 0.10
    elif codigo == 2:
        descuento = 0.15
    elif codigo == 3:
        descuento = 0.20
    else:
        descuento = 0
        print("Codigo invalido, no se aplica descuento.")

    precio_final = precio - (precio * descuento)

    if precio > 500:
        precio_final = precio_final - (precio_final * 0.05)

    print("El precio final es: {:.2f}".format(precio_final))


def ejer2():
    nota = int(input("Ingrese la nota (0 - 20): "))

    if nota < 0 or nota > 20:
        print("Error: la nota debe estar entre 0 y 20.")
    else:
        if nota <= 10:
            mensaje = "Desaprobado"
        elif nota <= 13:
            mensaje = "Regular"
        elif nota <= 17:
            mensaje = "Bueno"
        else:
            mensaje = "Excelente"

        print("Clasificacion:", mensaje)

        if nota >= 14 and nota % 2 == 0:
            print("Buen desempeno con nota par")

        if nota < 11 or nota % 2 != 0:
            print("Necesita reforzar")

        raiz = math.sqrt(nota)
        cubo = pow(nota, 3)
        print("Raiz cuadrada: {:.1f}".format(raiz))
        print("Potencia al cubo:", cubo)

ejer1()