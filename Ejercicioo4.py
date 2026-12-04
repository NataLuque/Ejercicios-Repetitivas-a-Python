while True:
    print("MENU DE OPCIONES")
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))

        resultado = num1 + num2
        print("La suma es:", resultado)

    elif opcion == 2:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))

        resultado = num1 - num2
        print("La resta es:", resultado)

    elif opcion == 3:
        print("Programa finalizado")
        break

    else:
        print("Opción no válida")